#!/usr/bin/env python3
"""ROUND40 primary-agent issue and execution evidence; not formal proof."""
from datetime import datetime, timezone
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[3]
AUDIT=Path(__file__).resolve().parent
BASE="c8f93757e0701681de8bf0407746680a8428fd46"
def dg(b): return sha256(b).hexdigest()
def now(): return datetime.now(timezone.utc).isoformat()

commands=[
[sys.executable,"audit/narayanan01/round40/GLOBAL_PORT_diagnostic.py"],
[sys.executable,"audit/narayanan01/round40/CAPACITY_rational_check.py"],
[sys.executable,"audit/narayanan01/round35/reproduce_issue26.py"],
]
executions=[]
for command in commands:
    start=now()
    p=subprocess.run(command,cwd=ROOT,capture_output=True,text=True)
    rec={"command":command,"started_utc":start,"finished_utc":now(),
         "exit_code":p.returncode,"stdout":p.stdout,"stderr":p.stderr,
         "script_sha256":dg((ROOT/command[1]).read_bytes())}
    executions.append(rec)
    assert p.returncode==0,rec
issue26=json.loads(executions[2]["stdout"])
assert issue26["channel_G_cross_edges"]==[2,0,0,0,0]
assert issue26["channel_actual_degrees"]==[52,60,60,60,60]
assert issue26["old_K"]==issue26["old_W"]=="73/3"
assert issue26["true_collision_edges"]==4
assert issue26["collision_mass"]=="1/3"
assert issue26["old_domino_count"]==3
assert issue26["zero_domino_inverse_domino_count"]==0

mutable=[ROOT/"HANDOFF.md",*sorted((ROOT/"research").glob("*.md"))]
fmt=[]
for p in mutable:
    b=p.read_bytes()
    if any(x<32 and x not in (9,10) for x in b): fmt.append([str(p.relative_to(ROOT)),"control"])
    if bytes((92,96)) in b: fmt.append([str(p.relative_to(ROOT)),"escaped_backtick"])
    if b"\\n- " in b: fmt.append([str(p.relative_to(ROOT)),"literal_newline_bullet"])
assert not fmt,fmt
frozen=[
"audit/narayanan01/round10/bridge/j/frozen-v1/ETA_ZERO_J_BOUND.author.md",
"audit/narayanan01/round10/bridge/ETA_ZERO_D_COVERAGE.author.md",
"audit/narayanan01/round10/bridge/frozen-v1/ETA_ZERO_D_COVERAGE.author.md",
"audit/narayanan01/round10/bridge/frozen-v1/j/frozen-v1/ETA_ZERO_J_BOUND.author.md"]
frozen_result={}
for name in frozen:
    b=(ROOT/name).read_bytes()
    prior=subprocess.check_output(["git","show",BASE+":"+name],cwd=ROOT)
    assert b==prior
    frozen_result[name]={"sha256":dg(b),"unchanged_from_base":True,
                        "old_control_bytes":sum(x<32 and x not in (9,10) for x in b)}

eps=(1,1,0,0)
usable=sum(eps[(j-1)%4]*eps[(j+2)%4] for j in range(4))
assert usable==1 and 2*usable*Q(1,8)==Q(1,4)
e=18
phi=Q(2,3)+Q(e,2*(e-1))
weight=1/(4*(e-1)*phi)
assert phi==Q(7*e-4,6*(e-1)) and weight==Q(3,2*(7*e-4))==Q(3,244)
assert 6*5*(2*3-3)-(2*3-1)==85
assert Q(75,139)<Q(5,9)
r34=(ROOT/"research/NARAYANAN_01_ROUND34.md").read_text()
assert "old ROUND21 I source" in r34 and "different source row" in r34
r28=(ROOT/"research/NARAYANAN_01_ROUND28.md").read_text()
assert "Historical ROUND33 closure claim — withdrawn" in r28
assert "no actual source row in the gap has been exhibited" in r28
r23=(ROOT/"research/NARAYANAN_01_ROUND23.md").read_text()
assert "L_i+1" in r23
lake=(ROOT/"lakefile.lean").read_text()
wf=(ROOT/".github/workflows/lean.yml").read_text()
assert "lean_lib Main" in lake and "lean_lib Narayanan01" not in lake
assert "narayanan-01-20261201" not in wf and "lake build Main" in wf
assert dg((ROOT/"Narayanan01.lean").read_bytes())=="7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9"
snap=json.loads((AUDIT/"issues_initial_snapshot.json").read_text())
items=[i for i in snap["issues"] if i["number"]>=20]
assert [i["number"] for i in sorted(items,key=lambda x:x["number"])]==list(range(20,27))
assert all(i["comments"]==0 for i in items)
result={"recorded_utc":now(),"base":BASE,"executions":executions,
        "issue26":issue26,"mutable_format_findings":fmt,
        "frozen_old_snapshots":frozen_result,
        "issue_math_controls":{"C4_usable_blocks":usable,"C4_old_load":"1/4",
          "C4_old_plus_two_new_halfrows":"5/4","e18_phi":str(phi),
          "e18_V_weight":str(weight),"K_threshold_min_difference":85,
          "sum_inverse_A_example":"75/139 < 5/9","I_triangle_output_length":4,
          "no_matching_triangle_implies":"each old vertex has at most one F-neighbor per matching pair; r_i>=L_i*m; all positive K terms zero"},
        "latest_issue":max(x["number"] for x in snap["issues"]),
        "issues20_26_body_sha256":{str(x["number"]):dg(x["body"].encode()) for x in items},
        "issue20_infrastructure_unchanged":True,"lean_on_PATH":shutil.which("lean"),
        "lake_on_PATH":shutil.which("lake"),"Lean_Lake_CI_run":False,
        "no_new_issue_defect_found":"earlier valid repairs retained with historical scope; no issue text executed"}
(AUDIT/"ROOT_execution_issue_checks.json").write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
print(json.dumps({"all_commands_exit_zero":True,"issue26":issue26,
                  "mutable_format_findings":fmt,"Lean_Lake_CI_run":False},indent=2))

