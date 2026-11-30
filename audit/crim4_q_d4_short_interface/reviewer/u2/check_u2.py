"""Independent U2 review of two named tables, symbolic induction and replies."""
from pathlib import Path
from fractions import Fraction
from itertools import combinations
from collections import defaultdict
import ast,hashlib,json,re,atexit
R=Path('/workspace/scratch/e844b1884790/d4_u2_review')
U1=Path('/workspace/scratch/e844b1884790/d4_u1_review')
REPO=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
ev={'checks':[],'tables':{},'collisions':{},'inputs':{},'contracts':{},'V_reasons':[],'replies':[]}
def save():(R/'EVIDENCE.json').write_text(json.dumps(ev,indent=2)+'\n')
atexit.register(save)
def ck(label,ok,actual=None):
 ev['checks'].append({'label':label,'ok':bool(ok),'actual':actual})
 if not ok:raise AssertionError((label,actual))
def frozen(label,path,h):
 b=path.read_bytes();actual=hashlib.sha256(b).hexdigest();ck('input hash '+label,actual==h,actual)
 dest=R/'frozen_inputs'/path.name;dest.parent.mkdir(exist_ok=True);dest.write_bytes(b)
 ev['inputs'][label]={'source':str(path),'snapshot':str(dest.relative_to(R)),'sha256':h,'bytes':len(b)}
 return b.decode()
t=frozen('U2',Path('/workspace/scratch/e844b1884790/d4_short_gap_author/frozen/CRIM4_Q_D4_U2_OBSTRUCTION.md'),'38e3397e8e8b4b283e7c588f7218680ccd9862cb3725b5191381f8b26f235a3f')
u1=frozen('U1',U1/'frozen_inputs/CRIM4_Q_D4_U1_OBSTRUCTION.md','a59686b57120a01968bc0b19ed0917c084d9488f071e2cd8a79e4e9bfe347a02')
odd=frozen('odd_gap',U1/'frozen_inputs/CRIM4_Q_D4_ODD_GAP_REPLIES.md','c59dc979f2eacfa1289d9c85786c37f0844f07bf2729b9bf4cb72930f754f51b')
expected={'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67','CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md':'8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1','CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e','CRIM4_Q_SIX_LEFT_D4_ODD_B.md':'98a3c8575939f8069d7ac4598a66d7e975a36c25e658864164ff520173f0e57f','crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66'}
sources={}
for name,h in expected.items():
 p=R/'accepted'/name
 if not p.exists():p.write_bytes((U1/'accepted'/name).read_bytes())
 b=p.read_bytes();ck('accepted source '+name,hashlib.sha256(b).hexdigest()==h)
 sources[name]=b.decode();ev['inputs'][name]={'accepted_commit':'b7084d4cd0c3bdc12126109f3278a7b51a7d896c','sha256':h,'snapshot':str(p.relative_to(R))}
compact=lambda s:re.sub(r'\s+','',s)
def literal(label,text,clause):ck(label,compact(clause) in compact(text),clause)
literal('game moves',sources['CRIM4_COMPOSITION_GAME.md'],'Decrease any positive increment by one, trimming leading zeros if the first increment becomes zero.')
literal('game merge',sources['CRIM4_COMPOSITION_GAME.md'],'Merge any adjacent pair of increments by replacing them with their sum.')
literal('game drop',sources['CRIM4_COMPOSITION_GAME.md'],'Delete the last increment.')
s2=sources['CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md'];four=sources['CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md']
for clause in [r'G(I_c)=G(\bar I_c)&0&3',r'G(L_c)&3&1',r'G(K_c)&1&2','for c>=1.','For positive c, both $(1,0,c)$ and $(2,c)$ have SG 3 for odd c and SG 0 for even c.']:
 literal('S2 contract',s2,clause)
for clause in ['conjugation invariance','First define P_c=(1,0,1,c) and H_c=(1,0,0,1,c).',r'G(H_c)=1\ (c\text{ odd}),\quad G(H_c)=2\ (c\text{ even}).\tag{2.2}','The actual zero-parameter positions above supply the c=1 starts.','Hooks (1,0^k,c), k>=0,c>=1, have value 3 when k+c is even and 0 when k+c is odd.']:
 literal('Four contract',four,clause)
for clause in [r'G(F_3(c))=2\ (c\text{ odd}),\qquad G(F_3(c))=1\ (c\text{ even}),\quad c\ge1.',r'G(F_4(c))=1\ (c\text{ odd}),\qquad G(F_4(c))=2\ (c\text{ even}),\quad c\ge1.']:
 literal('frozen U1 support',u1,clause)
literal('OldB shape',sources['CRIM4_Q_SIX_LEFT_D4_ODD_B.md'],'B_d=(1,1,0,1,1,d).')
literal('OldB value/domain',sources['CRIM4_Q_SIX_LEFT_D4_ODD_B.md'],r'G(B_d)=2\qquad(d\ge3\text{ odd}).')

C=lambda n:(0,n);X=(1,0);Z=C(0)
def plus(x,y):return(x[0]+y[0],x[1]+y[1])
def off(x,n):return(x[0],x[1]+n)
def sh(x):return str(x[1]) if x[0]==0 else 'c'+('+'+str(x[1]) if x[1]>0 else str(x[1]) if x[1]<0 else '')
def show(xs):return '('+','.join(map(sh,xs))+')'
def tup(*xs):return tuple(X if x=='c' else C(x) for x in xs)
def trim(xs):
 xs=list(xs)
 while xs and xs[0]==Z:xs.pop(0)
 return tuple(xs)
def legal_move(parent,op,minimum):
 if op=='drop':return parent[:-1]
 if op[0]=='D':
  i=int(op[1:])-1;x=parent[i];ck('positive requested decrement',x[0]>=0 and x[0]*minimum+x[1]>0,{'tuple':show(parent),'op':op})
  xs=list(parent);xs[i]=off(x,-1);return trim(xs) if i==0 else tuple(xs)
 i=int(op[1])-1;j=int(op[2])-1;ck('adjacent requested merge',j==i+1)
 return parent[:i]+(plus(parent[i],parent[j]),)+parent[j+1:]
def generate(parent,minimum):
 ops=[]
 for i,x in enumerate(parent):
  ck('nondecreasing coordinate',x[0]>=0)
  if x[0]*minimum+x[1]>0:ops.append('D'+str(i+1))
  else:ck('inactive coordinate is zero',x==Z)
 ops+=['M'+str(i+1)+str(i+2) for i in range(len(parent)-1)]+['drop']
 groups=defaultdict(list)
 for op in ops:groups[legal_move(parent,op,minimum)].append(op)
 return ops,dict(groups)
def coord(token):
 token=token.strip()
 if re.fullmatch(r'-?\d+',token):return C(int(token))
 m=re.fullmatch(r'[cd]([+-]\d+)?',token)
 if not m:raise ValueError(token)
 return(1,int(m.group(1) or 0))
def parse(cell):return tuple(coord(x) for x in re.findall(r'\(([^()]*)\)',cell)[-1].split(','))
tables=[];lines=t.splitlines()
for i,line in enumerate(lines):
 if line.startswith('| Operation(s) | Exact child |'):
  rows=[]
  for row in lines[i+2:]:
   if not row.startswith('|'):break
   cells=[x.strip() for x in row.strip('|').split('|')]
   rows.append((re.findall(r'D\d+|M\d+|drop',cells[0]),parse(cells[1])))
  tables.append(rows)
ck('two new full tables',len(tables)==2,len(tables))
parents={'E':tup(1,0,0,0,1,'c'),'V':tup(1,0,0,0,1,'c',1)}
domain={'E':(1,None),'V':(2,0)};groups_by={};row_by={}
def collision(x,y,minimum,parity):
 if len(x)!=len(y):return {'kind':'length','lengths':[len(x),len(y)]}
 roots=set();equations=[]
 for a,b in zip(x,y):
  q=a[0]-b[0];r=a[1]-b[1];equations.append([q,r])
  if not q and r:return {'kind':'constant contradiction','equations':equations}
  if q:roots.add(Fraction(-r,q))
 if len(roots)>1:return {'kind':'incompatible roots','roots':sorted(map(str,roots)),'equations':equations}
 if not roots:return {'kind':'identical','equations':equations}
 root=next(iter(roots));valid=root.denominator==1 and root>=minimum and (parity is None or root.numerator%2==parity)
 return {'kind':'collision' if valid else 'outside domain','root':str(root),'equations':equations}
for name,rows in zip(['E','V'],tables):
 minimum,parity=domain[name];ops,groups=generate(parents[name],minimum);claims={child:ops for ops,child in rows}
 ck('complete table '+name,len(claims)==len(rows) and claims==groups,{'actual':[[v,show(k)] for k,v in groups.items()],'printed':[[ops,show(child)] for ops,child in rows]})
 pairs=[]
 for x,y in combinations(groups,2):
  result=collision(x,y,minimum,parity);ck('all-domain collision '+name,result['kind'] not in ['identical','collision'],{'left':show(x),'right':show(y),**result});pairs.append({'left':show(x),'right':show(y),**result})
 ev['collisions'][name]=pairs;ev['tables'][name]={'raw':len(ops),'distinct':len(groups),'rows':[[v,show(k)] for k,v in groups.items()]};groups_by[name]=groups;row_by[name]=rows
ck('table counts',[(ev['tables'][n]['raw'],ev['tables'][n]['distinct'],len(ev['collisions'][n])) for n in ['E','V']]==[(9,6,15),(11,8,28)])

# Actual E(0), independently transposed and evaluated by the accepted base.
base=tuple(b for a,b in parents['E']);s=0;rows=[]
for x in base:s+=x;rows.append(s)
columns=[sum(v>=j for v in rows) for j in range(1,max(rows)+1)][::-1]
conj=[columns[0]]+[b-a for a,b in zip(columns,columns[1:])]
ck('E0 actual conjugate',rows==[1,1,1,1,2,2] and columns==[2,6] and conj==[2,4],{'base':base,'rows':rows,'columns':columns,'increments':conj})
ev['E0']={'parent':base,'rows':rows,'conjugate':conj,'value':0,'reason':'accepted (2,4), positive even S2 parameter'}
def match(shape,xs):
 if len(shape)!=len(xs):return None
 result=None
 for a,b in zip(shape,xs):
  if a=='t':result=b
  elif b!=C(a):return None
 return result
shapes={'I':[1,'t'],'K':[1,'t',1],'L':[1,'t',0],'H':[1,0,0,1,'t'],'H3':[1,0,0,0,'t'],'H4':[1,0,0,0,0,'t'],'E':[1,0,0,0,1,'t'],'F3':[1,0,0,0,'t',1],'F4':[1,0,0,0,0,'t',1]}
values={'I':{1:0,0:3},'K':{1:1,0:2},'L':{1:3,0:1},'H':{1:1,0:2},'E':{1:2,0:0},'F3':{1:2,0:1},'F4':{1:1,0:2}}
def value(name,child,parity,minimum,induction=False):
 x=match(shapes[name],child);ck('contract tuple '+name,x is not None,show(child));a,b=x;low=a*minimum+b
 ck('contract domain '+name,a in [0,1] and low>=(0 if name=='E' else 1),{'parameter':sh(x),'minimum':low})
 if induction and name=='E':ck('E induction strictly decreases',a==1 and b==-1,x)
 p=(a*parity+b)%2
 v=(3 if (int(name[-1])+p)%2==0 else 0) if name.startswith('H') and name!='H' else values[name][p]
 return v,{'contract':name,'parameter':sh(x),'minimum':low,'parity':p,'value':v}
steps=[]
for parity,minimum in [(1,1),(0,2)]:
 derived=[value(n,child,parity,minimum,True) for n,(_,child) in zip(['I','H4','E','H','H3','H3'],row_by['E'])]
 vs=[v for v,_ in derived];m=next(i for i in range(5) if i not in set(vs))
 ck('E symbolic mex',m==values['E'][parity],{'parity':parity,'minimum':minimum,'values':vs,'mex':m})
 steps.append({'domain':'odd c>=1' if parity else 'even c>=2','option_values':vs,'mex':m,'contracts':[r for _,r in derived]})
ev['E_induction']=steps

Vchildren={op:ch for ch,ops in groups_by['V'].items() for op in ops}
direct={'D1':'K','D5':'F4','M56':'F3','M67':'E','drop':'E'}
for op,name in direct.items():
 v,r=value(name,Vchildren[op],0,2);ck('V direct exclusion '+op,v!=1,r)
 ev['V_reasons'].append({'op':op,'child':show(Vchildren[op]),'reason':'exact value','value':v,'contract':r})
for op,reply,targetname in [('D6','D1','K'),('D7','D1','L'),('M12','D4','F3')]:
 ch=Vchildren[op];target=legal_move(ch,reply,2);v,r=value(targetname,target,0,2)
 ck('V reply target value one '+op,v==1,{'target':show(target),'contract':r})
 ev['replies'].append({'parent_row':op,'source':show(ch),'reply':reply,'target':show(target),'value':v,'contract':r})
 ev['V_reasons'].append({'op':op,'child':show(ch),'reason':'legal reply to value one','target':show(target)})
ck('V complete zero plus no-one',len(ev['V_reasons'])==len(groups_by['V']) and any(r.get('value')==0 for r in ev['V_reasons']))

# Supplementary V DFA identity table, rebuilt from exact tuples and literal data.
data={}
for node in ast.parse(sources['crim4_family_automaton_check.py']).body:
 if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name):
  key=node.targets[0].id
  if key in ['TRANSITIONS','ACCEPTING']:
   val=node.value
   if isinstance(val,ast.Call):
    ck('literal accepting set',key=='ACCEPTING' and isinstance(val.func,ast.Name) and val.func.id=='frozenset' and len(val.args)==1 and not val.keywords);val=val.args[0]
   data[key]=ast.literal_eval(val)
T=data['TRANSITIONS'];ACC=set(data['ACCEPTING']);ck('DFA literal shape',len(T)==17 and ACC=={0,1,2,4,10,14,16})
def delta(q,w):
 for x in w:q=T[q][0 if x=='E' else 1]
 return q
def profile(child,minimum):
 indexes=[i for i,(a,b) in enumerate(child) if a];ck('one affine variable',len(indexes)==1)
 i=indexes[0];a,b=child[i];ck('unit affine variable',a==1)
 pre=''.join('E'*b+'N' for a,b in child[:i]);tail='N'+''.join('E'*b+'N' for a,b in child[i+1:]);q=delta(0,pre);r=delta(q,'E'*(minimum+b))
 return {'prefix':pre,'q':q,'seed_exponent':minimum+b,'r':r,'EE_r':delta(r,'EE'),'tail':tail,'final':delta(r,tail)}
profile_rows=[]
start=next(i for i,l in enumerate(lines) if l.startswith('| Row | Prefix u |'))
for line in lines[start+2:]:
 if not line.startswith('|'):break
 cells=[x.strip().strip('`') for x in line.strip('|').split('|')]
 ops=re.findall(r'D\d+|M\d+|drop',cells[0]);actual=profile(Vchildren[ops[0]],2)
 expected_p={'prefix':cells[1],'q':int(cells[2]),'seed_exponent':int(cells[3]),'r':int(cells[4]),'EE_r':int(cells[4]),'tail':cells[5],'final':int(cells[6])}
 ck('V complete printed DFA identity '+cells[0],actual==expected_p,actual)
 ck('V DFA zero partition '+cells[0],(actual['final'] in ACC)==(ops[0]=='drop'),actual)
 profile_rows.append({'ops':ops,**actual})
ck('all V DFA rows',len(profile_rows)==8);ev['V_profiles']=profile_rows

# U2 only uses its one named D4 edge and the already established V theorem.
u2=tup(1,0,0,1,1,'c',1);u2=u2[:5]+(off(u2[5],-1),)+u2[6:]
target=legal_move(u2,'D4',3);v_shift=parents['V'][:5]+(off(parents['V'][5],-1),)+parents['V'][6:]
ck('U2 D4 exact target',target==v_shift,show(target));ck('U2 target domain',3-1>=2 and (1-1)%2==0)
ev['U2_edge']={'source':show(u2),'operation':'D4','target':show(target),'domain':'odd d>=3, hence even c=d-1>=2','conclusion':'U2!=1'}
literal('accepted two-condition Bgap',odd,r'G(B_d)=1\quad\Longleftrightarrow\quad G(1,0,0,1,0,d,1)\ne1\quad\text{and}\quad G(1,0,0,1,1,d-1,1)\ne1.')
literal('U1 obstruction domain',u1,r'G(U_1(d))\ne1\qquad(d\ge3\text{ odd}).')
ev['Bgap_logic']={'U1_equals_one':False,'U2_equals_one':False,'old_rhs':(not False) and (not False),'conclusion':'Bgap=1'}
ck('Bgap inference direction',(not False) and (not False))

# A needs three witnesses, not a full game-value computation.
A=tup(1,1,0,1,1,'c',1)
zero=legal_move(A,'M23',3);one=legal_move(A,'D2',3);two=legal_move(A,'drop',3)
ck('A zero child',zero==tup(1,1,1,1,'c',1),show(zero))
ck('A one child',one==tup(1,0,0,1,1,'c',1),show(one))
ck('A two child',two==tup(1,1,0,1,1,'c'),show(two))
p=profile(zero,3);ck('A zero exact DFA',p=={'prefix':'ENENENEN','q':10,'seed_exponent':3,'r':4,'EE_r':4,'tail':'NEN','final':2},p)
ck('A zero accepting',p['final'] in ACC)
ev['A_witnesses']=[{'op':'M23','child':show(zero),'value':0,'profile':p},{'op':'D2','child':show(one),'value':1,'source':'Bgap proved from both exclusions'},{'op':'drop','child':show(two),'value':2,'source':'accepted OldB odd d>=3'}]
ev['dependency_order']=['accepted sources -> E','accepted sources + E + frozen U1 F3/F4 -> V','V -> U2 exclusion','frozen U1 exclusion + U2 exclusion + frozen odd-gap iff -> Bgap=1','accepted DFA/OldB + Bgap -> A>=3']
ev['scope']={'new_full_tables':['E','V'],'raw_operations':20,'distinct_rows':14,'pair_obligations':43,'E_base':0,'E_values':'odd 2/even 0 for c>=0','V_domain':'even c>=2','V_exact_value':1,'U2_value':'not 1 only','Bgap_value':1,'A_value':'at least 3, not exact','D4_closed':False,'author_history_inspected':False,'old_program_executed':False,'SG_evaluation':False,'parameter_sweep':False}
print(json.dumps({'scope':ev['scope'],'E0':ev['E0'],'E_induction':ev['E_induction'],'V_reasons':ev['V_reasons'],'V_replies':ev['replies'],'U2_edge':ev['U2_edge'],'Bgap_logic':ev['Bgap_logic'],'A_witnesses':ev['A_witnesses'],'failed_checks':[x for x in ev['checks'] if not x['ok']]},indent=2))
print('INDEPENDENT_U2_REVIEW_CHECKER_COMPLETED')
