"""Fresh author one-layer table for the single named family C_d.

No recursive game expansion or nimber evaluation. Only fixed literal DFA
data are extracted from the old source; its code is never executed.
"""
from pathlib import Path
from fractions import Fraction
from datetime import datetime, timezone
import ast
import hashlib
import json
import subprocess

PIN='ad41ccec394051a4014da064dd8f3180041d728f'
REPO=Path('/workspace/scratch/41e6a1a96562/open-math-research')
ROOT=Path(__file__).resolve().parent
raw=subprocess.check_output(['git','show',PIN+':research/crim4_family_automaton_check.py'],cwd=REPO)
for n in ast.parse(raw.decode()).body:
    if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='TRANSITIONS' for t in n.targets):
        TRANSITIONS=ast.literal_eval(n.value)
    if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='ACCEPTING' for t in n.targets):
        assert isinstance(n.value,ast.Call) and n.value.func.id=='frozenset'
        ACCEPTING=set(ast.literal_eval(n.value.args[0]))
assert len(TRANSITIONS)==17 and ACCEPTING=={0,1,2,4,10,14,16}

def pos(t):return tuple(x if isinstance(x,tuple) else (0,x) for x in t)
def text(t):
    return '('+','.join(str(b) if a==0 else 'x'+('+'+str(b) if b>0 else str(b) if b<0 else '') for a,b in t)+')'
def read(q,w):
    for ch in w:q=TRANSITIONS[q][ch=='N']
    return q
def const_word(t):
    assert all(a==0 for a,b in t)
    return ''.join('E'*b+'N' for a,b in t)
def profile(t,minimum):
    if all(a==0 for a,b in t):
        w=const_word(t);s=read(0,w)
        return {'fixed_word':w,'final_states':[s],'all_P':s in ACCEPTING,'all_N':s not in ACCEPTING}
    i,=tuple(j for j,(a,b) in enumerate(t) if a)
    a,b=t[i];assert a==1 and minimum+b>=0
    u=const_word(t[:i]);v='N'+const_word(t[i+1:])
    q=read(0,u);r=read(q,'E'*(minimum+b));seeds=[]
    while r not in seeds:
        seeds.append(r);r=read(r,'EE')
    finals=[read(s,v) for s in seeds]
    return {'u':u,'q':q,'exponent_offset':b,'minimum_exponent':minimum+b,'actual_seeds':seeds,'EE_images':[read(s,'EE') for s in seeds],'cycle_start':seeds.index(r),'v':v,'final_states':finals,'all_P':all(s in ACCEPTING for s in finals),'all_N':all(s not in ACCEPTING for s in finals)}
def moves(t,minimum):
    ans=[]
    for i,(a,b) in enumerate(t):
        if a*minimum+b==0:
            assert a==0
            continue
        assert a*minimum+b>0
        s=list(t);s[i]=(a,b-1)
        while s and s[0]==(0,0):del s[0]
        ans.append(('D'+str(i+1),tuple(s)))
    for i in range(len(t)-1):
        (a,b),(c,d)=t[i:i+2]
        ans.append(('M'+str(i+1)+str(i+2),t[:i]+((a+c,b+d),)+t[i+2:]))
    ans.append(('drop',t[:-1]))
    return ans
def distinct_equations(a,b,minimum):
    if len(a)!=len(b):return {'result':'unequal_lengths'}
    z=None
    for (p,q),(r,s) in zip(a,b):
        if p==r:
            if q!=s:return {'result':'inconsistent_constant'}
        else:
            t=Fraction(s-q,p-r)
            if z is not None and z!=t:return {'result':'inconsistent_equations'}
            z=t
    assert z is not None
    legal=z.denominator==1 and z>=minimum and (z-minimum)%2==0
    assert not legal,(text(a),text(b),z)
    return {'result':'outside_domain','only_solution':str(z)}

