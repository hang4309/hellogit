#!/usr/bin/env python3
"""Run real Lean/build checks, retaining process outputs and exact source hashes."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
assert len(sys.argv) == 2, "Supply a new execution-output directory"
OUT = Path(sys.argv[1]).resolve()
OUT.mkdir(parents=True, exist_ok=False)
commands = [
    ("build", ["lake", "build", "Narayanan01", "Narayanan44RootWord", "Narayanan45RowRestoration", "Narayanan46RowRestoration", "Narayanan47MatchingExclusivity", "Narayanan48MatchingConflicts", "Narayanan49MissingSlotUnion"]),
    ("notation", ["python3", "audit/narayanan01/round44/notation_lint.py"]),
    ("axioms01", ["lake", "env", "lean", "audit/narayanan01/lean_axioms.lean"]),
    ("axioms44", ["lake", "env", "lean", "audit/narayanan01/round44/lean_axioms.lean"]),
    ("axioms45", ["lake", "env", "lean", "audit/narayanan01/round45/lean_axioms.lean"]),
    ("axioms46", ["lake", "env", "lean", "audit/narayanan01/round46/lean_axioms.lean"]),
    ("axioms47", ["lake", "env", "lean", "audit/narayanan01/round47/lean_axioms.lean"]),
    ("axioms48", ["lake", "env", "lean", "audit/narayanan01/round48/lean_axioms.lean"]),
    ("axioms49", ["lake", "env", "lean", "audit/narayanan01/round49/lean_axioms.lean"]),
    ("gate44", ["python3", "audit/narayanan01/round44/check_lean_axioms.py", str(OUT / "axioms01.stdout.txt"), str(OUT / "axioms44.stdout.txt")]),
    ("gate45", ["python3", "audit/narayanan01/round45/check_lean_axioms.py", str(OUT / "axioms45.stdout.txt")]),
    ("gate46", ["python3", "audit/narayanan01/round46/check_lean_axioms.py", str(OUT / "axioms46.stdout.txt")]),
    ("gate47", ["python3", "audit/narayanan01/round47/check_lean_axioms.py", str(OUT / "axioms47.stdout.txt")]),
    ("gate48", ["python3", "audit/narayanan01/round48/check_lean_axioms.py", str(OUT / "axioms48.stdout.txt")]),
    ("gate49", ["python3", "audit/narayanan01/round49/check_lean_axioms.py", str(OUT / "axioms49.stdout.txt")]),
]
record = {
    "cwd": str(ROOT),
    "git_head_before_run": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
    "lean_version": subprocess.check_output(["lake", "env", "lean", "--version"], cwd=ROOT, text=True).strip(),
    "source_sha256": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in (
        "Narayanan01.lean", "Narayanan44RootWord.lean", "Narayanan45RowRestoration.lean", "Narayanan46RowRestoration.lean",
        "Narayanan47MatchingExclusivity.lean", "Narayanan48MatchingConflicts.lean", "Narayanan49MissingSlotUnion.lean", "Main.lean", "lakefile.lean", "lean-toolchain", "lake-manifest.json")},
    "steps": [],
}
for label, command in commands:
    started = datetime.now(timezone.utc).isoformat()
    result = subprocess.run(command, cwd=ROOT, capture_output=True)
    ended = datetime.now(timezone.utc).isoformat()
    (OUT / (label + ".stdout.txt")).write_bytes(result.stdout)
    (OUT / (label + ".stderr.txt")).write_bytes(result.stderr)
    record["steps"].append({"label": label, "command": command,
        "started_utc": started, "finished_utc": ended, "returncode": result.returncode})
    (OUT / "execution.json").write_text(json.dumps(record, indent=2) + "\n")
    print(label + ": actual exit " + str(result.returncode), flush=True)
    if result.returncode:
        raise SystemExit(result.returncode)
