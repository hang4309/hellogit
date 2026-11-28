# Verification status (2026-11-29)

## Current classification

**Unverified proof candidate for the full conjecture; one central lemma is now Lean-compiled.**

The repository contains an elementary argument for the six-value statement in Conjecture 4.2 of arXiv:2605.19083v2. The exact source statement and the distinction between the +1 abstract equation and the +2 Conjecture 4.2 are documented in the proof dossier.

## Actual Lean result

A pinned Lean 4.36.0 + Mathlib v4.36.0 GitHub Actions build has now succeeded on a clean GitHub-hosted runner.

- Successful workflow run: https://github.com/hang4309/hellogit/actions/runs/46166279886
- PR: https://github.com/hang4309/hellogit/pull/1
- Tested commit: `0b787cac289d3bb8171bd41a6110c1fd8e0dcdc2`
- Explicit target: `lake build Main`
- Build result: `Build completed successfully (18252 jobs).`
- `#print axioms` was executed for all five declared theorems.
- No `sorryAx`, `admit`, or custom axiom appears in their dependency lists.

The observed dependencies are:
- `normalized_divisibility`: `propext, Classical.choice, Quot.sound`
- Four finite divisor-filter lemmas: `propext, Classical.choice, Quot.sound`

These are Lean/Mathlib's standard logical axioms; the important check is that no `sorryAx` or user-added axiom remains.

## Exact scope of the Lean proof

The compiled file currently formalizes:
1. The primitive normalized divisibility lemma: from coprimality and the two normalized identities, derive (T \mid 2(k+2)).
2. Four finite divisor filters for the k=3, k=4, and k=6 residue classes.

It does **not yet** formalize the complete original conjecture. Still missing:
1. The equivalence between the original rational equation and its cleared-denominator integer equation.
2. The gcd normalization from a,b to g,x,y and the identification of T with the source expression (2(a+b)/\gcd(a,b)^2).
3. The Vieta descent proof that k is in {3,4,6}.
4. Derivation of all parity and modular-residue hypotheses from the original equation.
5. The composed final theorem and six attainment witnesses.

Therefore the correct claim is: **the central divisibility lemma and finite residue filters are formally verified in Lean; the full conjecture is not yet formally verified.**

## Source alignment

The source paper's abstract concerns the +1 equation, but Conjecture 4.2 in Section 4.1 is explicitly the +2 equation:

    (a+2)/b + (b+2)/a = k

and claims the values of (2(a+b)/\gcd(a,b)^2) are {1,2,3,4,5,8}, split by k=3,4,6. The inspected arXiv record is v2, last revised 27 May 2026. See:
- https://arxiv.org/abs/2605.19083
- https://arxiv.org/html/2605.19083v2 (Section 4.1, Conjecture 4.2)

The source already proves the possible k values in Remark 4.1; the proposed new argument is the normalized-gcd classification.

## Remaining acceptance gates

1. Complete the missing Lean lemmas listed above.
2. Inspect the final theorem's `#print axioms` output.
3. Compare the Lean theorem against the source statement item-by-item.
4. Have a human number theorist independently verify the Lean statement and proof.
5. Perform a broader priority search, including author contact where appropriate.

Until those gates pass, use the wording **"proof candidate for Conjecture 4.2"**, not "solved conjecture".
