import ast,hashlib,itertools,json,pathlib
ROOT=pathlib.Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
source=(ROOT/'research/crim4_family_automaton_check.py').read_text()
tree=ast.parse(source)
const={}
for n in tree.body:
 if isinstance(n,ast.Assign):
  for t in n.targets:
   if isinstance(t,ast.Name) and t.id in ('TRANSITIONS','ACCEPTING'):
    node=n.value.args[0] if isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name) and n.value.func.id=='frozenset' else n.value
    const[t.id]=ast.literal_eval(node)
T=const['TRANSITIONS']; ACC=set(const['ACCEPTING'])
def C(b):return(0,b)
d=(1,0)
def fmt(x):
 return '('+','.join(str(b) if a==0 else 'd'+('+'+str(b) if b>0 else str(b) if b<0 else '') for a,b in x)+')'
def canon(x):
 x=list(x)
 while x and x[0]==C(0):x.pop(0)
 return tuple(x)
def moves(x):
 out=[]
 for i,(a,b) in enumerate(x):
  if 3*a+b>0:
   y=list(x);y[i]=(a,b-1);out.append((f'D{i+1}',canon(y)))
 for i in range(len(x)-1):
  y=x[:i]+((x[i][0]+x[i+1][0],x[i][1]+x[i+1][1]),)+x[i+2:]
  out.append((f'M{i+1}{i+2}',canon(y)))
 out.append(('drop',canon(x[:-1])))
 return out
def word(z):return ''.join('E'*b+'N' for a,b in z)
def step(q,w):
 for z in w:q=T[q][int(z=='N')]
 return q
def state(x):
 idx=[i for i,(a,b) in enumerate(x) if a]
 if not idx:return {'word':word(x),'state':step(0,word(x))}
 assert len(idx)==1
 i=idx[0];a,b=x[i];assert a==1
 u=word(x[:i]);v='N'+word(x[i+1:]);q=step(0,u);r=step(q,'E'*(3+b));assert step(r,'EE')==r
 return {'prefix':u,'seed_exponent':3+b,'q':q,'r':r,'tail':v,'state':step(r,v)}
def no_collision(x,y):
 if len(x)!=len(y):return True
 forced=None
 for (a,b),(c,e) in zip(x,y):
  A=a-c;B=e-b
  if not A:
   if B:return True
  else:
   if B%A:return True
   q=B//A
   if forced is not None and q!=forced:return True
   forced=q
 assert forced is not None
 return forced<3 or forced%2==0

def inventory(name,x):
 raw=moves(x); grouped={}
 for op,y in raw:grouped.setdefault(y,[]).append(op)
 for a,b in itertools.combinations(grouped,2):assert no_collision(a,b)
 rows=[]
 for child,ops in grouped.items():
  p=state(child);rows.append({'ops':ops,'child':fmt(child),'tuple':child,'profile':p,'P':p['state'] in ACC})
 print(name,fmt(x),'raw',len(raw),'distinct',len(rows),'P',sum(z['P'] for z in rows))
 for z in rows:print('/'.join(z['ops']),z['child'],z['profile']['state'],'P' if z['P'] else 'N')
 return {'name':name,'parent':fmt(x),'raw':len(raw),'distinct':len(rows),'pairs':len(rows)*(len(rows)-1)//2,'rows':rows}
if __name__=='__main__':
 cases={'H':(C(1),C(1),C(1),C(0),C(1),C(1),d,C(1),C(1)), 'A':(C(1),C(1),C(0),C(1),C(1),d,C(1))}
 data=[inventory(n,x) for n,x in cases.items()]
 pathlib.Path('/workspace/scratch/ed9e1de5dec9/q_d4_author/inventory_v1.json').write_text(json.dumps(data,indent=2)+'\n')
