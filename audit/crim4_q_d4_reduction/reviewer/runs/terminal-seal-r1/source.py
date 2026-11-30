"""Seal the terminal mathematical review and already completed evidence."""
from pathlib import Path
import hashlib
import json
ROOT = Path(__file__).resolve().parent
selected = [
    ROOT / "REPORT_TERMINAL.md", ROOT / "terminal_input.md",
    ROOT / "terminal_review.py", ROOT / "terminal_derived.json",
    ROOT / "initial_read_records.json", ROOT / "capture.py",
    ROOT / "read_accepted.py", ROOT / "seal_terminal.py",
]
for directory in (ROOT / "accepted", ROOT / "runs" / "accepted-source-read", ROOT / "runs" / "terminal-symbolic-review-r1"):
    selected.extend(p for p in directory.rglob("*") if p.is_file())
lines = []
for p in sorted(selected):
    h = hashlib.sha256(p.read_bytes()).hexdigest()
    lines.append(f"{h}  {p.relative_to(ROOT)}\n")
manifest = ROOT / "TERMINAL_SHA256SUMS.txt"
assert not manifest.exists()
manifest.write_text("".join(lines))
digest = hashlib.sha256(manifest.read_bytes()).hexdigest()
(ROOT / "TERMINAL_SHA256SUMS.sha256.txt").write_text(digest + "  TERMINAL_SHA256SUMS.txt\n")
report_digest = hashlib.sha256((ROOT / "REPORT_TERMINAL.md").read_bytes()).hexdigest()
print(json.dumps({"report_sha256": report_digest, "manifest_sha256": digest, "sealed_file_count": len(selected), "next_math_opened": False}, indent=2))
