# Verification status (2026-11-29)

## Current classification

**Three normalized branches are now formally verified; the full original conjecture remains a proof candidate, not yet a complete Lean resolution.**

The research target is Conjecture 4.2 in Section 4.1 of Miller, Nikolakopoulos, and Srinivasan, arXiv:2605.19083v2. The exact source statement is the +2 equation, with the statistic (2(a+b)/\gcd(a,b)^2). The source's Remark 4.1 already proves (k\in\{3,4,6\}).

## Actual Lean results

Pinned Lean 4.36.0 + Mathlib v4.36.0 builds have succeeded on clean GitHub-hosted runners.

### Run 14 — core divisibility lemma
- Workflow: https://github.com/hang4309/hellogit/actions/runs/46166279886
- Tested commit: `0b787cac289d3bb8171bd41a6110c1fd8e0dcdc2`
- Explicit target: `lake build Main`
- Result: success, 18,252 Lake jobs.

### Run 22 — k=3 and k=4 normalized classifications
- Workflow: https://github.com/hang4309/hellogit/actions/runs/46168967062
- Tested commit: `13bfe190d662a2e8b928b1dd782b49bec110f6ba`
- Result: success, 18,252 Lake jobs.
- Verified declarations include the primitive divisibility lemma, k=3 parity/classification, and k=4 residue/classification.

### Run 30 — k=6 normalized classification
- Workflow: https://github.com/hang4309/hellogit/actions/runs/46169459506
- Tested commit: `c793a718c643f7e983557f563a81464a0759edd8`
- Result: success, 18,252 Lake jobs; Main built in 43 seconds.
- Verified declarations include k=6 residue and classification.

### Axiom audit

All declared theorem outputs were checked with `#print axioms`. Dependencies are limited to Lean's standard `propext`, `Classical.choice`, and `Quot.sound`; `coprime_not_both_even` uses only `propext` and `Quot.sound`. No `sorryAx`, `admit`, or custom axiom appears.

The automated axiom audit also passed:
- Workflow: https://github.com/hang4309/hellogit/actions/runs/46169825431
- Result: `axiom-audit: audited 40 declaration(s) under 'Main'; all within the allowlist [propext, Classical.choice, Quot.sound]`.

The CI workflow now enforces this allowlist on subsequent builds.

## Exact scope of the Lean proof

The current Lean file proves the following conditional normalized classification:

Given natural numbers x,y,g,T with gcd(x,y)=1, g*T=2(x+y), and
`T+(x+y)^2=(k+2)*x*y`,
the result is:
- k=3 implies T∈{1,5};
- k=4 implies T∈{2,3};
- k=6 implies T∈{4,8}.

It also proves the key divisibility lemma T | 2(k+2), plus all finite residue filters.

It does **not yet** formalize the complete original conjecture. Still missing:
1. Equivalence between the original rational equation and the cleared-denominator integer equation.
2. Gcd normalization from a,b to g,x,y, including proof that the source statistic is represented by T and the two normalized identities hold.
3. Vieta descent proving k∈{3,4,6}, unless the project explicitly treats Remark 4.1 as a cited prior theorem rather than reproving it.
4. The final theorem connecting the original equation directly to the three normalized classification results.
5. Six attainment witnesses in the final Lean theorem.

Therefore the correct claim is: **the three normalized k cases are formally verified in Lean; the complete original conjecture is not yet formally verified.**

## Remaining acceptance gates

1. Formalize rational/integer equation equivalence.
2. Formalize gcd normalization and the exact source statistic.
3. Formalize Vieta descent or explicitly scope it as a cited prior result.
4. Compose the exact final theorem and six attainment witnesses.
5. Confirm the automated axiom-audit workflow passes.
6. Have a human number theorist independently verify the Lean statement and proof.
7. Perform broader priority research, including author contact where appropriate.

Until those gates pass, use the wording **"proof candidate for Conjecture 4.2; normalized cases formally verified"**, not "solved conjecture".
