#!/usr/bin/env python3
"""Mechanical immutable-source readback verification; does not run project code."""
import ast
import base64
import datetime
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path("/workspace/scratch/e891c16bba0c/open-math-research")
OUT = Path(__file__).resolve().parent
SHA = "064c8e2f821043d7bd9194bf02550b9a534144db"
PARENT = "c46bdddfd922fe3d41bb88e7efead29a0cce4806"
TREE = "47b97396ab15c359e5930f11ce185a1fae256be7"
ROUND = "audit/narayanan01/round53/"
CONTRACT = ROUND + "formal_contract/"
checks = []
def check(label, okay, details=None):
    checks.append({"check": label, "passed": bool(okay), "details": details})
def digest(b):
    return hashlib.sha256(b).hexdigest()
def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)
def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")
def git_object_sha(kind, data):
    return hashlib.sha1(kind.encode() + b" " + str(len(data)).encode() + b"\0" + data).hexdigest()

request_index = json.loads((OUT / "requests_complete.json").read_text())
requests = request_index["requests"]
check("unique_file_requests", len(requests) == len({r["path"] for r in requests}) == 33, len(requests))
sources = {}
rows = []
for req in requests:
    envelope_path = OUT / req["envelope_file"]
    envelope = json.loads(envelope_path.read_text())
    response = envelope.get("structuredContent", {})
    path = req["path"]
    check(path + ":successful_connector_get", envelope.get("isError") is False)
    check(path + ":pinned_request", req["ref"] == SHA and req["method"] == "GET")
    check(path + ":base64_encoding", response.get("encoding") == "base64")
    check(path + ":pinned_response_url", response.get("display_url") == "https://github.com/hang4309/open-math-research/blob/" + SHA + "/" + path)
    remote = base64.b64decode(response["content"])
    local = git("show", SHA + ":" + path)
    remote_digest = digest(remote)
    local_digest = digest(local)
    local_blob = git("rev-parse", SHA + ":" + path).decode().strip()
    computed_blob = git_object_sha("blob", remote)
    check(path + ":byte_identical_to_git_show", remote == local)
    check(path + ":sha256_matches_git_show", remote_digest == local_digest)
    check(path + ":blob_sha_matches_git_object", response["sha"] == local_blob)
    check(path + ":blob_sha_computed_from_remote_bytes", response["sha"] == computed_blob)
    destination = OUT / "published" / path
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(remote)
    sources[path] = remote
    rows.append({
        "path": path, "bytes": len(remote), "remote_sha256": remote_digest,
        "local_git_show_sha256": local_digest, "sha256_equal": remote_digest == local_digest,
        "byte_identical": remote == local, "remote_git_blob_sha": response["sha"],
        "local_git_blob_sha": local_blob, "computed_remote_git_blob_sha": computed_blob,
        "blob_sha_equal": response["sha"] == local_blob == computed_blob,
        "source_url": response["display_url"], "envelope_file": req["envelope_file"],
        "envelope_sha256": digest(envelope_path.read_bytes()),
        "published_file": str(destination.relative_to(OUT)),
        "handling": "opaque byte/hash only; draft text not printed or interpreted" if req.get("hash_only_draft") else "source / specification / metadata / expected output",
        "expected_hash_checks": []
    })
by_path = {r["path"]: r for r in rows}
def expected(path, value, authority):
    okay = by_path[path]["remote_sha256"] == value
    check(path + ":expected_sha256:" + authority, okay)
    by_path[path]["expected_hash_checks"].append({"authority": authority, "expected": value, "passed": okay})

manifest = {}
for line in sources[CONTRACT + "FROZEN_SHA256SUMS.txt"].decode().splitlines():
    checksum, name = line.split(maxsplit=1)
    manifest[name] = checksum
check("frozen_contract_manifest_seven_entries", len(manifest) == 7, len(manifest))
for name, checksum in manifest.items():
    expected(CONTRACT + name, checksum, "FROZEN_SHA256SUMS.txt")
pinned = {
    "Narayanan53CoreC4.lean": "03c60aba943dd8363663c4d1bef77eb97d3403c439e801127b83d650e93dfd18",
    ROUND + "PUBLIC_SPEC.md": "7bdbb7b6457d5943c68984f9e855c16f2b53b36c2606e0e19ba08c8ec58a205d",
    CONTRACT + "public_spec_approved.md": "7bdbb7b6457d5943c68984f9e855c16f2b53b36c2606e0e19ba08c8ec58a205d",
    CONTRACT + "freeze_receipt.json": "31c8991f3a1eba6033f27bbc093e59541e5adf20464c697af1c2b0c3f4ca0d43",
    CONTRACT + "run_ci.py": "92ee1285a50558bb314fca18df75db42603c6d43ac93a0fe37b2105a35816abe",
}
for path, checksum in pinned.items():
    expected(path, checksum, "independently_provided_pinned_hash")

# Parse only the literal FROZEN dictionary; no project driver is executed.
driver_ast = ast.parse(sources[ROUND + "reproduce_controls.py"])
control_frozen = None
for node in driver_ast.body:
    if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "FROZEN" for t in node.targets):
        control_frozen = ast.literal_eval(node.value)
check("control_frozen_dictionary_ten_entries", isinstance(control_frozen, dict) and len(control_frozen) == 10)
for path, checksum in control_frozen.items():
    expected(ROUND + path, checksum, "reproduce_controls.py:FROZEN")

proof_manifest = {}
for line in sources[ROUND + "PROOF_SHA256SUMS.txt"].decode().splitlines():
    checksum, path = line.split(maxsplit=1)
    proof_manifest[path] = checksum
for path in by_path.keys() & proof_manifest.keys():
    expected(path, proof_manifest[path], "PROOF_SHA256SUMS.txt")
freeze = json.loads(sources[CONTRACT + "freeze_receipt.json"])
for name, checksum in freeze["frozen_files"].items():
    expected(CONTRACT + name, checksum, "freeze_receipt.json:frozen_files")
for path, checksum in freeze["baseline_sha256"].items():
    if path in by_path:
        expected(path, checksum, "freeze_receipt.json:baseline_sha256")
check("public_spec_matches_approved_copy", sources[ROUND + "PUBLIC_SPEC.md"] == sources[CONTRACT + "public_spec_approved.md"])

remote_commit_envelope = json.loads((OUT / "raw/commit_get.json").read_text())
remote_commit = json.loads(remote_commit_envelope["structuredContent"]["content"])
local_commit = git("cat-file", "commit", SHA)
(OUT / "local_target_commit_object.txt").write_bytes(local_commit)
local_parents = [line[7:].decode() for line in local_commit.splitlines() if line.startswith(b"parent ")]
local_tree = [line[5:].decode() for line in local_commit.splitlines() if line.startswith(b"tree ")][0]
check("commit_connector_success", remote_commit_envelope.get("isError") is False)
check("remote_commit_sha_exact", remote_commit["sha"] == SHA)
check("remote_commit_tree_exact", remote_commit["tree"]["sha"] == TREE)
check("remote_commit_single_parent_exact", [x["sha"] for x in remote_commit["parents"]] == [PARENT])
check("local_commit_sha_computed", git_object_sha("commit", local_commit) == SHA)
check("local_commit_tree_exact", local_tree == TREE)
check("local_commit_parent_exact", local_parents == [PARENT])
check("remote_local_commit_message", remote_commit["message"].rstrip("\n") == local_commit.split(b"\n\n", 1)[1].decode().rstrip("\n"))

# Bind initial normalized fetch content as an additional channel, without relying on it for blob metadata.
initial_gets = [
    ("raw/initial_workflow_get.json", ".github/workflows/narayanan-round53.yml"),
    ("raw/initial_reproduce_controls_get.json", ROUND + "reproduce_controls.py"),
    ("raw/initial_frozen_manifest_get.json", CONTRACT + "FROZEN_SHA256SUMS.txt"),
    ("raw/initial_run_ci_get.json", CONTRACT + "run_ci.py"),
]
for name, path in initial_gets:
    envelope = json.loads((OUT / name).read_text())
    check(name + ":initial_get_bytes_match", envelope["structuredContent"]["content"].encode() == sources[path])
    check(name + ":initial_get_pinned_url", envelope["structuredContent"]["url"].endswith("?ref=" + SHA))

summary = {
    "created_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "repository": "hang4309/open-math-research", "target_sha": SHA, "parent_sha": PARENT, "tree_sha": TREE,
    "scope": "Source identity and provenance only; no Lean compilation, control execution, mathematical review, CI/job/log/artifact retrieval, or remote mutation.",
    "all_source_requests_at_immutable_sha": True,
    "source_file_count": len(rows), "opaque_hash_only_draft_count": sum(bool(r.get("hash_only_draft")) for r in requests),
    "remote_get_envelope_count": len(list((OUT / "raw").glob("*.json"))),
    "frozen_contract_artifact_count": len(manifest), "control_frozen_input_count": len(control_frozen),
    "prepared_hash_table": {"path": ROUND + "PROOF_SHA256SUMS.txt", "total_entries": len(proof_manifest), "readback_paths_covered": len(by_path.keys() & proof_manifest.keys()), "note": "Only readback-selected entries were checked against remote bytes. All selected files also compared to exact local git show TARGET:path bytes."},
    "independently_provided_pinned_hash_count": len(pinned),
    "check_count": len(checks), "passed_check_count": sum(x["passed"] for x in checks),
    "failed_check_count": sum(not x["passed"] for x in checks),
    "failed_checks": [x for x in checks if not x["passed"]],
    "passed": all(x["passed"] for x in checks),
    "hash_baseline": "Local Git object bytes from git show 064c8e2f821043d7bd9194bf02550b9a534144db:path; never working-tree source bytes.",
    "raw_envelope_note": "Exact connector-returned envelopes serialized as JSON; public GET responses are connector-normalized, not raw HTTP headers or an authenticated transport transcript.",
    "draft_handling": "Three Markdown draft dependencies were mechanically fetched as base64, decoded, hashed, compared and saved without printing or interpreting their text.",
    "signed_urls_or_tokens_stored": False,
}
write_json(OUT / "source_bindings.json", {"summary": summary, "files": rows})
write_json(OUT / "checks.json", checks)
write_json(OUT / "summary.json", summary)
write_json(OUT / "commit_binding.json", {
    "expected": {"commit": SHA, "tree": TREE, "parents": [PARENT]},
    "remote": remote_commit,
    "local_commit_object_sha256": digest(local_commit),
    "local_commit_git_sha": git_object_sha("commit", local_commit),
    "remote_envelope_sha256": digest((OUT / "raw/commit_get.json").read_bytes())
})
write_json(OUT / "control_input_bindings.json", {
    "target_sha": SHA, "frozen_inputs": [
        {"path": ROUND + path, "expected_sha256": checksum, "actual_sha256": by_path[ROUND + path]["remote_sha256"],
         "git_blob_sha": by_path[ROUND + path]["remote_git_blob_sha"], "published_file": by_path[ROUND + path]["published_file"],
         "passed": checksum == by_path[ROUND + path]["remote_sha256"]} for path, checksum in control_frozen.items()
    ]
})
table = ["# Immutable source-binding table", "", "Target commit: `" + SHA + "`.", "", "| Path | Bytes | SHA-256 | Git blob SHA | Exact bytes / blob |", "|---|---:|---|---|---|"]
for row in rows:
    table.append("| `" + row["path"] + "` | " + str(row["bytes"]) + " | `" + row["remote_sha256"] + "` | `" + row["remote_git_blob_sha"] + "` | " + ("PASS" if row["byte_identical"] and row["blob_sha_equal"] else "FAIL") + " |")
(OUT / "SOURCE_BINDING_TABLE.md").write_text("\n".join(table) + "\n")
print(json.dumps(summary, indent=2))

