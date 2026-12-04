#!/usr/bin/env python3
"""ROUND43 primary-agent issue controls. Exact finite checks, not a proof."""
from datetime import datetime, timezone
from fractions import Fraction as Q
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASE = "fa73944d2d500d151fa66d23f19114366a836f60"
def digest(data):
    return sha256(data).hexdigest()
def now():
    return datetime.now(timezone.utc).isoformat()

snap = json.loads((OUT / "issues_initial_snapshot.json").read_text())
assert [x["issue"]["issue_number"] for x in snap["issues"]] == list(range(20, 27))
assert all(not x["comments"] for x in snap["issues"])
assert max(x["number"] for x in snap["inventory"]) == 26
mutable = [ROOT / "HANDOFF.md", *sorted((ROOT / "research").glob("*.md"))]
findings = []
for p in mutable:
    b = p.read_bytes()
    if any(x < 32 and x not in (9, 10) for x in b):
        findings.append([str(p.relative_to(ROOT)), "control"])
    if bytes((92, 96)) in b:
        findings.append([str(p.relative_to(ROOT)), "escaped_backtick"])
    if b"\\n- " in b:
        findings.append([str(p.relative_to(ROOT)), "literal_newline_bullet"])
assert not findings, findings

frozen = [
    "audit/narayanan01/round10/bridge/j/frozen-v1/ETA_ZERO_J_BOUND.author.md",
    "audit/narayanan01/round10/bridge/ETA_ZERO_D_COVERAGE.author.md",
    "audit/narayanan01/round10/bridge/frozen-v1/ETA_ZERO_D_COVERAGE.author.md",
    "audit/narayanan01/round10/bridge/frozen-v1/j/frozen-v1/ETA_ZERO_J_BOUND.author.md",
]
frozen_checks = {}
for name in frozen:
    b = (ROOT / name).read_bytes()
    assert b == subprocess.check_output(["git", "show", BASE + ":" + name], cwd=ROOT)
    frozen_checks[name] = {
        "sha256": digest(b),
        "unchanged": True,
        "historical_control_bytes": sum(x < 32 and x not in (9, 10) for x in b),
    }

word = (1, 1, 0, 0)
usable = sum(word[(j - 1) % 4] * word[(j + 2) % 4] for j in range(4))
assert usable == 1
assert 2 * usable * Q(1, 8) == Q(1, 4)
e = 18
phi = Q(2, 3) + Q(e, 2 * (e - 1))
assert phi == Q(7 * e - 4, 6 * (e - 1))
assert 1 / (4 * (e - 1) * phi) == Q(3, 244)
assert 6 * 5 * (2 * 3 - 3) - (2 * 3 - 1) == 85
assert Q(75, 139) < Q(5, 9)

checks = {
    "research/NARAYANAN_01_ROUND23.md": ["L_i+1"],
    "research/NARAYANAN_01_ROUND25.md": [
        "ambient F-triangles are allowed", "lexicographically least",
        "K_k=0", "vacuous",
    ],
    "research/NARAYANAN_01_ROUND28.md": [
        "Historical ROUND33 closure claim — withdrawn",
        "no actual source row in the gap has been exhibited",
    ],
    "research/NARAYANAN_01_ROUND34.md": [
        "old ROUND21 I source", "different source row",
    ],
}
for name, tokens in checks.items():
    text = (ROOT / name).read_text()
    for token in tokens:
        assert token in text, (name, token)
lake = (ROOT / "lakefile.lean").read_text()
workflow = (ROOT / ".github/workflows/lean.yml").read_text()
assert "lean_lib Main" in lake and "lean_lib Narayanan01" not in lake
assert "narayanan-01-20261201" not in workflow
assert "lake build Main" in workflow
lean_hash = digest((ROOT / "Narayanan01.lean").read_bytes())
assert lean_hash == "7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9"

script = "audit/narayanan01/round35/reproduce_issue26.py"
command = [sys.executable, script]
started = now()
env = dict(os.environ)
env["PYTHONDONTWRITEBYTECODE"] = "1"
p = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, env=env)
record = {
    "command": command, "started_utc": started, "finished_utc": now(),
    "exit_code": p.returncode, "stdout": p.stdout, "stderr": p.stderr,
    "script_sha256": digest((ROOT / script).read_bytes()),
}
assert p.returncode == 0, record
issue26 = json.loads(p.stdout)
assert issue26["channel_G_cross_edges"] == [2, 0, 0, 0, 0]
assert issue26["channel_actual_degrees"] == [52, 60, 60, 60, 60]
assert issue26["old_K"] == issue26["old_W"] == "73/3"
assert issue26["true_collision_edges"] == 4
assert issue26["collision_mass"] == "1/3"
assert issue26["old_domino_count"] == 3
assert issue26["zero_domino_inverse_domino_count"] == 0

result = {
    "recorded_utc": now(), "base": BASE,
    "issue26_execution": record, "issue26": issue26,
    "mutable_format_findings": findings, "frozen_historical_checks": frozen_checks,
    "body_sha256": {
        str(x["issue"]["issue_number"]): digest(x["issue"]["body"].encode())
        for x in snap["issues"]
    },
    "latest_issue": 26, "all_seven_comment_collections_empty": True,
    "exact_controls": {
        "C4_usable_blocks": usable, "C4_old_load": "1/4",
        "C4_old_plus_two_new_halfrows": "5/4", "retained_C4_V_weight_at_e18": "3/244",
        "K_threshold_min_difference": 85, "W_threshold_comparison": "75/139 < 5/9",
        "triangle_old_cycle_new_even_length": 4,
        "no_matching_triangle_consequence": "r_i >= L_i*m; all original positive K terms vanish",
    },
    "Narayanan01_lean_sha256": lean_hash,
    "lean_on_PATH": shutil.which("lean"), "lake_on_PATH": shutil.which("lake"),
    "Lean_Lake_CI_run": False,
    "scope": "Primary-agent read and finite controls; no new issue-driven mathematical repair needed.",
}
(OUT / "ROOT_issue_checks.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
print(json.dumps({
    "issue26": issue26, "format_findings": findings, "latest_issue": 26,
    "comments": 0, "lean": result["lean_on_PATH"], "lake": result["lake_on_PATH"],
    "Lean_Lake_CI_run": False,
}, indent=2))
