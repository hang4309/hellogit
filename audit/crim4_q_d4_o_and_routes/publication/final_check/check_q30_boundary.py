"""Narrow administrative byte-gate correction; no full-package or math rerun."""
from pathlib import Path
import hashlib
import json
import re

ROOT=Path('/workspace/scratch/e844b1884790/q30_publication_verify')
REPO=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
MANIFEST=REPO/'audit/crim4_q_d4_o_and_routes/PUBLICATION_INPUT_SHA256SUMS.txt'
EXPECTED='4d8b6be09981d0fc5731bd3fea3e2a25a7d3c0fc1b26cac63e6df4762b104084'
def sha(b): return hashlib.sha256(b).hexdigest()

manifest=MANIFEST.read_bytes()
assert sha(manifest)==EXPECTED
entries={line[66:]:line[:64] for line in manifest.decode().splitlines()}
prior=json.loads((ROOT/'run_01/checks/checks.json').read_text())
failed=[row for row in prior['checks'] if not row['ok']]
assert len(prior['checks'])==6872 and len(failed)==1 and failed[0]['check']=='new Q30 exact frozen integration bytes'
assert any(row['check']=='all manifest-bound bytes remained frozen during review' and row['ok'] for row in prior['checks'])
assert json.loads((ROOT/'run_01/execution.json').read_text())['exit']==1
original=(ROOT/'run_01/executed_source.py').read_bytes()
revised=(ROOT/'validate_publication.py').read_bytes()
old=b"    v.check('new Q30 exact frozen integration bytes',ns[30]==frozen,frozen_sha256=sha(frozen),current_sha256=sha(ns[30]),occurrences=current.count(frozen))"
new=b"    v.check('new Q30 exact frozen integration bytes',ns[30]==frozen+b'\\n\\n',frozen_sha256=sha(frozen),current_sha256=sha(ns[30]),occurrences=current.count(frozen),explicit_section_separator='two LF bytes')"
assert original.count(old)==1 and revised==original.replace(old,new)
qrel='research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'
frel='audit/crim4_q_d4_o_and_routes/integration/frozen/Q30.md'
q=(REPO/qrel).read_bytes(); frozen=(REPO/frel).read_bytes()
assert sha(q)==entries[qrel] and sha(frozen)==entries[frel]
a=re.search(rb'(?m)^## 30\. ',q).start()
b=re.search(rb'(?m)^## 31\. ',q).start()
section=q[a:b]
assert q.count(frozen)==1
assert section==frozen+b'\n\n'
assert sha(MANIFEST.read_bytes())==EXPECTED
result={
 'scope':'single Q30 section-boundary byte gate only',
 'manifest_sha256':EXPECTED,
 'original_full_check_exit':1,
 'original_full_check_count':6872,
 'original_other_passed_checks':6871,
 'original_failed_check':failed[0],
 'original_source_sha256':sha(original),
 'revised_source_sha256':sha(revised),
 'source_delta':'one assertion accepts exact frozen fragment plus exactly two LF bytes; no strip or other normalization',
 'current_Q_sha256':sha(q),
 'frozen_Q30_sha256':sha(frozen),
 'current_section_bytes':len(section),
 'frozen_fragment_bytes':len(frozen),
 'separator_hex':section[len(frozen):].hex(),
 'exact_frozen_plus_two_LF':True,
 'math_or_full_package_rerun':False,
 'repository_files_written':0,
}
print(json.dumps(result,ensure_ascii=False,indent=2))
