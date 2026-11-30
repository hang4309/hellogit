#!/usr/bin/env python3
"""Fresh named one-step author tables and literal reply/conjugation identities.

All variable tables concern arbitrary odd d>=3. This script never assigns
a positive nimber, computes mex, invokes SG recursion, or expands a tree.
"""
from fractions import Fraction
from itertools import combinations
import json

TRANSITIONS = (
    (1,0),(2,3),(4,5),(6,7),(2,8),(8,2),(9,10),(8,3),(5,5),
    (11,12),(1,13),(9,14),(15,9),(15,10),(16,12),(12,12),(14,9),
)
ACCEPTING = {0,1,2,4,10,14,16}
D=(1,0)
def C(n): return (0,n)
def T(*coords): return tuple(D if item=='d' else (item if isinstance(item,tuple) else C(item)) for item in coords)
NAMED={
    'J':T(2,0,0,0,'d'),
    'L':T(1,1,0,0,0,'d'),
    'K':T(2,0,0,0,'d',0),
    'N':T(1,1,0,0,0,'d',0),
}

def step(state,word):
    for letter in word: state=TRANSITIONS[state][0 if letter=='E' else 1]
    return state
def fmt(coords):
    def f(x):
        a,b=x
        if not a: return str(b)
        assert a==1
        return 'd' if b==0 else 'd'+('+' if b>0 else '')+str(b)
    return '('+','.join(map(f,coords))+')'
def trim(coords):
    coords=list(coords)
    while coords and coords[0]==C(0): coords.pop(0)
    return tuple(coords)
def apply_one(parent,label):
    child=list(parent)
    if label=='drop': return parent[:-1]
    if label.startswith('D'):
        i=int(label[1:])-1; a,b=parent[i]
        assert a in (0,1) and 3*a+b>0, (fmt(parent),label)
        child[i]=(a,b-1)
        return trim(child)
    assert label.startswith('M') and len(label)==3
    i=int(label[1])-1; j=int(label[2])-1
    assert j==i+1
    a,b=parent[i]; aa,bb=parent[j]
    return parent[:i]+((a+aa,b+bb),)+parent[j+1:]
def operations(parent):
    labels=[f'D{i+1}' for i,p in enumerate(parent) if p!=C(0)]
    labels += [f'M{i+1}{i+2}' for i in range(len(parent)-1)]
    labels += ['drop']
    return [(label,apply_one(parent,label)) for label in labels]
def profile(coords):
    variable=[i for i,(a,b) in enumerate(coords) if a]
    if not variable:
        word=''.join('E'*b+'N' for a,b in coords)
        s=step(0,word)
        return {'fixed_word':word,'state':s,'P':s in ACCEPTING}
    assert len(variable)==1
    i=variable[0]; a,b=coords[i]; assert a==1
    u=''.join('E'*bb+'N' for aa,bb in coords[:i] if aa==0)
    v='N'+''.join('E'*bb+'N' for aa,bb in coords[i+1:] if aa==0)
    seed=3+b; assert seed>=0
    q=step(0,u); r=step(q,'E'*seed); ee=step(r,'EE'); s=step(r,v)
    assert ee==r, (fmt(coords),q,seed,r,ee)
    return {'prefix':u,'q':q,'seed':seed,'r':r,'EE':ee,'tail':v,'state':s,'P':s in ACCEPTING}
def obstruction(left,right):
    if len(left)!=len(right): return {'reason':'length'}
    root=None
    for i,((a,b),(aa,bb)) in enumerate(zip(left,right)):
        m=a-aa; v=b-bb
        if not m:
            if v: return {'reason':'constant','coordinate':i+1,'difference':v}
            continue
        candidate=Fraction(-v,m)
        if root is not None and root!=candidate:
            return {'reason':'inconsistent','coordinate':i+1,'first_root':str(root),'next_root':str(candidate)}
        root=candidate
    assert root is not None
    return {'reason':'unique_root','root':str(root),'inside_domain':root.denominator==1 and root>=3 and root.numerator%2==1}

tables={}
for name,parent in NAMED.items():
    raw=operations(parent); groups={}
    for label,child in raw: groups.setdefault(child,[]).append(label)
    rows=[{'operations':labels,'child':fmt(child),'affine':child,**profile(child)} for child,labels in groups.items()]
    pairs=[]
    for (i,left),(j,right) in combinations(enumerate(groups),2):
        result=obstruction(left,right)
        assert not result.get('inside_domain',False),(name,i,j,result)
        pairs.append({'i':i,'j':j,**result})
    tables[name]={'parent':fmt(parent),'raw':len(raw),'distinct':len(rows),'P':sum(x['P'] for x in rows),'rows':rows,'collisions':pairs}

# Every listed source is an expressly named child, checked for one literal move.
REPLIES=[
    ('J central IH',T(2,0,0,0,(1,-1)),'D5',T(2,0,0,0,(1,-2))),
    ('L central IH',T(1,1,0,0,0,(1,-1)),'D6',T(1,1,0,0,0,(1,-2))),
    ('N central to R4 even',T(1,1,0,0,0,(1,-1),0),'D2',T(1,0,0,0,0,(1,-1),0)),
    ('Cgap D2 child to old K',T(1,0,0,0,1,'d',1),'D1',T(1,'d',1)),
    ('Cgap D5 child to N',T(1,1,0,0,0,'d',1),'D7',T(1,1,0,0,0,'d',0)),
    ('Cgap D6 child to IH',T(1,1,0,0,1,(1,-1),1),'D6',T(1,1,0,0,1,(1,-2),1)),
    ('Cterm to N',T(1,1,0,0,1,'d',0),'D5',T(1,1,0,0,0,'d',0)),
    ('Cgap M12 child to Lold',T(2,0,0,1,'d',1),'M45',T(2,0,0,(1,1),1)),
    ('Cgap M56 child to F3 even',T(1,1,0,0,(1,1),1),'D2',T(1,0,0,0,(1,1),1)),
    ('Cgap M67 child to old Crow',T(1,1,0,0,1,(1,1)),'M56',T(1,1,0,0,(1,2))),
]
replies=[]
for name,parent,move,target in REPLIES:
    assert apply_one(parent,move)==target,(name,fmt(parent),move,fmt(target))
    replies.append({'name':name,'parent':fmt(parent),'move':move,'target':fmt(target)})

def boundary_word(coords):
    return ''.join('E'*a+'N' for a in coords)
def conjugate(coords):
    word=boundary_word(coords)
    reflected=''.join('N' if x=='E' else 'E' for x in word[::-1])
    result=[]; run=0
    for letter in reflected:
        if letter=='E': run+=1
        else: result.append(run); run=0
    assert run==0
    return tuple(result),word,reflected
BASES=[
    ('J1',(2,0,0,0,1),(1,4,0)),
    ('L1',(1,1,0,0,0,1),(1,4,1)),
    ('L drop',(1,1,0,0,0),(4,1)),
    ('Cgap1',(1,1,0,0,1,1,1),(1,1,1,3,1)),
]
bases=[]
for name,source,target in BASES:
    actual,word,reflected=conjugate(source)
    assert actual==target,(name,actual,target)
    bases.append({'name':name,'source':source,'word':word,'reflected_word':reflected,'target':actual})

print(json.dumps({'tables':tables,'literal_replies':replies,'conjugations':bases},indent=2))
