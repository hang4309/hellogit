"""Seal the completed main mathematical review before the last supplement."""
from pathlib import Path
import hashlib
import json
ROOT=Path(__file__).resolve().parent
selected=[ROOT/name for name in (
    "REPORT_MAIN.md","main_input.md","main_review.py","main_derived.json",
    "symbolic_core.py","capture.py","read_main_accepted.py","main_source_excerpts.py","seal_main.py",
    "REPORT_TERMINAL.md","TERMINAL_SHA256SUMS.txt","TERMINAL_SHA256SUMS.sha256.txt",
    "REPORT_GAP.md","GAP_SHA256SUMS.txt","GAP_SHA256SUMS.sha256.txt","gap_derived.json",
)]
selected.extend(p for p in (ROOT/"accepted_main").rglob("*") if p.is_file())
for directory in sorted((ROOT/"runs").glob("main-*")):
    if directory.name!="main-seal-r1":
        selected.extend(p for p in directory.rglob("*") if p.is_file())
manifest=ROOT/"MAIN_SHA256SUMS.txt"
assert not manifest.exists()
manifest.write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(ROOT)}\n" for p in sorted(selected)))
digest=hashlib.sha256(manifest.read_bytes()).hexdigest()
(ROOT/"MAIN_SHA256SUMS.sha256.txt").write_text(digest+"  MAIN_SHA256SUMS.txt\n")
print(json.dumps({"report_sha256":hashlib.sha256((ROOT/"REPORT_MAIN.md").read_bytes()).hexdigest(),"manifest_sha256":digest,"sealed_file_count":len(selected),"odd_gap_math_opened":False},indent=2))
