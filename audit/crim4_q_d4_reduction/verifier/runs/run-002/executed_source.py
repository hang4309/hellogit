from pathlib import Path
import ast, hashlib, json, re, subprocess
base = Path('/workspace/scratch/ed9e1de5dec9')
repo = base / 'open-math-research'
head = 'b7084d4cd0c3bdc12126109f3278a7b51a7d896c'
gap = (base / 'q_d4_gap_author/frozen/CRIM4_Q_D4_GAP_S_SUPPORT.md').read_bytes()
assert hashlib.sha256(gap).hexdigest() == 'd07d2a06fa4c053b164677d5bb51c3ca5d9579a18d6ac504b446891f5f8b063c'
print('GAP_REMAINDER\n',gap.decode().split('### B_odd profiles')[1])
paths = ['CRIM4_COMPOSITION_GAME.md','CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md',
         'CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md','CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',
         'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md','crim4_family_automaton_check.py']
sources = {}
for name in paths:
 data = subprocess.check_output(['git','-C',str(repo),'show',head+':research/'+name])
 sources[name]=data.decode()
 print('SOURCE_SHA256',name,hashlib.sha256(data).hexdigest(),'BYTES',len(data))
 if name == 'crim4_family_automaton_check.py':
  tree=ast.parse(data)
  for node in tree.body:
   target = node.target.id if isinstance(node,ast.AnnAssign) and isinstance(node.target,ast.Name) else None
   if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name): target=node.targets[0].id
   if target in ['TRANSITIONS','ACCEPTING']:
    print('LITERAL_AST',target,ast.literal_eval(node.value))
 elif name == 'CRIM4_COMPOSITION_GAME.md': print(data.decode())
 elif name == 'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':
  text=data.decode(); start=text.find('## 3.'); end=text.find('\n## 4.',start); print(text[start:end])
 elif name == 'CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md':
  text=data.decode(); start=text.find('## 1.'); end=text.find('\n## 2.',start); print(text[start:end])
 elif name == 'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md':
  text=data.decode(); start=text.find('## 2.'); end=text.find('\n## 3.',start); print(text[start:end])
 elif name == 'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':
  text=data.decode(); print(text)
print('SOURCE_READ_COMPLETE')
