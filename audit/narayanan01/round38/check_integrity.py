#!/usr/bin/env python3
"""ROUND38 publication integrity checks; no mathematical or Lean claim."""
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT=Path(__file__).resolve().parents[3]
BASE="eabf2d633bbf2084b5e18d83377278a647925631"
EXPECTED_PROOF="dede86db0d5f15989fc23dac95566025185509a25a7927220243e087b52838a8"

def git(*args):
    return subprocess.check_output(["git",*args],cwd=ROOT)

def digest(b):
    return hashlib.sha256(b).hexdigest()

def history(b):
    start=b.index("## 以下逐字节保留 main 基线的历史总交接".encode())
    end=b.index(b"## Round 12 continuation",start)
    return b[start:end]

old=git("show",BASE+":HANDOFF.md")
new=(ROOT/"HANDOFF.md").read_bytes()
assert history(old)==history(new)
protected=["Main.lean","Narayanan01.lean","lakefile.lean",".github/workflows/lean.yml"]
frozen=[
 "audit/narayanan01/round10/bridge/j/frozen-v1/ETA_ZERO_J_BOUND.author.md",
 "audit/narayanan01/round10/bridge/ETA_ZERO_D_COVERAGE.author.md",
 "audit/narayanan01/round10/bridge/frozen-v1/ETA_ZERO_D_COVERAGE.author.md",
 "audit/narayanan01/round10/bridge/frozen-v1/j/frozen-v1/ETA_ZERO_J_BOUND.author.md",
]
for name in protected+frozen:
    assert (ROOT/name).read_bytes()==git("show",BASE+":"+name),name

mutable=[ROOT/"HANDOFF.md",*sorted((ROOT/"research").glob("*.md"))]
findings=[]
for p in mutable:
    b=p.read_bytes()
    problems=[]
    if any(x<32 and x not in (9,10) for x in b): problems.append("control character")
    if bytes((92,96)) in b: problems.append("escaped backtick")
    if b"\\n- " in b: problems.append("literal newline bullet")
    if problems: findings.append({"path":str(p.relative_to(ROOT)),"findings":problems})
assert not findings,findings

changed=set(git("diff","--name-only",BASE).decode().splitlines())
untracked=set(git("ls-files","--others","--exclude-standard").decode().splitlines())
all_changed=sorted(changed|untracked)
allowed={"HANDOFF.md","research/NARAYANAN_01_STATUS.md","research/NARAYANAN_01_ROUND38.md"}
for name in all_changed:
    assert name in allowed or name.startswith("audit/narayanan01/round38/"),name
    assert "__pycache__" not in name and not name.endswith(".pyc"),name

proof=ROOT/"research/NARAYANAN_01_ROUND38.md"
assert digest(proof.read_bytes())==EXPECTED_PROOF
assert r"0\le h_t\le1" in proof.read_text()
assert "\n+\n" not in proof.read_text()

newmd=[proof,*sorted((ROOT/"audit/narayanan01/round38").glob("*.md"))]
link_findings=[]
for p in newmd:
    text=p.read_text()
    for link in re.findall(r"\]\(([^)]+)\)",text):
        if "://" in link or link.startswith("#"):
            continue
        path=link.split("#",1)[0]
        if path and not (p.parent/path).exists():
            link_findings.append({"file":str(p.relative_to(ROOT)),"target":link})
assert not link_findings,link_findings

out={
 "base_commit":BASE,
 "proof_sha256":EXPECTED_PROOF,
 "handoff_sha256":digest(new),
 "status_sha256":digest((ROOT/"research/NARAYANAN_01_STATUS.md").read_bytes()),
 "embedded_main_history_bytes":len(history(new)),
 "embedded_main_history_sha256":digest(history(new)),
 "embedded_main_history_unchanged":True,
 "protected_files_unchanged":protected,
 "frozen_snapshots_unchanged":frozen,
 "Narayanan01_lean_sha256":digest((ROOT/"Narayanan01.lean").read_bytes()),
 "mutable_format_findings":findings,
 "new_markdown_missing_local_links":link_findings,
 "allowed_changed_paths":all_changed,
 "Lean_Lake_CI_run":False
}
print(json.dumps(out,indent=2,ensure_ascii=False))
