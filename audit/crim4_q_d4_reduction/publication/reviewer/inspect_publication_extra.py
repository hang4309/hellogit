"""Read-only publication views; never import or execute archive code."""
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent
REPO=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
AUDIT=REPO/'audit/crim4_q_d4_reduction'
core=json.loads((ROOT/'publication_core_manifest.json').read_text())
for rel in core['modified_existing']:
    text=(REPO/rel).read_text()
    if rel=='HANDOFF.md':
        block=text.split('## 以下完整保留原有总交接（历史快照）',1)[0]
    elif rel.endswith('PROOF_PLAN.md'):
        block=text.split('### Current Q checkpoint:',1)[1]
    elif rel.endswith('FAMILY_SYMBOLIC_REDUCTION.md'):
        block=text[:text.index('## 1. Single-spike')]+text[text.index('## 28. Original D4:'):text.index('## 29. Research hygiene')]
    else:
        block=text[:text.index('## 1.')]
    print('CURRENT_ADDITION',rel,block,sep='\n')
for part in ('author','author/m45_exploration','source_audit','verifier','verifier_seal_receipt'):
    base=AUDIT/part
    if not base.exists():
        continue
    for path in sorted(base.rglob('*')):
        if not path.is_file():
            continue
        name=path.name
        if (name in ('run.json','status.json','EXECUTION_INDEX.json','EXECUTION_INVENTORY.json')
                or name.endswith('.exit') or name.endswith('.run.json')):
            print('EXECUTION_RECORD',str(path.relative_to(AUDIT)),path.read_text(),sep='\n')
for run in ('assembly_run_001','assembly_run_002'):
    base=Path('/workspace/scratch/ed9e1de5dec9/q_d4_publication')/run
    for name in ('command.json','status.json','stdout.txt','stderr.txt'):
        path=base/name
        if path.exists():
            print('ROOT_ASSEMBLY',run,name,path.read_text(),sep='\n')
    source=(base/'executed_source.py').read_text()
    print('ROOT_ASSEMBLY_SOURCE_HEAD',run,'\n'.join(source.splitlines()[:100]),sep='\n')
print('AUTHOR_MAIN_ARTIFACT_NAMES')
print('\n'.join(str(p.relative_to(AUDIT)) for p in sorted((AUDIT/'author/main').rglob('*')) if p.is_file()))
print('ROOT_POSTCORE_ARTIFACT_NAMES')
base=AUDIT/'publication'
if base.exists():
    print('\n'.join(str(p.relative_to(AUDIT)) for p in sorted(base.rglob('*')) if p.is_file()))
