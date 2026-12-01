from dataclasses import dataclass
from fractions import Fraction
from collections import OrderedDict

TRANSITIONS=((1,0),(2,3),(4,5),(6,7),(2,8),(8,2),(9,10),(8,3),(5,5),(11,12),(1,13),(9,14),(15,9),(15,10),(16,12),(12,12),(14,9))
ACCEPTING={0,1,2,4,10,14,16}
@dataclass(frozen=True)
class A:
 a:int=0
 b:int=0
 def __add__(self,o):
  o=aff(o);return A(self.a+o.a,self.b+o.b)
 def __sub__(self,o):
  o=aff(o);return A(self.a-o.a,self.b-o.b)
 def __repr__(self):
  if not self.a:return str(self.b)
  return (str(self.a)+"*" if self.a!=1 else "")+"d"+("+"+str(self.b) if self.b>0 else str(self.b) if self.b<0 else "")
 def val(self,t):return self.a*t+self.b

def aff(x):return x if isinstance(x,A) else A(0,x)
def pos(xs):return tuple(map(aff,xs))
def run(word,q=0):
 for x in word:q=TRANSITIONS[q][x=="N"]
 return q
def trim(xs):
 xs=list(xs)
 while xs and xs[0]==A():xs.pop(0)
 return tuple(xs)
def options(xs,lo):
 out=OrderedDict()
 def add(label,z):out.setdefault(tuple(z),[]).append(label)
 for i,x in enumerate(xs):
  if x.val(lo)>0:
   z=list(xs);z[i]-=1;add(f'D{i+1}',trim(z))
 for i in range(len(xs)-1):add(f'M{i+1}{i+2}',xs[:i]+(xs[i]+xs[i+1],)+xs[i+2:])
 if xs:add('drop',xs[:-1])
 return [(tuple(labels),z) for z,labels in out.items()]
def profile(xs,lo):
 inds=[i for i,x in enumerate(xs) if x.a]
 if not inds:
  word=''.join('E'*x.b+'N' for x in xs)
  return {'word':word,'s':run(word)}
 assert len(inds)==1
 k=inds[0];x=xs[k];assert x.a==1
 u=''.join('E'*y.b+'N' for y in xs[:k]);v='N'+''.join('E'*y.b+'N' for y in xs[k+1:])
 q=run(u);seed=lo+x.b;r=run('E'*seed,q);ee=run('EE',r);s=run(v,r)
 return dict(u=u,q=q,seed=seed,r=r,ee=ee,v=v,s=s)
def show(name,xs,lo=3):
 xs=pos(xs);print(name,xs,'lo=',lo)
 rows=options(xs,lo);raw=sum(map(lambda row:len(row[0]),rows));print('raw',raw,'rows',len(rows))
 for labels,z in rows:
  pr=profile(z,lo); print('/'.join(labels),z,pr,'P' if pr['s'] in ACCEPTING else 'N')
 return rows
