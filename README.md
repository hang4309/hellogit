# Math Open Problem Sweep

AI-assisted exploration of tractable open problems in number theory, combinatorics, and related areas.

**Research snapshot:** 2026-11-29  
**Status:** public research archive. The informal proof is a candidate; three normalized cases are formally verified, but the complete source-to-theorem Lean formalization is not finished. Not human peer-reviewed and not a claim of global priority.

## Principal proof candidate

The target is Conjecture 4.2 in Section 4.1 of Steven J. Miller, Dimitrios Nikolakopoulos, and Anitha Srinivasan, *Fibonacci Numbers and Vieta Jumping for a Rational Diophantine Equation*, [arXiv:2605.19083v2](https://arxiv.org/html/2605.19083v2).

The source conjecture concerns the +2 equation and the statistic:

    T = 2(a+b)/gcd(a,b)^2

The proof draft gives an elementary classification of T. The source already proves k ∈ {3,4,6} in Remark 4.1; that prior result is credited.

- [Complete informal proof](papers/miller_4_2/PROOF.md)
- [Source references](papers/miller_4_2/REFERENCES.md)
- [Bounded novelty audit](papers/miller_4_2/NOVELTY.md)
- [Audit status](papers/miller_4_2/AUDIT.md)
- [Verification status](STATUS.md)

## Lean verification

Pinned Lean 4.36.0 + Mathlib v4.36.0 builds have compiled the normalized divisibility lemma and all three conditional cases:
- k=3: T ∈ {1,5}
- k=4: T ∈ {2,3}
- k=6: T ∈ {4,8}

The clean GitHub Actions run with automated axiom audit succeeded:
[Lean CI run 31](https://github.com/hang4309/hellogit/actions/runs/46169825431).

The axiom audit checked 40 declarations under namespace Main and accepted only `propext`, `Classical.choice`, and `Quot.sound`. No `sorryAx`, `admit`, or custom axiom was found.

**Important boundary:** the original rational equation, gcd normalization, and final theorem connecting them to the normalized cases are not yet fully formalized in Lean. Therefore this is not yet a Lean-verified resolution of the original conjecture. See [formalization scope](LEAN_FORMALIZATION_SCOPE.md) and [research checkpoint](RESEARCH_CHECKPOINT_2026-11-29.md).

## Other research outcomes

The research archive also records:
- OEIS A302184: an all-index recurrence proof and parameter extension, with novelty unconfirmed.
- OEIS A156276: an exact Euler-polynomial denominator formula and corrected recurrence onset.
- OEIS A324017: a counterexample to the literal third annotation and a valuation result.
- A302188, A302181, A385252: known-result corollaries or source-scope corrections, not claimed as new discoveries.
- CRIM and Erdős targets: finite computation and exploratory reductions only.

The full candidate database, computation outputs, audit records, LaTeX source, PDF, and checksum manifest are in the companion research archive. This GitHub repository is the curated public landing page and main proof record, not the entire archive mirrored file-by-file.

## Research integrity

- Finite searches are not presented as infinite proofs.
- Previously known corollaries and source errors are explicitly downgraded.
- AI contributions and verification boundaries are disclosed in [AI_DISCLOSURE.md](AI_DISCLOSURE.md).
- No institutional affiliation, human authorship credential, or journal review is implied.
