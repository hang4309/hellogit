"""Exact one-step equalities for 17 expressly written replies; no search or SG."""
from pathlib import Path
import json
def row(*xs):
 out=[]
 for x in xs:
  if isinstance(x,int):out.append((0,x))
  else:
   assert x in ('c','c-1','c+1')
   out.append((1,{'c':0,'c-1':-1,'c+1':1}[x]))
 return tuple(out)
def trim(x):
 while x and x[0]==(0,0):x=x[1:]
 return x
def act(x,op,i=None):
 if op=='D':
  a,b=x[i-1]
  assert (a==0 and b>=1) or (a==1 and 4+b>=1)
  return trim(x[:i-1]+((a,b-1),)+x[i:])
 if op=='M':
  assert 1<=i<len(x)
  a,b=x[i-1];u,v=x[i]
  return x[:i-1]+((a+u,b+v),)+x[i+1:]
 assert op=='drop' and x
 return x[:-1]
cases=[
 ('Theta.M12/M23',row(1,1,1,'c',0),'M',1,row(2,1,'c',0),'fixed Four III.4; even c>=2'),
 ('A.D1',row(1,1,1,'c',0),'M',1,row(2,1,'c',0),'fixed Four III.4; even c>=2'),
 ('A.D3',row(1,0,0,1,1,'c',0),'M',1,row(1,0,1,1,'c',0),'new Theta, Section 3'),
 ('B.D1',row(1,1,0,1,'c',0),'drop',None,row(1,1,0,1,'c'),'fixed Four II.2; even c>=2'),
 ('B.D3',row(1,1,0,0,1,'c',0),'M',1,row(2,0,0,1,'c',0),'new H1, Section 2'),
 ('B.D5',row(1,1,1,0,0,'c',0),'M',1,row(2,1,0,0,'c',0),'new H2, Section 2'),
 ('B.M23',row(1,2,0,1,'c',0),'M',1,row(3,0,1,'c',0),'new H3, Section 2'),
 ('C.D1',row(1,2,1,'c',0),'D',1,row(2,1,'c',0),'fixed Four III.4; even c>=2'),
 ('C.M23',row(1,3,1,'c',0),'M',1,row(4,1,'c',0),'new H4, Section 2'),
 ('E.D1',row(1,1,1,1,'c',1),'M',5,row(1,1,1,1,'c+1'),'fixed Four II; c+1 odd>=5'),
 ('E.D2',row(1,0,1,1,1,'c',1),'D',7,row(1,0,1,1,1,'c',0),'new A, Section 4.1'),
 ('E.D4',row(1,1,1,0,1,'c',1),'D',7,row(1,1,1,0,1,'c',0),'new B, Section 4.2'),
 ('E.D6',row(1,1,1,1,1,'c-1',1),'D',7,row(1,1,1,1,1,'c-1',0),'separate new odd Z; c-1 odd>=3'),
 ('E.D7',row(1,1,1,1,1,'c',0),'M',1,row(2,1,1,1,'c',0),'fixed FirstMerge 3.2 first equality (7); c even>=2'),
 ('E.M12',row(2,1,1,1,'c',1),'D',6,row(2,1,1,1,'c',0),'fixed FirstMerge 3.2 first equality (7); c even>=2'),
 ('E.M34',row(1,1,2,1,'c',1),'D',6,row(1,1,2,1,'c',0),'new C, Section 4.3'),
 ('E.drop',row(1,1,1,1,1,'c'),'drop',None,row(1,1,1,1,1),'fixed Four II.1 S5'),
]
def show(x):
 return '('+','.join(str(b) if not a else 'c'+(f'+{b}' if b>0 else str(b) if b<0 else '') for a,b in x)+')'
data={'scope':'Seventeen literal proposed replies only; affine c, c even>=4; no generated successor search, SG evaluation, mex, or parameter sampling.','replies':[]}
for label,child,op,i,target,dependency in cases:
 result=act(child,op,i)
 assert result==target,(label,result,target)
 data['replies'].append({'row':label,'child':show(child),'move':op+str(i) if i is not None else op,'target':show(target),'value_one_dependency':dependency,'exact_affine_equality':True})
assert len(data['replies'])==17
Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps({'scope':data['scope'],'literal_reply_equalities':len(data['replies']),'all_exact':True},indent=2))
