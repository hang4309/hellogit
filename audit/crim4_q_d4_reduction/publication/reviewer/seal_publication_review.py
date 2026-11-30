"""Seal this publication-only review after all recorded payloads have exited.

Metadata assembly only. Does not run any checker, git, or repository writer.
The manifest and its digest file are outside their own non-self-referential
listing; all prior actual command records are inside it.
"""
from pathlib import Path
import hashlib
import json

ROOT=Path(__file__).resolve().parent
BASE=Path('/workspace/scratch/ed9e1de5dec9')
sha=lambda b:hashlib.sha256(b).hexdigest()
records=[]
for d in sorted((ROOT/'runs').iterdir()):
    status=json.loads((d/'status.json').read_text())
    stdout=(d/'stdout.txt').read_bytes();stderr=(d/'stderr.txt').read_bytes()
    item={'run':d.name,'command':json.loads((d/'command.json').read_text()),
          'exit_code':status['exit_code'],'stdout_sha256':sha(stdout),'stderr_sha256':sha(stderr),
          'stdout_bytes':len(stdout),'stderr_bytes':len(stderr)}
    if (d/'source.py').exists():
        item['source_sha256']=sha((d/'source.py').read_bytes())
        assert item['source_sha256']==(d/'source.sha256').read_text().strip()
    records.append(item)
nested=[]
for p in sorted((ROOT/'git_reads').glob('*.status.json')):
    name=p.name.removesuffix('.status.json')
    nested.append({'group':'git_reads','run':name,'command':json.loads((p.parent/(name+'.command.json')).read_text()),
                   'exit_code':json.loads(p.read_text())['exit_code'],
                   'stdout_sha256':sha((p.parent/(name+'.stdout')).read_bytes()),
                   'stderr_sha256':sha((p.parent/(name+'.stderr')).read_bytes())})
for d in sorted((ROOT/'check_git').iterdir()):
    nested.append({'group':'check_git','run':d.name,'command':json.loads((d/'command.json').read_text()),
                   'exit_code':json.loads((d/'status.json').read_text())['exit_code'],
                   'stdout_sha256':sha((d/'stdout.bin').read_bytes()),
                   'stderr_sha256':sha((d/'stderr.txt').read_bytes())})
assert len(records)==11 and len(nested)==12
assert all(e['exit_code']==0 for e in records+nested)
assert all(e['stderr_sha256']==sha(b'') for e in records+nested)
inventory={'counting_rule':'Captured payloads and their explicitly retained nested read-only git subprocesses count once each. Recorder/seal orchestration and interactive inspection are not additional checks.',
           'captured_payload_invocations':len(records),'publication_checker_invocations':1,
           'nested_read_only_git_invocations':len(nested),'total_recorded_invocations':len(records)+len(nested),
           'failed_recorded_invocations':0,'payloads':records,'nested_git':nested}
(ROOT/'EXECUTION_INVENTORY.json').write_text(json.dumps(inventory,indent=2)+'\n')
receipts=[]
for name in ('assembly_run_001','assembly_run_002'):
    d=BASE/'q_d4_publication'/name
    files=[]
    for p in sorted(d.iterdir()):
        if p.is_file():
            b=p.read_bytes();files.append({'name':p.name,'bytes':len(b),'sha256':sha(b)})
    receipts.append({'original_directory':str(d),'run':name,
                     'declared_publication_parent':'audit/crim4_q_d4_reduction/publication/root/',
                     'files':files})
(ROOT/'ROOT_ASSEMBLY_RECEIPTS.json').write_text(json.dumps(receipts,indent=2)+'\n')
excluded={'SHA256SUMS.txt','SHA256SUMS.sha256.txt'}
files=[]
for p in sorted(ROOT.rglob('*')):
    if not p.is_file():continue
    rel=str(p.relative_to(ROOT))
    if rel in excluded or '__pycache__' in p.parts or p.suffix in ('.pyc','.pyo'):continue
    files.append((rel,sha(p.read_bytes())))
manifest=''.join(h+'  '+rel+'\n' for rel,h in files).encode()
(ROOT/'SHA256SUMS.txt').write_bytes(manifest)
mh=sha(manifest)
(ROOT/'SHA256SUMS.sha256.txt').write_text(mh+'  SHA256SUMS.txt\n')
print(json.dumps({'manifest':'SHA256SUMS.txt','manifest_sha256':mh,'bound_file_count':len(files),
                  'archive_file_count_with_manifest_and_digest':len(files)+2,
                  'report':'REPORT_PUBLICATION.md','report_sha256':sha((ROOT/'REPORT_PUBLICATION.md').read_bytes()),
                  'recorded_payloads':len(records),'nested_read_only_git':len(nested),
                  'total_recorded_invocations':len(records)+len(nested),'failed_recorded_invocations':0},indent=2))
