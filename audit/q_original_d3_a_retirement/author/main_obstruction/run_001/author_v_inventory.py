#!/usr/bin/env python3
"""Author-only affine tables for R, S, V; no Grundy evaluator or tree search."""
from __future__ import annotations
import argparse, ast, datetime, hashlib, itertools, json, pathlib, subprocess, sys, time, traceback
from fractions import Fraction

PIN='afde3ffa4f9a7a2ece4b8443ca409950665c5148'
PROOF='CRIM4_Q_ORIGINAL_D3_A_M89_OBSTRUCTION.md'
SOURCES=(
 'CRIM4_COMPOSITION_GAME.md','crim4_family_automaton_check.py',
 'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md','CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md',
 'CRIM4_Q_D4_ODD_GAP_REPLIES.md','CRIM4_Q_D4_CGAP_OBSTRUCTION.md',
 'CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md','CRIM4_Q_SIX_LEFT_D4_ODD_B.md',
 'CRIM4_Q_D4_O_D3_REPLY.md','CRIM4_Q_LEFT_ZERO_BOUNDARY.md',
 'CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md')

def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(data):return hashlib.sha256(data).hexdigest()
def coordinate(x):
 if isinstance(x,int):return (0,x)
 return {'d':(1,0),'d-1':(1,-1),'d-2':(1,-2),'d+1':(1,1),'d+2':(1,2)}[x]
def position(xs):return tuple(coordinate(x) for x in xs)
def at(x,d):return x[0]*d+x[1]
def display(xs):
 return '('+','.join(str(b) if a==0 else 'd'+('+'+str(b) if b>0 else str(b) if b<0 else '') for a,b in xs)+')'
def normalize(xs):
 xs=list(xs)
 while xs and xs[0]==(0,0):xs.pop(0)
 return tuple(xs)
def move(xs,label,minimum):
 ys=list(xs)
 if label=='drop':
  assert ys
  return tuple(ys[:-1])
 if label.startswith('D'):
  i=int(label[1:])-1
  assert ys[i][0]>=0 and at(ys[i],minimum)>0
  ys[i]=(ys[i][0],ys[i][1]-1)
  return normalize(ys)
 i=int(label[1])-1;j=int(label[2])-1
 assert j==i+1 and j<len(ys)
 return tuple(ys[:i]+[(ys[i][0]+ys[j][0],ys[i][1]+ys[j][1])]+ys[j+1:])
def children(xs,minimum):
 grouped={}
 for i,x in enumerate(xs):
  assert x[0]>=0 and at(x,minimum)>=0
  if at(x,minimum)>0:
   label='D'+str(i+1);grouped.setdefault(move(xs,label,minimum),[]).append(label)
 for i in range(len(xs)-1):
  label='M'+str(i+1)+str(i+2);grouped.setdefault(move(xs,label,minimum),[]).append(label)
 grouped.setdefault(move(xs,'drop',minimum),[]).append('drop')
 return [(tuple(labels),p) for p,labels in grouped.items()]
def compare(x,y,minimum):
 if len(x)!=len(y):return {'reason':'different lengths'}
 equations=[[a-c,b-e] for (a,b),(c,e) in zip(x,y)]
 roots=set()
 for k,n in equations:
  if not k and n:return {'reason':'nonzero constant equation','equations':equations}
  if k:roots.add(Fraction(-n,k))
 if len(roots)>1:return {'reason':'incompatible roots','equations':equations}
 assert roots,'unexpected identical rows'
 root=next(iter(roots))
 assert not(root.denominator==1 and root>=minimum and root.numerator%2==1),'domain collision'
 return {'reason':'root outside declared odd domain','root':str(root),'equations':equations}
def word(xs):return ''.join('E'*x+'N' for x in xs)
def conjugate(xs):
 result=word(xs)[::-1].translate(str.maketrans('EN','NE'))
 assert result.startswith('E') and result.endswith('N')
 return tuple(len(s) for s in result.split('N')[:-1])
def rows(xs):
 total=0;out=[]
 for x in xs:total+=x;out.append(total)
 return out

TABLES=[
 ('R',[2,0,0,1,0,'d'],5,9,[
  (('D1',),[1,0,0,1,0,'d'],12),
  (('D4',),[2,0,0,0,0,'d'],5),
  (('D6',),[2,0,0,1,0,'d-1'],5),
  (('M12','M23','M34'),[2,0,1,0,'d'],5),
  (('M45','M56'),[2,0,0,1,'d'],5),
  (('drop',),[2,0,0,1,0],2)]),
 ('S',[1,1,0,0,1,1,'d'],3,12,[
  (('D1',),[1,0,0,1,1,'d'],14),
  (('D2',),[1,0,0,0,1,1,'d'],5),
  (('D5',),[1,1,0,0,0,1,'d'],12),
  (('D6',),[1,1,0,0,1,0,'d'],5),
  (('D7',),[1,1,0,0,1,1,'d-1'],5),
  (('M12',),[2,0,0,1,1,'d'],5),
  (('M23','M34','M45'),[1,1,0,1,1,'d'],12),
  (('M56',),[1,1,0,0,2,'d'],5),
  (('M67',),[1,1,0,0,1,'d+1'],12),
  (('drop',),[1,1,0,0,1,1],10)]),
 ('V',[1,1,0,0,1,1,'d',2],3,14,[
  (('D1',),[1,0,0,1,1,'d',2],12),
  (('D2',),[1,0,0,0,1,1,'d',2],2),
  (('D5',),[1,1,0,0,0,1,'d',2],9),
  (('D6',),[1,1,0,0,1,0,'d',2],2),
  (('D7',),[1,1,0,0,1,1,'d-1',2],2),
  (('D8',),[1,1,0,0,1,1,'d',1],2),
  (('M12',),[2,0,0,1,1,'d',2],2),
  (('M23','M34','M45'),[1,1,0,1,1,'d',2],9),
  (('M56',),[1,1,0,0,2,'d',2],2),
  (('M67',),[1,1,0,0,1,'d+1',2],9),
  (('M78',),[1,1,0,0,1,1,'d+2'],8),
  (('drop',),[1,1,0,0,1,1,'d'],8)])]

EDGES=[
 ('R D1 reply',[1,0,0,1,0,'d'],'M45',[1,0,0,1,'d'],5),
 ('R D4 reply',[2,0,0,0,0,'d'],'M12',[2,0,0,0,'d'],5),
 ('R central reply',[2,0,0,1,0,'d-1'],'D6',[2,0,0,1,0,'d-2'],5),
 ('R first zero-merge reply',[2,0,1,0,'d'],'D3',[2,0,0,0,'d'],5),
 ('R second zero-merge reply',[2,0,0,1,'d'],'D4',[2,0,0,0,'d'],5),
 ('S D2 reply',[1,0,0,0,1,1,'d'],'D1',[1,1,'d'],3),
 ('S D5 reply',[1,1,0,0,0,1,'d'],'M67',[1,1,0,0,0,'d+1'],3),
 ('S D6 reply',[1,1,0,0,1,0,'d'],'M12',[2,0,0,1,0,'d'],3),
 ('S central reply',[1,1,0,0,1,1,'d-1'],'D7',[1,1,0,0,1,1,'d-2'],3),
 ('S M12 reply',[2,0,0,1,1,'d'],'D5',[2,0,0,1,0,'d'],3),
 ('S M56 reply',[1,1,0,0,2,'d'],'M56',[1,1,0,0,'d+2'],3),
 ('S M67 reply',[1,1,0,0,1,'d+1'],'M56',[1,1,0,0,'d+2'],3),
 ('V D1 reply',[1,0,0,1,1,'d',2],'D1',[1,1,'d',2],3),
 ('V D5 reply',[1,1,0,0,0,1,'d',2],'D8',[1,1,0,0,0,1,'d',1],3),
 ('V zero-merge reply',[1,1,0,1,1,'d',2],'drop',[1,1,0,1,1,'d'],3),
 ('V M67 reply',[1,1,0,0,1,'d+1',2],'M56',[1,1,0,0,'d+2',2],3),
 ('actual A M89',[1,1,0,0,1,1,'d',1,1],'M89',[1,1,0,0,1,1,'d',2],3)]

def check(args,evidence):
 source_bytes={}
 for name in SOURCES:
  result=subprocess.run(['git','show',PIN+':research/'+name],cwd=args.repo,capture_output=True)
  if result.returncode:raise RuntimeError('git show failed for '+name+': '+result.stderr.decode())
  source_bytes[name]=result.stdout
 evidence['source_sha256']={name:sha(b) for name,b in source_bytes.items()}
 transition=None
 for node in ast.parse(source_bytes['crim4_family_automaton_check.py']).body:
  if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='TRANSITIONS' for t in node.targets):
   transition=ast.literal_eval(node.value)
 assert transition is not None and len(transition)==17 and all(len(r)==2 for r in transition)
 evidence['dfa_literal']={'initial':0,'accepting':[0,1,2,4,10,14,16],'transitions':transition}
 def read(w,q=0):
  for letter in w:q=transition[q][int(letter=='N')]
  return q
 def profile(xs,minimum):
  variable=[i for i,x in enumerate(xs) if x[0]]
  if not variable:
   w=word([b for a,b in xs]);return {'kind':'fixed','word':w,'final_state':read(w)}
  assert len(variable)==1
  i=variable[0];a,b=xs[i];assert a==1
  u=''.join('E'*v+'N' for k,v in xs[:i]);v='N'+''.join('E'*n+'N' for k,n in xs[i+1:])
  q=read(u);exponent=minimum+b;assert exponent>=1
  r=read('E'*exponent,q);ee=read('EE',r);final=read(v,r);assert ee==r
  return {'kind':'affine','u':u,'q':q,'seed_exponent':exponent,'r':r,'EE_r':ee,'v':v,'final_state':final}
 evidence['tables']=[]
 totals={'complete_tables':0,'raw_operations':0,'within_table_rows':0,'affine_pairs':0,'variable_EE_profiles':0,'fixed_child_words':0}
 for name,parent,minimum,raw,expected in TABLES:
  xs=position(parent);actual=children(xs,minimum)
  assert actual==[(labels,position(p)) for labels,p,state in expected]
  table={'name':name,'source':display(xs),'domain':'odd d>='+str(minimum),'raw_operations':sum(len(l) for l,p in actual),'rows':[],'pair_comparisons':[]}
  assert table['raw_operations']==raw
  for (labels,p),(_,_,state) in zip(actual,expected):
   pr=profile(p,minimum);assert pr['final_state']==state
   table['rows'].append({'operations':labels,'tuple':display(p),**pr})
   totals['variable_EE_profiles' if pr['kind']=='affine' else 'fixed_child_words']+=1
  for (left,x),(right,y) in itertools.combinations(actual,2):
   table['pair_comparisons'].append({'left':left,'right':right,**compare(x,y,minimum)})
  evidence['tables'].append(table)
  totals['complete_tables']+=1;totals['raw_operations']+=raw;totals['within_table_rows']+=len(actual);totals['affine_pairs']+=len(table['pair_comparisons'])
 assert totals=={'complete_tables':3,'raw_operations':35,'within_table_rows':28,'affine_pairs':126,'variable_EE_profiles':26,'fixed_child_words':2}
 evidence['specified_edges']=[]
 for name,source,label,target,minimum in EDGES:
  assert move(position(source),label,minimum)==position(target)
  evidence['specified_edges'].append({'name':name,'source':display(position(source)),'operation':label,'target':display(position(target)),'domain':'odd d>='+str(minimum)})
 assert len(evidence['specified_edges'])==17
 fixed=[
  ('new R3',[2,0,0,1,0,3],[1,0,0,2,3,0],'EENNNENNEEEN','ENNNEENEEENN'),
  ('reused old S1',[1,1,0,0,1,1,1],[1,1,1,3,1],'ENENNNENENEN','ENENENEEENEN')]
 evidence['fixed_conjugacies']=[]
 for label,source,target,sw,tw in fixed:
  assert conjugate(source)==tuple(target)
  assert word(source)==sw and word(target)==tw
  source_rows=rows(source);target_rows=rows(target)
  assert target_rows==[sum(r>=j for r in source_rows) for j in range(max(source_rows),0,-1)]
  evidence['fixed_conjugacies'].append({'name':label,'source':source,'target':target,'source_word':sw,'target_word':tw,'source_rows_bottom_to_top':source_rows,'target_rows_bottom_to_top':target_rows})
 evidence['old_positive_contracts']=[
  {'tuple':'(1,0,0,2,t,0)','value':1,'domain':'odd t>=3','call':'t=3 only','source':'CRIM4_Q_D4_ODD_GAP_REPLIES.md','location':'equation (1), Section 4'},
  {'tuple':'(1,0,0,1,t)','value':1,'domain':'positive odd t','call':'t=d>=5','source':'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md','location':'Part II Section 2, (2.2)'},
  {'tuple':'(2,0,0,0,t)','value':1,'domain':'positive odd t','call':'t=d>=5','source':'CRIM4_Q_D4_CGAP_OBSTRUCTION.md','location':'Section 2, (5)'},
  {'tuple':'(1,1,0,0,1,1,1)','value':1,'domain':'actual fixed C1','call':'literal S1 identity','source':'CRIM4_Q_D4_CGAP_OBSTRUCTION.md','location':'Section 6 actual base'},
  {'tuple':'(1,1,t)','value':1,'domain':'positive odd t','call':'t=d>=3','source':'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md','location':'Section 2.2, (2.2)'},
  {'tuple':'(1,1,0,0,0,c)','value':1,'domain':'even c>=2','call':'c=d+1>=4','source':'CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md','location':'Section 2, (2)'},
  {'tuple':'(1,1,0,0,t)','value':1,'domain':'positive odd t','call':'t=d+2>=5','source':'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md','location':'Part I Section 6'},
  {'tuple':'(1,1,0,1,1,t)','value':2,'domain':'odd t>=3','call':'t=d>=3 in S and V','source':'CRIM4_Q_SIX_LEFT_D4_ODD_B.md','location':'equation (1), Section 3'},
  {'tuple':'(1,1,t,2)','value':2,'domain':'odd t>=3','call':'t=d>=3','source':'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md','location':'Section 2.4, (2.4)'},
  {'tuple':'(1,1,0,0,0,1,t,1)','value':2,'domain':'odd t>=3','call':'t=d>=3','source':'CRIM4_Q_D4_O_D3_REPLY.md','location':'equation (1), Section 5'},
  {'tuple':'(1,1,0,0,t,2)','value':2,'domain':'odd t>=3','call':'t=d+2>=5','source':'CRIM4_Q_LEFT_ZERO_BOUNDARY.md','location':'Section 5, (6)'}]
 evidence['dependency_scope']={
  'R':{'value':1,'theorem_domain':'odd d>=3','base':'actual R3 conjugate to old W3','table_domain':'odd d>=5','rank':'(d-3)/2','decrease':1,'least_recursive_target':3},
  'S':{'value':1,'theorem_domain':'positive odd d>=1','base':'actual old S1=Cgap1','table_domain':'odd d>=3','rank':'(d-1)/2','decrease':1,'least_recursive_target':1},
  'V':{'value':2,'theorem_domain':'odd d>=3','type':'direct complete mex after R and S'},
  'A':{'result':'>=3 and !=2','domain':'odd d>=3','actual_option':'M89 to V','exact_value_asserted':False},
  'unasserted':['exact A=4','exact U=1','exact original D3=3','A1=2','central A C2=1','original parent equality','general Q equality']}
 totals.update({'specified_edges':17,'fixed_conjugacies_checked':2,'new_fixed_conjugacies':1,'reused_old_fixed_conjugacies':1,'new_complete_mex_proofs':3})
 evidence['counts']=totals
 evidence['proof_sha256']=sha((args.proof_dir/PROOF).read_bytes())

if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('--repo',type=pathlib.Path,required=True)
 parser.add_argument('--proof-dir',type=pathlib.Path,required=True)
 parser.add_argument('--output',type=pathlib.Path,required=True)
 args=parser.parse_args()
 if args.output.exists():raise SystemExit('Refusing to overwrite existing author evidence.')
 started=time.monotonic();program=pathlib.Path(__file__).read_bytes()
 evidence={'scope':'Author structural evidence; not independent mathematical acceptance.','source_pin':PIN,'started_at_utc':now(),'command_argv':sys.argv,'program_sha256':sha(program),'errors':[]}
 code=0
 try:check(args,evidence)
 except Exception:
  code=1;evidence['errors'].append(traceback.format_exc())
 evidence['completed_at_utc']=now();evidence['wall_seconds']=time.monotonic()-started;evidence['exit_code']=code
 args.output.parent.mkdir(parents=True,exist_ok=True)
 args.output.write_text(json.dumps(evidence,indent=2)+'\n')
 print(json.dumps({'exit_code':code,'counts':evidence.get('counts'),'errors':evidence['errors'],'output':str(args.output)}))
 sys.exit(code)
