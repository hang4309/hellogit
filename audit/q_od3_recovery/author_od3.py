"""One-layer affine identities only; no SG solver, game recursion, or parameter sweep."""
import ast
import hashlib
import itertools
import json
from pathlib import Path
import subprocess
import sympy as s

ROOT=Path('/workspace/scratch/41e6a1a96562/open-math-research')
OUT=Path(__file__).resolve().parent
HEAD='6495f318a05ab106f31f42c5a8a606964a938a08'
SOURCES=['research/CRIM4_COMPOSITION_GAME.md','research/crim4_family_automaton_check.py','research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md','research/CRIM4_Q_D4_U1_OBSTRUCTION.md','research/CRIM4_Q_D4_U2_OBSTRUCTION.md','research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md','research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md','research/CRIM4_Q_D4_O_TWO_REDUCTION.md']
hashes={}
for rel in SOURCES:
 data=(ROOT/rel).read_bytes(); pinned=subprocess.check_output(['git','show',HEAD+':'+rel],cwd=ROOT)
 assert data==pinned,rel
 hashes[rel]=hashlib.sha256(data).hexdigest()
(OUT/'source_hashes.json').write_text(json.dumps({'commit':HEAD,'sha256':hashes},indent=2)+'\n')
node=ast.parse((ROOT/SOURCES[1]).read_text())
T=next(ast.literal_eval(n.value) for n in node.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='TRANSITIONS' for t in n.targets))
ACC={0,1,2,4,10,14,16}
d=s.Symbol('d',integer=True)
def normalize(t):
 t=tuple(t)
 while t and t[0]==0:t=t[1:]
 return t
def legal(t):
 out={}
 for i,c in enumerate(t):
  c=s.sympify(c)
  if c!=0:
   assert s.degree(c,d)<=1 and int(c.coeff(d))>=0 and c.subs(d,3)>0
   out[f'D{i+1}']=normalize(t[:i]+(c-1,)+t[i+1:])
 for i in range(len(t)-1):out[f'M{i+1}{i+2}']=t[:i]+(s.expand(t[i]+t[i+1]),)+t[i+2:]
 out['drop']=t[:-1]
 return out
def run(q,w):
 for ch in w:q=T[q][0 if ch=='E' else 1]
 return q
def profile(t):
 var=[i for i,c in enumerate(t) if d in s.sympify(c).free_symbols]
 if not var:
  w=''.join('E'*int(c)+'N' for c in t);return {'word':w,'state':run(0,w)}
 assert len(var)==1
 i=var[0]; assert s.expand(t[i]).coeff(d)==1
 b=int(t[i]-d);u=''.join('E'*int(c)+'N' for c in t[:i]);v='N'+''.join('E'*int(c)+'N' for c in t[i+1:]);q=run(0,u);seed=3+b;r=run(q,'E'*seed)
 assert seed>=1 and run(r,'EE')==r
 return {'u':u,'q':q,'seed':seed,'r':r,'v':v,'state':run(r,v)}
def no_extra_collision(x,y):
 if len(x)!=len(y):return True
 restrictions=[]
 for a,b in zip(x,y):
  z=s.expand(a-b)
  if z==0:continue
  if d not in z.free_symbols:return True
  a=int(z.coeff(d));b=int(z.subs(d,0));restrictions.append(s.Rational(-b,a))
 assert restrictions,'identical rows were not grouped'
 return len(set(restrictions))>1 or not (restrictions[0].is_integer and restrictions[0]>=3 and int(restrictions[0])%2==1)
def tup(t):return '('+','.join(map(str,t))+')'
B=(2,0,0,0,0,d,1)
R=(1,1,0,0,0,0,d,0)
K=(1,1,0,0,0,1,d,1)
TABLES={
 'B':(B,[
  ('D1',(1,0,0,0,0,d,1),9),
  ('D6',(2,0,0,0,0,d-1,1),8),
  ('D7',(2,0,0,0,0,d,0),2),
  ('M12 M23 M34 M45 M56',(2,0,0,0,d,1),2),
  ('M67',(2,0,0,0,0,d+1),2),
  ('drop',(2,0,0,0,0,d),5)]),
 'R':(R,[
  ('D1',(1,0,0,0,0,d,0),12),
  ('D2',(1,0,0,0,0,0,d,0),2),
  ('D7',(1,1,0,0,0,0,d-1,0),2),
  ('M12',(2,0,0,0,0,d,0),2),
  ('M23 M34 M45 M56 M67',(1,1,0,0,0,d,0),9),
  ('M78 drop',(1,1,0,0,0,0,d),8)]),
 'K':(K,[
  ('D1',(1,0,0,0,1,d,1),5),
  ('D2',(1,0,0,0,0,1,d,1),2),
  ('D6',(1,1,0,0,0,0,d,1),2),
  ('D7',(1,1,0,0,0,1,d-1,1),14),
  ('D8',(1,1,0,0,0,1,d,0),9),
  ('M12',(2,0,0,0,1,d,1),8),
  ('M23 M34 M45 M56',(1,1,0,0,1,d,1),9),
  ('M67',(1,1,0,0,0,d+1,1),14),
  ('M78',(1,1,0,0,0,1,d+1),9),
  ('drop',(1,1,0,0,0,1,d),12)])}
observations={'scope':'Exact affine one-step tables; uniform DFA EE identities; legal replies; fixed conjugations. No SG evaluation or parameter samples.','tables':{},'replies':[],'conjugations':[]}
for name,(parent,rows) in TABLES.items():
 actual=legal(parent); expected={}; obs=[]
 for labels,child,state in rows:
  p=profile(child);assert p['state']==state
  for label in labels.split():
   assert label not in expected
   expected[label]=child
  obs.append({'labels':labels,'child':tup(child),'profile':p,'P':state in ACC})
 assert actual==expected,(name,actual,expected)
 for x,y in itertools.combinations([row[1] for row in rows],2):assert no_extra_collision(x,y),(name,x,y)
 observations['tables'][name]={'parent':tup(parent),'raw_operations':len(actual),'distinct_children':len(rows),'exact_pair_comparisons':len(rows)*(len(rows)-1)//2,'rows':obs}
REPLIES=[
 ('B central predecessor',(2,0,0,0,0,d-1,1),'D6',(2,0,0,0,0,d-2,1)),
 ('B drop child',(2,0,0,0,0,d),'drop',(2,0,0,0,0)),
 ('R drop child',(1,1,0,0,0,0,d),'M23',(1,1,0,0,0,d)),
 ('K D1',(1,0,0,0,1,d,1),'drop',(1,0,0,0,1,d)),
 ('K D8',(1,1,0,0,0,1,d,0),'D6',R),
 ('K M12',(2,0,0,0,1,d,1),'D5',B),
 ('K M78',(1,1,0,0,0,1,d+1),'M67',(1,1,0,0,0,d+2)),
 ('K drop',(1,1,0,0,0,1,d),'D1',(1,0,0,0,1,d)),
 ('O D3',(1,1,1,0,0,1,d,1,1),'D3',(1,1,0,0,0,1,d,1,1)),
 ('O D3 reply',(1,1,0,0,0,1,d,1,1),'drop',K)]
for name,a,op,b in REPLIES:
 assert legal(a)[op]==b,(name,a,op,b)
 observations['replies'].append({'name':name,'source':tup(a),'operation':op,'target':tup(b)})
def word(t):return ''.join('E'*int(c)+'N' for c in t)
for a,b in [((2,0,0,0,0),(5,0)),((2,0,0,0,0,1,1),(1,1,5,0)),((1,1,0,0,0,1,1,1),(1,1,1,4,1))]:
 wa=word(a);wb=word(b);assert ''.join('N' if c=='E' else 'E' for c in wa[::-1])==wb
 observations['conjugations'].append({'source':tup(a),'source_word':wa,'target':tup(b),'target_word':wb})
observations['induction']={'family':'B','d':'2n+1, n>=0','base':'B1 conjugate (1,1,5,0), accepted SG 2','step':'d>=3: D6 from central child gives B(d-2)','rank_decrease':1,'minimum_reply_coordinate':1}
(OUT/'author_observations.json').write_text(json.dumps(observations,indent=2)+'\n')
for k,v in observations['tables'].items():print(k, v['raw_operations'],'raw operations;',v['distinct_children'],'distinct rows;',v['exact_pair_comparisons'],'exact affine pair comparisons')
print('10 literal legal replies; 3 fixed conjugations; 22 exact DFA seeds with EE fixed points. No SG solver or sampling.')
