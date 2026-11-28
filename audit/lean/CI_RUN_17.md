# Lean CI run 17 — k=3 normalized classification

- Workflow: https://github.com/hang4309/hellogit/actions/runs/46167179724
- Tested commit: `aa8a74062c8ecd7d3198dfa67e35981b69fea3ca`
- Lean 4.36.0 / Mathlib v4.36.0
- Explicit command: `lake build Main`
- Result: **success**
- Lake build: 18,252 jobs completed.

New declarations compiled in this run:
- `coprime_not_both_even`
- `k3_normalized_T_odd`
- `k3_normalized_classification`

No `sorryAx` or custom axiom was reported in the compilation output. This run printed axioms for the original five declarations only; explicit `#print axioms` commands for the new declarations were added in the next commit and are pending a follow-up build.

Scope remains partial: this proves the normalized k=3 case under its normalized hypotheses. It does not formalize the original rational equation, gcd normalization, Vieta descent, k=4/k=6 residue derivations, or the full conjecture.
