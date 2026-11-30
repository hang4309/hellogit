#!/usr/bin/env python3
"""Independent 18-child affine audit; no SG evaluation or parameter sweep."""
from dataclasses import dataclass
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import sympy as s

ROOT=Path('/workspace/scratch/261f044369bd')
DRAFT=ROOT/'q_v4_reduction_draft.md'
EXPECTED='474d8003a19084a4c085280eeb2a7c15a882de5525234118b949fdca4be00ace'
h,k=s.symbols('h k',integer=True,nonnegative=True)
d=2*h+5
checks=[]
def verify(name,condition,observed):
    assert bool(condition),(name,observed)
    checks.append({'check':name,'observed':observed})
def digest(path): return sha256(path.read_bytes()).hexdigest()
def canon(t):
    t=list(t)
    while t and t[0]==0: t.pop(0)
    return tuple(t)
def dec(t,i):
    t=list(t); assert s.sympify(t[i]).is_positive
    t[i]-=1
    return canon(t)
def merge(t,i): return t[:i]+(s.expand(t[i]+t[i+1]),)+t[i+2:]
def drop(t): return canon(t[:-1])
def txt(t): return [str(x) for x in t]
verify('frozen reduction draft hash',digest(DRAFT)==EXPECTED,digest(DRAFT))

parent=(1,1,1,1,d,1,1,1,1)
labels=[f'D{i}' for i in range(1,10)]+[f'M{i},{i+1}' for i in range(1,9)]+['Delete final 1']
actual=[dec(parent,i) for i in range(9)]+[merge(parent,i) for i in range(8)]+[drop(parent)]
expected=[
 (1,1,1,d,1,1,1,1),(1,0,1,1,d,1,1,1,1),(1,1,0,1,d,1,1,1,1),
 (1,1,1,0,d,1,1,1,1),(1,1,1,1,d-1,1,1,1,1),(1,1,1,1,d,0,1,1,1),
 (1,1,1,1,d,1,0,1,1),(1,1,1,1,d,1,1,0,1),(1,1,1,1,d,1,1,1,0),
 (2,1,1,d,1,1,1,1),(1,2,1,d,1,1,1,1),(1,1,2,d,1,1,1,1),
 (1,1,1,d+1,1,1,1,1),(1,1,1,1,d+1,1,1,1),
 (1,1,1,1,d,2,1,1),(1,1,1,1,d,1,2,1),(1,1,1,1,d,1,1,2),
 (1,1,1,1,d,1,1,1),
]
for label,a,b in zip(labels,actual,expected):
    verify(label+' exact immediate child',a==b,{'actual':txt(a),'expected':txt(b)})
verify('complete immediate move count',len(actual)==18,{'positive_decrements':9,'adjacent_merges':8,'terminal_deletion':1})

def affine_noncollision(a,b):
    if len(a)!=len(b): return {'reason':'different coordinate count','lengths':[len(a),len(b)]}
    equations=[s.expand(x-y) for x,y in zip(a,b)]
    for i,e in enumerate(equations):
        if e!=0 and not e.free_symbols:
            return {'reason':'nonzero constant coordinate difference','coordinate':i,'difference':str(e)}
    roots=[]
    for e in equations:
        if e==0: continue
        poly=s.Poly(e,h); assert poly.degree()==1
        roots.append(s.cancel(-poly.nth(0)/poly.nth(1)))
    assert roots,'identical affine tuples'
    if len(set(roots))>1:
        return {'reason':'inconsistent required h values','roots':[str(x) for x in roots]}
    root=roots[0]
    assert not (root.is_integer and root>=0),('collision at h',root)
    return {'reason':'only possible h is outside nonnegative integers','root':str(root)}

collisions=[]
for i,j in combinations(range(18),2):
    witness=affine_noncollision(actual[i],actual[j])
    collisions.append({'pair':[labels[i],labels[j]],'witness':witness})
verify('153 universal affine noncollision checks',len(collisions)==153,
       {'pairs':len(collisions),'parameter':'h is any nonnegative integer; d=2h+5',
        'method':'exact coordinate equalities, no numerical instantiation'})

# Execute each asserted one-step response, including all still-unproved candidates.
reply_specs={
 'D2':(lambda t:dec(t,0),(1,1,d,1,1,1,1),'old S2 X strip'),
 'D3':(lambda t:dec(t,3),(1,1,0,0,d,1,1,1,1),'new C strip'),
 'D4':(lambda t:dec(t,2),(1,1,0,0,d,1,1,1,1),'new C strip'),
 'D6':(lambda t:dec(t,7),(1,1,1,1,d,0,1,0,1),'new A Z(0,1)'),
 'D7':(lambda t:dec(t,7),(1,1,1,1,d,1,0,0,1),'old A F_(d,2)(1)'),
 'D8':(lambda t:dec(t,4),(1,1,1,1,d-1,1,1,0,1),'old A F_(d-1,1)(2)'),
 'M1,2':(lambda t:merge(t,0),(3,1,d,1,1,1,1),'unproved R X target'),
 'M2,3':(lambda t:merge(t,0),(3,1,d,1,1,1,1),'unproved R X target'),
 'M3,4':(lambda t:merge(t,2),(1,1,d+2,1,1,1,1),'old S2 X strip'),
 'M4,5':(lambda t:merge(t,2),(1,1,d+2,1,1,1,1),'old S2 X strip'),
 'M6,7':(lambda t:dec(t,6),(1,1,1,1,d,2,0,1),'unproved A J(0,0)'),
 'M7,8':(lambda t:dec(t,4),(1,1,1,1,d-1,1,2,1),'unproved A E_(d-1)(1)'),
 'M8,9':(lambda t:drop(t),(1,1,1,1,d,1,1),'old X_d(4,2) base'),
}
for label,(op,target,contract) in reply_specs.items():
    child=actual[labels.index(label)]
    reply=op(child)
    verify(label+' exact single reply',reply==target,
           {'child':txt(child),'reply':txt(reply),'target':txt(target),'contract':contract})

# Eight prefix letters, with the full unbounded n encoded by one opaque run.
@dataclass(frozen=True)
class Ones:
    count:object
tail=Ones(2*k+4)
genparent=(1,1,1,1,d,tail)
prefix_children=[dec(genparent,i) for i in range(4)]+[merge(genparent,i) for i in range(4)]
prefix_ops=[lambda t:dec(t,0),lambda t:dec(t,0),lambda t:dec(t,3),lambda t:dec(t,2),
            lambda t:merge(t,0),lambda t:merge(t,0),lambda t:merge(t,2),lambda t:merge(t,2)]
prefix_targets=[(1,1,d,tail),(1,1,d,tail),(1,1,0,0,d,tail),(1,1,0,0,d,tail),
                (3,1,d,tail),(3,1,d,tail),(1,1,d+2,tail),(1,1,d+2,tail)]
prefix_names=['E1','E2','E3','E4','N1','N2','N3','N4']
for name,child,op,target in zip(prefix_names,prefix_children,prefix_ops,prefix_targets):
    reply=op(child)
    verify('unbounded prefix '+name+' exact one-step reply',reply==target,
           {'n':'2k+4 for arbitrary k>=0','child':txt(child),'reply':txt(reply)})

old_closed={'D1','D2','D5','D7','D8','D9','M3,4','M4,5','M5,6','M8,9','Delete final 1'}
new_z={'D6'}
new_c={'D3','D4'}
open_rows={'M1,2','M2,3','M6,7','M7,8'}
verify('precise old/new/open accounting',
       len(old_closed)==11 and len(new_z)==1 and len(new_c)==2 and len(open_rows)==4
       and len(old_closed|new_z|new_c)==14
       and old_closed|new_z|new_c|open_rows==set(labels)
       and sum(map(len,(old_closed,new_z,new_c,open_rows)))==18,
       {'old':sorted(old_closed),'new_Z':sorted(new_z),'new_C':sorted(new_c),
        'open':sorted(open_rows),'closed_total':14,'D7_counts_as':'old'})
verify('mex witness contracts',{'D1','D9','Delete final 1'}<=old_closed,
       {'zero_rows':['D1','Delete final 1'],'one_rows':['D9'],
        'equivalence':'mex=2 iff every one of four remaining options avoids 2'})

result={'draft_sha256':digest(DRAFT),'kind':'affine one-step identities and universal noncollision',
        'parameters':'d=2h+5 and n=2k+4 with arbitrary h,k>=0 integers',
        'math_inputs_status':'new C theorem must be independently approved before final reduction approval',
        'not_used':['SG evaluation','SG recursion','parameter samples','old tests'],
        'observations':checks,'observation_count':len(checks),'noncollision_witnesses':collisions}
out=ROOT/'scratchreview'/'v4_reduction_evidence.json'
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'all 18-child and 8-prefix identities verified',
                  'observations':len(checks),'affine_pairs':len(collisions),
                  'evidence':str(out),'evidence_sha256':digest(out)},ensure_ascii=False))
