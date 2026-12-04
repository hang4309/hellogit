#!/usr/bin/env python3
"""Read-only inherited-contract intake; never compiles a Lean source module."""
from __future__ import annotations

import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BASE = "9e84591563543285c5bdbc82bc2cc1e2b24a1411"
PROOF = "530a82b48136f43f23b06a7609581c7463691c38"
LEAN = Path("/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean")
PACKAGES = Path("/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages")
commands: list[dict] = []


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha(path: Path) -> str:
    return digest(path.read_bytes())


def command(argv: list[str]) -> subprocess.CompletedProcess:
    result = subprocess.run(argv, cwd=ROOT, capture_output=True)
    commands.append({
        "argv": argv, "cwd": str(ROOT), "returncode": result.returncode,
        "stdout": result.stdout.decode(errors="replace"),
        "stderr": result.stderr.decode(errors="replace"),
        "stdout_sha256": digest(result.stdout), "stderr_sha256": digest(result.stderr),
    })
    return result


def json_file(path: Path) -> dict:
    return json.loads(path.read_text())


def payload(path: Path) -> dict:
    data = json_file(path)
    assert not data.get("isError", False), path
    return json.loads(data["structuredContent"]["content"])


def save(name: str, value: object) -> None:
    (HERE / name).open("x").write(json.dumps(value, indent=2, ensure_ascii=False) + "\n")


def checksum_manifest(relative: str, relative_to_root: bool = False) -> dict:
    manifest = ROOT / relative
    base = ROOT if relative_to_root else manifest.parent
    entries = []
    for line in manifest.read_text().splitlines():
        if not line.strip():
            continue
        expected, filename = line.split(None, 1)
        path = base / filename.strip()
        actual = sha(path) if path.is_file() else None
        entries.append({"path": str(path.relative_to(ROOT)), "expected": expected,
                        "actual": actual, "matches": actual == expected})
    return {"manifest": relative, "sha256": sha(manifest), "entry_count": len(entries),
            "all_match": all(item["matches"] for item in entries), "entries": entries}


def main() -> None:
    head = command(["git", "rev-parse", "HEAD"]).stdout.decode().strip()
    assert head == BASE, (head, BASE)
    tracked = command(["git", "ls-tree", "-r", "--name-only", BASE]).stdout.decode().splitlines()
    source_paths = [name for name in tracked if "/" not in name and name.endswith(".lean")]
    source_paths += ["lake-manifest.json", "lean-toolchain",
        "research/NARAYANAN_01_ROUND21.md", "research/NARAYANAN_01_ROUND36.md",
        "research/NARAYANAN_01_ROUND52.md", ".github/workflows/narayanan-round52.yml",
        "audit/narayanan01/round50/fresh_lean/FreshR50PublicSpecWrapper.lean",
        "audit/narayanan01/round50/fresh_lean/FreshR50PublicSpecWrapperProofRepair.lean",
        "audit/narayanan01/round51_resumed/formal_audit/new_contract/IndependentDefinitions.lean",
        "audit/narayanan01/round51_resumed/formal_audit/new_contract/FrozenContract.lean",
        "audit/narayanan01/round51_resumed/formal_audit/new_contract/FrozenContractAdapter.lean",
        "audit/narayanan01/round51_resumed/formal_audit/new_contract/freeze_receipt.json",
        "audit/narayanan01/round51_resumed/formal_audit/new_contract/adapter_change_record.json",
        "audit/narayanan01/round52/run_ci.py",
        "audit/narayanan01/round52/formal_contract/IndependentDefinitions.lean",
        "audit/narayanan01/round52/formal_contract/FrozenContract.lean",
        "audit/narayanan01/round52/formal_contract/expected_declarations.json",
        "audit/narayanan01/round52/formal_contract/check_axioms.py",
        "audit/narayanan01/round52/formal_contract/freeze_receipt.json",
        "audit/narayanan01/round52/formal_contract/public_spec_approved.md",
        "audit/narayanan01/round52/formal_contract/VERIFICATION_REPORT.md",
        "audit/narayanan01/round52/formal_contract/verification_summary.json",
        "audit/narayanan01/round52/SEAL_SHA256SUMS.txt",
        "audit/narayanan01/round52/seal_source_bindings.json"]
    source_inventory = {}
    for name in sorted(set(source_paths)):
        path = ROOT / name
        data = path.read_bytes()
        base = subprocess.check_output(["git", "show", BASE + ":" + name], cwd=ROOT)
        source_inventory[name] = {"sha256": digest(data), "bytes": len(data),
                                  "matches_initial_remote_head": data == base}
    assert all(item["matches_initial_remote_head"] for item in source_inventory.values())
    (HERE / "BASELINE_SHA256SUMS.txt").open("x").write("".join(
        item["sha256"] + "  " + name + "\n" for name, item in source_inventory.items()))

    integrity = [
        checksum_manifest("audit/narayanan01/round52/SEAL_SHA256SUMS.txt", True),
        checksum_manifest("audit/narayanan01/round52/formal_contract/FROZEN_SHA256SUMS.txt"),
        checksum_manifest("audit/narayanan01/round52/formal_contract/VERIFICATION_SHA256SUMS.txt"),
    ]
    old_remote = ROOT / "audit/narayanan01/round52/remote_ci_review/remote_530a82b4"
    remote_manifest = old_remote / "EVIDENCE_SHA256.json"
    remote_entries = []
    for entry in json_file(remote_manifest)["files"]:
        path = old_remote / entry["path"]
        actual = sha(path) if path.is_file() else None
        remote_entries.append({**entry, "actual": actual,
                               "matches": actual == entry["sha256"] and path.stat().st_size == entry["bytes"]})
    integrity.append({"manifest": str(remote_manifest.relative_to(ROOT)),
                      "sha256": sha(remote_manifest), "entry_count": len(remote_entries),
                      "all_match": all(entry["matches"] for entry in remote_entries),
                      "entries": remote_entries})
    assert all(item["all_match"] for item in integrity)

    version = command([str(LEAN), "--version"])
    prefix = command([str(LEAN), "--print-prefix"])
    assert version.returncode == prefix.returncode == 0
    assert b"version 4.36.0" in version.stdout
    package_inventory = []
    retained = []
    for package in json_file(ROOT / "lake-manifest.json")["packages"]:
        package_path = PACKAGES / package["name"]
        result = command(["git", "-C", str(package_path), "rev-parse", "HEAD"])
        actual_revision = result.stdout.decode().strip()
        build = package_path / ".lake/build/lib/lean"
        item = {"name": package["name"], "expected_revision": package["rev"],
                "actual_revision": actual_revision, "matches": actual_revision == package["rev"],
                "build_path": str(build), "build_exists": build.is_dir(),
                "project_olean_files": [str(p) for p in build.glob("Narayanan*.olean")]}
        package_inventory.append(item)
        if build.is_dir():
            retained.append(str(build))
    assert all(item["matches"] and not item["project_olean_files"] for item in package_inventory)
    retained.append(str(Path(prefix.stdout.decode().strip()) / "lib/lean"))

    proof_run = payload(HERE / "r52_proof_run.envelope.json")
    seal_run = payload(HERE / "r52_seal_run.envelope.json")
    seal_jobs = payload(HERE / "r52_seal_jobs.envelope.json")
    seal_artifacts = payload(HERE / "r52_seal_artifacts.envelope.json")
    assert proof_run["id"] == 47346969354 and proof_run["head_sha"] == PROOF
    assert seal_run["id"] == 47348425453 and seal_run["head_sha"] == BASE
    assert all(run["status"] == "completed" and run["conclusion"] == "success"
               for run in [proof_run, seal_run])
    assert seal_jobs["total_count"] == len(seal_jobs["jobs"]) == 1
    assert seal_artifacts["total_count"] == len(seal_artifacts["artifacts"]) == 1
    job = seal_jobs["jobs"][0]
    artifact = seal_artifacts["artifacts"][0]
    assert job["head_sha"] == BASE and job["run_id"] == seal_run["id"]
    assert job["conclusion"] == "success" and all(s["conclusion"] == "success" for s in job["steps"])
    assert artifact["workflow_run"]["head_sha"] == BASE
    assert artifact["workflow_run"]["id"] == seal_run["id"]

    fresh = old_remote / "artifact/narayanan-r52-fresh"
    receipt = json_file(fresh / "receipt.json")
    old_commands = []
    for record in receipt["records"]:
        name = record["name"]
        stdout = fresh / (name + ".stdout.txt")
        stderr = fresh / (name + ".stderr.txt")
        old_commands.append({"name": name, "returncode": record["returncode"],
            "stdout_hash_matches": sha(stdout) == record["stdout_sha256"],
            "stderr_hash_matches": sha(stderr) == record["stderr_sha256"]})
    assert all(item["returncode"] == 0 and item["stdout_hash_matches"] and item["stderr_hash_matches"]
               for item in old_commands)
    output = (fresh / "05_contract.stdout.txt").read_text()
    closures = [(name, [a.strip() for a in body.split(",") if a.strip()]) for name, body in
                re.findall(r"^'([^']+)' depends on axioms: \[(.*?)\]", output, re.M | re.S)]
    closures += [(name, []) for name in re.findall(r"^'([^']+)' does not depend on any axioms", output, re.M)]
    expected = json_file(ROOT / "audit/narayanan01/round52/formal_contract/expected_declarations.json")
    axiom_union = sorted({a for _, axioms in closures for a in axioms})
    actual_names = [name for name, _ in closures]
    assert len(actual_names) == len(set(actual_names)) == 57
    assert set(actual_names) == set(expected["all_declarations"])
    assert set(axiom_union) <= {"propext", "Classical.choice", "Quot.sound"}

    declarations = {}
    excerpts = []
    for name in ["Narayanan01.lean", "Narayanan50CoupledRestoration.lean",
                 "Narayanan51ShiftedRoot.lean", "Narayanan52MixedProfiles.lean"]:
        source = (ROOT / name).read_text()
        starts = list(re.finditer(r"^(?:(?:noncomputable\s+)?def|theorem)\s+(\w+)", source, re.M))
        declarations[name] = [m.group(1) for m in starts]
        excerpts.append("\nSOURCE " + name + " SHA256 " + source_inventory[name]["sha256"] + "\n")
        for match in starts:
            end = source.find(":=", match.start())
            excerpts.append(source[match.start():end].rstrip() + "\n")
    (HERE / "inherited_declaration_signatures.txt").open("x").write("\n".join(excerpts))

    result = {
        "recorded_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "role": "Independent formal-contract verifier; inherited read-only intake",
        "initial_remote_head": BASE, "observed_local_head": head,
        "r53_public_spec_received": False, "r53_contract_frozen": False,
        "r53_implementation_source_seen": False, "r53_implementation_object_used": False,
        "lean_source_compilation_executed": False, "old_graph_controls_rerun": False,
        "writes_scope": str(HERE), "source_inventory": source_inventory,
        "verified_checksum_manifests": integrity, "declaration_inventory": declarations,
        "environment": {"lean_binary": str(LEAN), "lean_binary_sha256": sha(LEAN),
            "version": version.stdout.decode().strip(), "prefix": prefix.stdout.decode().strip(),
            "path_commands": {name: shutil.which(name) for name in ["lean", "lake", "elan"]},
            "checkout_lake_exists": (ROOT / ".lake").exists(),
            "inherited_LEAN_PATH": os.environ.get("LEAN_PATH", ""),
            "inherited_LEAN_SRC_PATH": os.environ.get("LEAN_SRC_PATH", ""),
            "package_inventory": package_inventory, "retained_dependency_paths_for_future_build": retained,
            "future_project_objects_must_be_new_empty_directory": True,
            "project_build_paths_to_exclude": [str(ROOT / ".lake/build/lib/lean"),
                str(PACKAGES.parent / "build/lib/lean")]},
        "remote_attribution": {
            "proof": {key: proof_run[key] for key in ["id", "head_sha", "status", "conclusion", "run_attempt", "html_url"]},
            "seal": {key: seal_run[key] for key in ["id", "head_sha", "status", "conclusion", "run_attempt", "html_url"]},
            "seal_job": {key: job[key] for key in ["id", "head_sha", "run_id", "conclusion", "steps"]},
            "seal_artifact_metadata": artifact,
            "seal_artifact_downloaded_or_recompiled_by_this_intake": False},
        "proof_artifact_independent_readback": {
            "receipt_sha256": sha(fresh / "receipt.json"), "receipt_git_head": receipt["git_head"],
            "commands": old_commands, "actual_closure_count": len(actual_names),
            "closure_names_match_frozen_manifest": True, "axiom_union": axiom_union,
            "actual_output_sha256": sha(fresh / "05_contract.stdout.txt"),
            "readback_only_no_Lean_rerun": True},
        "commands": commands,
        "scope": "R50-R52 finite real algebra and prior evidence only. Narayanan01.Conjecture remains OPEN. No R53 theorem or contract is proposed here.",
    }
    assert receipt["git_head"] == PROOF
    save("intake.json", result)
    print(json.dumps({"baseline": BASE, "source_hash_count": len(source_inventory),
        "manifest_entry_counts": [item["entry_count"] for item in integrity],
        "all_manifest_hashes_match": True, "dependency_revision_matches": len(package_inventory),
        "actual_prior_closure_count": len(actual_names), "axiom_union": axiom_union,
        "proof_CI": proof_run["id"], "seal_CI": seal_run["id"],
        "intake_sha256": sha(HERE / "intake.json")}, indent=2))


if __name__ == "__main__":
    main()
