#!/usr/bin/env python3
"""One named affine F table and four specified edges; no SG evaluation."""
from __future__ import annotations
import argparse, ast, datetime, hashlib, itertools, json, pathlib, subprocess, sys, time, traceback
from fractions import Fraction

PIN='6154612f14970fc488489487e0212fc006cff3ec'
PROOF='CRIM4_Q_ORIGINAL_D3_A_D2_REPLY_TWO.md'
SOURCES=('CRIM4_COMPOSITION_GAME.md','crim4_family_automaton_check.py',
 'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md','CRIM4_Q_D4_U2_OBSTRUCTION.md',
 'CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md')

def utc():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def digest(x):return hashlib.sha256(x).hexdigest()
def coordinate(x):
 if isinstance(x,int):return (0,x)
 return {'d':(1,0),'d-1':(1,-1),'d-2':(1,-2),'d+1':(1,1)}[x]
def position(xs):return tuple(coordinate(x) for x in xs)
def value_at(x,n):return x[0]*n+x[1]
def trim(xs):
 x=list(xs)
 while x and x[0]==(0,0):x.pop(0)
 return tuple(x)
def move(xs,label):
 x=list(xs)
 if label=='drop':
  assert x
  return tuple(x[:-1])
 if label.startswith('D'):
  i=int(label[1:])-1
  assert x[i][0]>=0 and value_at(x[i],3)>0
  x[i]=(x[i][0],x[i][1]-1)
  return trim(x)
 i=int(label[1])-1;j=int(label[2])-1
 assert j==i+1 and j<len(x)
 return tuple(x[:i]+[(x[i][0]+x[j][0],x[i][1]+x[j][1])]+x[j+1:])
def options(xs):
 grouped={}
 for i,x in enumerate(xs):
  assert x[0]>=0 and value_at(x,3)>=0
  if value_at(x,3)>0:
   label='D'+str(i+1);grouped.setdefault(move(xs,label),[]).append(label)
 for i in range(len(xs)-1):
  label='M'+str(i+1)+str(i+2);grouped.setdefault(move(xs,label),[]).append(label)
 grouped.setdefault(move(xs,'drop'),[]).append('drop')
 return [(tuple(labels),p) for p,labels in grouped.items()]
def text_position(xs):
 return '('+','.join(str(b) if a==0 else 'd'+('+'+str(b) if b>0 else str(b) if b<0 else '') for a,b in xs)+')'
def collision(x,y):
 if len(x)!=len(y):return {'reason':'different lengths'}
 equations=[[a-c,b-e] for (a,b),(c,e) in zip(x,y)]
 roots=set()
 for k,n in equations:
  if k==0 and n!=0:return {'reason':'nonzero constant equation','equations':equations}
  if k!=0:roots.add(Fraction(-n,k))
 if len(roots)>1:return {'reason':'inconsistent roots','equations':equations}
 assert roots,'unexpected identical rows'
 root=next(iter(roots))
 assert not(root.denominator==1 and root>=3 and root.numerator%2==1),'collision in odd d>=3'
 return {'reason':'root outside odd d>=3','root':str(root),'equations':equations}
def word(xs):return ''.join('E'*n+'N' for n in xs)
def conjugate(xs):
 w=word(xs)[::-1].translate(str.maketrans('EN','NE'))
 assert w.startswith('E') and w.endswith('N')
 return tuple(len(t) for t in w.split('N')[:-1])

def run_checks(args,report):
 sources={}
 for name in SOURCES:
  result=subprocess.run(['git','show',PIN+':research/'+name],cwd=args.repo,capture_output=True)
  if result.returncode:raise RuntimeError('git show failed for '+name+': '+result.stderr.decode())
  sources[name]=result.stdout
 report['source_sha256']={name:digest(data) for name,data in sources.items()}
 trans=None
 for node in ast.parse(sources['crim4_family_automaton_check.py']).body:
  if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='TRANSITIONS' for t in node.targets):
   trans=ast.literal_eval(node.value)
 assert trans is not None and len(trans)==17 and all(len(row)==2 for row in trans)
 report['dfa_literal']={'transitions':trans,'initial':0,'accepting':[0,1,2,4,10,14,16]}
 def run(w,q=0):
  for letter in w:q=trans[q][int(letter=='N')]
  return q
 def profile(xs):
  variable=[i for i,x in enumerate(xs) if x[0]];assert len(variable)==1
  i=variable[0];a,b=xs[i];assert a==1
  u=''.join('E'*x[1]+'N' for x in xs[:i])
  v='N'+''.join('E'*x[1]+'N' for x in xs[i+1:])
  q=run(u);seed=3+b;r=run('E'*seed,q);ee=run('EE',r);final=run(v,r)
  assert r==ee
  return {'u':u,'q':q,'seed_exponent':seed,'r':r,'EE_r':ee,'v':v,'final_state':final}
 f=position([1,0,0,0,1,1,'d',1])
 expected=[
  (('D1',),[1,1,'d',1],2),
  (('D5',),[1,0,0,0,0,1,'d',1],2),
  (('D6',),[1,0,0,0,1,0,'d',1],2),
  (('D7',),[1,0,0,0,1,1,'d-1',1],8),
  (('D8',),[1,0,0,0,1,1,'d',0],2),
  (('M12','M23','M34','M45'),[1,0,0,1,1,'d',1],9),
  (('M56',),[1,0,0,0,2,'d',1],2),
  (('M67',),[1,0,0,0,1,'d+1',1],8),
  (('M78',),[1,0,0,0,1,1,'d+1'],2),
  (('drop',),[1,0,0,0,1,1,'d'],5)]
 rows=options(f)
 assert rows==[(labels,position(p)) for labels,p,state in expected]
 report['F_table']={'source':text_position(f),'domain':'odd d>=3','raw_operations':sum(len(labels) for labels,p in rows),'row_count':len(rows),'rows':[]}
 for (labels,p),(_,_,state) in zip(rows,expected):
  pr=profile(p);assert pr['final_state']==state
  report['F_table']['rows'].append({'operations':labels,'tuple':text_position(p),**pr})
 assert report['F_table']['raw_operations']==13 and len(rows)==10
 report['affine_pairs']=[{'left':ll,'right':rr,**collision(x,y)} for (ll,x),(rr,y) in itertools.combinations(rows,2)]
 assert len(report['affine_pairs'])==45
 edges=[
  ('A local D2',[1,1,0,0,1,1,'d',1,1],'D2',[1,0,0,0,1,1,'d',1,1]),
  ('U actual value-two reply',[1,0,0,0,1,1,'d',1,1],'drop',[1,0,0,0,1,1,'d',1]),
  ('F central-child decreasing reply',[1,0,0,0,1,1,'d-1',1],'D7',[1,0,0,0,1,1,'d-2',1]),
  ('F drop-child fixed reply',[1,0,0,0,1,1,'d'],'drop',[1,0,0,0,1,1])]
 report['specified_edges']=[]
 for name,source,label,target in edges:
  assert move(position(source),label)==position(target)
  report['specified_edges'].append({'name':name,'source':text_position(position(source)),'operation':label,'target':text_position(position(target)),'domain':'odd d>=3'})
 f1=(1,0,0,0,1,1,1,1);target=(1,1,1,1,4)
 assert conjugate(f1)==target
 assert word(f1)=='ENNNNENENENEN' and word(target)=='ENENENENEEEEN'
 bottom=[];total=0
 for x in f1:total+=x;bottom.append(total)
 conj_rows=[sum(r>=j for r in bottom) for j in range(max(bottom),0,-1)]
 assert bottom==[1,1,1,1,2,3,4,5] and conj_rows==[1,2,3,4,8]
 report['actual_F1_conjugacy']={'source':f1,'target':target,'source_word':word(f1),'target_word':word(target),'source_rows_bottom_to_top':bottom,'target_rows_bottom_to_top':conj_rows}
 report['old_positive_calls']=[
  {'target':'(1,1,1,1,4)','value':2,'source':'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md','location':'Part II unnumbered Statement and Section 5','domain':'all positive even c','substitution':'c=4'},
  {'target':'(1,0,0,1,1,d,1)','value':1,'source':'CRIM4_Q_D4_U2_OBSTRUCTION.md','location':'equation (1), Section 4','domain':'odd d>=3','substitution':'same d'},
  {'target':'(1,0,0,0,1,d+1,1)','value':1,'source':'CRIM4_Q_D4_U2_OBSTRUCTION.md','location':'equation (2), Section 3','domain':'even c>=2','substitution':'c=d+1>=4'},
  {'target':'(1,0,0,0,1,1)','value':2,'source':'CRIM4_Q_D4_U2_OBSTRUCTION.md','location':'Section 2 equation (3), actual c=1','domain':'odd c>=1','substitution':'c=1'}]
 report['induction_scope']={'support':'G(1,0,0,0,1,1,d,1)=2 for all positive odd d','base':'actual F1 conjugate at c=4','rank':'(d-1)/2','step_domain':'odd d>=3','target_parameter':'d-2>=1, odd','rank_decrease':1,'d3_central_target':'(1,0,0,0,1,1,1,1)'}
 report['application_scope']={'U':'(1,0,0,0,1,1,d,1,1)','domain':'odd d>=3','result':'G(U)!=2 only; no exact U value','A_pointwise_remaining':['D6','D7','D8','M12','M56','M67','M78','M89'],'A_global_noncentral_remaining':7,'A_fixed_boundary':'G(1,1,0,0,1,1,2,1,1)!=2 remains open','new_original_parent_closures':0}
 report['proof_sha256']=digest((args.proof_dir/PROOF).read_bytes())
 report['counts']={'complete_tables':1,'raw_operations':13,'within_table_rows':10,'affine_pairs':45,'EE_profiles':10,'specified_edges':4,'fixed_conjugacies':1,'new_exact_positive_families':1,'new_complete_mex_proofs':1}

if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('--repo',type=pathlib.Path,required=True)
 parser.add_argument('--proof-dir',type=pathlib.Path,required=True)
 parser.add_argument('--output',type=pathlib.Path,required=True)
 args=parser.parse_args()
 if args.output.exists():raise SystemExit('Refusing to overwrite an existing author execution record.')
 started=time.monotonic();program=pathlib.Path(__file__).read_bytes()
 report={'scope':'Author structural evidence only; no independent verdict. Only the F table is in scope.','source_pin':PIN,'started_at_utc':utc(),'command_argv':sys.argv,'author_program_sha256':digest(program),'author_program_source':program.decode(),'errors':[]}
 code=0
 try:run_checks(args,report)
 except Exception:
  code=1;report['errors'].append(traceback.format_exc())
 report['completed_at_utc']=utc();report['wall_seconds']=time.monotonic()-started;report['exit_code']=code
 args.output.parent.mkdir(parents=True,exist_ok=True)
 args.output.write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps({'exit_code':code,'counts':report.get('counts'),'errors':report['errors'],'record':str(args.output)}))
 sys.exit(code)
