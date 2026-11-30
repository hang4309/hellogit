#!/usr/bin/env python3
"""Independent, nonrecursive affine one-step review; Python standard library only.

No SG evaluator, game-tree traversal, numerical parameter grid, old checker,
certificate or CI is called. Repetition variables range over ALL nonnegative
integers. Finite DFA closures are exact, not a bounded parameter test.
"""
from __future__ import annotations
import argparse, ast, hashlib, itertools, json, pathlib, re, subprocess
from dataclasses import dataclass
from fractions import Fraction

HEAD = "51e8d15167099ac50de40762d6ab717c0592960a"
L_SHA = "66ca70e33b3f8827f0c1a1bd68ac12c246e71de670360a294f78ce3744b2b36b"
R_SHA = "c72cee21773b4e985ebb0dda19e3b12c5d081607a9ef3f2a6fe6faf21d43c8eb"
A_SHORT_SHA = "17188c28dc388f320249b8ab850ddef6279e0afbafc788582a5f6a8093ee41d8"
A_SHA = "64e67336cd400a1a92a5cc72fe11aa547d2c510b3412484b1dec62429db469b5"
SOURCES = {
 "HANDOFF.md":"af252346fbb29d39d71f48002f9f0c6eab7143aedf0b1dffbd45cf3f1e39b9a7",
 "research/CRIM4_COMPOSITION_GAME.md":"4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
 "research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md":"9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415",
 "research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md":"2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e",
 "research/CRIM4_Q_R_SHORT_REPLACEMENTS.md":"0dfd7590f0311656dbbdbfd155fad7b82177a350ecc77bfb89e5489b4599de91",
 "research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md":"8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1",
 "research/CRIM4_Q_DC_PREFIX_X_STRIPS.md":"e9971dfa4d6a519c3337f92ab5ca858f82d3c5a66ef0d40566271a808ce27ccf",
 "research/CRIM4_Q_FOUR_LEFT_TWO_GAPS.md":"123ec6148083ada4af4b1b15d160027b31175b3b7eeca7fcdd7c4456d9e55a96",
 "research/CRIM4_Q_R_FOUR_RIGHT_ONES.md":"61a4b86341226b55961f5a11fa519b7424577c3a3bfcd22c3ea6f988b6b91e6d",
}
EXTRA_SOURCES={
 "research/CRIM4_Q_TERMINAL_TWO_SUPPORT.md":"63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f",
 "research/CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md":"2da770257b61926ac3518d2f1a475204778395ef75dd502443b0885d4c69e33f",
 "research/CRIM4_Q_FIRST_LEFT_MERGE.md":"8b5e83a54f9a343a70f56cdedcabc22eb7d27a097023e1c886658c52ea764617",
 "research/CRIM4_Q_LEFT_ZERO_C_REPLY.md":"0afa86c6772847d0ad2301007e89831c67b931c30282121686f103f1b3e41055",
 "research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md":"ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9",
 "research/CRIM4_Q_FOUR_LEFT_V4_CLOSURE.md":"bf7aaba74a44c1c72601e6da75cb69e1a5e104e6b4bb405aee1f93d31ea922d6",
 "research/CRIM4_Q_FOUR_LEFT_BASE_D3.md":"d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd",
 "research/CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md":"4d5c87a883f4c8adb4708cb36489ce093af4ed2e83cbce2b89857a63be6db3d1",
 "research/crim4_family_automaton_check.py":"74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
}
OBS=[]
TRACES=[]
def record(name, **data): OBS.append(dict(check=name, **data))
def require(condition, name, **data):
    if not condition: raise AssertionError((name,data))
    record(name, **data)

@dataclass(frozen=True)
class A:
    """Integer affine expression; all variables are nonnegative integers."""
    constant: int = 0
    terms: tuple = ()
    def __add__(self, other):
        other=aff(other); d=dict(self.terms)
        for k,v in other.terms:d[k]=d.get(k,0)+v
        return A(self.constant+other.constant,tuple(sorted((k,v) for k,v in d.items() if v)))
    __radd__=__add__
    def __neg__(self):return self*-1
    def __sub__(self,other):return self+-aff(other)
    def __rsub__(self,other):return aff(other)+-self
    def __mul__(self,n):
        assert isinstance(n,int)
        return A(self.constant*n,tuple((k,v*n) for k,v in self.terms if v*n))
    __rmul__=__mul__
    def lower(self):
        assert all(v>=0 for _,v in self.terms),("non-monotone affine bound",self)
        return self.constant
    def parity(self):
        assert all(v%2==0 for _,v in self.terms),("variable parity",self)
        return self.constant%2
    def __str__(self):return str(self.constant)+''.join(f'{v:+}*{k}' for k,v in self.terms)
def aff(x):return x if isinstance(x,A) else A(x)
def var(x):return A(0,((x,1),))
H=var('h'); C=4+2*H; D=5+2*H; DL=3+2*H
P=var('p'); Q=var('q'); S=var('s'); I=var('i'); J=var('j'); K=var('k')

@dataclass(frozen=True)
class Run:
    n: A
def ones(n):return Run(aff(n))
def word(*items):
    return [(A(1),x.n) if isinstance(x,Run) else (aff(x),A(1)) for x in items]
def norm(w):
    out=[]
    for value,count in w:
        assert count.lower()>=0
        if count==A(0):continue
        if out and out[-1][0]==value:out[-1]=(value,out[-1][1]+count)
        else:out.append((value,count))
    return tuple(out)
def show(w):
    return '('+', '.join(str(v) if n==A(1) else f'{v}^({n})' for v,n in norm(w))+')'
def length(w):
    total=A()
    for v,n in w:
        if n==A(1):total+=v+1
        else:
            assert v==A(1)
            total+=2*n
    return total
def total_count(w):return sum((n for _,n in w),A())
def dec(w,index):
    w=list(w);v,n=w[index];assert n==A(1) and v.lower()>0
    w[index]=(v-1,n)
    while w and w[0]==(A(0),A(1)):w.pop(0)
    assert not w or w[0][0].lower()>0
    return w
def merge(w,index):
    w=list(w);v,n=w[index];u,m=w[index+1]
    assert n==m==A(1)
    return w[:index]+[(v+u,A(1))]+w[index+2:]
def drop(w):
    assert w[-1][1]==A(1)
    return list(w[:-1])
def zero_successor(w,index):
    """Legal zero+successor merge, even when a symbolic intervening run is empty."""
    assert w[index]==(A(0),A(1))
    assert total_count(w[index+1:]).lower()>=1
    return list(w[:index])+list(w[index+1:])
def same(name,actual,expected):require(norm(actual)==norm(expected),name,target=show(expected))
def reply(name,parent,first,second,target):
    child=first(parent); result=second(child)
    same(name,result,target)
    OBS[-1].update(parent=show(parent),child=show(child))
    TRACES.append((name,parent,child,target))

TRANS={2:{'E':4,'N':5},4:{'E':2,'N':8},5:{'E':8,'N':2},8:{'E':5,'N':5}}
def step(states,letters):
    for ch in letters:states={TRANS[s][ch] for s in states}
    return states
def closure(states,letters):
    out=set(states)
    while True:
        new=out|step(out,letters)
        if new==out:return out
        out=new
def iterate_affine(states,letters,n):
    assert n.lower()>=0
    for _ in range(n.constant):states=step(states,letters)
    for _,coeff in n.terms:
        # Exact finite closure for every exponent 0,1,2,..., never a parameter sample.
        states=closure(states,letters*coeff)
    return states
def pn(w):
    w=list(w);v,n=w[0];assert n==A(1) and v.lower()>=2
    w[0]=(v-2,n); states={2} # Fixed initial EE state from Old Lemma 1.
    for value,count in w:
        if count==A(1):
            states=iterate_affine(states,'E',value);states=step(states,'N')
        else:
            assert value==A(1)
            states=iterate_affine(states,'EN',count)
    return states
def pcheck(name,w):require(pn(w)<={2,4},name,states=sorted(pn(w)),word=show(w))
def bound(name,value,minimum,parity=None):
    ok=value.lower()>=minimum and (parity is None or value.parity()==parity)
    require(ok,name,parameter=str(value),minimum=minimum,parity=parity)

def fixed_children(w):
    assert all(n==A(1) for _,n in w)
    result=[]
    for i,(v,_) in enumerate(w):
        if v.lower()>0:result.append((f'D{i+1}',norm(dec(w,i))))
        else:assert v==A(0)
    for i in range(len(w)-1):result.append((f'M{i+1},{i+2}',norm(merge(w,i))))
    result.append(('drop',norm(drop(w))))
    return result
def collisions_one_h(a,b):
    """Exact all-h>=0 equality test for fixed-length singleton compositions."""
    if len(a)!=len(b):return None
    candidate=None
    for (v,n),(w,m) in zip(a,b):
        for delta in (v-w,n-m):
            coeff=dict(delta.terms).get('h',0)
            assert all(k=='h' for k,_ in delta.terms)
            if coeff==0:
                if delta.constant:return None
            else:
                root=Fraction(-delta.constant,coeff)
                if candidate is not None and root!=candidate:return None
                candidate=root
    if candidate is None:return 'all'
    return str(candidate) if candidate.denominator==1 and candidate>=0 else None

def check_l():
    for s in TRANS:require(step({s},'EE')=={s},f'DFA EE identity at {s}')
    for last in (2,3):
        parent=word(3,0,DL,0,last);raw=fixed_children(parent);unique={w for _,w in raw}
        require(len(raw)==8 and len(unique)==6,f'complete {"V" if last==2 else "L"} move set',raw=8,distinct=6,
                duplicate_groups=[[op for op,w in raw if w==u] for u in unique if sum(w==u for _,w in raw)>1])
        for a,b in itertools.combinations(unique,2):
            require(collisions_one_h(a,b) is None,f'no exceptional {last}-tail child collision',a=show(a),b=show(b))
    v_p=[word(2,0,DL,0,2),word(3,0,DL-1,0,2),word(3,DL,0,2),word(3,0,DL,2),word(3,0,DL,0)]
    for i,w in enumerate(v_p):pcheck(f'V P row {i+1}: all h>=0',w)
    # Complete 8-operation generator equals five P rows plus the fixed W input.
    require({w for _,w in fixed_children(word(3,0,DL,0,2))}=={norm(w) for w in v_p+[word(3,0,DL,0,1)]},
            'V classification covers every child; only fixed W is positive',option_values=[0,2],mex=1)
    targets=[word(2,0,DL,0),word(3,0,DL-1,3),word(DL+3,0,3),word(3,0,DL-1,3)]
    children=[word(2,0,DL,0,3),word(3,0,DL-1,0,3),word(3,DL,0,3),word(3,0,DL,3)]
    funcs=[drop,lambda w:merge(w,2),lambda w:merge(w,0),lambda w:dec(w,2)]
    for i,(child,f,target) in enumerate(zip(children,funcs,targets)):same(f'L exclusion reply {i+1}',f(child),target)
    require({w for _,w in fixed_children(word(3,0,DL,0,3))}=={norm(w) for w in children+[word(3,0,DL,0,2),word(3,0,DL,0)]},
            'L classification covers every child',witness_values=[0,1],excluded_value=2,mex=2)
    bound('L Four odd source domain',DL,3,1);bound('L K source domain including d=3',DL-1,2,0)
    bound('L bare M source domain including d=3',DL+3,4,0)
    record('L dependency order',order=['fixed D rectangle/W/K/bare M','V=1','L=2'],circular=False)

def pref(*items):return word(3,1,*items)
def f(c,k,q):return pref(c,ones(q),*([0]*k),1)
def m(c,q):return pref(c,ones(q),0,3)
def e(c,p):return pref(c,ones(p),2,1)
def j(d,p,s):return pref(d,ones(p),2,ones(s),0,1)
def z(d,p,s):return pref(d,ones(p),0,ones(s),0,1)

def check_prefix():
    # Arbitrary nonempty rest is represented by a suffix block and carried unchanged.
    for name,a,rest in [('B',C,[ones(Q),0,2]),('M',C,[ones(Q),0,3]),('E',C,[ones(P),2,1]),
                        ('J',D,[ones(P),2,ones(S),0,1]),('X',D,[ones(6+2*K)])]:
        w=pref(a,*rest)
        reply(name+' prefix decrement 3',w,lambda w:dec(w,0),lambda w:dec(w,0),word(1,1,a,*rest))
        reply(name+' prefix decrement 1',w,lambda w:dec(w,1),lambda w:dec(w,0),word(2,0,a,*rest))
        reply(name+' prefix merge 3,1',w,lambda w:merge(w,0),lambda w:merge(w,0),word(a+4,*rest))
        reply(name+' prefix/suffix merge',w,lambda w:merge(w,1),lambda w:merge(w,0),word(a+4,*rest))
    bound('bare even prefix spill',C+4,4,0);bound('bare odd prefix spill',D+4,5,1)
    record('prefix coverage',positive_decrements=2,merges=2,includes_right_interface=True,
           ordering=['bare','S','D','R'],new_positive_OAE_preservation=False)

def check_b_and_nn():
    # These are universal word schemas. i,j split ANY selected run position.
    bp={
      'central decrement':pref(C-1,ones(Q),0,2),
      'run decrement':pref(C,ones(I),0,ones(J),0,2),
      'central/run merge':pref(C+1,ones(Q),0,2),
      'internal run pair merge':pref(C,ones(I),2,ones(J),0,2),
      'either old-zero merge':pref(C,ones(Q),2),
      'final deletion':pref(C,ones(Q),0),
    }
    for name,w in bp.items():pcheck('B '+name,w)
    same('B final decrement = fixed F',dec(pref(C,ones(Q),0,2),5),f(C,1,Q))
    pcheck('NN exceptional terminal N deletion',pref(C,ones(P),2))
    # All increment-operation schemas, including ALL prefix types, for the new NN theorem.
    nn={
      'prefix first decrement':word(2,1,C,ones(P),2,0),
      'prefix second decrement':word(3,0,C,ones(P),2,0),
      'prefix first merge':word(4,C,ones(P),2,0),
      'prefix interface merge':word(3,C+1,ones(P),2,0),
      'central decrement':pref(C-1,ones(P),2,0),
      'run decrement':pref(C,ones(I),0,ones(J),2,0),
      'distinguished 2 decrement':pref(C,ones(P),1,0),
      'central merge positive run':pref(C+1,ones(P),2,0),
      'central merge empty run':pref(C+2,0),
      'run internal merge':pref(C,ones(I),2,ones(J),2,0),
      'last run / 2 merge':pref(C,ones(P),3,0),
      'zero merge and final deletion':pref(C,ones(P),2),
    }
    for name,w in nn.items():pcheck('NN all-P '+name,w)
    require(length(pref(C,ones(P),2,0))==C+2*P+11,'NN exact word length',length=str(C+2*P+11),parity='odd')
    require((C+2*P+11).parity()==1,'NN odd length for all p,h')
    record('B and NN finite-closure certificate',variable_EN_runs='exact four-state reflexive transitive closure',
           zero_p_included=True,B_witness_zero=True,B_excludes_one=True,NN_all_children_P=True)

def check_exclusions():
    same('even b=1 correct U reply',dec(pref(C,1),1),word(3,0,C,1))
    w=pref(C,ones(P),1,1)
    same('even b>=2 penultimate decrement',dec(w,4),f(C,1,P))
    same('terminal-three p=0 K reply',dec(pref(C,3),1),word(3,0,C,3))
    w=pref(C,ones(P),1,3)
    same('terminal-three p>=1 last-run decrement',dec(w,4),m(C,P))

def check_m():
    base=pref(C,0,3)
    same('M0 central child L reply',dec(dec(base,2),1),word(3,0,C-1,0,3))
    same('M0 zero-merge K reply left',dec(merge(base,2),1),word(3,0,C,3))
    same('M0 zero-merge K reply right',dec(merge(base,3),1),word(3,0,C,3))
    pcheck('M0 delete P',drop(base))
    same('M0 decrement = B0',dec(base,4),pref(C,0,2))
    bound('M0 L endpoint c=4',C-1,3,1);bound('M0 K domain',C,2,0)
    # Positive q represented as 1+q; arbitrary selected run position by i+1+j.
    w=pref(C,1,ones(Q),0,3)
    reply('M q>=1 central decrement',w,lambda w:dec(w,2),lambda w:merge(w,2),m(C,Q))
    reply('M q>=1 central merge',w,lambda w:merge(w,2),lambda w:dec(w,2),m(C,Q))
    w=pref(C,ones(I),1,ones(J),0,3)
    reply('M arbitrary run decrement incl adjacent zeros',w,lambda w:dec(w,4),lambda w:zero_successor(w,4),m(C,I+J))
    w=pref(C,ones(I),1,1,ones(J),0,3)
    reply('M arbitrary run pair merge',w,lambda w:merge(w,4),lambda w:dec(w,4),m(C,I+J+1))
    w=pref(C,ones(Q),1,0,3)
    for idx in [4,5]:
        reply(f'M old-zero merge {idx}',w,lambda w,idx=idx:merge(w,idx),lambda w:dec(w,4),m(C,Q))
    pcheck('M arbitrary q final deletion',pref(C,ones(Q),0))
    record('M run induction',base='q=0 independently supplied L/K',recursive_change=-1,
           q1='q=1+q0 with q0=0 is included algebraically; internal pair class empty')

def check_e():
    w=pref(C,1,ones(P),2,1)
    reply('E central decrement p>=1',w,lambda w:dec(w,2),lambda w:merge(w,2),e(C,P))
    reply('E central merge p>=1',w,lambda w:merge(w,2),lambda w:dec(w,2),e(C,P))
    w=pref(C,ones(I),1,ones(J),2,1)
    reply('E arbitrary run decrement',w,lambda w:dec(w,4),lambda w:zero_successor(w,4),e(C,I+J))
    w=pref(C,ones(I),1,1,ones(J),2,1)
    reply('E arbitrary run pair merge',w,lambda w:merge(w,4),lambda w:dec(w,4),e(C,I+J+1))
    w=pref(C,ones(P),1,2,1)
    reply('E last run / 2 merge',w,lambda w:merge(w,4),lambda w:dec(w,4),e(C,P))
    w=e(C,P)
    same('E distinguished decrement even exclusion',dec(w,4),pref(C,ones(P+2)))
    same('E 2/final merge terminal-three exclusion',merge(w,4),pref(C,ones(P),3))
    pcheck('E final deletion P',drop(w));same('E final decrement NN witness',dec(w,5),pref(C,ones(P),2,0))
    record('E induction',base='fixed p=0, not re-proved',recursive_change=-1,NN_not_NNN=True)

def check_j():
    w=pref(D,1,ones(P),2,ones(S),0,1)
    reply('J central decrement p>0',w,lambda w:dec(w,2),lambda w:merge(w,2),j(D,P,S))
    reply('J central merge p>0',w,lambda w:merge(w,2),lambda w:dec(w,2),j(D,P,S))
    w=pref(D,2,ones(S),0,1)
    reply('J central decrement p=0',w,lambda w:dec(w,2),lambda w:merge(w,2),f(D+1,1,S))
    reply('J central merge p=0',w,lambda w:merge(w,2),lambda w:dec(w,2),f(D+1,1,S))
    # After decrementing the distinguished 2, the concatenated run has p+s+1>=1.
    child=dec(j(D,P,S),4)
    same('J distinguished decrement collapsed run',child,pref(D,ones(P+S),1,0,1))
    same('J distinguished decrement F2 reply',dec(pref(D,ones(P+S),1,0,1),4),f(D,2,P+S))
    w=pref(D,ones(I),1,ones(J),2,ones(S),0,1)
    reply('J p-run decrement arbitrary position',w,lambda w:dec(w,4),lambda w:zero_successor(w,4),j(D,I+J,S))
    w=pref(D,ones(P),2,ones(I),1,ones(J),0,1)
    reply('J s-run decrement incl double zero',w,lambda w:dec(w,6),lambda w:zero_successor(w,6),j(D,P,I+J))
    w=pref(D,ones(I),1,1,ones(J),2,ones(S),0,1)
    reply('J p-run internal pair',w,lambda w:merge(w,4),lambda w:dec(w,4),j(D,I+J+1,S))
    w=pref(D,ones(P),2,ones(I),1,1,ones(J),0,1)
    reply('J s-run internal pair',w,lambda w:merge(w,6),lambda w:dec(w,6),j(D,P,I+J+1))
    w=pref(D,ones(P),1,2,ones(S),0,1)
    reply('J p-run/2 interface',w,lambda w:merge(w,4),lambda w:dec(w,4),j(D,P,S))
    w=pref(D,ones(P),2,1,ones(S),0,1)
    reply('J 2/s-run interface',w,lambda w:merge(w,4),lambda w:dec(w,4),j(D,P,S))
    w=pref(D,ones(P),2,ones(S),1,0,1)
    for idx in [6,7]:
        reply(f'J old-zero merge s>0 edge {idx}',w,lambda w,idx=idx:merge(w,idx),lambda w:dec(w,6),j(D,P,S))
    w=pref(D,ones(P),2,0,1)
    for idx in [4,5]:
        reply(f'J old-zero merge s=0 edge {idx}',w,lambda w,idx=idx:merge(w,idx),lambda w:dec(w,2),e(D-1,P))
    base=j(D,P,S)
    pcheck('J final deletion P',drop(base))
    terminal=dec(base,7)
    require(length(drop(base))==D+2*P+2*S+11,'J deletion exact length',parity='even')
    require(length(terminal)==D+2*P+2*S+12,'J decrement exact length',parity='odd',protected='EEE/NNN')
    require((D+2*P+2*S+12).parity()==1,'J value-one protected parity')
    bound('J even F parameter d+1',D+1,4,0);bound('J odd F parameter d',D,5,1)
    bound('J E parameter d-1',D-1,4,0)
    record('J induction',base='fixed p=s=0, not re-proved',recursive_measure='p+s',recursive_change=-1,
           boundary_cases=['p=0 uses even F','s=0 uses completed E','s=1 uses J(p,0)',
                           'new zero + old zero legal','internal pair only for run >=2'])

def check_x():
    n=6+2*K
    # A complete split by suffix count r=0,1,>=2, not a numerical sweep.
    x=pref(D,ones(n))
    same('X central decrement even exclusion',dec(x,2),pref(D-1,ones(n)))
    w=pref(D,1,ones(n-1))
    same('X central interface merge even exclusion',merge(w,2),pref(D+1,ones(n-1)))
    w=pref(D,ones(n-1),1)
    same('X final decrement old Y witness',dec(w,4),pref(D,ones(n-1),0))
    same('X final deletion P witness',drop(w),pref(D,ones(n-1)))
    # Every tail decrement has p+r=n-1; each pair merge has p+r=n-2.
    w=pref(D,ones(P),1,1)
    reply('X decrement r=1',w,lambda w:dec(w,4),lambda w:dec(w,2),f(D-1,1,P))
    w=pref(D,ones(P),1,ones(S),1,1)
    reply('X decrement r>=2',w,lambda w:dec(w,4),lambda w:dec(w,6),z(D,P,S))
    w=pref(D,ones(P),1,1,1)
    reply('X pair merge r=1',w,lambda w:merge(w,4),lambda w:dec(w,2),e(D-1,P))
    w=pref(D,ones(P),1,1,ones(S),1,1)
    reply('X pair merge r>=2',w,lambda w:merge(w,4),lambda w:dec(w,6),j(D,P,S))
    w=pref(D,ones(n-2),1,1)
    reply('X pair merge r=0 induction reply',w,lambda w:merge(w,4),drop,pref(D,ones(n-2)))
    bound('X first induction reply n-2',n-2,4,0)
    bound('X even lower spike d-1',D-1,4,0);bound('X even upper spike d+1',D+1,4,0)
    bound('X one-witness odd n-1',n-1,1,1)
    require(n-(n-2)==A(2),'X strict induction descent',boundary='n=6 maps exactly to fixed n=4')
    reply('left merge child first',word(2,1,1,D,ones(n)),lambda w:w,lambda w:merge(w,0),x)
    reply('left merge child middle',word(1,2,1,D,ones(n)),lambda w:w,lambda w:merge(w,0),x)
    record('X coverage partition',decrement_split='r=0, r=1, r>=2 with p+r=n-1',
           pair_split='r=0, r=1, r>=2 with p+r=n-2',
           raw_operations=str(2*n+6),distinct_children=str(2*n+6),base_n4_retested=False)

def check_counts():
    # Algebraic counts complement explicit schemas; 0/positive case masks are
    # structural disjoint domain partitions, never sampled parameter values.
    require((Q+2)+(Q+2)+1==2*Q+5,'B/M suffix operation count',q='all q>=0',prefix_operations=4)
    require((P+3)+(P+2)+1==2*P+6,'E suffix operation count',p='all p>=0',prefix_operations=4)
    for left_nonempty,right_nonempty in itertools.product((False,True),repeat=2):
        p=P+1 if left_nonempty else A(0);s=S+1 if right_nonempty else A(0)
        decrements=3+p+s
        merges=A(1)+A(2) # central interface and both old-zero edges
        if left_nonempty:merges+=(p-1)+1
        if right_nonempty:merges+=(s-1)+1
        require(decrements+merges+1==2*p+2*s+7,'J exhaustive symbolic presence partition',
                p_domain='positive' if left_nonempty else 'zero',s_domain='positive' if right_nonempty else 'zero',
                suffix_operations=str(decrements+merges+1),prefix_operations=4)
    n=6+2*K
    require((n+1)+n+1+4==2*n+6,'X exhaustive total operation count',n=str(n))
    same('zero-edge merge collision exact identity',merge(word(C,0,D),0),merge(word(C,0,D),1))
    same('terminal-zero merge/delete collision exact identity',merge(word(C,0),0),drop(word(C,0)))
    require((1+P).lower()>0,'positive intervening coordinate separates merge positions',
            reason='At the first differing coordinate equality would require x+(1+p)=x.')
    record('deduplication and cross-class collision argument',
       L_V='all-h affine equality solver; eight raw operations collapse only two zero-edge pairs',
       B_M_J='the two merges adjacent to the unique old zero coincide; each is checked with the same target',
       NN='2+zero merge and final zero deletion coincide; both are P',
       other_classes='decrements keep length; merges/deletion reduce length. Two merge positions coincide iff all intervening increments are zero; merge and deletion coincide iff every increment after the merge left endpoint is zero. Coordinatewise comparison proves these criteria, also when distinguished 2 markers repeat.',
       no_conflicting_classifications=True)

FULL_TRANS=None
ACCEPT={0,1,2,4,10,14,16}
def step17(states,letters):
    for ch in letters:states={FULL_TRANS[s][ch=='N'] for s in states}
    return states
def power17(states,letters,n):
    assert n.lower()>=0
    for _ in range(n.constant):states=step17(states,letters)
    for _,coef in n.terms:
        while True:
            out=states|step17(states,letters*coef)
            if out==states:break
            states=out
    return states
def pn17(w):
    states={0}
    for v,n in w:
        if n==A(1):states=step17(power17(states,'E',v),'N')
        else:
            assert v==A(1)
            states=power17(states,'EN',n)
    return states
def p17(name,w,state=None):
    states=pn17(w)
    require(states<=ACCEPT and (state is None or states=={state}),name,states=sorted(states),word=show(w))
def comp(*values):return tuple(aff(v) for v in values)
def cword(c):return word(*c)
def cdec(c,index):
    out=list(c);assert out[index].lower()>0;out[index]-=1
    while out and out[0]==A(0):out.pop(0)
    return tuple(out)
def cmerge(c,index):return c[:index]+(c[index]+c[index+1],)+c[index+2:]
def cdrop(c):return c[:-1]
def cchildren(c):
    out=[]
    for i,v in enumerate(c):
        if v.lower()>0:out.append((f'D{i+1}',cdec(c,i)))
        else:assert v==A(0)
    for i in range(len(c)-1):out.append((f'M{i+1},{i+2}',cmerge(c,i)))
    return out+[('drop',cdrop(c))]
def creply(name,child,kind,index,target):
    result={'D':lambda:cdec(child,index),'M':lambda:cmerge(child,index),'drop':lambda:cdrop(child)}[kind]()
    require(result==target,name,child=show(cword(child)),target=show(cword(target)),operation=[kind,index])
def table(name,parent,claims,target,raw_count):
    """Checks a supplied complete one-step mex table, never evaluates SG recursively."""
    raw=cchildren(parent);children={c for _,c in raw}
    require(len(raw)==raw_count and children==set(claims),name+' complete move set',
        raw=len(raw),distinct=len(children),listed=len(claims),
        duplicates=[[op for op,c in raw if c==u] for u in children if sum(c==u for _,c in raw)>1])
    collision_count=0
    for x,y in itertools.combinations(children,2):
        assert collisions_one_h(cword(x),cword(y)) is None,(name,'unexpected parameter collision',x,y)
        collision_count+=1
    record(name+' all-h collisions',pairs=collision_count,unexpected=0)
    vals=set(v for v in claims.values() if isinstance(v,int))
    for child,value in claims.items():
        if isinstance(value,int):assert value!=target
        else:
            kind,boundary=value
            assert (kind=='not' and boundary==target) or (kind=='atleast' and boundary>target)
    require(set(range(target))<=vals,name+' complete mex inference',
            target=target,known_values=sorted(vals),excluded_value=target)

def check_a_short():
    d=DL;c=2+2*H
    p17('C3 elementary odd (d,3)',word(d,3),2)
    p17('C3 elementary even (c,2)',word(c,2),2)
    table('C3 elementary even (c,3)',comp(c,3),{
        comp(c-1,3):0,comp(c,2):0,comp(c+3):1,comp(c):2},3,4)
    table('C3 I even parity',comp(1,c,3),{
        comp(c,3):3,comp(1,c-1,3):1,comp(1,c,2):1,comp(c+1,3):0,comp(1,c+3):0,comp(1,c):3},2,6)
    table('C3 I odd parity',comp(1,d,3),{
        comp(d,3):0,comp(1,d-1,3):2,comp(1,d,2):3,comp(d+1,3):3,comp(1,d+3):3,comp(1,d):0},1,6)
    bound('C3 I even induction predecessor',c-1,1,1);bound('C3 I odd induction predecessor',d-1,2,0)
    record('C3 I fixed base',composition='(1,1,3)',value=1,source='S2 odd-row theorem',I0_used=False)
    u=comp(1,0,d,3)
    table('C3 U',u,{comp(d,3):0,comp(1,0,d-1,3):('not',2),comp(1,0,d,2):0,
        comp(1,d,3):1,comp(1,0,d+3):0,comp(1,0,d):3},2,7)
    creply('C3 U predecessor to I_even',comp(1,0,d-1,3),'M',0,comp(1,d-1,3))
    p17('C3 U terminal-two P',word(1,0,d,2),2)
    table('C3 V',comp(2,d,3),{comp(1,d,3):1,comp(2,d-1,3):('not',2),comp(2,d,2):0,
        comp(d+2,3):0,comp(2,d+3):0,comp(2,d):3},2,6)
    creply('C3 V predecessor to I_even',comp(2,d-1,3),'D',0,comp(1,d-1,3))
    p17('C3 V terminal-two P',word(2,d,2),2)
    ko=comp(3,0,d,3)
    table('C3 K odd',ko,{comp(2,0,d,3):0,comp(3,0,d-1,3):2,comp(3,0,d,2):0,
        comp(3,d,3):('not',1),comp(3,0,d+3):0,comp(3,0,d):3},1,7)
    creply('C3 K odd exceptional reply',comp(3,d,3),'D',2,comp(3,d,2))
    for name,x in [('D-prefix odd last-three',comp(2,0,d,3)),('odd zero/two',comp(3,0,d,2)),
                   ('even central row',comp(3,0,d+3))]:p17('C3 '+name,cword(x),2)
    mm=comp(1,2,0,d,3)
    table('C3 M short',mm,{comp(2,0,d,3):0,comp(1,1,0,d,3):('not',2),
        comp(1,2,0,d-1,3):('not',2),comp(1,2,0,d,2):('atleast',3),comp(3,0,d,3):1,
        comp(1,2,d,3):('not',2),comp(1,2,0,d+3):('not',2),comp(1,2,0,d):0},2,9)
    for name,ch,kind,idx,tgt in [
      ('to U',comp(1,1,0,d,3),'D',0,u),
      ('to HK',comp(1,2,0,d-1,3),'M',0,comp(3,0,d-1,3)),
      ('to V',comp(1,2,d,3),'D',0,comp(2,d,3)),
      ('to even D row',comp(1,2,0,d+3),'D',0,comp(2,0,d+3))]:creply('C3 M '+name,ch,kind,idx,tgt)
    p17('C3 M final deletion P',word(1,2,0,d),14)
    creply('C3 second-zero-removal exclusion',comp(1,1,1,0,d,3),'M',1,mm)
    ps=[comp(1,1,d,0,2),comp(2,0,d,0,2),comp(2,1,d-1,0,2),comp(3,d,0,2),
        comp(2,d+1,0,2),comp(2,1,d,2),comp(2,1,d,0)]
    claims={x:0 for x in ps};claims[comp(2,1,d,0,1)]=('atleast',2)
    table('C3 P terminal-two support',comp(2,1,d,0,2),claims,1,9)
    for num,x in enumerate(ps):p17(f'C3 P support P row {num+1}',cword(x),2)
    creply('C3 P lower bound zero witness',comp(2,1,d,0,1),'drop',0,comp(2,1,d,0))
    creply('C3 P lower bound fixed one witness',comp(2,1,d,0,1),'D',4,comp(2,1,d,0,0))
    c2=comp(1,1,1,0,d,0,2)
    ps2=[comp(1,0,1,0,d,0,2),comp(1,1,0,0,d,0,2),comp(1,1,1,0,d-1,0,2),
         comp(2,1,0,d,0,2),comp(1,1,1,0,d,2),comp(1,1,1,0,d,0)]
    claims={x:0 for x in ps2}
    claims.update({comp(1,1,0,d,0,2):('not',1),comp(1,1,1,0,d,0,1):2,
                   comp(1,2,0,d,0,2):('not',1),comp(1,1,1,d,0,2):('not',1)})
    table('C3 C2 support',c2,claims,1,12)
    for num,x in enumerate(ps2):p17(f'C3 C2 P row {num+1}',cword(x),2)
    creply('C3 C2 fixed one reply',comp(1,1,0,d,0,2),'drop',0,comp(1,1,0,d,0))
    creply('C3 C2 external V reply',comp(1,2,0,d,0,2),'M',0,comp(3,0,d,0,2))
    creply('C3 C2 new P reply',comp(1,1,1,d,0,2),'M',0,comp(2,1,d,0,2))
    d=D;c3=comp(1,1,1,0,d,0,3)
    claims={comp(1,1,0,d,0,3):0,comp(1,0,1,0,d,0,3):('not',2),
        comp(1,1,0,0,d,0,3):('not',2),comp(1,1,1,0,d-1,0,3):('not',2),
        comp(1,1,1,0,d,0,2):1,comp(2,1,0,d,0,3):('not',2),
        comp(1,2,0,d,0,3):('not',2),comp(1,1,1,d,0,3):('not',2),
        comp(1,1,1,0,d,3):('not',2),comp(1,1,1,0,d,0):0}
    table('C3 final theorem d>=5',c3,claims,2,12)
    for name,ch,kind,idx,tgt in [
      ('C1 rectangle',comp(1,0,1,0,d,0,3),'drop',0,comp(1,0,1,0,d,0)),
      ('C rectangle',comp(1,1,0,0,d,0,3),'drop',0,comp(1,1,0,0,d,0)),
      ('C M at d-1',comp(1,1,1,0,d-1,0,3),'D',2,comp(1,1,0,0,d-1,0,3)),
      ('L first',comp(2,1,0,d,0,3),'M',0,comp(3,0,d,0,3)),
      ('L second',comp(1,2,0,d,0,3),'M',0,comp(3,0,d,0,3)),
      ('S M at d+1',comp(1,1,1,d,0,3),'M',2,comp(1,1,d+1,0,3)),
      ('new M short',comp(1,1,1,0,d,3),'M',1,comp(1,2,0,d,3))]:creply('C3 final '+name,ch,kind,idx,tgt)
    p17('C3 final first zero witness',word(1,1,0,d,0,3),14)
    p17('C3 final last zero witness',word(1,1,1,0,d,0),2)
    bound('C3 final C M domain d-1',D-1,4,0);bound('C3 final S M domain d+1',D+1,4,0)
    bound('C3 external L/V domain',DL,3,1)
    prefix_states={(1,0):7,(2,):5,(3,):8,(2,0):2,(3,0):5,(2,1):5,(1,1):10,
       (1,0,1,0):2,(1,1,0,0):10,(1,1,1,0):7,(2,1,0):2,(1,1,0):13,(1,2,0):9}
    for pr,st in prefix_states.items():require(pn17(word(*pr))=={st},'C3 fixed prefix state '+str(pr),state=st)
    for st,fin in {2:4,5:8,7:8,8:5,9:11,10:4,13:15}.items():
        require(power17({st},'E',DL)=={fin},f'C3 odd E-run closure {st}',state=fin)
    for st in [5,7]:require(power17({st},'E',2+2*H)=={5},f'C3 even E-run closure {st}',state=5)
    record('C3 independent chain',order=['fixed inputs and reviewed L/V','two-increment values and I parity',
        'U,V,K odd,M short','P terminal-two','C2','C3 odd d>=5'],new_R_chain_used=False,new_A_chain_used=False,
        d3_C3_claimed=False)

def apref(*items):return word(1,1,1,1,*items)
def af(c,k,q):return apref(c,ones(q),*([0]*k),1)
def am(c,q):return apref(c,ones(q),0,3)
def ae(c,p):return apref(c,ones(p),2,1)
def aj(d,p,s):return apref(d,ones(p),2,ones(s),0,1)
def az(d,p,s):return apref(d,ones(p),0,ones(s),0,1)
def one_step(before,after):
    """Find one explicit symbolic move; no descendants of candidates are explored."""
    matches=[]
    for idx,(v,n) in enumerate(before):
        if n==A(1) and v.lower()>0 and norm(dec(before,idx))==norm(after):matches.append(['D',idx])
        if n==A(1) and v==A(0) and total_count(before[idx+1:]).lower()>=1:
            if norm(zero_successor(before,idx))==norm(after):matches.append(['zero+successor',idx])
        if idx+1<len(before) and n==before[idx+1][1]==A(1):
            if norm(merge(before,idx))==norm(after):matches.append(['M',idx])
    if before[-1][1]==A(1) and norm(drop(before))==norm(after):matches.append(['drop'])
    return matches
def replace_r_with_a(w,shift_h=0):
    assert list(w[:2])==word(3,1)
    def subst(v):return v+dict(v.terms).get('h',0)*shift_h
    return word(1,1,1,1)+[(subst(v),subst(n)) for v,n in w[2:]]

def check_a_prefix():
    c=6+2*H
    for name,a,rest in [('B',c,[ones(Q),0,2]),('M',c,[ones(Q),0,3]),
        ('W',c,[ones(P),2,0]),('E',c,[ones(P),2,1]),('J',D,[ones(P),2,ones(S),0,1]),
        ('X',D,[ones(6+2*K)])]:
        w=apref(a,*rest)
        targets=[word(1,1,a,*rest),word(1,1,a,*rest),word(1,1,0,0,a,*rest),
            word(1,1,0,0,a,*rest),word(3,1,a,*rest),word(3,1,a,*rest),
            word(1,1,a+2,*rest),word(1,1,a+2,*rest)]
        firsts=[lambda w:dec(w,0),lambda w:dec(w,1),lambda w:dec(w,2),lambda w:dec(w,3),
            lambda w:merge(w,0),lambda w:merge(w,1),lambda w:merge(w,2),lambda w:merge(w,3)]
        seconds=[lambda w:dec(w,0),lambda w:dec(w,0),lambda w:dec(w,3),lambda w:dec(w,2),
            lambda w:merge(w,0),lambda w:merge(w,0),lambda w:merge(w,2),lambda w:merge(w,2)]
        for num,(first,second,tgt) in enumerate(zip(firsts,seconds,targets)):
            reply(f'A {name} prefix operation {num+1}',w,first,second,tgt)
    bound('A S even spill',c+2,4,0);bound('A S odd spill',D+2,5,1)
    record('A prefix closure',raw_operations=8,targets=['fixed S','fixed C','reviewed R','fixed S with +2 spill'],
           leading_zero_trimming_checked=True,interface_counted_once=True)

def check_a_common():
    # Independently execute all shared suffix identities AFTER replacing the R
    # prefix by A. This tests legality as well as resulting symbolic tuples.
    chosen=[]
    for name,before,child,target in list(TRACES):
        take=(name.startswith(('M q>=1','M arbitrary','M old-zero','E central','E arbitrary','E last'))
              or (name.startswith('J ') and 'prefix' not in name and not name.startswith('J old-zero merge s=0')))
        if not take:continue
        shift=1 if name.startswith(('M ','E ')) else 0
        b,ch,t=[replace_r_with_a(w,shift) for w in (before,child,target)]
        first=one_step(b,ch);second=one_step(ch,t)
        require(bool(first) and bool(second),'A shared suffix identity '+name,
                parent=show(b),child=show(ch),target=show(t),first=first,reply=second)
        chosen.append(name)
    require(len(chosen)==23,'A shared suffix coverage count',schemas=len(chosen))
    c=6+2*H
    for name,suffix in {
      'B central decrement':[c-1,ones(Q),0,2],
      'B run decrement':[c,ones(I),0,ones(J),0,2],
      'B central merge':[c+1,ones(Q),0,2],
      'B run pair merge':[c,ones(I),2,ones(J),0,2],
      'B zero merge':[c,ones(Q),2],
      'B final deletion':[c,ones(Q),0],
      'NN central decrement':[c-1,ones(P),2,0],
      'NN run decrement':[c,ones(I),0,ones(J),2,0],
      'NN 2 decrement':[c,ones(P),1,0],
      'NN central merge empty run':[c+2,0],
      'NN central merge positive run':[c+1,ones(P),2,0],
      'NN run pair merge':[c,ones(I),2,ones(J),2,0],
      'NN run/2 merge':[c,ones(P),3,0],
      'NN zero merge and deletion':[c,ones(P),2],
    }.items():p17('A suffix P '+name,apref(*suffix),2)
    same('A B final decrement fixed F',dec(apref(c,ones(Q),0,2),7),af(c,1,Q))
    w=apref(c,0,3)
    same('A M0 central reply C3',dec(dec(w,4),3),word(1,1,1,0,c-1,0,3))
    for idx in [4,5]:same(f'A M0 zero merge row reply {idx}',drop(merge(w,idx)),apref(c))
    same('A M0 final decrement B',dec(w,6),apref(c,0,2))
    p17('A M0 final deletion P',drop(w),2)
    bound('A M0 C3 lower endpoint',c-1,5,1)
    same('A terminal-three empty run row reply',drop(apref(c,3)),apref(c))
    same('A terminal-three positive run M reply',dec(apref(c,ones(P),1,3),6),am(c,P))
    same('A E distinguished decrement fixed exclusion',dec(ae(c,P),6),apref(c,ones(P+2)))
    same('A E distinguished merge M exclusion',merge(ae(c,P),6),apref(c,ones(P),3))
    p17('A E deletion P',drop(ae(c,P)),2)
    same('A E decrement NN witness',dec(ae(c,P),7),apref(c,ones(P),2,0))
    record('A M/E domain restriction',central='6+2h',c4_positive_run_not_claimed=True,
           E0='fixed even c>=4; only c>=6 extended',NN='P suffixes plus paired SG-1 prefix replies')

def check_a_j_and_x():
    # Modified J zero-removal rules; all other J identities were executed after
    # prefix substitution in check_a_common, with exactly the same domains.
    w=apref(D,2,0,1)
    for idx in [5,6]:reply(f'A J zero removal s=p=0 edge {idx}',w,lambda w,idx=idx:merge(w,idx),
                         lambda w:dec(w,4),ae(D-1,0))
    w=apref(D,1,ones(P),2,0,1)
    for idx in [7,8]:reply(f'A J zero removal s=0 p>0 edge {idx}',w,lambda w,idx=idx:merge(w,idx),
                         lambda w:merge(w,4),ae(D+1,P))
    bound('A J p0 fixed E domain',D-1,4,0);bound('A J positive p new E domain',D+1,6,0)
    p17('A J deletion zero witness',drop(aj(D,P,S)),2)
    suffix_one=word(D,ones(P),2,ones(S),0,0)
    require(length(suffix_one)==D+2*P+2*S+6 and length(suffix_one).parity()==1,
            'A J restricted protected-ends SG1 suffix hypotheses',initial='EEE',terminal='NNN',
            source='fixed Four I.1 restricted A lift',length=str(length(suffix_one)))
    record('A J base and induction',base='p=s=0 complete F/E0 replies; no recursive J target',
           measure='p+s',recursive_change=-1,forbidden_E4_positive_run=False)
    n=6+2*K;x=apref(D,ones(n))
    same('A X central decrement fixed exclusion',dec(x,4),apref(D-1,ones(n)))
    same('A X central interface fixed exclusion',merge(apref(D,1,ones(n-1)),4),apref(D+1,ones(n-1)))
    w=apref(D,ones(n-1),1)
    same('A X final decrement old Y',dec(w,6),apref(D,ones(n-1),0))
    p17('A X final deletion P',drop(w),2)
    w=apref(D,ones(n-2),1,1)
    reply('A X zero child r=1 fixed F',w,lambda w:dec(w,6),lambda w:dec(w,4),af(D-1,1,n-2))
    w=apref(D,ones(P),1,ones(S),1,1)
    reply('A X zero child r>=2 fixed Z',w,lambda w:dec(w,6),lambda w:dec(w,8),az(D,P,S))
    w=apref(D,1,1,ones(n-2))
    reply('A X pair child p=0 earlier strip shifted d',w,lambda w:merge(w,5),lambda w:merge(w,4),apref(D+2,ones(n-2)))
    w=apref(D,1,ones(n-4),1,1,1)
    reply('A X pair child r=1 new E upward spike',w,lambda w:merge(w,7),lambda w:merge(w,4),ae(D+1,n-4))
    w=apref(D,1,ones(P),1,1,ones(S),1,1)
    reply('A X pair child p>=1 r>=2 J',w,lambda w:merge(w,7),lambda w:dec(w,9),aj(D,1+P,S))
    w=apref(D,ones(n-2),1,1)
    reply('A X pair child r=0 earlier strip same d',w,lambda w:merge(w,6),drop,apref(D,ones(n-2)))
    bound('A X earlier n stage',n-2,4,0);bound('A X shifted odd central parameter',D+2,5,1)
    bound('A X E central domain',D+1,6,0);bound('A X E run n-4',n-4,0)
    require((n-2).constant==4 and n-(n-2)==A(2),'A X exact n6 induction endpoint',old_n4_reproved=False)
    require(2*n+2+8==2*n+10,'A X exhaustive operation count',raw=str(2*n+10),n6_raw=22)
    record('A X disjoint complete pair partition',
       classes=['p=0','r=0','r=1','p>=1 and r>=2'],relation='p+r=n-2>=4',
       zero_classes=['r=0','r=1','r>=2'],zero_relation='p+r=n-1',
       counts='8 prefix + (n+1) suffix decrements + n suffix merges + final deletion',
       duplicate_children=False)
    # Five leading ones corollary; only the move and domains are new, not a new
    # X value at n=2 or n=4. Those two bases remain fixed accepted statements.
    npos=2+2*K;w=word(1,1,1,1,1,C,ones(npos))
    same('A X five-left-one even-spike exclusion reply',merge(w,4),apref(C+1,ones(npos)))
    bound('five-left-one target odd central',C+1,5,1)
    record('A final acyclic scope',order=['fixed','L/V','R and independent C3','A B','A M','A NN','A E(c>=6)','A J','A X'],
       theorem='X_d(4,n)=2 for odd d>=5 and even n>=6; union fixed n2,n4 yields positive even n',
       consequence='X_c(5,n)!=2 for even c>=4 and positive even n',
       general_Q_not_claimed=True,d3_larger_n_not_claimed=True,staircase_not_claimed=True)

def extra_provenance(args):
    global FULL_TRANS
    for path,expected in [(args.a_short,A_SHORT_SHA),(args.a_proof,A_SHA)]:
        data=path.read_bytes();actual=hashlib.sha256(data).hexdigest()
        require(actual==expected,'author A handoff hash '+path.name,sha256=actual)
    for path,expected in EXTRA_SOURCES.items():
        data=subprocess.check_output(['git','-C',str(args.repo),'show',HEAD+':'+path]);actual=hashlib.sha256(data).hexdigest()
        require(actual==expected,'A fixed blob hash '+path,sha256=actual)
        if path.endswith('.py'):
            tree=ast.parse(data.decode())
            found=[ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
                and any(isinstance(t,ast.Name) and t.id=='TRANSITIONS' for t in n.targets)]
            assert len(found)==1 and len(found[0])==17
            FULL_TRANS=found[0]
            record('fixed DFA read-only constants',method='AST literal extraction only; no execution or import',states=17)
        if path.endswith('FIRST_LEFT_MERGE.md'):
            require('G(L_d)=1 for L_d=(2,1,d,0,0)' in data.decode(),'C3 exact fixed First intermediate lemma anchor')

def provenance(repo,l_path,r_path):
    def git(*args):return subprocess.check_output(['git','-C',str(repo),*args])
    require(git('rev-parse','HEAD').decode().strip()==HEAD,'fixed HEAD',head=HEAD)
    require(not git('status','--porcelain').strip(),'read-only checkout clean')
    texts={}
    for path,expected in SOURCES.items():
        data=git('show',HEAD+':'+path);actual=hashlib.sha256(data).hexdigest()
        require(actual==expected,'fixed blob hash '+path,sha256=actual)
        texts[path]=data.decode()
    for path,expected in [(l_path,L_SHA),(r_path,R_SHA)]:
        data=path.read_bytes();actual=hashlib.sha256(data).hexdigest()
        require(actual==expected,'author handoff hash '+path.name,sha256=actual)
    # These frozen source anchors bind the manually read exact-domain inputs.
    anchors={
      'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':['For even $c\\ge4$ and $q\\ge0$',
         'G(B_c(q))=1','G(M_c(q))=2','## 8.','| 8 | 5 | 5 |'],
      'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':['G(2,0,e,0)=2 for odd e>=3.',
         'Thus G(W_e)=2 for every odd e>=3.','### 5. R-prefix F is fully proved'],
      'research/CRIM4_Q_R_SHORT_REPLACEMENTS.md':['G(3,0,c,3)=2','c\\ge2\\text{ even}'],
      'research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md':['## 4. The even-spike auxiliary lifts','### 5.2 J',
         'd\\ge5\\text{ odd},\\ n\\ge4\\text{ even}'],
      'research/CRIM4_Q_DC_PREFIX_X_STRIPS.md':['### 2.2 B has value one','### 2.3 M has value two',
         '## 4. The E lift','## 5. The J lift','## 7. Complete strip theorem'],
      'research/CRIM4_Q_FOUR_LEFT_TWO_GAPS.md':['P\\in\\{D,R,C,A\\}', 'p,q\\ge0'],
      'research/CRIM4_Q_R_FOUR_RIGHT_ONES.md':['## 4. All fourteen immediate children','## 5. The short J theorem','## 6. The short E theorem'],
    }
    for path,needles in anchors.items():
        require(all(s in texts[path] for s in needles),'fixed exact-domain source anchors '+path)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--repo',type=pathlib.Path,required=True)
    ap.add_argument('--proof',type=pathlib.Path,required=True,help='frozen full R draft')
    ap.add_argument('--l-proof',type=pathlib.Path,required=True);ap.add_argument('--out',type=pathlib.Path,required=True)
    ap.add_argument('--a-short',type=pathlib.Path,help='frozen C3 short replacement draft')
    ap.add_argument('--a-proof',type=pathlib.Path,help='frozen full A strip draft')
    args=ap.parse_args();provenance(args.repo,args.l_proof,args.proof)
    assert bool(args.a_short)==bool(args.a_proof),'Supply both --a-short and --a-proof, or neither.'
    if args.a_short:extra_provenance(args)
    for fcheck in [check_l,check_prefix,check_b_and_nn,check_exclusions,check_m,check_e,check_j,check_x,check_counts]:fcheck()
    record('acyclic assembled theorem order',order=['fixed inputs','V','L','even exclusion','B','M0','M q induction',
        'terminal-three exclusion','NN','E p induction from fixed E0','J sum induction from fixed J00','X n induction from fixed n4'],
        new_A_claim=False,full_Q_claim=False)
    if args.a_short:
        for fcheck in [check_a_short,check_a_prefix,check_a_common,check_a_j_and_x]:fcheck()
    script_sha=hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()
    payload={'verdict':'APPROVE stated L/R/C3/A theorem domains' if args.a_short else 'APPROVE stated L and full R theorem domains','severity':{'P0':0,'P1':0,'P2':0},
        'head':HEAD,'L_sha256':L_SHA,'R_sha256':R_SHA,'checker_sha256':script_sha,
        'method':'unbounded affine identities and exact finite DFA closures; source theorems are accepted fixed inputs',
        'not_done':['SG recursion','game-tree expansion','parameter grids','old tests/certificates','old n=4 reproving','CI'],
        'observations':OBS}
    if args.a_short:payload.update(C3_sha256=A_SHORT_SHA,A_sha256=A_SHA)
    args.out.mkdir(parents=True,exist_ok=True)
    path=args.out/'observations.json';path.write_text(json.dumps(payload,indent=2,sort_keys=True)+'\n')
    print('APPROVE: L odd d>=3 and R strip odd d>=5, even n>=6 (fixed n=4 input).')
    print(f'Observations: {len(OBS)}; P0=0 P1=0 P2=0.')
    print('V/L: 8 raw operations, 6 distinct children, exact all-h collision and DFA checks.')
    print('R: universal run-split replies, finite DFA closures, zero boundaries, exact domain bounds, acyclic order.')
    if args.a_short:
        print('APPROVE C3 odd d>=5 and full A strip odd d>=5, even n>=6; fixed n2/n4 give all positive even n.')
        print('C3: complete affine one-step mex tables, legal trimming, all-h collisions, fixed 17-state DFA closure.')
        print('A: eight prefix operations, c>=6 M/E, altered J s=0 and X boundary replies, n6 -> fixed n4.')
    print('No SG recursion, game tree, parameter grid, old checker/certificate, n=4 reproof, or CI executed.')
    print('checker_sha256='+script_sha)
    print('observations_sha256='+hashlib.sha256(path.read_bytes()).hexdigest())

if __name__=='__main__':main()
