#!/usr/bin/env python3
"""Gate actual compiler output and source bytes for the four approved local contracts."""
from pathlib import Path
import hashlib
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
assert len(sys.argv) == 2, "Supply the actual lean_axioms stdout log"
text = Path(sys.argv[1]).read_text()
ns = "Narayanan49MissingSlotUnion."
expected = {ns + name for name in (
    "zero_witness_subset", "zero_witness_card",
    "two_blocks_shared_zero_budget", "cluster_union_budget")}
actual = {name: set(x.strip() for x in axioms.split(",") if x.strip())
          for name, axioms in re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", text)}
assert set(actual) == expected, ("Declaration mismatch", actual)
allowed = {"propext", "Classical.choice", "Quot.sound"}
for name, axioms in actual.items():
    assert axioms <= allowed, (name, axioms)
source_sha = hashlib.sha256((ROOT / "Narayanan49MissingSlotUnion.lean").read_bytes()).hexdigest()
assert source_sha == "9561fe1f886b3f5ca69e4e0c2c6137904386c588770c87ace95e8d77255aa07e", source_sha
spec_sha = hashlib.sha256((ROOT / "audit/narayanan01/round49/slot_union_public_spec.md").read_bytes()).hexdigest()
assert spec_sha == "a72b06172bb62d487d2d32d476d7ea5b36e07a41c6f2b7a46f181f7de4d56ece", spec_sha
for definition in ("zeroWitnessDirections", "clusterSlots"):
    assert "def " + ns + definition in text, definition
for theorem in expected:
    assert re.search(r"(?m)^" + re.escape(theorem) + r"(?:\.\{[^}]*\})?\s", text), theorem
print(json.dumps({
    "checked_declarations": len(expected), "source_sha256": source_sha,
    "approved_spec_sha256": spec_sha,
    "axioms": {k: sorted(v) for k, v in sorted(actual.items())},
    "scope": "Actual cyclic missing slots, a joint two-block bound, and a finite cluster-union sufficient condition only. Graph legality, K/W, actual inverse embedding and the common auxiliary table remain analytical."
}, indent=2))
