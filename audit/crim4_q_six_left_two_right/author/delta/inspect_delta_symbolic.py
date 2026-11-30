"""One named Delta_d table only, odd d>=3; no SG code or tree search."""
import ast, json, hashlib
from pathlib import Path
from fractions import Fraction

f=Path('/workspace/scratch/261f044369bd/open-math-research/research/crim4_family_automaton_check.py')
assert hashlib.sha256(f.read_bytes()).hexdigest()=='74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66'
T=next(ast.literal_eval(x.value) for x in ast.parse(f.read_text()).body if isinstance(x,ast.Assign) and any(isinstance(z,ast.Name) and z.id=='TRANSITIONS' for z in x.targets))
accept={0,1,2,4,10,14,16}
C=lambda n:(0,n)
d=(1,0)
P=(C(1),C(1),C(0),C(1),C(1),d,C(0))
def trim(t):
    while t and t[0]==C(0): t=t[1:]
    return t
rows={}
for i,(a,b) in enumerate(P):
    if a or b>0: rows[f'D{i+1}']=trim(P[:i]+((a,b-1),)+P[i+1:])
for i in range(len(P)-1):
    rows[f'M{i+1}{i+2}']=P[:i]+((P[i][0]+P[i+1][0],P[i][1]+P[i+1][1]),)+P[i+2:]
rows['drop']=P[:-1]
def collision(x,y):
    if len(x)!=len(y): return False
    sol=None
    for (a,b),(c,e) in zip(x,y):
        if a==c:
            if b!=e:return False
        else:
            s=Fraction(e-b,a-c)
            if sol is not None and s!=sol:return False
            sol=s
    return sol is None or (sol.denominator==1 and sol>=3 and int(sol)%2==1)
def power(s,n):
    for _ in range(n):s=T[s][0]
    return s
def dfa(t):
    s=0;trace=[]
    for a,b in t:
        if a:
            assert a==1
            seed=power(s,3+b)
            assert power(seed,2)==seed
            trace.append({'prefix_state':s,'seed_exponent':3+b,'seed':seed,'EE':power(seed,2)})
            s=seed
        else:s=power(s,b)
        s=T[s][1]
    return s,trace
labels=list(rows)
out={'scope':'Delta_d one-step table only','domain':'odd d>=3','raw_count':len(rows),'distinct_count':len(set(rows.values())),'collisions':[(a,b) for j,a in enumerate(labels) for b in labels[j+1:] if collision(rows[a],rows[b])],'rows':[]}
for label,t in rows.items():
    s,trace=dfa(t)
    out['rows'].append({'move':label,'tuple':[str(b) if not a else 'd'+(f'+{b}' if b>0 else str(b) if b<0 else '') for a,b in t],'state':s,'P':s in accept,'orbit':trace})
outpath=Path(__file__).with_suffix('.json')
outpath.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
