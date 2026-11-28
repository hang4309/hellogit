# GitHub-first prior-art audit: OEIS A343368 Conjecture 1

**Checked:** 29 November 2026 (UTC+8)  
**Disposition:** already refuted in public prior art before this project's work; do not claim discovery or priority.

## Source statement

[OEIS A343368](https://oeis.org/A343368) counts representations
`floor((a^3+b^3)/3) + floor((c^3+d^3)/5)`
with nonnegative integers `a>b` and `c>=d`. Conjecture 1 asserts that the count is positive for every nonnegative integer.

## Exact GitHub prior art located

A GitHub-first search for `A343368`, the literal floor/cube expression, and related conjecture wording found two dedicated public repositories owned by `guirguispierre`:

1. [oeis-a343368-disproof](https://github.com/guirguispierre/oeis-a343368-disproof)
   - Initial disproof commit: [e847385](https://github.com/guirguispierre/oeis-a343368-disproof/commit/e84738546b384d1f83bcc5d6cdcbc69bd0a1d8d2), dated 2026-11-27 04:22:18 UTC.
   - Exact Python exhaustive enumeration from the definition.
   - Checks the six worked examples listed by OEIS, then verifies `a(101)=a(108)=0`.
   - Follow-up commit [459f8e6](https://github.com/guirguispierre/oeis-a343368-disproof/commit/459f8e6acf24d7b33521b29d4559894495ad5ef3), dated 2026-11-27 05:03:30 UTC, adds a C reachability sweep reporting exactly two failures in `[0,10^8]`.

2. [oeis-a343368-lean](https://github.com/guirguispierre/oeis-a343368-lean)
   - Initial Lean proof commit: [30cebf0](https://github.com/guirguispierre/oeis-a343368-lean/commit/30cebf0635076d92cc180c2edbae355d4801eb30), dated 2026-11-27 05:02:54 UTC.
   - Lean 4 / Mathlib formalizes the literal statement, proves `a(101)=0`, and derives `Conjecture 1 false`.
   - The README records the theorem axiom closures as `[propext, Quot.sound]`.

These commits predate the first commits on this project's A343368 branch (28 November 2026). The other repository's single counterexample at 101 is already sufficient to refute the universal conjecture; the second counterexample at 108 and an independent proof do not create a novel result.

## Our independent reproduction

This project's branch `oeis-a343368-c1-20261129` independently reproduced both zero counts with exact integer arithmetic and a Lean proof attempt. The result is retained only as a reproducibility and audit record. Draft PR [#3](https://github.com/hang4309/open-math-research/pull/3) was closed without merging after the prior art was found.

## Email check

The connected personal Gmail account was searched for `A343368`, the conjecture wording, the source authors' addresses, and recent GitHub research notifications. The relevant messages were automated GitHub Actions failure notifications for this project's runs. No correspondence from the OEIS conjecture's author or the prior-art repository owner was found in the accessible mailbox results. This is not evidence that no such correspondence exists in other accounts.

## Search boundary

This is a positive prior-art finding, not a global literature survey. The GitHub repository and Lean artifacts are enough to classify this candidate as already solved. A broader MathSciNet/zbMATH review is unnecessary for the novelty decision because the exact result and formal proof are already public.

**Decision:** kill A343368 Conjecture 1 as a new-research target. Preserve the branch as an independently reproducible audit; do not merge or publish it as an original discovery.
