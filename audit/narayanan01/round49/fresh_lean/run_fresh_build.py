#!/usr/bin/env python3
"""Compile only copied R44/R49 sources and an independently written interface wrapper."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json
import os
import re
import subprocess
import sys

BASE = Path(__file__).resolve().parent


def now():
    return datetime.now(timezone.utc).isoformat()


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def save(path, obj):
    path.write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n")


def main():
    frozen = json.loads((BASE / "source_freeze.json").read_text())
    for item in frozen["source_files"]:
        assert digest(BASE / item["path"]) == item["sha256"], item["path"]
    assert digest(Path(__file__)) == frozen["runner_sha256"]
    assert not list((BASE / "objects").iterdir()), "fresh object directory must be empty before compilation"
    assert not (BASE / "build_receipt.json").exists(), "do not overwrite build evidence"
    env = dict(os.environ)
    env["LEAN_PATH"] = os.pathsep.join(frozen["LEAN_PATH_entries"])
    env.pop("LEAN_SRC_PATH", None)
    env.pop("LEAN_OPTS", None)
    lean = frozen["lean_executable"]
    commands = [
        ("00_version", [lean, "--version"]),
        ("01_R44", [lean, "-o", "objects/Narayanan44RootWord.olean", "-i", "objects/Narayanan44RootWord.ilean", "Narayanan44RootWord.lean"]),
        ("02_R49", [lean, "-o", "objects/Narayanan49MissingSlotUnion.olean", "-i", "objects/Narayanan49MissingSlotUnion.ilean", "Narayanan49MissingSlotUnion.lean"]),
        ("03_independent_interface", [lean, "-o", "objects/FreshR49Interface.olean", "-i", "objects/FreshR49Interface.ilean", "FreshR49Interface.lean"]),
    ]
    result = {"started_utc": now(), "source_freeze_sha256": digest(BASE / "source_freeze.json"),
              "cwd": str(BASE), "LEAN_PATH": env["LEAN_PATH"], "LEAN_SRC_PATH_unset": True,
              "project_object_search_path_excluded": frozen["excluded_repository_object_path"],
              "initial_project_objects": [], "commands": []}
    print(json.dumps({"event": "fresh_lean_build_started", "source_freeze_sha256": result["source_freeze_sha256"]}), flush=True)
    exit_code = 0
    for name, command in commands:
        begin = now()
        stdout_path, stderr_path = BASE / (name + ".stdout.txt"), BASE / (name + ".stderr.txt")
        with stdout_path.open("wb") as out, stderr_path.open("wb") as err:
            proc = subprocess.run(command, cwd=BASE, env=env, stdout=out, stderr=err)
        entry = {"name": name, "command": command, "started_utc": begin, "finished_utc": now(),
                 "exit_code": proc.returncode, "stdout": stdout_path.name, "stderr": stderr_path.name,
                 "stdout_sha256": digest(stdout_path), "stderr_sha256": digest(stderr_path),
                 "stderr_bytes": stderr_path.stat().st_size}
        result["commands"].append(entry)
        print(json.dumps({"event": "fresh_lean_command_finished", "name": name, "exit_code": proc.returncode}), flush=True)
        if proc.returncode:
            exit_code = proc.returncode
            break
    allowed = {"propext", "Classical.choice", "Quot.sound"}
    declarations = ["zero_witness_subset", "zero_witness_card", "two_blocks_shared_zero_budget", "cluster_union_budget"]
    checked = {}
    checker = BASE / "03_independent_interface.stdout.txt"
    if checker.exists():
        output = checker.read_text()
        for short in declarations:
            name = "Narayanan49MissingSlotUnion." + short
            match = re.search(r"'" + re.escape(name) + r"' depends on axioms:\s*\[([^]]*)\]", output, re.S)
            closure = [part.strip() for part in match.group(1).split(",") if part.strip()] if match else None
            checked[name] = {"reported_axioms": closure, "within_allowed_closure": closure is not None and set(closure) <= allowed}
    closure_ok = len(checked) == len(declarations) and all(v["within_allowed_closure"] for v in checked.values())
    result.update({"finished_utc": now(), "compiler_exit_code": exit_code,
                   "public_axiom_closures": checked, "all_four_closures_checked": closure_ok,
                   "allowed_axioms": sorted(allowed), "build_success": exit_code == 0 and closure_ok})
    save(BASE / "build_receipt.json", result)
    files = []
    for path in sorted(BASE.rglob("*")):
        if path.is_file():
            files.append({"path": str(path.relative_to(BASE)), "bytes": path.stat().st_size, "sha256": digest(path)})
    save(BASE / "build_manifest.json", {"files": files, "receipt": "build_receipt.json"})
    print(json.dumps({"event": "fresh_lean_build_finished", "compiler_exit_code": exit_code,
                      "all_four_closures_checked": closure_ok, "receipt": str(BASE / "build_receipt.json")}), flush=True)
    return exit_code or (0 if closure_ok else 2)


if __name__ == "__main__":
    raise SystemExit(main())
