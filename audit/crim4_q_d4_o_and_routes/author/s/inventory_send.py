#!/usr/bin/env python3
"""The single named S_end one-step table; no SG calculation or recursion."""
import ast,hashlib,itertools,json
from pathlib import Path

base=Path(__file__).resolve().parent
raw=(base/'sources/research/crim4_family_automaton_check.py').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66'
for node in ast.parse(raw).body:
    if isinstance(node,ast.Assign):
        names=[t.id for t in node.targets if isinstance(t,ast.Name)]
        if 'TRANSITIONS' in names:
            trans=ast.literal_eval(node.value)
        if 'ACCEPTING' in names:
            assert isinstance(node.value,ast.Call) and node.value.func.id=='frozenset'
            accepting=frozenset(ast.literal_eval(node.value.args[0]))

def delta(q,word):
    for letter in word:
        q=trans[q][0 if letter=='E' else 1]
    return q

def const(v): return (0,v)
def form(*entries): return tuple(const(v) if isinstance(v,int) else v for v in entries)
def expr(entries):
    return '('+','.join(str(b) if a==0 else ('d'+(f'+{b}' if b>0 else str(b) if b<0 else '')) for a,b in entries)+')'

def one_step(entries,lower):
    out=[]
    for i,(a,b) in enumerate(entries):
        if a*lower+b>0:
            child=list(entries)
            child[i]=(a,b-1)
            while child and child[0]==(0,0): child.pop(0)
            out.append((f'D{i+1}',tuple(child)))
    for i in range(len(entries)-1):
        x,y=entries[i],entries[i+1]
        out.append((f'M{i+1}{i+2}',entries[:i]+((x[0]+y[0],x[1]+y[1]),)+entries[i+2:]))
    out.append(('drop',entries[:-1]))
    groups={}
    for op,t in out: groups.setdefault(t,[]).append(op)
    return out,groups

def eq_in_domain(x,y,lower,parity):
    if len(x)!=len(y): return False
    possible=None
    for (a,b),(c,e) in zip(x,y):
        if a==c:
            if b!=e: return False
        else:
            num,den=e-b,a-c
            if num%den: return False
            t=num//den
            if possible is not None and possible!=t: return False
            possible=t
    if possible is None: return True
    return possible>=lower and (parity is None or possible%2==parity)

def profile(entries,seed):
    variable=[i for i,(a,b) in enumerate(entries) if a]
    if not variable:
        word=''.join('E'*b+'N' for a,b in entries)
        return {'fixed_word':word,'state':delta(0,word)}
    assert len(variable)==1
    i=variable[0]
    a,b=entries[i]
    assert a==1 and seed+b>=0
    u=''.join('E'*t+'N' for a,t in entries[:i])
    v='N'+''.join('E'*t+'N' for a,t in entries[i+1:])
    q=delta(0,u); r=delta(q,'E'*(seed+b)); s=delta(r,v)
    return {'u':u,'q':q,'seed_exp':seed+b,'r':r,'EE_r':delta(r,'EE'),'v':v,'state':s,'P':s in accepting}

def show(name,entries,lower,parity,use_profile=True):
    raw,groups=one_step(entries,lower)
    print('TABLE',name,expr(entries),'LOWER',lower,'PARITY',parity)
    print('RAW',len(raw),'DISTINCT',len(groups))
    for child,ops in groups.items():
        pr=profile(child,lower) if use_profile else None
        if pr and 'r' in pr: assert pr['r']==pr['EE_r'],(name,ops,pr)
        print(','.join(ops),expr(child),json.dumps(pr,sort_keys=True) if pr else '')
    pairs=list(itertools.combinations(groups,2))
    for x,y in pairs: assert not eq_in_domain(x,y,lower,parity),(name,expr(x),expr(y))
    print('AFFINE_PAIRS',len(pairs),'ADDITIONAL_COLLISIONS',0)

if __name__=='__main__':
    show('S_end_odd',form(1,1,0,1,1,(1,0),1,1),3,1)
