#!/usr/bin/env python3
"""Check R48 bytes/archive provenance and stored CI records; run no mathematics.

Install as audit/narayanan01/round48/verify_seal.py.  The default invocation
requires the final current seal AND actual CI metadata.  --root supports
read-only invocation from a scratch location.  No files are written.
"""
import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess

BASE = "193f84e458e65ea3d7d5cbf7a4412cb7c494f8d3"
PROOF = "996759fae6725787a2d20fda1f70c431d61598a0"
PROOF_TREE = "0ddc4bffaa4c7fdf68b57b44bafde59d911c4340"
BRANCH = "narayanan-01-20261201"
ROUND = "audit/narayanan01/round48"
SEAL = ROUND + "/SHA256SUMS.txt"
OLD_SEAL = "audit/narayanan01/round47/SHA256SUMS.txt"
LIVE = {"HANDOFF.md", "lakefile.lean", "research/NARAYANAN_01_STATUS.md"}
PUBLIC = {"Narayanan48MatchingConflicts.lean", "research/NARAYANAN_01_ROUND48.md",
          ".github/workflows/narayanan-round48.yml"}
WORKFLOWS = {
    ".github/workflows/narayanan-research.yml": "Narayanan research verification",
    ".github/workflows/narayanan-round45.yml": "Narayanan round 45 row restoration",
    ".github/workflows/narayanan-round46.yml": "Narayanan round 46 unequal row restoration",
    ".github/workflows/narayanan-round47.yml": "Narayanan round 47 matching exclusivity",
    ".github/workflows/narayanan-round48.yml": "Narayanan round 48 matching conflicts",
}
AXIOM_COUNTS = dict(zip(WORKFLOWS, (23, 1, 1, 3, 6)))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def relname(name):
    require(isinstance(name, str) and name and "\\" not in name,
            "Invalid relative path: " + repr(name))
    p = PurePosixPath(name)
    require(not p.is_absolute() and ".." not in p.parts and p.as_posix() == name,
            "Noncanonical relative path: " + name)
    return name


def file_at(root, name):
    p = root / relname(name)
    require(p.resolve().is_relative_to(root.resolve()), "Path escapes root: " + name)
    require(p.is_file(), "Missing file: " + str(p))
    return p


def manifest(raw, label):
    result = {}
    for line in raw.decode("utf-8").splitlines():
        require(bool(re.fullmatch(r"[0-9a-f]{64}  .+", line)),
                "Malformed seal line in " + label)
        digest, name = line.split("  ", 1)
        relname(name)
        require(name not in result, "Duplicate manifest entry: " + name)
        result[name] = digest
    require(bool(result), "Empty manifest: " + label)
    return result


def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root)


def historical_tree(root):
    entries = {}
    for record in git(root, "ls-tree", "-r", "-z", BASE).split(b"\0"):
        if record:
            header, name = record.split(b"\t", 1)
            mode, kind, oid = header.decode().split()
            require(kind == "blob", "Non-blob historical entry: " + name.decode())
            entries[relname(name.decode())] = (mode, oid)
    return entries


def required_current_paths(root):
    """All newly published files, every R48 file, live files, mapped canonicals."""
    initial = set(historical_tree(root))
    tracked_or_new = {relname(x.decode()) for x in
                      git(root, "ls-files", "--cached", "--others",
                          "--exclude-standard", "-z").split(b"\0") if x}
    required = (tracked_or_new - initial) | LIVE | PUBLIC
    required |= {str(p.relative_to(root)) for p in (root / ROUND).rglob("*")
                 if p.is_file()}
    for section in ("lean_implementation", "fresh_lean"):
        mapping = json.loads((root / ROUND / section / "archive_mapping.json").read_bytes())
        required |= {relname(item["archive"]) for item in mapping["items"] if "archive" in item}
    required.discard(SEAL)  # Only the TOP-LEVEL seal excludes itself.
    return required


def verify_current_seal(root):
    entries = manifest(file_at(root, SEAL).read_bytes(), SEAL)
    require(SEAL not in entries, "The seal must not contain a self-hash")
    for name, wanted in entries.items():
        require(sha(file_at(root, name).read_bytes()) == wanted, "Changed bytes: " + name)
    required = required_current_paths(root)
    missing = required - entries.keys()
    require(not missing, "Unsealed required files: " + repr(sorted(missing)))
    return {"sealed_files": len(entries), "required_files": len(required)}


def verify_history_and_protection(root):
    protection = json.loads((root / ROUND / "protection.json").read_bytes())
    require(protection["initial_published_head"] == BASE, "Wrong historical base")
    old_raw = git(root, "show", BASE + ":" + OLD_SEAL)
    require(sha(old_raw) == protection["historical_seal_sha256"], "Historical seal hash mismatch")
    require(file_at(root, OLD_SEAL).read_bytes() == old_raw, "Old R47 seal was rewritten")
    old = manifest(old_raw, BASE + ":" + OLD_SEAL)
    for name, wanted in old.items():
        require(sha(git(root, "show", BASE + ":" + name)) == wanted,
                "Historical R47 seal mismatch: " + name)
    require(len(old) == protection["historical_R47_seal_entries_verified_at_initial_commit"],
            "Historical R47 entry count mismatch")
    initial = historical_tree(root)
    changed = set()
    for name, (mode, oid) in initial.items():
        p = root / name
        if mode == "120000":
            require(p.is_symlink(), "Historical symlink missing: " + name)
            raw = os.readlink(p).encode()
        else:
            raw = file_at(root, name).read_bytes()
        actual_oid = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        if actual_oid != oid:
            changed.add(name)
    require(changed == LIVE == set(protection["only_changed_initial_paths"]),
            "Unexpected changes to historical files: " + repr(sorted(changed)))
    require(len(initial) == protection["initial_tracked_files"], "Initial inventory count mismatch")
    require(len(initial) - len(changed) == protection["unchanged_initial_files"],
            "Protected-file count mismatch")
    return {"historical_seal_entries": len(old), "unchanged_initial_files": len(initial) - len(changed),
            "changed_live_paths": sorted(changed), "remote_branch_state": "not queried by this byte check"}


def verify_canonical_mapping(root, section):
    here = root / ROUND / section
    mapping = json.loads((here / "archive_mapping.json").read_bytes())
    raw = (here / "original_manifest.txt").read_bytes()
    require(sha(raw) == mapping["original_manifest_sha256"], section + ": original manifest changed")
    original = manifest(raw, section + "/original_manifest.txt")
    seen, omitted = set(), []
    for item in mapping["items"]:
        name = relname(item["original"])
        require(name not in seen and original.get(name) == item["sha256"],
                section + ": invalid original mapping: " + name)
        seen.add(name)
        if "archive" in item:
            require(sha(file_at(root, item["archive"]).read_bytes()) == item["sha256"],
                    section + ": changed canonical/archive bytes: " + name)
        else:
            prefix = "r48_matching_implementation/build/" if section == "lean_implementation" else "objects/"
            require(name.startswith(prefix) and name.endswith((".olean", ".ilean"))
                    and "reproducible" in item["kind"] and "omitted" in item["kind"],
                    "Unrecognized omitted artifact: " + name)
            omitted.append(name)
    require(seen == original.keys(), section + ": incomplete original-to-archive mapping")
    return {"original_items": len(seen), "archived_items": len(seen) - len(omitted),
            "omitted_reproducible_objects_not_byte_checked": omitted}


def verify_control_archive(root):
    here = root / ROUND / "fresh_control"
    mapping = json.loads((here / "archive_mapping.json").read_bytes())
    packed = manifest((here / "SHA256SUMS.txt").read_bytes(), "fresh_control/SHA256SUMS.txt")
    actual = {str(p.relative_to(here)) for p in here.rglob("*") if p.is_file()}
    require(actual - {"SHA256SUMS.txt"} == packed.keys(), "Incomplete fresh-control archive seal")
    for name, wanted in packed.items():
        require(sha(file_at(here, name).read_bytes()) == wanted, "Control archive changed: " + name)
    old = manifest(file_at(here, mapping["original_manifest_preserved_at"]).read_bytes(), "control run manifest")
    item = mapping["full_result"]
    compressed = file_at(here, item["archive"]).read_bytes()
    raw = gzip.decompress(compressed)
    require(sha(compressed) == item["compressed_sha256"], "Full-result gzip changed")
    require(sha(raw) == item["uncompressed_sha256"] == old[PurePosixPath(item["original"]).name],
            "Full-result decoded SHA256 mismatch")
    recovered = {PurePosixPath(item["original"]).name}
    results, keys = json.loads(raw), set()
    for item in mapping["summaries"]:
        key, name = item["result_key"], PurePosixPath(item["original"]).name
        require(key not in keys, "Duplicate reconstructed summary")
        keys.add(key)
        data = (json.dumps(results[key], ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()
        require(sha(data) == item["sha256"] == old[name] and len(data) == item["bytes"],
                "Summary cannot be recovered byte-for-byte: " + name)
        require(name not in recovered, "Duplicate recovered control file")
        recovered.add(name)
    require(keys == {"A", "B", "C"}, "Wrong mathematical summary keys")
    ledger_paths = set()
    for item in mapping["ledgers"]:
        name = PurePosixPath(item["path"]).name
        require(item["path"] not in ledger_paths and name not in recovered, "Duplicate ledger mapping")
        ledger_paths.add(item["path"])
        data = file_at(here, item["path"]).read_bytes()
        require(sha(data) == item["sha256"] == old[name], "Compressed ledger changed: " + name)
        gzip.decompress(data)  # Check complete decoding/CRC; do not recompute mathematics.
        recovered.add(name)
    require(len(ledger_paths) == 7 and recovered == old.keys(), "Incomplete original control recovery")
    return {"decoded_full_result_sha256": sha(raw), "byte_exact_summaries": len(keys),
            "unchanged_gzip_ledgers_with_valid_decoding": len(ledger_paths)}


def verify_remote_ci(root):
    """Check only actual stored records; missing future metadata is not success."""
    path = root / ROUND / "remote_ci/manifest.json"
    if not path.is_file():
        return {"verified": False, "state": "not_archived"}
    metadata = json.loads(path.read_bytes())
    require(metadata["repository"] == "hang4309/open-math-research" and metadata["branch"] == BRANCH,
            "Wrong CI repository/branch")
    require(metadata["proof_sha"] == PROOF and metadata["proof_tree"] == PROOF_TREE,
            "CI records must name the actually published proof, not the final evidence HEAD")
    require(git(root, "show", "-s", "--format=%T", PROOF).decode().strip() == PROOF_TREE,
            "Proof commit tree mismatch")
    runs, paths, ids, job_ids, logs = metadata["runs"], set(), set(), set(), set()
    total_declarations = 0
    require(len(runs) == len(WORKFLOWS), "Expected all five research workflow records")
    for run in runs:
        require(run["path"] not in paths and WORKFLOWS.get(run["path"]) == run["name"], "Wrong/duplicate workflow")
        paths.add(run["path"])
        require(run["id"] not in ids and run["run_attempt"] >= 1, "Wrong/duplicate run ID")
        ids.add(run["id"])
        require(run["event"] == "push" and run["head_sha"] == PROOF and run["head_branch"] == BRANCH,
                "Wrong CI trigger/head")
        require(run["status"] == "completed" and run["conclusion"] == "success", "Run did not succeed")
        require(len(run["jobs"]) == 1, "Expected the actual single job of each workflow")
        for job in run["jobs"]:
            require(job["id"] not in job_ids and job["head_sha"] == PROOF, "Wrong/duplicate CI job")
            job_ids.add(job["id"])
            require(job["status"] == "completed" and job["conclusion"] == "success", "Job did not succeed")
            steps = job["steps"]
            require(bool(steps) and len({s["number"] for s in steps}) == len(steps), "Missing/duplicate job steps")
            require(all(s["status"] == "completed" and s["conclusion"] == "success" for s in steps),
                    "A recorded CI step did not succeed")
            log = job["log"]
            require(log["path"].startswith(ROUND + "/remote_ci/") and log["path"] not in logs,
                    "Wrong/duplicate stored CI log")
            logs.add(log["path"])
            data = file_at(root, log["path"]).read_bytes()
            raw = gzip.decompress(data)
            require(len(data) == log["gzip_bytes"] and sha(data) == log["gzip_sha256"], "CI gzip mismatch")
            require(len(raw) == log["raw_bytes"] and sha(raw) == log["raw_sha256"], "CI decoded-log mismatch")
            require(PROOF.encode() in raw, "Decoded CI log does not identify the proof SHA")
            text = re.sub(r"^\d{4}-\d{2}-\d{2}T[0-9:.]+Z\s?", "", raw.decode("utf-8"), flags=re.M)
            closures = {}
            for name, body in re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", text, flags=re.S):
                axioms = sorted(x.strip() for x in body.split(",") if x.strip())
                require(set(axioms) <= {"propext", "Classical.choice", "Quot.sound"}, "Unexpected actual axiom")
                require(name not in closures or closures[name] == axioms, "Conflicting printed axiom closures")
                closures[name] = axioms
            require(len(closures) == job["actual_checked_declarations"] == AXIOM_COUNTS[run["path"]]
                    and closures == job["actual_axiom_closures"], "Actual log/declaration metadata mismatch")
            total_declarations += len(closures)
    require(paths == WORKFLOWS.keys(), "Missing research workflow")
    actual_logs = {str(p.relative_to(root)) for p in path.parent.rglob("*.gz") if p.is_file()}
    require(actual_logs == logs, "Incomplete CI gzip log mapping")
    require(total_declarations == metadata["total_actual_checked_declarations"] == 34,
            "Wrong complete project-declaration count")
    return {"verified": True, "proof_sha": PROOF, "successful_runs": len(runs), "decoded_job_logs": len(logs),
            "actual_logged_declarations": total_declarations}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[3])
    args = parser.parse_args()
    root = args.root.resolve()
    result = {"seal": verify_current_seal(root), "history": verify_history_and_protection(root),
              "implementation_mapping": verify_canonical_mapping(root, "lean_implementation"),
              "fresh_lean_mapping": verify_canonical_mapping(root, "fresh_lean"),
              "finite_archive": verify_control_archive(root), "remote_ci": verify_remote_ci(root)}
    require(result["remote_ci"]["verified"], "Actual remote CI metadata is not archived; CI is NOT verified")
    result["scope"] = "Byte integrity, lossless recovery and stored-record structure only; no mathematical rerun, proof or live GitHub query."
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
