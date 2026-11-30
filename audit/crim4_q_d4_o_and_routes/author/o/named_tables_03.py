#!/usr/bin/env python3
"""Two named short tables and eight literal replies; no positive-value engine."""
import ast
from fractions import Fraction
from itertools import combinations
import json
import pathlib

root=pathlib.Path('/workspace/scratch/e844b1884790/q30_o_author')
tree=ast.parse((root/'accepted/crim4_family_automaton_check.py').read_text())
for node in tree.body:
    if isinstance(node,ast.Assign):
        for name in node.targets:
            if isinstance(name,ast.Name) and name.id=='TRANSITIONS':
                TRANSITIONS=ast.literal_eval(node.value)
            if isinstance(name,ast.Name) and name.id=='ACCEPTING':
                assert isinstance(node.value,ast.Call) and isinstance(node.value.func,ast.Name) and node.value.func.id=='frozenset'
                ACCEPTING=frozenset(ast.literal_eval(node.value.args[0]))
def C(n):return (0,n)
def T(*coords):return tuple((1,0) if x=='d' else x if isinstance(x,tuple) else C(x) for x in coords)
def fmt(coords):
    def f(x):
        a,b=x
        if not a:return str(b)
        assert a==1
        return 'd' if not b else 'd'+('+' if b>0 else '')+str(b)
    return '('+','.join(map(f,coords))+')'
def step(state,word):
    for letter in word:state=TRANSITIONS[state][0 if letter=='E' else 1]
    return state
def trim(coords):
    coords=list(coords)
    while coords and coords[0]==C(0):coords.pop(0)
    return tuple(coords)
def apply_one(parent,label):
    if label=='drop':return parent[:-1]
    if label[0]=='D':
        i=int(label[1:])-1;a,b=parent[i]
        assert a in (0,1) and 3*a+b>0,(fmt(parent),label)
        child=list(parent);child[i]=(a,b-1)
        return trim(child)
    assert label[0]=='M' and len(label)==3
    i=int(label[1])-1;j=int(label[2])-1;assert j==i+1
    a,b=parent[i];aa,bb=parent[j]
    return parent[:i]+((a+aa,b+bb),)+parent[j+1:]
def operations(parent):
    labels=[f'D{i+1}' for i,x in enumerate(parent) if x!=C(0)]
    labels += [f'M{i+1}{i+2}' for i in range(len(parent)-1)]+['drop']
    return [(label,apply_one(parent,label)) for label in labels]
def profile(coords):
    indices=[i for i,(a,b) in enumerate(coords) if a]
    assert len(indices)==1
    i=indices[0];a,b=coords[i];assert a==1
    u=''.join('E'*bb+'N' for aa,bb in coords[:i] if not aa)
    v='N'+''.join('E'*bb+'N' for aa,bb in coords[i+1:] if not aa)
    seed=3+b;assert seed>=0
    q=step(0,u);r=step(q,'E'*seed);ee=step(r,'EE');s=step(r,v)
    assert ee==r,(fmt(coords),q,seed,r,ee)
    return {'prefix':u,'q':q,'seed':seed,'r':r,'EE':ee,'tail':v,'state':s,'P':s in ACCEPTING}
def obstruction(left,right):
    if len(left)!=len(right):return {'reason':'length'}
    root=None
    for i,((a,b),(aa,bb)) in enumerate(zip(left,right)):
        m=a-aa;v=b-bb
        if not m:
            if v:return {'reason':'constant','coordinate':i+1,'difference':v}
            continue
        candidate=Fraction(-v,m)
        if root is not None and root!=candidate:return {'reason':'inconsistent','coordinate':i+1,'first_root':str(root),'next_root':str(candidate)}
        root=candidate
    assert root is not None
    return {'reason':'unique_root','root':str(root),'inside_domain':root.denominator==1 and root>=3 and root.numerator%2==1}

NAMED={'Z0':T(2,0,0,0,1,'d',0),'Z1':T(3,0,0,1,'d',0)}
tables={}
for name,parent in NAMED.items():
    raw=operations(parent);groups={}
    for label,child in raw:groups.setdefault(child,[]).append(label)
    rows=[{'operations':labels,'child':fmt(child),'affine':child,**profile(child)} for child,labels in groups.items()]
    pairs=[]
    for (i,left),(j,right) in combinations(enumerate(groups),2):
        result=obstruction(left,right)
        assert not result.get('inside_domain',False),(name,i,j,result)
        pairs.append({'i':i,'j':j,**result})
    tables[name]={'parent':fmt(parent),'raw':len(raw),'distinct':len(rows),'P':sum(row['P'] for row in rows),'rows':rows,'collisions':pairs}

REPLIES=[
 ('T5 D1 child',T(1,1,0,0,1,'d',1,0),'drop',T(1,1,0,0,1,'d',1)),
 ('T5 D3 child',T(1,1,0,0,0,1,'d',1,0),'M12',T(2,0,0,0,1,'d',1,0)),
 ('T5 M23 child',T(1,2,0,0,1,'d',1,0),'M12',T(3,0,0,1,'d',1,0)),
 ('T5 M67 child',T(1,1,1,0,0,(1,1),1,0),'M12',T(2,1,0,0,(1,1),1,0)),
 ('F0 last child',T(2,0,0,0,1,'d',1),'D7',T(2,0,0,0,1,'d',0)),
 ('F1 last child',T(3,0,0,1,'d',1),'D6',T(3,0,0,1,'d',0)),
 ('E last child',T(2,1,0,0,(1,1),1),'D5',T(2,1,0,0,'d',1)),
 ('O final decrement',T(1,1,1,0,0,1,'d',1,1),'D9',T(1,1,1,0,0,1,'d',1,0)),
]
replies=[]
for name,parent,label,target in REPLIES:
    assert apply_one(parent,label)==target,(name,fmt(parent),label,fmt(target))
    replies.append({'name':name,'parent':fmt(parent),'move':label,'target':fmt(target)})
print(json.dumps({'tables':tables,'literal_replies':replies},indent=2))
