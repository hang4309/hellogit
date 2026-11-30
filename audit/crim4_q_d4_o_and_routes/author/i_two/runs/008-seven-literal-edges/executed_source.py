#!/usr/bin/env python3
"""Seven literal single-operation identities; no child-table expansion."""
from pathlib import Path
def k(x):return (0,x)
def t(*v):return tuple(k(x) if isinstance(x,int) else x for x in v)
def fmt(v):return '('+','.join(str(b) if a==0 else ('d'+(f'+{b}' if b>0 else str(b) if b<0 else '')) for a,b in v)+')'
def apply(v,op,index=None):
    if op=='drop':return v[:-1]
    j=index-1
    if op=='D':
        a,b=v[j];assert a*3+b>0
        w=list(v);w[j]=(a,b-1)
        while w and w[0]==k(0):w.pop(0)
        return tuple(w)
    assert op=='M'
    a,b=v[j];c,e=v[j+1]
    return v[:j]+((a+c,b+e),)+v[j+2:]
d=(1,0);plus=(1,1)
I=t(1,1,1,1,1,d,1)
edges=[
 ('I_D4_child',t(1,1,1,0,1,d,1),'D',1,t(1,1,0,1,d,1)),
 ('I_M45_child',t(1,1,1,2,d,1),'D',1,t(1,1,2,d,1)),
 ('I_M56_child',t(1,1,1,1,plus,1),'drop',None,t(1,1,1,1,plus)),
 ('I_M67_child',t(1,1,1,1,1,plus),'D',1,t(1,1,1,1,plus)),
 ('L_D4',t(1,1,1,2,1,d,1),'D',4,I),
 ('R_M34',t(1,1,1,0,1,1,d,1),'M',3,I),
 ('R_M45',t(1,1,1,0,1,1,d,1),'M',4,I),
]
for name,start,op,i,target in edges:
    assert apply(start,op,i)==target,(name,apply(start,op,i),target)
    print('LEGAL_EDGE',name,fmt(start),op,i,fmt(target))
print('Four accepted-value reply identities and three conditional L/R-to-I identities checked.')
