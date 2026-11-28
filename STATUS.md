# Verification status (2026-11-29)

## Current classification

**Unverified proof candidate — not a certified resolution.**

The repository contains an elementary argument for the six-value statement in Conjecture 4.2 of arXiv:2605.19083v2. The argument has been manually re-derived and checked for algebraic and parity consistency, and it has been reviewed by AI agents. It is not yet a Lean-verified theorem.

## Lean work now in the repository

A Lean 4 + Mathlib project has been added:
- `lean-toolchain`: pinned to Lean 4.36.0.
- `lakefile.lean`: pinned Mathlib dependency v4.36.0.
- `Main.lean`: formalizes the normalized primitive divisibility lemma and four finite divisor-classification lemmas; includes `#print axioms` commands.
- `.github/workflows/lean.yml`: clean GitHub-hosted CI build using `leanprover/lean-action@v1`.

The Lean file is an **intermediate formalization**, not yet a formalization of the complete original conjecture. Still missing:
1. deriving the normalized identities from the original equation using a=g*x and b=g*y;
2. formalizing the Vieta descent that restricts k to 3, 4, and 6;
3. formalizing the parity-to-residue calculations for each k;
4. composing those lemmas into the exact final classification theorem.

No compiler result is currently available. The repository Actions API has returned no workflow run or status for the CI-trigger commit at the time of this update. Therefore the code is **not claimed to compile**. A pull request was opened to trigger a clean PR build: https://github.com/hang4309/hellogit/pull/1.

## Environment limitation

The local research runtime has no `lean` or `lake` executable, and outbound DNS/network access is unavailable, so Lean/Mathlib cannot be installed locally. GitHub-hosted CI is the intended remote build route; its execution must be observed and logs inspected before any successful-build claim.

## Source alignment

The source paper's abstract concerns the +1 equation, but Conjecture 4.2 in Section 4.1 is explicitly the +2 equation:

    (a+2)/b + (b+2)/a = k

and claims the values of 2(a+b)/gcd(a,b)^2 are {1,2,3,4,5,8}, split by k=3,4,6. The arXiv record inspected is v2, last revised 27 May 2026. See:
- https://arxiv.org/abs/2605.19083
- https://arxiv.org/html/2605.19083v2 (Section 4.1, Conjecture 4.2)

The proof draft addresses this +2 conjecture, not the +1 theorem in the abstract. The paper already proves the possible k values in Remark 4.1; the proposed new argument is the normalized-gcd classification.

## What would upgrade the status

1. Complete the missing Lean lemmas listed above.
2. Obtain an actual successful pinned GitHub Actions build.
3. Inspect `#print axioms` output for the final theorem and relevant helper theorems.
4. Compare the Lean theorem against the source statement item-by-item.
5. Have a human number theorist independently verify the Lean statement and proof.
6. Perform a broader priority search, including author contact where appropriate.

Until those gates pass, use the wording **"proof candidate for Conjecture 4.2"**, not "solved conjecture".
