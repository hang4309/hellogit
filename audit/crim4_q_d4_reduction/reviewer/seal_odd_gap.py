"""Seal the last independent mathematical review before publication-only work."""
from pathlib import Path
import hashlib
import json
ROOT=Path(__file__).resolve().parent
selected=[ROOT/name for name in (
    "REPORT_ODD_GAP.md","odd_gap_input.md","odd_gap_review.py","odd_gap_derived.json",
    "symbolic_core.py","capture.py","seal_odd_gap.py",
    "REPORT_GAP.md","GAP_SHA256SUMS.txt","GAP_SHA256SUMS.sha256.txt","gap_derived.json",
    "MAIN_SHA256SUMS.txt","MAIN_SHA256SUMS.sha256.txt",
)]
selected.extend(ROOT/"accepted_main"/name for name in (
    "CRIM4_COMPOSITION_GAME.md","crim4_family_automaton_check.py",
    "CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md","CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md",
))
selected.append(ROOT/"accepted_gap"/"CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md")
for directory in sorted((ROOT/"runs").glob("odd-gap-*")):
    if directory.name!="odd-gap-seal-r1":
        selected.extend(p for p in directory.rglob("*") if p.is_file())
manifest=ROOT/"ODD_GAP_SHA256SUMS.txt"
assert not manifest.exists()
manifest.write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(ROOT)}\n" for p in sorted(selected)))
digest=hashlib.sha256(manifest.read_bytes()).hexdigest()
(ROOT/"ODD_GAP_SHA256SUMS.sha256.txt").write_text(digest+"  ODD_GAP_SHA256SUMS.txt\n")
print(json.dumps({"report_sha256":hashlib.sha256((ROOT/"REPORT_ODD_GAP.md").read_bytes()).hexdigest(),"manifest_sha256":digest,"sealed_file_count":len(selected),"math_review_complete":True,"publication_or_author_evidence_opened":False},indent=2))
