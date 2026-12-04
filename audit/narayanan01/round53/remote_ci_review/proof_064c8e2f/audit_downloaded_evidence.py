#!/usr/bin/env python3
"""Read-only audit of downloaded R53 evidence; no Lean or scientific-control reruns.

Writes only this audit directory. The one subprocess executing Python is the
unchanged frozen output parser, applied to already downloaded compiler output.
"""
from __future__ import annotations

import base64
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import sys
import zipfile

B = Path(__file__).resolve().parent
ROOT = B.parents[4]
S = B / "source_readback"
P = S / "published"
F = B / "artifact/narayanan-r53-fresh"
C = B / "artifact/narayanan-r53-controls"
R53 = Path("audit/narayanan01/round53")
FC = R53 / "formal_contract"
TARGET = "064c8e2f821043d7bd9194bf02550b9a534144db"
PARENT = "c46bdddfd922fe3d41bb88e7efead29a0cce4806"
TREE = "47b97396ab15c359e5930f11ce185a1fae256be7"
RUN = 47359078702
JOB = 145131387515
ARTIFACT = 15853936624
ZIP_SHA = "339f4ec97fb52de82b9b9f3c5e592e370cd2c6442e2850f0991778a9f3db0df5"
checks: list[dict] = []


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def js(p: Path):
    return json.loads(p.read_text())


def write(name: str, data) -> None:
    (B / name).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def check(name: str, value: bool, detail=None) -> None:
    row = {"check": name, "passed": bool(value)}
    if detail is not None:
        row["details"] = detail
    checks.append(row)


def api(name: str):
    return json.loads(js(B / name)["response"]["structuredContent"]["content"])


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", *args], cwd=ROOT)


# The child readback package is accepted only after its independently handed-off
# checksum and every manifest member have been rehashed by this verifier.
for name, expected in {
    "SHA256SUMS.txt": "680f367db636715c51a05dc0cdc4a62a8ee900365359daf28051f323f62a0269",
    "HANDOFF_SEAL.json": "c9dfb97040c8f39c7edb7cb047e67b85a5d370d22b3fb27fd64f0b9e15193d62",
    "source_bindings.json": "85e6258346a83e9b64ddbb7eddaa21ef2cd832899d0467a4bfa0a4c147a7b900",
}.items():
    check("readback_handoff_hash:" + name, sha(S / name) == expected)
for line in (S / "SHA256SUMS.txt").read_text().splitlines():
    expected, name = line.split("  ", 1)
    check("readback_member:" + name, sha(S / name) == expected)

binding = js(S / "commit_binding.json")
remote_commit = binding["remote"]
check("immutable_commit_parent_tree", remote_commit["sha"] == TARGET
      and remote_commit["tree"]["sha"] == TREE
      and [x["sha"] for x in remote_commit["parents"]] == [PARENT]
      and git("rev-parse", TARGET + "^{tree}").decode().strip() == TREE
      and git("rev-parse", TARGET + "^").decode().strip() == PARENT)
files = js(S / "source_bindings.json")["files"]
check("immutable_source_count", len(files) == 33)
for row in files:
    path = row["path"]
    data = (P / path).read_bytes()
    envelope = js(S / row["envelope_file"])["structuredContent"]
    decoded = base64.b64decode(envelope["content"])
    blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    check("immutable_source_bytes:" + path,
          data == decoded == git("show", TARGET + ":" + path)
          and sha(P / path) == row["remote_sha256"] == row["local_git_show_sha256"]
          and blob == envelope["sha"] == row["remote_git_blob_sha"] == row["local_git_blob_sha"]
          and TARGET in row["source_url"]
          and sha(S / row["envelope_file"]) == row["envelope_sha256"])
    check("prepared_and_frozen_hashes:" + path,
          all(x["expected"] == sha(P / path) and x["passed"]
              for x in row["expected_hash_checks"]))

frozen_lines = (P / FC / "FROZEN_SHA256SUMS.txt").read_text().splitlines()
check("frozen_package_count", len(frozen_lines) == 7)
for line in frozen_lines:
    expected, name = line.split("  ", 1)
    check("original_frozen_file:" + name,
          sha(P / FC / name) == expected == sha(ROOT / FC / name))

run = api("run_poll02.envelope.json")
jobs = api("jobs_poll02.envelope.json")
arts = api("artifacts_poll02.envelope.json")
check("new_R53_run_binding", run["id"] == RUN and run["head_sha"] == TARGET
      and run["head_branch"] == "narayanan-01-20261201"
      and run["path"] == ".github/workflows/narayanan-round53.yml"
      and run["name"] == "Narayanan round 53 core C4 short losses"
      and run["event"] == "push" and run["run_attempt"] == 1
      and (run["status"], run["conclusion"]) == ("completed", "success"))
check("exactly_one_new_R53_job", jobs["total_count"] == len(jobs["jobs"]) == 1)
job = jobs["jobs"][0]
check("new_R53_job_binding", job["id"] == JOB and job["run_id"] == RUN
      and job["head_sha"] == TARGET and job["run_attempt"] == 1
      and job["name"] == "actual-core-c4-column"
      and (job["status"], job["conclusion"]) == ("completed", "success"))
check("ten_job_steps_success", len(job["steps"]) == 10 and all(
    (x["status"], x["conclusion"]) == ("completed", "success") for x in job["steps"]))
check("exactly_one_artifact", arts["total_count"] == len(arts["artifacts"]) == 1)
art = arts["artifacts"][0]
check("artifact_run_binding", art["id"] == ARTIFACT
      and art["name"] == "narayanan-r53-" + TARGET
      and art["workflow_run"]["id"] == RUN
      and art["workflow_run"]["head_sha"] == TARGET and not art["expired"])
zpath = B / f"artifact_{ARTIFACT}.zip"
log = (B / f"job_{JOB}.log").read_text()
check("actual_zip_API_job_digest_binding", sha(zpath) == ZIP_SHA == art["digest"].removeprefix("sha256:")
      and zpath.stat().st_size == art["size_in_bytes"] == 141511
      and f"SHA256 digest of uploaded artifact zip is {ZIP_SHA}" in log
      and f"Final size is 141511 bytes. Artifact ID is {ARTIFACT}" in log)
check("zip_ignored", subprocess.run(["git", "check-ignore", "-q", str(zpath)], cwd=ROOT).returncode == 0)
extraction = js(B / "archive_extraction_receipt.json")
archive_files = {x["path"]: x for x in extraction["files"]}
with zipfile.ZipFile(zpath) as z:
    members = z.infolist()
    names = [x.filename for x in members]
    check("archive_exact_member_inventory", len(members) == len(set(names)) == 64
          and set(names) == set(archive_files)
          and sum(x.file_size for x in members) == 2653287)
    for m in members:
        p = PurePosixPath(m.filename)
        safe = not p.is_absolute() and ".." not in p.parts and not any(c in m.filename for c in ["\\", ":", "\0"])
        safe = safe and p.parts[0] in {"narayanan-r53-fresh", "narayanan-r53-controls"}
        safe = safe and not stat.S_ISLNK(m.external_attr >> 16) and "objects" not in p.parts
        safe = safe and p.suffix not in {".olean", ".ilean", ".pyc"}
        data = z.read(m)
        check("safe_identical_archive_member:" + m.filename,
              safe and data == (B / "artifact" / m.filename).read_bytes()
              and hashlib.sha256(data).hexdigest() == archive_files[m.filename]["sha256"]
              and len(data) == archive_files[m.filename]["bytes"])

fresh = js(F / "receipt.json")
records = fresh["records"]
check("fresh_receipt_head_success", fresh["passed"] and fresh["git_head"] == fresh["git_head_after"] == TARGET
      and fresh["git_head_stable"] and fresh["source_inputs_unchanged_during_run"]
      and fresh["frozen_inputs_unchanged_after"] and fresh["project_objects_initially_empty"])
check("fresh_driver_exact", fresh["runner_sha256"] == sha(P / FC / "run_ci.py")
      == "92ee1285a50558bb314fca18df75db42603c6d43ac93a0fe37b2105a35816abe")
check("freeze_receipt_exact", fresh["freeze_receipt_sha256"] == sha(P / FC / "freeze_receipt.json")
      == "31c8991f3a1eba6033f27bbc093e59541e5adf20464c697af1c2b0c3f4ca0d43")
expected_names = ["00a_lean_discovery", "00b_lean_version", "00c_lean_prefix", "01_r50", "02_r51", "03_r52", "04_r53", "05_definitions", "06_contract", "07_axiom_gate"]
check("ten_actual_fresh_command_records", [x["name"] for x in records] == expected_names)
for r in records:
    name = r["name"]
    check("actual_command_streams:" + name, r == js(F / (name + ".command.json"))
          and r["returncode"] == 0
          and sha(F / (name + ".stdout.txt")) == r["stdout_sha256"]
          and sha(F / (name + ".stderr.txt")) == r["stderr_sha256"]
          and (F / (name + ".stderr.txt")).stat().st_size == 0)
modules = ["Narayanan50CoupledRestoration", "Narayanan51ShiftedRoot", "Narayanan52MixedProfiles", "Narayanan53CoreC4", "IndependentDefinitions", "FrozenContract"]
check("six_fresh_source_compiles", fresh["actual_source_compile_count"] == fresh["successful_source_compile_count"] == 6
      and fresh["expected_project_modules"] == modules
      and fresh["exact_six_objects_present"]
      and set(fresh["fresh_object_sha256"]) == {m + ".olean" for m in modules})
for r, module in zip(records[3:9], modules):
    check("fresh_source_command:" + module,
          r["argv"] == [fresh["lean_binary"], "-o", "/tmp/narayanan-r53-fresh/objects/" + module + ".olean", "/tmp/narayanan-r53-fresh/sources/" + module + ".lean"]
          and r["cwd"] == "/tmp/narayanan-r53-fresh/sources"
          and r["LEAN_PATH"] == fresh["LEAN_PATH"] and r["LEAN_SRC_PATH"] is None)
manifest = js(P / "lake-manifest.json")
pins = {p["name"]: p["rev"] for p in manifest["packages"]}
check("nine_exact_package_pins", len(pins) == len(fresh["dependency_inventory"]) == 9
      and {p["name"]: p["actual_revision"] for p in fresh["dependency_inventory"]} == pins)
for p in fresh["dependency_inventory"]:
    check("dependency_pin_and_no_project_object:" + p["name"], p["expected_revision"] == p["actual_revision"] == pins[p["name"]]
          and p["matches"] and p["unexpected_project_objects"] == [])
path_entries = fresh["LEAN_PATH"].split(":")
check("isolated_fresh_project_search_path", path_entries == ["/tmp/narayanan-r53-fresh/objects"] + fresh["retained_dependency_paths"]
      and not set(path_entries).intersection(fresh["excluded_project_build_paths"])
      and path_entries[1:-1] == [p["build_path"] for p in fresh["dependency_inventory"] if p["build_exists"]]
      and path_entries[-1] == str(PurePosixPath(fresh["lean_binary"]).parents[1] / "lib/lean"))
check("Lean_4_36_exact_version", "version 4.36.0" in fresh["lean_version"]
      and "611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9" in fresh["lean_version"]
      and (F / "00b_lean_version.stdout.txt").read_text().strip() == fresh["lean_version"])
check("four_retained_public_binder_warnings", len(re.findall(
    r"^/tmp/[^\n]+\.lean:\d+:\d+: warning:", (F / "04_r53.stdout.txt").read_text(), re.M)) == 4)
check("fourteen_source_snapshots", len(fresh["snapshot_sha256"]) == len(list((F / "sources").iterdir())) == 14)
for name, expected in fresh["snapshot_sha256"].items():
    source = P / name if (P / name).is_file() else P / FC / name
    check("snapshot_exact_published_bytes:" + name, (F / "sources" / name).read_bytes() == source.read_bytes()
          and sha(source) == expected)
for path, pair in fresh["frozen_input_hashes"].items():
    check("fresh_frozen_input:" + path, pair["expected"] == pair["actual"] == sha(P / path))
check("fresh_frozen_record_copy", fresh["frozen_input_hashes"] == js(F / "frozen_input_hashes.json"))
for path, expected in fresh["input_sha256"].items():
    check("fresh_compiled_source:" + path, sha(P / path) == expected == fresh["original_source_sha256_after"][path])
check("R53_original_implementation_hash", sha(F / "sources/Narayanan53CoreC4.lean")
      == "03c60aba943dd8363663c4d1bef77eb97d3403c439e801127b83d650e93dfd18")

# Reapply the exact frozen parser to actual downloaded output. This does not run Lean.
gate_out = B / "local_parser_recheck02.json"
argv = [sys.executable, str(F / "sources/check_axioms.py"), "--stdout", str(F / "06_contract.stdout.txt"),
        "--command", str(F / "06_contract.command.json"), "--output", str(gate_out)]
started = datetime.now(timezone.utc).isoformat()
proc = subprocess.run(argv, cwd=B, capture_output=True)
(B / "local_parser_recheck02.stdout.txt").write_bytes(proc.stdout)
(B / "local_parser_recheck02.stderr.txt").write_bytes(proc.stderr)
write("local_parser_recheck02.command.json", {"argv": argv, "cwd": str(B), "started_utc": started,
      "completed_utc": datetime.now(timezone.utc).isoformat(), "returncode": proc.returncode,
      "stdout_sha256": hashlib.sha256(proc.stdout).hexdigest(), "stderr_sha256": hashlib.sha256(proc.stderr).hexdigest(),
      "scope": "Frozen parser of existing compiler output only; no Lean invocation."})
check("original_37_closure_gate_recheck", proc.returncode == 0 and not proc.stderr and gate_out.exists())
gate = js(gate_out)
check("gate_recheck_identical_remote", gate == js(F / "axioms.json") == fresh["axiom_gate"] and gate["passed"])
decls = js(F / "sources/expected_declarations.json")
stdout = (F / "06_contract.stdout.txt").read_text()
types = re.findall(r"^(Narayanan53\S+?)(?:\.\{|\s|:)", stdout, re.M)
bodies = re.findall(r"^(?:noncomputable\s+)?def\s+(Narayanan53\S+?)(?:\.\{|\s|:)", stdout, re.M)
check("exact_37_type_prints", Counter(types) == Counter(decls["all_declarations"]))
check("exact_18_definition_bodies", Counter(bodies) == Counter(decls["public_definitions"] + decls["independent_definitions"]))
check("exact_37_axiom_closures", gate["actual_closure_count"] == 37
      and set(gate["closures"]) == set(decls["all_declarations"])
      and all(set(v) <= {"propext", "Classical.choice", "Quot.sound"} for v in gate["closures"].values()))
check("contract_stdout_identical_local_and_remote", sha(F / "06_contract.stdout.txt")
      == "cd6566df80ef3da71d2efcc57ef6795c5823e4bc8c903777effb92214470e34c")

controls = js(C / "receipt.json")
check("controls_exact_head_driver_success", controls["git_head"] == TARGET and controls["passed"]
      and controls["driver_sha256"] == sha(P / R53 / "reproduce_controls.py")
      and controls["named_long_length"] == 28 and controls["complete_receivers_per_graph_control"] == 3)
check("ten_control_frozen_inputs", len(controls["frozen_inputs"]) == 10
      and controls["frozen_inputs"] == js(C / "frozen_inputs.json"))
for path, pair in controls["frozen_inputs"].items():
    check("control_frozen_input:" + path, pair["expected"] == pair["actual"] == sha(P / R53 / path))
    if Path(path).suffix in {".md", ".py"}:
        check("control_fixture_input:" + path,
              (C / "fixture" / R53 / path).read_bytes() == (P / R53 / path).read_bytes())
expected_outputs = {
    "independent_e28_complete_columns": "issue_review/draft_review/execution001/stdout.json",
    "drafter_e28_complete_columns": "core_geometry/check_named_e28.stdout.json",
    "independent_fixed_twelve_core": "issue_review/draft_review/further_handoffs/core_execution001/stdout.json",
}
check("three_actual_control_commands", len(controls["records"]) == 3
      and [x["label"] for x in controls["records"]] == list(expected_outputs))
for r in controls["records"]:
    label = r["label"]
    script_path = r["argv"][1].removeprefix("/tmp/narayanan-r53-controls/fixture/")
    actual = C / (label + ".stdout.json")
    expected = P / R53 / expected_outputs[label]
    check("actual_control_streams_and_published_output:" + label,
          r["returncode"] == 0 and r["cwd"] == "/tmp/narayanan-r53-controls/fixture"
          and sha(P / script_path) == r["script_sha256"]
          and actual.read_bytes() == expected.read_bytes()
          and sha(actual) == r["stdout_sha256"] == r["expected_output_sha256"]
          and sha(C / (label + ".stderr.txt")) == r["stderr_sha256"]
          and (C / (label + ".stderr.txt")).stat().st_size == 0
          and r["scientific_output_byte_identical"])
ledger_expected = P / R53 / "core_geometry/named_e28_full_ledgers.json"
ledger_actual = C / "drafter_e28_full_ledgers.json"
check("complete_drafter_ledger_published_bytes", ledger_actual.read_bytes() == ledger_expected.read_bytes()
      == (C / "fixture" / R53 / "core_geometry/named_e28_full_ledgers.json").read_bytes()
      and sha(ledger_actual) == controls["records"][1]["full_ledger_sha256"]
      == "e0c133bc85835e0d50d6239eda345e61ba4548656a936ac3c41f24435747ea67")

# Extract summary fields only: frozen output byte identity is sufficient here.
ind = js(C / "independent_e28_complete_columns.stdout.json")
drafter = js(C / "drafter_e28_complete_columns.stdout.json")
ledger = js(ledger_actual)
column_table = []
check("three_independent_full_physical_columns", len(ind["full_receivers"]) == len(ind["summary"]["receivers"]) == 3)
for x in ind["full_receivers"]:
    label = x["label"]
    row = next(r for r in ind["summary"]["receivers"] if r["label"] == label)
    keys = ["H", "S0", "SK", "SW", "Delta", "final_load", "remaining_capacity"]
    check("independent_column_summary_consistency:" + label, all(row[k] == x[k] for k in keys))
    column_table.append({"control": "independent", "label": label, **{k: x[k] for k in keys},
                         "entry_record_count": len(x["entries"]), "formal_direction_count": row["formal_directions"]})
check("three_drafter_full_physical_columns", len(ledger) == len(drafter["receiver_summaries"]) == 3)
for label, x in ledger.items():
    row = drafter["receiver_summaries"][label]
    summary = {k: v for k, v in x.items() if k not in ["all_arrivals", "all_inverse_slots"]}
    check("drafter_column_summary_consistency:" + label, row == summary)
    column_table.append({"control": "drafter", "label": label,
                         **{k: x[k] for k in ["H", "S0", "SK", "SW"]},
                         "Delta": x["total_actual_increment"], "final_load": x["repaired_total"],
                         "remaining_capacity": x["remaining_margin"],
                         "entry_record_count": len(x["all_inverse_slots"]), "formal_direction_count": x["formal_direction_count"]})
check("two_control_long_receivers_are_distinct", ind["full_receivers"][2]["H"] != ledger["long_receiver"]["H"])
core = js(C / "independent_fixed_twelve_core.stdout.json")
check("fixed_core_scope_only", len(core["fixed_vertices"]) == 12 and len(core["fixed_F_edges"]) == 21
      and core["triangle_count"] == len(core["triangles"]) == 7
      and core["core_triangle_subsets_examined"] == 220 and core["four_vertex_subsets_examined"] == 882
      and not core["varied_graph_orders"] and not core["varied_long_lengths"])
write("scientific_output_bindings.json", {
    "output_bytes_match_published_expected": {k: {"sha256": sha(C / (k + ".stdout.json")), "bytes": (C / (k + ".stdout.json")).stat().st_size} for k in expected_outputs},
    "full_drafter_ledger": {"sha256": sha(ledger_actual), "bytes": ledger_actual.stat().st_size},
    "columns": column_table,
    "scope": "Existing output bytes and summary identity only. No rational recomputation, control or graph enumeration rerun; no unbounded geometric theorem inferred."})

workflow = (P / ".github/workflows/narayanan-round53.yml").read_text()
check("workflow_driver_and_object_exclusion", "formal_contract/run_ci.py" in workflow
      and "reproduce_controls.py" in workflow and "!/tmp/narayanan-r53-fresh/objects" in workflow
      and "refs/heads/narayanan-01-20261201" in workflow)
check("job_log_exact_source_driver_binding", TARGET in log
      and "python3 audit/narayanan01/round53/formal_contract/run_ci.py --output /tmp/narayanan-r53-fresh" in log
      and "python3 audit/narayanan01/round53/reproduce_controls.py --output /tmp/narayanan-r53-controls" in log
      and "03c60aba943dd8363663c4d1bef77eb97d3403c439e801127b83d650e93dfd18  Narayanan53CoreC4.lean" in log)
check("published_working_inputs_unchanged", all((ROOT / row["path"]).read_bytes() == (P / row["path"]).read_bytes() for row in files))

failed = [x for x in checks if not x["passed"]]
write("verification_checks.json", checks)
write("REMOTE_VERIFICATION.json", {
    "verified_utc": datetime.now(timezone.utc).isoformat(), "target_commit": TARGET, "parent_commit": PARENT,
    "tree": TREE, "run_id": RUN, "job_id": JOB, "artifact_id": ARTIFACT,
    "actual_zip_sha256": ZIP_SHA, "actual_zip_bytes": zpath.stat().st_size,
    "safe_archive_member_count": 64, "immutable_source_files": len(files),
    "immutable_source_child_checks": {"passed": 349, "failed": 0},
    "source_readback_handoff_members_rehashed": 82,
    "fresh_source_compiles": 6, "actual_fresh_command_records": len(records),
    "package_pins": pins, "definition_body_prints": len(bodies), "type_prints": len(types),
    "axiom_closures": gate["actual_closure_count"], "allowed_axioms": ["propext", "Classical.choice", "Quot.sound"],
    "three_scientific_outputs_and_full_ledger_published_byte_identical": True,
    "parser_recheck_returncode": proc.returncode,
    "passed_check_count": len(checks) - len(failed), "failed_check_count": len(failed), "failed_checks": failed,
    "passed": not failed,
    "limitations": [
        "Audit deeply verifies the new R53 workflow only; nine older workflow successes are separate root inventory.",
        "Archive intentionally excludes project object bytes. Six fresh object hashes and creation checks are runtime receipts, backed by exact commands/logs/source snapshots; no object bytes are claimed downloaded.",
        "Remote dependency pins and object exclusion are evidenced by the source-bound driver receipt, not by downloading all dependency objects.",
        "Three fixed scientific controls are exact-output regressions; graph geometry and unbounded classification remain analytic, outside these finite-real Lean contracts.",
        "Narayanan01.Conjecture remains OPEN. This is not an arbitrary-graph permanent-versus-Hamilton-count proof.",
        "No Lean or scientific-control rerun was performed during this remote evidence audit."]})
print(json.dumps({"passed": not failed, "check_count": len(checks), "failed": failed,
                  "source_files": len(files), "archive_members": len(archive_files), "closures": gate["actual_closure_count"],
                  "definition_bodies": len(bodies), "type_prints": len(types)}, indent=2))
sys.exit(0 if not failed else 1)
