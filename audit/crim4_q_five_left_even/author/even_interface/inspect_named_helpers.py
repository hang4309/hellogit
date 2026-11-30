"""Five explicitly proposed helper parents only; symbolic one-step audit, never SG."""
from pathlib import Path
import ast,json,hashlib
from fractions import Fraction
R=Path('/workspace/scratch/261f044369bd/open-math-research')
f=R/'research/crim4_family_automaton_check.py'
T=next(ast.literal_eval(n.value) for n in ast.parse(f.read_text()).body if isinstance(n,ast.Assign) and any(isinstance(x,ast.Name) and x.id=='TRANSITIONS' for x in n.targets))
P={0,1,2,4,10,14,16}
C=lambda n:(0,n)
c=(1,0);z=C(0)
parents={
 'H1':tuple(map(C,(2,0,0,1)))+(c,z),
 'H2':tuple(map(C,(2,1,0,0)))+(c,z),
 'H3':tuple(map(C,(3,0,1)))+(c,z),
 'H4':tuple(map(C,(4,1)))+(c,z),
 'Theta':tuple(map(C,(1,0,1,1)))+(c,z),
}
def trim(x):
 while x and x[0]==z:x=x[1:]
 return x
def runE(s,n):
 for _ in range(n):s=T[s][0]
 return s
def state(row):
 s=0;trace=[]
 for a,b in row:
  if a:
   seed=runE(s,4+b);loop=runE(seed,2)
   assert loop==seed
   trace.append([s,4+b,seed,loop]);s=seed
  else:s=runE(s,b)
  s=T[s][1]
 return s,trace
def equal_domain(a,b):
 if len(a)!=len(b):return False
 sol=None
 for (s,t),(u,v) in zip(a,b):
  if s==u:
   if t!=v:return False
  else:
   val=Fraction(v-t,s-u)
   if sol is not None and sol!=val:return False
   sol=val
 return sol is None or (sol.denominator==1 and sol>=4 and int(sol)%2==0)
def show(x):
 return '('+','.join(str(b) if not a else 'c'+(f'+{b}' if b>0 else str(b) if b<0 else '') for a,b in x)+')'
data={'scope':'Only named H1,H2,H3,H4,Theta; c even>=4. One layer per named parent. No SG computation, recursive expansion, parameter enumeration or old program execution.','dfa_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'parents':{}}
for name,parent in parents.items():
 rows={}
 for i,(a,b) in enumerate(parent):
  if a or b:rows[f'D{i+1}']=trim(parent[:i]+((a,b-1),)+parent[i+1:])
 for i in range(len(parent)-1):rows[f'M{i+1}{i+2}']=parent[:i]+((parent[i][0]+parent[i+1][0],parent[i][1]+parent[i+1][1]),)+parent[i+2:]
 rows['drop']=parent[:-1]
 labels=list(rows)
 collision=[(a,b) for i,a in enumerate(labels) for b in labels[i+1:] if equal_domain(rows[a],rows[b])]
 if name!='Theta':assert all(state(row)[0] in P for row in rows.values())
 data['parents'][name]={'parent':show(parent),'parent_state':state(parent)[0],'rows':[{'move':k,'child':show(x),'state':state(x)[0],'P':state(x)[0] in P,'orbit':state(x)[1]} for k,x in rows.items()],'collision_pairs':collision}
Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
for name,entry in data['parents'].items():
 print(name,entry['parent'],entry['parent_state'],'collisions',entry['collision_pairs'])
 for x in entry['rows']:print(x['move'],x['child'],x['state'],'P' if x['P'] else 'N')
