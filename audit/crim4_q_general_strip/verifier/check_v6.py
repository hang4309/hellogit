#!/usr/bin/env python3
"""Independent symbolic proof obligations; no SG evaluator or sampled grid.
Usage: python check_v6.py --repo REPO --proof-l L --proof-r R
                         --proof-c3 C3 --proof-a A --out OUT_DIR
All free variables below range over the nonnegative integers.  Runs remain
compressed.  Structural case partitions enumerate move *types*, not positions.
"""
from __future__ import annotations
import argparse, ast, hashlib, itertools, json, subprocess
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

HEAD = '51e8d15167099ac50de40762d6ab717c0592960a'
LH = '66ca70e33b3f8827f0c1a1bd68ac12c246e71de670360a294f78ce3744b2b36b'
RH = 'c72cee21773b4e985ebb0dda19e3b12c5d081607a9ef3f2a6fe6faf21d43c8eb'
C3H = '17188c28dc388f320249b8ab850ddef6279e0afbafc788582a5f6a8093ee41d8'
AH = '64e67336cd400a1a92a5cc72fe11aa547d2c510b3412484b1dec62429db469b5'
SOURCES = {
 'HANDOFF.md':'af252346fbb29d39d71f48002f9f0c6eab7143aedf0b1dffbd45cf3f1e39b9a7',
 'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':'9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
 'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md':'8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1',
 'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
 'CRIM4_Q_DC_PREFIX_X_STRIPS.md':'e9971dfa4d6a519c3337f92ab5ca858f82d3c5a66ef0d40566271a808ce27ccf',
 'CRIM4_Q_FOUR_LEFT_TWO_GAPS.md':'123ec6148083ada4af4b1b15d160027b31175b3b7eeca7fcdd7c4456d9e55a96',
 'CRIM4_Q_R_SHORT_REPLACEMENTS.md':'0dfd7590f0311656dbbdbfd155fad7b82177a350ecc77bfb89e5489b4599de91',
 'CRIM4_Q_R_FOUR_RIGHT_ONES.md':'61a4b86341226b55961f5a11fa519b7424577c3a3bfcd22c3ea6f988b6b91e6d',
 'CRIM4_Q_TERMINAL_TWO_SUPPORT.md':'63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f',
 'CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md':'2da770257b61926ac3518d2f1a475204778395ef75dd502443b0885d4c69e33f',
 'CRIM4_Q_FIRST_LEFT_MERGE.md':'8b5e83a54f9a343a70f56cdedcabc22eb7d27a097023e1c886658c52ea764617',
 'CRIM4_Q_LEFT_ZERO_C_REPLY.md':'0afa86c6772847d0ad2301007e89831c67b931c30282121686f103f1b3e41055',
 'CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md':'ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9',
 'CRIM4_Q_FOUR_LEFT_V4_CLOSURE.md':'bf7aaba74a44c1c72601e6da75cb69e1a5e104e6b4bb405aee1f93d31ea922d6',
 'CRIM4_Q_FOUR_LEFT_BASE_D3.md':'d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd',
 'CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md':'4d5c87a883f4c8adb4708cb36489ce093af4ed2e83cbce2b89857a63be6db3d1',
 'crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
}

@dataclass(frozen=True)
class A:
    c: int = 0
    terms: tuple = ()
    def __add__(self, other):
        other = aa(other); d = dict(self.terms)
        for k,v in other.terms: d[k] = d.get(k,0) + v
        return A(self.c+other.c, tuple(sorted((k,v) for k,v in d.items() if v)))
    __radd__ = __add__
    def __neg__(self): return A(-self.c,tuple((k,-v) for k,v in self.terms))
    def __sub__(self,o): return self + (-aa(o))
    def __rsub__(self,o): return aa(o) - self
    def __mul__(self,n):
        assert isinstance(n,int)
        return A(self.c*n,tuple((k,v*n) for k,v in self.terms if v*n))
    __rmul__ = __mul__
    def __str__(self):
        return str(self.c)+''.join(('+' if v>0 else '')+str(v)+'*'+k for k,v in self.terms)

def aa(x): return x if isinstance(x,A) else A(x)
def var(s): return A(0,((s,1),))

@dataclass(frozen=True)
class Env:
    lower: tuple = ()
    parity: tuple = ()
    def ge(self,x,k=0):
        x=aa(x)
        if x.c>=k and all(v>=0 for _,v in x.terms): return True
        for f,b in self.lower:
            z=x-f
            if z.c+b>=k and all(v>=0 for _,v in z.terms): return True
        return False
    def mod2(self,x):
        x=aa(x)
        if all(v%2==0 for _,v in x.terms): return x.c%2
        for f,b in self.parity:
            z=x-f
            if all(v%2==0 for _,v in z.terms): return (z.c+b)%2
        return None

@dataclass(frozen=True)
class Atom:
    x: A
    label: str=''
@dataclass(frozen=True)
class Run:
    x: A
    label: str=''

def at(x,label=''): return Atom(aa(x),label)
def run(x,label=''): return Run(aa(x),label)
def clean(w): return [b for b in w if not isinstance(b,Run) or b.x!=A()]
def norm(w):
    out=[]
    for b in clean(w):
        kind='r' if isinstance(b,Run) or b.x==A(1) else 'a'
        x=b.x if isinstance(b,Run) or kind=='a' else A(1)
        if kind=='r' and out and out[-1][0]=='r': out[-1]=('r',out[-1][1]+x)
        else: out.append((kind,x))
    return tuple(out)
def fixed_distinct(words,e):
    groups={norm(w):w for w in words}
    for a,b in itertools.combinations(groups.values(),2):
        if len(a)!=len(b): continue
        assert all(isinstance(x,Atom) for x in a+b)
        assert any(e.ge(x.x-y.x,1) or e.ge(y.x-x.x,1) for x,y in zip(a,b)),('possible coincident children',a,b)
    return len(groups)
def same(w,z): assert norm(w)==norm(z), (norm(w),norm(z))
def idx(w,label):
    hits=[i for i,b in enumerate(w) if b.label==label]
    assert len(hits)==1,(label,w)
    return hits[0]
def dec(w,i,e):
    w=list(w); b=w[i]
    assert isinstance(b,Atom) and e.ge(b.x,1),('illegal decrement',b)
    w[i]=at(b.x-1,'!')
    while w and isinstance(w[0],Atom) and w[0].x==A(): w.pop(0)
    return w
def merge(w,i,e):
    w=list(w); a,b=w[i:i+2]
    assert isinstance(a,Atom) and isinstance(b,Atom),('nonadjacent merge',a,b)
    assert e.ge(a.x) and e.ge(b.x)
    return w[:i]+[at(a.x+b.x,'!')]+w[i+2:]
def drop(w,e):
    assert w and isinstance(w[-1],Atom)
    return list(w[:-1])
def expand(w,i,side,e):
    w=list(w); b=w[i]
    if isinstance(b,Atom): return w,i
    assert e.ge(b.x,1),('unproved nonempty run',b)
    rest=run(b.x-1,b.label+':rest'); one=at(1,b.label+':edge')
    repl=[one,rest] if side=='first' else [rest,one]
    w=clean(w[:i]+repl+w[i+1:])
    return w,idx(w,one.label)
def merge_next(w,i,e):
    w,j=expand(w,i+1,'first',e)
    assert j==i+1
    return merge(w,i,e)
def from_end(w,k,e):
    w=list(w); i=len(w)-1; left=k
    while left:
        w,i=expand(w,i,'last',e)
        left-=1
        if left: i-=1
    return w,i
def dec_end(w,k,e):
    w,i=from_end(w,k,e); return dec(w,i,e)

R=[at(3,'r3'),at(1,'r1')]
S=[at(1),at(1)]
D=[at(2),at(0)]
AP=[at(1,'a'+str(i)) for i in range(4)]
C=[at(1),at(1),at(0),at(0)]
def family(f,p,pref=R):
    a=p.get('c',p.get('d'))
    w=[at(a,'head')]
    if f in ('B','M'): w += [run(p['q'],'q'),at(0,'zero'),at(2 if f=='B' else 3,'last')]
    elif f=='E': w += [run(p['p'],'p'),at(2,'two'),at(1,'last')]
    elif f=='W': w += [run(p['p'],'p'),at(2,'two'),at(0,'last')]
    elif f=='J': w += [run(p['p'],'p'),at(2,'two'),run(p['s'],'s'),at(0,'zero'),at(1,'last')]
    elif f=='X': w += [run(p['n'],'n')]
    elif f=='F': w += [run(p['q'],'q')]+[at(0) for _ in range(p['k'])]+[at(1)]
    elif f=='Z': w += [run(p['p']),at(0),run(p['q']),at(0),at(1)]
    else: raise AssertionError(f)
    return clean(list(pref)+w)

@dataclass
class Move:
    family: str
    tag: tuple
    parent: list
    child: list
    p: dict
    e: Env
    split: tuple=()

def env_for(f,p):
    return Env(((p['n'],6),),((p['n'],0),)) if f=='X' else Env()

def generated_moves(f,p,pref=R,split_left=False):
    """All scalar decrements, arbitrary run sites/pairs, block boundaries,
    and final deletion.  Empty/nonempty runs are split by the caller.
    A marked run site is partitioned by its remaining right length.
    X further distinguishes right length 0,1,>=2, as its replies require.
    """
    base=family(f,p,pref); e=env_for(f,p)
    for i,b in enumerate(base):
        if isinstance(b,Atom):
            if e.ge(b.x,1): yield Move(f,('dec',b.label),base,dec(base,i,e),p,e)
        else:
            rights=[A(),A(1),2+var(b.label+'R')] if f=='X' else [A(),1+var(b.label+'R')]
            for right in rights:
                left=var(b.label+'L'); pp=dict(p); pp[b.label]=left+right+1; ee=env_for(f,pp)
                marked=clean(base[:i]+[run(left,b.label+'L'),at(1,'site'),run(right,b.label+'R')]+base[i+1:])
                yield Move(f,('run',b.label),marked,dec(marked,idx(marked,'site'),ee),pp,ee,(left,right))
            rights=[A(),A(1),2+var(b.label+'R')] if f=='X' else [var(b.label+'R')]
            lefts=[A(),1+var(b.label+'L')] if split_left else [var(b.label+'L')]
            for left,right in itertools.product(lefts,rights):
                pp=dict(p); pp[b.label]=left+right+2; ee=env_for(f,pp)
                if any(not x.terms and x.c<bound for x,bound in ee.lower): continue
                marked=clean(base[:i]+[run(left,b.label+'L'),at(1,'siteA'),at(1,'siteB'),run(right,b.label+'R')]+base[i+1:])
                yield Move(f,('pair',b.label),marked,merge(marked,idx(marked,'siteA'),ee),pp,ee,(left,right))
    for i in range(len(base)-1):
        a,b=base[i:i+2]; tag=('merge',a.label,b.label)
        w,ii=expand(base,i,'last',e)
        w,jj=expand(w,ii+1,'first',e)
        assert jj==ii+1
        yield Move(f,tag,w,merge(w,ii,e),p,e)
    w,i=from_end(base,1,e)
    yield Move(f,('drop','last'),w,drop(w,e),p,e)

# The four-state fragment is copied from the independently read fixed Old
# source, not from any author/reviewer checker.  Only finite-state orbits run.
TRANS={'E':{2:4,4:2,5:8,8:5},'N':{2:5,4:8,5:2,8:5}}
ACCEPT={2,4}
FULL_ROWS=((1,0),(2,3),(4,5),(6,7),(2,8),(8,2),(9,10),(8,3),(5,5),(11,12),(1,13),(9,14),(15,9),(15,10),(16,12),(12,12),(14,9))
FULL_TRANS={t:{i:row[j] for i,row in enumerate(FULL_ROWS)} for j,t in enumerate('EN')}
FULL_ACCEPT={0,1,2,4,10,14,16}
def letters(st,word,table=TRANS):
    for t in word: st={table[t][s] for s in st}
    return st
def power(st,word,n,e,table=TRANS):
    assert e.ge(n),('negative word power',n)
    def repeat(s,k):
        for _ in range(k): s=letters(s,word,table)
        return s
    def closure(s,k):
        allstates=set(s)
        while True:
            more=repeat(allstates,k)
            if more<=allstates: return allstates
            allstates |= more
    # A parity constraint is sufficient even when a run was split into
    # independently arbitrary left/right parts.
    parity=e.mod2(n)
    if parity is not None and any(v%2 for _,v in n.terms):
        return closure(repeat(st,parity),2)
    assert n.c>=0 and all(v>=0 for _,v in n.terms)
    st=repeat(st,n.c)
    for _,v in n.terms: st=closure(st,v)
    return st
def dfa(w,e):
    w=clean(w); assert isinstance(w[0],Atom) and e.ge(w[0].x,2)
    st={2}
    for i,b in enumerate(w):
        if isinstance(b,Run): st=power(st,'EN',b.x,e)
        else:
            st=power(st,'E',b.x-(2 if i==0 else 0),e)
            st=letters(st,'N')
    return st
def pvalue(w,e):
    st=dfa(w,e); assert st<=ACCEPT,('not a P certificate',st,norm(w)); return 0
def full_dfa(w,e):
    st={0}
    for b in clean(w):
        if isinstance(b,Run): st=power(st,'EN',b.x,e,FULL_TRANS)
        else:
            st=power(st,'E',b.x,e,FULL_TRANS)
            st=letters(st,'N',FULL_TRANS)
    return st
def full_pvalue(w,e):
    st=full_dfa(w,e); assert st<=FULL_ACCEPT,('not a full-DFA P certificate',st,norm(w)); return 0
def length(w): return sum((2*b.x if isinstance(b,Run) else b.x+1 for b in w),A())
def protected_one(w,e):
    assert isinstance(w[0],Atom) and e.ge(w[0].x,3)
    assert len(w)>=2 and all(isinstance(b,Atom) and b.x==A() for b in w[-2:])
    assert e.mod2(length(w))==1
    return 1

COUNTS=Counter(); DEPENDENCIES=set(); WITNESSES={}; OBLIGATIONS=[]
def record(stage,tag,value):
    COUNTS[stage]+=1; WITNESSES.setdefault(stage,set()).add(value)
    OBLIGATIONS.append({'stage':stage,'type':list(tag),'certificate':value})
def dom(f,p,e):
    if f in ('B','M','E','W'):
        assert e.ge(p['c'],4) and e.mod2(p['c'])==0
    elif f in ('J','X','Z'):
        assert e.ge(p['d'],5) and e.mod2(p['d'])==1
    elif f=='F':
        a=p.get('c',p.get('d'))
        assert (p['k']==1 and e.ge(a,4) and e.mod2(a)==0) or (p['k']==2 and e.ge(a,5) and e.mod2(a)==1)
    for key in ('p','q','s'):
        if key in p: assert e.ge(p[key]),('negative run',key,p[key])
    if f=='X': assert e.ge(p['n'],4) and e.mod2(p['n'])==0
def claim(w,f,p,e,pref=R): same(w,family(f,p,pref)); dom(f,p,e)
def use(stage,dep): DEPENDENCIES.add((stage,dep))
def earlier(m,p):
    key={'M':'q','E':'p','J':None,'X':'n'}[m.family]
    old=m.p['p']+m.p['s'] if key is None else m.p[key]
    new=p['p']+p['s'] if key is None else p[key]
    assert old-new==A(2 if m.family=='X' else 1),('nondecreasing induction',old,new)
    dom(m.family,p,m.e)

def prefix(m,stage):
    t=m.tag; w=m.child; e=m.e; p=m.p; f=m.family
    same(m.parent,family(f,p)); dom(f,p,e)
    if t==('dec','r3'):
        z=dec(w,idx(w,'!'),e); pref=S; pp=p
    elif t==('dec','r1'):
        z=dec(w,idx(w,'r3'),e); pref=D; pp=p
    elif t==('merge','r3','r1'):
        z=merge_next(w,idx(w,'!'),e); pref=[]; pp=dict(p)
        key='c' if 'c' in p else 'd'; pp[key]=p[key]+4
    elif t==('merge','r1','head'):
        z=merge(w,idx(w,'r3'),e); pref=[]; pp=dict(p)
        key='c' if 'c' in p else 'd'; pp[key]=p[key]+4
    else: return False
    claim(z,f,pp,e,pref); use(stage,'fixed bare/S/D '+f)
    record(stage,t,'avoids '+str(1 if f=='B' else 2))
    return True

def even_exclusion(w,c,b,e,stage):
    same(w,R+[at(c),run(b)]); assert e.ge(c,4) and e.mod2(c)==0 and e.ge(b,1)
    if b==A(1):
        z=dec(w,1,e); same(z,[at(3),at(0),at(c),at(1)])
        assert e.ge(c,2); use(stage,'fixed U')
    else:
        assert e.ge(b,2)
        z=dec_end(w,2,e); claim(z,'F',{'c':c,'q':b-2,'k':1},e); use(stage,'fixed R F')
    return 'avoids 2'
def three_exclusion(w,c,p,e,stage):
    same(w,R+[at(c),run(p),at(3)]); assert e.ge(c,4) and e.mod2(c)==0
    if p==A():
        z=dec(w,1,e); same(z,[at(3),at(0),at(c),at(3)]); use(stage,'fixed K')
    else:
        assert e.ge(p,1); z=dec_end(w,2,e)
        claim(z,'M',{'c':c,'q':p-1},e); use(stage,'R M')
    return 'avoids 2'

def l_proof():
    d=3+2*var('D'); e=Env(); distinct={}
    # Generic legal operation generation on fixed coordinate words.
    for tail,stage in ((2,'V'),(3,'L')):
        w=[at(3,'a'),at(0,'z1'),at(d,'d'),at(0,'z2'),at(tail,'t')]
        moves=[]
        for i,b in enumerate(w):
            if e.ge(b.x,1): moves.append((('dec',i),dec(w,i,e)))
        moves += [(('merge',i),merge(w,i,e)) for i in range(4)]
        moves += [(('drop',4),drop(w,e))]
        assert len(moves)==8
        distinct[stage]=fixed_distinct([x for _,x in moves],e); assert distinct[stage]==6
        for tag,x in moves:
            if tail==2:
                if tag==('dec',4):
                    same(x,[at(3),at(0),at(d),at(0),at(1)])
                    assert e.ge(d,3) and e.mod2(d)==1; use('V','fixed W'); value=2
                else: value=pvalue(x,e)
            elif tag==('dec',0):
                z=drop(x,e); same(z,[at(2),at(0),at(d),at(0)])
                assert e.ge(d,3) and e.mod2(d)==1; use('L','fixed D rectangle'); value='avoids 2'
            elif tag==('dec',2):
                z=merge(x,2,e); same(z,[at(3),at(0),at(d-1),at(3)])
                assert e.ge(d-1,2) and e.mod2(d-1)==0; use('L','fixed K'); value='avoids 2'
            elif tag==('dec',4):
                same(x,[at(3),at(0),at(d),at(0),at(2)]); use('L','V'); value=1
            elif tag in (('merge',0),('merge',1)):
                z=merge(x,0,e); claim(z,'M',{'c':d+3,'q':A()},e,[])
                use('L','fixed bare M'); value='avoids 2'
            elif tag in (('merge',2),('merge',3)):
                z=dec(x,2,e); same(z,[at(3),at(0),at(d-1),at(3)])
                assert e.ge(d-1,2) and e.mod2(d-1)==0; use('L','fixed K'); value='avoids 2'
            else: value=pvalue(x,e)
            record(stage,tag,value)
    assert WITNESSES['V']=={0,2}
    assert WITNESSES['L']=={0,1,'avoids 2'}
    return distinct

def nn_witness():
    c=4+2*var('C'); p=var('p'); e=Env()
    w=clean(R+[at(c),run(p),at(2),at(0)])
    assert length(w)==c+2*p+11 and e.mod2(length(w))==1
    assert w[0].x==A(3) and w[-1].x==A() and w[-2].x==A(2)
    # Any other single-letter deletion preserves EE / NN and has even
    # length. No trimming is possible because those endpoints survive.
    assert e.mod2(length(w)-1)==0
    x=drop(w,e); pvalue(x,e)
    same(merge(w,len(w)-2,e),x)
    record('NN witness',('all protected letter deletions',),0)
    record('NN witness',('two exceptional terminal N deletions',),0)

def bm(m):
    f=m.family; stage='R '+f; t=m.tag; p=m.p; e=m.e; w=m.child; c=p['c']; q=p['q']
    if prefix(m,stage): return
    if f=='B':
        if t==('dec','last'):
            claim(w,'F',{'c':c,'q':q,'k':1},e); use(stage,'fixed R F'); value=2
        else: value=pvalue(w,e)
        record(stage,t,value); return
    if t==('drop','last'): value=pvalue(w,e)
    elif t==('dec','last'):
        claim(w,'B',{'c':c,'q':q},e); use(stage,'R B'); value=1
    elif q==A():
        if t==('dec','head'):
            z=dec(w,idx(w,'r1'),e)
            same(z,[at(3),at(0),at(c-1),at(0),at(3)])
            assert e.ge(c-1,3) and e.mod2(c-1)==1; use(stage,'L')
        else:
            assert t in (('merge','head','zero'),('merge','zero','last'))
            z=dec(w,idx(w,'r1'),e); same(z,[at(3),at(0),at(c),at(3)])
            assert e.ge(c,2) and e.mod2(c)==0; use(stage,'fixed K')
        value='avoids 2'
    else:
        if t in (('dec','head'),('run','q')): z=merge_next(w,idx(w,'!'),e)
        elif t in (('merge','head','q'),('pair','q')): z=dec(w,idx(w,'!'),e)
        else:
            assert t in (('merge','q','zero'),('merge','zero','last'))
            z=dec_end(w,2,e)
        pp={'c':c,'q':q-1}; claim(z,'M',pp,e); earlier(m,pp); value='avoids 2'
    record(stage,t,value)

def e_proof(m):
    stage='R E'; t=m.tag; p=m.p; e=m.e; w=m.child; c=p['c']; k=p['p']
    if prefix(m,stage): return
    if t==('drop','last'): value=pvalue(w,e)
    elif t==('dec','last'):
        same(w,clean(R+[at(c),run(k),at(2),at(0)])); use(stage,'NN witness'); value=1
    elif t==('dec','two'): value=even_exclusion(w,c,k+2,e,stage)
    elif t==('merge','two','last'): value=three_exclusion(w,c,k,e,stage)
    else:
        if t in (('dec','head'),('run','p')): z=merge_next(w,idx(w,'!'),e)
        else:
            assert t in (('merge','head','p'),('pair','p'),('merge','p','two'))
            z=dec(w,idx(w,'!'),e)
        pp={'c':c,'p':k-1}; claim(z,'E',pp,e); earlier(m,pp); value='avoids 2'
    record(stage,t,value)

def j_proof(m):
    stage='R J'; t=m.tag; p=m.p; e=m.e; w=m.child; d=p['d']; a=p['p']; b=p['s']
    if prefix(m,stage): return
    if t==('drop','last'):
        assert length(w)==d+2*a+2*b+11; value=pvalue(w,e)
    elif t==('dec','last'):
        assert length(w)==d+2*a+2*b+12; value=protected_one(w,e)
    elif t==('dec','two'):
        z=dec_end(w,3,e); claim(z,'F',{'d':d,'q':a+b,'k':2},e)
        use(stage,'fixed R F'); value='avoids 2'
    elif t in (('dec','head'),('merge','head','two')) and a==A():
        z=merge_next(w,idx(w,'!'),e) if t[0]=='dec' else dec(w,idx(w,'!'),e)
        claim(z,'F',{'c':d+1,'q':b,'k':1},e); use(stage,'fixed R F'); value='avoids 2'
    elif t in (('merge','two','zero'),('merge','s','zero'),('merge','zero','last')):
        if b==A():
            z=dec(w,idx(w,'head'),e); claim(z,'E',{'c':d-1,'p':a},e); use(stage,'R E')
        else:
            z=dec_end(w,2,e); pp={'d':d,'p':a,'s':b-1}; claim(z,'J',pp,e); earlier(m,pp)
        value='avoids 2'
    else:
        if t in (('dec','head'),('run','p'),('run','s')): z=merge_next(w,idx(w,'!'),e)
        else:
            assert t in (('pair','p'),('pair','s'),('merge','head','p'),('merge','p','two'),('merge','two','s'))
            z=dec(w,idx(w,'!'),e)
        reduced='s' if t in (('run','s'),('pair','s'),('merge','two','s')) else 'p'
        pp=dict(p); pp[reduced]=p[reduced]-1; claim(z,'J',pp,e); earlier(m,pp); value='avoids 2'
    record(stage,t,value)

def x_proof(m):
    stage='R X'; t=m.tag; p=m.p; e=m.e; w=m.child; d=p['d']; n=p['n']
    if prefix(m,stage): return
    if t==('drop','last'): value=pvalue(w,e)
    elif t==('dec','head'): value=even_exclusion(w,d-1,n,e,stage)
    elif t==('merge','head','n'): value=even_exclusion(w,d+1,n-1,e,stage)
    elif t==('run','n'):
        a,b=m.split
        if b==A():
            same(w,R+[at(d),run(a),at(0)])
            assert e.ge(d,3) and e.mod2(d)==1 and e.ge(a,1) and e.mod2(a)==1
            use(stage,'fixed Old Theorem 3'); value=1
        elif b==A(1):
            z=dec(w,idx(w,'head'),e); claim(z,'F',{'c':d-1,'q':a,'k':1},e)
            use(stage,'fixed R F'); value='avoids 2'
        else:
            z=dec_end(w,2,e); claim(z,'Z',{'d':d,'p':a,'q':b-2},e)
            use(stage,'fixed R Z'); value='avoids 2'
    else:
        assert t==('pair','n'); a,b=m.split
        if b==A():
            z=drop(w,e); pp={'d':d,'n':a}; claim(z,'X',pp,e); earlier(m,pp)
        elif b==A(1):
            z=dec(w,idx(w,'head'),e); claim(z,'E',{'c':d-1,'p':a},e); use(stage,'R E')
        else:
            z=dec_end(w,2,e); claim(z,'J',{'d':d,'p':a,'s':b-2},e); use(stage,'R J')
        value='avoids 2'
    record(stage,t,value)

def seq(*xs): return [at(x,str(i)) for i,x in enumerate(xs)]
def fixed_moves(w,e):
    for i,b in enumerate(w):
        assert isinstance(b,Atom)
        if e.ge(b.x,1): yield ('dec',i),dec(w,i,e)
    for i in range(len(w)-1): yield ('merge',i),merge(w,i,e)
    yield ('drop',len(w)-1),drop(w,e)
def odd_domain(d,e,minimum=3): assert e.ge(d,minimum) and e.mod2(d)==1
def even_domain(c,e,minimum=2): assert e.ge(c,minimum) and e.mod2(c)==0

def c3_chain():
    e=Env(); d=3+2*var('D'); counts={}
    # New elementary last-three formula, with all odd t>=1 included.
    full_pvalue(seq(1+2*var('T'),3),e)
    record('C3 two-coordinate odd',('arbitrary odd t>=1',),0)
    c=2+2*var('C'); vals=[]
    for tag,w in fixed_moves(seq(c,3),e):
        if tag==('dec',0): same(w,seq(c-1,3)); value=full_pvalue(w,e)
        elif tag==('dec',1): same(w,seq(c,2)); value=full_pvalue(w,e)
        elif tag==('merge',0):
            same(w,seq(c+3)); odd_domain(c+3,e,1); value=1; use('C3 two-coordinate even','fixed row parity')
        else:
            same(w,seq(c)); even_domain(c,e); value=2; use('C3 two-coordinate even','fixed row parity')
        vals.append(value); record('C3 two-coordinate even',tag,value)
    assert set(vals)=={0,1,2}
    # I_1 is a fixed S2 row value. Both parity stages are universal.
    use('C3 I','fixed S2 odd row'); record('C3 I',('fixed I(1)',),1)
    for c,expected in ((2+2*var('C'),[3,1,1,0,0,3]),(3+2*var('C'),[0,2,3,3,3,0])):
        children=[seq(c,3),seq(1,c-1,3),seq(1,c,2),seq(c+1,3),seq(1,c+3),seq(1,c)]
        moves=list(fixed_moves(seq(1,c,3),e)); assert len(moves)==6
        for (tag,w),z,value in zip(moves,children,expected):
            same(w,z)
            if tag==('dec',1):
                assert c-(c-1)==A(1) and e.ge(c-1,1)
                assert (e.mod2(c-1),value) in ((1,1),(0,2))
            elif tag==('dec',2):
                assert (e.mod2(c),value) in ((0,1),(1,3)); use('C3 I','fixed (1,c,2) parity')
            elif tag in (('dec',0),('merge',0)):
                t=c if tag==('dec',0) else c+1
                assert (e.mod2(t),value) in ((0,3),(1,0)); use('C3 I','C3 two-coordinate formula')
            else:
                t=c+3 if tag[0]=='merge' else c
                assert (e.mod2(t),value) in ((0,3),(1,0)); use('C3 I','fixed (1,t) parity')
            record('C3 I',tag,value)
        assert set(expected)==({0,1,3} if e.mod2(c)==0 else {0,2,3})
    # U, V, odd K, and M are distinct from every old/local homonym.
    specs=[('C3 U',seq(1,0,d,3),7,6),('C3 V',seq(2,d,3),6,6),('C3 odd K',seq(3,0,d,3),7,6),('C3 M',seq(1,2,0,d,3),9,8)]
    for stage,parent,raw,unique in specs:
        moves=list(fixed_moves(parent,e)); assert len(moves)==raw
        assert fixed_distinct([w for _,w in moves],e)==unique; counts[stage]={'raw':raw,'distinct':unique}
        for t,w in moves:
            if stage=='C3 U':
                if t==('dec',2):
                    z=merge(w,0,e); same(z,seq(1,d-1,3)); even_domain(d-1,e)
                    use(stage,'C3 I'); value='avoids 2'
                elif t in (('merge',0),('merge',1)):
                    same(w,seq(1,d,3)); odd_domain(d,e); use(stage,'C3 I'); value=1
                elif t[0]=='drop':
                    same(w,seq(1,0,d)); use(stage,'fixed hook parity'); value=3
                else: value=full_pvalue(w,e)
            elif stage=='C3 V':
                if t==('dec',0): same(w,seq(1,d,3)); use(stage,'C3 I'); value=1
                elif t==('dec',1):
                    z=dec(w,0,e); same(z,seq(1,d-1,3)); even_domain(d-1,e)
                    use(stage,'C3 I'); value='avoids 2'
                elif t[0]=='drop': same(w,seq(2,d)); use(stage,'fixed (2,t) parity'); value=3
                else: value=full_pvalue(w,e)
            elif stage=='C3 odd K':
                if t==('dec',2):
                    same(w,seq(3,0,d-1,3)); even_domain(d-1,e); use(stage,'fixed K'); value=2
                elif t in (('merge',0),('merge',1)):
                    z=dec(w,len(w)-1,e); same(z,seq(3,d,2)); odd_domain(d,e,1)
                    use(stage,'fixed (3,d,2)=1'); value='avoids 1'
                elif t[0]=='drop': same(w,seq(3,0,d)); use(stage,'fixed (3,0,d)=3'); value=3
                else: value=full_pvalue(w,e)
            else:
                if t==('dec',1):
                    z=dec(w,0,e); same(z,seq(1,0,d,3)); use(stage,'C3 U'); value='avoids 2'
                elif t==('dec',3):
                    z=merge(w,0,e); same(z,seq(3,0,d-1,3)); even_domain(d-1,e)
                    use(stage,'fixed K'); value='avoids 2'
                elif t==('dec',4):
                    same(w,seq(1,2,0,d,2)); odd_domain(d,e); use(stage,'fixed Support >=3'); value='>=3'
                elif t==('merge',0): same(w,seq(3,0,d,3)); use(stage,'C3 odd K'); value=1
                elif t in (('merge',1),('merge',2)):
                    z=dec(w,0,e); same(z,seq(2,d,3)); use(stage,'C3 V'); value='avoids 2'
                elif t==('merge',3):
                    z=dec(w,0,e); same(z,seq(2,0,d+3)); even_domain(d+3,e)
                    use(stage,'fixed D even row'); value='avoids 2'
                else: value=full_pvalue(w,e)
            record(stage,t,value)
        if stage=='C3 odd K': assert 0 in WITNESSES[stage] and 1 not in WITNESSES[stage]
        else: assert {0,1}<=WITNESSES[stage] and 2 not in WITNESSES[stage]
    # Lower bound used by P, proved with two one-step witnesses only.
    y=seq(2,1,d,0,1); full_pvalue(drop(y,e),e)
    z=dec(y,4,e); same(z,seq(2,1,d,0,0)); odd_domain(d,e)
    use('C3 P lower bound','fixed First intermediate L=1')
    record('C3 P lower bound',('final deletion',),0); record('C3 P lower bound',('final decrement',),1)
    for stage,tail,minimum in (('C3 P',None,3),('C3 terminal two',2,3),('C3 terminal three',3,5)):
        d=minimum+2*var('D')
        parent=seq(2,1,d,0,2) if tail is None else seq(1,1,1,0,d,0,tail)
        moves=list(fixed_moves(parent,e)); raw=9 if tail is None else 12; unique=8 if tail is None else 10
        assert len(moves)==raw and fixed_distinct([w for _,w in moves],e)==unique
        counts[stage]={'raw':raw,'distinct':unique}
        for t,w in moves:
            if stage=='C3 P':
                if t==('dec',4):
                    same(w,seq(2,1,d,0,1)); use(stage,'C3 P lower bound'); value='>=2'
                else: value=full_pvalue(w,e)
            elif tail==2:
                if t==('dec',0):
                    z=drop(w,e); same(z,seq(1,1,0,d,0)); use(stage,'fixed Four N odd=1'); value='avoids 1'
                elif t==('dec',6):
                    same(w,seq(1,1,1,0,d,0,1)); use(stage,'fixed C1'); value=2
                elif t==('merge',1):
                    z=merge(w,0,e); same(z,seq(3,0,d,0,2)); use(stage,'V'); value='avoids 1'
                elif t in (('merge',2),('merge',3)):
                    z=merge(w,0,e); same(z,seq(2,1,d,0,2)); use(stage,'C3 P'); value='avoids 1'
                else: value=full_pvalue(w,e)
            else:
                if t==('dec',1):
                    z=drop(w,e); same(z,seq(1,0,1,0,d,0)); use(stage,'fixed C1 T=2'); value='avoids 2'
                elif t==('dec',2):
                    z=drop(w,e); same(z,seq(1,1,0,0,d,0)); use(stage,'fixed C odd rectangle=2'); value='avoids 2'
                elif t==('dec',4):
                    z=dec(w,2,e); claim(z,'M',{'c':d-1,'q':A()},e,C)
                    use(stage,'fixed C M'); value='avoids 2'
                elif t==('dec',6):
                    same(w,seq(1,1,1,0,d,0,2)); use(stage,'C3 terminal two'); value=1
                elif t in (('merge',0),('merge',1)):
                    z=merge(w,0,e); same(z,seq(3,0,d,0,3)); use(stage,'L'); value='avoids 2'
                elif t in (('merge',2),('merge',3)):
                    z=merge(w,2,e); claim(z,'M',{'c':d+1,'q':A()},e,S)
                    use(stage,'fixed S M'); value='avoids 2'
                elif t in (('merge',4),('merge',5)):
                    z=merge(w,1,e); same(z,seq(1,2,0,d,3)); use(stage,'C3 M'); value='avoids 2'
                else: value=full_pvalue(w,e)
            record(stage,t,value)
        if stage in ('C3 P','C3 terminal two'): assert 0 in WITNESSES[stage] and 1 not in WITNESSES[stage]
        else: assert WITNESSES[stage]=={0,1,'avoids 2'}
    # The stated downstream central-decrement reply has c>=6 exactly.
    c=6+2*var('C'); child=AP+seq(c-1,0,3)
    z=dec(child,3,e); same(z,seq(1,1,1,0,c-1,0,3)); odd_domain(c-1,e,5)
    return counts

def a_dom(f,p,e,fixed_e_zero=False):
    dom(f,p,e)
    if f in ('B','M','E','W'):
        if f=='E' and fixed_e_zero and p['p']==A(): even_domain(p['c'],e,4)
        else: even_domain(p['c'],e,6)
def a_claim(w,f,p,e,fixed_e_zero=False):
    same(w,family(f,p,AP)); a_dom(f,p,e,fixed_e_zero)

def a_prefix(m,stage):
    t=m.tag; w=m.child; e=m.e; p=m.p; pp=dict(p); shift=False
    if t==('dec','a0'): z=dec(w,idx(w,'a1'),e); pref=S; dep='fixed S '
    elif t==('dec','a1'): z=dec(w,idx(w,'a0'),e); pref=S; dep='fixed S '
    elif t==('dec','a2'): z=dec(w,idx(w,'a3'),e); pref=C; dep='fixed C '
    elif t==('dec','a3'): z=dec(w,idx(w,'a2'),e); pref=C; dep='fixed C '
    elif t==('merge','a0','a1'): z=merge_next(w,idx(w,'!'),e); pref=R; dep='R '
    elif t==('merge','a1','a2'): z=merge(w,idx(w,'a0'),e); pref=R; dep='R '
    elif t==('merge','a2','a3'): z=merge_next(w,idx(w,'!'),e); pref=S; dep='fixed S '; shift=True
    elif t==('merge','a3','head'): z=merge(w,idx(w,'a2'),e); pref=S; dep='fixed S '; shift=True
    else: return False
    if shift:
        key='c' if 'c' in pp else 'd'; pp[key]=pp[key]+2
    claim(z,m.family,pp,e,pref)
    use(stage,'NN witness' if dep=='R ' and m.family=='W' else dep+m.family)
    record(stage,t,'avoids '+str(1 if m.family in ('B','W') else 2))
    return True

def a_even_exclusion(w,c,b,e,stage):
    same(w,AP+[at(c),run(b)]); even_domain(c,e,4); assert e.ge(b,1)
    use(stage,'fixed A even-spike exclusion'); return 'avoids 2'
def a_three_exclusion(w,c,p,e,stage):
    same(w,AP+[at(c),run(p),at(3)]); even_domain(c,e,6)
    if p==A():
        z=drop(w,e); same(z,AP+[at(c)]); use(stage,'fixed A even row')
    else:
        assert e.ge(p,1); z=dec_end(w,2,e)
        a_claim(z,'M',{'c':c,'q':p-1},e); use(stage,'A M')
    return 'avoids 2'

def a_bm(m):
    f=m.family; stage='A '+f; t=m.tag; p=m.p; e=m.e; w=m.child; c=p['c']; q=p['q']
    same(m.parent,family(f,p,AP)); a_dom(f,p,e)
    if a_prefix(m,stage): return
    if f=='B':
        if t==('dec','last'):
            claim(w,'F',{'c':c,'q':q,'k':1},e,AP); use(stage,'fixed A F'); value=2
        else: value=full_pvalue(w,e)
        record(stage,t,value); return
    if t==('drop','last'): value=full_pvalue(w,e)
    elif t==('dec','last'):
        a_claim(w,'B',{'c':c,'q':q},e); use(stage,'A B'); value=1
    elif q==A():
        if t==('dec','head'):
            z=dec(w,idx(w,'a3'),e); same(z,seq(1,1,1,0,c-1,0,3))
            odd_domain(c-1,e,5); use(stage,'C3 terminal three')
        else:
            assert t in (('merge','head','zero'),('merge','zero','last'))
            z=drop(w,e); same(z,AP+[at(c)]); use(stage,'fixed A even row')
        value='avoids 2'
    else:
        if t in (('dec','head'),('run','q')): z=merge_next(w,idx(w,'!'),e)
        elif t in (('merge','head','q'),('pair','q')): z=dec(w,idx(w,'!'),e)
        else:
            assert t in (('merge','q','zero'),('merge','zero','last'))
            z=dec_end(w,2,e)
        pp={'c':c,'q':q-1}; a_claim(z,'M',pp,e); earlier(m,pp); value='avoids 2'
    record(stage,t,value)

def a_w(m):
    stage='A W'; same(m.parent,family('W',m.p,AP)); a_dom('W',m.p,m.e)
    if a_prefix(m,stage): return
    # This independently certifies the complete suffix classification,
    # including both exceptional terminal-N deletions, for empty and
    # nonempty arbitrary runs. It never invokes the NNN-only corollary.
    record(stage,m.tag,full_pvalue(m.child,m.e))

def a_e(m):
    stage='A E'; t=m.tag; p=m.p; e=m.e; w=m.child; c=p['c']; k=p['p']
    same(m.parent,family('E',p,AP)); a_dom('E',p,e)
    if a_prefix(m,stage): return
    if t==('drop','last'): value=full_pvalue(w,e)
    elif t==('dec','last'):
        a_claim(w,'W',{'c':c,'p':k},e); use(stage,'A W'); value=1
    elif t==('dec','two'): value=a_even_exclusion(w,c,k+2,e,stage)
    elif t==('merge','two','last'): value=a_three_exclusion(w,c,k,e,stage)
    else:
        if t in (('dec','head'),('run','p')): z=merge_next(w,idx(w,'!'),e)
        else:
            assert t in (('merge','head','p'),('pair','p'),('merge','p','two'))
            z=dec(w,idx(w,'!'),e)
        pp={'c':c,'p':k-1}; a_claim(z,'E',pp,e); earlier(m,pp); value='avoids 2'
    record(stage,t,value)

def a_j(m):
    stage='A J'; t=m.tag; p=m.p; e=m.e; w=m.child; d=p['d']; a=p['p']; b=p['s']
    same(m.parent,family('J',p,AP)); a_dom('J',p,e)
    if a_prefix(m,stage): return
    if t==('drop','last'): value=full_pvalue(w,e)
    elif t==('dec','last'):
        # The full A word does not begin EEE. The fixed *restricted*
        # prefix lift is used on the EEE/NNN suffix, in its exact domain.
        value=protected_one(w[len(AP):],e); use(stage,'fixed Four restricted NNN lift')
    elif t==('dec','two'):
        z=dec_end(w,3,e); claim(z,'F',{'d':d,'q':a+b,'k':2},e,AP)
        use(stage,'fixed A F'); value='avoids 2'
    elif t in (('dec','head'),('merge','head','two')) and a==A():
        z=merge_next(w,idx(w,'!'),e) if t[0]=='dec' else dec(w,idx(w,'!'),e)
        claim(z,'F',{'c':d+1,'q':b,'k':1},e,AP); use(stage,'fixed A F'); value='avoids 2'
    elif t in (('merge','two','zero'),('merge','s','zero'),('merge','zero','last')):
        if b==A() and a==A():
            z=dec(w,idx(w,'head'),e); a_claim(z,'E',{'c':d-1,'p':A()},e,True)
            use(stage,'fixed A E(0)')
        elif b==A():
            z=merge_next(w,idx(w,'head'),e); a_claim(z,'E',{'c':d+1,'p':a-1},e)
            use(stage,'A E')
        else:
            z=dec_end(w,2,e); pp={'d':d,'p':a,'s':b-1}; a_claim(z,'J',pp,e); earlier(m,pp)
        value='avoids 2'
    else:
        if t in (('dec','head'),('run','p'),('run','s')): z=merge_next(w,idx(w,'!'),e)
        else:
            assert t in (('pair','p'),('pair','s'),('merge','head','p'),('merge','p','two'),('merge','two','s'))
            z=dec(w,idx(w,'!'),e)
        reduced='s' if t in (('run','s'),('pair','s'),('merge','two','s')) else 'p'
        pp=dict(p); pp[reduced]=p[reduced]-1; a_claim(z,'J',pp,e); earlier(m,pp); value='avoids 2'
    record(stage,t,value)

def a_x(m):
    stage='A X'; t=m.tag; p=m.p; e=m.e; w=m.child; d=p['d']; n=p['n']
    same(m.parent,family('X',p,AP)); a_dom('X',p,e)
    if a_prefix(m,stage): return
    if t==('drop','last'): value=full_pvalue(w,e)
    elif t==('dec','head'): value=a_even_exclusion(w,d-1,n,e,stage)
    elif t==('merge','head','n'): value=a_even_exclusion(w,d+1,n-1,e,stage)
    elif t==('run','n'):
        a,b=m.split
        if b==A():
            same(w,AP+[at(d),run(a),at(0)])
            odd_domain(d,e); assert e.ge(a,1) and e.mod2(a)==1
            use(stage,'fixed Old Theorem 3'); value=1
        elif b==A(1):
            z=dec(w,idx(w,'head'),e); claim(z,'F',{'c':d-1,'q':a,'k':1},e,AP)
            use(stage,'fixed A F'); value='avoids 2'
        else:
            z=dec_end(w,2,e); claim(z,'Z',{'d':d,'p':a,'q':b-2},e,AP)
            use(stage,'fixed A Z'); value='avoids 2'
    else:
        assert t==('pair','n'); a,b=m.split
        if a==A():
            z=merge_next(w,idx(w,'head'),e); pp={'d':d+2,'n':b}
            a_claim(z,'X',pp,e); earlier(m,pp)
        elif b==A():
            z=drop(w,e); pp={'d':d,'n':a}; a_claim(z,'X',pp,e); earlier(m,pp)
        elif b==A(1):
            assert e.ge(a,3)
            z=merge_next(w,idx(w,'head'),e); a_claim(z,'E',{'c':d+1,'p':a-1},e); use(stage,'A E')
        else:
            assert e.ge(a,1) and e.ge(b,2)
            z=dec_end(w,2,e); a_claim(z,'J',{'d':d,'p':a,'s':b-2},e); use(stage,'A J')
        value='avoids 2'
    record(stage,t,value)

def a_strip():
    c=6+2*var('C'); d=5+2*var('D'); e=Env()
    for f in ('B','M'):
        for q in (A(),1+var('q')):
            for m in generated_moves(f,{'c':c,'q':q},AP): a_bm(m)
    for p in (A(),1+var('p')):
        a_three_exclusion(AP+[at(c),run(p),at(3)],c,p,e,'A three exclusion')
        for m in generated_moves('W',{'c':c,'p':p},AP): a_w(m)
    use('A E','fixed A E(0)')
    for m in generated_moves('E',{'c':c,'p':1+var('p')},AP): a_e(m)
    for p,s in itertools.product((A(),1+var('p')),(A(),1+var('s'))):
        for m in generated_moves('J',{'d':d,'p':p,'s':s},AP): a_j(m)
    use('A X','fixed A X(n=4)')
    for m in generated_moves('X',{'d':d,'n':6+2*var('N')},AP,True): a_x(m)
    assert WITNESSES['A B']=={0,2,'avoids 1'}
    assert WITNESSES['A W']=={0,'avoids 1'}
    for f in ('M','E','J','X'): assert WITNESSES['A '+f]=={0,1,'avoids 2'}
    # The positive-even extension has two fixed bases and one unbounded
    # n>=6 class. These are theorem-domain partitions, not sampled values.
    c=4+2*var('C')
    for n,dependency in ((A(2),'fixed A X(n=2)'),(A(4),'fixed A X(n=4)'),(6+2*var('N'),'A X')):
        parent=seq(1,1,1,1,1,c)+[run(n)]
        target=merge(parent,4,e); same(target,AP+[at(c+1),run(n)])
        odd_domain(c+1,e,5); assert e.ge(n,2) and e.mod2(n)==0
        use('Q(5,positive even) exclusion',dependency)
        record('positive-even corollary',('fifth-left interface merge',dependency),'avoids 2')

def acyclic():
    # Self-calls have already been certified with an exact rank decrement.
    active=set(); done=set()
    def visit(k):
        assert k not in active,('circular dependency',k)
        if k in done: return
        active.add(k)
        for a,b in DEPENDENCIES:
            if a==k: visit(b)
        active.remove(k); done.add(k)
    for k in sorted({x for pair in DEPENDENCIES for x in pair}): visit(k)

def rejected_controls():
    tests=[]
    def rejects(name,fn):
        try: fn()
        except AssertionError: tests.append(name)
        else: raise AssertionError('invalid obligation accepted: '+name)
    e=Env(); c=4+2*var('C')
    rejects('M(q-1) at q=0',lambda:dom('M',{'c':c,'q':A(-1)},e))
    rejects('E(c-2) at even c=4 loses its domain',lambda:dom('E',{'c':c-2,'p':A()},e))
    rejects('NN word passed to NNN-only SG-1 corollary',lambda:protected_one(R+[at(c),at(2),at(0)],e))
    rejects('source shift c+3 loses even parity',lambda:dom('M',{'c':c+3,'q':A()},e))
    rejects('DFA accepting state incorrectly read as nonzero',lambda:assertion(dfa([at(3),at(0),at(3+2*var('D')),at(0)],e)=={5}))
    rejects('A M at forbidden c=4',lambda:a_dom('M',{'c':A(4),'q':A()},e))
    rejects('A E_4(p>0) cannot enter through J',lambda:a_dom('E',{'c':A(4),'p':1+var('p')},e,True))
    rejects('C3 endpoint d=3 is outside the proved domain',lambda:odd_domain(A(3),e,5))
    dummy=Move('X',(),[],[],{'d':5+2*var('D'),'n':6+2*var('N')},e)
    rejects('same-n X induction call',lambda:earlier(dummy,dict(dummy.p)))
    return tests
def assertion(x): assert x

def main():
    ap=argparse.ArgumentParser()
    for flag in ('repo','proof-l','proof-r','proof-c3','proof-a','out'): ap.add_argument('--'+flag,required=True)
    args=ap.parse_args()
    repo=Path(args.repo); out=Path(args.out); out.mkdir(parents=True,exist_ok=True)
    # Check handed-off bytes before decoding either artifact.
    for p,h in ((args.proof_l,LH),(args.proof_r,RH),(args.proof_c3,C3H),(args.proof_a,AH)):
        b=Path(p).read_bytes(); assert hashlib.sha256(b).hexdigest()==h
    assert subprocess.check_output(['git','-C',str(repo),'cat-file','-t',HEAD],text=True).strip()=='commit'
    source_text={}
    for name,h in SOURCES.items():
        path=name if name=='HANDOFF.md' else 'research/'+name
        data=subprocess.check_output(['git','-C',str(repo),'show',HEAD+':'+path])
        assert hashlib.sha256(data).hexdigest()==h,(path,'source mismatch')
        source_text[name]=data.decode()
    anchors={
      'CRIM4_COMPOSITION_GAME.md':['Decrease any positive increment by one','Merge any adjacent pair','Delete the last increment.'],
      'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':['For even $c\\ge4$ and $q\\ge0$','G(B_c(q))=1,\\qquad G(M_c(q))=2.','For odd $d\\ge5$','**Theorem 8.** For every odd $d\\ge5$ and every even $n\\ge4$','G\\bigl(\\mu\\diamond Y_d(n)\\bigr)=1','beginning with EE.'],
      'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md':['G(\\widehat B_c(q))=1','G(\\widehat M_c(q))=2','G(\\widehat E_c(p))=2','G(\\widehat J_d(p,s))=2','For every odd d>=5 and even n>=4'],
      'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':['G(2,0,e,0)=2 for odd e>=3.','G(3,1,c)=1 for even c>=2','G(3,1,e,0)=1 for odd e>=3','G(W_e)=2 for every odd e>=3','both restricted R-prefix F families have value 2 for all q.'],
      'CRIM4_Q_DC_PREFIX_X_STRIPS.md':['G(P\\diamond B_c(q))=1','G(P\\diamond M_c(q))=2','G(P\\diamond E_c(p))=2','G(P\\diamond J_d(p,s))=2','P\\in\\{D,C\\},\\ d\\ge5\\text{ odd},\\ n\\ge4\\text{ even}'],
      'CRIM4_Q_FOUR_LEFT_TWO_GAPS.md':['P\\in\\{D,R,C,A\\},\\ d\\ge5\\text{ odd},\\ p,q\\ge0'],
      'CRIM4_Q_R_SHORT_REPLACEMENTS.md':['G(3,0,c,3)=2\\quad(c\\ge2\\text{ even})'],
      'CRIM4_Q_R_FOUR_RIGHT_ONES.md':['G(3,1,d,1,1,1,1)=2\\qquad(d\\ge5\\text{ odd})','\\mathcal J_d=R\\diamond(d,2,0,1),\\qquad d\\ge5\\text{ odd}','\\mathcal E_c=R\\diamond(c,2,1),\\qquad c\\ge4\\text{ even}'],
    }
    for name,items in anchors.items():
        for anchor in items: assert anchor in source_text[name],(name,anchor)
    extra_anchors={
      'CRIM4_Q_TERMINAL_TWO_SUPPORT.md':['For odd d>=3, $C_d=(1,2,0,d,2)$','G(C_d)\\ge3'],
      'CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md':['G(J_c)=1\\quad(c\\ge2\\text{ even})','G(J_d)=3\\quad(d\\ge3\\text{ odd})','G(3,d,2)=1 for odd d>=1'],
      'CRIM4_Q_FIRST_LEFT_MERGE.md':['G(L_d)=1 for L_d=(2,1,d,0,0)'],
      'CRIM4_Q_LEFT_ZERO_C_REPLY.md':['C_d=(1,1,1,0,d,0,1)','T_d=(1,0,1,0,d,0)'],
      'CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md':['G(1^4,c,1^q,0,1)=2','G(1^4,d,1^q,0,0,1)=2','For every even c>=4 and b>=1'],
      'CRIM4_Q_FOUR_LEFT_V4_CLOSURE.md':['G(A\\diamond E_c(0))=2\\qquad(c\\ge4\\text{ even})','G(X_d(4,4))=2\\qquad(d\\ge5\\text{ odd})'],
      'CRIM4_Q_FOUR_LEFT_BASE_D3.md':['G(X_d(4,2))=2\\quad(d\\ge3\\text{ odd})'],
      'CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md':['G(X_d(4,2))=2\\quad(d\\ge5\\text{ odd})'],
      'CRIM4_Q_DC_PREFIX_X_STRIPS.md':['W_c(p)=(c,1^p,2,0)','G(P\\diamond W_c(p))=1'],
      'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':['G(3,0,d)=3','G(N_c)=1\\ (c\\text{ odd})','G(A_c)=2\\quad(c\\text{ even})'],
    }
    for name,items in extra_anchors.items():
        for anchor in items: assert anchor in source_text[name],(name,anchor)
    # Parse one fixed literal only. No old Python function is imported or run.
    ast_tree=ast.parse(source_text['crim4_family_automaton_check.py'])
    constants=[ast.literal_eval(node.value) for node in ast_tree.body if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='TRANSITIONS' for t in node.targets)]
    assert constants==[FULL_ROWS]
    dcounts=l_proof(); nn_witness()
    # Independent OAE tile identity for R: EE followed by ENEN.
    assert 'EE'+'ENEN'=='EEENEN' and letters({2},'ENEN')=={2}
    # Both boundaries of the even-spike and terminal-three exclusions.
    c=4+2*var('C'); d=5+2*var('D'); e=Env()
    for b in (A(1),2+var('b')): even_exclusion(R+[at(c),run(b)],c,b,e,'Even exclusion')
    for p in (A(),1+var('p')): three_exclusion(R+[at(c),run(p),at(3)],c,p,e,'Three exclusion')
    for f in ('B','M'):
        for q in (A(),1+var('q')):
            for m in generated_moves(f,{'c':c,'q':q}): bm(m)
    use('R E','fixed R E(0)')
    for m in generated_moves('E',{'c':c,'p':1+var('p')}): e_proof(m)
    use('R J','fixed R J(0,0)')
    for p,s in itertools.product((A(),1+var('p')),(A(),1+var('s'))):
        if p==A() and s==A(): continue
        for m in generated_moves('J',{'d':d,'p':p,'s':s}): j_proof(m)
    use('R X','fixed R X(n=4)')
    for m in generated_moves('X',{'d':d,'n':6+2*var('N')}): x_proof(m)
    # Consequent left-merge replies are independently applied once.
    for child,i in (([at(2),at(1),at(1),at(d),run(6+2*var('N'))],0),([at(1),at(2),at(1),at(d),run(6+2*var('N'))],0)):
        claim(merge(child,i,e),'X',{'d':d,'n':6+2*var('N')},e)
    for f in ('M','E','J','X'): assert WITNESSES['R '+f]=={0,1,'avoids 2'},(f,WITNESSES['R '+f])
    assert WITNESSES['R B']=={0,2,'avoids 1'}
    c3_counts=c3_chain(); a_strip()
    acyclic(); negatives=rejected_controls()
    result={'verdict':'PASS','severity_findings':[],'fixed_head':HEAD,'proof_sha256':{'L':LH,'R':RH,'C3':C3H,'A':AH},'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'fixed_git_sources':len(SOURCES),'symbolic_obligations_by_stage':dict(COUNTS),'symbolic_obligations_total':sum(COUNTS.values()),'L_V_distinct_children':dcounts,'C3_chain_child_counts':c3_counts,'induction_decrements':{'I':'c -> c-1 with fixed I(1)','M':'q -> q-1','E':'p -> p-1','J':'p+s -> p+s-1','X':'n -> n-2, n>=6'},'dependency_edges':sorted([list(p) for p in DEPENDENCIES]),'rejected_invalid_controls':negatives,'limitations':['Fixed old positive theorems, the n=2/n=4 theorems, and old automaton are inputs, not reproved.','Symbolic schemas and finite DFA closures cover unbounded parameters; counts are proof obligations, not parameter samples.','No SG recursion, game-tree traversal, numerical parameter grid, old test, old certificate, or CI was used.','Final publication status/link-only edits require a separate exact-diff binding.']}
    (out/'result.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    report=f'''# Independent fresh-context verification

**Verdict: PASS relative to the fixed accepted inputs. No P0, P1, or P2 mathematical finding was identified in the four frozen drafts.**

The verifier was independent of the authors and sibling reviewer. Every handed-off draft hash was checked before content was read. No author checker, observations file, or sibling review report was read. The proof inputs were read directly from Git objects at `{HEAD}`; the checker is independent of the current checkout state.

| Frozen proof | SHA-256 |
|---|---|
| L / terminal-two V | `{LH}` |
| R general strip | `{RH}` |
| C3 replacement | `{C3H}` |
| A general strip | `{AH}` |

Checker SHA-256: `{result['checker_sha256']}`.

## Actual verification

The standard-library checker hashed {len(SOURCES)} fixed source blobs, matched exact theorem anchors, and read only the fixed `TRANSITIONS` literal from the old automaton script. It neither imported nor executed that script. It completed **{sum(COUNTS.values())} symbolic obligations**, with counts by stage recorded in `result.json`, and rejected **{len(negatives)} invalid control obligations**. These counts describe symbolic classes, not parameter samples or an SG enumeration.

All free variables range over the nonnegative integers. Central parameters are affine expressions of the form minimum + 2h. Runs remain compressed. A run decrement splits into arbitrary left/right lengths; a run merge exposes an arbitrary adjacent pair. Empty/nonempty run boundaries are explicit. X further partitions the remaining right length into 0, 1, and at least 2; A also partitions the left length into 0 and positive. The only discarded A-X classes have inconsistent constant length constraints. Thus no upper bound on a parameter is used.

### L and R

V and L each have eight raw legal operations and six children, with uniform noncoincidence checks. Finite DFA orbit closures certify every P row for all odd d>=3. V has exact option values 0 and 2. L has zero and one options, while each remaining child has one legal SG-2 reply. Bare old M is a fixed source for L and is distinct from new R M.

The R generator includes all four prefix operations, including its right interface. Paired replies reach S, D, or the bare family with central shift +4. The M(0) base uses L and K; no SG-1 R row or odd rectangle is used as an SG-2 input. The NN witness is treated separately from the NNN-only corollary. M and E lower one run length by exactly one; J lowers p+s by exactly one; X lowers n by exactly two and starts from fixed n=4. Every shifted source domain is checked.

### C3

The elementary last-three formula, I parity induction with fixed I(1), U/V/odd-K/M chain, P lower bound and value-one support, and terminal-two C2 support were independently checked through their full one-step move lists. C2 and C3 each have twelve raw operations and ten children, including the two duplicate zero-edge merge pairs; uniform noncoincidence is checked symbolically. C3 has exact zero/one witnesses and a legal SG-2 reply from every remaining child. Its DC M target is d-1>=4, so the proved endpoint is d>=5. No C3(3) claim is accepted. The chain depends only on frozen L/V and fixed inputs, never new R M/E/J/X or A M/E/J/X.

### A

All eight A-prefix operations are generated and checked, including leading-zero trimming, partner survival, and the suffix interface. Their targets are S/C/R or S at central shift +2. New B/M/W/E use even c>=6. The checker rejects A M at c=4 and E_4(p>0). The J s=0,p>0 branch reaches E_(d+1)(p-1), with d+1>=6; only p=0 uses the separate fixed E_(d-1)(0) input, allowing d-1=4. The J zero-run base is fully covered, without an assumed new J value.

Both A-X induction replies lower n by exactly two; the first tail-pair class also shifts d to d+2. No same-n A-X call is accepted. The E tail-merge target uses d+1>=6. The resulting new domain is odd d>=5 and even n>=6. Fixed n=2 and n=4 then extend it to positive even n. The one-step fifth-left interface merge proves X_c(5,n) != 2 for even c>=4 and positive even n, including Q(5,n) != 2.

## Dependency and scope limits

The explicit dependency graph is acyclic; recursive calls separately satisfy the exact rank decreases above. Fixed old positive theorems, old n=2/n=4 results, and the P/N automaton are accepted inputs and were not reproved. No SG evaluator, SG recursion, game tree, numerical parameter grid, old certificate/test, or CI was used. The verification does not assert arbitrary positive-nimber OAE preservation, E_4(p>0), C3(3), a general larger-left X strip, general Q != 2, exact Q=3, or the staircase formula.

Publication edits are outside these frozen mathematical hashes. A separate exact-diff binding is required for final status/link and summary changes; that binding needs no mathematical rerun.

## Reproduction

```sh
python check_v6.py --repo REPO --proof-l PROOF_L --proof-r PROOF_R --proof-c3 PROOF_C3 --proof-a PROOF_A --out OUT_DIR
```

The command exits nonzero on a failed hash, source anchor, algebraic identity, move legality, source domain, DFA certificate, structural case dispatch, induction decrease, or dependency-cycle check. All four explicit proof paths must identify the frozen bytes above. The output is one compact `result.json` and this report.
'''
    (out/'report.md').write_text(report)
    print(json.dumps({'verdict':result['verdict'],'fixed_git_sources':len(SOURCES),'symbolic_obligations_by_stage':dict(COUNTS),'symbolic_obligations_total':sum(COUNTS.values()),'rejected_invalid_controls':len(negatives),'checker_sha256':result['checker_sha256'],'result':str(out/'result.json'),'report':str(out/'report.md')},ensure_ascii=False))

if __name__=='__main__': main()
