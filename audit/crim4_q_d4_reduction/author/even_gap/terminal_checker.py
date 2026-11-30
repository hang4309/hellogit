"""New, named symbolic one-step tables only; no Grundy evaluation."""
import ast,json,hashlib
from fractions import Fraction
from pathlib import Path
ROOT=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
src=(ROOT/'research/crim4_family_automaton_check.py').read_bytes()
assert hashlib.sha256(src).hexdigest()=='74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66'
const={}
for n in ast.parse(src).body:
 if isinstance(n,ast.Assign):
  for t in n.targets:
   if isinstance(t,ast.Name) and t.id in ('TRANSITIONS','ACCEPTING'):
    v=n.value
    if isinstance(v,ast.Call):
     assert isinstance(v.func,ast.Name) and v.func.id=='frozenset'
     v=v.args[0]
    const[t.id]=ast.literal_eval(v)
TRANS=const['TRANSITIONS']; ACCEPT=set(const['ACCEPTING'])
def tuples(v):return tuple((1,0) if x=='p' else (0,x) for x in v)
def display(v):return '('+','.join(str(b) if not a else 'p'+('+'+str(b) if b>0 else str(b) if b<0 else '') for a,b in v)+')'
def one(v,label):
 if label=='drop':return v[:-1]
 if label[0]=='D':
  i=int(label[1:])-1;y=list(v);a,b=y[i];y[i]=(a,b-1)
  while y and y[0]==(0,0):y.pop(0)
  return tuple(y)
 i,j=map(int,label[1:].split('_'));i-=1;j-=1
 assert j==i+1
 a,b=v[i];c,e=v[j]
 return v[:i]+((a+c,b+e),)+v[j+1:]
def moves(v,minimum):
 labels=[f'D{i+1}' for i,(a,b) in enumerate(v) if a*minimum+b>0]
 labels += [f'M{i+1}_{i+2}' for i in range(len(v)-1)]+['drop']
 return [(l,one(v,l)) for l in labels]
def run(q,w):
 for c in w:q=TRANS[q][0 if c=='E' else 1]
 return q
def prof(v,minimum):
 vi=[i for i,(a,b) in enumerate(v) if a]
 if not vi:
  w=''.join('E'*b+'N' for a,b in v)
  return {'word':w,'state':run(0,w)}
 assert len(vi)==1
 i=vi[0];a,b=v[i];assert a==1
 u=''.join('E'*e+'N' for a,e in v[:i]);tail='N'+''.join('E'*e+'N' for a,e in v[i+1:])
 q=run(0,u);r=run(q,'E'*(minimum+b));ee=run(r,'EE');assert ee==r,(display(v),q,r,ee)
 return {'u':u,'q':q,'exponent':minimum+b,'r':r,'EE':ee,'tail':tail,'state':run(r,tail)}
def collide(x,y,minimum,parity):
 if len(x)!=len(y):return 'different lengths'
 point=None
 for (a,b),(c,e) in zip(x,y):
  if a==c:
   if b!=e:return 'incompatible constants'
  else:
   z=Fraction(e-b,a-c)
   if point is not None and point!=z:return 'incompatible equations'
   point=z
 assert point is not None
 assert not (point.denominator==1 and point>=minimum and point.numerator%2==parity),(display(x),display(y),point)
 return 'outside domain:'+str(point)
families={
 'T_odd':((1,0,0,1,1,'p',0),3,1),
 'Y_odd':((1,0,1,1,'p',0),3,1),
}
out={}
for name,(vv,m,parity) in families.items():
 v=tuples(vv);raw=moves(v,m);groups={}
 for op,y in raw:groups.setdefault(y,[]).append(op)
 ys=list(groups)
 pairs=[{'i':i,'j':j,'reason':collide(ys[i],ys[j],m,parity)} for i in range(len(ys)) for j in range(i)]
 rows=[]
 for y,ops in groups.items():
  pr=prof(y,m);rows.append({'ops':ops,'tuple':display(y),'affine':y,'profile':pr,'P':pr['state'] in ACCEPT})
 out[name]={'raw':len(raw),'distinct':len(ys),'rows':rows,'collisions':pairs}
print(json.dumps(out,indent=2))
