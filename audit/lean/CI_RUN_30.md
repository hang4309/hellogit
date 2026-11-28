# Lean CI run 30 — all three normalized cases

- Workflow: https://github.com/hang4309/hellogit/actions/runs/46169459506
- Tested commit: `c793a718c643f7e983557f563a81464a0759edd8`
- Lean 4.36.0 / Mathlib v4.36.0
- Explicit target: `lake build Main`
- Result: **success**
- Lake build: 18,252 jobs completed; Main built in 43 seconds.

Verified:
- Core primitive divisibility lemma (T\mid2(k+2)).
- k=3 normalized residue and classification (T\in\{1,5\}).
- k=4 normalized residue and classification (T\in\{2,3\}).
- k=6 normalized residue and classification (T\in\{4,8\}).
- All six finite residue-filter/attainment-related helper declarations in the current file.

The `#print axioms` output for every declaration lists only standard dependencies `propext`, `Classical.choice`, and `Quot.sound` (the coprime-even lemma uses only `propext` and `Quot.sound`). No `sorryAx`, `admit`, or custom axiom appears.

Scope: this verifies the normalized classification under coprimality and the two normalized identities. The original rational-equation equivalence, gcd normalization, Vieta descent, and final theorem connecting the original problem to the normalized theorem remain to be formalized.
