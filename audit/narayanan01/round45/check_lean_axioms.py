#!/usr/bin/env python3
"""Check the exact R45 row theorem output and preserve the original statements."""
from pathlib import Path
import hashlib
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
EXPECTED_SOURCES = {
    "Narayanan01.lean": "7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9",
    "Narayanan44RootWord.lean": "8add3c2e212541d4a206eacb403c00dee5d9bd16ee964d9f08f989fcc7df7de8",
    "Narayanan45RowRestoration.lean": "685751d564150a2a6ec107f55acacf58e20164bbbd8cc98a0fcf0a72dd65ec19",
}
for name, expected in EXPECTED_SOURCES.items():
    actual = hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
    assert actual == expected, (name, "statement source hash changed", actual)
    print(name + " SHA256 " + actual)
assert len(sys.argv) == 2, "Pass the actual R45 Lean axiom log"
output = Path(sys.argv[1]).read_text()
assert "error:" not in output and "sorryAx" not in output, "Lean error or sorry axiom"
name = "Narayanan45RowRestoration.finite_row_restoration"
audit = Path(__file__).with_name("lean_axioms.lean").read_text()
assert re.findall(r"^#print axioms ([\w.]+)$", audit, re.M) == [name]
matches = re.findall(r"'" + re.escape(name) + r"' depends on axioms:\s*\[([^\]]*)\]", output)
no_axioms = re.findall(r"'" + re.escape(name) + r"' does not depend on any axioms", output)
assert len(matches) + len(no_axioms) == 1, "Missing or ambiguous actual theorem axiom output"
actual = {a.strip() for a in matches[0].split(",") if a.strip()} if matches else set()
assert actual <= {"propext", "Classical.choice", "Quot.sound"}, actual
assert name + "." in output, "Missing actual #check type output"
print(name + ": exact finite-row theorem, standard axioms only")
