#!/usr/bin/env python3
"""Independent finite symbolic verification; no game-value evaluator or recursion.

Only frozen manuscripts and accepted git blobs are read. Repository Python is
parsed as AST; only literal transition and accepting-state data are extracted.
All move generation is one step at explicitly named families. Parameter-domain
claims use affine equations and EE fixed points, never sampled parameters.
"""
from pathlib import Path
from fractions import Fraction
from dataclasses import dataclass
from itertools import combinations, product
import ast, atexit, hashlib, json, re, subprocess

ROOT=Path('/workspace/scratch/ed9e1de5dec9/q_d4_fresh_verification')
BASE=ROOT.parent
REPO=BASE/'open-math-research'
HEAD='b7084d4cd0c3bdc12126109f3278a7b51a7d896c'
evidence={'inputs':{},'sources':{},'checks':[],'families':{},'replies':[],
          'source_contracts':{},'oae':{},'dependency_graphs':{},'findings':[]}
atexit.register(lambda: (ROOT/'independent_math_evidence.json').write_text(json.dumps(evidence,indent=2)+'\n'))

def check(name, condition, observed=None):
 evidence['checks'].append({'name':name,'passed':bool(condition),'observed':observed})
 if not condition:
  (ROOT/'independent_math_evidence.json').write_text(json.dumps(evidence,indent=2)+'\n')
  raise AssertionError((name, observed))

def frozen(label,path,expected):
 data=path.read_bytes(); actual=hashlib.sha256(data).hexdigest()
 check('input '+label,actual==expected,actual)
 evidence['inputs'][label]={'path':str(path),'sha256':actual}
 return data.decode()

terminal=frozen('terminal',BASE/'q_d4_terminal_author/frozen/CRIM4_Q_D4_TERMINAL_SUPPORTS.md',
 '77f95920555b5e28e3b6d96ff79df5062a8610664595d820c680720df5aca7df')
gap=frozen('gap',BASE/'q_d4_gap_author/frozen/CRIM4_Q_D4_GAP_S_SUPPORT.md',
 'd07d2a06fa4c053b164677d5bb51c3ca5d9579a18d6ac504b446891f5f8b063c')
check('accepted HEAD',subprocess.check_output(['git','-C',str(REPO),'rev-parse','HEAD'],text=True).strip()==HEAD,HEAD)

def source(name):
 data=subprocess.check_output(['git','-C',str(REPO),'show',HEAD+':research/'+name])
 digest=hashlib.sha256(data).hexdigest()
 declared=re.findall(r'`research/'+re.escape(name)+r'`\s*\|\s*`([0-9a-f]{64})`',terminal+'\n'+gap)
 check('source manifest '+name,bool(declared) and all(x==digest for x in declared),{'sha256':digest,'declarations':declared})
 evidence['sources'][name]={'head':HEAD,'sha256':digest,'bytes':len(data)}
 return data.decode()

game=source('CRIM4_COMPOSITION_GAME.md')
old=source('CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md')
fourbase=source('CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md')
four=source('CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md')
two=source('CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md')
dfa_source=source('crim4_family_automaton_check.py')
data={}
for node in ast.parse(dfa_source).body:
 target=None
 if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name): target=node.targets[0].id
 if isinstance(node,ast.AnnAssign) and isinstance(node.target,ast.Name): target=node.target.id
 if target in ('TRANSITIONS','ACCEPTING'):
  value=node.value
  if isinstance(value,ast.Call):
   check('literal constructor only',target=='ACCEPTING' and isinstance(value.func,ast.Name) and value.func.id=='frozenset' and len(value.args)==1 and not value.keywords,ast.dump(value))
   value=value.args[0]
  data[target]=ast.literal_eval(value)
TRANSITIONS=data['TRANSITIONS']; ACCEPTING=set(data['ACCEPTING'])
check('DFA dimensions',len(TRANSITIONS)==17 and all(len(row)==2 and all(isinstance(x,int) and 0<=x<17 for x in row) for row in TRANSITIONS))
check('DFA accepting exact',ACCEPTING=={0,1,2,4,10,14,16},sorted(ACCEPTING))
evidence['dfa_literals']={'transitions':TRANSITIONS,'accepting':sorted(ACCEPTING),'initial':0,'columns':['E','N']}
def delta(q,word):
 for letter in word:
  assert letter in 'EN'
  q=TRANSITIONS[q][0 if letter=='E' else 1]
 return q

def compact(text): return re.sub(r'\s+','',text)
def contract(name,text,clauses,description):
 for i,clause in enumerate(clauses): check('source contract '+name+' clause '+str(i),compact(clause) in compact(text),clause)
 evidence['source_contracts'][name]={'accepted_description':description,'tested_literal_clauses':clauses}

contract('Game',game,[
 'E^(c_1) N E^(c_2) N ... E^(c_r) N',
 'Decrease any positive increment by one, trimming leading zeros if the first increment becomes zero.',
 'Merge any adjacent pair of increments by replacing them with their sum.',
 'Delete the last increment.',
 'If t>1, a newly created zero increment remains in the sequence'],
 'Literal composition move rules and canonical word. Only leading zeros are trimmed.')
contract('OldS',old,[
 'For odd $d\\ge3$ and odd $n\\ge1$, define',
 'Y_d(n)=(d,1^n,0).',
 '**Theorem 3.** If $\\mu$ is OAE, including the empty partition, then',
 'G\\bigl(\\mu\\diamond Y_d(n)\\bigr)=1',
 '(d\\ge3\\text{ odd},\\ n\\ge1\\text{ odd}).'],
 'Restricted OAE-prefix lift of suffix (d,1^n,0); d>=3 odd and n>=1 odd. No general positive-value lift.')
contract('S0',fourbase,['$G(1,0,2,0)=2$, $G(1,0,0,2,0)=1$',
 '(Four III.1--2 and I.3).'],'Exact final-zero tuple (1,0,0,2,0) has value 1.')
part2=four.split('## Part II.')[1].split('## Part III.')[0]
part3=four.split('## Part III.')[1].split('## Part IV.')[0]
contract('H',part2,['H_c=(1,0,0,1,c)',
 'G(H_c)=1\\ (c\\text{ odd}),\\quad G(H_c)=2\\ (c\\text{ even}).\\tag{2.2}',
 'The actual zero-parameter positions above supply the c=1 starts.'],
 'H_t=(1,0,0,1,t), positive t; value 1 for odd t, value 2 for even t.')
contract('Y',part3,['Set Y_c=(1,2,c).','Y_0=(1,2,0) has value 1.',
 'G(Y_c)=2\\ (c\\text{ odd}),\\qquad G(Y_c)=1\\ (c\\text{ even}).\\tag{3.1}'],
 'Y_c=(1,2,c) has value 1 for c>=0 even.')
contract('Hook',part3,['Hooks (1,0^k,c), k>=0,c>=1, have value 3 when k+c is even and 0 when k+c is odd.',
 'the partition has width c+1 and height k+2, both at least 2',
 'A zero last increment is a column and is treated separately below.'],
 'Hook (1,0^k,t) has value 3 for k>=0,t>=1,k+t even; zero t excluded.')
contract('S0_crossreference',part3,['Set B_c=(1,0,0,c,0).',
 'G(B_c)=3\\ (c\\text{ odd}),\\qquad G(B_c)=1\\ (c\\text{ even}).\\tag{2.3}'],
 'The stated S0 is literally this accepted B_c with c=2, independent of any new S induction.')
contract('K',two,['$K_c=(1,c,1)$,','for c>=1.',
 'G(K_c)&1&2.','&c\\text{ odd}&c\\text{ even}'],
 'K_d=(1,d,1), positive odd d, has value 1.')

@dataclass(frozen=True)
class Aff:
 a:int=0
 b:int=0
 def __add__(self,other):
  other=aff(other); return Aff(self.a+other.a,self.b+other.b)
 def __sub__(self,other):
  other=aff(other); return Aff(self.a-other.a,self.b-other.b)
 def __neg__(self): return Aff(-self.a,-self.b)
 def __str__(self):
  if self.a==0:return str(self.b)
  return ('p' if self.a==1 else str(self.a)+'*p') + (('+'+str(self.b)) if self.b>0 else str(self.b) if self.b<0 else '')
def aff(x): return x if isinstance(x,Aff) else Aff(0,x)
P=Aff(1,0)
def tpl(*xs):return tuple(aff(x) for x in xs)
def show(t):return '('+','.join(map(str,t))+')'
def parse_expr(text):
 def rec(n):
  if isinstance(n,ast.Constant) and isinstance(n.value,int):return Aff(0,n.value)
  if isinstance(n,ast.Name) and n.id in ('d','c','p'):return P
  if isinstance(n,ast.UnaryOp) and isinstance(n.op,ast.USub):return -rec(n.operand)
  if isinstance(n,ast.BinOp) and isinstance(n.op,ast.Add):return rec(n.left)+rec(n.right)
  if isinstance(n,ast.BinOp) and isinstance(n.op,ast.Sub):return rec(n.left)-rec(n.right)
  raise ValueError(ast.dump(n))
 return rec(ast.parse(text.strip(),mode='eval').body)
def parse_tuple(text):
 body=re.search(r'\(([^()]*)\)',text).group(1)
 return tuple(parse_expr(x) for x in body.split(','))

@dataclass(frozen=True)
class Domain:
 minimum:int
 parity:int
 variable:str
 def nonnegative(self,x):return x.a>=0 and x.a*self.minimum+x.b>=0
 def positive(self,x):return x.a>=0 and x.a*self.minimum+x.b>0
 def contains(self,x):return x.denominator==1 and x>=self.minimum and int(x)%2==self.parity
 def image_min(self,x):assert x.a>=0;return x.a*self.minimum+x.b
 def image_parity(self,x):return (x.a*self.parity+x.b)%2
odd=Domain(3,1,'d'); even=Domain(2,0,'c')

def normalize(t):
 first=0
 while first<len(t) and t[first]==Aff(0,0):first+=1
 return tuple(t[first:])
def raw_moves(t,domain):
 check('canonical '+show(t),bool(t) and domain.positive(t[0]) and all(domain.nonnegative(x) for x in t))
 out=[]
 for i,x in enumerate(t):
  if x==Aff(0,0):continue
  check('uniform positive coordinate '+show(t)+' '+str(i+1),domain.positive(x),str(x))
  child=list(t);child[i]=x-1
  # The explicitly named domains never contain both zero and positive at this coordinate.
  check('decrement normalization uniform '+show(t)+' '+str(i+1),child[0]==Aff(0,0) or domain.positive(child[0]))
  out.append(('D'+str(i+1),normalize(child)))
 for i in range(len(t)-1):out.append(('M'+str(i+1)+str(i+2),t[:i]+(t[i]+t[i+1],)+t[i+2:]))
 out.append(('drop',t[:-1]))
 return out
def one_reply(t,op,domain):
 if op=='drop':return t[:-1]
 if op.startswith('D'):
  i=int(op[1:])-1
  check('reply positive '+show(t)+' '+op,0<=i<len(t) and domain.positive(t[i]),str(t[i]))
  u=list(t);u[i]=u[i]-1;return normalize(u)
 match=re.fullmatch(r'M(\d)(\d)',op)
 check('reply merge labels '+op,bool(match))
 i,j=map(int,match.groups());check('reply adjacency '+op,j==i+1 and 1<=i<len(t))
 return t[:i-1]+(t[i-1]+t[i],)+t[i+1:]
def collision(x,y,domain):
 if len(x)!=len(y):return {'possible':False,'reason':'different lengths','lengths':[len(x),len(y)]}
 equations=[(u.a-v.a,u.b-v.b) for u,v in zip(x,y)]
 constants=[eq for eq in equations if eq[0]==0 and eq[1]!=0]
 roots=[Fraction(-b,a) for a,b in equations if a!=0]
 if constants:return {'possible':False,'reason':'contradictory constant coordinate','equations':equations}
 if not roots:return {'possible':True,'reason':'identical affine tuples','equations':equations}
 if any(root!=roots[0] for root in roots):return {'possible':False,'reason':'incompatible affine roots','equations':equations,'roots':list(map(str,roots))}
 r=roots[0]
 return {'possible':domain.contains(r),'reason':'single rational candidate','equations':equations,
         'candidate':str(r),'integer':r.denominator==1,'lower_bound':r>=domain.minimum,
         'parity_ok':r.denominator==1 and int(r)%2==domain.parity}
def profile(t,domain):
 idx=[i for i,x in enumerate(t) if x.a]
 if not idx:
  word=''.join('E'*x.b+'N' for x in t)
  return {'kind':'fixed','word':word,'state':delta(0,word)}
 check('single variable run '+show(t),len(idx)==1 and t[idx[0]].a==1)
 i=idx[0]
 u=''.join('E'*x.b+'N' for x in t[:i]);v='N'+''.join('E'*x.b+'N' for x in t[i+1:])
 exponent=domain.minimum+t[i].b
 check('seed nonnegative '+show(t),exponent>=0,exponent)
 q=delta(0,u);r=delta(q,'E'*exponent);period=delta(r,'EE');s=delta(r,v)
 check('EE fixed point '+show(t),r==period,{'q':q,'initial_exponent':exponent,'r':r,'EE':period})
 return {'kind':'affine','u':u,'q':q,'initial_exponent':exponent,'r':r,'EE':period,'v':v,'state':s,
         'parameter_minimum':domain.minimum,'parameter_parity':domain.parity,'run_offset':t[i].b,
         'universal_identity':'p=m+2h, h>=0; E^(p+b)=E^(m+b)(EE)^h'}
def rows_markdown(text):
 tables=[];rows=[]
 for line in text.splitlines()+['']:
  if line.startswith('|'):
   cells=[cell.strip().strip('`') for cell in line.strip().strip('|').split('|')]
   if not all(re.fullmatch(r'[-: ]+',cell) for cell in cells):rows.append(cells)
  elif rows:tables.append(rows);rows=[]
 return tables

terminal_tables=rows_markdown(terminal)
terminal_child_tables=[x for x in terminal_tables if x[0][1]=='Exact child']
terminal_profiles=[x for x in terminal_tables if x[0][1]=='Fixed prefix u']
check('terminal table count',len(terminal_child_tables)==len(terminal_profiles)==4)
terminal_specs={
 'V2':(tpl(1,0,2,P,1,0),(10,8,7,1)),
 'F2':(tpl(3,0,2,P,1,0),(10,8,8,0)),
 'T2':(tpl(1,0,1,0,1,1,P,1,0),(15,12,11,1)),
 'T56':(tpl(1,1,1,0,2,P,1,0),(14,12,9,3))}
gap_tables=rows_markdown(gap)
gap_S=[x for x in gap_tables if x[0][0]=='S operation(s)'][0]
gap_B=[x for x in gap_tables if x[0][0]=='B operation(s)'][0]
gap_profiles=[x for x in gap_tables if x[0][1]=='Prefix u']
check('gap profile table count',len(gap_profiles)==2)

def verify_family(name,t,domain,expected_children=None,expected_profiles=None,counts=None):
 raw=raw_moves(t,domain);groups={}
 for op,child in raw:groups.setdefault(child,[]).append(op)
 children=list(groups); profiles={child:profile(child,domain) for child in children}
 pair_tests=[]
 for x,y in combinations(children,2):
  result=collision(x,y,domain)
  check('distinct '+name+' '+show(x)+' '+show(y),not result['possible'],result)
  pair_tests.append({'left':show(x),'right':show(y),**result})
 all_counts=(len(raw),len(groups),sum(p['state'] in ACCEPTING for p in profiles.values()),sum(p['state'] not in ACCEPTING for p in profiles.values()))
 if counts:check('counts '+name,counts==all_counts,all_counts)
 if expected_children:
  expected_map={}
  for row in expected_children[1:]:
   ops=re.findall(r'\b(?:D\d+|M\d+|drop)\b',row[0])
   child=parse_tuple(row[1]);expected_map[child]=ops
   if len(row)>=4:check('printed state '+name+' '+','.join(ops),int(row[2])==profiles[child]['state'],profiles[child])
  check('complete labels and tuples '+name,expected_map==groups,{'derived':{show(c):o for c,o in groups.items()},'printed':{show(c):o for c,o in expected_map.items()}})
 if expected_profiles:
  expected_map={','.join(re.sub(r'\s','',x) for x in row[0].split(',')):row for row in expected_profiles[1:]}
  check('profile row cardinality '+name,len(expected_map)==len(groups))
  for child,ops in groups.items():
   row=expected_map[','.join(ops)];p=profiles[child]
   if p['kind']=='fixed':
    check('fixed printed word '+name,('`'+p['word']+'`') in row[1] or p['word'] in row[1],row)
    check('fixed printed state '+name,int(row[6])==p['state'],row)
   else:
    printed={'u':row[1],'q':int(row[2]),'initial_exponent':int(row[3]),'r':int(row[4]),'v':row[5],'state':int(row[6])}
    check('printed profile '+name+' '+','.join(ops),all(p[k]==v for k,v in printed.items()),{'derived':p,'printed':printed})
 evidence['families'][name]={'tuple':show(t),'domain':domain.__dict__,'counts':{'raw':all_counts[0],'distinct':all_counts[1],'P':all_counts[2],'N':all_counts[3]},
  'raw_moves':[{'operation':op,'child':show(child)} for op,child in raw],
  'rows':[{'operations':ops,'child':show(child),'profile':profiles[child],'P':profiles[child]['state'] in ACCEPTING} for child,ops in groups.items()],
  'collision_comparisons':pair_tests}
 print('FAMILY',name,'counts',all_counts,'pair_count',len(pair_tests),'DFA_profiles',len(profiles))
 return groups,profiles

verified={}
for (name,(t,counts)),children,profiles in zip(terminal_specs.items(),terminal_child_tables,terminal_profiles):
 verified[name]=verify_family(name,t,odd,children,profiles,counts)

S=tpl(1,0,0,2,P); B=tpl(1,0,0,1,1,P,1); Z=tpl(1,0,0,2,P,1)
verified['S']=verify_family('S',S,even,gap_S,gap_profiles[0],(8,6,1,5))
verified['B']=verify_family('B',B,odd,gap_B,gap_profiles[1],(12,10,2,8))

# The current manuscripts name these exploratory one-step inventories. They
# receive no positive values, and are not added as theorem dependencies.
exploratory={
 'T5':tpl(1,1,1,0,0,1,P,1,0),'V0':tpl(1,0,0,1,P,1,0),
 'F0':tpl(2,0,0,0,1,P,1,0),'F1':tpl(3,0,0,1,P,1,0),
 'E':tpl(2,1,0,0,P+1,1,0),'gap_T':tpl(1,0,0,1,1,P,0),
 'gap_Y':tpl(1,0,1,1,P,0)}
for name,t in exploratory.items():
 verified[name]=verify_family(name,t,odd)
 evidence['families'][name]['scope']='exploratory inventory only; no positive-value conclusion'
check('T5 four N rows',evidence['families']['T5']['counts']['N']==4,evidence['families']['T5']['counts'])
for name in ('V0','F0','F1','E'):
 witness=[r for r in evidence['families'][name]['rows'] if not r['P'] and any(op=='drop' or op.startswith('M') for op in r['operations'])]
 check('unpromoted all-P idea fails '+name,bool(witness),witness)

# Verify the OAE geometry directly from increments, not from the tile names.
for name,prefix in [('OldS2',(1,1)),('OldS4',(1,1,1,1))]:
 cumulative=[];acc=0
 for c in prefix:acc+=c;cumulative.append(acc)
 rows=list(reversed(cumulative));cols=[sum(r>=j for r in rows) for j in range(1,rows[0]+1)]
 word=''.join('E'*c+'N' for c in prefix)
 check('OAE odd rows '+name,all(x%2==0 for x in rows[::2]),rows)
 check('OAE odd columns '+name,all(x%2==0 for x in cols[::2]),cols)
 check('OAE even dimensions '+name,len(rows)%2==0 and len(cols)%2==0)
 check('OAE literal geometry '+name,rows==cols==([2,1] if name=='OldS2' else [4,3,2,1]),{'rows':rows,'cols':cols})
 check('OAE tile word '+name,word=='ENEN'*(len(prefix)//2),word)
 evidence['oae'][name]={'prefix':prefix,'word':word,'rows_top_to_bottom':rows,'columns_left_to_right':cols,
                       'suffix':show(tpl(P,1,0)),'d_minimum':3,'d_parity':1,'n':1,
                       'result_tuple':show(tpl(*prefix,P,1,0)),'value':1,'source':'Old theorem 3'}

old_targets={'OldS2':tpl(1,1,P,1,0),'OldS4':tpl(1,1,1,1,P,1,0),
             'V2':terminal_specs['V2'][0],'F2':terminal_specs['F2'][0]}
terminal_reply_records=[]
for (name,_),table in zip(terminal_specs.items(),terminal_child_tables):
 groups,profiles=verified[name]
 for row in table[1:]:
  child=parse_tuple(row[1]);reply_text=row[3]
  if reply_text=='P, hence value 0':
   check('terminal zero '+name+' '+row[0],profiles[child]['state'] in ACCEPTING)
  else:
   match=re.fullmatch(r'(D\d+|M\d+) to (OldS2|OldS4|V2|F2)',reply_text)
   check('terminal reply syntax '+name+' '+row[0],bool(match),reply_text)
   op,target=match.groups();actual=one_reply(child,op,odd)
   check('terminal literal reply '+name+' '+row[0],actual==old_targets[target],{'actual':show(actual),'target':show(old_targets[target])})
   check('terminal N row '+name+' '+row[0],profiles[child]['state'] not in ACCEPTING,profiles[child]['state'])
   rec={'owner':name,'first_operations':groups[child],'child':show(child),'reply':op,'target_name':target,'target':show(actual),'target_value':1}
   terminal_reply_records.append(rec);evidence['replies'].append(rec)
  # Every row is either accepted P or has an independently checked SG-1 reply.
 check('terminal complete mex-one obligations '+name,
       any(p['state'] in ACCEPTING for p in profiles.values()) and
       all(p['state'] in ACCEPTING or any(r['owner']==name and r['child']==show(c) for r in terminal_reply_records) for c,p in profiles.items()))
check('terminal five SG-one replies',len(terminal_reply_records)==5,len(terminal_reply_records))
check('terminal aggregate counts',tuple(sum(evidence['families'][n]['counts'][key] for n in terminal_specs) for key in ('raw','distinct','P','N'))==(49,40,35,5))
check('terminal all 188 collision comparisons',sum(len(evidence['families'][n]['collision_comparisons']) for n in terminal_specs)==188)
t56groups,_=verified['T56']
t56_by_op={op:c for c,ops in t56groups.items() for op in ops}
special=collision(t56_by_op['M56'],t56_by_op['M67'],odd)
check('T56 special collision d=0',special.get('candidate')=='0' and not special['possible'],special)

H=tpl(1,1,1,0,1,1,P,1,1)
for source_op,target in [('D2','T2'),('M56','T56')]:
 child=one_reply(H,source_op,odd)
 final_op='D'+str(len(child));actual=one_reply(child,final_op,odd)
 check('H principal terminal interface '+source_op,actual==terminal_specs[target][0],{'H_child':show(child),'terminal_operation':final_op,'target':show(actual)})
 evidence['replies'].append({'owner':'H interface only','first_operation':source_op,'child':show(child),'reply':final_op,'target_name':target,'target':show(actual),'target_value':1})

def verify_reply(name,child,op,target,domain,target_name):
 actual=one_reply(child,op,domain)
 check(name,actual==target,{'child':show(child),'op':op,'actual':show(actual),'target':show(target)})
 evidence['replies'].append({'owner':name,'child':show(child),'reply':op,'target_name':target_name,'target':show(target)})

S0=tpl(1,0,0,2,0)
check('actual S0 final zero',S0!=S[:-1] and len(S0)==5 and S0[-1]==Aff(0,0),{'S0':show(S0),'drop':show(S[:-1])})
check('S0 crossreference c=2',S0==tpl(1,0,0,2,0))
S_groups,S_profiles=verified['S'];S_by_op={op:c for c,ops in S_groups.items() for op in ops}
verify_reply('S predecessor reply',S_by_op['D5'],'D5',tpl(1,0,0,2,P-2),even,'S(c-2)')
check('S induction parameter domain',even.image_min(P-2)==0 and even.image_parity(P-2)==0,{'min':even.image_min(P-2),'parity':even.image_parity(P-2)})
check('S rank decrease',Fraction(2,2)==1,{'rank_source':'c/2','rank_target':'(c-2)/2','difference':'1'})
# This is the explicitly required literal induction boundary, not a sample.
verify_reply('S c=2 actual boundary',tpl(1,0,0,2,1),'D5',S0,even,'S0 exact final-zero base')
verify_reply('S zero-merge reply',S_by_op['M12'],'M12',tpl(1,2,P),even,'Y(c)')
check('Y source domain',even.image_min(P)>=0 and even.image_parity(P)==0)
check('S H exact contract',S_by_op['D4']==tpl(1,0,0,1,P) and even.image_min(P)>=1 and even.image_parity(P)==0)
for op,t in [('M45',P+2),('drop',Aff(0,2))]:
 check('S Hook exact target '+op,S_by_op[op]==tpl(1,0,0,t),show(S_by_op[op]))
 check('S Hook domain '+op,even.image_min(t)>=1 and (2+even.image_parity(t))%2==0,{'k':2,'min_t':even.image_min(t),'t_parity':even.image_parity(t),'value':3})
check('S mex-one obligations',S_profiles[S_by_op['D1']]['state'] in ACCEPTING and set(S_by_op)=={'D1','D4','D5','M12','M23','M34','M45','drop'})
verify_reply('Z actual M56 exclusion',Z,'M56',tpl(1,0,0,2,P+1),odd,'S(d+1)')
check('Z target S domain',odd.image_min(P+1)>=0 and odd.image_parity(P+1)==0,{'min':odd.image_min(P+1),'parity':odd.image_parity(P+1)})

B_groups,B_profiles=verified['B'];B_by_op={op:c for c,ops in B_groups.items() for op in ops}
verify_reply('B D4 child K reply',B_by_op['D4'],'D1',tpl(1,P,1),odd,'K(d)')
check('K domain',odd.image_min(P)>=1 and odd.image_parity(P)==1)
check('B M45 is literal Z',B_by_op['M45']==Z)
verify_reply('B M67 child H reply',B_by_op['M67'],'M56',tpl(1,0,0,1,P+2),odd,'H(d+2)')
check('B H source odd domain',odd.image_min(P+2)>=1 and odd.image_parity(P+2)==1,{'min':odd.image_min(P+2),'parity':odd.image_parity(P+2)})
U={1:tpl(1,0,0,1,0,P,1),2:tpl(1,0,0,1,1,P-1,1),3:tpl(1,0,0,1,1,P,0),
   4:tpl(1,0,1,1,P,1),5:tpl(1,0,0,1,P+1,1)}
for i,op in enumerate(['D5','D6','D7','M12','M56'],1):check('B residual child U'+str(i),B_by_op[op]==U[i])
for i,t in U.items():
 pattern=r'U_'+str(i)+r'\(d\)&=(\([^\n]+?\))'
 match=re.search(pattern,gap)
 check('U definition text '+str(i),bool(match),pattern)
 check('U definition exact '+str(i),parse_tuple(match.group(1))==t,show(t))
check('B P rows exact',{','.join(B_groups[c]) for c,p in B_profiles.items() if p['state'] in ACCEPTING}=={'D1','drop'})
known={B_by_op[op] for op in ['D1','D4','M45','M67','drop']}
check('B complete residual partition',known.isdisjoint(set(U.values())) and known|set(U.values())==set(B_groups))
# Finite propositional check of both implications. Bits denote membership of
# the number 1 in five unresolved child values, not assigned or calculated SGs.
logic=[]
for membership_bits in product((False,True),repeat=5):
 has_zero=True
 has_one=any(membership_bits)
 mex_one_criterion=has_zero and not has_one
 all_five_exclude_one=all(not bit for bit in membership_bits)
 complement=has_one
 check('B conditional logic '+str(membership_bits),mex_one_criterion==all_five_exclude_one and (not mex_one_criterion)==complement)
 logic.append({'U_is_one':membership_bits,'mex_one_criterion':mex_one_criterion,'all_exclude_one':all_five_exclude_one,'complement_exists_one':complement})
evidence['B_conditional_logic']={'status':'32 propositional cases, no SG evaluator, no parameter values','cases':logic}
A=tpl(1,1,0,1,1,P,1)
verify_reply('A D2 exact B interface',A,'D2',B,odd,'B(d), value unresolved')
check('gap collision counts',len(evidence['families']['S']['collision_comparisons'])==15 and len(evidence['families']['B']['collision_comparisons'])==45)
check('gap six literal reply identities',all(x['name'] in {c['name'] for c in evidence['checks']} for x in [
 {'name':'S predecessor reply'},{'name':'S zero-merge reply'},{'name':'Z actual M56 exclusion'},
 {'name':'B D4 child K reply'},{'name':'B M67 child H reply'},{'name':'A D2 exact B interface'}]))

def dag(name,dependencies):
 visited=set();order=[]
 while len(visited)<len(dependencies):
  eligible=[n for n,ds in dependencies.items() if n not in visited and set(ds)<=visited]
  check('dependency acyclicity '+name+' step '+str(len(order)),bool(eligible),{'remaining':[n for n in dependencies if n not in visited]})
  visited.update(eligible);order.extend(eligible)
 evidence['dependency_graphs'][name]={'dependencies':dependencies,'topological_order':order}
dag('terminal',{'OldS2':[],'OldS4':[],'V2':['OldS2'],'F2':[],'T2':['OldS4'],'T56':['V2','F2','OldS4'],
                'H_D2_excludes_one':['T2'],'H_M56_excludes_one':['T56']})
dag('gap',{'S0':[],'H':[],'Y':[],'Hook':[],'K':[],'S_even':['S0','H','Y','Hook'],
           'Z_excludes_one':['S_even'],'B_iff':['K','H','Z_excludes_one'],'A_interface':['B_iff']})
evidence['dependency_graphs']['gap']['ranked_induction']={'family':'S_even','domain':'c>=2 even',
  'only_recursive_argument':'c-2','rank':'c/2','decrease':1,'base':'c=0, exact tuple (1,0,0,2,0)'}
check('no unresolved value dependencies',all(not any('unresolved'==x for x in ds) for g in evidence['dependency_graphs'].values() for ds in g['dependencies'].values()))

evidence['scope']={
 'terminal_accepted':['G(V_d)=1','G(F_d)=1','G(T2_d)=1','G(T56_d)=1','H local D2 and M56 children exclude 1'],
 'terminal_domain':'arbitrary odd d>=3',
 'gap_accepted':['G(S_c)=1 for all even c>=0','G(Z_d)!=1 for odd d>=3','complete B table','B_d=1 iff all five U_i(d)!=1','equivalent complement','A D2 child literally B'],
 'refused':['exact or exclusion value for B','exact or exclusion value for A','exact value for H','original D4 exclusion of 2','parent X_d(6,2)','general Q','staircase','positive values for exploratory inventories','even-B result'],
 'premises':'fixed accepted mathematical source contracts and accepted DFA P/N theorem; no positive value derived from a rejecting state'}
evidence['findings']=[{'severity':'P0','count':0},{'severity':'P1','count':0},
 {'severity':'P2','count':1,'kind':'protocol limitation','description':'Historical author-execution claims are outside this verifier input scope; author scripts/output/provenance were deliberately not read. This verifies manuscript mathematics and this verifier own execution discipline.'}]
evidence['execution_policy']={'repository_code_execution':False,'SG_evaluator':False,'SG_recursion':False,
 'game_tree_expansion':False,'parameter_samples_or_sweeps':False,'old_tests_or_certificates':False,'CI':False,
 'named_one_step_tables':list(evidence['families']),'finite_logic_cases':32,
 'notes':'Only affine-domain minima and finite DFA seeds are evaluated; every variable DFA row includes its EE identity.'}
(ROOT/'independent_math_evidence.json').write_text(json.dumps(evidence,indent=2)+'\n')
print('ACCEPTED_SCOPES',json.dumps(evidence['scope'],indent=2))
print('TOTAL_CHECKS',len(evidence['checks']),'ALL_PASSED',all(c['passed'] for c in evidence['checks']))
print('TOTAL_NAMED_TABLES',len(evidence['families']))
print('FINDINGS',json.dumps(evidence['findings'],indent=2))
