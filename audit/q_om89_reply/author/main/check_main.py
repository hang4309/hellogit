"""Author-only affine one-layer checks. No SG evaluation or game-tree traversal."""
from pathlib import Path
from fractions import Fraction
from itertools import combinations
from hashlib import sha256
import json
from symbolic import A,pos,options,profile,TRANSITIONS,ACCEPTING
D=A(1,0)
ROOT=Path(__file__).parent
REPO=Path('/workspace/scratch/41e6a1a96562/open-math-research/research')
SOURCES=['CRIM4_COMPOSITION_GAME.md','crim4_family_automaton_check.py',
 'CRIM4_Q_O_D2_FIRST_REPLY_OBSTRUCTION.md','CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md',
 'CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md','CRIM4_Q_SIX_LEFT_D5_M23_REPLY.md',
 'CRIM4_Q_O_M23_M67_SHARED_REPLY.md','CRIM4_Q_D4_O_TERMINAL_REPLY.md',
 'CRIM4_Q_D4_O_D3_REPLY.md','CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md',
 'CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md','CRIM4_Q_D4_O_TWO_REDUCTION.md',
 'CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md','CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md']
TABLES=[('S=(3,0,0,1,d,2)',[3,0,0,1,D,2],10,8),
 ('W=(1,2,0,0,1,d,2)',[1,2,0,0,1,D,2],12,10),
 ('V=(1,1,1,0,0,1,d,2)',[1,1,1,0,0,1,D,2],14,12)]
def collision(x,y):
 if len(x)!=len(y):return 'different lengths'
 candidate=None
 for u,v in zip(x,y):
  a=u.a-v.a;b=u.b-v.b
  if not a:
   if b:return 'inconsistent coordinate'
  else:
   z=Fraction(-b,a)
   if candidate is not None and candidate!=z:return 'inconsistent affine roots'
   candidate=z
 assert candidate is not None,'unreported identical rows'
 assert not (candidate.denominator==1 and candidate>=3 and candidate.numerator%2==1),candidate
 return 'outside odd d>=3: '+str(candidate)
def move(xs,label):
 x=list(pos(xs))
 if label=='drop':return tuple(x[:-1])
 if label.startswith('D'):
  i=int(label[1:])-1;assert x[i].val(3)>0;x[i]-=1
  while x and x[0]==A():x.pop(0)
  return tuple(x)
 i=int(label[1])-1;j=int(label[2])-1;assert j==i+1
 return tuple(x[:i]+[x[i]+x[j]]+x[j+1:])
EDGES=[
 ('S child D6',[3,0,0,1,D,1],'D6',[3,0,0,1,D,0]),
 ('W D2 reply',[1,1,0,0,1,D,2],'D1',[1,0,0,1,D,2]),
 ('W D5 reply',[1,2,0,0,0,D,2],'D1',[2,0,0,0,D,2]),
 ('W central reply',[1,2,0,0,1,D-1,2],'D5',[1,2,0,0,0,D-1,2]),
 ('W D7 reply',[1,2,0,0,1,D,1],'D5',[1,2,0,0,0,D,1]),
 ('W zero merge reply',[1,2,0,1,D,2],'drop',[1,2,0,1,D]),
 ('W M56 reply',[1,2,0,0,D+1,2],'D1',[2,0,0,D+1,2]),
 ('W M67 reply',[1,2,0,0,1,D+2],'M34',[1,2,0,1,D+2]),
 ('W drop reply',[1,2,0,0,1,D],'M34',[1,2,0,1,D]),
 ('V D1 reply',[1,1,0,0,1,D,2],'D1',[1,0,0,1,D,2]),
 ('V D3 reply',[1,1,0,0,0,1,D,2],'D8',[1,1,0,0,0,1,D,1]),
 ('V M67 reply',[1,1,1,0,0,D+1,2],'D2',[1,0,1,0,0,D+1,2]),
 ('V M78 reply',[1,1,1,0,0,1,D+2],'M12',[2,1,0,0,1,D+2]),
 ('V drop reply',[1,1,1,0,0,1,D],'M12',[2,1,0,0,1,D]),
 ('O M89',[1,1,1,0,0,1,D,1,1],'M89',[1,1,1,0,0,1,D,2]),
 ('V M23',[1,1,1,0,0,1,D,2],'M23',[1,2,0,0,1,D,2]),
 ('O central',[1,1,1,0,0,1,D-1,1,1],'D7',[1,1,1,0,0,1,D-2,1,1]),
 ('parent D4',[1,1,1,1,1,1,D,1,1],'D4',[1,1,1,0,1,1,D,1,1]),
 ('parent D5',[1,1,1,1,1,1,D,1,1],'D5',[1,1,1,1,0,1,D,1,1]),
 ('parent D4 child reply',[1,1,1,0,1,1,D,1,1],'D5',[1,1,1,0,0,1,D,1,1]),
 ('parent D5 child reply',[1,1,1,1,0,1,D,1,1],'D4',[1,1,1,0,0,1,D,1,1])]
report={'scope':'Author one-layer affine bookkeeping only; not independent acceptance.','tables':[],'edges':[]}
md=['\n## Appendix A. Complete literal DFA profiles\n',
 'Each table has domain odd d=3+2n, n>=0. Every displayed r equals EE(r).\n']
for name,parent,raw,nrows in TABLES:
 rows=options(pos(parent),3)
 assert len(rows)==nrows and sum(len(labels) for labels,_ in rows)==raw
 pair_results=[collision(x,y) for (_,x),(_,y) in combinations(rows,2)]
 item={'name':name,'raw':raw,'rows':nrows,'pairs':len(pair_results),'profiles':[]}
 md += ['\n### '+name+'\n','| Operations | u | q | Seed exponent | r | EE(r) | v | Final |\n|---|---|---:|---:|---:|---:|---|---:|\n']
 for labels,child in rows:
  pr=profile(child,3);assert pr['r']==pr['ee']
  item['profiles'].append({'operations':labels,'tuple':str(child),**pr})
  md.append('| '+','.join(labels)+' | `'+pr['u']+'` | '+str(pr['q'])+' | '+str(pr['seed'])+' | '+str(pr['r'])+' | '+str(pr['ee'])+' | `'+pr['v']+'` | '+str(pr['s'])+' |\n')
 report['tables'].append(item)
for name,source,label,target in EDGES:
 assert move(source,label)==pos(target),name
 report['edges'].append(name)
report['source_hashes']={s:sha256((REPO/s).read_bytes()).hexdigest() for s in SOURCES}
md+=['\n## Appendix B. Read-only accepted-source byte bindings\n',
 'The source files were read as text from the repository snapshot. Their complete\nbytes have the following SHA-256 values; no old source program was executed.\n\n',
 '| Source | SHA-256 |\n|---|---|\n']
md += ['| `'+s+'` | `'+h+'` |\n' for s,h in report['source_hashes'].items()]
(ROOT/'main_profiles_and_sources.md').write_text(''.join(md))
(ROOT/'main_author_observations.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'scope':report['scope'],'table_count':len(TABLES),'raw_operations':sum(x[2] for x in TABLES),'within_table_rows':sum(x[3] for x in TABLES),'affine_pairs':sum(x['pairs'] for x in report['tables']),'EE_profiles':sum(x[3] for x in TABLES),'literal_edges':len(EDGES),'all_assertions_completed':True}))
