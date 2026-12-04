#!/usr/bin/env python3
"""Gate actual compiler output for the exact approved local matching statements."""
from pathlib import Path
import hashlib,json,re,sys
ROOT=Path(__file__).resolve().parents[3]
assert len(sys.argv)==2,"Supply the actual lean_axioms stdout log"
text=Path(sys.argv[1]).read_text()
ns="Narayanan48MatchingConflicts."
expected={ns+x for x in (
 "generic_active_type_unique","generic_repair_type_unique",
 "six_row_conflict","six_repair_conflict",
 "six_active_type_unique","six_repair_type_unique")}
actual={name:set(x.strip() for x in axioms.split(",") if x.strip())
 for name,axioms in re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]",text)}
assert set(actual)==expected,("Declaration mismatch",actual)
allowed={"propext","Classical.choice","Quot.sound"}
for name,axioms in actual.items():assert axioms<=allowed,(name,axioms)
sha=hashlib.sha256((ROOT/"Narayanan48MatchingConflicts.lean").read_bytes()).hexdigest()
assert sha=="694037dd45a4348a21d17cb039ad2ef00f03ff971da9d68db7e48fd461e1badc",sha
for label in ("EdgeConflict","RowConflict","GenericActive","GenericRepair",
 "rootLabel","rootVertex","borrowedPair","retainedPair","deletionMatching","Active","Repair"):
 assert "def "+ns+label in text,label
print(json.dumps({"checked_declarations":len(expected),"source_sha256":sha,
 "axioms":{k:sorted(v) for k,v in actual.items()},
 "scope":"Generic structural matching-conflict sufficient conditions and six concrete certificates/instances only; graph legality, K/W and common capacity remain analytic."},indent=2))
