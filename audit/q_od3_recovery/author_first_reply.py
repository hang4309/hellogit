"""Exact one-layer Q obstruction check; no SG evaluation or parameter sampling."""
import ast, hashlib, itertools, json, subprocess
from pathlib import Path
import sympy as s
ROOT=Path('/workspace/scratch/41e6a1a96562/open-math-research');OUT=Path(__file__).resolve().parent
HEAD='6495f318a05ab106f31f42c5a8a606964a938a08'
SOURCES=['research/CRIM4_COMPOSITION_GAME.md','research/crim4_family_automaton_check.py','research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md','research/CRIM4_Q_TERMINAL_TWO_SUPPORT.md','research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md']
hashes={}
for rel in SOURCES:
 data=(ROOT/rel).read_bytes();assert data==subprocess.check_output(['git','show',HEAD+':'+rel],cwd=ROOT);hashes[rel]=hashlib.sha256(data).hexdigest()
(OUT/'source_hashes.json').write_text(json.dumps({'commit':HEAD,'sha256':hashes},indent=2)+'\n')
a=ast.parse((ROOT/SOURCES[1]).read_text());T=next(ast.literal_eval(n.value) for n in a.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='TRANSITIONS' for t in n.targets));ACC={0,1,2,4,10,14,16}
d=s.Symbol('d',integer=True)
def norm(t):
 t=tuple(t)
 while t and t[0]==0:t=t[1:]
 return t
def moves(t):
 out={}
 for i,c in enumerate(t):
  c=s.sympify(c)
  if c!=0:
   assert int(c.coeff(d))>=0 and c.subs(d,3)>0
   out[f'D{i+1}']=norm(t[:i]+(c-1,)+t[i+1:])
 for i in range(len(t)-1):out[f'M{i+1}{i+2}']=t[:i]+(s.expand(t[i]+t[i+1]),)+t[i+2:]
 out['drop']=t[:-1];return out
def run(q,w):
 for c in w:q=T[q][c=='N']
 return q
def profile(t):
 i=next(i for i,c in enumerate(t) if d in s.sympify(c).free_symbols);assert t[i].coeff(d)==1 if hasattr(t[i],'coeff') else False
 b=int(t[i]-d);u=''.join('E'*int(c)+'N' for c in t[:i]);v='N'+''.join('E'*int(c)+'N' for c in t[i+1:]);q=run(0,u);r=run(q,'E'*(3+b));assert run(r,'EE')==r
 return {'u':u,'q':q,'seed':3+b,'r':r,'v':v,'state':run(r,v)}
def no_collision(x,y):
 if len(x)!=len(y):return True
 roots=[]
 for a,b in zip(x,y):
  z=s.expand(a-b)
  if z==0:continue
  if d not in z.free_symbols:return True
  roots.append(s.Rational(-z.subs(d,0),z.coeff(d)))
 assert roots
 return len(set(roots))!=1 or not (roots[0].is_integer and roots[0]>=3 and int(roots[0])%2==1)
def tup(t):return '('+','.join(map(str,t))+')'
J=(1,0,0,1,d,2);W=(1,0,0,1,d,1,1);S=(3,0,0,1,d,1,1);U=(1,0,1,0,0,1,d,1,1)
rows=[('D1',(1,d,2),12),('D4',(1,0,0,0,d,2),2),('D5',(1,0,0,1,d-1,2),2),('D6',(1,0,0,1,d,1),2),('M12 M23 M34',(1,0,1,d,2),2),('M45',(1,0,0,d+1,2),9),('M56',(1,0,0,1,d+2),8),('drop',(1,0,0,1,d),8)]
expected={};observed=[]
for labels,c,state in rows:
 p=profile(c);assert p['state']==state
 for label in labels.split():assert label not in expected;expected[label]=c
 observed.append({'operations':labels,'child':tup(c),'profile':p,'P':state in ACC})
assert moves(J)==expected
for x,y in itertools.combinations([r[1] for r in rows],2):assert no_collision(x,y)
replies=[('J D1',(1,d,2),'D1',(d,2)),('J M45',(1,0,0,d+1,2),'D5',(1,0,0,d+1,1)),('W rejection',W,'M67',J),('U2 proposed reply',U,'D1',W),('O M12 proposed reply',(2,1,0,0,1,d,1,1),'M12',S),('O M23 proposed reply',(1,2,0,0,1,d,1,1),'M12',S)]
record=[]
for n,a,op,b in replies:assert moves(a)[op]==b;record.append({'name':n,'source':tup(a),'operation':op,'target':tup(b)})
sp=profile(S);assert sp['state'] in ACC
wa=''.join('E'*v+'N' for v in (1,0,0,1,1,1,1));wb=''.join('E'*v+'N' for v in (1,1,1,1,3));assert ''.join('N' if c=='E' else 'E' for c in wa[::-1])==wb
obs={'scope':'One exact affine option table, 28 exact collision comparisons, uniform DFA EE identities, six literal replies, one fixed conjugation. No SG evaluator, recursion, parameter sampling, or old checker execution.','J_table':observed,'J_raw_operations':len(expected),'J_distinct_children':len(rows),'S_profile':sp,'replies':record,'W1_conjugation':{'source':wa,'target':wb,'target_composition':'(1,1,1,1,3)'}}
(OUT/'author_observations.json').write_text(json.dumps(obs,indent=2)+'\n')
print('J: 10 raw operations, 8 distinct children, 28 exact affine pair comparisons.')
print('9 uniform DFA profiles; 6 literal replies; W1 fixed conjugation. No SG computation or parameter sweep.')
