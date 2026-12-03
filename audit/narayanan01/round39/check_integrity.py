#!/usr/bin/env python3
"""ROUND39 publication integrity, not a mathematical or formal verification."""
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

ROOT=Path(__file__).resolve().parents[3]
BASE="1f1b3e2072350f69f9d57633bca91e120fc52372"
PROOF_SHA="3efe0b177df997dec6a586fbeeb52b00d830e922a98775a6b51729697d1aaf04"
AUDIT=ROOT/"audit/narayanan01/round39"

def git(*args):
    return subprocess.check_output(["git",*args],cwd=ROOT)

def digest(b):
    return sha256(b).hexdigest()

def main_history(b):
    start=b.index("## 以下逐字节保留 main 基线的历史总交接".encode())
    stop=b.index(b"## Round 12 continuation",start)
    return b[start:stop]

assert git("branch","--show-current").decode().strip()=="narayanan-01-20261201"
handoff=(ROOT/"HANDOFF.md").read_bytes()
old_handoff=git("show",BASE+":HANDOFF.md")
assert main_history(handoff)==main_history(old_handoff)
assert digest(main_history(handoff))=="23c169a82185229bf2aecb67f4e7d85086ac63119b4b66129a9811c2053699c4"
protected=["Main.lean","Narayanan01.lean","lakefile.lean",".github/workflows/lean.yml"]
frozen=[
"audit/narayanan01/round10/bridge/j/frozen-v1/ETA_ZERO_J_BOUND.author.md",
"audit/narayanan01/round10/bridge/ETA_ZERO_D_COVERAGE.author.md",
"audit/narayanan01/round10/bridge/frozen-v1/ETA_ZERO_D_COVERAGE.author.md",
"audit/narayanan01/round10/bridge/frozen-v1/j/frozen-v1/ETA_ZERO_J_BOUND.author.md"]
for name in protected+frozen:
    assert (ROOT/name).read_bytes()==git("show",BASE+":"+name),name
author_frozen={
"DUALITY_REVIEW.md":"7cfca6b30aae3ace2779c9e9c07ced17381404f3f08fe8da05419d36a75f0089",
"CHANNEL_COMPENSATION_REVIEW.md":"17694ffe3740c9bd4ef07ee5f9c030389f77402f9a1d1fe1618ed1d8be1598bc",
"CHANNEL_diagnostic.py":"6521d5f4514969710611e520d9e3643c6f106bf7cf86dae464afcd8bb1f5619e",
"CHANNEL_results.json":"ae299dd5b4990c27c5397e4b3adcae7de5eacdecfe4ae300d098859848d2aeb0",
"MULTICENTER_REVIEW.md":"db76fb48ca9331af12fd1cd2686570fe98329c6021d1d69d15a4bff8de4e47fd",
"MULTICENTER_diagnostic.py":"f67a136c79d6d5302b145a86e12aac7ca793bdcae2a79143ae35502378045399",
"MULTICENTER_diagnostic.json":"f6e935af819536020828342c453f72f168b8da038318a71e88de2ff13ca6a3a9",
"FRESH_STRUCTURAL_REVIEW.md":"e613f9a38110b517ef337727f836cb68d0ceac2dc5a93e01761cbb47ed488444",
"FRESH_VERIFICATION.md":"c045b04af177e6eef2f78e23dfb52dc4bb8fb41270c03cd096f36af2ca39bd0d",
"FRESH_executed_script.py":"2698e3512ef8be2c6c6b8eb0211042ead9533b26e667153b20bd8c1dc6db9021",
"FRESH_diagnostic.py":"8797806a3b3b8aeecd4af71662832a9ed5dcab2133bbc5157d5d3a830228a974",
"FRESH_results.json":"d26fe52869aafee40809d90a0cf9e4817b0ebd7abbea1c68168bb02c01b26823"}
for name,expected in author_frozen.items():
    assert digest((AUDIT/name).read_bytes())==expected,name

proof=ROOT/"research/NARAYANAN_01_ROUND39.md"
assert digest(proof.read_bytes())==PROOF_SHA
snap=json.loads((AUDIT/"REVIEWED_MANUSCRIPT_v1.json").read_text())
assert digest(snap["contents"].encode())==snap["sha256"]
assert snap["mathematical_theorem_counterexample"] is False
assert "exactly\none U vertex" in proof.read_text()
assert "3efe0b177df997dec6a586fbeeb52b00d830e922a98775a6b51729697d1aaf04" in (AUDIT/"STRUCTURAL_FRESH_final_diff_gate.json").read_text()

all_md=[ROOT/"HANDOFF.md",*sorted((ROOT/"research").glob("*.md")),*sorted(AUDIT.glob("*.md"))]
format_errors=[]
for p in all_md:
    b=p.read_bytes()
    if any(x<32 and x not in (9,10) for x in b): format_errors.append([str(p),"control byte"])
    if bytes((92,96)) in b: format_errors.append([str(p),"escaped backtick"])
    if b"\\n- " in b: format_errors.append([str(p),"literal newline bullet"])
    if (p==proof or p.is_relative_to(AUDIT)) and b"\n+\n" in b:
        format_errors.append([str(p),"stray patch plus in newly written Markdown"])
assert not format_errors,format_errors
missing_links=[]
for p in [proof,*sorted(AUDIT.glob("*.md"))]:
    for link in re.findall(r"\]\(([^)]+)\)",p.read_text()):
        if "://" in link or link.startswith("#"):
            continue
        name=link.split("#",1)[0]
        if name and not (p.parent/name).exists():
            missing_links.append([str(p.relative_to(ROOT)),link])
assert not missing_links,missing_links
for p in AUDIT.glob("*.json"):
    json.loads(p.read_text())

pre=json.loads((AUDIT/"prepublication_readback.json").read_text())["reads"]
assert pre["issues"]["latest_issue"]==26
assert all(x["body_unchanged"] and x["comments"]==0 for x in pre["issues"]["items"])
assert all(not pre["comments_"+str(n)]["comments"] for n in range(20,27))
assert pre["narayanan-01-20261201"]["object"]["sha"]==BASE
assert pre["main"]["object"]["sha"]=="f82d7321cad795548e12c22adcfe503092250e91"
assert pre["crim4-staircase-sg-20261129"]["object"]["sha"]=="e9800af1bcff47dffb8afcf181f580f859370f96"
assert pre["pr5"]["draft"] and pre["pr5"]["state"]=="open" and not pre["pr5"]["merged"]
r28=(ROOT/"research/NARAYANAN_01_ROUND28.md").read_text()
assert "Historical ROUND33 closure claim — withdrawn" in r28

changed=set(git("diff","--name-only",BASE).decode().splitlines())
changed|=set(git("ls-files","--others","--exclude-standard").decode().splitlines())
allowed={"HANDOFF.md","research/NARAYANAN_01_STATUS.md","research/NARAYANAN_01_ROUND28.md","research/NARAYANAN_01_ROUND39.md"}
for name in changed:
    assert name in allowed or name.startswith("audit/narayanan01/round39/"),name
    assert "__pycache__" not in name and not name.endswith(".pyc"),name
out={
 "base_commit":BASE,"proof_sha256":PROOF_SHA,
 "handoff_sha256":digest(handoff),
 "status_sha256":digest((ROOT/"research/NARAYANAN_01_STATUS.md").read_bytes()),
 "embedded_main_history_bytes":len(main_history(handoff)),
 "embedded_main_history_sha256":digest(main_history(handoff)),
 "protected_files_unchanged":protected,"frozen_old_snapshots_unchanged":frozen,
 "frozen_round39_author_inputs":author_frozen,
 "mutable_format_errors":format_errors,"missing_local_links":missing_links,
 "all_audit_json_parse":True,"latest_issue":26,"all_20_26_bodies_unchanged_on_final_refresh":True,
 "protected_remote_refs_unchanged_on_final_refresh":True,
 "allowed_changed_paths":sorted(changed),
 "Lean_Lake_CI_run":False
}
print(json.dumps(out,indent=2,ensure_ascii=False))
