#!/usr/bin/env python3
"""Verify #print axioms output for all R56-R58 local Lean theorems."""
import json
import re
import sys
from pathlib import Path

if len(sys.argv) != 2:
    raise SystemExit("usage: verify_axioms.py AXIOMS_OUTPUT.txt")

path = Path(sys.argv[1])
text = path.read_text(encoding="utf-8", errors="replace")
allowed = {"propext", "Classical.choice", "Quot.sound"}
lines = [line.strip() for line in text.splitlines() if "axioms:" in line]
expected_count = 31

if len(lines) != expected_count:
    raise SystemExit(
        f"expected {expected_count} #print axioms results, found {len(lines)}"
    )

checked = []
for index, line in enumerate(lines, start=1):
    rhs = line.split("axioms:", 1)[1]
    names = re.findall(
        r"(?<![A-Za-z0-9_])(?:[A-Za-z_][A-Za-z0-9_]*)(?:\.[A-Za-z_][A-Za-z0-9_]*)*",
        rhs,
    )
    unexpected = sorted(set(names) - allowed)
    if unexpected:
        raise SystemExit(
            f"unexpected axiom dependency on result {index}: {unexpected}; line={line}"
        )
    checked.append({"index": index, "axioms": sorted(set(names))})

result = {
    "status": "passed",
    "theorem_count": len(checked),
    "allowed_axioms": sorted(allowed),
    "results": checked,
}
print(json.dumps(result, indent=2, sort_keys=True))
