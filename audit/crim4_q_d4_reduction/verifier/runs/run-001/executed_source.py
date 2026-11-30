from pathlib import Path
import hashlib, subprocess
root = Path('/workspace/scratch/ed9e1de5dec9')
repo = root / 'open-math-research'
head = subprocess.check_output(['git', '-C', str(repo), 'rev-parse', 'HEAD'], text=True).strip()
print('FIXED_HEAD', head)
assert head == 'b7084d4cd0c3bdc12126109f3278a7b51a7d896c'
inputs = [
 ('terminal', root / 'q_d4_terminal_author/frozen/CRIM4_Q_D4_TERMINAL_SUPPORTS.md', '77f95920555b5e28e3b6d96ff79df5062a8610664595d820c680720df5aca7df'),
 ('gap', root / 'q_d4_gap_author/frozen/CRIM4_Q_D4_GAP_S_SUPPORT.md', 'd07d2a06fa4c053b164677d5bb51c3ca5d9579a18d6ac504b446891f5f8b063c'),
]
for label,path,expected in inputs:
 data = path.read_bytes()
 actual = hashlib.sha256(data).hexdigest()
 print('INPUT_SHA256', label, actual, 'EXPECTED', expected, 'MATCH', actual == expected)
 assert actual == expected
 print('\nMANUSCRIPT', label, '\n' + data.decode())
print('ACCEPTED_TRACKED_FILES')
print(subprocess.check_output(['git','-C',str(repo),'ls-tree','-r','--name-only',head],text=True))
