# Lean CI run 31 — automated axiom audit

- Workflow: https://github.com/hang4309/hellogit/actions/runs/46169825431
- Lean 4.36.0 / Mathlib v4.36.0
- Explicit target: `lake build Main`
- Result: **success**
- Lake build: 18,252 jobs completed.
- Automated `axiom-audit: true` step: **success**.

The audit reported:

    axiom-audit: audited 40 declaration(s) under 'Main';
    all within the allowlist [propext, Classical.choice, Quot.sound].

The build also printed the dependencies for the normalized divisibility lemma and all three k-branch residue/classification theorems. No `sorryAx`, `admit`, or custom axiom appears.

Scope remains partial: the original rational-equation equivalence, gcd normalization, and final theorem connecting the source problem to the normalized cases are not yet formalized.
