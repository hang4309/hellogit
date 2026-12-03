#!/usr/bin/env python3
"""Mechanical ROUND41 delivery check. No Lean or infinite-proof claim."""
from fractions import Fraction as Q
from hashlib import sha256
import gzip
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
AUDIT = Path(__file__).resolve().parent
BASE = "3cbca09c21ce742ef0540a15e6acd5af7a3f8cb2"
EXPECTED = {
    "research/NARAYANAN_01_ROUND41.md":
        "eabf5ca56abac195a0f892ba3815f2f57e06f43dd434571d821f1c736f3ca216",
    "audit/narayanan01/round41/GLOBAL_STRUCTURE.md":
        "860e02b6ecba736140c9992e8dee9f596968ed682bbd2a046719cb2da3f5045e",
    "audit/narayanan01/round41/INTERFACE67.md":
        "036351baa3f2a3ba3d32aa9ca93bb2dd756872a8254b3e319503fb4a4e263650",
    "audit/narayanan01/round41/MIXED_DOMAIN.md":
        "cdd00297f4444c01913f32f71277dfab99fe9b7c05835d1745fe06fda03f2d84",
    "audit/narayanan01/round41/MIXED_DIAGNOSTIC_REVIEW.md":
        "d554061ba2afa448d4a9c36fec8da2ffea47aee14579751feb056572eb83f440",
    "audit/narayanan01/round41/MIXED_diagnostic.py":
        "9190e19f6b5ca9b0b37f23458189892651440d9d38e08f3ef4d3dfb03c82b898",
    "audit/narayanan01/round41/MIXED_results.json":
        "0d12aa21d4b48e210d677fcd2d54521eefc6126bb682488b5747c8f4b7bce8a7",
    "audit/narayanan01/round41/MIXED_execution.json":
        "c2e6811847207849ffe20be3157f86fcbcbcd41214965c0b3f948754c8c5011c",
    "audit/narayanan01/round41/REVIEWED_MANUSCRIPT_v1.md":
        "d44b884f21b79132f3ca45e839f7beb6f28476ff7b3da259c04a4575e0b67fa7",
    "audit/narayanan01/round41/FRESH_CAPACITY_SHA256SUMS.txt":
        "44738acb1709dfeb1a10fc49ca5dd7169e40ccf3030a6101a8c87efca5e215bc",
    "audit/narayanan01/round41/FRESH_CAPACITY_REVIEW.md":
        "185f893a3d335932e1e9948915ec587d558d6242cd109f50a1fde7986bc6d942",
    "Narayanan01.lean":
        "7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9",
}
def dg(data):
    return sha256(data).hexdigest()
def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)

verified = {}
for path, expected in EXPECTED.items():
    actual = dg((ROOT / path).read_bytes())
    assert actual == expected, (path, actual, expected)
    verified[path] = actual

protected = [
    "Main.lean", "Narayanan01.lean", "lakefile.lean", "lean-toolchain",
    "lake-manifest.json", ".github/workflows/lean.yml",
]
for path in protected:
    assert (ROOT / path).read_bytes() == git("show", BASE + ":" + path), path
prior_handoff = git("show", BASE + ":HANDOFF.md")
assert (ROOT / "HANDOFF.md").read_bytes().endswith(prior_handoff.split(b"\n", 1)[1])

allowed = {"HANDOFF.md", "research/NARAYANAN_01_STATUS.md",
           "research/NARAYANAN_01_ROUND41.md"}
changed = set(git("diff", BASE, "--name-only").decode().splitlines())
changed.update(git("ls-files", "--others", "--exclude-standard").decode().splitlines())
assert all(x in allowed or x.startswith("audit/narayanan01/round41/") for x in changed), changed

format_findings = []
link_findings = []
docs = [ROOT / "HANDOFF.md", ROOT / "research/NARAYANAN_01_STATUS.md",
        ROOT / "research/NARAYANAN_01_ROUND41.md",
        AUDIT / "README.md", AUDIT / "ISSUE_AUDIT.md"]
for path in docs:
    b = path.read_bytes()
    if any(x < 32 and x not in (9, 10) for x in b):
        format_findings.append([str(path.relative_to(ROOT)), "control"])
    if bytes((92, 96)) in b:
        format_findings.append([str(path.relative_to(ROOT)), "escaped_backtick"])
    if b"\\n- " in b:
        format_findings.append([str(path.relative_to(ROOT)), "literal_newline_bullet"])
    if path.name in {"README.md", "ISSUE_AUDIT.md", "NARAYANAN_01_ROUND41.md"}:
        for target in re.findall(r"\]\(([^)]+)\)", b.decode()):
            if "://" in target or target.startswith("#"):
                continue
            target = target.split("#", 1)[0]
            if not (path.parent / target).exists():
                link_findings.append([str(path.relative_to(ROOT)), target])
assert not format_findings, format_findings
assert not link_findings, link_findings

# Exact endpoint controls; symbolic inequalities are proved in the manuscript.
q = 28
global_margin = Q(6*q-44, 2*(7*q-1)) - Q(2, 21)
interface7_margin = Q(6*q-14, 2*(7*q-1)) - Q(2, 21)
assert global_margin == Q(304, 1365)
assert interface7_margin == Q(409, 1365)
assert 1 - global_margin/4 == Q(1289, 1365)
assert 1 - interface7_margin/4 == Q(5051, 5460)
assert 1 - Q(17, 42)/4 == Q(151, 168)
assert 6 - 2*Q(2, 7) == Q(38, 7)
# d/dq of (49q-c)/(21(7q-1)) has numerator 7c-49 > 0
# for c=460 and c=145; this is an exact polynomial-coefficient check.
assert 7*460-49 > 0 and 7*145-49 > 0
assert 49*28-460 > 0 and 49*28-145 > 0
assert 18*36-284 > 0 and 36 >= 32

execution = json.loads((AUDIT / "MIXED_execution.json").read_text())
assert execution["exit_code"] == 0
assert execution["script_sha256"] == dg((AUDIT / "MIXED_diagnostic.py").read_bytes())
assert execution["results_sha256"] == dg((AUDIT / "MIXED_results.json").read_bytes())
for key, name in [("stdout_sha256", "MIXED_stdout.txt"),
                  ("stderr_sha256", "MIXED_stderr.txt")]:
    assert execution[key] == dg((AUDIT / name).read_bytes())
assert not (AUDIT / "MIXED_stderr.txt").read_bytes()
reproduction = json.loads((AUDIT / "ROOT_REPRODUCTION.json").read_text())
assert reproduction["exit_code"] == 0 and reproduction["original_result_unchanged"]
assert reproduction["stdout"] == (AUDIT / "MIXED_stdout.txt").read_text()
assert reproduction["stderr"] == ""

fresh_global = json.loads((AUDIT / "FRESH_GLOBAL_FREEZE.json").read_text())
assert fresh_global["accepted_manuscript_sha256"] == EXPECTED["research/NARAYANAN_01_ROUND41.md"]
for entry in fresh_global["files"]:
    b = (AUDIT / entry["file"]).read_bytes()
    assert len(b) == entry["bytes"] and dg(b) == entry["sha256"], entry
storage = json.loads((AUDIT / "FRESH_GLOBAL_results_storage.json").read_text())
archive = (AUDIT / storage["archive"]).read_bytes()
original = gzip.decompress(archive)
compact = (AUDIT / "FRESH_GLOBAL_results.json").read_bytes()
assert dg(archive) == storage["archive_sha256"]
assert len(original) == storage["execution_original_bytes"]
assert dg(original) == storage["execution_original_sha256"]
assert len(compact) == storage["published_compact_bytes"]
assert dg(compact) == storage["published_compact_sha256"]
assert json.loads(original) == json.loads(compact)
def without_external_whitespace(b):
    result = bytearray()
    in_string = escaped = False
    for x in b:
        if in_string:
            result.append(x)
            if escaped:
                escaped = False
            elif x == 92:
                escaped = True
            elif x == 34:
                in_string = False
        elif x == 34:
            in_string = True
            result.append(x)
        elif x not in (9, 10, 13, 32):
            result.append(x)
    assert not in_string
    return bytes(result)
assert without_external_whitespace(original) == without_external_whitespace(compact)
for run, source in [(1, "FRESH_GLOBAL_check_v1.py"), (2, "FRESH_GLOBAL_check.py")]:
    meta = json.loads((AUDIT / f"FRESH_GLOBAL_run{run}.json").read_text())
    assert meta["exit_code"] == 0
    assert meta["script_sha256"] == dg((AUDIT / source).read_bytes())
    for suffix in ("stdout", "stderr"):
        b = (AUDIT / f"FRESH_GLOBAL_run{run}.{suffix}").read_bytes()
        assert meta[suffix + "_sha256"] == dg(b)
        if suffix == "stderr":
            assert not b

capacity_manifest = (AUDIT / "FRESH_CAPACITY_SHA256SUMS.txt").read_text().splitlines()
assert len(capacity_manifest) == 4
for line in capacity_manifest:
    expected, path = line.split("  ", 1)
    assert path.startswith("audit/narayanan01/round41/FRESH_CAPACITY_")
    assert dg((ROOT / path).read_bytes()) == expected, path
capacity_log = json.loads((AUDIT / "FRESH_CAPACITY_RUN.log").read_text())
assert capacity_log["status"] == "PASS"
assert len(capacity_log["fixtures"]) == 5
capacity_record = (AUDIT / "FRESH_CAPACITY_EXECUTION.md").read_text()
assert "exit code **0**" in capacity_record
assert EXPECTED["research/NARAYANAN_01_ROUND41.md"] in capacity_record
for path, expected in capacity_log["input_sha256"].items():
    assert dg((ROOT / path).read_bytes()) == expected, path

initial = json.loads((AUDIT / "issues_initial_snapshot.json").read_text())
final = json.loads((AUDIT / "prepublication_readback.json").read_text())
assert [x["issue"]["issue_number"] for x in initial["issues"]] == list(range(20, 27))
for a, b in zip(initial["issues"], final["issues"], strict=True):
    assert a["issue"]["body"] == b["issue"]["body"]
    assert not a["comments"] and not b["comments"]
assert max(x["number"] for x in final["inventory"]) == 26
assert all(x["status"] == "fulfilled" for x in final["checks"])
pr5 = final["pr5"]
assert pr5["draft"] and pr5["state"] == "open" and not pr5["merged"]
assert pr5["base_sha"] == "f82d7321cad795548e12c22adcfe503092250e91"
assert pr5["head_sha"] == "e9800af1bcff47dffb8afcf181f580f859370f96"

manifest_count = None
if "--manifest" in sys.argv:
    entries = (AUDIT / "SHA256SUMS").read_text().splitlines()
    for line in entries:
        expected, path = line.split("  ", 1)
        assert dg((ROOT / path).read_bytes()) == expected, path
    manifest_count = len(entries)

result = {
    "scope": "Mechanical delivery, named exact controls and recorded execution checks; not an infinite proof.",
    "base": BASE, "frozen_hashes_verified": verified,
    "protected_files_unchanged": protected,
    "prior_handoff_body_byte_preserved": True,
    "allowed_changed_paths_only": True,
    "format_findings": format_findings, "local_link_findings": link_findings,
    "exact_margin_controls": {
        "global_q28": str(global_margin),
        "interface7_q28": str(interface7_margin),
        "nonport_load_bound": "1289/1365",
        "interface6_load_bound": "151/168",
        "interface7_nonport_load_bound": "5051/5460",
        "ports_only_margin_in_w_units": "38/7",
    },
    "author_execution_and_root_reproduction_valid": True,
    "fresh_global_manifest_and_accepted_main_verified": True,
    "fresh_global_executed_bytes_preserved_lossless_compaction": True,
    "fresh_capacity_frozen_manifest_execution_and_inputs_verified": True,
    "issue_refresh_unchanged_no_comments_or_new_items": True,
    "prepublication_pr5_protected": True,
    "Lean_Lake_CI_run": False,
    "current_manifest_entries": manifest_count,
}
if "--record" in sys.argv:
    assert "--manifest" not in sys.argv
    (AUDIT / "integrity_checks.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
