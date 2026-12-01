#!/usr/bin/env python3
"""Narrow author inventory for one A table; no SG evaluation or recursive traversal."""
from __future__ import annotations
import argparse, ast, datetime, hashlib, itertools, json, pathlib, subprocess, sys, time, traceback
from fractions import Fraction

PIN='ee122279bf7c7bce1fcaefb3719df269100e0562'
PROOF='CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md'
SOURCES=('CRIM4_COMPOSITION_GAME.md','crim4_family_automaton_check.py',
 'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md','CRIM4_Q_ORIGINAL_D4_REDUCTION.md',
 'CRIM4_Q_D4_O_D3_REPLY.md','CRIM4_Q_FOUR_LEFT_BASE_D3.md',
 'CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md','CRIM4_Q_O_M89_REPLY_TWO.md',
 'CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md')
def utc():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def h(x):return hashlib.sha256(x).hexdigest()
def coord(x):
 if isinstance(x,int):return (0,x)
 return {'d':(1,0),'d-1':(1,-1),'d-2':(1,-2),'d+1':(1,1)}[x]
def pos(xs):return tuple(coord(x) for x in xs)
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def dec(x):return (x[0],x[1]-1)
def val(x,m):return x[0]*m+x[1]
def trim(xs):
 x=list(xs)
 while x and x[0]==(0,0):x.pop(0)
 return tuple(x)
def move(xs,label,minimum=3):
 x=list(xs)
 if label=='drop':return tuple(x[:-1])
 if label[0]=='D':
  i=int(label[1:])-1;assert x[i][0]>=0 and val(x[i],minimum)>0
  x[i]=dec(x[i]);return trim(x)
 i=int(label[1])-1;j=int(label[2])-1;assert j==i+1
 return tuple(x[:i]+[add(x[i],x[j])]+x[j+1:])
def options(xs):
 groups={}
 for i,x in enumerate(xs):
  assert x[0]>=0 and val(x,3)>=0
  if val(x,3)>0:groups.setdefault(move(xs,'D'+str(i+1)),[]).append('D'+str(i+1))
 for i in range(len(xs)-1):
  label='M'+str(i+1)+str(i+2);groups.setdefault(move(xs,label),[]).append(label)
 groups.setdefault(xs[:-1],[]).append('drop')
 return [(tuple(labels),p) for p,labels in groups.items()]
def collision(x,y):
 if len(x)!=len(y):return {'reason':'different lengths'}
 root=None;eq=[]
 for (a,b),(c,e) in zip(x,y):
  k=a-c;n=b-e;eq.append([k,n])
  if not k:
   if n:return {'reason':'nonzero constant equation','equations':eq}
  else:
   q=Fraction(-n,k)
   if root is not None and root!=q:return {'reason':'inconsistent roots','equations':eq}
   root=q
 assert root is not None,'unreported identical rows'
 assert not(root.denominator==1 and root>=3 and root.numerator%2==1),'domain collision'
 return {'reason':'root outside odd d>=3','root':str(root),'equations':eq}
def show(xs):
 out=[]
 for a,b in xs:
  out.append(str(b) if not a else 'd'+('+'+str(b) if b>0 else str(b) if b<0 else ''))
 return '('+','.join(out)+')'
def word(xs):return ''.join('E'*n+'N' for n in xs)
def conjugate(xs):return tuple(len(b) for b in word(xs)[::-1].translate(str.maketrans('EN','NE')).split('N')[:-1])

def run_checks(args,report):
 source_bytes={}
 for name in SOURCES:
  p=subprocess.run(['git','show',PIN+':research/'+name],cwd=args.repo,capture_output=True)
  if p.returncode:raise RuntimeError('git show failed for '+name+': '+p.stderr.decode())
  source_bytes[name]=p.stdout
 report['source_sha256']={n:h(b) for n,b in source_bytes.items()}
 tree=ast.parse(source_bytes['crim4_family_automaton_check.py'])
 trans=None
 for node in tree.body:
  if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='TRANSITIONS' for t in node.targets):trans=ast.literal_eval(node.value)
 assert trans is not None and len(trans)==17
 accepting={0,1,2,4,10,14,16}
 def run(w,q=0):
  for ch in w:q=trans[q][int(ch=='N')]
  return q
 def profile(xs):
  variable=[i for i,x in enumerate(xs) if x[0]];assert len(variable)==1
  i=variable[0];a,b=xs[i];assert a==1
  u=''.join('E'*x[1]+'N' for x in xs[:i]);v='N'+''.join('E'*x[1]+'N' for x in xs[i+1:])
  q=run(u);seed=3+b;r=run('E'*seed,q);ee=run('EE',r);s=run(v,r);assert r==ee
  return {'u':u,'q':q,'seed_exponent':seed,'r':r,'EE_r':ee,'v':v,'final_state':s}
 parent=pos([1,1,0,0,1,1,'d',1,1])
 expected=[
  (('D1',),[1,0,0,1,1,'d',1,1],14),
  (('D2',),[1,0,0,0,1,1,'d',1,1],5),
  (('D5',),[1,1,0,0,0,1,'d',1,1],12),
  (('D6',),[1,1,0,0,1,0,'d',1,1],5),
  (('D7',),[1,1,0,0,1,1,'d-1',1,1],5),
  (('D8',),[1,1,0,0,1,1,'d',0,1],5),
  (('D9',),[1,1,0,0,1,1,'d',1,0],5),
  (('M12',),[2,0,0,1,1,'d',1,1],5),
  (('M23','M34','M45'),[1,1,0,1,1,'d',1,1],12),
  (('M56',),[1,1,0,0,2,'d',1,1],5),
  (('M67',),[1,1,0,0,1,'d+1',1,1],12),
  (('M78',),[1,1,0,0,1,1,'d+1',1],5),
  (('M89',),[1,1,0,0,1,1,'d',2],5),
  (('drop',),[1,1,0,0,1,1,'d',1],2)]
 rows=options(parent)
 assert [(l,p) for l,p in rows]==[(l,pos(p)) for l,p,_ in expected]
 report['table']={'source':show(parent),'domain':'odd d>=3','raw_operations':sum(len(l) for l,p in rows),'row_count':len(rows),'rows':[]}
 for (labels,p),(_,_,state) in zip(rows,expected):
  pr=profile(p);assert pr['final_state']==state
  report['table']['rows'].append({'operations':labels,'tuple':show(p),**pr})
 assert report['table']['raw_operations']==16 and len(rows)==14
 report['pair_equations']=[{'left':ll,'right':rr,**collision(x,y)} for (ll,x),(rr,y) in itertools.combinations(rows,2)]
 assert len(report['pair_equations'])==91
 edges=[
  ('original D3 child local D4',[1,1,0,1,1,1,'d',1,1],'D4',[1,1,0,0,1,1,'d',1,1],3),
  ('A D5 child reply',[1,1,0,0,0,1,'d',1,1],'drop',[1,1,0,0,0,1,'d',1],3),
  ('A zero-merge child reply',[1,1,0,1,1,'d',1,1],'M23',[1,1,1,1,'d',1,1],3),
  ('central induction reply for odd d>=5',[1,1,0,0,1,1,'d-1',1,1],'D7',[1,1,0,0,1,1,'d-2',1,1],5),
  ('actual C2 reply to A1',[1,1,0,0,1,1,2,1,1],'D7',[1,1,0,0,1,1,1,1,1],3)]
 report['specified_edges']=[]
 for name,source,label,target,minimum in edges:
  assert move(pos(source),label,minimum)==pos(target)
  report['specified_edges'].append({'name':name,'source':show(pos(source)),'operation':label,'target':show(pos(target)),'minimum_d_if_variable':minimum})
 mu=(1,1,0,0,1,1);cum=[];n=0
 for x in mu:n+=x;cum.append(n)
 rows_top=cum[::-1];cols=[sum(r>=j for r in rows_top) for j in range(1,max(rows_top)+1)]
 assert rows_top==[4,3,2,2,2,1] and cols==[6,5,2,1]
 assert all(x%2==0 for x in rows_top[::2]+cols[::2])
 report['exact_OAE_prefix']={'increments':mu,'rows_top_to_bottom':rows_top,'columns_left_to_right':cols}
 a1=(1,1,0,0,1,1,1,1,1);i3=(1,1,1,1,1,3,1)
 assert conjugate(a1)==i3
 assert word(a1)=='ENENNNENENENENEN' and word(i3)=='ENENENENENEEENEN'
 report['actual_A1_conjugacy']={'source':a1,'target':i3,'source_word':word(a1),'target_word':word(i3),'positive_contract':'Only old G(I3)>=2; no exact value imported.'}
 report['quantifier_scope']={'pointwise_conditions':9,'global_noncentral_families':8,'global_fixed_boundary':'G(1,1,0,0,1,1,2,1,1)!=2','global_rank':'(d-3)/2; base A3 uses actual C2; step starts at d=5'}
 report['proof_sha256']=h((args.proof_dir/PROOF).read_bytes())
 report['counts']={'complete_tables':1,'raw_operations':16,'within_table_rows':14,'affine_pairs':91,'EE_profiles':14,'specified_edges':5,'fixed_conjugacies':1,'literal_OAE_prefix_checks':1,'new_exact_positive_values':0}

if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--repo',type=pathlib.Path,required=True);parser.add_argument('--proof-dir',type=pathlib.Path,required=True);parser.add_argument('--output',type=pathlib.Path,required=True);args=parser.parse_args()
 if args.output.exists():raise SystemExit('Refusing to overwrite an existing author execution record.')
 started=time.monotonic();report={'scope':'Author structural record only; not an independent verdict.','source_pin':PIN,'started_at_utc':utc(),'command_argv':sys.argv,'author_program_sha256':h(pathlib.Path(__file__).read_bytes()),'author_program_source':pathlib.Path(__file__).read_text(),'errors':[]}
 code=0
 try:run_checks(args,report)
 except Exception:
  code=1;report['errors'].append(traceback.format_exc())
 report['completed_at_utc']=utc();report['wall_seconds']=time.monotonic()-started;report['exit_code']=code
 args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps({'exit_code':code,'counts':report.get('counts'),'errors':report['errors'],'record':str(args.output)}))
 sys.exit(code)
