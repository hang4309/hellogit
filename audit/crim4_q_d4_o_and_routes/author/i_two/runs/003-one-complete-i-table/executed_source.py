#!/usr/bin/env python3
"""One named symbolic table I_d, with no child-table expansion or SG values."""
import ast,hashlib,itertools,json
from pathlib import Path
base=Path(__file__).resolve().parent
raw=(base/'sources/crim4_family_automaton_check.py').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66'
for n in ast.parse(raw).body:
    if isinstance(n,ast.Assign):
        keys=[x.id for x in n.targets if isinstance(x,ast.Name)]
        if 'TRANSITIONS' in keys: trans=ast.literal_eval(n.value)
        if 'ACCEPTING' in keys: accept=frozenset(ast.literal_eval(n.value.args[0]))
def delta(q,w):
    for x in w:q=trans[q][0 if x=='E' else 1]
    return q
def c(x):return (0,x)
def fmt(v):return '('+','.join(str(b) if a==0 else ('d'+(f'+{b}' if b>0 else str(b) if b<0 else '')) for a,b in v)+')'
def moves(v,minimum):
    out=[]
    for i,(a,b) in enumerate(v):
        if a*minimum+b>0:
            t=list(v);t[i]=(a,b-1)
            while t and t[0]==c(0):t.pop(0)
            out.append((f'D{i+1}',tuple(t)))
    for i in range(len(v)-1):
        x,y=v[i],v[i+1]
        out.append((f'M{i+1}{i+2}',v[:i]+((x[0]+y[0],x[1]+y[1]),)+v[i+2:]))
    out.append(('drop',v[:-1]));return out
def collision(x,y):
    if len(x)!=len(y):return False
    candidate=None
    for (a,b),(e,f) in zip(x,y):
        if a==e:
            if b!=f:return False
        else:
            z,k=f-b,a-e
            if z%k:return False
            t=z//k
            if candidate is not None and candidate!=t:return False
            candidate=t
    return candidate is None or (candidate>=3 and candidate%2==1)
def profile(v):
    i=next(j for j,(a,b) in enumerate(v) if a)
    a,b=v[i];assert a==1
    u=''.join('E'*x+'N' for a,x in v[:i]); tail='N'+''.join('E'*x+'N' for a,x in v[i+1:])
    q=delta(0,u);r=delta(q,'E'*(3+b));s=delta(r,tail)
    assert delta(r,'EE')==r,(v,q,r)
    return {'u':u,'q':q,'seed_exponent':3+b,'r':r,'EE_r':delta(r,'EE'),'v':tail,'state':s,'P':s in accept}
I=tuple(c(1) for _ in range(5))+((1,0),c(1))
raw_moves=moves(I,3);groups={}
for op,t in raw_moves:groups.setdefault(t,[]).append(op)
print('I_TABLE',fmt(I),'RAW',len(raw_moves),'DISTINCT',len(groups))
for t,ops in groups.items():print(','.join(ops),fmt(t),json.dumps(profile(t),sort_keys=True))
pairs=list(itertools.combinations(groups,2))
for x,y in pairs:assert not collision(x,y),(fmt(x),fmt(y))
print('AFFINE_DISTINCT_PAIRS',len(pairs),'ADDITIONAL_COLLISIONS',0)
print('One complete named I table only. No SG computation or parameter sampling.')
