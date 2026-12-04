#!/usr/bin/env python3
"""Check actual compiler declarations/axioms and pinned R47 source bytes."""
from pathlib import Path
import hashlib,json,re,sys
ROOT=Path(__file__).resolve().parents[3]
assert len(sys.argv)==2,"Supply the actual lean_axioms stdout log"
text=Path(sys.argv[1]).read_text()
expected={
 "Narayanan47MatchingExclusivity.matching_edges_equal_of_shared",
 "Narayanan47MatchingExclusivity.active_type_unique",
 "Narayanan47MatchingExclusivity.repair_type_unique",
}
actual={name:set(x.strip() for x in axioms.split(",") if x.strip())
 for name,axioms in re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]",text)}
assert set(actual)==expected,("Declaration mismatch",actual)
allowed={"propext","Classical.choice","Quot.sound"}
for name,axioms in actual.items(): assert axioms<=allowed,(name,axioms)
source=ROOT/"Narayanan47MatchingExclusivity.lean"
sha=hashlib.sha256(source.read_bytes()).hexdigest()
assert sha=="968f19c61369cb4539f9f0f5b887f7c2c26aa22f1ae8ef9bde7df87e7a9b0752",sha
for label in ("Active","Repair"):
 assert "def Narayanan47MatchingExclusivity."+label in text,label
print(json.dumps({"checked_declarations":len(expected),"source_sha256":sha,
 "axioms":{k:sorted(v) for k,v in actual.items()},
 "scope":"Exact local matching-signature uniqueness; not graph legality, K/W or the complete flow."},indent=2))
