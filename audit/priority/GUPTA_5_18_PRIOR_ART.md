# Prior-art and scope audit: Gupta Conjecture 5.18, first central case

**Checked:** 29 November 2026 (UTC+8)  
**Target:** arXiv:2606.22614v3, Section 5, Conjecture 5.18 (Sharp correction degree).  
**Current disposition:** the uniform conjecture is explicitly still open in the latest inspected source. The fixed case `(d,s)=(10,5)` is not displayed among the paper's certified correction formulas and no independent public proof of this exact case was found in the bounded search. A computational exact certificate for this one case is being independently reproduced here.

## Primary source and exact statement

The latest 89-page manuscript is [arXiv:2606.22614v3](https://arxiv.org/pdf/2606.22614v3), dated 13 November 2026. The arXiv++ indexed record confirms that v3 consolidates the earlier [2606.22614](https://arxiv.org/abs/2606.22614) and [2607.05567](https://arxiv.org/abs/2607.05567) preprints.

The exact statement appears at PDF page 63 (Section 5, Conjecture 5.18):
`deg_n B_d^(s)(n) <= d-s-1` for every `d>=4` and `2<=s<=d-2`.

The same page explicitly says the established bounds do not prove the cap in the central range `d>=10`, `5<=s<=d-5`. Section 7 repeats that it remains open in precisely that range. Thus `(d,s)=(10,5)` is the first central case.

## Relevant already-published results that must not be duplicated or overclaimed

The same source proves:
- General correction degree at most `d-3` (Theorem 5.1 / integer Newton law).
- Additional bounds in Theorem 5.17, including a cubic bound at `s=d-4`.
- The sharp cap for `s<=4` or `s>=d-4`, leaving only the stated central range.
- Explicit correction formulas in Table 2 for `d<=7`, plus extra `d=8` formulas and the `s=d-2` formulas through `d=10`.

The source does **not** list `B_10^(5)(n)` among those certified correction formulas. Its Appendix B's explicit high-region polynomial `p_10(m,n)` is not the same object as the short-side correction `B_10^(5)(n)=E_10(5,n)-p_10(5,n)`.

The consolidated sequel [arXiv:2607.05567v3](https://arxiv.org/abs/2607.05567) and the author's public [Lean counting project](https://github.com/ChakshuGupta13/lab/tree/main/math/gupta2026degseq/lean/counting) prove the coarser total-degree bound for the non-single-side remainder, `degree <= d-3`, and selected total-degree/degree-three/four results. The author's [project README](https://github.com/ChakshuGupta13/lab/blob/main/math/gupta2026degseq/README.md) explicitly labels boundary correction as conjectured (with finite checks through d=11 at the first excluded dimension) and says the Lean release does not formalize the remaining boundary correction claims. This coarser theorem is related but does not imply the sharper Conjecture 5.18.

## GitHub-first exact search

Queries used:
- `"2606.22614"`, `"2607.05567"`, `"Conjecture 5.18"`
- `"B_10^(5)"`, `"B_{10}^{(5)}"`, `"beta_5=0" "Miura-ori"`
- `"d=10" "s=5" "Gupta" "Miura"`
- `"deg B" "d-s-1" "2606.22614"`
- Issue searches for the same identifiers and exact case.

No independent repository, issue, PR, commit, Lean theorem or proof artifact for the exact sharp central correction bound was located. The only substantive public implementation found is the source author's repository above, which explicitly discloses the boundary correction gap. Generic matches for the phrase “Conjecture 5.18” were unrelated mathematical topics and discarded.

The source author's code repository contains the high-region interpolation `p_10` and general transfer engines, but no public `B_10^(5)` correction certificate was located at the pinned revision `064e1a5551c1616ca7623a06f8989e742b2b31ee`. Its public code is used as a pinned input to our independent reproducibility script, not represented as independent authorship.

## Email check

The connected Gmail account was searched for `2606.22614`, `2607.05567`, `Gupta`, `Miura-ori`, the exact correction-degree wording and recent GitHub notifications. No correspondence about a solution or priority was found in the accessible results. This does not establish that no such correspondence exists in another mailbox.

## Our exact fixed-case certificate

The branch `gupta-d10-s5-20261129` computes `E_10(5,n)` at `n=9,...,18` using three distinct transfer implementations from the author's pinned public code:
1. Numba column transfer `Ed_DP_capped_nb2`;
2. separate Python pair-DP `Ed_DP`;
3. anchored full-polynomial transfer `vpoly`.

For every tested n, all three exact integer counts agree. Subtracting the published `p_10(5,n)` gives an exact Newton expansion for `B_10^(5)(n)`. The eight values `n=9,...,16` determine the degree-at-most-seven polynomial supplied by the source's Theorem 5.1; `n=17,18` are hold-outs.

The resulting coefficients are `beta_0=275236874/5`, `beta_1=138879627/35`, `beta_2=-55332`, `beta_3=-14372`, `beta_4=2896`, and `beta_5=beta_6=beta_7=0`. Since `beta_4 != 0`, the degree is exactly four, matching the conjectured cap `d-s-1=4`.

The printed Appendix-B formula for `p_10` and the author's interpolation code differ by the affine polynomial `137300147/35*(m+n)`. The difference has degree one, so it cannot change `beta_l` for `l>=2`; the audit script verifies this exact identity on all 25 unisolvent nodes. The discrepancy is explicitly disclosed and should be clarified with the author before any publication claim.

This is one fixed case, conditional on the source polynomiality theorem and exact transfer implementations. It is not a proof of the uniform conjecture. The current CI gate also checks that the sharp target coefficients vanish and that the two hold-outs match.

## Novelty decision

- **Uniform Conjecture 5.18:** remains an open target in the latest source; no exact independent public solution found in this bounded audit.
- **Fixed case (10,5):** no prior public certificate found; this project has an exact computational proof candidate.
- **Not claimed:** full conjecture solved, global priority certified, human peer review, author endorsement, or a fully formalized Lean proof of this fixed case.
