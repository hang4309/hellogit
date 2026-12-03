#!/usr/bin/env python3
"""ROUND37 publication-boundary checks. No mathematical/Lean claim."""
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[3]
BASE = "5e092666c464e0a037bc4f7171c4aeac1610178e"

def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def history(data):
    start = data.index("## 以下逐字节保留 main 基线的历史总交接".encode())
    end = data.index(b"## Round 12 continuation", start)
    return data[start:end]

old_handoff = git("show", BASE + ":HANDOFF.md")
new_handoff = (ROOT / "HANDOFF.md").read_bytes()
assert history(old_handoff) == history(new_handoff)
protected = ["Main.lean", "Narayanan01.lean", "lakefile.lean",
             ".github/workflows/lean.yml"]
for name in protected:
    assert (ROOT / name).read_bytes() == git("show", BASE + ":" + name), name

frozen = [
    "audit/narayanan01/round10/bridge/j/frozen-v1/ETA_ZERO_J_BOUND.author.md",
    "audit/narayanan01/round10/bridge/ETA_ZERO_D_COVERAGE.author.md",
    "audit/narayanan01/round10/bridge/frozen-v1/ETA_ZERO_D_COVERAGE.author.md",
    "audit/narayanan01/round10/bridge/frozen-v1/j/frozen-v1/ETA_ZERO_J_BOUND.author.md",
]
for name in frozen:
    assert (ROOT / name).read_bytes() == git("show", BASE + ":" + name), name

mutable = [ROOT / "HANDOFF.md", *sorted((ROOT / "research").glob("*.md"))]
format_findings = []
for path in mutable:
    b = path.read_bytes()
    findings = []
    if any(x < 32 and x not in (9, 10) for x in b):
        findings.append("control character")
    if bytes((92, 96)) in b:
        findings.append("escaped backtick")
    if b"\\n- " in b:
        findings.append("literal newline bullet")
    if findings:
        format_findings.append({"path":str(path.relative_to(ROOT)), "findings":findings})
assert not format_findings, format_findings

changed = set(git("diff", "--name-only", BASE).decode().splitlines())
untracked = set(git("ls-files", "--others", "--exclude-standard").decode().splitlines())
all_changed = sorted(changed | untracked)
allowed = {"HANDOFF.md", "research/NARAYANAN_01_STATUS.md",
           "research/NARAYANAN_01_ROUND16.md", "research/NARAYANAN_01_ROUND37.md"}
for name in all_changed:
    assert name in allowed or name.startswith("audit/narayanan01/round37/"), name

r16 = (ROOT / "research/NARAYANAN_01_ROUND16.md").read_text()
assert "with gap \\((17e-2)" in r16
assert "with gap \\((47e-2)" not in r16
assert "ROUND37 status clarification" in r16
assert "premise remains unproved" not in r16

out = {
    "base_commit": BASE,
    "round37_proof_sha256": digest((ROOT / "research/NARAYANAN_01_ROUND37.md").read_bytes()),
    "handoff_main_history_bytes": len(history(new_handoff)),
    "handoff_main_history_sha256": digest(history(new_handoff)),
    "handoff_main_history_unchanged": True,
    "Narayanan01_lean_sha256": digest((ROOT / "Narayanan01.lean").read_bytes()),
    "protected_files_unchanged": protected,
    "frozen_snapshots_unchanged": frozen,
    "mutable_md_format_findings": format_findings,
    "round16_residual_corrections_present": True,
    "changed_paths": all_changed,
    "Lean_Lake_CI_run": False,
}
print(json.dumps(out, indent=2, ensure_ascii=False))
