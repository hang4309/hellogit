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
    return '('+','.join(str(b) if a==0 else 'd'+('+'+str(b) if b>0 else str(b) if b<0 else '') for a,b in t)+')'
def read(q,w):
    for ch in w:q=TRANSITIONS[q][ch=='N']
    return q
def const_word(t):
    assert all(a==0 for a,b in t)
    return ''.join('E'*b+'N' for a,b in t)
def profile(t,minimum):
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

d=(1,0)
C=pos((1,0,1,0,0,1,d,0,1))
operations=moves(C,3)
groups={}
for label,child in operations:groups.setdefault(child,[]).append(label)
rows=list(groups)
manual=[
    (['D1'],pos((1,0,0,1,d,0,1))),
    (['D3'],pos((1,0,0,0,0,1,d,0,1))),
    (['D6'],pos((1,0,1,0,0,0,d,0,1))),
    (['D7'],pos((1,0,1,0,0,1,(1,-1),0,1))),
    (['D9'],pos((1,0,1,0,0,1,d,0,0))),
    (['M12','M23'],pos((1,1,0,0,1,d,0,1))),
    (['M34','M45','M56'],pos((1,0,1,0,1,d,0,1))),
    (['M67'],pos((1,0,1,0,0,(1,1),0,1))),
    (['M78','M89'],pos((1,0,1,0,0,1,d,1))),
    (['drop'],pos((1,0,1,0,0,1,d,0))),
]
assert len(operations)==14 and len(rows)==10
assert [(groups[c],c) for c in rows]==manual
pairs=[{'i':i,'j':j,**distinct_equations(rows[i],rows[j],3)} for i in range(len(rows)) for j in range(i+1,len(rows))]
data={'role':'author exploration; no nimbers calculated','pin':PIN,'dfa_sha256':hashlib.sha256(raw).hexdigest(),'parent':text(C),'domain':'odd d>=3','parent_profile':profile(C,3),'raw_operations':len(operations),'distinct_rows':len(rows),'pairs':pairs,'rows':[{'operations':groups[c],'tuple':text(c),'affine_tuple':c,'profile':profile(c,3)} for c in rows]}
(ROOT/'c_observations.json').write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps(data,indent=2))
