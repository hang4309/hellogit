# Math Open Problem Sweep

AI-assisted exploration of tractable open problems in number theory, combinatorics, and related areas.

**Research snapshot:** 2026-11-28  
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

The full formalization passed [GitHub Actions run 46170355328](https://github.com/hang4309/hellogit/actions/runs/46170355328) at commit `45d4267cf037dbed18a3b62f72c5bdcc9b6f708f`. Both `lake build Main` and the separate `lake env lean Audit.lean` check succeeded. The final theorem includes the original rational equation, arbitrary integer k, positive a,b, the squared gcd denominator, all three per-k clauses, and six attainment witnesses. All final axiom outputs contain only `propext, Classical.choice, Quot.sound`.

[Independent AI review](audit/full_statement/REVIEW.md) checked the source statement and actual CI logs. [A fresh bounded priority audit](audit/priority/PRIORITY_REFRESH.md) found no independent exact later resolution in its searches. Originality, human peer review, journal acceptance of this proof, and author endorsement remain unconfirmed. The tested proof source is frozen; this branch's later documentation updates preserve its hash.

## Other research outcomes

The complete research archive also records:
- OEIS A302184: an all-index recurrence proof and parameter extension, with novelty unconfirmed.
- OEIS A156276: an exact Euler-polynomial denominator formula and corrected recurrence onset.
- OEIS A324017: a counterexample to the literal third annotation and a valuation result.
- A302188, A302181, A385252: known-result corollaries or source-scope corrections, not claimed as new discoveries.
- OEIS A343368: independently reproduced exact counterexamples at n=101 and n=108, but the same disproof and Lean proof were already public on 2026-11-27; see the [prior Python/C repository](https://github.com/guirguispierre/oeis-a343368-disproof), [prior Lean repository](https://github.com/guirguispierre/oeis-a343368-lean), and this branch's [prior-art audit](research/GITHUB_FIRST_TRIAGE_2026-11-29.md). No novelty claim is made.
- CRIM and Erdős targets: finite computation and exploratory reductions only.

The full 32-candidate database, research archive, exact computation outputs, audit records, LaTeX source, two-page PDF, and checksum manifest are distributed in the companion ZIP archive supplied with this release. This GitHub repository is the curated public landing page and main proof record, not the entire ZIP mirrored file-by-file.

## Research integrity

- Finite searches are not presented as infinite proofs.
- Previously known corollaries and source errors are explicitly downgraded.
- AI contributions and verification boundaries are disclosed.
- No institutional affiliation, human authorship credential, or journal review is implied.
