#!/usr/bin/env python3
"""Check real compiler declarations, frozen source/spec bytes and axiom closures."""
from pathlib import Path
import hashlib
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
assert len(sys.argv) == 2, "Supply actual lean_axioms compiler stdout"
output = Path(sys.argv[1]).read_text()
namespace = "Narayanan50CoupledRestoration."
definitions = ("withdrawalFraction", "totalLoss", "uniformIncrement", "updatedRow")
theorems = ("withdrawal_fraction_contract", "finite_combined_row_restoration",
            "two_pool_increment_bound", "four_exit_three_halves_bound")
expected = {namespace + name for name in definitions + theorems}
entries = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", output)
assert len(entries) == len(expected), ("Repeated/missing axiom output", entries)
actual = {name: set(a.strip() for a in axioms.split(",") if a.strip())
          for name, axioms in entries}
assert set(actual) == expected, ("Declaration mismatch", actual)
allowed = {"propext", "Classical.choice", "Quot.sound"}
for name, axioms in actual.items():
    assert axioms <= allowed, (name, axioms)
bindings = {
    "Narayanan50CoupledRestoration.lean":
        "33f9219e738025636eef088a2c17fbb5e99e22ce9401c6d1afef6b6bf7522c19",
    "audit/narayanan01/round50/coupled_row_public_spec.md":
        "01bbea0e14e08aaf8bcd3622b7b825fd7b726287c1ef4a99fd801f15a15208f6",
}
for path, digest in bindings.items():
    assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest, path
for name in definitions:
    assert "def " + namespace + name in output, name
for name in theorems:
    assert re.search(r"(?m)^@?" + re.escape(namespace + name) + r"(?:\.\{[^}]*\})?\s", output), name
print(json.dumps({"public_theorems": len(theorems), "printed_definitions": len(definitions),
                  "frozen_sha256": bindings,
                  "axioms": {k: sorted(v) for k, v in sorted(actual.items())},
                  "scope": "Exact proportional withdrawal and finite combined-row accounting only. Graph legality, original K, complete W/H, slot embedding and auxiliary flow remain analytical."}, indent=2))
