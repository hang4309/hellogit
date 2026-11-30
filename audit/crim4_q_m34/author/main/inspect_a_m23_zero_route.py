"""New named-family one-step P/N and exact affine-collision drafting aid.
No positive SG evaluation, recursion, parameter samples, or old execution.
"""
from pathlib import Path
import ast,json,itertools
from fractions import Fraction
ROOT=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
source=ast.parse((ROOT/'research/crim4_family_automaton_check.py').read_text())
for n in source.body:
    if isinstance(n,ast.Assign):
        names=[x.id for x in n.targets if isinstance(x,ast.Name)]
        if 'TRANSITIONS' in names: transitions=ast.literal_eval(n.value)
        if 'ACCEPTING' in names: accepting=ast.literal_eval(n.value.args[0])
d=(1,0)
def P(*values): return tuple(x if isinstance(x,tuple) else (0,x) for x in values)
def step(q,word):
    for ch in word:q=transitions[q][ch=='N']
    return q
def fmt(x):
    def f(z):
        a,b=z
        return str(b) if a==0 else ('d' if b==0 else ('d+'+str(b) if b>0 else 'd'+str(b)))
    return '('+','.join(f(z) for z in x)+')'
def trim(x):
    x=list(x)
    while x and x[0]==(0,0):x.pop(0)
    return tuple(x)
def moves(x):
    raw=[]
    for i,(a,b) in enumerate(x):
        assert 3*a+b>=0
        if 3*a+b>0:
            y=list(x);y[i]=(a,b-1);raw.append((f'D{i+1}',trim(y)))
    for i in range(len(x)-1):
        y=x[:i]+((x[i][0]+x[i+1][0],x[i][1]+x[i+1][1]),)+x[i+2:]
        raw.append((f'M{i+1}{i+2}',y))
    raw.append(('drop',x[:-1]))
    return raw
def profile(x):
    idx=[i for i,z in enumerate(x) if z[0]]
    if not idx:
        w=''.join('E'*b+'N' for a,b in x); s=step(0,w)
        return {'word':w,'state':s,'P':s in accepting}
    assert len(idx)==1
    i=idx[0];a,b=x[i];assert a==1
    u=''.join('E'*z[1]+'N' for z in x[:i]);v='N'+''.join('E'*z[1]+'N' for z in x[i+1:])
    q=step(0,u);r=step(q,'E'*(3+b));ee=step(r,'EE');assert ee==r,(x,q,r,ee)
    s=step(r,v)
    return {'u':u,'q':q,'b':b,'seed_exponent':3+b,'r':r,'EE':ee,'v':v,'state':s,'P':s in accepting}
def equality(x,y):
    if len(x)!=len(y):return {'possible':False,'reason':'length'}
    required=None
    for (a,b),(c,e) in zip(x,y):
        A=a-c;B=b-e
        if not A:
            if B:return {'possible':False,'reason':'constant'}
        else:
            r=Fraction(-B,A)
            if required is not None and required!=r:return {'possible':False,'reason':'incompatible'}
            required=r
    if required is None:return {'possible':True,'reason':'identical'}
    allowed=required.denominator==1 and required>=3 and required.numerator%2==1
    return {'possible':allowed,'parameter':str(required)}
FAMILIES={'C':P(1,3,1,d,1),'C0':P(1,3,0,d,1),'F13':P(1,3,d)}
result={}
for name,parent in FAMILIES.items():
    grouped={}
    for op,child in moves(parent):grouped.setdefault(child,[]).append(op)
    collisions=[]
    for x,y in itertools.combinations(grouped,2):
        e=equality(x,y);assert not e['possible'],(name,fmt(x),fmt(y),e)
        collisions.append({'left':fmt(x),'right':fmt(y),'solution':e})
    rows=[]
    print(name,fmt(parent),'raw',len(moves(parent)),'distinct',len(grouped))
    for child,ops in grouped.items():
        p=profile(child);rows.append({'ops':ops,'child':fmt(child),'affine':child,'profile':p})
        print(','.join(ops),fmt(child),p['state'],'P' if p['P'] else 'N',p)
    result[name]={'parent':parent,'raw':len(moves(parent)),'rows':rows,'pairchecks':collisions}
Path('a_m23_zero_route.json').write_text(json.dumps(result,indent=2)+'\n')
