#!/usr/bin/env python3
"""Fresh author bookkeeping: named one-step affine tables, never SG evaluation.

No source programs are imported or run. The literal DFA is transcribed from
research/crim4_family_automaton_check.py at accepted b7084d4. It establishes
only P/N through a full-domain prefix/seed/EE/tail identity.
"""
from fractions import Fraction
from itertools import combinations
import json

TRANSITIONS = (
    (1,0),(2,3),(4,5),(6,7),(2,8),(8,2),(9,10),(8,3),(5,5),
    (11,12),(1,13),(9,14),(15,9),(15,10),(16,12),(12,12),(14,9),
)
ACCEPTING = {0,1,2,4,10,14,16}
D = (1,0)
def C(n): return (0,n)
def T(*coords): return tuple(D if item == 'd' else C(item) for item in coords)
NAMED = {
    'Cgap': T(1,1,0,0,1,'d',1),
    'Cterm': T(1,1,0,0,1,'d',0),
    'T5': T(1,1,1,0,0,1,'d',1,0),
}

def step(state, word):
    for letter in word:
        state = TRANSITIONS[state][0 if letter == 'E' else 1]
    return state

def fmt(coords):
    def coord(x):
        a,b=x
        if a == 0: return str(b)
        assert a == 1
        return 'd' if b == 0 else 'd'+('+' if b > 0 else '')+str(b)
    return '('+','.join(map(coord,coords))+')'

def trim(coords):
    coords = list(coords)
    while coords and coords[0] == C(0): coords.pop(0)
    return tuple(coords)

def operations(parent):
    out=[]
    for i,(a,b) in enumerate(parent):
        assert a in (0,1) and 3*a+b >= 0
        if (a,b) != C(0):
            assert 3*a+b > 0
            child=list(parent); child[i]=(a,b-1)
            out.append((f'D{i+1}',trim(child)))
    for i in range(len(parent)-1):
        x,y=parent[i:i+2]
        out.append((f'M{i+1}{i+2}',parent[:i]+((x[0]+y[0],x[1]+y[1]),)+parent[i+2:]))
    out.append(('drop',parent[:-1]))
    return out

def profile(coords):
    variable=[i for i,(a,b) in enumerate(coords) if a]
    assert len(variable)==1
    i=variable[0]; a,b=coords[i]; assert a == 1
    u=''.join('E'*v+'N' for aa,v in coords[:i] if aa==0)
    v='N'+''.join('E'*n+'N' for aa,n in coords[i+1:] if aa==0)
    seed=3+b; assert seed>=0
    q=step(0,u); r=step(q,'E'*seed); ee=step(r,'EE'); s=step(r,v)
    assert ee==r, {'tuple':fmt(coords),'u':u,'q':q,'seed':seed,'r':r,'EE':ee}
    return {'prefix':u,'q':q,'seed':seed,'r':r,'EE':ee,'tail':v,'state':s,'P':s in ACCEPTING}

def equality_obstruction(left,right):
    if len(left)!=len(right): return {'reason':'length'}
    root=None
    for i,((a,b),(aa,bb)) in enumerate(zip(left,right)):
        m=a-aa; c=b-bb
        if m==0:
            if c!=0: return {'reason':'constant','coordinate':i+1,'difference':c}
            continue
        candidate=Fraction(-c,m)
        if root is not None and root!=candidate:
            return {'reason':'inconsistent','first_root':str(root),'next_root':str(candidate),'coordinate':i+1}
        root=candidate
    assert root is not None, 'literal duplicate should already be grouped'
    collision=(root.denominator==1 and root>=3 and root.numerator%2==1)
    return {'reason':'unique_root','root':str(root),'inside_domain':collision}

results={}
for name,parent in NAMED.items():
    raw=operations(parent); grouped={}
    for label,child in raw: grouped.setdefault(child,[]).append(label)
    rows=[{'operations':labels,'child':fmt(child),'affine':child,**profile(child)} for child,labels in grouped.items()]
    collision=[]
    for (i,left),(j,right) in combinations(enumerate(grouped),2):
        check=equality_obstruction(left,right)
        assert not check.get('inside_domain',False), (name,i,j,check)
        collision.append({'i':i,'j':j,**check})
    results[name]={'parent':fmt(parent),'parent_profile':profile(parent),'raw':len(raw),'distinct':len(rows),'P':sum(row['P'] for row in rows),'rows':rows,'collisions':collision}
print(json.dumps(results,indent=2))
