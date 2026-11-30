"""Independent named one-step and symbolic parity review; no game evaluator.

This source generates moves once for four affine families, solves coordinate
equalities, transposes four fixed bases, and proves the eight parity induction
steps from accepted values. DFA work is a finite state orbit proof, not a scan
of parameter values. No project executable or author source is imported.
"""
from pathlib import Path
from fractions import Fraction
from collections import defaultdict
from itertools import combinations, product
import ast, hashlib, json, re, atexit

ROOT=Path('/workspace/scratch/e844b1884790/d4_u1_review')
EV={'checks':[],'tables':{},'collisions':{},'bases':{},'parity_steps':{},'profiles':{},'contracts':{},'dependency_edges':[]}
def save(): (ROOT/'EVIDENCE.json').write_text(json.dumps(EV,indent=2)+'\n')
atexit.register(save)
def check(name,condition,observed=None):
 EV['checks'].append({'name':name,'passed':bool(condition),'observed':observed})
 if not condition: raise AssertionError((name,observed))
def sha(b): return hashlib.sha256(b).hexdigest()
bindings=json.loads((ROOT/'INPUT_BINDINGS.json').read_text())
for group in ['inputs','accepted_sources']:
 for key,r in bindings[group].items():
  data=(ROOT/r['snapshot']).read_bytes(); check('sealed input '+key,sha(data)==r['sha256'],sha(data))
text=(ROOT/'frozen_inputs/CRIM4_Q_D4_U1_OBSTRUCTION.md').read_text()
odd=(ROOT/'frozen_inputs/CRIM4_Q_D4_ODD_GAP_REPLIES.md').read_text()
sources={n:(ROOT/'accepted'/n).read_text() for n in bindings['accepted_sources']}
compact=lambda s:re.sub(r'\s+','',s)
def contract(name,source,clauses):
 for clause in clauses: check('source contract '+name,compact(clause) in compact(sources[source]),clause)
 EV['contracts'][name]={'source':source,'sha256':bindings['accepted_sources'][source]['sha256'],'literal_clauses':clauses}
contract('game','CRIM4_COMPOSITION_GAME.md',[
 'Decrease any positive increment by one, trimming leading zeros if the first increment becomes zero.',
 'Merge any adjacent pair of increments by replacing them with their sum.',
 'Delete the last increment.',
 'If t>1, a newly created zero increment remains in the sequence',
 'The partition is reconstructed from the cumulative sums'])
contract('rectangle','CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md',[
 'A two-row rectangle $(c,0)$ has value 2 for odd c and 0 for even c',
 'At c=1 the latter option is empty.'])
contract('two_increment','CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md',[
 r'Set $I_c=(1,c)$, $\bar I_c=(c,1)$, $L_c=(1,c,0)$ and $K_c=(1,c,1)$, for c>=1.',
 r'G(I_c)=G(\bar I_c)&0&3'])
contract('two_row_and_S2_bases','CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md',[
 'For positive c, both $(1,0,c)$ and $(2,c)$ have SG 3 for odd c and SG 0 for even c.',
 r'G(R^*_c)=1\ (c\text{ odd}),\qquad G(R^*_c)=2\ (c\text{ even}),\quad c\ge1.'])
contract('hook','CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',[
 'Hooks (1,0^k,c), k>=0,c>=1, have value 3 when k+c is even and 0 when k+c is odd.'])
contract('R2','CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',[
 'Set B_c=(1,0,0,c,0).',
 r'G(B_c)=3\ (c\text{ odd}),\qquad G(B_c)=1\ (c\text{ even}).\tag{2.3}',
 'B_0=(1,0,0,0,0) is an odd column of value 1.'])
contract('conjugation_F2','CRIM4_Q_TERMINAL_TWO_SUPPORT.md',[
 'Conjugation preserves G.',
 'Define, for positive c,',
 r'V_c=(1,0,0,c,1).',
 r'G(V_c)=1\ (c\text{ odd}),\quad G(V_c)=2\ (c\text{ even}).',
 'The actual base V1 is conjugate to $(1,1,3)$'])

# An affine coordinate is (coefficient, constant), with exact integer data.
C=lambda n:(0,n)
X=(1,0); Z=C(0)
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def off(a,k): return (a[0],a[1]+k)
def affstr(t):
 a,b=t
 return str(b) if not a else ('c'+('+'+str(b) if b>0 else str(b) if b<0 else ''))
def show(xs): return '('+','.join(map(affstr,xs))+')'
def lift(xs): return tuple(X if x=='c' else C(x) for x in xs)
def normalized(xs):
 xs=list(xs)
 while xs and xs[0]==Z: xs.pop(0)
 return tuple(xs)
def positive(t,minimum):
 a,b=t
 check('coordinate nondecreasing',a>=0,t)
 return a*minimum+b>0
def one_step(parent,minimum=2):
 moves=[]
 for i,t in enumerate(parent):
  if positive(t,minimum):
   child=list(parent);child[i]=off(t,-1)
   moves.append(('D'+str(i+1),normalized(child) if i==0 else tuple(child)))
  else: check('omitted decrement is identically zero',t==Z,affstr(t))
 for i in range(len(parent)-1):
  moves.append(('M'+str(i+1)+str(i+2),parent[:i]+(add(parent[i],parent[i+1]),)+parent[i+2:]))
 moves.append(('drop',parent[:-1]))
 groups=defaultdict(list)
 for op,child in moves: groups[child].append(op)
 return moves,dict(groups)
def parse_coord(x):
 x=x.strip()
 if re.fullmatch(r'-?\d+',x): return C(int(x))
 m=re.fullmatch(r'c([+-]\d+)?',x)
 if not m: raise ValueError(x)
 return (1,int(m.group(1) or 0))
def parse_tuple(cell):
 matches=re.findall(r'\(([^()]*)\)',cell)
 return tuple(parse_coord(x) for x in matches[-1].split(','))
lines=text.splitlines(); manuscript_tables=[]
for i,line in enumerate(lines):
 if line=='| Operation(s) | Exact child |':
  rows=[]
  for row in lines[i+2:]:
   if not row.startswith('|'):break
   opcell,childcell=[x.strip() for x in row.strip('|').split('|')]
   rows.append((re.findall(r'D\d+|M\d+|drop',opcell),parse_tuple(childcell)))
  manuscript_tables.append(rows)
check('four complete printed option tables',len(manuscript_tables)==4,len(manuscript_tables))

families={'R3':(3,0),'R4':(4,0),'F3':(3,1),'F4':(4,1)}
parents={name:lift([1]+[0]*k+['c',last]) for name,(k,last) in families.items()}
ordered=list(families)
rank={n:i+1 for i,n in enumerate(ordered)}
formulas={'R2':{0:1,1:3},'F2':{0:2,1:1},'R3':{0:2,1:0},'R4':{0:1,1:3},'F3':{0:1,1:2},'F4':{0:2,1:1}}
raw_counts={};groups_by={};rows_by={}
def collision(left,right):
 if len(left)!=len(right):return {'kind':'different_length','lengths':[len(left),len(right)]}
 equations=[];roots=set()
 for x,y in zip(left,right):
  a=x[0]-y[0];b=x[1]-y[1];equations.append([a,b])
  if a==0 and b!=0:return {'kind':'constant_contradiction','equations':equations}
  if a!=0: roots.add(Fraction(-b,a))
 if len(roots)>1:return {'kind':'incompatible_roots','equations':equations,'roots':sorted(map(str,roots))}
 if not roots:return {'kind':'identical','equations':equations}
 root=next(iter(roots))
 return {'kind':'legal_collision' if root.denominator==1 and root>=2 else 'outside_domain','root':str(root),'equations':equations,'domain':'integer c>=2'}
for name,printed in zip(ordered,manuscript_tables):
 moves,groups=one_step(parents[name]); raw_counts[name]=len(moves);groups_by[name]=groups;rows_by[name]=printed
 claims={child:ops for ops,child in printed}
 check('distinct printed rows '+name,len(claims)==len(printed),len(claims))
 check('complete table and duplicate groups '+name,claims==groups,{'actual':[[ops,show(ch)] for ch,ops in groups.items()],'printed':[[ops,show(ch)] for ops,ch in printed]})
 pairs=[]
 for left,right in combinations(groups,2):
  result=collision(left,right);check('all-domain distinct '+name,result['kind'] not in ['identical','legal_collision'],{'left':show(left),'right':show(right),'result':result})
  pairs.append({'left':show(left),'right':show(right),**result})
 EV['collisions'][name]=pairs
 EV['tables'][name]={'parent':show(parents[name]),'raw_operations':len(moves),'distinct_children':len(groups),'rows':[{'ops':ops,'child':show(ch)} for ch,ops in groups.items()]}
check('raw table totals',list(raw_counts.values())==[8,9,9,10],raw_counts)
check('distinct table totals',[len(groups_by[n]) for n in ordered]==[4,4,6,6])
check('pair totals',[len(EV['collisions'][n]) for n in ordered]==[6,6,15,15])

# Independently transpose the four actual c=1 partitions, using cumulative rows.
def cumulative(xs):
 rows=[];s=0
 for x in xs:s+=x;rows.append(s)
 return rows
def conjugate(xs):
 rows=cumulative(xs)
 top_columns=[sum(length>=j for length in rows) for j in range(1,max(rows)+1)]
 bottom=top_columns[::-1]
 increments=[bottom[0]]+[b-a for a,b in zip(bottom,bottom[1:])]
 return tuple(increments),rows,bottom
base_claims={}
start=lines.index('| New base | Exact conjugate | Accepted value |')
for row in lines[start+2:]:
 if not row.startswith('|'):break
 cells=[x.strip() for x in row.strip('|').split('|')]
 name=re.match(r'([RF][34])',cells[0]).group(1)
 base_claims[name]=(parse_tuple(cells[1]),int(cells[2]))
for name,(k,last) in families.items():
 actual=tuple(a+b for a,b in parents[name]);conj,rows,conjrows=conjugate(actual)
 expected_conj=(2,k+1) if last==0 else (1,1,k+1)
 value=(3 if (k+1)%2 else 0) if last==0 else (1 if (k+1)%2 else 2)
 check('literal base transpose '+name,conj==expected_conj,{'parent':actual,'rows':rows,'conjugate_rows':conjrows,'conjugate':conj})
 check('base actual rows '+name,rows==[1]*(k+1)+[2,2+last],rows)
 check('printed base '+name,base_claims[name]==(tuple(C(x) for x in conj),value),base_claims[name])
 check('proposed formula base '+name,formulas[name][1]==value,value)
 EV['bases'][name]={'c':1,'parent':actual,'rows':rows,'conjugate':conj,'conjugate_rows':conjrows,'accepted_parameter':k+1,'value':value,'source_contract':'two_row_and_S2_bases'}

def match(shape,child):
 if len(shape)!=len(child):return None
 parameter=None
 for x,y in zip(shape,child):
  if x=='t': parameter=y
  elif y!=C(x):return None
 return parameter
shapes={'rectangle':[ 't',0],'two_increment':['t',1],
 'R2':[1,0,0,'t',0],'F2':[1,0,0,'t',1],
 'H3':[1,0,0,0,'t'],'H4':[1,0,0,0,0,'t']}
shapes.update({name:[1]+[0]*k+['t',last] for name,(k,last) in families.items()})
def derive_value(child,parity,current):
 candidates=[(name,t) for name,shape in shapes.items() if (t:=match(shape,child)) is not None]
 check('unique contract for child '+current,len(candidates)==1,{'child':show(child),'candidates':candidates})
 name,t=candidates[0];a,b=t
 check('unit affine contract parameter',a==1,t)
 minimum=2 if parity==0 else 3
 check('positive contract parameter',minimum+b>=1,{'contract':name,'minimum':minimum+b})
 p=(parity+b)%2
 if name in rank:
  allowed=rank[name]<rank[current] or (name==current and b==-1)
  check('well-founded induction edge '+current,allowed,{'to':name,'offset':b,'current_rank':rank[current],'target_rank':rank[name]})
  EV['dependency_edges'].append({'from':current,'to':name,'offset':b,'parity':parity,'kind':'strict c decrease' if name==current else 'earlier theorem'})
  value=formulas[name][p]
 elif name=='rectangle':value=2 if p else 0
 elif name=='two_increment':value=0 if p else 3
 elif name.startswith('H'):value=3 if (int(name[1:])+p)%2==0 else 0
 else:value=formulas[name][p]
 return value,{'contract':name,'parameter':affstr(t),'minimum_parameter':minimum+b,'parity_parameter':p,'value':value}
def finite_mex(values):
 # Only an explicitly supplied option-value set, never game positions.
 s=set(values);candidate=0
 while candidate in s:candidate+=1
 return candidate
for name in ordered:
 steps=[]
 for parity in (0,1):
  derived=[derive_value(ch,parity,name) for _,ch in rows_by[name]]
  values=[x[0] for x in derived];value=finite_mex(values)
  check('symbolic parity mex '+name,value==formulas[name][parity],{'parity':parity,'option_values':values,'mex':value,'claimed':formulas[name][parity]})
  steps.append({'domain':'even c>=2' if parity==0 else 'odd c>=3','option_values':values,'mex':value,'contracts':[x[1] for x in derived]})
 EV['parity_steps'][name]=steps

# Literal DFA data only. The automaton corroborates zero/nonzero classes.
data={}
for node in ast.parse(sources['crim4_family_automaton_check.py']).body:
 if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name):
  key=node.targets[0].id
  if key in ['TRANSITIONS','ACCEPTING']:
   value=node.value
   if isinstance(value,ast.Call):
    check('only literal accepting-set constructor',key=='ACCEPTING' and isinstance(value.func,ast.Name) and value.func.id=='frozenset' and len(value.args)==1 and not value.keywords)
    value=value.args[0]
   data[key]=ast.literal_eval(value)
T=data['TRANSITIONS'];ACCEPT=set(data['ACCEPTING'])
check('DFA shape',len(T)==17 and all(len(row)==2 for row in T))
check('DFA accepting set',ACCEPT=={0,1,2,4,10,14,16},sorted(ACCEPT))
def delta(q,word):
 for letter in word:q=T[q][0 if letter=='E' else 1]
 return q
def profile(xs,minimum):
 variable=[i for i,x in enumerate(xs) if x[0]]
 check('single variable in profile',len(variable)==1,show(xs))
 i=variable[0];a,b=xs[i];check('unit variable in profile',a==1)
 prefix=''.join('E'*x[1]+'N' for x in xs[:i])
 tail='N'+''.join('E'*x[1]+'N' for x in xs[i+1:])
 q=delta(0,prefix);r=delta(q,'E'*(minimum+b))
 orbit=[];seen={};state=r
 while state not in seen:
  seen[state]=len(orbit);orbit.append(state);state=delta(state,'EE')
  check('finite 17-state orbit',len(orbit)<=17)
 return {'prefix':prefix,'q':q,'minimum':minimum,'exponent':minimum+b,'r':r,'EE_r':delta(r,'EE'),'EE_fixed':delta(r,'EE')==r,'tail':tail,'orbit':orbit,'cycle_start':seen[state],'tail_states':[delta(s,tail) for s in orbit]}
for name in ordered:
 profiles=[]
 for parity in (0,1):
  m=2 if parity==0 else 1
  p=profile(parents[name],m)
  check('DFA parent parity corroboration '+name,all((s in ACCEPT)==(formulas[name][parity]==0) for s in p['tail_states']),p)
  profiles.append({'kind':'parent','parity':parity,**p})
  for ops,child in rows_by[name]:
   m=2 if parity==0 else 3;p=profile(child,m);v,_=derive_value(child,parity,name)
   check('DFA child parity corroboration '+name,all((s in ACCEPT)==(v==0) for s in p['tail_states']),{'ops':ops,'value':v,**p})
   profiles.append({'kind':'child','ops':ops,'parity':parity,**p})
 EV['profiles'][name]=profiles

# The single requested U1 edge; no U1/U2 game-tree expansion.
u1=lift([1,0,0,1,0,'c',1]);child=list(u1)
check('U1 D4 positive',positive(child[3],3),affstr(child[3]))
child[3]=off(child[3],-1);child=tuple(child)
check('U1 D4 exact F4 target',child==parents['F4'],show(child))
check('U1 D4 retains first one and four zeros',child[0]==C(1) and child[1:5]==(Z,Z,Z,Z),show(child))
check('U1 target odd value one',formulas['F4'][1]==1)
EV['U1_edge']={'parent':show(u1),'operation':'D4','target':show(child),'domain':'odd d>=3','target_value':1,'conclusion':'G(U1)!=1; no other exact U1 value asserted'}

old_clause=r'G(B_d)=1\quad\Longleftrightarrow\quad G(1,0,0,1,0,d,1)\ne1\quad\text{and}\quad G(1,0,0,1,1,d-1,1)\ne1.'
check('old frozen two-condition clause',compact(old_clause) in compact(odd))
new_clause=r'G(B^{gap}_d)=1\quad\Longleftrightarrow\quad G(U_2(d))\ne1.'
check('new single-condition clause',compact(new_clause) in compact(text))
truth=[]
for b_is_one,u2_is_one in product([False,True],repeat=2):
 old_relation=b_is_one==((not False) and (not u2_is_one))
 new_relation=b_is_one==(not u2_is_one)
 opposite_relation=(not b_is_one)==u2_is_one
 check('Bgap logical direction',old_relation==new_relation==opposite_relation)
 truth.append({'B_is_one':b_is_one,'U2_is_one':u2_is_one,'satisfies_old':old_relation,'satisfies_new':new_relation,'satisfies_needed_opposite':opposite_relation})
EV['Bgap_truth_table']=truth

# Only the specifically disclosed seed defect is checked from the draft.
u2_predecessor=lift([1,0,0,1,1,'c',1]);u2_predecessor=u2_predecessor[:5]+(off(u2_predecessor[5],-1),)+u2_predecessor[6:]
seed=profile(u2_predecessor,2)
check('disclosed U2 predecessor EE defect',seed['r']==6 and seed['EE_r']==11 and not seed['EE_fixed'],seed)
EV['unpromoted_U2_seed']=seed
EV['scope']={'mathematical_tables':ordered,'raw_operations':sum(raw_counts.values()),'distinct_rows':sum(len(groups_by[n]) for n in ordered),'pair_obligations':sum(len(x) for x in EV['collisions'].values()),'base_positions':4,'parity_induction_steps':8,'U1_reply_edges':1,'U1_exact_value_assigned':False,'U2_value_assigned':False,'Bgap_value_assigned':False,'D4_closed':False,'author_history_checked':False,'old_program_executed':False,'SG_evaluator_used':False,'parameter_sweep_used':False}
print(json.dumps({'scope':EV['scope'],'bases':EV['bases'],'parity_steps':EV['parity_steps'],'U1_edge':EV['U1_edge'],'unpromoted_U2_seed':seed,'failed_checks':[r for r in EV['checks'] if not r['passed']]},indent=2))
print('INDEPENDENT_U1_REVIEW_CHECKER_COMPLETED')
