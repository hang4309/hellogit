#!/usr/bin/env python3
"""Mechanical ROUND42 delivery audit; no Lean or infinite-proof claim."""
from datetime import datetime, timezone
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
AUDIT = Path(__file__).resolve().parent
BASE = "0d10ff732e4351c090033745587fd3d29cb30382"
MAIN_HASH = "b33a84ff63b0e24e5435886edbce99b60e31be06403e00bd2957a504eb819473"
EXPECTED = {
    "research/NARAYANAN_01_ROUND42.md": MAIN_HASH,
    "audit/narayanan01/round42/DENSE_FAMILY.md":
        "b1a50b567b472785dc004134e49c20136b6fc26e27bcbffddf2fe4029d7c6d7e",
    "audit/narayanan01/round42/SLOT_CAPACITY.md":
        "1dc26f030b7116ef181c747185e974b0c9a608b09c87a3ffbad4f91abd3c98bc",
    "audit/narayanan01/round42/WITNESS_ANALYSIS.md":
        "4219d9b748161a6c4f889e139a108196737dd7a9c387afb7f1212ba685c951b7",
    "audit/narayanan01/round42/WITNESS_SHA256SUMS.txt":
        "ce7bdc1d03223c422b1faa74bef8230e465f8e6d0767727e72e57179aca4942e",
    "audit/narayanan01/round42/FRESH_GLOBAL_REPORT.md":
        "05972f2a0bdcf9fc7c9e59409c30c86aeab2c06791f805ef8c2de4f5301f0329",
    "audit/narayanan01/round42/FRESH_GLOBAL_SHA256SUMS.txt":
        "ebd76dfa0dd75df4dd608ebb9f5b5a95993d7794098ecd627dfbef2650fce1e2",
    "audit/narayanan01/round42/FRESH_CAPACITY_REPORT.md":
        "02aaf5aecfdc98745a1322623d590d18ef02d9aeffbe6be2dcf5d0cc060aaa98",
    "audit/narayanan01/round42/FRESH_CAPACITY_SHA256SUMS.txt":
        "46c7ee4936c5ef2f4b2374cea63347131616f53b3638438155ff4798a0b1293e",
    "Narayanan01.lean":
        "7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9",
}


def digest(data):
    return sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def read(name):
    return json.loads((AUDIT / name).read_text())


def verify_manifest(name, base):
    lines = (AUDIT / name).read_text().splitlines()
    for line in lines:
        expected, path = line.split("  ", 1)
        assert digest((base / path).read_bytes()) == expected, (name, path)
    return len(lines)


verified = {}
for path, expected in EXPECTED.items():
    actual = digest((ROOT / path).read_bytes())
    assert actual == expected, (path, actual, expected)
    verified[path] = actual

manifest_counts = {
    "author": verify_manifest("WITNESS_SHA256SUMS.txt", ROOT),
    "fresh_global": verify_manifest("FRESH_GLOBAL_SHA256SUMS.txt", AUDIT),
    "fresh_capacity": verify_manifest("FRESH_CAPACITY_SHA256SUMS.txt", ROOT),
}

protected = [
    "Main.lean", "Narayanan01.lean", "lakefile.lean", "lean-toolchain",
    "lake-manifest.json", ".github/workflows/lean.yml",
]
for path in protected:
    assert (ROOT / path).read_bytes() == git("show", BASE + ":" + path), path
prior_handoff = git("show", BASE + ":HANDOFF.md")
assert (ROOT / "HANDOFF.md").read_bytes().endswith(prior_handoff.split(b"\n", 1)[1])

allowed = {"HANDOFF.md", "research/NARAYANAN_01_STATUS.md",
           "research/NARAYANAN_01_ROUND42.md"}
changed = set(git("diff", BASE, "--name-only").decode().splitlines())
changed.update(git("ls-files", "--others", "--exclude-standard").decode().splitlines())
assert all(x in allowed or x.startswith("audit/narayanan01/round42/") for x in changed), changed

format_findings = []
link_findings = []
docs = [ROOT / "HANDOFF.md", ROOT / "research/NARAYANAN_01_STATUS.md",
        ROOT / "research/NARAYANAN_01_ROUND42.md",
        AUDIT / "README.md", AUDIT / "ISSUE_AUDIT.md"]
for path in docs:
    data = path.read_bytes()
    if any(x < 32 and x not in (9, 10) for x in data):
        format_findings.append([str(path.relative_to(ROOT)), "control"])
    if bytes((92, 96)) in data:
        format_findings.append([str(path.relative_to(ROOT)), "escaped_backtick"])
    if b"\\n- " in data:
        format_findings.append([str(path.relative_to(ROOT)), "literal_newline_bullet"])
    if path.name in {"README.md", "ISSUE_AUDIT.md", "NARAYANAN_01_ROUND42.md"}:
        for target in re.findall(r"\]\(([^)]+)\)", data.decode()):
            if "://" in target or target.startswith("#"):
                continue
            target = target.split("#", 1)[0]
            if not (path.parent / target).exists():
                link_findings.append([str(path.relative_to(ROOT)), target])
assert not format_findings, format_findings
assert not link_findings, link_findings

# Exact named/endpoint controls only. The manuscript supplies symbolic proofs.
j = 7 * 128 - 158
phi = Q(1167, 370) + Q(1, 2 * (j - 1))
small = Q(103, 144)
giant_lower = Q(2 * j - 52, 16 * (j - 1))
assert j == 738 and Q(14, 5) < phi < Q(16, 5)
assert small + giant_lower >= Q(4, 5)
assert 29 * j >= 2279 and Q(4) - Q(54, j - 1) > Q(16, 5)
assert (Q(4, 5) + Q(2, 7) - 1) / Q(4, 5) == Q(3, 28)
assert 2 * Q(3, 28) / 64 == Q(3, 896)
assert 6 / ((j - 1) * phi) == Q(555, 215066)
assert 6 / ((j - 1) * phi) < Q(2, 737) < Q(3, 896)
assert Q(11, 37) - Q(2, 7) == Q(3, 259)
assert 11 * Q(1, 2368) - Q(1, 224) == Q(3, 16576)
assert 4 * (1 - Q(2, 5)) > 0 and 4 - 2 * Q(2, 5) > 0
phi28 = Q(1167, 370) + Q(1, 2 * (7 * 28 - 159))
assert Q(14, 5) < phi28 < Q(16, 5)

author = read("WITNESS_execution.json")
assert author["exit_code"] == 0 and author["script_unchanged"]
for key, name in [
    ("script_sha256", "WITNESS_diagnostic.py"),
    ("results_sha256", "WITNESS_results.json"),
    ("stdout_sha256", "WITNESS_stdout.txt"),
    ("stderr_sha256", "WITNESS_stderr.txt"),
]:
    assert author[key] == digest((AUDIT / name).read_bytes()), name
assert not (AUDIT / "WITNESS_stderr.txt").read_bytes()
reproduction = read("ROOT_REPRODUCTION.json")
assert reproduction["exit_code"] == 0 and reproduction["stderr"] == ""
for key in ["script_copy_byte_identical", "frozen_original_script_unchanged",
            "result_byte_identical", "stdout_agrees_except_output_path"]:
    assert reproduction[key], key
assert reproduction["script_sha256"] == author["script_sha256"]
assert reproduction["result_sha256"] == author["results_sha256"]
author_stdout = json.loads((AUDIT / "WITNESS_stdout.txt").read_text())
root_stdout = json.loads(reproduction["stdout"])
del author_stdout["output"]
del root_stdout["output"]
assert author_stdout == root_stdout

cert = read("WITNESS_certificate.json")
assert cert["input_results_sha256"] == author["results_sha256"]
delta = Q(cert["true_combined_increment"])
assert Q(555, 215066) < delta
assert Q(author_stdout["repair_baseline"]) + delta < 1
assert Q(author_stdout["whole_group_direct_residual"]) < 2
assert len(cert["actual_channels"]) == 6
assert all(c["qualified_actual_directions"] > 0 for c in cert["actual_channels"])
assert Q(cert["actual_C6_original_K_exclusion_deficit"]) > delta
assert Q(cert["22_distinct_occupied_slots_capacity"]) > delta

for kind, record, hash_key in [
    ("GLOBAL", "FRESH_GLOBAL_execution.json", "sha256"),
    ("CAPACITY", "FRESH_CAPACITY_execution.json", "artifact_sha256"),
]:
    run = read(record)
    assert run["exit_code"] == 0, record
    for name, expected in run[hash_key].items():
        assert digest((AUDIT / name).read_bytes()) == expected, name
    assert not (AUDIT / f"FRESH_{kind}_stderr.txt").read_bytes()
    result = read(f"FRESH_{kind}_results.json")
    for path, expected in result["input_sha256"].items():
        assert digest((ROOT / path).read_bytes()) == expected, path

global_gate = read("FRESH_GLOBAL_review_gate.json")
assert global_gate["input_sha256"]["research/NARAYANAN_01_ROUND42.md"] == MAIN_HASH
for path, expected in global_gate["input_sha256"].items():
    assert digest((ROOT / path).read_bytes()) == expected, path
assert global_gate["final_main_hash_verified_before_content_review"]
assert global_gate["final_main_read_in_full"]
capacity_gate = read("FRESH_CAPACITY_INTEGRATION.json")
assert capacity_gate["main_sha256"] == MAIN_HASH
assert capacity_gate["main_read_only_after_matching_hash"]
assert capacity_gate["decision"] == {"P0": [], "P1": [], "P2": []}

initial = read("issues_initial_snapshot.json")
refresh = read("issues_prepublication_refresh.json")
assert [x["issue"]["issue_number"] for x in initial["issues"]] == list(range(20, 27))
assert [x["number"] for x in refresh["issues"]] == list(range(20, 27))
issue_control = read("ROOT_issue_checks.json")
for a, b in zip(initial["issues"], refresh["issues"], strict=True):
    assert a["issue"]["body"] == b["issue"]["body"]
    assert a["comments"] == b["comments"] == []
    assert digest(b["issue"]["body"].encode()) == issue_control["body_sha256"][str(b["number"])]
assert max(x["issue_number"] for x in refresh["inventory"]) == 26
refs = refresh["protected_refs"]
assert refs["research"]["object"]["sha"] == BASE
assert refs["main"]["object"]["sha"] == "f82d7321cad795548e12c22adcfe503092250e91"
assert refs["crim"]["object"]["sha"] == "e9800af1bcff47dffb8afcf181f580f859370f96"
pr5 = refresh["pr5"]
assert pr5["draft"] and pr5["state"] == "open" and not pr5["merged"]
assert pr5["base_sha"] == refs["main"]["object"]["sha"]
assert pr5["head_sha"] == refs["crim"]["object"]["sha"]
assert issue_control["issue26_execution"]["exit_code"] == 0
assert issue_control["issue26"]["old_K"] == "73/3"
assert issue_control["issue26"]["collision_mass"] == "1/3"
assert not issue_control["mutable_format_findings"]
assert issue_control["Lean_Lake_CI_run"] is False

current_manifest = None
if "--manifest" in sys.argv:
    current_manifest = verify_manifest("SHA256SUMS", ROOT)

result = {
    "recorded_utc": datetime.now(timezone.utc).isoformat(),
    "scope": "Mechanical delivery and named exact controls, not an infinite proof.",
    "base": BASE,
    "frozen_hashes_verified": verified,
    "frozen_manifest_entries": manifest_counts,
    "protected_files_unchanged": protected,
    "prior_handoff_body_byte_preserved": True,
    "allowed_changed_paths_only": True,
    "format_findings": format_findings,
    "local_link_findings": link_findings,
    "exact_controls": {
        "q128_Phi": str(phi), "pool_lower": str(small + giant_lower),
        "true_increment_lower": "3/896", "exact_S0": "555/215066",
        "occupied_slot_margin_in_w6_units": "3/259",
        "occupied_slot_margin_in_normalized_units": "3/16576",
        "q28_Phi": str(phi28),
    },
    "author_execution_and_separate_root_reproduction_verified": True,
    "fresh_executed_bytes_and_final_main_gates_verified": True,
    "all_six_named_channels_positive_and_both_certificates_sufficient": True,
    "issue_bodies_unchanged_and_no_comments_or_new_items": True,
    "protected_prepublication_refs_and_pr5_verified": True,
    "Lean_Lake_CI_run": False,
    "current_manifest_entries": current_manifest,
}
if "--record" in sys.argv:
    assert "--manifest" not in sys.argv
    (AUDIT / "integrity_checks.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
