#!/usr/bin/env python3
"""Three explicit affine one-step inventories and literal edges only.

No child recursion, SG assignment, mex calculation, sampled parameters,
or executable import from the accepted mathematics is used.
"""
import ast
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path

root=Path('/workspace/scratch/e844b1884790/q30_o_two_author')
parsed=ast.parse((root/'accepted/crim4_family_automaton_check.py').read_text())
for node in parsed.body:
    if isinstance(node,ast.Assign):
        names=[x.id for x in node.targets if isinstance(x,ast.Name)]
        if 'TRANSITIONS' in names: transitions=ast.literal_eval(node.value)
        if 'ACCEPTING' in names:
            assert isinstance(node.value,ast.Call) and isinstance(node.value.func,ast.Name) and node.value.func.id=='frozenset'
            accepting=frozenset(ast.literal_eval(node.value.args[0]))
def tup(*xs):
    return tuple((1,0) if x=='d' else x if isinstance(x,tuple) else (0,x) for x in xs)
def display(t):
    out=[]
    for a,b in t:
        assert a in (0,1)
        out.append(str(b) if not a else 'd' if not b else f'd{b:+d}')
    return '('+','.join(out)+')'
def trim(t):
    t=list(t)
    while t and t[0]==(0,0):t.pop(0)
    return tuple(t)
def move(t,label):
    if label=='drop':return t[:-1]
    if label[0]=='D':
        i=int(label[1:])-1;a,b=t[i]
        assert 3*a+b>0,(display(t),label)
        child=list(t);child[i]=(a,b-1)
        return trim(child)
    assert len(label)==3 and label[0]=='M'
    i=int(label[1])-1;j=int(label[2])-1;assert j==i+1
    a,b=t[i];aa,bb=t[j]
    return t[:i]+((a+aa,b+bb),)+t[j+1:]
def inventory(t):
    labels=[f'D{i+1}' for i,x in enumerate(t) if x!=(0,0)]
    labels.extend(f'M{i+1}{i+2}' for i in range(len(t)-1))
    labels.append('drop')
    groups={}
    for label in labels:groups.setdefault(move(t,label),[]).append(label)
    return labels,groups
def read(state,word):
    for letter in word:state=transitions[state][letter=='N']
    return state
def profile(t):
    variable=[i for i,x in enumerate(t) if x[0]]
    assert len(variable)==1
    i=variable[0];a,b=t[i];assert a==1
    prefix=''.join('E'*c+'N' for aa,c in t[:i] if not aa)
    tail='N'+''.join('E'*c+'N' for aa,c in t[i+1:] if not aa)
    q=read(0,prefix);seed=3+b;r=read(q,'E'*seed);ee=read(r,'EE');s=read(r,tail)
    assert seed>=0
    return {'prefix':prefix,'q':q,'seed':seed,'r':r,'EE':ee,'EE_fixed':ee==r,'tail':tail,'state':s if ee==r else None,'P':s in accepting if ee==r else None}
def unequal(left,right):
    if len(left)!=len(right):return {'reason':'length'}
    candidate=None
    for index,((a,b),(aa,bb)) in enumerate(zip(left,right),1):
        slope=a-aa;offset=b-bb
        if slope==0:
            if offset:return {'reason':'constant','coordinate':index,'difference':offset}
        else:
            root=Fraction(-offset,slope)
            if candidate is not None and root!=candidate:return {'reason':'inconsistent','coordinate':index,'first_root':str(candidate),'next_root':str(root)}
            candidate=root
    assert candidate is not None
    admissible=candidate.denominator==1 and candidate>=3 and candidate.numerator%2==1
    return {'reason':'unique_root','root':str(candidate),'inside_domain':admissible}
NAMED={
 'O':tup(1,1,1,0,0,1,'d',1,1),
 'Terminal2':tup(1,1,1,0,0,1,'d',2),
 'LowerPrefix':tup(1,0,0,1,'d',1,1),
}
tables={}
for name,parent in NAMED.items():
    labels,groups=inventory(parent)
    rows=[{'operations':ops,'child':display(child),'affine':child,**profile(child)} for child,ops in groups.items()]
    pairs=[]
    for (i,left),(j,right) in combinations(enumerate(groups),2):
        result=unequal(left,right)
        assert not result.get('inside_domain',False),(name,i,j,result)
        pairs.append({'i':i,'j':j,**result})
    tables[name]={'parent':display(parent),'raw':len(labels),'distinct':len(rows),'P':sum(row['P'] is True for row in rows),'unresolved_profiles':sum(row['P'] is None for row in rows),'rows':rows,'collisions':pairs}

EDGES=[
 ('O zero-merge child to accepted X42',tup(1,1,1,0,1,'d',1,1),'M34',tup(1,1,1,1,'d',1,1)),
 ('O central child to lower odd O',tup(1,1,1,0,0,1,(1,-1),1,1),'D7',tup(1,1,1,0,0,1,(1,-2),1,1)),
 ('O to accepted T5',NAMED['O'],'D9',tup(1,1,1,0,0,1,'d',1,0)),
 ('H to O',tup(1,1,1,0,1,1,'d',1,1),'D5',NAMED['O']),
]
edges=[]
for name,source,label,target in EDGES:
    assert move(source,label)==target,(name,display(move(source,label)),display(target))
    edges.append({'name':name,'source':display(source),'move':label,'target':display(target)})

base=(1,1,1,0,0,1,1,1,1)
word=''.join('E'*x+'N' for x in base)
reflected=''.join('N' if x=='E' else 'E' for x in word[::-1])
conjugate=[];run=0
for letter in reflected:
    if letter=='E':run+=1
    else:conjugate.append(run);run=0
assert run==0 and tuple(conjugate)==(1,1,1,1,3,1,1)
print(json.dumps({'tables':tables,'literal_edges':edges,'O1_conjugation':{'source':base,'word':word,'reflected_word':reflected,'target':conjugate}},indent=2))
