# Lean CI run 14

- Workflow: Lean formal verification
- Run ID: 46166279886
- Commit tested: `0b787cac289d3bb8171bd41a6110c1fd8e0dcdc2`
- Lean: 4.36.0
- Mathlib: v4.36.0
- Explicit command: `lake build Main`
- Result: **success**
- Lake build: 18,252 jobs completed.
- `#print axioms` executed for all five declarations in Main.lean.

Axiom dependencies printed:
- `normalized_divisibility`: `propext, Classical.choice, Quot.sound`
- `divisor_ten_odd`: `propext, Classical.choice, Quot.sound`
- `divisor_twelve_mod_eight_two`: `propext, Classical.choice, Quot.sound`
- `divisor_twelve_mod_eight_three_or_seven`: `propext, Classical.choice, Quot.sound`
- `divisor_sixteen_mod_sixteen`: `propext, Classical.choice, Quot.sound`

No `sorryAx`, `admit`, or custom axiom appears in the successful output.

Important scope boundary: this run verifies the intermediate normalized divisibility lemma and finite divisor filters. It does **not** verify the complete original conjecture, because the rational-equation equivalence, gcd normalization, Vieta descent, parity derivations, and final theorem are not yet formalized.

Full run: https://github.com/hang4309/hellogit/actions/runs/46166279886
