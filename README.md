# Math Open Problem Sweep

AI-assisted exploration of tractable open problems in number theory, combinatorics, and related areas.

**Research snapshot:** 2026-11-29 (UTC+8)  
**Complete Lean verification:** 2026-11-29 (UTC+8)  
**Status:** public research archive; not a peer-reviewed publication or a claim of priority.

## Principal result: complete formal verification

This branch contains an elementary proof and a complete Lean formalization of the statement labelled Conjecture 4.2 in:

Steven J. Miller, Dimitrios Nikolakopoulos, and Anitha Srinivasan, *Fibonacci Numbers and Vieta Jumping for a Rational Diophantine Equation*, [arXiv:2605.19083v2](https://arxiv.org/abs/2605.19083v2).

The proof classifies T = 2(a+b)/gcd(a,b)^2 under the original positive-integer and integral-k hypotheses.

- [Complete proof in readable Markdown](papers/miller_4_2/PROOF.md)
- [Source references](papers/miller_4_2/REFERENCES.md)
- [Bounded novelty audit](papers/miller_4_2/NOVELTY.md)
- [Audit status](papers/miller_4_2/AUDIT.md)
- [GitHub-first public prior-art sweep](audit/priority/GITHUB_PUBLIC_REPO_SWEEP.md)
- [AI disclosure](AI_DISCLOSURE.md)
- [Complete formal verification report](FORMALIZATION.md)
- [Lean proof source](Main.lean) and [independent import check](Audit.lean)
- [Chinese verification summary](VERIFICATION_SUMMARY_ZH.md)
- [24-hour Pro research protocol](RESEARCH_PROTOCOL_24H.md)

The full formalization passed [GitHub Actions run 46195962131](https://github.com/hang4309/open-math-research/actions/runs/46195962131) on the renamed public repository. Both `lake build Main` and the separate `lake env lean Audit.lean` check succeeded. The final theorem includes the original rational equation, arbitrary integer k, positive a,b, the squared gcd denominator, all three per-k clauses, and six attainment witnesses. All final axiom outputs contain only `propext, Classical.choice, Quot.sound`.

[Independent AI review](audit/full_statement/REVIEW.md) checked the source statement and actual CI logs. [A fresh bounded priority audit](audit/priority/PRIORITY_REFRESH.md) found no independent exact later resolution in its searches. Originality, human peer review, journal acceptance of this proof, and author endorsement remain unconfirmed. The tested proof source is frozen; this branch's later documentation updates preserve its hash.

## Other research outcomes

The complete research archive also records:
- OEIS A302184: an all-index recurrence proof and parameter extension, with novelty unconfirmed.
- OEIS A156276: an exact Euler-polynomial denominator formula and corrected recurrence onset.
- OEIS A324017: a counterexample to the literal third annotation and a valuation result.
- A302188, A302181, A385252: known-result corollaries or source-scope corrections, not claimed as new discoveries.
- CRIM Conjecture 4 (ordinary staircase Grundy values): admitted after GitHub-first prior-art review. The public 17-state CRIM P/N automaton now proves the complete SG-zero classification of all four child families, with no restriction on total parameter parity: `Z_L` iff its outer lengths have opposite parity, `Z_R` iff its outer lengths have the same parity, `D` iff its outer lengths have the same parity, and `T` iff its two outer lengths have opposite parity. It also proves `P(a,b)` is never SG zero. This does not determine the positive Grundy values or prove the staircase conjecture; see the [automaton reduction](research/CRIM4_AUTOMATON_FAMILY_REDUCTION.md) and [direct source-theorem subfamily proofs](research/CRIM4_PROVED_SUBFAMILIES.md). It is the staircase slice of the square-rectair conjecture; the only public Lean refutation found is at the unrelated `r=1` boundary. The exact reduction is to `P(a,b)=(1^a,2,1^b)`, with a complete option taxonomy and direct mex-mask CI checks. The four child-family conjectures now have exact middle-gap parity patterns: `Z_L`, `Z_R`, and `D` alternate between SG 0 and 2 according to the central gap; `T` is SG 2; even-sum `P` has the off-diagonal 1/3 split. The balanced-rectair meld theorem proves the `Z_R` SG-0 subcase with all three parameters even. Strict C and independent Python parity checks pass in [C run 46205562280](https://github.com/hang4309/open-math-research/actions/runs/46205562280) and [Python run 46205578532](https://github.com/hang4309/open-math-research/actions/runs/46205578532), including 219 independently checked child-family positions. No infinite proof yet; see [the prior-art audit](audit/priority/CRIM4_STAIRCASE_SG_PRIOR_ART.md), [proof plan](research/CRIM4_STAIRCASE_SG_PROOF_PLAN.md), [one-domino option taxonomy](research/CRIM4_ONE_DOMINO_OPTIONS.md), [T-family exhaustive option audit](research/CRIM4_T_FAMILY_OPTION_AUDIT.md), [positive-nimber proof plan](research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md), [composition-game encoding](research/CRIM4_COMPOSITION_GAME.md), and [draft PR #5](https://github.com/hang4309/open-math-research/pull/5).
- CRIM and Erdős targets: finite computation and exploratory reductions only.
- Gupta, arXiv:2606.22614v3, Conjecture 5.18: the uniform sharp correction-degree bound remains explicitly open in the source's central range. The exact computational certificate for the first central case `(d,s)=(10,5)` was merged in [PR #4](https://github.com/hang4309/open-math-research/pull/4), with three transfer engines, Newton coefficients, hold-outs and strict CI; see [the result note](research/GUPTA_D10_S5_RESULT.md) and [prior-art audit](audit/priority/GUPTA_5_18_PRIOR_ART.md). This is one fixed case, not a proof of the uniform conjecture.
- OEIS A343368 Conjecture 1: exact counterexamples at 101 and 108 were independently reproduced, but the same disproof and a Lean kernel proof were already public on 27 November 2026; see the [prior-art audit](audit/priority/OEIS_A343368_PRIOR_ART.md). No novelty claim is made.
- OEIS A397434: killed after finding a complete paper proof and multiple public Lean formalizations; see the [prior-art audit](audit/priority/OEIS_A397434_PRIOR_ART.md).

The full 32-candidate database, research archive, exact computation outputs, audit records, LaTeX source, two-page PDF, and checksum manifest are distributed in the companion ZIP archive supplied with this release. This GitHub repository is the curated public landing page and main proof record, not the entire ZIP mirrored file-by-file.

## Research integrity

- Finite searches are not presented as infinite proofs.
- Previously known corollaries and source errors are explicitly downgraded.
- AI contributions and verification boundaries are disclosed.
- No institutional affiliation, human authorship credential, or journal review is implied.
