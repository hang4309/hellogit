# Verification status (2026-11-29)

## Current classification

**Unverified proof candidate — not a certified resolution.**

The repository contains an elementary argument for the six-value statement in Conjecture 4.2 of arXiv:2605.19083v2. The argument has been manually re-derived and checked for algebraic and parity consistency in this review. It has also been reviewed by AI agents.

That is not enough to claim a mathematically certified solution. In particular:

- No Lean 4 compilation has been performed.
- No Mathlib environment was available in the execution environment.
- Outbound DNS/network access from the execution container was unavailable, so the toolchain could not be installed.
- No human mathematician has independently checked the formal details.
- The literature/priority search is bounded, not exhaustive.

## Source alignment

The source paper's abstract concerns the +1 equation, but Conjecture 4.2 in Section 4.1 is explicitly the +2 equation:

    (a+2)/b + (b+2)/a = k

and claims the values of 2(a+b)/gcd(a,b)^2 are {1,2,3,4,5,8}, split by k=3,4,6. The current arXiv record is v2, last revised 27 May 2026. See:
- https://arxiv.org/abs/2605.19083
- https://arxiv.org/html/2605.19083v2 (Section 4.1, Conjecture 4.2)

The proof draft addresses this +2 conjecture, not the +1 theorem in the abstract. The paper already proves the possible k values in Remark 4.1; the new argument in the draft is the normalized-gcd classification.

## What would upgrade the status

1. Formalize the exact source statement in Lean 4 + Mathlib.
2. Compile in a pinned, reproducible toolchain.
3. Inspect all theorem dependencies and axioms.
4. Have a human number theorist independently verify the Lean statement matches the source conjecture and inspect the proof strategy.
5. Perform a broader priority search, including author contact where appropriate.

Until those gates pass, use the wording **"proof candidate for Conjecture 4.2"**, not "solved conjecture".
