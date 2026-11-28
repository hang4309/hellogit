# Formal verification status

## Environment and pinned dependencies

- Lean: `leanprover/lean4:v4.36.0`
- Mathlib: `v4.36.0`
- Exact dependency revisions are locked in `lake-manifest.json`.
- GitHub Actions uses `leanprover/lean-action@v1` and explicitly runs `lake build Main`.

## Successful build

The clean GitHub Actions run https://github.com/hang4309/hellogit/actions/runs/46166279886 completed successfully for commit `0b787cac289d3bb8171bd41a6110c1fd8e0dcdc2`.

The explicit target build completed successfully with 18,252 Lake jobs. The file emitted `#print axioms` for all five theorems.

Observed axiom dependencies:
- `normalized_divisibility`: `propext, Classical.choice, Quot.sound`
- Four finite divisor filters: `propext, Classical.choice, Quot.sound`

No `sorryAx`, `admit`, or custom axiom appears in the successful build output.

## Formalization scope

This is a **partial formalization**, not the complete original conjecture. It compiles:
- the primitive normalized divisibility lemma;
- finite divisor filters for the three k cases.

Still to formalize:
- rational/integer equation equivalence;
- gcd normalization and the exact source statistic;
- Vieta descent;
- derivation of parity and residue hypotheses;
- the final classification theorem and attainment witnesses.

The successful build validates only the declarations actually present in `Main.lean`. It does not validate the unformalized parts of the informal proof, nor establish novelty or human peer review.
