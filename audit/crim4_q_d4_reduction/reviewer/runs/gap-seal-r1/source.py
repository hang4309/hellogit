"""Seal the independently completed gap-support review."""
from pathlib import Path
import hashlib
import json
ROOT=Path(__file__).resolve().parent
selected=[ROOT/name for name in (
    "REPORT_GAP.md","gap_input.md","gap_review.py","gap_derived.json",
    "symbolic_core.py","capture.py","read_gap_accepted.py","seal_gap.py",
    "TERMINAL_SHA256SUMS.txt","TERMINAL_SHA256SUMS.sha256.txt",
)]
selected.extend(ROOT/"accepted"/name for name in (
    "CRIM4_COMPOSITION_GAME.md","crim4_family_automaton_check.py",
))
selected.extend(p for p in (ROOT/"accepted_gap").rglob("*") if p.is_file())
for directory in sorted((ROOT/"runs").glob("gap-*")):
    if directory.name != "gap-seal-r1":
        selected.extend(p for p in directory.rglob("*") if p.is_file())
manifest=ROOT/"GAP_SHA256SUMS.txt"
assert not manifest.exists()
manifest.write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(ROOT)}\n" for p in sorted(selected)))
digest=hashlib.sha256(manifest.read_bytes()).hexdigest()
(ROOT/"GAP_SHA256SUMS.sha256.txt").write_text(digest+"  GAP_SHA256SUMS.txt\n")
print(json.dumps({"report_sha256":hashlib.sha256((ROOT/"REPORT_GAP.md").read_bytes()).hexdigest(),"manifest_sha256":digest,"sealed_file_count":len(selected),"main_or_odd_gap_math_opened":False},indent=2))
