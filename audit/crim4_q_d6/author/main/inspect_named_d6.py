#!/usr/bin/env python3
"""New symbolic one-step D6 drafting ledger; no SG evaluation or recursion."""
import ast
import json
from pathlib import Path

SOURCE = Path('/workspace/scratch/ed9e1de5dec9/open-math-research/research/crim4_family_automaton_check.py')
tree = ast.parse(SOURCE.read_text())
TRANSITIONS = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'TRANSITIONS' for t in n.targets))
ACCEPTING = {0,1,2,4,10,14,16}
d = (1,0)
def A(x): return x if isinstance(x,tuple) else (0,x)
def tuple_(xs): return tuple(map(A,xs))
def plus(x,y): return (x[0]+y[0],x[1]+y[1])
def trim(xs):
    while xs and xs[0] == (0,0): xs=xs[1:]
    return tuple(xs)
def render(xs):
    def one(x):
        a,b=x
        if not a: return str(b)
        return 'd'+('+'+str(b) if b>0 else str(b) if b<0 else '')
    return '('+','.join(map(one,xs))+')'
def step(xs):
    out=[]
    for i,x in enumerate(xs):
        if x[0] or x[1]>0:
            ys=list(xs); ys[i]=plus(x,(0,-1))
            out.append((f'D{i+1}',trim(ys)))
    for i in range(len(xs)-1):
        out.append((f'M{i+1}{i+2}',xs[:i]+(plus(xs[i],xs[i+1]),)+xs[i+2:]))
    out.append(('drop',xs[:-1]))
    return out
def read(q,w):
    for c in w:q=TRANSITIONS[q][c=='N']
    return q
def profile(xs):
    variables=[i for i,x in enumerate(xs) if x[0]]
    if not variables:
        w=''.join('E'*b+'N' for a,b in xs)
        s=read(0,w)
        return dict(w=w,s=s,P=s in ACCEPTING)
    assert len(variables)==1
    i=variables[0]
    def word(items):
        assert all(a==0 and b>=0 for a,b in items)
        return ''.join('E'*b+'N' for a,b in items)
    u=word(xs[:i]); v='N'+word(xs[i+1:]); a,b=xs[i]
    assert a==1 and 3+b>=0
    q=read(0,u); r=read(q,'E'*(3+b)); ee=read(r,'EE')
    assert r==ee
    s=read(r,v)
    return dict(u=u,q=q,b=b,seed=3+b,r=r,EE=ee,v=v,s=s,P=s in ACCEPTING)

FAMILIES={
 'L5':tuple_([1,1,1,1,1,0,d]),
 'H3':tuple_([1,1,1,0,d,1,1]),
 'R':tuple_([1,1,0,1,0,d,0]),
 'S':tuple_([1,1,1,0,0,d,0]),
 'U':tuple_([1,2,1,0,d,0]),
 'B':tuple_([1,1,1,0,d]),
 'A2':tuple_([1,1,0,d,1]),
 'A':tuple_([1,1,1,1,0,d,1]),
 'T5':tuple_([1,1,1,1,0,0,d,1,0]),
 'H':tuple_([1,1,1,1,1,0,d,1,1]),
}
for name,parent in FAMILIES.items():
    grouped={}
    for label,child in step(parent):grouped.setdefault(child,[]).append(label)
    print(name,render(parent),'raw',len(step(parent)),'distinct',len(grouped))
    for child,labels in grouped.items():
        p=profile(child)
        print(','.join(labels),render(child),json.dumps(p,sort_keys=True))
