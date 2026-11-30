"""New one-step symbolic author inventory; not an SG evaluator."""
import ast, hashlib, json
from pathlib import Path
from fractions import Fraction
ROOT=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
source=(ROOT/'research/crim4_family_automaton_check.py').read_bytes()
assert hashlib.sha256(source).hexdigest()=='74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66'
data={}
for n in ast.parse(source).body:
    if isinstance(n,ast.Assign):
        for t in n.targets:
            if isinstance(t,ast.Name) and t.id in ('TRANSITIONS','ACCEPTING'):
                v=n.value
                if isinstance(v,ast.Call) and isinstance(v.func,ast.Name) and v.func.id=='frozenset': v=v.args[0]
                data[t.id]=ast.literal_eval(v)
T=data['TRANSITIONS']; P=set(data['ACCEPTING'])
def enc(x): return tuple((1,0) if a=='d' else (0,a) for a in x)
def txt(x):
    return '('+','.join(str(b) if not a else 'd'+('+'+str(b) if b>0 else str(b) if b<0 else '') for a,b in x)+')'
def moves(x):
    out=[]
    for i,(a,b) in enumerate(x):
        if a*3+b>0:
            y=list(x);y[i]=(a,b-1)
            while y and y[0]==(0,0):y.pop(0)
            out.append((f'D{i+1}',tuple(y)))
    for i in range(len(x)-1):
        a,b=x[i];c,e=x[i+1]
        out.append((f'M{i+1}{i+2}',x[:i]+((a+c,b+e),)+x[i+2:]))
    out.append(('drop',x[:-1]))
    return out
def step(q,w):
    for c in w:q=T[q][0 if c=='E' else 1]
    return q
def profile(x):
    pos=[i for i,(a,b) in enumerate(x) if a]
    if not pos:
        word=''.join('E'*b+'N' for a,b in x)
        return {'word':word,'state':step(0,word)}
    assert len(pos)==1
    i=pos[0];a,b=x[i];assert a==1
    u=''.join('E'*e+'N' for c,e in x[:i])
    v='N'+''.join('E'*e+'N' for c,e in x[i+1:])
    q=step(0,u);r=step(q,'E'*(3+b));rr=step(r,'EE')
    assert rr==r,(txt(x),q,r,rr)
    return {'prefix':u,'q':q,'base_exponent':3+b,'r':r,'EE':rr,'tail':v,'state':step(r,v)}
def collision(x,y):
    if len(x)!=len(y):return 'length'
    target=None
    for (a,b),(c,e) in zip(x,y):
        if a==c:
            if b!=e:return 'constant'
        else:
            t=Fraction(e-b,a-c)
            if target is not None and target!=t:return 'inconsistent'
            target=t
    if target is None: raise AssertionError('duplicate distinct row')
    assert not (target.denominator==1 and target>=3 and target.numerator%2==1),(txt(x),txt(y),str(target))
    return str(target)
FAMILIES={
 'V0':(1,0,0,1,'d',1,0),
 'V2':(1,0,2,'d',1,0),
 'F0':(2,0,0,0,1,'d',1,0),
 'F1':(3,0,0,1,'d',1,0),
 'F2':(3,0,2,'d',1,0),
 'E':(2,1,0,0,'d',1,0),
}
allout={}
for name,x0 in FAMILIES.items():
    x=enc(x0)
    if name=='E': x=tuple((a,b+1) if a else (a,b) for a,b in x)
    raw=moves(x);group={}
    for label,y in raw:group.setdefault(y,[]).append(label)
    ys=list(group)
    collisions=[{'i':i,'j':j,'reason':collision(ys[i],ys[j])} for i in range(len(ys)) for j in range(i)]
    rows=[{'operations':group[y],'child':txt(y),'affine':y,**profile(y)} for y in ys]
    for r in rows:r['P']=r['state'] in P
    allout[name]={'parent':txt(x),'raw':len(raw),'distinct':len(rows),'P':sum(r['P'] for r in rows),'rows':rows,'collisions':collisions}
print(json.dumps(allout,indent=2))
