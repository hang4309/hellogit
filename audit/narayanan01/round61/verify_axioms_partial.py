#!/usr/bin/env python3
import json,re,sys
from pathlib import Path
if len(sys.argv)!=2: raise SystemExit("usage: verify_axioms.py AXIOMS_OUTPUT.txt")
text=Path(sys.argv[1]).read_text(encoding="utf-8",errors="replace")
allowed={"propext","Classical.choice","Quot.sound"}
lines=[x.strip() for x in text.splitlines() if "axioms:" in x]
expected=23
if len(lines)!=expected: raise SystemExit(f"expected {expected} axiom results, found {len(lines)}")
checked=[]
for i,line in enumerate(lines,1):
 rhs=line.split("axioms:",1)[1]
 names=re.findall(r"(?<![A-Za-z0-9_])(?:[A-Za-z_][A-Za-z0-9_]*)(?:\.[A-Za-z_][A-Za-z0-9_]*)*",rhs)
 bad=sorted(set(names)-allowed)
 if bad: raise SystemExit(f"unexpected axioms at theorem {i}: {bad}: {line}")
 checked.append({"index":i,"axioms":sorted(set(names))})
print(json.dumps({"status":"passed","theorem_count":len(checked),"allowed_axioms":sorted(allowed),"results":checked},indent=2,sort_keys=True))
