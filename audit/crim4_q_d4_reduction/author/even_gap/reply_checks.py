"""Check only the displayed literal reply identities and source bindings."""
import hashlib,json,subprocess
from pathlib import Path
R=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
fixed='b7084d4cd0c3bdc12126109f3278a7b51a7d896c'
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()==fixed
def vv(*items):return tuple((1,0) if x=='p' else (0,x) for x in items)
def shift(x,b):return tuple((a,c+b) if a else (a,c) for a,c in x)
def apply(x,op):
 if op.startswith('D'):
  i=int(op[1:])-1;y=list(x);a,b=y[i];y[i]=(a,b-1)
  while y and y[0]==(0,0):y.pop(0)
  return tuple(y)
 i,j=map(int,op[1:].split('_'));i-=1;j-=1;assert j==i+1
 a,b=x[i];c,e=x[j]
 return x[:i]+((a+c,b+e),)+x[j+1:]
edges=[
 ('S predecessor',shift(vv(1,0,0,2,'p'),-1),'D5',shift(vv(1,0,0,2,'p'),-2),2),
 ('S zero-merge child',vv(1,0,2,'p'),'M1_2',vv(1,2,'p'),2),
 ('B D4 child',vv(1,0,0,0,1,'p',1),'D1',vv(1,'p',1),3),
 ('B M45=Z child',vv(1,0,0,2,'p',1),'M5_6',shift(vv(1,0,0,2,'p'),1),3),
 ('B M67 child',shift(vv(1,0,0,1,1,'p'),1),'M5_6',shift(vv(1,0,0,1,'p'),2),3),
 ('A D2 actual child',vv(1,1,0,1,1,'p',1),'D2',vv(1,0,0,1,1,'p',1),3),
]
out=[]
for label,x,op,target,minimum in edges:
 if op.startswith('D'):
  a,b=x[int(op[1:])-1];assert a*minimum+b>0
 assert apply(x,op)==target,(label,apply(x,op),target)
 out.append({'edge':label,'operation':op,'from':x,'to':target,'minimum':minimum,'verified':True})
files=['research/CRIM4_COMPOSITION_GAME.md','research/crim4_family_automaton_check.py','research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md','research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md','research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md']
bindings=[]
for path in files:
 b=(R/path).read_bytes();git=subprocess.check_output(['git','show',fixed+':'+path],cwd=R)
 assert b==git
 bindings.append({'path':path,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)})
print(json.dumps({'fixed':fixed,'edges':out,'source_bindings':bindings},indent=2))
