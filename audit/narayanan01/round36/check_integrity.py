#!/usr/bin/env python3
"""ROUND36 publication-boundary audit; no mathematical or Lean claim."""
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[3]
BASE = "a97010718ab3c9b8600b41ffe8529f49418384ef"

def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)

def digest(b):
    return hashlib.sha256(b).hexdigest()

def historical(b):
    a = b.index("## 以下逐字节保留 main 基线的历史总交接".encode())
    z = b.index(b"## Round 12 continuation", a)
    return b[a:z]

old_handoff = git("show", BASE + ":HANDOFF.md")
new_handoff = (ROOT / "HANDOFF.md").read_bytes()
assert historical(old_handoff) == historical(new_handoff)
protected = ["Main.lean", "Narayanan01.lean", "lakefile.lean",
             ".github/workflows/lean.yml"]
for name in protected:
    assert (ROOT/name).read_bytes() == git("show", BASE + ":" + name), name

mutable = [ROOT/"HANDOFF.md", *sorted((ROOT/"research").glob("*.md"))]
bad = []
for path in mutable:
    b = path.read_bytes()
    issues = []
    if any(x < 32 and x not in (9,10) for x in b):
        issues.append("control character")
    if bytes((92,96)) in b:
        issues.append("escaped backtick")
    if b"\\n- " in b:
        issues.append("literal newline bullet")
    if issues:
        bad.append({"path":str(path.relative_to(ROOT)), "issues":issues})
assert not bad, bad

frozen = [
    "audit/narayanan01/round10/bridge/j/frozen-v1/ETA_ZERO_J_BOUND.author.md",
    "audit/narayanan01/round10/bridge/ETA_ZERO_D_COVERAGE.author.md",
    "audit/narayanan01/round10/bridge/frozen-v1/ETA_ZERO_D_COVERAGE.author.md",
    "audit/narayanan01/round10/bridge/frozen-v1/j/frozen-v1/ETA_ZERO_J_BOUND.author.md",
]
for name in frozen:
    assert (ROOT/name).read_bytes() == git("show", BASE + ":" + name), name

changed = set(git("diff", "--name-only", BASE).decode().splitlines())
untracked = set(git("ls-files", "--others", "--exclude-standard").decode().splitlines())
all_changed = sorted(changed | untracked)
allowed_files = {"HANDOFF.md", "research/NARAYANAN_01_STATUS.md",
                 "research/NARAYANAN_01_ROUND36.md"}
for name in all_changed:
    assert name in allowed_files or name.startswith("audit/narayanan01/round36/"), name
proof_hash = digest((ROOT/"research/NARAYANAN_01_ROUND36.md").read_bytes())
result = {
    "base_commit":BASE,
    "proof_sha256":proof_hash,
    "handoff_main_history_bytes":len(historical(new_handoff)),
    "handoff_main_history_sha256":digest(historical(new_handoff)),
    "handoff_main_history_unchanged":True,
    "Narayanan01_lean_sha256":digest((ROOT/"Narayanan01.lean").read_bytes()),
    "protected_files_unchanged":protected,
    "frozen_snapshots_unchanged":frozen,
    "mutable_md_format_findings":bad,
    "changed_paths":all_changed,
    "Lean_Lake_CI_run":False,
}
print(json.dumps(result, indent=2, ensure_ascii=False))
