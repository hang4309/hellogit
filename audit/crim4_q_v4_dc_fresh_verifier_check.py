#!/usr/bin/env python3
"""Independent verifier for the D/C strip; no SG evaluator or old code execution.

Affine blocks stand for arbitrarily long coordinate runs.  The only loops over
finite mathematical objects are finite prefix letters, the 17-state DFA product,
two parity classes, and fixed t=1,2 terminal lists.  No d,p,q,s,n values are swept.
Old inputs are read exclusively by git show at the immutable checkpoint.
"""
from __future__ import annotations
import argparse, ast, hashlib, json, subprocess
from collections import deque
from dataclasses import dataclass
from pathlib import Path

COMMIT = 'ab45922aec042178ac06f29c9feb0e1c6838ca04'
DELIVERY_SHA = '182a26140078df35ba7648e0c8328ac866fd55532a2ba1ae1cfa61c715c54753'
FINAL_SHA = 'e9971dfa4d6a519c3337f92ab5ca858f82d3c5a66ef0d40566271a808ce27ccf'
NON_STATUS_SHA = 'f5a69478e6d90dc42463b59c808b8b187a6ccf21f2f706de9b3a507de53772ab'
Z_SHA = '123ec6148083ada4af4b1b15d160027b31175b3b7eeca7fcdd7c4456d9e55a96'
OLD_SHA = {
 'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':'9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
 'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md':'8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1',
 'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
 'CRIM4_Q_TERMINAL_TWO_SUPPORT.md':'63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f',
 'CRIM4_Q_FIRST_LEFT_MERGE.md':'8b5e83a54f9a343a70f56cdedcabc22eb7d27a097023e1c886658c52ea764617',
 'crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
}

@dataclass(frozen=True)
class Aff:
    constant: int = 0
    terms: tuple = ()
    def __add__(self, other):
        other = affine(other); terms = dict(self.terms)
        for k,v in other.terms: terms[k] = terms.get(k,0)+v
        return Aff(self.constant+other.constant, tuple(sorted((k,v) for k,v in terms.items() if v)))
    __radd__ = __add__
    def __mul__(self, n):
        assert isinstance(n,int)
        return Aff(self.constant*n, tuple((k,v*n) for k,v in self.terms if v*n))
    __rmul__ = __mul__
    def __sub__(self, other): return self + affine(other)*-1
    def minimum(self):
        assert all(v >= 0 for _,v in self.terms), f'Not certified nonnegative: {self}'
        return self.constant
    def parity(self):
        assert all(v % 2 == 0 for _,v in self.terms), f'Parity not fixed: {self}'
        return self.constant % 2
    def __str__(self):
        parts = ([str(self.constant)] if self.constant or not self.terms else [])
        parts += [f'{v}*{k}' if v != 1 else k for k,v in self.terms]
        return '+'.join(parts).replace('+-','-')

def affine(x): return x if isinstance(x,Aff) else Aff(x)
def V(name): return Aff(0,((name,1),))
k,a,b,p,q,h = [V(x) for x in ('k','a','b','p','q','h')]
c,d = 4+2*k,5+2*k

@dataclass(frozen=True)
class Block:
    value: Aff
    count: Aff
    tag: str = ''
    origin: str = ''

def S(value, tag='', origin=None): return Block(affine(value),Aff(1),tag,origin or tag)
def R(count, origin='r'): return Block(Aff(1),affine(count),'',origin)
def W(*parts): return [x for x in parts if x.count != Aff(0)]
def normalize(w):
    out=[]
    for x in w:
        assert x.count.minimum() >= 0
        if x.count == Aff(0): continue
        if not out and x.value == Aff(0): continue  # canonical leading zero trim
        if out and x.value == out[-1][0]: out[-1]=(x.value,out[-1][1]+x.count)
        else: out.append((x.value,x.count))
    return tuple(out)
def display(w): return '['+', '.join(str(v) if n == Aff(1) else f'({v})^({n})' for v,n in normalize(w))+']'
def same(x,y): return normalize(x)==normalize(y)
def F(x,run,zeros=1): return W(S(x),R(run),*(S(0) for _ in range(zeros)),S(1))
def B(x,run): return W(S(x),R(run),S(0),S(2))
def M(x,run): return W(S(x),R(run),S(0),S(3))
def NN(x,run): return W(S(x),R(run),S(2),S(0))
def E(x,run): return W(S(x),R(run),S(2),S(1))
def J(x,left,right): return W(S(x),R(left),S(2),R(right),S(0),S(1))
def Z(x,left,right): return W(S(x),R(left),S(0),R(right),S(0),S(1))
def X(x,run): return W(S(x),R(run))

OBS={'method': {'parameters':'k,a,b,p,q,h are arbitrary nonnegative integers',
 'symbolic_algebra':'Exact affine coordinate values and exact affine multiplicities; identities compared after canonical normalization.',
 'DFA':'Reachability closure in the finite product of the pinned 17-state DFA and an exact one-letter-deletion budget.',
 'not_used':['SG recursion','game-tree search','parameter scan','old-test import','old-test execution','Reviewer reports','author checker']},
 'hashes':[], 'prefix_pairs':[], 'symbolic_cases':[], 'DFA_closures':[], 'domain_checks':[], 'coverage':{}, 'findings':[]}

def move(w, action):
    w=W(*w); mode=action[0]
    def loc(tag):
        idx=[i for i,z in enumerate(w) if z.tag==tag]
        assert len(idx)==1, (tag,[z.tag for z in w])
        return idx[0]
    if mode=='dec':
        i=loc(action[1]); z=w[i]
        assert z.count==Aff(1) and z.value.minimum()>=1
        category='D:'+z.origin
        w[i]=Block(z.value-1,Aff(1),z.tag,z.origin)
    elif mode=='merge':
        i,j=loc(action[1]),loc(action[2]); assert j==i+1
        u,v=w[i],w[j]; assert u.count==v.count==Aff(1)
        category='M:'+u.origin+'|'+v.origin
        w[i:j+1]=[Block(u.value+v.value,Aff(1),'m',u.origin+'|'+v.origin)]
    elif mode=='drop':
        i=loc(action[1]); assert i==len(w)-1 and w[i].count==Aff(1)
        category='F:'+w[i].origin; w.pop()
    else: raise AssertionError(mode)
    return w,category

def case(name,family,parent,source,actions,target,certificate,branch='all',rank=None):
    assert same(parent,source), (name,'source family mismatch',display(parent),display(source))
    steps=[]; current=source; category=None
    for action in actions:
        current,cat=move(current,action)
        if category is None: category=cat
        steps.append({'move':list(action),'result':display(current)})
    assert same(current,target),(name,display(current),display(target))
    if rank:
        before,after,delta=rank
        assert before-after==Aff(delta) and after.minimum()>=0
    OBS['symbolic_cases'].append({'name':name,'family':family,'category':category,'branch':branch,
      'source':display(source),'steps':steps,'target':display(target),'certificate':certificate,
      'rank':None if not rank else {'before':str(rank[0]),'after':str(rank[1]),'strict_drop':rank[2]}})
    OBS['coverage'].setdefault(family,{}).setdefault(category,[]).append(branch)

def direct(name,fam,parent,source,action,cert,branch='all'):
    child,_=move(source,action)
    case(name,fam,parent,source,[action],child,cert,branch)

def domain(name,x,minimum,parity=None):
    assert x.minimum()>=minimum
    if parity is not None: assert x.parity()==parity
    OBS['domain_checks'].append({'name':name,'expression':str(x),'observed_minimum':x.minimum(),
                               'required_minimum':minimum,'parity':parity})

def build_cases():
    # Even-spike exclusion, before E or X.
    case('even X b=1','EvenX',X(c,1),W(S(c,'c'),S(1,'v','r')),[('drop','v')],W(S(c)),
         'old positive even row after D/C')
    case('even X b>=2','EvenX',X(c,a+2),W(S(c,'c'),R(a),S(1,'v','r'),S(1,'f','r')),
         [('dec','v')],F(c,a),'old D/C F_even_one_zero')

    # B: all source categories are classified by old Lemma 6.1, preserving initial EE.
    zt=lambda tail: (S(0,'z'),S(tail,'t'))
    src=W(S(c,'c'),R(q),*zt(2))
    direct('B central','B',B(c,q),src,('dec','c'),'old B bare P classification; initial c-1>=3')
    case('B final decrement','B',B(c,q),src,[('dec','t')],F(c,q),'old D/C F=2')
    direct('B final deletion','B',B(c,q),src,('drop','t'),'old B bare P classification; zero witness')
    src=W(S(c,'c'),R(a),S(1,'v','r'),R(b),*zt(2))
    direct('B run decrement','B',B(c,a+b+1),src,('dec','v'),'old B bare P classification')
    src=W(S(c,'c'),S(1,'v','r'),R(a),*zt(2))
    direct('B initial interface','B',B(c,a+1),src,('merge','c','v'),'old B bare P classification')
    src=W(S(c,'c'),R(a),S(1,'u','r'),S(1,'v','r'),R(b),*zt(2))
    direct('B run merge','B',B(c,a+b+2),src,('merge','u','v'),'old B bare P classification')
    src=W(S(c,'c'),R(a),S(1,'v','r'),*zt(2))
    direct('B left zero edge','B',B(c,a+1),src,('merge','v','z'),'old B bare P classification')
    src=W(S(c,'c'),*zt(2))
    direct('B q=0 left zero edge','B',B(c,0),src,('merge','c','z'),'old B bare P classification')
    src=W(S(c,'c'),R(q),*zt(2))
    direct('B right zero edge','B',B(c,q),src,('merge','z','t'),'old B bare P classification')

    # M: actual q=0 branches plus all unbounded q>0 repair types.
    src=W(S(c,'c'),R(q),*zt(3))
    case('M one witness','M',M(c,q),src,[('dec','t')],B(c,q),'new B=1')
    direct('M zero witness','M',M(c,q),src,('drop','t'),'EE/NN even-length P after OAE')
    src=W(S(c,'c'),*zt(3))
    case('M central q=0','M',M(c,0),src,[('dec','c'),('drop','t')],W(S(c-1),S(0)),
         'old D/C odd rectangle=2; c-1>=3','q=0')
    case('M left zero q=0','M',M(c,0),src,[('merge','c','z'),('drop','t')],W(S(c)),
         'old D/C even row=2')
    case('M right zero q=0','M',M(c,0),src,[('merge','z','t'),('drop','m')],W(S(c)),
         'old D/C even row=2','q=0')
    src=W(S(c,'c'),S(1,'v','r'),R(a),*zt(3))
    case('M central q>0','M',M(c,a+1),src,[('dec','c'),('merge','c','v')],M(c,a),
         'M induction','q>0',(a+1,a,1))
    case('M initial interface','M',M(c,a+1),src,[('merge','c','v'),('dec','m')],M(c,a),
         'M induction','all',(a+1,a,1))
    src=W(S(c,'c'),R(a),S(1,'v','r'),*zt(3))
    case('M last run decrement','M',M(c,a+1),src,[('dec','v'),('merge','v','z')],M(c,a),
         'M induction','last run 1',(a+1,a,1))
    case('M left zero q>0','M',M(c,a+1),src,[('merge','v','z'),('dec','m')],M(c,a),
         'M induction','all',(a+1,a,1))
    case('M right zero q>0','M',M(c,a+1),src,[('merge','z','t'),('dec','v')],M(c,a),
         'M induction','q>0',(a+1,a,1))
    src=W(S(c,'c'),R(a),S(1,'u','r'),S(1,'v','r'),R(b),*zt(3))
    case('M nonlast run decrement','M',M(c,a+b+2),src,[('dec','u'),('merge','u','v')],M(c,a+b+1),
         'M induction','nonlast run 1',(a+b+2,a+b+1,1))
    case('M run merge','M',M(c,a+b+2),src,[('merge','u','v'),('dec','m')],M(c,a+b+1),
         'M induction','all',(a+b+2,a+b+1,1))
    case('M consequence p=0','NoTwo3',W(S(c),S(3)),W(S(c,'c'),S(3,'t')),[('drop','t')],W(S(c)),
         'old even row=2')
    case('M consequence p>0','NoTwo3',W(S(c),R(a+1),S(3)),W(S(c,'c'),R(a),S(1,'v','r'),S(3,'t')),
         [('dec','v')],M(c,a),'new M=2')

    # E: p=0, including odd terminal-two parameter 3, is separate.
    et=lambda: (S(2,'t'),S(1,'f'))
    src=W(S(c,'c'),R(p),*et())
    case('E one witness','E',E(c,p),src,[('dec','f')],NN(c,p),'new restricted NN W=1')
    direct('E zero witness','E',E(c,p),src,('drop','f'),'DFA (c,1^p,2) P; OAE EE preservation')
    case('E distinguished decrement','E',E(c,p),src,[('dec','t')],X(c,p+2),'even-spike exclusion')
    case('E right merge','E',E(c,p),src,[('merge','t','f')],W(S(c),R(p),S(3)),'M no-two consequence')
    src=W(S(c,'c'),*et())
    case('E p=0 central','E',E(c,0),src,[('dec','c'),('drop','f')],W(S(c-1),S(2)),
         'old D/C terminal-two=2; odd c-1>=3','p=0')
    case('E p=0 central merge','E',E(c,0),src,[('merge','c','t')],X(c+2,1),'even-spike exclusion')
    src=W(S(c,'c'),S(1,'v','r'),R(a),*et())
    case('E p>0 central','E',E(c,a+1),src,[('dec','c'),('merge','c','v')],E(c,a),
         'E induction','p>0',(a+1,a,1))
    case('E initial interface','E',E(c,a+1),src,[('merge','c','v'),('dec','m')],E(c,a),
         'E induction','all',(a+1,a,1))
    src=W(S(c,'c'),R(a),S(1,'v','r'),*et())
    case('E last run decrement','E',E(c,a+1),src,[('dec','v'),('merge','v','t')],E(c,a),
         'E induction','last run 1',(a+1,a,1))
    case('E run/2 merge','E',E(c,a+1),src,[('merge','v','t'),('dec','m')],E(c,a),
         'E induction','all',(a+1,a,1))
    src=W(S(c,'c'),R(a),S(1,'u','r'),S(1,'v','r'),R(b),*et())
    case('E nonlast run decrement','E',E(c,a+b+2),src,[('dec','u'),('merge','u','v')],E(c,a+b+1),
         'E induction','nonlast run 1',(a+b+2,a+b+1,1))
    case('E run merge','E',E(c,a+b+2),src,[('merge','u','v'),('dec','m')],E(c,a+b+1),
         'E induction','all',(a+b+2,a+b+1,1))

    # J, with both zero-length runs included. Every J repair drops p+s by 1.
    jt=lambda: (S(0,'z'),S(1,'f'))
    src=W(S(d,'c'),R(p,'l'),S(2,'t'),R(q,'r'),*jt())
    direct('J zero witness','J',J(d,p,q),src,('drop','f'),'old protected-ends P plus OAE EE preservation')
    direct('J one witness','J',J(d,p,q),src,('dec','f'),'old restricted EEE/NNN prefix lift=1')
    src=W(S(d,'c'),S(2,'t'),R(q,'r'),*jt())
    case('J central p=0','J',J(d,0,q),src,[('dec','c'),('merge','c','t')],F(d+1,q),
         'old D/C F_even_one_zero=2','p=0')
    case('J central/2 merge','J',J(d,0,q),src,[('merge','c','t'),('dec','m')],F(d+1,q),
         'old D/C F_even_one_zero=2')
    src=W(S(d,'c'),S(1,'v','l'),R(a,'l'),S(2,'t'),R(q,'r'),*jt())
    case('J central p>0','J',J(d,a+1,q),src,[('dec','c'),('merge','c','v')],J(d,a,q),
         'J induction','p>0',(a+1+q,a+q,1))
    case('J initial interface','J',J(d,a+1,q),src,[('merge','c','v'),('dec','m')],J(d,a,q),
         'J induction','all',(a+1+q,a+q,1))
    src=W(S(d,'c'),R(p,'l'),S(2,'t'),*jt())
    case('J two decrement s=0','J',J(d,p,0),src,[('dec','t'),('dec','t')],F(d,p,2),
         'old D/C F_odd_two_zeros=2','s=0')
    case('J two/zero merge','J',J(d,p,0),src,[('merge','t','z'),('dec','c')],E(d-1,p),
         'new E at even d-1>=4')
    case('J zero/final merge s=0','J',J(d,p,0),src,[('merge','z','f'),('dec','c')],E(d-1,p),
         'new E at even d-1>=4','s=0')
    src=W(S(d,'c'),R(p,'l'),S(2,'t'),R(a,'r'),S(1,'v','r'),*jt())
    case('J two decrement s>0','J',J(d,p,a+1),src,[('dec','t'),('dec','v')],F(d,p+a+1,2),
         'old D/C F_odd_two_zeros=2','s>0')
    case('J right last run decrement','J',J(d,p,a+1),src,[('dec','v'),('merge','v','z')],J(d,p,a),
         'J induction','last right-run 1',(p+a+1,p+a,1))
    case('J right run/zero merge','J',J(d,p,a+1),src,[('merge','v','z'),('dec','m')],J(d,p,a),
         'J induction','all',(p+a+1,p+a,1))
    case('J zero/final merge s>0','J',J(d,p,a+1),src,[('merge','z','f'),('dec','v')],J(d,p,a),
         'J induction','s>0',(p+a+1,p+a,1))
    src=W(S(d,'c'),R(a,'l'),S(1,'v','l'),S(2,'t'),R(q,'r'),*jt())
    case('J left last run decrement','J',J(d,a+1,q),src,[('dec','v'),('merge','v','t')],J(d,a,q),
         'J induction','last left-run 1',(a+1+q,a+q,1))
    case('J left run/2 merge','J',J(d,a+1,q),src,[('merge','v','t'),('dec','m')],J(d,a,q),
         'J induction','all',(a+1+q,a+q,1))
    src=W(S(d,'c'),R(p,'l'),S(2,'t'),S(1,'v','r'),R(a,'r'),*jt())
    case('J two/right run merge','J',J(d,p,a+1),src,[('merge','t','v'),('dec','m')],J(d,p,a),
         'J induction','all',(p+a+1,p+a,1))
    src=W(S(d,'c'),R(a,'l'),S(1,'u','l'),S(1,'v','l'),R(b,'l'),S(2,'t'),R(q,'r'),*jt())
    case('J left nonlast decrement','J',J(d,a+b+2,q),src,[('dec','u'),('merge','u','v')],J(d,a+b+1,q),
         'J induction','nonlast left-run 1',(a+b+2+q,a+b+1+q,1))
    case('J left internal merge','J',J(d,a+b+2,q),src,[('merge','u','v'),('dec','m')],J(d,a+b+1,q),
         'J induction','all',(a+b+2+q,a+b+1+q,1))
    src=W(S(d,'c'),R(p,'l'),S(2,'t'),R(a,'r'),S(1,'u','r'),S(1,'v','r'),R(b,'r'),*jt())
    case('J right nonlast decrement','J',J(d,p,a+b+2),src,[('dec','u'),('merge','u','v')],J(d,p,a+b+1),
         'J induction','nonlast right-run 1',(p+a+b+2,p+a+b+1,1))
    case('J right internal merge','J',J(d,p,a+b+2),src,[('merge','u','v'),('dec','m')],J(d,p,a+b+1),
         'J induction','all',(p+a+b+2,p+a+b+1,1))

    # Fixed t=1,2, symbolic arbitrary odd d>=5. No numerical SG values are computed.
    for t in (1,2):
        src=W(S(d,'c'),*(S(1,f'r{i}',f'r{i}') for i in range(t)),S(2,'t'))
        claims=([
          W(S(d-1),S(1),S(2)),W(S(d),S(0),S(2)),X(d,2),W(S(d+1),S(2)),W(S(d),S(3)),X(d,1)
        ] if t==1 else [
          W(S(d-1),S(1),S(1),S(2)),W(S(d),S(0),S(1),S(2)),W(S(d),S(1),S(0),S(2)),X(d,3),
          W(S(d+1),S(1),S(2)),W(S(d),S(2),S(2)),W(S(d),S(1),S(3)),X(d,2)])
        actions=[('dec',z.tag) for z in src]+[('merge',src[i].tag,src[i+1].tag) for i in range(len(src)-1)]+[('drop','t')]
        assert len(actions)==len(claims)
        for i,(action,target) in enumerate(zip(actions,claims)):
            exceptional=(t==1 and i==2) or (t==2 and i in (6,7))
            cert=('X(d,2)>=2 by independent 0/1 witnesses' if same(target,X(d,2)) else 'new T_d(1)=1 reply excludes 1') if exceptional else 'old Lemma 7 P with initial EE; OAE preservation'
            case(f'T{t} child {i+1}',f'T{t}',src,src,[action],target,cert)
    case('T lower bound zero','T_lower',X(d,2),W(S(d,'c'),S(1,'u'),S(1,'v')),[('drop','v')],X(d,1),'old odd-outer-total P')
    case('T lower bound one','T_lower',X(d,2),W(S(d,'c'),S(1,'u'),S(1,'v')),[('dec','v')],W(S(d),S(1),S(0)),
         'old OAE Y_d(1)=1; d>=5>=3')
    case('T lower bound does not mean equality','T_lower',X(d,2),W(S(d,'c'),S(1,'u'),S(1,'v')),
         [('merge','u','v')],W(S(d),S(2)),'old D/C terminal-two=2 excludes value 2 from X(d,2)')
    case('T(1) response from terminal3','T_lower',W(S(d),S(1),S(3)),W(S(d,'c'),S(1,'u'),S(3,'t')),
         [('dec','t')],W(S(d),S(1),S(2)),'new T_d(1)=1')

    # X, parity-partitioning arbitrary tail positions rather than numerical sampling.
    n=4+2*h
    src=W(S(d,'c'),R(n))
    direct('X central decrement','X',X(d,n),src,('dec','c'),'even exclusion at d-1>=4')
    src=W(S(d,'c'),S(1,'v','r'),R(n-1))
    case('X initial interface','X',X(d,n),src,[('merge','c','v')],X(d+1,n-1),'even exclusion at d+1>=6, n-1>=3')
    src=W(S(d,'c'),R(n-1),S(1,'v','r'))
    case('X final decrement','X',X(d,n),src,[('dec','v')],W(S(d),R(n-1),S(0)),'old Y_d(n-1)=1','right remainder 0')
    case('X final deletion','X',X(d,n),src,[('drop','v')],X(d,n-1),'old odd-outer-total P')
    src=W(S(d,'c'),R(n-2),S(1,'v','r'),S(1,'f','r'))
    case('X penultimate decrement','X',X(d,n),src,[('dec','v'),('dec','c')],F(d-1,n-2),
         'old D/C even F=2','right remainder 1')
    for eps in (0,1):
        left,right=2*a+eps,2*b+1-eps
        total=left+right+3
        domain(f'X zero-gap parity class {eps}: n',total,4,0)
        src=W(S(d,'c'),R(left),S(1,'v','r'),R(right),S(1,'w','r'),S(1,'f','r'))
        case(f'X internal decrement parity {eps}','X',X(d,total),src,[('dec','v'),('dec','w')],Z(d,left,right),
             'separate hash-pinned new Z=2','right remainder >=2; left parity '+str(eps))
        left,right=2*a+eps,2*b+eps
        total=left+right+4
        domain(f'X merged-gap parity class {eps}: n',total,4,0)
        src=W(S(d,'c'),R(left),S(1,'u','r'),S(1,'v','r'),R(right),S(1,'w','r'),S(1,'f','r'))
        case(f'X internal merge parity {eps}','X',X(d,total),src,[('merge','u','v'),('dec','w')],J(d,left,right),
             'new J=2','right remainder >=2; left parity '+str(eps))
    left=1+2*h; total=left+3
    src=W(S(d,'c'),R(left),S(1,'u','r'),S(1,'v','r'),S(1,'f','r'))
    case('X merge before final one','X',X(d,total),src,[('merge','u','v'),('dec','c')],E(d-1,left),
         'new E at d-1>=4','right remainder 1')
    src=W(S(d,'c'),R(2),S(1,'u','r'),S(1,'v','r'))
    case('X final merge n=4','X',X(d,4),src,[('merge','u','v')],W(S(d),R(2),S(2)),
         'independently proved new T_d(2)=1','right remainder 0; n=4')
    src=W(S(d,'c'),R(4+2*h),S(1,'u','r'),S(1,'v','r'))
    case('X final merge n>=6','X',X(d,6+2*h),src,[('merge','u','v'),('drop','m')],X(d,4+2*h),
         'X induction at even n-2>=4','right remainder 0; n>=6',(6+2*h,4+2*h,2))

    # Section 8's two new exclusions: each is genuinely one legal decrement.
    src=W(S(1,'a'),S(1,'b'),S(0,'z'),S(1,'v'),S(d,'c'),R(n))
    target=W(S(1),S(1),S(0),S(0),S(d),R(n))
    case('first C-strip consequence','C_consequences',src,src,[('dec','v')],target,'new C strip=2')
    src=W(S(1,'a'),S(1,'b'),S(1,'v'),S(0,'z'),S(d,'c'),R(n))
    case('second C-strip consequence','C_consequences',src,src,[('dec','v')],target,'new C strip=2')

def grammar_sites(parts):
    """Generate all possible move-site categories from fixed/run block grammar.
    Fixed 0 is never decremented and never empty.  An intervening star-run can
    vanish, so boundaries skipping only such runs are also generated.
    """
    sites=set()
    for label,kind in parts:
        if kind!='zero': sites.add('D:'+label)
        if kind=='run': sites.add('M:'+label+'|'+label)
    for i,(left,_) in enumerate(parts):
        for j in range(i+1,len(parts)):
            if all(kind=='run' for _,kind in parts[i+1:j]): sites.add('M:'+left+'|'+parts[j][0])
            else: break
    sites.add('F:'+parts[-1][0]); return sites

def coverage_checks():
    grammars={
      'B':[('c','fixed'),('r','run'),('z','zero'),('t','fixed')],
      'M':[('c','fixed'),('r','run'),('z','zero'),('t','fixed')],
      'E':[('c','fixed'),('r','run'),('t','fixed'),('f','fixed')],
      'J':[('c','fixed'),('l','run'),('t','fixed'),('r','run'),('z','zero'),('f','fixed')],
      'X':[('c','fixed'),('r','run')],
    }
    for family,grammar in grammars.items():
        expected=grammar_sites(grammar); got=set(OBS['coverage'][family])
        assert got==expected,(family,'missing',sorted(expected-got),'extra',sorted(got-expected))
    expected_branches={
      ('M','D:c'):{'q=0','q>0'},('M','D:r'):{'last run 1','nonlast run 1'},('M','M:z|t'):{'q=0','q>0'},
      ('E','D:c'):{'p=0','p>0'},('E','D:r'):{'last run 1','nonlast run 1'},
      ('J','D:c'):{'p=0','p>0'},('J','D:t'):{'s=0','s>0'},('J','D:l'):{'last left-run 1','nonlast left-run 1'},
      ('J','D:r'):{'last right-run 1','nonlast right-run 1'},('J','M:z|f'):{'s=0','s>0'},
      ('X','D:r'):{'right remainder 0','right remainder 1','right remainder >=2; left parity 0','right remainder >=2; left parity 1'},
      ('X','M:r|r'):{'right remainder 0; n=4','right remainder 0; n>=6','right remainder 1',
                     'right remainder >=2; left parity 0','right remainder >=2; left parity 1'},
    }
    for (family,site),branches in expected_branches.items():
        assert set(OBS['coverage'][family][site])==branches,(family,site)
    OBS['coverage_justification']={
       'block_grammar':{f:sorted(grammar_sites(g)) for f,g in grammars.items()},
       'partitions':'Zero/positive run; last/nonlast position; X tail remainder 0,1,>=2; even n=4 or >=6; two exhaustive parity classes.',
       'W':'All suffix letter deletions covered by exact DFA deletion-budget language, including both terminal Ns.',
       'T':'All positive coordinates, all adjacent coordinate pairs, and the final coordinate are enumerated symbolically for the explicitly finite t=1,2.',
       'prefix':'Every prefix E and N is included, including the final prefix N/interface.'}

def prefix_checks():
    for name,letters in [('D','EENN'),('C','ENENNN')]:
        original=[(z,i) for i,z in enumerate(letters)]+[('#',len(letters))]
        for pos,letter in enumerate(letters):
            indices=[i for i,z in enumerate(letters) if z==letter]
            occurrence=indices.index(pos); partner=indices[occurrence^1]
            after=[x for x in original if x[1]!=pos]
            while after and after[0][0]=='N': after.pop(0)
            assert any(i==partner for _,i in after),'partner was lost during normalization'
            after=[x for x in after if x[1]!=partner]
            while after and after[0][0]=='N': after.pop(0)
            raw=''.join(x for x,_ in after); assert raw.endswith('#')
            target=raw[:-1]
            expected= ('' if letter=='E' else 'EE') if name=='D' else ('' if letter=='E' else ('EENN' if occurrence<2 else 'ENEN'))
            assert target==expected,(name,pos,target,expected)
            OBS['prefix_pairs'].append({'prefix':name,'first':letter+str(occurrence+1),
              'reply':letter+str((occurrence^1)+1),'survives_first_normalization':True,
              'target_raw_prefix':target,'target':{'':'empty','EE':'empty with central +2','EENN':'D','ENEN':'S'}[target]})

def static_dfa(data):
    """Parse only the two static assignments. Never import or execute old code."""
    tree=ast.parse(data.decode()); transition=None; accepting=None
    for statement in tree.body:
        if not isinstance(statement,ast.Assign): continue
        names=[t.id for t in statement.targets if isinstance(t,ast.Name)]
        if 'TRANSITIONS' in names: transition=ast.literal_eval(statement.value)
        if 'ACCEPTING' in names:
            value=statement.value
            if isinstance(value,ast.Call):
                assert isinstance(value.func,ast.Name) and value.func.id=='frozenset'
                value=value.args[0]
            accepting=set(ast.literal_eval(value))
    assert transition is not None and accepting is not None and len(transition)==17
    return transition,accepting

def dfa_checks(delta,accepting):
    def ordinary(state,word):
        for ch in word: state=delta[state][ch=='N']
        return state
    # State product is (DFA state, number of deletions performed), budget exactly one.
    def literal(states,word,budget):
        for ch in word:
            nxt=set()
            for state,used in states:
                nxt.add((delta[state][ch=='N'],used))
                if used<budget: nxt.add((state,used+1))
            states=nxt
        return states
    def star(states,word,budget):
        seen=set(states); work=deque(states)
        while work:
            x=work.popleft()
            for y in literal({x},word,budget):
                if y not in seen: seen.add(y); work.append(y)
        assert len(seen)<=17*(budget+1)
        return seen
    # Canonical suffix W=EEEE(EE)* N (EN)* EENN retains initial E and final N
    # after ANY one-letter deletion; no canonical trimming is being ignored.
    patterns=[
      ('W_all_suffix_children',[('lit','EEEE'),('star','EE'),('lit','N'),('star','EN'),('lit','EENN')],1),
      ('W_plus2_all_suffix_children',[('lit','EEEEEE'),('star','EE'),('lit','N'),('star','EN'),('lit','EENN')],1),
      ('W_last_N_exception',[('lit','EEEE'),('star','EE'),('lit','N'),('star','EN'),('lit','EEN')],0),
    ]
    for label,pattern,budget in patterns:
        for prefix,word in [('bare',''),('S','ENEN'),('D','EENN'),('C','ENENNN')]:
            state=ordinary(0,word); states={(state,0)}; stages=[]
            for kind,segment in pattern:
                states=(star if kind=='star' else literal)(states,segment,budget)
                stages.append({'kind':kind,'letters':segment,'reachable_product_states':sorted([list(z) for z in states])})
            final={s for s,used in states if used==budget}
            assert final and final<=accepting,(label,prefix,final)
            OBS['DFA_closures'].append({'language':label,'prefix':prefix,'budget':budget,
              'final_states':sorted(final),'accepting':True,'stages':stages})
    # Check the exact identity written in the draft, independently of its prose.
    assert ordinary(0,'EEEEN')==5 and ordinary(5,'EN')==5 and ordinary(5,'EEN')==2
    OBS['DFA_explicit_identity']={'E4N_from_0':5,'EN_from_5':5,'EEN_from_5':2}

def domain_and_dependency_checks():
    for name,x,m,parity in [
      ('even c baseline',c,4,0),('odd d baseline',d,5,1),('D central spill for c',c+2,4,0),
      ('D central spill for d',d+2,5,1),('M q=0 rectangle / E p=0 terminal-two',c-1,3,1),
      ('J even-F target',d+1,4,0),('J E / X even-F target',d-1,4,0),
      ('X induction target n-2',4+2*h,4,0),('X Y tail',3+2*h,1,1),
      ('X E run',1+2*h,0,None),('X F run',2+2*h,0,None),
      ('B EE shortest initial block',c-1,2,None),('T EE shortest initial block',d-1,2,None)]:
        domain(name,x,m,parity)
    # Exact boundary lengths and required parity of J's two witnesses and W.
    for name,length,parity in [
      ('W NN suffix',c+2*p+5,1),('J deletion witness',d+2*p+2*q+5,0),
      ('J decrement witness',d+2*p+2*q+6,1)]:
        assert length.parity()==parity
        OBS['domain_checks'].append({'name':name,'word_length':str(length),'parity':parity})
    levels=['EvenX','B','M','NoTwo3','W','E','J','T_lower','T1','T_noone3','T2','X']
    local={'EvenX':[],'B':[],'M':['B'],'NoTwo3':['M'],'W':[],
           'E':['EvenX','NoTwo3','W'],'J':['E'],'T_lower':[],
           'T1':['T_lower'],'T_noone3':['T1'],'T2':['T_lower','T_noone3'],
           'X':['EvenX','E','J','T2']}
    nodes=[(pref,fam) for pref in ['D','C'] for fam in levels]
    order={node:i for i,node in enumerate(nodes)}; edges=[]
    for node in nodes:
        pref,fam=node
        for dep in local[fam]:
            target=(pref,dep); assert order[target]<order[node]; edges.append([list(node),list(target)])
        if pref=='C' and fam in ('B','M','W','E','J','T1','T2','X'):
            target=('D',fam); assert order[target]<order[node]; edges.append([list(node),list(target)])
    OBS['dependency_graph']={'topological_order':[list(x) for x in nodes],'edges_to_dependencies':edges,
      'external_inputs':['fixed old bare/S auxiliary facts','fixed old D/C row,rectangle,terminal-two,F values','separately verified new Z'],
      'new_Z_dependency_edges':[[['D','X'],['new_Z','D']],[['C','X'],['new_Z','C']]],
      'meaning_of_independence':'The new Z and D/C statements are independent of the target A-prefixed X(4,4); the D/C X proof DOES depend on the new Z theorem.',
      'within_family_inductions':'M on q; E on p; J on p+s; X on even n; every recursive repair recorded with a strict affine drop.',
      'not_assumed':'D/C X(d,2)=2; R-prefixed X=2; A-prefixed E/J=2; X_d(4,4)=2'}
    OBS['input_domain_audit']=[
      {'fact':'OAE prefix preserves P/N for canonical EE-initial suffix','source':'Old 3.1','used_for':['B zero children','M deletion','E deletion','J deletion','T P children','X zero endpoint'],
       'check':'All suffix leading increments are at least 3 (or at least 4 for T); D,C,S are explicitly OAE in fixed Four I.'},
      {'fact':'OAE Y_d(n)=1','source':'Old Theorem 3','domain':'odd d>=3, odd n>=1',
       'substitutions':['d>=5,n=1 for T lower bound','d>=5,n-1>=3 odd for X']},
      {'fact':'Protected EEE/NNN odd-length SG-1 lift','source':'Four I.1','domain':'finite prefixes D,R,C,A; canonical odd-length suffix beginning EEE and ending NNN',
       'substitution':'J final-1 decrement, length d+2p+2s+6 odd; NOT used for W, which ends NN'},
      {'fact':'bare/S B,M,E','source':'Old 6.1-6.2; S2 4','domain':'even c>=4, all run lengths>=0','shift':'c+2 remains in domain'},
      {'fact':'bare/S J','source':'Old 6.4; S2 5.2','domain':'odd d>=5, p,s>=0','shift':'d+2 remains in domain'},
      {'fact':'bare/S T(1),T(2)','source':'Old 7; S2 6','domain':'odd d>=5; t is exactly 1 or 2','shift':'d+2 remains in domain'},
      {'fact':'bare/S X strip','source':'Old Theorem 8; S2 Theorem 7','domain':'odd d>=5, even n>=4','shift':'d+2 remains in domain'},
      {'fact':'D/C positive even row=2','source':'Four I.2 / I.6','domain':'positive even c','substitution':'c>=4'},
      {'fact':'D/C odd rectangle=2','source':'Four I.2 / I.6','domain':'odd d>=3','substitution':'c-1>=3 including c=4'},
      {'fact':'D/C odd terminal-two=2','source':'Support 4 / First 5 item 1','domain':'odd d>=3','substitution':'c-1>=3 including c=4; also d>=5 in X(d,2) warning'},
      {'fact':'D/C F even one zero=2','source':'Four I.2 / I.7','domain':'even c>=4,q>=0','substitutions':['c','d+1>=6','d-1>=4']},
      {'fact':'D/C F odd two zeros=2','source':'Four I.2 / I.7','domain':'odd d>=5,q>=0','substitution':'J distinguished-2 decrement with q=p+s>=0'},
      {'fact':'D/C Z=2','source':'hash-pinned new two-gap theorem','domain':'odd d>=5,p,q>=0','substitution':'X zero-gap tail length r>=2 maps q=r-2>=0','treatment':'accepted independent input; not retested'}]

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--repo',type=Path,default=Path('.'))
    ap.add_argument('--dc',type=Path,help='Default: REPO/research/CRIM4_Q_DC_PREFIX_X_STRIPS.md')
    ap.add_argument('--z',type=Path,help='Default: REPO/research/CRIM4_Q_FOUR_LEFT_TWO_GAPS.md')
    ap.add_argument('--status-baseline',type=Path,help='Original verified draft; only Status-line changes allowed')
    ap.add_argument('--out',type=Path,default=Path(__file__).with_name('crim4_q_v4_dc_fresh_verifier_observations.json'))
    args=ap.parse_args()
    dc=args.dc or args.repo/'research/CRIM4_Q_DC_PREFIX_X_STRIPS.md'
    zz=args.z or args.repo/'research/CRIM4_Q_FOUR_LEFT_TWO_GAPS.md'
    delivery=dc.read_bytes(); actual=hashlib.sha256(delivery).hexdigest()
    if actual not in (DELIVERY_SHA,FINAL_SHA):
        assert args.status_baseline,'Changed delivery needs --status-baseline for exact Status-only delta'
        before=args.status_baseline.read_bytes(); assert hashlib.sha256(before).hexdigest()==DELIVERY_SHA
        def strip_status(data): return b'\n'.join(x for x in data.split(b'\n') if not x.startswith(b'**Status:**'))
        assert strip_status(before)==strip_status(delivery),'Non-Status mathematical delta requires fresh review'
        assert sum(x.startswith(b'**Status:**') for x in before.split(b'\n'))==1
        assert sum(x.startswith(b'**Status:**') for x in delivery.split(b'\n'))==1
    stripped=b'\n'.join(x for x in delivery.split(b'\n') if not x.startswith(b'**Status:**'))
    assert hashlib.sha256(stripped).hexdigest()==NON_STATUS_SHA
    assert sum(x.startswith(b'**Status:**') for x in delivery.split(b'\n'))==1
    OBS['hashes'].append({'path':str(dc),'sha256':actual,'baseline_sha256':DELIVERY_SHA,
      'status_only_delta':actual!=DELIVERY_SHA,'non_status_body_sha256':NON_STATUS_SHA})
    zdata=zz.read_bytes(); assert hashlib.sha256(zdata).hexdigest()==Z_SHA
    OBS['hashes'].append({'path':str(zz),'sha256':Z_SHA,'role':'separately verified input, not retested here'})
    old={}
    for name,expected in OLD_SHA.items():
        data=subprocess.check_output(['git','-C',str(args.repo),'show',COMMIT+':research/'+name])
        actual=hashlib.sha256(data).hexdigest(); assert actual==expected,(name,actual,expected)
        OBS['hashes'].append({'path':'research/'+name,'commit':COMMIT,'sha256':actual}); old[name]=data
    delta,accepting=static_dfa(old['crim4_family_automaton_check.py'])
    prefix_checks(); build_cases(); coverage_checks(); dfa_checks(delta,accepting); domain_and_dependency_checks()
    OBS['verdict']={'P0':0,'P1':0,'P2':0,'status':'PASS within stated conditional input boundary',
      'condition':'The hash-pinned Z theorem is accepted as a separately verified new input, as instructed.',
      'scope':'D/C odd d>=5, even n>=4 strips and the two C-target exclusions only; reduction checked by parent verifier.'}
    args.out.write_text(json.dumps(OBS,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'status':OBS['verdict']['status'],'prefix_first_deletions':len(OBS['prefix_pairs']),
      'symbolic_cases':len(OBS['symbolic_cases']),'DFA_language_prefix_closures':len(OBS['DFA_closures']),
      'domain_observations':len(OBS['domain_checks']),'P0':0,'P1':0,'P2':0,'out':str(args.out)},ensure_ascii=False))

if __name__=='__main__': main()
