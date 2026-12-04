#!/usr/bin/env python3
"""Fail closed on missing declarations, changed original statement, or extra axioms."""
from pathlib import Path
import hashlib
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
EXPECTED_OLD_SHA = "7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9"
old = ROOT / "Narayanan01.lean"
assert hashlib.sha256(old.read_bytes()).hexdigest() == EXPECTED_OLD_SHA, "Original exact statement bytes changed"
assert len(sys.argv) == 3, "Pass original-statement and root-word axiom logs"
for audit, log in zip(
    [ROOT / "audit/narayanan01/lean_axioms.lean", Path(__file__).with_name("lean_axioms.lean")],
    map(Path, sys.argv[1:]),
):
    expected = re.findall(r"^#print axioms ([\w.]+)$", audit.read_text(), re.M)
    assert len(expected) == (11 if audit.parent.name != "round44" else 12)
    text = log.read_text()
    assert "error:" not in text and "sorryAx" not in text, "Lean error or sorry in actual output"
    for name in expected:
        matches = re.findall(r"'" + re.escape(name) + r"' depends on axioms:\s*\[([^\]]*)\]", text)
        no_axioms = re.findall(r"'" + re.escape(name) + r"' does not depend on any axioms", text)
        assert len(matches) + len(no_axioms) == 1, (name, "missing/ambiguous axiom output")
        actual = {a.strip() for a in matches[0].split(",") if a.strip()} if matches else set()
        assert actual <= ALLOWED, (name, actual - ALLOWED)
        print(name + ": standard axioms only")
print("Original statement SHA256 " + EXPECTED_OLD_SHA + "; 23 exact declarations checked")
