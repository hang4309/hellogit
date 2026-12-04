#!/usr/bin/env python3
"""Mechanical ROUND43 delivery audit, not a finite substitute for proof."""
from datetime import datetime, timezone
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
BASE = "fa73944d2d500d151fa66d23f19114366a836f60"
MAIN_HASH = "63806bbe6360e949afab8773eed42c1dfa5e3e40a81d93d83996af8bc47ee7a2"
FROZEN = {
    "COMMON_FLOW.md": "a77271092bd0c978a3970f15fe70d80f6922e31ec5bb74b1d0ad1c6ea64711b2",
    "SIGNATURES.md": "cb7436d7c5501c6d9b5f5db5700b656143e25cb6b25e0fc2ee2a9f02457762b3",
    "SIGNATURES_ERRATUM.md": "435aeba0cbad3bbe67a3a889c32a571d1bae69db3cdb52ba6b573d4917d9df24",
    "SIGNATURES_SHA256SUMS.txt": "41b108b7816205773d056b1b6c346f28319131de94bdd9357532e7c8d3fb83b1",
    "WITNESS_ANALYSIS.md": "77df0314d2001118fb555929dd3267236604ced37557884850863c14fd9bbf0b",
    "WITNESS_SHA256SUMS.txt": "46f6c7eac5845bd5641a8e6178cad12bcc4b26fe58b671da847b52d5b071fb22",
    "CROSS_SHARED_ANALYSIS.md": "694664ead2fdc3f125272300dde3cb9a84af6fddbe731df8be0ceda73abf8996",
    "CROSS_SHARED_SHA256SUMS.txt": "060d7fa64afbb7a836f3462c5264f121c664f5c2a1f9c76871606b73fb8a535a",
    "FRESH_STRUCTURE_REPORT.md": "3277697010dea0cc2211f937ad89881bbee242ec7beaca31db532cc07a6c201a",
    "FRESH_STRUCTURE_SHA256SUMS.txt": "11774567f68f30783222228b51347da55f41dd083ab41f66b6ced6f342c0a86f",
    "FRESH_WITNESS_REVIEW.md": "de7fe779199d6791d343f006a73250ef49f42c5d698562531e60650834b45619",
    "FRESH_WITNESS_SHA256SUMS.txt": "7a9cb0f56e8aa8266eb603e9c0477a9ed41d4c1560a3cbf73b0095592b881d07",
    "FRESH_WITNESS_CROSS_REVIEW.md": "ae4f19df98bf38910b9852f1bf77a361063f14ab3ec392e314687b4a803ff577",
    "FRESH_WITNESS_INTEGRATION_REVIEW.md": "669d0268df2ae5e222271277fc7503cc7175ef31a3df9785eafb165a390fb4f5",
    "FRESH_WITNESS_INTEGRATION_GATE.json": "1aa91098dfcf1a49dcaee8c550e111fa4e48fd30972db896420918216f658d7c",
    "FRESH_WITNESS_CROSS_SHA256SUMS.txt": "06e40c68ce8261dc82aa24fdbf2437f6eecd8301f5cc768212dad2beff519be1",
}


def digest(data):
    return sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def read(name):
    return json.loads((AUDIT / name).read_text())


def verify_manifest(name):
    lines = (AUDIT / name).read_text().splitlines()
    for line in lines:
        expected, path = line.split("  ", 1)
        base = ROOT if name == "SHA256SUMS" or "/" in path else AUDIT
        assert digest((base / path).read_bytes()) == expected, (name, path)
    return len(lines)


def raw_gzip_hash(path):
    h = sha256()
    size = 0
    with gzip.open(path, "rb") as f:
        while chunk := f.read(1024 * 1024):
            h.update(chunk)
            size += len(chunk)
    return h.hexdigest(), size


verified = {"research/NARAYANAN_01_ROUND43.md": MAIN_HASH}
assert digest((ROOT / "research/NARAYANAN_01_ROUND43.md").read_bytes()) == MAIN_HASH
for name, expected in FROZEN.items():
    assert digest((AUDIT / name).read_bytes()) == expected, name
    verified[str((AUDIT / name).relative_to(ROOT))] = expected
manifest_counts = {name: verify_manifest(name) for name in FROZEN if name.endswith("SHA256SUMS.txt")}

protected = ["Main.lean", "Narayanan01.lean", "lakefile.lean", "lean-toolchain",
             "lake-manifest.json", ".github/workflows/lean.yml"]
for path in protected:
    assert (ROOT / path).read_bytes() == git("show", BASE + ":" + path), path
prior_handoff = git("show", BASE + ":HANDOFF.md")
assert (ROOT / "HANDOFF.md").read_bytes().endswith(prior_handoff.split(b"\n", 1)[1])
allowed = {"HANDOFF.md", "research/NARAYANAN_01_STATUS.md", "research/NARAYANAN_01_ROUND43.md"}
changed = set(git("diff", BASE, "--name-only").decode().splitlines())
changed.update(git("ls-files", "--others", "--exclude-standard").decode().splitlines())
assert all(p in allowed or p.startswith("audit/narayanan01/round43/") for p in changed), changed

format_findings, link_findings = [], []
docs = [ROOT / p for p in allowed] + [AUDIT / "README.md", AUDIT / "ISSUE_AUDIT.md",
                                     AUDIT / "SIGNATURES_ERRATUM.md"]
for path in docs:
    data = path.read_bytes()
    if any(x < 32 and x not in (9, 10) for x in data):
        format_findings.append([str(path.relative_to(ROOT)), "control byte"])
    if bytes((92, 96)) in data or b"\\n- " in data:
        format_findings.append([str(path.relative_to(ROOT)), "escaped Markdown"])
    if path.name not in {"HANDOFF.md", "NARAYANAN_01_STATUS.md"}:
        for target in re.findall(r"\]\(([^)]+)\)", data.decode()):
            if "://" in target or target.startswith("#"):
                continue
            target = target.split("#", 1)[0]
            if target == "SHA256SUMS" and "--manifest" not in sys.argv:
                continue  # The final exact staged-byte seal is made after this record.
            if not (path.parent / target).exists():
                link_findings.append([str(path.relative_to(ROOT)), target])
assert not format_findings, format_findings
assert not link_findings, link_findings

# Check the actual recorded executable versions; do not rerun mathematical fixtures.
for prefix in ("SIGNATURES", "WITNESS", "CROSS_SHARED"):
    execution = read(prefix + "_execution.json")
    assert execution["exit_code"] == 0
    if "sha256" in execution:
        for name, expected in execution["sha256"].items():
            assert digest((AUDIT / name).read_bytes()) == expected, name
        assert not (AUDIT / (prefix + "_stderr.txt")).read_bytes()
        continue
    code = "SIGNATURES_check.py" if prefix == "SIGNATURES" else prefix + "_diagnostic.py"
    assert execution["script_sha256"] == digest((AUDIT / code).read_bytes())
    for stream in ("stdout", "stderr"):
        assert execution[stream + "_sha256"] == digest((AUDIT / (prefix + "_" + stream + ".txt")).read_bytes())
    assert not (AUDIT / (prefix + "_stderr.txt")).read_bytes()
    result_hash = execution.get("result_sha256", execution.get("results_sha256"))
    if result_hash:
        assert result_hash == digest((AUDIT / (prefix + "_results.json")).read_bytes())

for prefix, code, expected_exit in [
    ("FRESH_STRUCTURE_attempt1", "FRESH_STRUCTURE_attempt1_check.py", 1),
    ("FRESH_STRUCTURE", "FRESH_STRUCTURE_check.py", 0),
]:
    execution = read(prefix + "_execution.json")
    assert execution["exit_code"] == expected_exit
    assert execution["script_sha256"] == digest((AUDIT / code).read_bytes())
    for stream in ("stdout", "stderr"):
        assert execution[stream + "_sha256"] == digest((AUDIT / (prefix + "_" + stream + ".txt")).read_bytes())
assert b"assert positive_increments > 0" in (AUDIT / "FRESH_STRUCTURE_attempt1_stderr.txt").read_bytes()
assert not (AUDIT / "FRESH_STRUCTURE_stderr.txt").read_bytes()
structure = read("FRESH_STRUCTURE_stdout.txt")
assert structure["columns_with_actual_positive_restoration"] == 9
assert structure["named_chain"]["cross_source_actual_legal_edge"]
assert not structure["named_chain"]["cross_source_selected_edge"]

gzip_records = {}
for prefix in ("FRESH_WITNESS", "FRESH_WITNESS_CROSS"):
    execution = read(prefix + "_execution.json")
    assert execution["exit_code"] == 0 and execution["execution_count"] == 1
    for name, expected in execution["input_and_code_sha256"].items():
        assert digest((ROOT / name).read_bytes()) == expected, name
    for name, expected in execution["output_sha256"].items():
        path = ROOT / name
        if path.exists():
            actual = digest(path.read_bytes())
        else:
            assert name.endswith("FRESH_WITNESS_results.json")
            actual, _ = raw_gzip_hash(Path(str(path) + ".gz"))
        assert actual == expected, name
    assert not (AUDIT / (prefix + "_stderr.txt")).read_bytes()
    raw_hash, raw_size = raw_gzip_hash(AUDIT / (prefix + "_results.json.gz"))
    if prefix == "FRESH_WITNESS":
        pack = read("FRESH_WITNESS_packaging.json")
        assert raw_hash == pack["raw_sha256"] and raw_size == pack["raw_bytes"]
        assert pack["decompressed_bytes_verified_identical"]
    else:
        assert raw_hash == execution["raw_result_sha256"] and raw_size == execution["raw_result_bytes"]
        assert execution["original_seal_verified_before_and_after"]
    gzip_records[prefix] = {"raw_sha256": raw_hash, "raw_bytes": raw_size}

reproduction = read("ROOT_REPRODUCTION.json")
assert reproduction["exit_code"] == 0 and reproduction["stderr"] == ""
for k in ("script_copy_byte_identical", "frozen_original_script_unchanged",
          "result_byte_identical", "stdout_agrees_except_output_path"):
    assert reproduction[k], k
assert reproduction["script_sha256"] == digest((AUDIT / "WITNESS_diagnostic.py").read_bytes())
assert reproduction["result_sha256"] == digest((AUDIT / "WITNESS_results.json").read_bytes())

# Compare separately executed author and independent exact numerical records.
author = read("WITNESS_stdout.txt")
cross = read("CROSS_SHARED_stdout.txt")
fresh = read("FRESH_WITNESS_stdout.txt")
fresh_cross = read("FRESH_WITNESS_CROSS_stdout.txt")
for oldkey, newkey in [("repair_baseline", "complete_baseline"),
                       ("true_shared_increment", "true_combined_increment"),
                       ("final_load", "final_load"), ("S0", "S_0"),
                       ("SK", "S_K"), ("SW", "S_W")]:
    assert author[oldkey] == fresh["repair"][newkey]
    crosskey = "baseline" if newkey == "complete_baseline" else newkey
    assert cross[oldkey] == fresh_cross[crosskey]
for item, count in ((author, 2), (cross, 4)):
    assert item["marked_rows"] == count
    h, delta = Q(item["repair_baseline"]), Q(item["true_shared_increment"])
    assert h + delta == Q(item["final_load"]) < 1
    assert h + sum(Q(item[k]) for k in ("S0", "SK", "SW")) == 1
    assert 0 < delta < Q(item["S0"])
    assert item["qualified_channels"][1:] == [80] * 6
assert all(Q(x) < 2 for x in author["group_residuals"])
assert fresh["groups"]["b"]["whole_group_direct_residual"] == author["group_residuals"][0]
assert fresh["groups"]["c"]["whole_group_direct_residual"] == author["group_residuals"][1]
assert cross["actual_withdrawal_columns"] == fresh_cross["distinct_actual_withdrawal_columns"] == 8
assert len({x["actual_source_id"] for x in fresh_cross["marked_rows"]}) == 4
assert all(Q(x) > Q(5, 7) for x in cross["pool_loads"])
assert 4 - 6 * Q(2, 7) == Q(16, 7)
assert Q(8 * 40 - 40, 7 * 40) == 1
assert Q(8 * 9 - 52, 9 + 1) == 2

sg = read("FRESH_STRUCTURE_review_gate.json")
assert sg["first_author_read_gate"]["before_read"] and sg["first_main_read_gate"]["before_read"]
for name, record in sg["inputs"].items():
    assert record["match"] and record["expected"] == record["observed"] == digest((ROOT / name).read_bytes())
si = read("FRESH_STRUCTURE_INTEGRATION.json")
assert si["expected_sha256"] == si["observed_sha256"] == MAIN_HASH
assert si["P0"] == si["P1"] == []
assert len(si["P2"]) == 1 and si["P2"][0]["erratum_sha256"] == FROZEN["SIGNATURES_ERRATUM.md"]
wg = read("FRESH_WITNESS_INTEGRATION_GATE.json")
assert wg["reviewed_main_sha256"] == MAIN_HASH and wg["P0_count"] == wg["P1_count"] == 0
assert wg["original_frozen_artifacts_verified_unchanged"] and not wg["author_code_or_results_imported"]
assert wg["additional_graph_orders_executed"] == wg["optional_sweeps"] == 0

initial, refresh = read("issues_initial_snapshot.json"), read("issues_prepublication_refresh.json")
issues = read("ROOT_issue_checks.json")
assert [x["number"] for x in refresh["issues"]] == list(range(20, 27))
for a, b in zip(initial["issues"], refresh["issues"], strict=True):
    assert a["issue"]["body"] == b["issue"]["body"]
    assert a["comments"] == b["comments"] == []
    assert digest(b["issue"]["body"].encode()) == issues["body_sha256"][str(b["number"])]
assert max(x["issue_number"] for x in refresh["inventory"]) == 26
refs, pr5 = refresh["protected_refs"], refresh["pr5"]
assert refs["research"]["object"]["sha"] == BASE
assert refs["main"]["object"]["sha"] == "f82d7321cad795548e12c22adcfe503092250e91"
assert refs["crim"]["object"]["sha"] == "e9800af1bcff47dffb8afcf181f580f859370f96"
assert pr5["draft"] and pr5["state"] == "open" and not pr5["merged"]
assert pr5["base_sha"] == refs["main"]["object"]["sha"] and pr5["head_sha"] == refs["crim"]["object"]["sha"]
assert issues["issue26_execution"]["exit_code"] == 0
assert issues["issue26"]["old_K"] == "73/3" and issues["issue26"]["collision_mass"] == "1/3"
assert not issues["mutable_format_findings"] and issues["Lean_Lake_CI_run"] is False

current_manifest = verify_manifest("SHA256SUMS") if "--manifest" in sys.argv else None
result = {
    "recorded_utc": datetime.now(timezone.utc).isoformat(),
    "scope": "Delivery integrity and exact named controls; not an infinite-proof claim.",
    "base": BASE, "frozen_hashes_verified": verified,
    "frozen_manifest_entries": manifest_counts,
    "protected_files_unchanged": protected,
    "prior_handoff_body_byte_preserved": True, "allowed_changed_paths_only": True,
    "format_findings": format_findings, "local_link_findings": link_findings,
    "executed_versions_and_original_failed_attempt_verified": True,
    "independent_raw_gzip_records": gzip_records,
    "author_independent_exact_witness_values_agree": True,
    "root_exact_script_reproduction_verified": True,
    "one_dual_row_versus_four_distinct_rows_verified": True,
    "full_main_integration_gates_verified": True,
    "companion_note_precision_erratum_verified": True,
    "issues_20_through_26_unchanged_no_comments_latest_26": True,
    "protected_prepublication_refs_and_pr5_verified": True,
    "Lean_Lake_CI_run": False, "current_manifest_entries": current_manifest,
}
if "--record" in sys.argv:
    assert "--manifest" not in sys.argv
    (AUDIT / "integrity_checks.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
