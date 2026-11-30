from pathlib import Path
import ast, hashlib, subprocess
repo=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
head='b7084d4cd0c3bdc12126109f3278a7b51a7d896c'
def source(name):
 data=subprocess.check_output(['git','-C',str(repo),'show',head+':research/'+name])
 print('SOURCE_SHA256',name,hashlib.sha256(data).hexdigest())
 return data.decode()
text=source('crim4_family_automaton_check.py')
print('DFA_SOURCE_HEADER\n', '\n'.join(text.splitlines()[:42]))
for node in ast.parse(text).body:
 target = node.target.id if isinstance(node,ast.AnnAssign) and isinstance(node.target,ast.Name) else None
 if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name): target=node.targets[0].id
 if target in ['TRANSITIONS','ACCEPTING']:
  value=node.value
  if isinstance(value,ast.Call):
   assert target=='ACCEPTING' and isinstance(value.func,ast.Name) and value.func.id=='frozenset' and len(value.args)==1 and not value.keywords
   value=value.args[0]
  print('LITERAL_AST_DATA',target,ast.literal_eval(value))
text=source('CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md')
for header,nextheader in [('## 1.','## 2.'),('## 2.','## 3.')]:
 start=text.index(header); end=text.index(nextheader,start); print(text[start:end])
text=source('CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md')
part2=text.split('## Part II.')[1].split('## Part III.')[0]
print('PART_II_SECTION_2\n',part2.split('### 2.')[1].split('### 3.')[0])
part3=text.split('## Part III.')[1].split('## Part IV.')[0]
print('PART_III_INPUTS\n',part3.split('### 1.')[0])
print('SOURCE_CONTRACT_READ_COMPLETE')
