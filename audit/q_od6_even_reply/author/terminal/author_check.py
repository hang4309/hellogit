"""Exact affine one-layer checks for the O-D6 terminal-reply obstruction."""
import argparse
import ast, hashlib, itertools, json, subprocess
from pathlib import Path
import sympy as s
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--repo', type=Path, required=True,
                    help='Git worktree containing the accepted sources and pinned commit')
parser.add_argument('--output-dir', type=Path, required=True,
                    help='Directory for author_observations.json and source_hashes.json')
args = parser.parse_args()
ROOT = args.repo.expanduser().resolve()
OUT = args.output_dir.expanduser().resolve()
OUT.mkdir(parents=True, exist_ok=True)
HEAD='72d33fcc7e748547fafff40c010b604be76cd7a2'
SOURCES=['research/CRIM4_COMPOSITION_GAME.md','research/crim4_family_automaton_check.py','research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md','research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md','research/CRIM4_Q_D4_U1_OBSTRUCTION.md','research/CRIM4_Q_SECOND_ZERO_LAST_REPLY.md']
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
 ii=[i for i,c in enumerate(t) if d in s.sympify(c).free_symbols]
 if not ii:
  w=''.join('E'*int(c)+'N' for c in t);return {'word':w,'state':run(0,w)}
 assert len(ii)==1;i=ii[0];assert s.expand(t[i]).coeff(d)==1
 b=int(t[i]-d);u=''.join('E'*int(c)+'N' for c in t[:i]);v='N'+''.join('E'*int(c)+'N' for c in t[i+1:]);q=run(0,u);seed=3+b;assert seed>=1;r=run(q,'E'*seed);assert run(r,'EE')==r
 return {'u':u,'q':q,'seed':seed,'r':r,'v':v,'state':run(r,v)}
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
A=(2,0,0,0,d+1);E=(3,0,0,0,d-1,0);B=(3,0,0,0,d,1);M=(1,2,0,0,0,d,1);K=(1,1,1,0,0,0,d,1);U=(1,1,1,0,0,0,d,1,1)
TABLES={
 'A':(A,[('D1',(1,0,0,0,d+1),2),('D5',(2,0,0,0,d),8),('M12 M23 M34 M45',(2,0,0,d+1),2),('drop',(2,0,0,0),2)]),
 'E':(E,[('D1',(2,0,0,0,d-1,0),2),('D5',(3,0,0,0,d-2,0),2),('M12 M23 M34 M45',(3,0,0,d-1,0),2),('M56 drop',(3,0,0,0,d-1),2)]),
 'B':(B,[('D1',(2,0,0,0,d,1),2),('D5',(3,0,0,0,d-1,1),8),('D6',(3,0,0,0,d,0),2),('M12 M23 M34 M45',(3,0,0,d,1),2),('M56',(3,0,0,0,d+1),2),('drop',(3,0,0,0,d),5)]),
 'M':(M,[('D1',(2,0,0,0,d,1),2),('D2',(1,1,0,0,0,d,1),12),('D6',(1,2,0,0,0,d-1,1),12),('D7',(1,2,0,0,0,d,0),12),('M12',B,5),('M23 M34 M45 M56',(1,2,0,0,d,1),12),('M67',(1,2,0,0,0,d+1),12),('drop',(1,2,0,0,0,d),14)]),
 'K':(K,[('D1',(1,1,0,0,0,d,1),12),('D2',(1,0,1,0,0,0,d,1),2),('D3',(1,1,0,0,0,0,d,1),2),('D7',(1,1,1,0,0,0,d-1,1),8),('D8',(1,1,1,0,0,0,d,0),2),('M12',(2,1,0,0,0,d,1),2),('M23',M,9),('M34 M45 M56 M67',(1,1,1,0,0,d,1),9),('M78',(1,1,1,0,0,0,d+1),2),('drop',(1,1,1,0,0,0,d),5)]),
 'U':(U,[('D1',(1,1,0,0,0,d,1,1),12),('D2',(1,0,1,0,0,0,d,1,1),8),('D3',(1,1,0,0,0,0,d,1,1),8),('D7',(1,1,1,0,0,0,d-1,1,1),2),('D8',(1,1,1,0,0,0,d,0,1),8),('D9',(1,1,1,0,0,0,d,1,0),2),('M12',(2,1,0,0,0,d,1,1),8),('M23',(1,2,0,0,0,d,1,1),14),('M34 M45 M56 M67',(1,1,1,0,0,d,1,1),14),('M78',(1,1,1,0,0,0,d+1,1),8),('M89',(1,1,1,0,0,0,d,2),2),('drop',K,5)])}
obs={'scope':'Exact affine one-step tables, exact pair collision equations, whole-domain DFA seed/EE/suffix identities, specified legal replies and fixed conjugation. No SG evaluation, game-tree recursion, parameter sweep, or old checker execution.','tables':{},'replies':[]}
for name,(parent,rows) in TABLES.items():
 actual=moves(parent);expected={};out=[]
 for labels,c,state in rows:
  p=profile(c);assert p['state']==state
  for label in labels.split():assert label not in expected;expected[label]=c
  out.append({'operations':labels,'child':tup(c),'profile':p,'P':state in ACC})
 assert actual==expected,(name,actual,expected)
 for x,y in itertools.combinations([r[1] for r in rows],2):assert no_collision(x,y),(name,x,y)
 obs['tables'][name]={'parent':tup(parent),'raw_operations':len(expected),'distinct_children':len(rows),'pair_comparisons':len(rows)*(len(rows)-1)//2,'rows':out}
REPLIES=[
 ('B even child',(3,0,0,0,d-1,1),'D6',E),
 ('B drop child',(3,0,0,0,d),'D1',(2,0,0,0,d)),
 ('M D2',(1,1,0,0,0,d,1),'D1',(1,0,0,0,d,1)),
 ('M central',(1,2,0,0,0,d-1,1),'D6',(1,2,0,0,0,d-2,1)),
 ('M D7',(1,2,0,0,0,d,0),'D1',(2,0,0,0,d,0)),
 ('M zero merge',(1,2,0,0,d,1),'D1',(2,0,0,d,1)),
 ('M M67',(1,2,0,0,0,d+1),'D1',A),
 ('K fatal row',K,'M23',M),
 ('K drop exclusion',(1,1,1,0,0,0,d),'D1',(1,1,0,0,0,d)),
 ('U terminal candidate',U,'drop',K)]
for n,a,op,b in REPLIES:assert moves(a)[op]==b;obs['replies'].append({'name':n,'source':tup(a),'operation':op,'target':tup(b)})
wa=''.join('E'*v+'N' for v in (1,2,0,0,0,1,1));wb=''.join('E'*v+'N' for v in (1,1,4,0,1));assert ''.join('N' if c=='E' else 'E' for c in wa[::-1])==wb
obs['M1_conjugation']={'source_word':wa,'target_word':wb,'target_tuple':'(1,1,4,0,1)'}
obs['induction']={'family':'M','base':'M1 conjugate (1,1,4,0,1), S2 even F at c=4 q=0 k=1','rank':'(d-1)/2','reply':'M(d-2)','rank_decrease':1,'minimum_target_parameter':1}
(OUT/'author_observations.json').write_text(json.dumps(obs,indent=2)+'\n')
for k,v in obs['tables'].items():print(k,v['raw_operations'],'raw;',v['distinct_children'],'distinct;',v['pair_comparisons'],'affine pairs')
print('10 legal replies; actual M1 conjugation; decreasing rank recorded. No SG computation or parameter sweep.')
