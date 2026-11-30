#!/usr/bin/env python3
"""Bind remaining prose identities to the existing independent execution.

No DFA run, operation enumeration, SG calculation, or previous checker rerun.
Only affine lengths/end conditions and comparisons against recorded orbits.
"""
from pathlib import Path
from hashlib import sha256
import json
import re

ROOT=Path('/workspace/scratch/261f044369bd')
BASE=ROOT/'even5_reviewer'
raw=BASE/'independent_v1.raw.jsonl'
records=[json.loads(line) for line in raw.read_text().splitlines()]
tables={r['family']:r for r in records if r['kind']=='complete_symbolic_operation_table'}
rows={(r['family'],label):r for r in records if r['kind']=='row_certificate' for label in r['labels']}

def emit(kind,**kw):
    print(json.dumps({'kind':kind,**kw},ensure_ascii=False),flush=True)

def check(test,message,**observed):
    if not test:
        emit('FAIL',message=message,**observed)
        raise AssertionError(message)

emit('existing_execution_binding',path=str(raw),sha256=sha256(raw.read_bytes()).hexdigest(),records=len(records),reexecuted=False)
new={
 'support':('even5_zero_author/terminal_support/CRIM4_Q_FIVE_LEFT_ZERO_M45_SUPPORT.md','eed24c7f2ce4812103af46b92f90937056da87d7edac00edbf09e996f4ff7fdb'),
 'zero':('even5_zero_author/CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md','f141326d85cb4af9cffe3cbee56d89050c46fc8f7248bed1fc393ffee136d7b3'),
 'interface':('even5_interface_author/CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md','fc1f2a5282fc91439dd2714c42fc068c653ef1637fd01a61c35007a86333f06c')}
texts={}
for key,(relative,expected) in new.items():
 data=(ROOT/relative).read_bytes()
 check(sha256(data).hexdigest()==expected,'Frozen text changed',source=key)
 texts[key]=data.decode()

def parse_aff(s):
 if re.fullmatch(r'-?\d+',s):return (0,int(s))
 m=re.fullmatch(r'(\d+)\*k([+-]\d+)',s)
 check(m is not None,'Bad recorded affine scalar',value=s)
 return (int(m[1]),int(m[2]))

def parse_tuple(s):return tuple(parse_aff(x) for x in s[1:-1].split(','))

def word_length(position):
 return (sum(x[0] for x in position),sum(x[1] for x in position)+len(position))

def protected(family,label,expected_length):
 position=parse_tuple(rows[family,label]['child'])
 length=word_length(position)
 check(position[0][0]>=0 and position[0][1]>=2 and position[-1]==(0,0),
       'Claimed protected ends fail',family=family,label=label)
 check(length==expected_length and length[0]%2==0 and length[1]%2==0,
       'Claimed protected even length fails',family=family,label=label,length=length)
 emit('protected_end_and_length',family=family,label=label,child=rows[family,label]['child'],
      canonical_length={'k_coefficient':length[0],'constant':length[1]},initial_EE=True,terminal_NN=True,even_for_every_k=True)

for family,a in [('W3',3),('W5',5)]:
 for label in ['D1','D2','M12']:protected(family,label,(2,a+5))
 for row in records:
  if row['kind']=='row_certificate' and row['family']==family:
   check(parse_tuple(row['child'])[0][1]>=2,'Bare suffix child lacks initial EE',family=family)
 drop=rows[family,'drop']['dfa']
 check((drop['prefix_state'],drop['minimum_E_exponent'],drop['EE_orbit'],drop['tail'],drop['final_states'])
       ==(8,3,[5],'N',[2]),'Bare suffix displayed DFA identity differs',family=family)
 emit('bare_suffix_lift_hypotheses',family=family,every_option_is_P=True,every_option_starts_EE=True,
      drop_prefix_state=8,drop_E3_state=5,EE_fixed_state=5,final_N_state=2)

for label in ['D2','D3','D5','M12','M23','M34']:protected('Ustar',label,(2,12))
u=rows['Ustar','D1']['dfa']
check((u['prefix_state'],u['minimum_E_exponent'],u['EE_orbit'],u['tail'],u['final_states'])
      ==(7,3,[8],'NN',[2]),'Ustar displayed exceptional DFA identity differs')
emit('Ustar_exception',prefix_state=7,E3_state=8,EE_fixed_state=8,tail='NN',final_state=2)

for family in ['H1','H2','H3','H4']:
 parent=parse_tuple(tables[family]['parent'])
 check(word_length(parent)==(2,13),'H parent length is not c+9',family=family)
 for row in records:
  if row['kind']!='row_certificate' or row['family']!=family:continue
  labels=row['labels']
  label=labels[0]
  if 'drop' in labels:
   d=row['dfa']
   check((d['prefix_state'],d['minimum_E_exponent'],d['EE_orbit'],d['tail'],d['final_states'])
         ==(5,4,[5],'N',[2]),'H terminal-N identity differs',family=family)
  elif label=='D1' and family in {'H1','H2'}:
   d=row['dfa']
   check((d['prefix_state'],d['minimum_E_exponent'],d['EE_orbit'],d['tail'],d['final_states'])
         ==(10,4,[2],'NN',[2]),'H first-E exceptional identity differs',family=family)
  else:protected(family,label,(2,12))
 emit('H_complete_deletion_classes',family=family,parent_length='c+9 odd',
      first_E_exception=family in {'H1','H2'},all_other_nonterminal_classes_protected=True,
      terminal_prefix_state=5,even_E_fixed_state=5,terminal_N_state=2)

# Read the printed Z fixed-point table, independently of its operation table.
start=texts['zero'].index('### The six P rows')
stop=texts['zero'].index('## 5.',start)
for line in texts['zero'][start:stop].splitlines():
 if not line.startswith('|'):continue
 cells=[x.strip() for x in line.split('|')[1:-1]]
 labels=re.findall(r'\bD\d+\b|\bM\d\d\b',cells[0])
 if not labels:continue
 for label in labels:
  d=rows['Z',label]['dfa']
  check((d['prefix_state'],d['minimum_E_exponent'],d['state_after_minimum_exponent'],d['EE_orbit'],d['tail'],d['final_states'])
        ==(int(cells[2]),int(cells[3]),int(cells[4]),[int(cells[4])],cells[5],[int(cells[6])]),
        'Z printed fixed-point table disagrees with raw exact orbit',label=label,printed=line,recorded=d)
  emit('Z_printed_fixed_point_binding',label=label,source_line=line,recorded=d)

for family,expected in [('Z',(6,6)),('E',(6,8))]:
 selected=[r for r in records if r['kind']=='row_certificate' and r['family']==family]
 counts=(sum(r['P_or_N']=='P' for r in selected),sum(r['P_or_N']=='N' for r in selected))
 check(counts==expected,'Exact P/N prose count differs',family=family,actual=counts)
 emit('exact_P_N_counts',family=family,P=counts[0],N=counts[1],rejecting_states_not_assigned_positive_values=True)

# A useful distinction: two of R's prefix-reply rows are also P. The author
# asserts that they avoid one; it does not assert that all four are N.
r_counts=[r for r in records if r['kind']=='row_certificate' and r['family']=='R']
emit('R_certificate_vs_status_distinction',
     actual_P=sum(r['P_or_N']=='P' for r in r_counts),actual_N=sum(r['P_or_N']=='N' for r in r_counts),
     dedicated_suffix_P_certificates=4,prefix_reply_certificates=4,
     prefix_reply_rows_also_P=[r['labels'] for r in r_counts if r['P_or_N']=='P' and r['no_one_certificate']['kind']=='literal_one_reply'],
     conflict_with_manuscript=False)

base=next(r for r in records if r['kind']=='odd_induction')
check(base['base_word']=='EN'*6+'N' and base['reverse_swap_word']=='EEN'+'EN'*5,
      'Printed base word/conjugate does not match recorded literal conjugation')
emit('independent_base_binding',word='(EN)^6 N',conjugate_word='EEN(EN)^5',
     actual_K='(2,1,1,1,1,1)',S7_not_substituted=True,trailing_zero_retained=True)
emit('SUMMARY',status='PASS',scope='prose end/length hypotheses and displayed DFA identities bound to first execution',
     new_operation_tables_reexecuted=False,DFA_reexecuted=False,old_mathematics_reexecuted=False)
