#!/usr/bin/env python3
"""Author bookkeeping for explicitly named one-layer proof objects only.
No SG evaluator, recursive game search, parameter sweep or old-code execution.
"""
from pathlib import Path
from fractions import Fraction
import argparse,ast,hashlib,json,subprocess,itertools
FIXED='40ef6b9aef3663d4e1efbb1dd70541d7291ef0de'
COMPANION_SHA='e5a45d2d15167d7a0f9f2c43b22585b1f406eca9427b7a6f0f4a8c87ab70789e'
SOURCES=['research/CRIM4_COMPOSITION_GAME.md','research/crim4_family_automaton_check.py','research/CRIM4_Q_TERMINAL_TWO_SUPPORT.md','research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md','research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md','research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md','research/CRIM4_Q_SECOND_ZERO_LAST_REPLY.md','research/CRIM4_Q_THREE_TWO_ZERO_ROW.md','research/CRIM4_Q_LEFT_ZERO_BOUNDARY.md']
def sha(raw):return hashlib.sha256(raw).hexdigest()
def A(*x):return tuple((1,int(v[1:]) if v[1:] else 0) if isinstance(v,str) else (0,v) for v in x)
def trim(p):
 while p and p[0]==(0,0):p=p[1:]
 return p

def moves(p,minimum):
 out={}
 for i,(a,b) in enumerate(p):
  assert a in (0,1) and a*minimum+b>=0
  if a*minimum+b>0:out['D'+str(i+1)]=trim(p[:i]+((a,b-1),)+p[i+1:])
 for i in range(len(p)-1):
  a,b=p[i];aa,bb=p[i+1]
  out['M'+str(i+1)+str(i+2)]=p[:i]+((a+aa,b+bb),)+p[i+2:]
 out['drop']=p[:-1]
 return out

def groups(p,minimum):
 out={}
 for op,q in moves(p,minimum).items():out.setdefault(q,[]).append(op)
 return out

def show(p,symbol='x'):return '('+','.join(str(b) if a==0 else symbol+('+'+str(b) if b>0 else str(b) if b<0 else '') for a,b in p)+')'

def collision(p,q,minimum):
 if len(p)!=len(q):return {'solution':'none','reason':'different lengths'}
 constraints=[]
 for (a,b),(c,d) in zip(p,q):
  if a==c:
   if b!=d:return {'solution':'none','reason':'unequal constants'}
  else:constraints.append(Fraction(d-b,a-c))
 if not constraints:raise AssertionError('two equal rows were not grouped')
 if len(set(constraints))!=1:return {'solution':'none','reason':'inconsistent affine equations','candidates':[str(x) for x in constraints]}
 x=constraints[0]
 in_domain=x.denominator==1 and x>=minimum and (int(x)-minimum)%2==0
 assert not in_domain,('extra collision',p,q,x)
 return {'solution':str(x),'in_domain':False,'minimum':minimum,'parity':minimum%2}

TABLES=[
 ('L2',A(2,0,0,2,1),0,{'D1':A(1,0,0,2,1),'D4':A(2,0,0,1,1),'D5':A(2,0,0,2,0),'M12,M23,M34':A(2,0,2,1),'M45':A(2,0,0,3),'drop':A(2,0,0,2)}),
 ('S',A(3,0,0,'x',1,0),1,{'D1':A(2,0,0,'x',1,0),'D4':A(3,0,0,'x-1',1,0),'D5':A(3,0,0,'x',0,0),'M12,M23,M34':A(3,0,'x',1,0),'M45':A(3,0,0,'x+1',0),'M56,drop':A(3,0,0,'x',1)}),
 ('T',A(3,0,0,'x',0,0),2,{'D1':A(2,0,0,'x',0,0),'D4':A(3,0,0,'x-1',0,0),'M12,M23,M34':A(3,0,'x',0,0),'M45,M56,drop':A(3,0,0,'x',0)}),
 ('B_even',A(3,0,0,'x',1,1),2,{'D1':A(2,0,0,'x',1,1),'D4':A(3,0,0,'x-1',1,1),'D5':A(3,0,0,'x',0,1),'D6':A(3,0,0,'x',1,0),'M12,M23,M34':A(3,0,'x',1,1),'M45':A(3,0,0,'x+1',1),'M56':A(3,0,0,'x',2),'drop':A(3,0,0,'x',1)}),
 ('R_odd',A(3,0,0,'x',2),3,{'D1':A(2,0,0,'x',2),'D4':A(3,0,0,'x-1',2),'D5':A(3,0,0,'x',1),'M12,M23,M34':A(3,0,'x',2),'M45':A(3,0,0,'x+2'),'drop':A(3,0,0,'x')}),
 ('B_odd',A(3,0,0,'x',1,1),3,{'D1':A(2,0,0,'x',1,1),'D4':A(3,0,0,'x-1',1,1),'D5':A(3,0,0,'x',0,1),'D6':A(3,0,0,'x',1,0),'M12,M23,M34':A(3,0,'x',1,1),'M45':A(3,0,0,'x+1',1),'M56':A(3,0,0,'x',2),'drop':A(3,0,0,'x',1)}),
 ('I',A(2,0,0,'x',1,0),4,{'D1':A(1,0,0,'x',1,0),'D4':A(2,0,0,'x-1',1,0),'D5':A(2,0,0,'x',0,0),'M12,M23,M34':A(2,0,'x',1,0),'M45':A(2,0,0,'x+1',0),'M56,drop':A(2,0,0,'x',1)}),
 ('Q',A(2,0,0,'x',2),4,{'D1':A(1,0,0,'x',2),'D4':A(2,0,0,'x-1',2),'D5':A(2,0,0,'x',1),'M12,M23,M34':A(2,0,'x',2),'M45':A(2,0,0,'x+2'),'drop':A(2,0,0,'x')}),
 ('A',A(1,2,0,0,'x',1,1),4,{'D1':A(2,0,0,'x',1,1),'D2':A(1,1,0,0,'x',1,1),'D5':A(1,2,0,0,'x-1',1,1),'D6':A(1,2,0,0,'x',0,1),'D7':A(1,2,0,0,'x',1,0),'M12':A(3,0,0,'x',1,1),'M23,M34,M45':A(1,2,0,'x',1,1),'M56':A(1,2,0,0,'x+1',1),'M67':A(1,2,0,0,'x',2),'drop':A(1,2,0,0,'x',1)})
]
ZERO_ROWS={'L2':['drop'],'S':['D1','D4','D5','M12,M23,M34','M45','M56,drop'],'T':['D1','D4','M12,M23,M34','M45,M56,drop'],'B_even':['D1','D6','M12,M23,M34','M45','M56'],'R_odd':['D1','D4','D5','M12,M23,M34'],'B_odd':['drop'],'I':['D4','D5','M12,M23,M34','M45'],'Q':['D4','M12,M23,M34','M45','drop'],'A':['D1','drop']}
EDGES=[
 ('L2 D5',A(2,0,0,2,0),'D1',A(1,0,0,2,0),0),
 ('L2 merge',A(2,0,2,1),'D1',A(1,0,2,1),0),
 ('B_even D4',A(3,0,0,'x-1',1,1),'D6',A(3,0,0,'x-1',1,0),2),
 ('B_even D5',A(3,0,0,'x',0,1),'D6',A(3,0,0,'x',0,0),2),
 ('B_even drop',A(3,0,0,'x',1),'D1',A(2,0,0,'x',1),2),
 ('B_odd D1',A(2,0,0,'x',1,1),'drop',A(2,0,0,'x',1),3),
 ('B_odd D5',A(3,0,0,'x',0,1),'M12',A(3,0,'x',0,1),3),
 ('B_odd merge',A(3,0,'x',1,1),'D4',A(3,0,'x',0,1),3),
 ('B_odd M45',A(3,0,0,'x+1',1),'M12',A(3,0,'x+1',1),3),
 ('I D1',A(1,0,0,'x',1,0),'drop',A(1,0,0,'x',1),4),
 ('A D2',A(1,1,0,0,'x',1,1),'D6',A(1,1,0,0,'x',0,1),4),
 ('A D5',A(1,2,0,0,'x-1',1,1),'M12',A(3,0,0,'x-1',1,1),4),
 ('A D6',A(1,2,0,0,'x',0,1),'D2',A(1,1,0,0,'x',0,1),4),
 ('A D7',A(1,2,0,0,'x',1,0),'D1',A(2,0,0,'x',1,0),4),
 ('A merge',A(1,2,0,'x',1,1),'M45',A(1,2,0,'x+1',1),4),
 ('A M56',A(1,2,0,0,'x+1',1),'D1',A(2,0,0,'x+1',1),4),
 ('A M67',A(1,2,0,0,'x',2),'D1',A(2,0,0,'x',2),4),
 ('O to P',A(1,1,1,0,0,1,'x',1,1),'M23',A(1,2,0,0,1,'x',1,1),3),
 ('P to A',A(1,2,0,0,1,'x',1,1),'M56',A(1,2,0,0,'x+1',1,1),3),
 ('O to V',A(1,1,1,0,0,1,'x',1,1),'M67',A(1,1,1,0,0,'x+1',1,1),3),
 ('V to A',A(1,1,1,0,0,'x+1',1,1),'M23',A(1,2,0,0,'x+1',1,1),3)
]
# name, source minimum/parity, target affine shift, required minimum/parity
DOMAINS=[('B_even->S',2,-1,1),('B_even->T',2,0,2),('B_even->L assembled',2,0,2),('R->ThreeRow',3,0,1),('R->ThreeRow shifted',3,2,1),('B_odd->Dold',3,0,3),('B_odd->B_even',3,-1,2),('B_odd->Wold',3,0,3),('B_odd->S',3,0,1),('B_odd->Uold',3,1,2),('B_odd->R',3,0,3),('I->F2',4,0,2),('I->EvenL',4,0,4),('Q->T2 companion',4,0,2),('Q->EvenL',4,0,4),('A->CF',4,0,4),('A->B_odd',4,-1,3),('A->I',4,0,4),('A->B_even',4,0,2),('A->Mone',4,1,3),('A->Dold',4,1,3),('A->Q',4,0,4),('O application->A',3,1,4)]

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,required=True);ap.add_argument('--companion',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);args=ap.parse_args()
 sources=[];old={}
 for p in SOURCES:
  raw=subprocess.check_output(['git','show',FIXED+':'+p],cwd=args.repo)
  assert raw==(args.repo/p).read_bytes(),('working source changed',p)
  old[p]=raw.decode();sources.append({'path':p,'sha256':sha(raw)})
 assert sha(args.companion.read_bytes())==COMPANION_SHA
 tree=ast.parse(old['research/crim4_family_automaton_check.py'])
 transitions=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='TRANSITIONS' for t in n.targets))
 accepting={0,1,2,4,10,14,16}
 def run(q,w):
  for z in w:q=transitions[q][0 if z=='E' else 1]
  return q
 def word(p):
  assert all(a==0 and b>=0 for a,b in p)
  return ''.join('E'*b+'N' for a,b in p)
 def profile(p,m):
  ids=[i for i,x in enumerate(p) if x[0]]
  if not ids:
   w=word(p);s=run(0,w);return {'fixed_word':w,'s':s,'P':s in accepting}
  assert len(ids)==1 and p[ids[0]][0]==1
  i=ids[0];b=p[i][1];u=word(p[:i]);v='N'+word(p[i+1:]);q=run(0,u)
  assert m+b>=0
  r=run(q,'E'*(m+b));rr=run(r,'EE');assert rr==r,(p,m,r,rr)
  s=run(r,v)
  return {'u':u,'b':b,'q':q,'seed_exponent':m+b,'r':r,'EE_image':rr,'v':v,'s':s,'P':s in accepting}
 records=[]
 for name,p,m,expected in TABLES:
  actual={','.join(ops):q for q,ops in groups(p,m).items()}
  assert actual==expected,(name,actual,expected)
  rows=[]
  for ops,q in expected.items():
   prof=profile(q,m)
   if ops in ZERO_ROWS[name]:assert prof['P'],(name,ops,prof)
   rows.append({'operations':ops,'tuple':q,'display':show(q),'profile':prof,'claimed_zero':ops in ZERO_ROWS[name]})
  pairs=[]
  for (op,p1),(op2,p2) in itertools.combinations(expected.items(),2):pairs.append({'left':op,'right':op2,**collision(p1,p2,m)})
  records.append({'name':name,'source':p,'display':show(p),'minimum':m,'parity':None if m==0 else m%2,'raw_operations':len(moves(p,m)),'rows':rows,'distinct_rows':len(rows),'collisions':pairs,'pair_count':len(pairs),'source_profile':profile(p,m)})
 edges=[]
 for name,p,op,q,m in EDGES:
  assert moves(p,m).get(op)==q,(name,p,op,q)
  edges.append({'name':name,'source':p,'move':op,'target':q,'source_minimum':m,'legal_and_exact':True})
 domains=[]
 for name,m,shift,req in DOMAINS:
  actual=m+shift;assert actual>=req and actual%2==req%2
  domains.append({'name':name,'source_minimum':m,'source_parity':m%2,'parameter_shift':shift,'actual_target_minimum':actual,'required_target_minimum':req,'required_target_parity':req%2,'whole_domain_inclusion':True})
 z=A(2,0,0,1,1);conj=A(1,1,3,0);w=word(z);v=word(conj)
 assert w[::-1].translate(str.maketrans('EN','NE'))==v
 lengths=[];s=0
 for a,b in z:s+=b;lengths.append(s)
 tops=[sum(x>=k for x in lengths) for k in range(1,max(lengths)+1)]
 bottom=list(reversed(tops));incs=[bottom[0]]+[bottom[i]-bottom[i-1] for i in range(1,len(bottom))]
 assert lengths==[2,2,2,3,4] and bottom==[1,2,5,5] and incs==[1,1,3,0]
 out={'fixed_commit':FIXED,'author_only':True,'sources':sources,'companion':{'path':str(args.companion),'sha256':COMPANION_SHA,'statement_used':'T2=1 on positive even c>=2; uses here c>=4'},'tables':records,'literal_edges':edges,'domain_inclusions':domains,'actual_fixed_conjugation':{'source':z,'target':conj,'word':w,'conjugate_word':v,'source_rows_bottom_up':lengths,'target_rows_bottom_up':bottom,'old_value_call':'S2 Section 2.3 at odd t=3, value 2'},'method_boundary':'named one-layer tables, exact affine equalities, literal DFA seed/EE identities, legal edges, actual fixed conjugation; no SG function, recursion, numeric parameter sweep or old-code execution','summary':{'table_instances':len(records),'raw_operations':sum(x['raw_operations'] for x in records),'within_table_distinct_rows_sum':sum(x['distinct_rows'] for x in records),'affine_or_fixed_row_pairs':sum(x['pair_count'] for x in records),'literal_edges':len(edges),'domain_inclusions':len(domains),'fixed_conjugations':1}}
 args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps(out['summary']));print('Author bookkeeping only; independent acceptance is separate.')
if __name__=='__main__':main()
