# Verification status (2026-11-29)

## Current classification

**Unverified proof candidate for the full conjecture; central divisibility and k=3 normalized case are now Lean-compiled.**

The repository contains an elementary argument for the six-value statement in Conjecture 4.2 of arXiv:2605.19083v2. The exact source statement and the distinction between the +1 abstract equation and the +2 Conjecture 4.2 are documented in the proof dossier.

## Actual Lean results

Pinned Lean 4.36.0 + Mathlib v4.36.0 builds have succeeded on clean GitHub-hosted runners.

### Run 14 — core divisibility lemma
- Workflow: https://github.com/hang4309/hellogit/actions/runs/46166279886
- Tested commit: `0b787cac289d3bb8171bd41a6110c1fd8e0dcdc2`
- Explicit target: `lake build Main`
- Result: success, 18,252 Lake jobs.
- `#print axioms` executed for five declarations.
- No `sorryAx`, `admit`, or custom axiom appeared.

### Run 17 — k=3 parity and classification
- Workflow: https://github.com/hang4309/hellogit/actions/runs/46167179724
- Tested commit: `aa8a74062c8ecd7d3198dfa67e35981b69fea3ca`
- Explicit target: `lake build Main`
- Result: success, 18,252 Lake jobs.
- Compiled `coprime_not_both_even`, `k3_normalized_T_odd`, and `k3_normalized_classification`.
- Run 17 did not yet print axioms for the new k=3 declarations; those commands have since been added and require a follow-up build.

Run 14's five declarations depend only on `propext, Classical.choice, Quot.sound`; no `sorryAx` or user-added axiom appears. The final audit for all new declarations is pending the follow-up build.

## Exact scope of the Lean proof

The compiled file now formalizes:
1. The primitive normalized divisibility lemma: from coprimality and the two normalized identities, derive (T \mid 2(k+2)).
2. Four finite divisor filters for the k=3, k=4, and k=6 residue classes.
3. The fact that coprime x,y cannot both be even.
4. The k=3 parity result (T\bmod2=1).
5. The normalized k=3 classification (T\in\{1,5\}), conditional on the normalized identities.

It does **not yet** formalize the complete original conjecture. Still missing:
1. The equivalence between the original rational equation and its cleared-denominator integer equation.
2. The gcd normalization from a,b to g,x,y and the identification of T with the source expression (2(a+b)/\gcd(a,b)^2).
3. The Vieta descent proof that k is in {3,4,6}.
4. Derivation of the k=4 and k=6 parity/modular-residue hypotheses from the original equation.
5. The composed final theorem and six attainment witnesses.

Therefore the correct claim is: **the core divisibility lemma and normalized k=3 case are formally verified in Lean; the full conjecture is not yet formally verified.**

## Remaining acceptance gates

1. Complete k=4 and k=6 normalized residue classifications in Lean.
2. Formalize rational/integer equation equivalence and gcd normalization.
3. Formalize Vieta descent.
4. Compose the exact final theorem and six attainment witnesses.
5. Inspect final `#print axioms` output.
6. Have a human number theorist independently verify the Lean statement and proof.
7. Perform a broader priority search, including author contact where appropriate.

Until those gates pass, use the wording **"proof candidate for Conjecture 4.2"**, not "solved conjecture".
