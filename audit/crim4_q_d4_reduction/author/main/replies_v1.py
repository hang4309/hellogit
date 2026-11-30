import hashlib,json,pathlib,subprocess,datetime
P=pathlib.Path('/workspace/scratch/ed9e1de5dec9/q_d4_author')
ROOT=pathlib.Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
HEAD='b7084d4cd0c3bdc12126109f3278a7b51a7d896c'
# New check: individually specified replies only. No new move tables, DFA run, SG evaluation or game trees.
def t(s):
 a=[]
 for z in s.split(','):
  if z.startswith('d'):a.append((1,int(z[1:] or 0)))
  else:a.append((0,int(z)))
 return tuple(a)
def canon(x):
 x=list(x)
 while x and x[0]==(0,0):x.pop(0)
 return tuple(x)
def move(x,op):
 x=list(x)
 if op=='drop':return canon(x[:-1])
 if op[0]=='D':
  i=int(op[1:])-1; assert 3*x[i][0]+x[i][1]>0
  x[i]=(x[i][0],x[i][1]-1);return canon(x)
 i,j=int(op[1])-1,int(op[2])-1;assert j==i+1
 return canon(x[:i]+[(x[i][0]+x[j][0],x[i][1]+x[j][1])]+x[j+1:])
replies=[
 ('R_D1','1,1,0,1,1,d,1','drop','1,1,0,1,1,d'),
 ('R_drop','1,1,1,0,1,1,d','D1','1,1,0,1,1,d'),
 ('Y_D3','2,0,1,d,1','D5','2,0,1,d,0'),
 ('Y_D4','2,0,2,d-1,1','D5','2,0,2,d-1,0'),
 ('Y_drop','2,0,2,d','M12','2,2,d'),
 ('X_to_L','2,0,0,1,d,1','M45','2,0,0,d+1,1'),
 ('L_D5','2,0,0,d+1,0','D1','1,0,0,d+1,0'),
 ('L_M','2,0,d+1,1','D1','1,0,d+1,1'),
 ('A_D1','1,0,1,1,d,1','M12','1,1,1,d,1'),
 ('A_D5','1,1,0,1,0,d,1','M12','2,0,1,0,d,1'),
 ('A_D7','1,1,0,1,1,d,0','M12','2,0,1,1,d,0'),
 ('A_M45','1,1,0,2,d,1','M12','2,0,2,d,1'),
 ('A_M67','1,1,0,1,1,d+1','M12','2,0,1,1,d+1'),
 ('Cgap_X','1,1,0,0,1,d,1','M12','2,0,0,1,d,1'),
 ('Cgap_old2','1,1,0,0,1,d,1','M34','1,1,0,1,d,1'),
 ('H_D1','1,1,0,1,1,d,1,1','drop','1,1,0,1,1,d,1'),
 ('H_D2','1,0,1,0,1,1,d,1,1','D9','1,0,1,0,1,1,d,1,0'),
 ('H_D3','1,1,0,0,1,1,d,1,1','D9','1,1,0,0,1,1,d,1,0'),
 ('H_D5_candidate','1,1,1,0,0,1,d,1,1','D9','1,1,1,0,0,1,d,1,0'),
 ('H_D6','1,1,1,0,1,0,d,1,1','D9','1,1,1,0,1,0,d,1,0'),
 ('H_D8','1,1,1,0,1,1,d,0,1','D9','1,1,1,0,1,1,d,0,0'),
 ('H_M12','2,1,0,1,1,d,1,1','D8','2,1,0,1,1,d,1,0'),
 ('H_M56','1,1,1,0,2,d,1,1','D8','1,1,1,0,2,d,1,0'),
 ('H_M78','1,1,1,0,1,1,d+1,1','M34','1,1,1,1,1,d+1,1'),
 ('H_drop','1,1,1,0,1,1,d,1','D1','1,1,0,1,1,d,1'),
 ('Bgap_U4','1,0,1,1,d,1','M12','1,1,1,d,1'),
 ('Bgap_U5','1,0,0,1,d+1,1','M56','1,0,0,1,d+2')
]
for name,x,op,y in replies:
 observed=move(t(x),op);assert observed==t(y),(name,observed,t(y))
 print(name,x,op,y)
inc=(1,1,0,0,1,1);cum=[];s=0
for a in inc:s+=a;cum.append(s)
rows=tuple(reversed(cum));cols=tuple(sum(x>=j for x in rows) for j in range(1,rows[0]+1))
assert rows==(4,3,2,2,2,1) and cols==(6,5,2,1)
assert all(x%2==0 for x in rows[::2]+cols[::2])
print('OAE',inc,rows,cols)
files=['CRIM4_COMPOSITION_GAME.md','crim4_family_automaton_check.py','CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md','CRIM4_Q_SIX_LEFT_D4_ODD_B.md','CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md','CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md','CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md','CRIM4_Q_TERMINAL_TWO_SUPPORT.md','CRIM4_Q_SECOND_ZERO_LAST_REPLY.md','CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md','CRIM4_Q_SIX_LEFT_V2_ZERO_REPLY_OBSTRUCTION.md','CRIM4_Q_SIX_LEFT_EVEN_ROW.md','CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md','CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md','CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md','CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md','CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md','CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md']
src=[]
for name in files:
 rel='research/'+name
 fixed=subprocess.check_output(['git','show',HEAD+':'+rel],cwd=ROOT)
 assert (ROOT/rel).read_bytes()==fixed
 src.append({'path':rel,'sha256':hashlib.sha256(fixed).hexdigest(),'bytes':len(fixed)})
print('accepted source identities',len(src))
record={'time_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'fixed_head':HEAD,'replies':replies,'oae_prefix':inc,'rows':rows,'columns':cols,'sources':src}
(P/'replies_v1.json').write_text(json.dumps(record,indent=2)+'\n')
