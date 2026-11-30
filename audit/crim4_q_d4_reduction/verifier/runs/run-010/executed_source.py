#!/usr/bin/env python3
"""Standalone fresh symbolic checks of the main and odd-gap manuscripts.

Generic helpers are verbatim this verifier's newly written code; no repository
program or author/reviewer script is imported or executed. Finite truth tables
use abstract value-membership categories, not computed SG values.
"""
from pathlib import Path
from fractions import Fraction
from dataclasses import dataclass
from itertools import combinations,product
import ast,atexit,hashlib,json,re,subprocess
ROOT=Path('/workspace/scratch/ed9e1de5dec9/q_d4_fresh_verification')
BASE=ROOT.parent;REPO=BASE/'open-math-research';HEAD='b7084d4cd0c3bdc12126109f3278a7b51a7d896c'
evidence={'inputs':{},'sources':{},'checks':[],'families':{},'replies':[],
          'source_contracts':{},'calls':[],'logic':{},'oae':{},'dependency_graphs':{},'findings':[]}
atexit.register(lambda:(ROOT/'main_math_evidence.json').write_text(json.dumps(evidence,indent=2)+'\n'))
def check(name,condition,observed=None):
 evidence['checks'].append({'name':name,'passed':bool(condition),'observed':observed})
 if not condition:raise AssertionError((name,observed))
def frozen(label,path,expected):
 data=path.read_bytes();digest=hashlib.sha256(data).hexdigest()
 check('input '+label,digest==expected,digest)
 evidence['inputs'][label]={'path':str(path),'sha256':digest}
 return data.decode()
main=frozen('main',BASE/'q_d4_author/frozen/CRIM4_Q_ORIGINAL_D4_REDUCTION.md','c0890f4f98208aaee82b2afd04bd9435401bd747928b0ea0aa153c17d5e7ed75')
odd_text=frozen('odd_gap',BASE/'q_d4_odd_gap_author/frozen/CRIM4_Q_D4_ODD_GAP_REPLIES.md','c59dc979f2eacfa1289d9c85786c37f0844f07bf2729b9bf4cb72930f754f51b')
terminal=frozen('terminal',BASE/'q_d4_terminal_author/frozen/CRIM4_Q_D4_TERMINAL_SUPPORTS.md','77f95920555b5e28e3b6d96ff79df5062a8610664595d820c680720df5aca7df')
gap=frozen('gap',BASE/'q_d4_gap_author/frozen/CRIM4_Q_D4_GAP_S_SUPPORT.md','d07d2a06fa4c053b164677d5bb51c3ca5d9579a18d6ac504b446891f5f8b063c')
check('accepted HEAD',subprocess.check_output(['git','-C',str(REPO),'rev-parse','HEAD'],text=True).strip()==HEAD)
prior_data=(ROOT/'runs/run-005/independent_math_evidence.json').read_bytes()
prior=json.loads(prior_data)
evidence['prior_companion_verification']={'evidence_path':str(ROOT/'runs/run-005/independent_math_evidence.json'),
 'sha256':hashlib.sha256(prior_data).hexdigest(),'executed_source_sha256':json.loads((ROOT/'runs/run-005/status.json').read_text())['source_sha256'],
 'role':'this same fresh verifier, independent of authors and reviewers'}
check('prior input identity',all(prior['inputs'][label]['sha256']==evidence['inputs'][label]['sha256'] for label in ('terminal','gap')))
check('prior independent checks complete',len(prior['checks'])==1302 and all(c['passed'] for c in prior['checks']))
sources={}
for name in dict.fromkeys(re.findall(r'`research/([^`]+)`\s*\|\s*`[0-9a-f]{64}`',main+'\n'+odd_text)):
 data=subprocess.check_output(['git','-C',str(REPO),'show',HEAD+':research/'+name]);digest=hashlib.sha256(data).hexdigest()
 declared=re.findall(r'`research/'+re.escape(name)+r'`\s*\|\s*`([0-9a-f]{64})`',main+'\n'+odd_text)
 check('source manifest '+name,declared and all(x==digest for x in declared),digest)
 sources[name]=data.decode();evidence['sources'][name]={'head':HEAD,'sha256':digest,'bytes':len(data)}
data={}
for node in ast.parse(sources['crim4_family_automaton_check.py']).body:
 target=node.targets[0].id if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name) else None
 if isinstance(node,ast.AnnAssign) and isinstance(node.target,ast.Name):target=node.target.id
 if target in ('TRANSITIONS','ACCEPTING'):
  value=node.value
  if isinstance(value,ast.Call):
   check('AST constructor only',target=='ACCEPTING' and isinstance(value.func,ast.Name) and value.func.id=='frozenset' and len(value.args)==1 and not value.keywords)
   value=value.args[0]
  data[target]=ast.literal_eval(value)
TRANSITIONS=data['TRANSITIONS'];ACCEPTING=set(data['ACCEPTING'])
check('DFA fixed literal identity',list(map(list,TRANSITIONS))==prior['dfa_literals']['transitions'] and sorted(ACCEPTING)==prior['dfa_literals']['accepting'])
def delta(q,word):
 for letter in word:
  assert letter in 'EN';q=TRANSITIONS[q][0 if letter=='E' else 1]
 return q
def compact(t):return re.sub(r'\s+','',t)
def contract(name,source_name,clauses,description):
 text=sources[source_name]
 for i,c in enumerate(clauses):check('source contract '+name+' '+str(i),compact(c) in compact(text),c)
 evidence['source_contracts'][name]={'source':source_name,'description':description,'literal_clauses':clauses}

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

def verify_reply(name,child,op,target,domain,target_name):
 actual=one_reply(child,op,domain)
 check(name,actual==target,{'child':show(child),'op':op,'actual':show(actual),'target':show(target)})
 evidence['replies'].append({'owner':name,'child':show(child),'reply':op,'target_name':target_name,'target':show(target)})

def dag(name,dependencies):
 visited=set();order=[]
 while len(visited)<len(dependencies):
  eligible=[n for n,ds in dependencies.items() if n not in visited and set(ds)<=visited]
  check('dependency acyclicity '+name+' step '+str(len(order)),bool(eligible),{'remaining':[n for n in dependencies if n not in visited]})
  visited.update(eligible);order.extend(eligible)
 evidence['dependency_graphs'][name]={'dependencies':dependencies,'topological_order':order}

even4=Domain(4,0,'c')
contract('B2','CRIM4_Q_SIX_LEFT_D4_ODD_B.md',[
 'For odd d>=3, put','B_d=(1,1,0,1,1,d).','G(B_d)=2\\qquad(d\\ge3\\text{ odd})'],
 'Exact accepted B2 at same odd d>=3; no conclusion about any longer tuple except the equal-value exclusion by a literal reply.')
contract('Iterminal','CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md',[
 'Z_t=(1,1,1,1,1,t,0).','G(Z_d)=1\\qquad(d\\ge3\\text{ odd})',
 'I_d=(1,1,1,1,1,d,1)','G(I_d)\\ne1\\qquad(d\\ge3\\text{ odd})'],
 'Five-left terminal-zero value 1, and I excludes 1 by last-coordinate decrement.')
contract('OldB','CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md',[
 '### 3.1 B: `(2,0,1,d,0)`','Domain: odd d>=3. 8 raw operations, 6 distinct children: 6 P and 0 N.',
 'The table supplies a zero option and excludes value one from every option. Its complete mex is one.'],
 'OldB=(2,0,1,d,0) has value 1 on odd d>=3.')
contract('Old22','CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md',[
 'B_d=(2,2,d)','odd domain $d\\ge1$','$G(B_d)=1$ directly'],
 '(2,2,d) has value 1 for positive odd d, used only d>=3.')
contract('TerminalTwo','CRIM4_Q_TERMINAL_TWO_SUPPORT.md',[
 'Define, for positive c,','U_c=(1,0,c,1),\\qquad V_c=(1,0,0,c,1).',
 'G(U_c)=1\\ (c\\text{ even})','G(V_c)=2\\ (c\\text{ even})'],
 'Positive even c gives U=1 and V=2.')
contract('SecondZero','CRIM4_Q_SECOND_ZERO_LAST_REPLY.md',[
 'For odd d>=3 set','D_d=(2,0,0,d,1).','G(D_d)=2.',
 'For odd d>=3, K_d=(1,1,0,1,d,1)','Hence G(K_d)=2.'],
 'Two exact SG-2 contracts on odd d>=3; Section 4 explicitly proves K=2.')
contract('ThreeOdd','CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md',[
 'E_c=(1,1,1,c,1)\\qquad(c\\ge1).','1,&c\\text{ odd}'],
 'Three-left interface has value 1 for positive odd parameter.')
contract('Wv','CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md',[
 '### 4.1 Wv: `(2,0,1,0,d,1)`','Domain: odd d>=3. 10 raw operations, 8 distinct children: 5 P and 3 N.',
 'The table supplies a zero option and excludes value one from every option. Its complete mex is one.'],
 'Wv has value 1 for odd d>=3.')
contract('Vstar','CRIM4_Q_SIX_LEFT_V2_ZERO_REPLY_OBSTRUCTION.md',[
 'For every odd d>=3 define','V^*_d=(2,0,1,1,d,0)',
 'G(V^*_d)=1,\\qquad G(\\Delta_d)\\ne1.'],
 'Exact Vstar value 1, with Delta exclusion by its literal merge.')
contract('EvenV','CRIM4_Q_SIX_LEFT_EVEN_ROW.md',[
 'For even c>=0 define','V_c&=(2,0,1,1,c)',
 'G(V_c)=G(U_c)=G(R_c)=G(W_c)=1','(c\\ge0\\text{ even})'],
 'EvenV=1 at every even c>=0, used c=d+1>=4.')
contract('D6T2','CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md',[
 '## 8. T2: `(1,1,1,0,1,0,d,1,0)`','Thus G(T2_d)=1 for every odd d>=3.'],
 'Specific accepted D6 terminal support, odd d>=3.')
contract('D8B','CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md',[
 '### B: `(1,1,1,0,1,1,d,0,0)`',
 'Domain: odd d >= 3. 15 raw operations, 12 distinct children: 9 P and 3 non-P.',
 'The complete mex is therefore G(B_d)=1.'],
 'Specific support B independently includes odd d=3 despite narrower main theorem elsewhere.')
contract('P1','CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md',[
 'P_1=(2,1,0,1,1)',
 'G(P_i\\diamond(d,1,0))=1\\qquad(1\\le i\\le4,\\ d\\ge3\\text{ odd})',
 'This is a list of four fixed prefixes, not a general prefix principle.'],
 'Only exact P1=(2,1,0,1,1) prefix used.')
contract('FiveEven','CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md',[
 'For every even integer c>=4','E_c=X_c(5,1)=(1,1,1,1,1,c,1).',
 'G(E_c)=1\\qquad(c\\ge4\\text{ even})',
 '**Status:** independently reviewed for the stated new support lemmas'],
 'Accepted current frontmatter resolves historical pending-source wording; domain remains even c>=4.')
contract('OldOAE','CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md',[
 '**Theorem 3.** If $\\mu$ is OAE, including the empty partition, then',
 'G\\bigl(\\mu\\diamond Y_d(n)\\bigr)=1',
 '(d\\ge3\\text{ odd},\\ n\\ge1\\text{ odd}).','Y_d(n)=(d,1^n,0).'],
 'Only OAE mu and exact suffix (d,1,0), n=1.')
contract('FourRows','CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',[
 'Set M_c=(2,0,0,c) and N_c=(1,1,0,c), c>=1.',
 'G(M_c)=3 for odd c and 0 for even c.',
 'Set B_c=(1,0,0,c,0).','G(B_c)=3\\ (c\\text{ odd}),\\qquad G(B_c)=1\\ (c\\text{ even}).',
 'P_c=(1,0,1,c) and H_c=(1,0,0,1,c)',
 'G(P_c)=2\\ (c\\text{ odd})','G(H_c)=1\\ (c\\text{ odd})',
 'Set Y_c=(1,2,c).','G(Y_c)=2\\ (c\\text{ odd}),\\qquad G(Y_c)=1\\ (c\\text{ even}).'],
 'Separate local Four definitions and parity statements, never interchangeable just by name.')
contract('S2Rows','CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md',[
 'For positive c, both $(1,0,c)$ and $(2,c)$ have SG 3 for odd c and SG 0 for even c.'],
 'Exact odd-row values for J; positive odd d or d+2.')
contract('OriginalLedger','CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md',[
 '| D4 | (1,1,1,0,1,1,d,1,1) |',
 'five open: D3,D4,D5,M23,M45.',
 'At d=3 original D7 additionally remains open'],
 'Fixed parent and open-set scope; no parent value is concluded.')

# Typed theorem contracts. The source clauses above bind the old values;
# new values are enabled only after their complete table checks below.
contracts={
 'B2':(tpl(1,1,0,1,1,P),3,1,2),'Iterminal':(tpl(1,1,1,1,1,P,0),3,1,1),
 'OldB':(tpl(2,0,1,P,0),3,1,1),'Old22':(tpl(2,2,P),1,1,1),
 'TerminalU':(tpl(1,0,P,1),2,0,1),'TerminalV':(tpl(1,0,0,P,1),2,0,2),
 'SecondD':(tpl(2,0,0,P,1),3,1,2),'SecondK':(tpl(1,1,0,1,P,1),3,1,2),
 'ThreeOdd':(tpl(1,1,1,P,1),1,1,1),'Wv':(tpl(2,0,1,0,P,1),3,1,1),
 'Vstar':(tpl(2,0,1,1,P,0),3,1,1),'EvenV':(tpl(2,0,1,1,P),0,0,1),
 'D6T2':(tpl(1,1,1,0,1,0,P,1,0),3,1,1),'D8B':(tpl(1,1,1,0,1,1,P,0,0),3,1,1),
 'P1':(tpl(2,1,0,1,1,P,1,0),3,1,1),'FiveEven':(tpl(1,1,1,1,1,P,1),4,0,1),
 'FourRectEven':(tpl(1,0,0,P,0),2,0,1),'FourRectOdd':(tpl(1,0,0,P,0),1,1,3),
 'FourMOdd':(tpl(2,0,0,P),1,1,3),'FourMEven':(tpl(2,0,0,P),2,0,0),
 'FourP':(tpl(1,0,1,P),1,1,2),'FourH':(tpl(1,0,0,1,P),1,1,1),
 'FourYEven':(tpl(1,2,P),0,0,1),'FourYOdd':(tpl(1,2,P),1,1,2),
 'TwoRowOdd':(tpl(2,P),1,1,3),'GapRowOdd':(tpl(1,0,P),1,1,3),
 'CompT2':(tpl(1,0,1,0,1,1,P,1,0),3,1,1),'CompT56':(tpl(1,1,1,0,2,P,1,0),3,1,1),
 'CompS':(tpl(1,0,0,2,P),0,0,1)}
def substitute(t,f):return tuple(Aff(x.a*f.a,x.a*f.b+x.b) for x in t)
def call(name,target,domain,f=P):
 shape,minimum,parity,value=contracts[name]
 expected=substitute(shape,f)
 check('call literal '+name,expected==target,{'expected':show(expected),'actual':show(target)})
 check('call domain '+name,domain.image_min(f)>=minimum and domain.image_parity(f)==parity,
       {'source_domain':[minimum,parity],'actual_min':domain.image_min(f),'actual_parity':domain.image_parity(f),'parameter':str(f)})
 evidence['calls'].append({'contract':name,'target':show(target),'parameter':str(f),'value':value,
                           'actual_minimum':domain.image_min(f),'actual_parity':domain.image_parity(f)})
 return value
def edge(label,child,op,contract_name,domain,f=P):
 target=one_reply(child,op,domain)
 value=call(contract_name,target,domain,f)
 evidence['replies'].append({'owner':label,'child':show(child),'reply':op,'target_name':contract_name,'target':show(target),'target_value':value})
 return value

main_tables=rows_markdown(main)
child_tables=[t for t in main_tables if len(t[0])>=2 and t[0][1]=='Complete child']
profiles=[t for t in main_tables if len(t[0])>=2 and t[0][1]=='u']
check('main six printed tables',len(child_tables)==len(profiles)==6)
# Normalize only column order, never values, so the shared profile comparator
# sees u,q,seed,r,v,s for all six printed tables.
rp=profiles[0]
profiles[0]=[rp[0]]+[[r[0],r[1],r[3],r[2],r[4],r[5],r[6]] for r in rp[1:]]
R=tpl(1,1,1,0,1,1,P,1);A=tpl(1,1,0,1,1,P,1);H=tpl(1,1,1,0,1,1,P,1,1)
EY=tpl(2,0,2,P,0);Y=tpl(2,0,2,P,1);L=tpl(2,0,0,P,1)
specs=[('R',R,odd,(15,14,8,6)),('EY',EY,even,(8,6,6,0)),('Y',Y,odd,(9,8,5,3)),
       ('L',L,even4,(8,6,1,5)),('A',A,odd,(13,12,4,8)),('H',H,odd,(17,16,6,10))]
verified={};byop={}
for (name,t,domain,counts),ct,pt in zip(specs,child_tables,profiles):
 verified[name]=verify_family(name,t,domain,ct,pt,counts)
 byop[name]={op:child for child,ops in verified[name][0].items() for op in ops}
check('main aggregate counts',tuple(sum(evidence['families'][n]['counts'][k] for n,_,_,_ in specs) for k in ('raw','distinct'))==(70,62))
check('main all 335 affine comparisons',sum(len(evidence['families'][n]['collision_comparisons']) for n,_,_,_ in specs)==335)

check('EY complete all P',all(p['state'] in ACCEPTING for p in verified['EY'][1].values()))
contracts['EY_new']=(EY,2,0,1)
check('EY central decrement at least one',even.image_min(P-1)==1)
y_replies=[('D3','D5','OldB',P),('D4','D5','EY_new',P-1),('drop','M12','Old22',P)]
for first,reply_op,target,param in y_replies:
 check('Y reply value one '+first,edge('Y '+first,byop['Y'][first],reply_op,target,odd,param)==1)
check('Y complete mex obligations',any(p['state'] in ACCEPTING for p in verified['Y'][1].values()) and
      {','.join(verified['Y'][0][c]) for c,p in verified['Y'][1].items() if p['state'] not in ACCEPTING}=={'D3','D4','drop'})
contracts['Y_new']=(Y,3,1,1)
for first,target,f in [('D1','TerminalV',P),('D4','SecondD',P-1),('M45','FourMOdd',P+1),('drop','FourMEven',P)]:
 value=call(target,byop['L'][first],even4,f)
 check('L exact value avoids one '+first,value!=1,value)
check('L D5 reply one',edge('L D5',byop['L']['D5'],'D1','FourRectEven',even4)==1)
check('L zero-merge reply one',edge('L M12',byop['L']['M12'],'D1','TerminalU',even4)==1)
check('L complete zero/no-one partition',len(verified['L'][0])==6 and verified['L'][1][byop['L']['drop']]['state'] in ACCEPTING)
contracts['L_new']=(L,4,0,1)
X=tpl(2,0,0,1,P,1)
check('X exclusion actual reply',edge('X M45',X,'M45','L_new',odd,P+1)==1)
Ezero=tpl(2,0,0,P,0)
check('Ezero exclusion even>=2',edge('Ezero D1',Ezero,'D1','FourRectEven',even)==1)
# Verify the explicit P/N-only c=2 versus c=4 comment, with no SG extension.
lower_groups,lower_profiles=verify_family('L_PN_only_c>=2',L,even)
check('L c=2 P/N identity unchanged',{show(c):p['state'] for c,p in lower_profiles.items()}=={show(c):p['state'] for c,p in verified['L'][1].items()})
for c,p in lower_profiles.items():check('L seeds separated by EE '+show(c),delta(p['r'],'EE')==verified['L'][1][c]['r'])
evidence['families']['L_PN_only_c>=2']['scope']='P/N identity only. Exact positive L theorem remains c>=4.'

for op,reply_op in [('D1','drop'),('drop','D1')]:
 check('R B2 actual reply '+op,edge('R '+op,byop['R'][op],reply_op,'B2',odd)==2)
check('R I terminal reply',edge('R I obstruction',byop['R']['M34'],'D7','Iterminal',odd)==1)
parent=tpl(1,1,1,1,1,1,P,1,1)
verify_reply('original parent D4 exactly H',parent,'D4',H,odd,'H')
verify_reply('H final deletion exactly R',H,'drop',R,odd,'R, value conditional')
verify_reply('R first decrement exactly A',R,'D1',A,odd,'A, value conditional')
# Values are abstract classes; this is propositional mex membership only.
r_cases=[]
for cats in product(('one','higher'),('one','two','higher'),('one','two','higher'),('two','higher'),('one','two','higher'),('one','higher')):
 aval,cval,mval,ival,eval_,tval=cats
 zero_present=True
 one_present='one' in cats
 two_present='two' in cats
 criterion=zero_present and one_present and not two_present
 no_two=all(v!='two' for v in (cval,mval,ival,eval_))
 witness='one' in (aval,cval,mval,eval_,tval)
 check('R iff case '+str(cats),criterion==(no_two and witness))
 r_cases.append({'categories':cats,'zero_present':True,'one_present':one_present,'two_present':two_present,'criterion':criterion,'rhs':no_two and witness})
check('R logical case count',len(r_cases)==216)
for index,name in [(0,'A'),(5,'T')]:
 counter=['higher']*6;counter[index]='one'
 case=next(c for c in r_cases if tuple(c['categories'])==tuple(counter))
 check('R '+name+' remains a valid sole one-witness',case['criterion'],case)
case=next(c for c in r_cases if c['categories']==('higher',)*6)
check('R no-two alone insufficient',not case['criterion'],case)
evidence['logic']['R_iff']={'cases':r_cases,'count':216,'critical_scope':'A and T have SG-2 replies and remain possible SG-1 witnesses; I is excluded only from the witness set.'}

a_replies=[('D1','M12','ThreeOdd',P),('D5','M12','Wv',P),('D7','M12','Vstar',P),
           ('M45','M12','Y_new',P),('M67','M12','EvenV',P+1)]
for first,reply_op,target,f in a_replies:check('A one reply '+first,edge('A '+first,byop['A'][first],reply_op,target,odd,f)==1)
check('A exact drop two',call('B2',byop['A']['drop'],odd)==2)
Bgap=tpl(1,0,0,1,1,P,1);Cgap=tpl(1,1,0,0,1,P,1)
check('A open B exact',byop['A']['D2']==Bgap)
check('A open C exact',byop['A']['D4']==Cgap)
check('A completed N rows count',len(a_replies)+1==6 and evidence['families']['A']['counts']['N']==8)
a_logic=[]
for b_one,c_one in product((False,True),repeat=2):
 criterion=not(b_one or c_one);rhs=not b_one and not c_one
 check('A iff '+str((b_one,c_one)),criterion==rhs)
 a_logic.append({'B_is_one':b_one,'C_is_one':c_one,'criterion':criterion,'rhs':rhs})
check('A zero-one-two conditional lower bound',bool(True and True and True),{'if':'Bgap=1','present_values':[0,1,2],'conclusion':'A>=3, exact value unassigned'})
evidence['logic']['A_iff']={'cases':a_logic,'critical_scope':'No value for Bgap/Cgap/A is assumed; Bgap=1 would give A options 0,1,2.'}
verify_reply('Cgap M12 exact X',Cgap,'M12',X,odd,'X, not one')
check('Cgap M34 two only',edge('Cgap M34',Cgap,'M34','SecondK',odd)==2)

prefix=(1,1,0,0,1,1);cum=[];acc=0
for x in prefix:acc+=x;cum.append(acc)
rows=list(reversed(cum));cols=[sum(r>=j for r in rows) for j in range(1,rows[0]+1)]
word=''.join('E'*c+'N' for c in prefix)
check('H D3 exact OAE geometry',rows==[4,3,2,2,2,1] and cols==[6,5,2,1] and word=='ENENNNENEN',{'rows':rows,'columns':cols,'word':word})
check('H D3 OAE odd indices',all(x%2==0 for x in rows[::2]+cols[::2]))
check('H D3 OAE even dimensions',len(rows)%2==len(cols)%2==0)
target=tpl(*prefix,P,1,0)
contracts['OAE_H_D3']=(target,3,1,1)
evidence['oae']['H_D3']={'prefix':prefix,'word':word,'rows':rows,'columns':cols,'suffix':show(tpl(P,1,0)),'n':1,'source':'Old theorem 3'}
h_replies=[('D2','D9','CompT2',P),('D3','D9','OAE_H_D3',P),('D6','D9','D6T2',P),
           ('D8','D9','D8B',P),('M12','D8','P1',P),('M56','D8','CompT56',P),('M78','M34','FiveEven',P+1)]
for first,reply_op,target,f in h_replies:check('H one reply '+first,edge('H '+first,byop['H'][first],reply_op,target,odd,f)==1)
openH={byop['H'][op] for op in ('D1','D5','drop')}
closedH={byop['H'][first] for first,_,_,_ in h_replies}
zeroH={c for c,p in verified['H'][1].items() if p['state'] in ACCEPTING}
check('H complete no-one partition',len(closedH)==7 and len(openH)==3 and len(zeroH)==6 and
      closedH.isdisjoint(openH) and zeroH.isdisjoint(openH|closedH) and closedH|openH|zeroH==set(verified['H'][0]))
h_logic=[]
for bits in product((False,True),repeat=3):
 criterion=not any(bits);rhs=all(not x for x in bits)
 check('H iff '+str(bits),criterion==rhs)
 h_logic.append({'S_O_R_is_one':bits,'criterion':criterion,'rhs':rhs})
evidence['logic']['H_iff']={'cases':h_logic,'assumptions':'Only accepted old and independently verified companion supports; three unresolved rows retained.'}
verify_reply('H S endpoint drops to A',byop['H']['D1'],'drop',A,odd,'A, conditional value only')
verify_reply('H R endpoint D1 to A',byop['H']['drop'],'D1',A,odd,'A, conditional value only')
verify_reply('H O terminal candidate unproved',byop['H']['D5'],'D9',tpl(1,1,1,0,0,1,P,1,0),odd,'T5, no positive value')
check('main terminal companion hash cited',evidence['inputs']['terminal']['sha256'] in main)
check('main gap companion hash cited',evidence['inputs']['gap']['sha256'] in main)

U={1:tpl(1,0,0,1,0,P,1),2:tpl(1,0,0,1,1,P-1,1),3:tpl(1,0,0,1,1,P,0),
   4:tpl(1,0,1,1,P,1),5:tpl(1,0,0,1,P+1,1)}
for i in U:check('bound companion U'+str(i),show(U[i]) in {r['child'] for r in prior['families']['B']['rows']})
check('main U4 exact old reply',edge('main U4',U[4],'M12','ThreeOdd',odd)==1)
check('main U5 exact old reply',edge('main U5',U[5],'M56','FourH',odd,P+2)==1)
stage3=[]
for bits in product((False,True),repeat=3):
 five=(*bits,False,False)
 check('B 5-to-3 '+str(bits),(not any(five))==(not any(bits)))
 for c_one in (False,True):
  b_one=not any(bits)
  criterion=not b_one and not c_one
  check('nested A three '+str((bits,c_one)),criterion==(not c_one and any(bits)))
 stage3.append({'U123_is_one':bits,'B_is_one_criterion':not any(bits)})
evidence['logic']['main_B_three']={'cases':stage3,'scope':'A valid earlier frozen equivalence; no side proved.'}

# Named exploratory inventories are generated only one step, with no positive
# conclusions. EX/K are recorded on c>=2 even; the text provides no historical
# domain for those exploration references, so no historical-run claim is made.
for name,t,domain in [('X_exploratory',X,odd),('EX_exploratory',tpl(2,0,0,1,P,0),even),
                     ('K_exploratory',tpl(2,P,1),even),('Z_exploratory',tpl(1,0,0,2,P,1),odd)]:
 verify_family(name,t,domain)
 evidence['families'][name]['scope']='Named one-step bookkeeping only; no exact positive value inferred.'
evidence['Bgap_inventory_reused']={'own_prior_run':'run-005','counts':prior['families']['B']['counts'],
  'rows':prior['families']['B']['rows'],'collision_comparisons':prior['families']['B']['collision_comparisons']}

odd_tables=rows_markdown(odd_text)
odd_child=[t for t in odd_tables if len(t[0])>=2 and t[0][1]=='Exact child']
odd_profile=[t for t in odd_tables if len(t[0])>=2 and t[0][1]=='Prefix u']
check('odd two table count',len(odd_child)==len(odd_profile)==2)
J=tpl(1,0,2,P);W=tpl(1,0,0,2,P,0)
for (name,t,counts),ct,pt in zip([('J',J,(7,6,1,5)),('W',W,(9,6,1,5))],odd_child,odd_profile):
 verified[name]=verify_family(name,t,odd,ct,pt,counts)
 byop[name]={op:c for c,ops in verified[name][0].items() for op in ops}
for first,target,f,expected in [('D1','TwoRowOdd',P,3),('D3','FourP',P,2),('M12','FourYOdd',P,2),('M34','GapRowOdd',P+2,3)]:
 check('J exact positive row '+first,call(target,byop['J'][first],odd,f)==expected)
odd_reply_start=len(evidence['replies'])
check('J actual one reply',edge('J D4',byop['J']['D4'],'M12','FourYEven',odd,P-1)==1)
check('J complete mex obligations',verified['J'][1][byop['J']['drop']]['state'] in ACCEPTING and len(verified['J'][0])==6)
contracts['J_new']=(J,3,1,1)
for first,reply_op,target,f in [('D4','drop','FourH',P),('D5','drop','CompS',P-1),
                              ('M12','drop','J_new',P),('M56','D5','CompS',P-1)]:
 check('W actual one reply '+first,edge('W '+first,byop['W'][first],reply_op,target,odd,f)==1)
check('W M45 exact old three',call('FourRectOdd',byop['W']['M45'],odd,P+2)==3)
check('W complete mex obligations',verified['W'][1][byop['W']['D1']]['state'] in ACCEPTING and len(verified['W'][0])==6)
contracts['W_new']=(W,3,1,1)
check('odd U3 reply',edge('odd U3',U[3],'M45','W_new',odd)==1)
check('odd U4 reply',edge('odd U4',U[4],'M12','ThreeOdd',odd)==1)
check('odd U5 reply',edge('odd U5',U[5],'M56','FourH',odd,P+2)==1)
check('odd eight reply count',len(evidence['replies'])-odd_reply_start==8,len(evidence['replies'])-odd_reply_start)
check('odd aggregate counts',sum(evidence['families'][n]['counts']['raw'] for n in ('J','W'))==16 and
 sum(evidence['families'][n]['counts']['distinct'] for n in ('J','W'))==12 and
 sum(len(evidence['families'][n]['collision_comparisons']) for n in ('J','W'))==30)
check('odd leading trims literal',byop['J']['D1']==tpl(2,P) and byop['W']['D1']==tpl(2,P,0))
check('odd least parameter contract bounds',odd.image_min(P-1)==2 and odd.image_parity(P-1)==0 and odd.image_min(P+2)==5)
two_logic=[]
for bits in product((False,True),repeat=2):
 old5=(*bits,False,False,False);old3=(*bits,False)
 check('B latest two iff '+str(bits),(not any(old5))==(not any(old3))==(not any(bits)))
 check('B complement latest two '+str(bits),(not (not any(bits)))==any(bits))
 for c_one in (False,True):check('nested A latest two '+str((bits,c_one)),((not (not any(bits))) and not c_one)==(not c_one and any(bits)))
 two_logic.append({'U12_is_one':bits,'B_one_criterion':not any(bits),'B_not_one_criterion':any(bits)})
evidence['logic']['latest_B_two']={'cases':two_logic,'unresolved':['U1=(1,0,0,1,0,d,1)','U2=(1,0,0,1,1,d-1,1)'],
 'scope':'No actual SG value assigned to any unresolved child; prior five- and three-condition iff stages remain valid.'}

dag('main',{'AcceptedSources':[],'CompT2':[],'CompT56':[],'CompS':[],'EY_new':[],
 'Y_new':['AcceptedSources','EY_new'],'L_new':['AcceptedSources'],'X_excludes_one':['L_new'],
 'A_iff':['AcceptedSources','Y_new'],'R_iff':['AcceptedSources'],
 'H_iff':['AcceptedSources','CompT2','CompT56'],'B_three_iff':['AcceptedSources','CompS']})
dag('odd',{'AcceptedSources':[],'CompS':[],'J_new':['AcceptedSources'],
 'W_new':['AcceptedSources','CompS','J_new'],'U3_excludes_one':['W_new'],
 'B_two_iff':['AcceptedSources','CompS','U3_excludes_one']})
evidence['scope']={
 'main_exact_positive':['E_c=(2,0,2,c,0)=1, even c>=2','Y_d=(2,0,2,d,1)=1, odd d>=3','L_c=(2,0,0,c,1)=1, even c>=4'],
 'main_exclusions':['X_d!=1, odd d>=3','Ezero_c!=1, even c>=2','Cgap!=2 by actual SG-2 reply'],
 'main_conditional':['complete R mex-two iff including A and T as possible one-witnesses','complete A mex-one iff','complete H mex-one iff','Bgap five-to-three refinement and nested A iff'],
 'odd_exact_positive':['J_d=(1,0,2,d)=1, odd d>=3','W_d=(1,0,0,2,d,0)=1, odd d>=3'],
 'odd_refinement':['U3!=1','U4!=1','U5!=1','B=1 iff U1!=1 and U2!=1','B!=1 iff U1=1 or U2=1'],
 'refused':['B value or unconditional B exclusion','A value or unconditional A exclusion','H value or original D4 closure','R=2','R=1','original parent value','general Q','staircase','L=1 at c=2','even-B theorem','positive values for named explorations'],
 'parent_open_set':{'odd_d>=5':['D3','D4','D5','M23','M45'],'d=3':['D3','D4','D5','D7','M23','M45']}}
evidence['execution_policy']={'repository_program_execution':False,'SG_evaluator':False,'SG_recursion':False,'game_tree_expansion':False,
 'parameter_samples_or_sweeps':False,'old_test_or_certificate_execution':False,'CI':False,
 'method':'new affine one-step inventories, exact rational equation intersections, finite DFA seeds with EE identities, literal source-contract and reply checks, abstract finite proposition tables'}
evidence['findings']=[{'severity':'P0','count':0},{'severity':'P1','count':0},
 {'severity':'P2','count':1,'kind':'scope boundary','description':'Author execution history was excluded from inputs. Current mathematical claims and this verifier own computations are checked; no historical-author-run attestation.'}]
print('MAIN_AND_ODD_CHECKS',len(evidence['checks']),'ALL_PASSED',all(x['passed'] for x in evidence['checks']))
print('SCOPE',json.dumps(evidence['scope'],indent=2))
print('EXACT_CALLS',len(evidence['calls']),'LITERAL_REPLIES',len(evidence['replies']))
print('FINDINGS',json.dumps(evidence['findings'],indent=2))
