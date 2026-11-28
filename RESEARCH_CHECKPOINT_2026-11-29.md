# Research checkpoint — 2026-11-29

## Verified baseline

The last confirmed successful Lean build is GitHub Actions run 14:
- Run: https://github.com/hang4309/hellogit/actions/runs/46166279886
- Tested commit: `0b787cac289d3bb8171bd41a6110c1fd8e0dcdc2`
- Lean 4.36.0 / Mathlib v4.36.0
- `lake build Main`: success, 18,252 Lake jobs.
- `#print axioms` executed for all five declarations.
- No `sorryAx`, `admit`, or custom axiom appeared.

The compiled declarations prove the primitive normalized divisibility lemma and four finite divisor filters. They do not constitute a formalization of the full original conjecture.

## Current unverified extension

The research branch now adds:
- `coprime_not_both_even`;
- `k3_normalized_T_odd`;
- `k3_normalized_classification`.

These additions are committed but were not part of successful run 14. The next CI run must compile them before they are treated as verified.

## Current CI

Run 15 is the push-triggered build for commit `05b2457785f8b810f047f62aee1b273f19716b38`, which includes the new k=3 lemmas and the research-branch CI trigger:
https://github.com/hang4309/hellogit/actions/runs/46166934297

Its status must be checked before claiming the k=3 formalization compiled.

## Remaining proof obligations

1. Compile and audit the k=3 parity derivation and classification.
2. Formalize k=4 residue derivation from coprimality and the normalized equation; prove both parity branches.
3. Formalize k=6 residue derivation; rule out opposite parity using the divisor-of-16 constraint.
4. Prove the rational equation is equivalent to the cleared-denominator integer equation for positive a,b.
5. Normalize by g=gcd(a,b), derive x,y coprime and the two normalized identities, and identify T with the exact source statistic.
6. Formalize Vieta descent proving k∈{3,4,6}.
7. Compose the exact final classification theorem and six attainment witnesses.
8. Re-run a clean build, inspect final `#print axioms`, and obtain human mathematical review.
9. Continue bounded novelty and priority checks.

## Kill criteria

- Any counterexample to the exact source statement kills the claimed proof.
- Any mismatch between the Lean statement and source quantifiers/definitions downgrades the result.
- Any `sorryAx`, custom axiom, or unverified external trust boundary blocks certification.
- A passing partial build must never be described as a full conjecture proof.
