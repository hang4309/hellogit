# Verification status — 2026-11-29 (UTC+8)

## Current branch
`lean-complete-proof-20261129` contains a complete formal proof candidate for
Conjecture 4.2 of arXiv:2605.19083v2, plus six exact attainment witnesses.
**The complete candidate is awaiting an actual successful CI build.**

The independently confirmed baseline is commit
`13bfe190d662a2e8b928b1dd782b49bec110f6ba`, whose core divisor lemma,
k=3 classification, k=4 classification, and all ten axiom audits passed:
https://github.com/hang4309/hellogit/actions/runs/46168967062

This branch adds:
- A finite modulo-16 certificate checked with ordinary Lean `decide`.
- The k=6 normalized classification.
- Rational denominator clearing and exact gcd normalization.
- Strong-induction Vieta descent proving k is 3, 4, or 6.
- The final theorem with arbitrary integer k and positive natural a,b.
- All six attainment witnesses and an exact-range equivalence.
- A separate `Audit.lean` importing module that restates the original
  rational expression with the squared gcd denominator.

No complete-formalization claim is made until the exact branch commit passes
`lake build Main`, `lake env lean Audit.lean`, and the final axiom audit.
Source correctness, machine checking, originality, and human peer review
are separate questions. A successful Lean run cannot establish novelty.

This independent branch was created because the earlier validation branch
continued receiving parallel commits; no earlier branch was reset or merged.
