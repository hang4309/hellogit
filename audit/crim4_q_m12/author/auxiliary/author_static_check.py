"""New named one-step/affine/DFA checks only; no Grundy evaluation."""
from fractions import Fraction
import hashlib
import json
from pathlib import Path

T = ((1,0),(2,3),(4,5),(6,7),(2,8),(8,2),(9,10),(8,3),(5,5),
     (11,12),(1,13),(9,14),(15,9),(15,10),(16,12),(12,12),(14,9))
ACCEPTING = {0,1,2,4,10,14,16}
def const(x): return (0,x)
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def seq(*xs): return tuple(const(x) if isinstance(x,int) else x for x in xs)
c=(1,0)

def operations(p, least=2):
    out=[]
    for i,x in enumerate(p):
        if x[0]*least+x[1]>0:
            q=list(p); q[i]=add(x,(0,-1))
            while q and q[0]==(0,0): q.pop(0)
            out.append((f'D{i+1}',tuple(q)))
    for i in range(len(p)-1):
        out.append((f'M{i+1}{i+2}',p[:i]+(add(p[i],p[i+1]),)+p[i+2:]))
    out.append(('drop',p[:-1]))
    return out

def e(s,n):
    assert n>=0
    for _ in range(n): s=T[s][0]
    return s

def orbit(p, least=2):
    # Every variable coordinate is the last and equals c+k.
    s=0; cert=None
    for i,(a,b) in enumerate(p):
        if a:
            assert a==1 and i==len(p)-1
            seed=e(s,least+b)
            assert e(seed,2)==seed
            cert={'prefix_state':s,'least_exponent':least+b,
                  'after_seed':seed,'after_extra_EE':e(seed,2)}
            s=seed
        else: s=e(s,b)
        s=T[s][1]
    return {'orbit':cert,'final_state':s,'is_P':s in ACCEPTING}

def collisions(rows):
    out=[]
    for i,(li,x) in enumerate(rows):
        for lj,y in rows[i+1:]:
            if len(x)!=len(y): continue
            roots=[]; impossible=False
            for (a,b),(aa,bb) in zip(x,y):
                if a==aa:
                    if b!=bb: impossible=True;break
                else: roots.append(Fraction(bb-b,a-aa))
            if impossible: continue
            if not roots: out.append((li,lj,'identical'))
            elif len(set(roots))==1:
                r=roots[0]
                if r.denominator==1 and r>=2 and int(r)%2==0:
                    out.append((li,lj,str(r)))
    return out

parents={'M':seq(2,1,2,c),'C':seq(2,1,1,2,c)}
exceptions={'M':{'D4'},'C':{'D1','D5'}}
records=[]
for name,p in parents.items():
    rows=operations(p)
    assert len(rows)==(8 if name=='M' else 10)
    assert collisions(rows)==[]
    for label,q in rows:
        cert=orbit(q)
        if label not in exceptions[name]: assert cert['is_P']
        records.append({'family':name,'move':label,'tuple':q,**cert})
    # The odd predecessor replies to the same family at c-2.
    predecessor=dict(rows)[f'D{len(p)}']
    reply=dict(operations(predecessor))[f'D{len(p)}']
    target=p[:-1]+((1,-2),)
    assert reply==target

# C's initial-decrement child has the literal merge reply M_c.
assert dict(operations(dict(operations(parents['C']))['D1']))['M12']==parents['M']

# Fixed M_0 base: seven operations, six distinct children, all in DFA state 2.
base=operations(seq(2,1,2,0),least=0)
assert len(base)==7 and len({q for _,q in base})==6
assert dict(base)['M34']==dict(base)['drop']
for label,q in base:
    cert=orbit(q)
    assert cert['final_state']==2
    records.append({'family':'M0','move':label,'tuple':q,**cert})

# Odd J_d decrements its last coordinate to C_(d-1), with d>=3.
jd=seq(2,1,1,2,(1,0))
assert dict(operations(jd,least=3))['D5']==seq(2,1,1,2,(1,-1))

print(json.dumps({'observations':records,'symbolic_counts':{'M':8,'C':10,'M0_operations':7,'M0_distinct':6},
    'affine_collisions_M_and_C':[],
    'literal_replies':['M_(c-1) D4 -> M_(c-2)','C_(c-1) D5 -> C_(c-2)',
                       '(1,1,1,2,c) M12 -> M_c','J_d D5 -> C_(d-1)'],
    'scope':'No SG evaluator, recursive game expansion, parameter sweep, old script or CI execution.'},indent=2))
