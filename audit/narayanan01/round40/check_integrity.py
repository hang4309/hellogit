#!/usr/bin/env python3
"""ROUND40 delivery integrity. Not a mathematical test or Lean verification."""
from hashlib import sha256
import gzip
import json
from pathlib import Path
import re
import subprocess

ROOT=Path(__file__).resolve().parents[3]
A=Path(__file__).resolve().parent
BASE="c8f93757e0701681de8bf0407746680a8428fd46"
MAIN_SHA="827c4b43dcb01abb617156dca1a8a3f94e097613284bf73f04974a1180bfe664"

def dg(b): return sha256(b).hexdigest()
def git(*args): return subprocess.check_output(["git",*args],cwd=ROOT)
def history(b):
    start=b.index("## 以下逐字节保留 main 基线的历史总交接".encode())
    end=b.index(b"## Round 12 continuation",start)
    return b[start:end]

assert git("branch","--show-current").decode().strip()=="narayanan-01-20261201"
main=ROOT/"research/NARAYANAN_01_ROUND40.md"
assert dg(main.read_bytes())==MAIN_SHA
handoff=(ROOT/"HANDOFF.md").read_bytes()
old=git("show",BASE+":HANDOFF.md")
assert history(handoff)==history(old)
assert dg(history(handoff))=="23c169a82185229bf2aecb67f4e7d85086ac63119b4b66129a9811c2053699c4"

protected=["Main.lean","Narayanan01.lean","lakefile.lean",".github/workflows/lean.yml"]
frozen_old=[
"audit/narayanan01/round10/bridge/j/frozen-v1/ETA_ZERO_J_BOUND.author.md",
"audit/narayanan01/round10/bridge/ETA_ZERO_D_COVERAGE.author.md",
"audit/narayanan01/round10/bridge/frozen-v1/ETA_ZERO_D_COVERAGE.author.md",
"audit/narayanan01/round10/bridge/frozen-v1/j/frozen-v1/ETA_ZERO_J_BOUND.author.md"]
for name in protected+frozen_old:
    assert (ROOT/name).read_bytes()==git("show",BASE+":"+name),name
author_hashes={
"GLOBAL_PORT_REVIEW.md":"00ceb2c59893d71f3bf6e886768986a5060a9f6d9032b2d0ec6835dee0d5f60e",
"CAPACITY_REVIEW.md":"cf39a17720116db96811a0e37397c6d2f604beebc785d3dc41fb8aa636bf7f6e",
"INTERFACE_REVIEW.md":"6ddad3e5b59cf75f46d109c78a91b3cf2135f9c583225aeb3ee7442e418b73e3",
"INTERFACE_REGION_EXTENSION.md":"2f714e3b272ac4fe8f79b2f9fce70bb6f54d20aa420b74bdfb71209ca9505647",
"GLOBAL_PORT_diagnostic.py":"787d05cd4017fb3cb0e5e7facd495612341fb3ffcb08bc3b4bc0cd1521ed9ce1",
"GLOBAL_PORT_results.json":"00798bbb1fc976736158a9c79ab5a7d12c480185ab1b26dfad6eeace29092241",
"FRESH_GLOBAL_REVIEW.md":"9adf55150046fb7855ad27d573874f840162b0e7fb8a7a5ec090db09d7517a5d",
"FRESH_INTERFACE_REVIEW.md":"f4afacb7c0943314dad1a22b3ef7de002dc18c6929bddf18902d04b56939667f",
"FRESH_GLOBAL_final_diff_gate.json":"ee5c350a3967f293260a98b282e683558e28d4736360ca640c6429224a5a1b58",
"FRESH_INTERFACE_FINAL_GATE.json":"0cdd7a594d51f87bb5f01900a10d2b7c38f4df4991a76b6f186f3cab62fd86d5",
"FRESH_GLOBAL_format_gate.json":"4ee399148d5aa990aa22361880e997878755bcfff69c726cdbb7663ab47214b5"}
for name,hashval in author_hashes.items():
    assert dg((A/name).read_bytes())==hashval,name

format_record=json.loads((A/"RESULT_FORMAT_RECORD.json").read_text())
original_bytes={}
for rec in format_record["records"]:
    raw=gzip.decompress((A/rec["archive"]).read_bytes())
    delivered=(A/rec["path"]).read_bytes()
    assert dg(raw)==rec["executed_original_sha256"]
    assert dg((A/rec["archive"]).read_bytes())==rec["archive_sha256"]
    assert dg(delivered)==rec["delivered_compact_sha256"]
    assert json.loads(raw)==json.loads(delivered)
    assert rec["records_removed"]==0 and rec["parsed_JSON_identical"]
    original_bytes[str((A/rec["path"]).relative_to(ROOT))]=raw

historical_counts={}
for name in ("FRESH_GLOBAL_SHA256SUMS.txt","FRESH_GLOBAL_final_diff_SHA256SUMS.txt",
             "FRESH_INTERFACE_SHA256SUMS.txt","INTERFACE_SHA256SUMS.txt"):
    count=0
    for line in (A/name).read_text().splitlines():
        if not line.strip(): continue
        expected,path=line.split(maxsplit=1); path=path.lstrip("*")
        p=ROOT/path if path.startswith("audit/") else A/path
        rel=str(p.relative_to(ROOT))
        raw=original_bytes.get(rel,p.read_bytes())
        assert dg(raw)==expected,(name,path)
        count+=1
    historical_counts[name]=count

v1=json.loads((A/"REVIEWED_MANUSCRIPT_v1.json").read_text())
v2=json.loads((A/"REVIEWED_MANUSCRIPT_v2.json").read_text())
assert dg(v1["contents"].encode())==v1["sha256"]=="2c79cbd740f776c4cd64503974ee75306567184051f637c81f4310f406dbf5f5"
assert dg(v2["contents"].encode())==v2["sha256"]=="9bd3cfe2cfc6036261826a540fc943d170219c0f7cd608cf699646cf384d1f93"
def apply_changes(s,changes):
    for x in changes:
        assert s.count(x["old"])==1
        s=s.replace(x["old"],x["new"])
    return s
assert apply_changes(v1["contents"],v1["changes"])==v2["contents"]
assert apply_changes(v2["contents"],v2["changes"])==main.read_text()
for name in ("FRESH_GLOBAL_final_diff_gate.json","FRESH_INTERFACE_FINAL_GATE.json"):
    assert MAIN_SHA in (A/name).read_text()

mds=[ROOT/"HANDOFF.md",*sorted((ROOT/"research").glob("*.md")),*sorted(A.glob("*.md"))]
format_findings=[]
for p in mds:
    b=p.read_bytes()
    if any(x<32 and x not in (9,10) for x in b): format_findings.append([str(p),"control"])
    if bytes((92,96)) in b: format_findings.append([str(p),"escaped backtick"])
    if b"\\n- " in b: format_findings.append([str(p),"literal newline bullet"])
    if (p==main or p.is_relative_to(A)) and b"\n+\n" in b:
        format_findings.append([str(p),"stray patch marker"])
assert not format_findings,format_findings
missing=[]
for p in [main,*sorted(A.glob("*.md"))]:
    for link in re.findall(r"\]\(([^)]+)\)",p.read_text()):
        if "://" in link or link.startswith("#"): continue
        name=link.split("#",1)[0]
        if name and not (p.parent/name).exists(): missing.append([str(p),link])
assert not missing,missing
for p in A.glob("*.json"):
    json.loads(p.read_text())

initial=json.loads((A/"issues_initial_snapshot.json").read_text())
pre=json.loads((A/"prepublication_readback.json").read_text())["reads"]
initial_by={i["number"]:i for i in initial["issues"]}
assert pre["issues"]["latest_issue"]==26
for item in pre["issues"]["items"]:
    assert item["body"]==initial_by[item["number"]]["body"]
    assert item["comments"]==0
for n in range(20,27):
    assert pre["comments_"+str(n)]["comments"]==[]
assert pre["narayanan-01-20261201"]["object"]["sha"]==BASE
assert pre["main"]["object"]["sha"]=="f82d7321cad795548e12c22adcfe503092250e91"
assert pre["crim4-staircase-sg-20261129"]["object"]["sha"]=="e9800af1bcff47dffb8afcf181f580f859370f96"
assert pre["pr5"]["state"]=="open" and pre["pr5"]["draft"] and not pre["pr5"]["merged"]

paths=set(git("diff","--name-only",BASE).decode().splitlines())
paths|=set(git("ls-files","--others","--exclude-standard").decode().splitlines())
allowed={"HANDOFF.md","research/NARAYANAN_01_STATUS.md","research/NARAYANAN_01_ROUND40.md"}
for path in paths:
    assert path in allowed or path.startswith("audit/narayanan01/round40/"),path
    assert "__pycache__" not in path and not path.endswith(".pyc"),path

out={"base_commit":BASE,"proof_sha256":MAIN_SHA,
     "handoff_sha256":dg(handoff),
     "status_sha256":dg((ROOT/"research/NARAYANAN_01_STATUS.md").read_bytes()),
     "embedded_main_history_bytes":len(history(handoff)),
     "embedded_main_history_sha256":dg(history(handoff)),
     "protected_files_unchanged":protected,"old_frozen_bytes_unchanged":frozen_old,
     "author_and_review_hashes":author_hashes,
     "historical_manifest_counts_validated_against_archived_original_bytes":historical_counts,
     "lossless_JSON_format_records":format_record["records"],
     "both_manuscript_revisions_exactly_reconstructed":True,
     "mutable_format_findings":format_findings,"missing_links":missing,
     "all_audit_JSON_parses":True,"issues20_26_bodies_unchanged":True,
     "all_seven_comment_collections_empty":True,"latest_issue":26,
     "prepublication_protected_refs_and_PR5_unchanged":True,
     "allowed_changed_paths":sorted(paths),
     "Lean_Lake_CI_run":False}
print(json.dumps(out,indent=2,ensure_ascii=False))

