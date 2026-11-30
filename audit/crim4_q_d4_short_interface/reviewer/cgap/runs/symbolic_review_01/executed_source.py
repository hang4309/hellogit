"""Independent Cgap mathematical review. Named affine one-step objects only."""
from pathlib import Path
from fractions import Fraction
from collections import defaultdict
from itertools import combinations
import ast,atexit,hashlib,json,re
R=Path('/workspace/scratch/e844b1884790/d4_cgap_review')
ev={'checks':[],'inputs':{},'tables':{},'collisions':{},'bases':{},'profiles':{},'replies':[],'logic':{}}
def save():(R/'EVIDENCE.json').write_text(json.dumps(ev,indent=2)+'\n')
atexit.register(save)
def ck(label,ok,actual=None):
 ev['checks'].append({'label':label,'ok':bool(ok),'actual':actual})
 if not ok:raise AssertionError((label,actual))
def frozen(label,path,h):
 data=path.read_bytes();actual=hashlib.sha256(data).hexdigest();ck('input '+label,actual==h,actual)
 dest=R/'frozen_inputs'/path.name;dest.parent.mkdir(exist_ok=True);dest.write_bytes(data)
 ev['inputs'][label]={'path':str(path),'snapshot':str(dest.relative_to(R)),'sha256':actual,'bytes':len(data)}
 return data.decode()
t=frozen('Cgap',Path('/workspace/scratch/e844b1884790/d4_cgap_author/frozen/CRIM4_Q_D4_CGAP_OBSTRUCTION.md'),'f7ee7c65095195ca590778a2ed261a905d88962b12e76773b95aeecfca0b99b2')
u1=frozen('U1',Path('/workspace/scratch/e844b1884790/d4_u1_review/frozen_inputs/CRIM4_Q_D4_U1_OBSTRUCTION.md'),'a59686b57120a01968bc0b19ed0917c084d9488f071e2cd8a79e4e9bfe347a02')
main_frozen=frozen('main_frozen',Path('/workspace/scratch/ed9e1de5dec9/open-math-research/audit/crim4_q_d4_reduction/frozen/CRIM4_Q_ORIGINAL_D4_REDUCTION.md'),'c0890f4f98208aaee82b2afd04bd9435401bd747928b0ea0aa153c17d5e7ed75')
sources={}
for rec in json.loads((R/'ACCEPTED_SOURCE_READS.json').read_text()):
 name=rec['command'][-1].split(':research/')[1];data=(R/'accepted'/name).read_bytes();h=hashlib.sha256(data).hexdigest()
 ck('accepted source '+name,rec['exit_code']==0 and h==rec['expected_sha256']==rec['actual_sha256'],h)
 ck('source binding in manuscript '+name,h in t,h)
 sources[name]=data.decode();ev['inputs'][name]={'fixed_git_object':rec['command'][-1],'sha256':h}
main=sources['CRIM4_Q_ORIGINAL_D4_REDUCTION.md']
ck('published main frozen-body identity',main[main.index('**Fixed accepted input:**'):]==main_frozen[main_frozen.index('**Fixed accepted input:**'):])
compact=lambda s:re.sub(r'\s+','',s)
def literal(label,content,clause):ck(label,compact(clause) in compact(content),clause)
game=sources['CRIM4_COMPOSITION_GAME.md'];s2=sources['CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md'];four=sources['CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md']
for clause in ['Decrease any positive increment by one, trimming leading zeros if the first increment becomes zero.','Merge any adjacent pair of increments by replacing them with their sum.','Delete the last increment.']:
 literal('accepted game contract',game,clause)
for clause in [r'G(I_c)=G(\bar I_c)&0&3',r'G(L_c)&3&1',r'G(K_c)&1&2','for c>=1.']:
 literal('S2 exact contract',s2,clause)
for clause in ['conjugation invariance','Hooks (1,0^k,c), k>=0,c>=1, have value 3 when k+c is even and 0 when k+c is odd.','Set M_c=(2,0,0,c) and N_c=(1,1,0,c), c>=1.','G(M_c)=3 for odd c and 0 for even c.','Let A_c=C meld (c)=(1,1,0,0,c).','G(C meld (c))=1 for odd c, and 2 for positive even c.','G(C meld (e,0))=2 for odd e>=3.']:
 literal('Four exact contract',four,clause)
three=sources['CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md']
for clause in [r'E_c=(1,1,1,c,1)\qquad(c\ge1).',r'1,&c\text{ odd},']:
 literal('Three contract',three,clause)
second=sources['CRIM4_Q_SECOND_ZERO_LAST_REPLY.md']
for clause in ['K_d=(1,1,0,1,d,1).',r'G(K_d)=2,\qquad G(B_d)\ne2\quad(d\ge3\text{ odd}).']:
 literal('MergeTwo contract',second,clause)
oldb=sources['CRIM4_Q_SIX_LEFT_D4_ODD_B.md']
for clause in ['B_d=(1,1,0,1,1,d).',r'G(B_d)=2\qquad(d\ge3\text{ odd}).']:
 literal('OldB contract',oldb,clause)
for clause in [r'L_c=(2,0,0,c,1),\quad c\ge4\text{ even}', 'We prove G(L_c)=1','No claim at c=2 is made here.']:
 literal('EvenL domain',main,clause)
for clause in [r'G(R_4(c))=3\ (c\text{ odd}),\qquad G(R_4(c))=1\ (c\text{ even}),\quad c\ge1.',r'G(F_3(c))=2\ (c\text{ odd}),\qquad G(F_3(c))=1\ (c\text{ even}),\quad c\ge1.']:
 literal('frozen U1 support',u1,clause)

C=lambda n:(0,n);X=(1,0);Z=C(0)
def plus(x,y):return(x[0]+y[0],x[1]+y[1])
def off(x,n):return(x[0],x[1]+n)
def coordstr(x):return str(x[1]) if x[0]==0 else 'd'+('+'+str(x[1]) if x[1]>0 else str(x[1]) if x[1]<0 else '')
def show(xs):return '('+','.join(map(coordstr,xs))+')'
def tup(*xs):return tuple(X if x=='d' else C(x) for x in xs)
def trim(xs):
 xs=list(xs)
 while xs and xs[0]==Z:xs.pop(0)
 return tuple(xs)
def move(parent,op,minimum=3):
 if op=='drop':return parent[:-1]
 if op.startswith('D'):
  i=int(op[1:])-1;x=parent[i];ck('positive decrement '+op,x[0]>=0 and x[0]*minimum+x[1]>0,show(parent))
  ys=list(parent);ys[i]=off(x,-1);return trim(ys) if i==0 else tuple(ys)
 i=int(op[1])-1;j=int(op[2])-1;ck('adjacent merge',j==i+1)
 return parent[:i]+(plus(parent[i],parent[j]),)+parent[j+1:]
def generate(parent):
 ops=[]
 for i,x in enumerate(parent):
  ck('nondecreasing coordinate',x[0]>=0)
  if x[0]*3+x[1]>0:ops.append('D'+str(i+1))
  else:ck('inactive coordinate identically zero',x==Z)
 ops+=['M'+str(i+1)+str(i+2) for i in range(len(parent)-1)]+['drop']
 groups=defaultdict(list)
 for op in ops:groups[move(parent,op)].append(op)
 return ops,dict(groups)
def parse_coord(x):
 x=x.strip()
 if re.fullmatch(r'-?\d+',x):return C(int(x))
 m=re.fullmatch(r'd([+-]\d+)?',x)
 if not m:raise ValueError(x)
 return(1,int(m.group(1) or 0))
def parse_tuple(x):return tuple(parse_coord(s) for s in re.findall(r'\(([^()]*)\)',x)[-1].split(','))
parents={'J':tup(2,0,0,0,'d'),'L':tup(1,1,0,0,0,'d'),'K':tup(2,0,0,0,'d',0),'N':tup(1,1,0,0,0,'d',0),'C':tup(1,1,0,0,1,'d',1)}
lines=t.splitlines();printed=[]
for i,line in enumerate(lines):
 if line.startswith('| Operation(s) | Exact child | State |'):
  rows=[]
  for line in lines[i+2:]:
   if not line.startswith('|'):break
   cells=[s.strip() for s in line.strip('|').split('|')]
   rows.append((re.findall(r'D\d+|M\d+|drop',cells[0]),parse_tuple(cells[1]),int(cells[2])))
  printed.append(rows)
ck('five printed tables',len(printed)==5,len(printed))
by={};groups_by={};state_claims={}
def collision(x,y):
 if len(x)!=len(y):return {'kind':'length difference','lengths':[len(x),len(y)]}
 roots=set();eq=[]
 for a,b in zip(x,y):
  q=a[0]-b[0];r=a[1]-b[1];eq.append([q,r])
  if q==0 and r!=0:return {'kind':'constant contradiction','equations':eq}
  if q:roots.add(Fraction(-r,q))
 if len(roots)>1:return {'kind':'incompatible roots','roots':sorted(map(str,roots)),'equations':eq}
 if not roots:return {'kind':'identical','equations':eq}
 root=next(iter(roots));valid=root.denominator==1 and root>=3 and root.numerator%2==1
 return {'kind':'collision' if valid else 'outside odd d>=3','root':str(root),'equations':eq}
for name,rows in zip(parents,printed):
 ops,groups=generate(parents[name]);claims={child:labels for labels,child,state in rows}
 ck('complete table '+name,len(claims)==len(rows) and claims==groups,{'actual':[[labels,show(child)] for child,labels in groups.items()],'printed':[[labels,show(child)] for labels,child,state in rows]})
 groups_by[name]=groups;by[name]={op:child for child,labels in groups.items() for op in labels};state_claims[name]={child:state for labels,child,state in rows}
 pairs=[]
 for x,y in combinations(groups,2):
  result=collision(x,y);ck('full affine distinctness '+name,result['kind'] not in ['identical','collision'],{'left':show(x),'right':show(y),**result});pairs.append({'left':show(x),'right':show(y),**result})
 ev['tables'][name]={'parent':show(parents[name]),'raw':len(ops),'distinct':len(groups),'rows':[[labels,show(child)] for child,labels in groups.items()]};ev['collisions'][name]=pairs
ck('all counts',[(ev['tables'][n]['raw'],ev['tables'][n]['distinct'],len(ev['collisions'][n])) for n in parents]==[(7,4,6),(9,6,15),(8,4,6),(10,6,15),(12,10,45)])

# Independently transpose the three induction bases and the fixed L drop.
def transpose(xs):
 rows=[];s=0
 for x in xs:s+=x;rows.append(s)
 cols=[sum(x>=j for x in rows) for j in range(1,max(rows)+1)][::-1]
 conj=[cols[0]]+[b-a for a,b in zip(cols,cols[1:])]
 return rows,cols,tuple(conj)
def word(xs):return ''.join('E'*x+'N' for x in xs)
base_specs={'J':((2,0,0,0,1),(1,4,0),1,'S2 L4'),'L':((1,1,0,0,0,1),(1,4,1),2,'S2 K4'),'L_drop':((1,1,0,0,0),(4,1),3,'S2 bar-I4'),'C':((1,1,0,0,1,1,1),(1,1,1,3,1),1,'Three t=3')}
for name,(xs,expected,value,source) in base_specs.items():
 rows,cols,conj=transpose(xs);w=word(xs);wc=word(conj);dual=w[::-1].translate(str.maketrans('EN','NE'))
 ck('actual base conjugate '+name,conj==expected,{'parent':xs,'rows':rows,'conjugate_rows':cols,'increments':conj})
 ck('literal conjugate word '+name,dual==wc,{'original':w,'conjugate':wc,'reversed_exchanged':dual})
 ev['bases'][name]={'parent':xs,'rows':rows,'conjugate':conj,'conjugate_rows':cols,'word':w,'conjugate_word':wc,'value':value,'source':source}

# P/N is derived from literal accepted data. No old procedure is imported.
data={}
for node in ast.parse(sources['crim4_family_automaton_check.py']).body:
 if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name):
  name=node.targets[0].id
  if name in ['TRANSITIONS','ACCEPTING']:
   val=node.value
   if isinstance(val,ast.Call):
    ck('literal accepting constructor',name=='ACCEPTING' and isinstance(val.func,ast.Name) and val.func.id=='frozenset' and len(val.args)==1 and not val.keywords);val=val.args[0]
   data[name]=ast.literal_eval(val)
T=data['TRANSITIONS'];ACC=set(data['ACCEPTING']);ck('DFA literal shape',len(T)==17 and all(len(x)==2 for x in T) and ACC=={0,1,2,4,10,14,16})
def delta(q,w):
 for s in w:q=T[q][0 if s=='E' else 1]
 return q
def profile(child):
 indexes=[i for i,(a,b) in enumerate(child) if a]
 if not indexes:
  w=''.join('E'*b+'N' for a,b in child);return {'fixed_word':w,'final':delta(0,w)}
 ck('exactly one variable',len(indexes)==1,show(child));i=indexes[0];a,b=child[i];ck('unit affine variable',a==1)
 pre=''.join('E'*b+'N' for a,b in child[:i]);tail='N'+''.join('E'*b+'N' for a,b in child[i+1:]);q=delta(0,pre);r=delta(q,'E'*(3+b))
 return {'prefix':pre,'q':q,'seed':3+b,'r':r,'EE_r':delta(r,'EE'),'tail':tail,'final':delta(r,tail)}
profiles={}
for name,groups in groups_by.items():
 ev['profiles'][name]=[]
 for child,labels in groups.items():
  p=profile(child);ck('table exact DFA state '+name,p['final']==state_claims[name][child],{'row':labels,**p})
  if 'r' in p:ck('whole-domain EE identity '+name,p['EE_r']==p['r'],{'row':labels,**p})
  profiles[child]=p;ev['profiles'][name].append({'labels':labels,'child':show(child),**p})
start=next(i for i,line in enumerate(lines) if line.startswith('| Row(s) | u |'))
aliases={('J','zero merges'):'M12',('L','zero merges'):'M23',('K','zero merges'):'M12',('N','zero merges'):'M23',('C','zero merges'):'M23',('K','last'):'drop',('N','last'):'drop'}
profile_count=0
for line in lines[start+2:]:
 if not line.startswith('|'):break
 cells=[s.strip() for s in line.strip('|').split('|')];refs=[s.strip() for s in cells[0].split(';')]
 expected_p={'prefix':cells[1],'q':int(cells[2]),'seed':int(cells[3]),'r':int(cells[4]),'EE_r':int(cells[4]),'tail':cells[5],'final':int(cells[6])}
 children=[]
 for ref in refs:
  name,label=ref.split(' ',1);op=aliases.get((name,label),label);child=by[name][op];children.append(child)
  ck('printed shared DFA profile '+ref,profiles[child]==expected_p,profiles[child])
 ck('shared references same literal tuple',all(c==children[0] for c in children));profile_count+=1
ck('25 printed variable identities',profile_count==25,profile_count)
ck('J fixed drop identity',profiles[by['J']['drop']]=={'fixed_word':'EENNNN','final':2})
ck('L fixed drop identity',profiles[by['L']['drop']]=={'fixed_word':'ENENNNN','final':13})

# Explicit contracts and well-founded proof dependencies, never SG evaluation.
specs={
 'Hook3':([1,0,0,0,'p'],1,1,3),'Hook4':([1,0,0,0,0,'p'],1,1,0),
 'Mrow':([2,0,0,'p'],1,1,3),'Crow':([1,1,0,0,'p'],1,1,1),
 'Crect':([1,1,0,0,'p',0],3,1,2),'OldK':([1,'p',1],1,1,1),
 'MergeTwo':([1,1,0,1,'p',1],3,1,2),'OldB':([1,1,0,1,1,'p'],3,1,2),
 'EvenL':([2,0,0,'p',1],4,0,1),'F3even':([1,0,0,0,'p',1],2,0,1),
 'R4odd':([1,0,0,0,0,'p',0],1,1,3),'R4even':([1,0,0,0,0,'p',0],1,0,1),
 'J':([2,0,0,0,'p'],1,1,1),'L':([1,1,0,0,0,'p'],1,1,2),
 'K':([2,0,0,0,'p',0],3,1,2),'N':([1,1,0,0,0,'p',0],3,1,1),
 'C':([1,1,0,0,1,'p',1],1,1,1)}
approved=set();why={n:{} for n in parents}
def match(shape,child):
 if len(shape)!=len(child):return None
 parameter=None
 for a,b in zip(shape,child):
  if a=='p':parameter=b
  elif b!=C(a):return None
 return parameter
def use(contract,child,current):
 shape,lower,parity,val=specs[contract];p=match(shape,child)
 ck('contract literal shape '+contract,p is not None,show(child));a,b=p
 ck('contract exact domain '+contract,a==1 and 3*a+b>=lower and (a+b)%2==parity,{'parameter':coordstr(p),'minimum':3*a+b,'required':lower,'parity':(a+b)%2})
 if contract in parents:
  if contract==current:
   ck('induction decreases odd rank',a==1 and b==-2 and contract in ev['bases'],{'family':current,'parameter':coordstr(p)})
  else:ck('support already proved '+contract,contract in approved,sorted(approved))
 return val,{'contract':contract,'parameter':coordstr(p),'minimum':3*a+b,'value':val}
def exact(name,op,contract):
 child=by[name][op];value,rec=use(contract,child,name);why[name][child]={'kind':'exact','value':value,**rec}
def zero(name,op):
 child=by[name][op];p=profiles[child];ck('P is exact zero',p['final'] in ACC,p);why[name][child]={'kind':'exact','value':0,'profile':p}
def reply(name,op,reply_op,contract,forbidden):
 child=by[name][op];target=move(child,reply_op);v,rec=use(contract,target,name);ck('reply excludes needed value',v==forbidden,rec)
 why[name][child]={'kind':'reply','excludes':forbidden,'target':show(target),'operation':reply_op,'contract':rec}
 ev['replies'].append({'table':name,'row':op,'source':show(child),'reply':reply_op,'target':show(target),'target_value':v,'contract':rec})
def finish(name,value):
 ck('all rows justified '+name,set(why[name])==set(groups_by[name]),{'covered':list(map(show,why[name])),'actual':list(map(show,groups_by[name]))})
 exact_values={r['value'] for r in why[name].values() if r['kind']=='exact'}
 ck('mex all smaller values '+name,set(range(value))<=exact_values,sorted(exact_values))
 ck('mex excludes target '+name,all((r['value']!=value if r['kind']=='exact' else r['excludes']==value) for r in why[name].values()))
 ev['logic'][name]={'value':value,'exact_option_values':sorted(exact_values),'rows':[{'child':show(ch),**r} for ch,r in why[name].items()]};approved.add(name)
exact('J','D1','Hook3');reply('J','D5','D5','J',1);exact('J','M12','Mrow');zero('J','drop');finish('J',1)
exact('L','D1','Hook3');exact('L','D2','Hook4');reply('L','D6','D6','L',2);exact('L','M12','J');exact('L','M23','Crow')
ck('L fixed drop tuple',by['L']['drop']==tup(*base_specs['L_drop'][0]));why['L'][by['L']['drop']]={'kind':'exact','value':3,'source':'actual conjugation to (4,1)'};finish('L',2)
for op in ['D1','D5','M12']:zero('K',op)
exact('K','drop','J');finish('K',2)
zero('N','D1');exact('N','D2','R4odd');reply('N','D6','D2','R4even',1);exact('N','M12','K');exact('N','M23','Crect');exact('N','drop','L');finish('N',1)
C0=tup(1,1,0,0,1,'d',0);target=move(C0,'D5');v,rec=use('N',target,'C')
ck('C0 exact exclusion edge',target==parents['N'] and v==1,show(target));ev['C0_edge']={'source':show(C0),'reply':'D5','target':show(target),'target_value':v,'conclusion':'C0!=1 only'}
zero('C','D1');reply('C','D2','D1','OldK',1);reply('C','D5','D7','N',1);reply('C','D6','D6','C',1);reply('C','D7','D5','N',1);reply('C','M12','M45','EvenL',1);exact('C','M23','MergeTwo');reply('C','M56','D2','F3even',1);reply('C','M67','M56','Crow',1);zero('C','drop');finish('C',1)

# A lower bound uses only three actual moves, with its zero profile rebuilt here.
A=tup(1,1,0,1,1,'d',1);Azero=move(A,'D6');Aone=move(A,'D4');Atwo=move(A,'drop')
p=profile(Azero);ck('A D6 exact zero profile',p['EE_r']==p['r'] and p['final']==14 and p['final'] in ACC,p)
v1,r1=use('C',Aone,'A');v2,r2=use('OldB',Atwo,'A');ck('A exact one/two witnesses',v1==1 and v2==2)
ev['A_lower_bound']={'witnesses':[{'op':'D6','target':show(Azero),'value':0,'profile':p},{'op':'D4','target':show(Aone),'value':v1,'contract':r1},{'op':'drop','target':show(Atwo),'value':v2,'contract':r2}],'conclusion':'A>=3, no exact value'}
ev['scope']={'tables':['J','L','K','N','C'],'raw_operations':46,'distinct_rows':30,'pair_obligations':87,'fixed_conjugations':4,'shared_variable_profile_identities':25,'fixed_DFA_rows':2,'two_step_inductions':['J','L','C'],'C_value':1,'C_domain':'odd d>=3, explicit d=1 base used only for induction','C0_value':'not one only','A_value':'at least three','uses_U2':False,'D4_closed':False,'old_program_executed':False,'SG_evaluator':False,'parameter_sweep':False,'author_history_inspected':False}
print(json.dumps({'scope':ev['scope'],'bases':ev['bases'],'table_counts':{n:{k:v for k,v in r.items() if k in ['raw','distinct']} for n,r in ev['tables'].items()},'conclusions':{n:r['value'] for n,r in ev['logic'].items()},'C0_edge':ev['C0_edge'],'A_lower_bound':ev['A_lower_bound'],'failed':[c for c in ev['checks'] if not c['ok']]},indent=2))
print('INDEPENDENT_CGAP_REVIEW_CHECKER_COMPLETED')
