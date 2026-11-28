# Math Open Problem Sweep

AI-assisted exploration of tractable open problems in number theory, combinatorics, and related areas.

**Research snapshot:** 2026-11-28  
**Status:** research archive; not a peer-reviewed publication or a claim of priority.

## Principal proof candidate

The main dossier contains a complete elementary proof draft of Conjecture 4.2 in:

Steven J. Miller, Dimitrios Nikolakopoulos, and Anitha Srinivasan, *Fibonacci Numbers and Vieta Jumping for a Rational Diophantine Equation*, [arXiv:2605.19083v2](https://arxiv.org/abs/2605.19083).

The draft proves the six-value classification for
`T = 2(a+b)/gcd(a,b)^2`
under the stated positive-integer and integral-`k` hypotheses.

- [Proof](papers/miller_4_2/PROOF.md)
- [LaTeX source](papers/miller_4_2/proof.tex)
- [Independent AI review](audit/miller_review/REVIEW.md)
- [Fresh verification report](audit/fresh_verifier/VERIFICATION.md)
- [Bounded novelty audit](papers/miller_4_2/NOVELTY.md)

The proof passed two AI review/verification stages and the exact-check replay in this archive. **No human peer review, Lean compilation, or global priority certification is claimed.** The original source still labels the target as Conjecture 4.2 in v2; the novelty search is bounded, not exhaustive.

## Other dossiers

- OEIS A302184: all-index recurrence proof and parameter extension; originality remains unconfirmed.
- OEIS A156276: exact denominator formula and corrected recurrence onset.
- OEIS A324017: counterexample to the literal third annotation and a valuation result.
- A302188, A302181, A385252: retained as known-result corollaries or source-scope corrections, not claimed as new discoveries.
- CRIM and Erdős targets: finite computation and exploratory reductions only.

## Reproduce

Requires Python 3.12+ and SymPy 1.14.0; C++17 is used only for optional CRIM runs.

```bash
python3 -m pip install -r requirements.txt
python3 verify_all.py
```

The verifier checks the SHA-256 manifest and replays 11 exact-check entry points in a temporary copy. Passing these checks does not replace the written proofs and does not certify novelty.

## Research integrity

- No `sorry`, `admit`, or unverified Lean claim is used.
- Finite searches are not presented as infinite proofs.
- Previously known corollaries and source errors are explicitly downgraded.
- AI contributions and verification boundaries are disclosed.
- No institutional affiliation, human authorship credential, or journal review is implied.

See [Chinese summary](SUMMARY_ZH.md), [candidate database](CANDIDATES.md), [status ledger](STATUS_LEDGER.md), [novelty report](NOVELTY_REPORT.md), and [AI disclosure](AI_DISCLOSURE.md).
