#!/usr/bin/env python3
"""Cross-check the fetched exact-commit CI evidence; does not re-run Lean."""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parent
commit = "45d4267cf037dbed18a3b62f72c5bdcc9b6f708f"
main_sha = "97c41d8e7796901625fdc3861a4ef481d466f51ad61a018db3839b51938bc6f7"
main = (ROOT / "revision3_frozen/Main.lean").read_bytes()
assert hashlib.sha256(main).hexdigest() == main_sha
manifest = json.loads((ROOT / "revision3_manifest.json").read_text())
for item in manifest:
    data = (ROOT / "revision3_frozen" / item["path"]).read_bytes()
    assert hashlib.sha256(data).hexdigest() == item["sha256"]
    assert hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest() == item["git_blob_sha1"]

log_data = (ROOT / "ci_run_46170355328_job_141057133228.log").read_bytes()
log = log_data.decode()
payloads = [line.split("Z ", 1)[1] for line in log.splitlines() if "Z " in line]
names = ["miller_conjecture_4_2", "miller_exact_range", "miller_original_cases",
         "miller_conjecture_4_2_complete"]
axioms = {}
for name in names:
    prefix = "'" + name + "' depends on axioms: ["
    # Raw Audit.lean output has no Main.lean source prefix and no shell color
    # escape. This deliberately excludes the two earlier build-message replays.
    matches = [line for line in payloads if line.startswith(prefix) and line.endswith("]")]
    assert len(matches) == 1, (name, matches)
    found = {part.strip() for part in matches[0][len(prefix):-1].split(",") if part.strip()}
    assert found == {"propext", "Classical.choice", "Quot.sound"}, (name, found)
    axioms[name] = sorted(found)

assert commit in payloads
assert any(line.startswith("Lean (version 4.36.0,") for line in payloads)
assert payloads.count("Build completed successfully (18252 jobs).") == 2
assert not any(line.startswith("error:") or line.startswith("##[error]") for line in payloads)
jobs = json.loads((ROOT / "ci_run_46170355328_jobs.json").read_text())["jobs"]
assert len(jobs) == 1
job = jobs[0]
assert job["id"] == 141057133228 and job["run_id"] == 46170355328
assert job["status"] == "completed" and job["conclusion"] == "success"
for name in ["Run leanprover/lean-action@v1", "Build formalization target explicitly",
             "Check exact statement and final axioms"]:
    matches = [step for step in job["steps"] if step["name"] == name]
    assert len(matches) == 1 and matches[0]["conclusion"] == "success"

result = {"commit": commit, "main_sha256": main_sha,
          "run_id": 46170355328, "job_id": 141057133228,
          "compiler": "Lean 4.36.0", "build_success_count": 2,
          "explicit_build_success": True,
          "imported_raw_statement_check_success": True,
          "audit_axioms": axioms,
          "log_sha256": hashlib.sha256(log_data).hexdigest(),
          "log_bytes": len(log_data),
          "scope": "Rechecks fetched CI evidence, not an independent local Lean build."}
(ROOT / "revision3_ci_verification.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
