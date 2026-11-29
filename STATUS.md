# Research status checkpoint — 30 November 2026 (UTC+8)

Repository: [hang4309/open-math-research](https://github.com/hang4309/open-math-research)

**Admission rule:** no substantive proof attempt starts until the exact claim has passed the paper and GitHub prior-art gate. If the same result already has a public proof, kill the candidate.

## 1. MNS Conjecture 4.2 — proof and formalization complete

Source: Miller–Nikolakopoulos–Srinivasan, [arXiv:2605.19083v2](https://arxiv.org/abs/2605.19083v2), Conjecture 4.2.

- The exact source statement remains explicitly conjectural in v2.
- GitHub-first searches covered the arXiv identifier, exact rational equation, normalized statistic, title, authors, related Vieta equation, code, issues, PRs and commits. No independent exact public proof artifact was found in the bounded search.
- Paper search covered the source, cited Vieta-jumping background and equivalent algebraic forms; no separate paper claiming the normalized-gcd classification was found in the bounded search.
- Connected Gmail searches found no relevant author correspondence or prior-solution email.
- The elementary proof and Lean formalization are in `Main.lean`.
- Latest clean CI: [run 46195962131](https://github.com/hang4309/open-math-research/actions/runs/46195962131), all steps successful. `lake build Main` and `lake env lean Audit.lean` succeeded.
- Final theorem axiom closures contain only `propext`, `Classical.choice`, and `Quot.sound`.

**Status:** complete formal proof candidate. Global priority, independent human peer review, journal acceptance and author endorsement remain unconfirmed. No worldwide priority claim.

## 2. Gupta Conjecture 5.18 — first central case

Source: Chakshu Gupta, [arXiv:2606.22614v3](https://arxiv.org/pdf/2606.22614v3), Section 5, Conjecture 5.18.

- Exact conjecture: `deg_n B_d^(s)(n) <= d-s-1` for `d>=4`, `2<=s<=d-2`.
- The source explicitly says the unresolved central range is `d>=10`, `5<=s<=d-5`.
- The sequel [arXiv:2607.05567v3](https://arxiv.org/abs/2607.05567) and the author's public Lean project prove the coarser total-degree bound `d-3` for a related non-single-side remainder. That does **not** prove the sharper short-side correction bound `d-s-1`.
- The source lists correction formulas through `d=7`, selected `d=8` formulas, and the `s=d-2` formulas through `d=10`; it does not list `B_10^(5)`.
- Branch: `gupta-d10-s5-20261129`. Three exact transfer engines from the author's public code, pinned at `064e1a5551c1616ca7623a06f8989e742b2b31ee`, agree for `E_10(5,n)`, `n=9,...,18`.
- Newton coefficients: `beta_0=275236874/5`, `beta_1=138879627/35`, `beta_2=-55332`, `beta_3=-14372`, `beta_4=2896`, `beta_5=beta_6=beta_7=0`.
- Hold-outs `n=17,18` match exactly. Since `beta_4 != 0`, this fixed correction has degree exactly four, matching the cap.
- The printed Appendix-B `p_10` formula and the author's interpolation code differ by `137300147/35*(m+n)`; this exact affine discrepancy does not affect Newton coefficients `beta_l` for `l>=2` and is explicitly checked.
- A strict CI gate now makes failure of the sharp target fatal. It passed in [run 46197059543](https://github.com/hang4309/open-math-research/actions/runs/46197059543) at proof-code commit `b64a0007869b2f3233b38b503e24c9d433d4bc77`. The run verified all three transfer engines, the zero high Newton coefficients, both hold-outs, the 25-node interpolation identity and the affine p10 discrepancy. A workflow path-filter cleanup is being checked separately.

**Status:** the fixed-case computational certificate was published to `main` in [PR #4](https://github.com/hang4309/open-math-research/pull/4), merge commit `a5c09cbcb26b53b1ca65fd27c7058dd11a024e9e`. Strict CI passed in [run 46197059543](https://github.com/hang4309/open-math-research/actions/runs/46197059543). This is one fixed subcase, not a proof of uniform Conjecture 5.18.

Files:
- [Exact result note](research/GUPTA_D10_S5_RESULT.md)
- [Prior-art audit](audit/priority/GUPTA_5_18_PRIOR_ART.md)
- [Workflow](.github/workflows/gupta-d10-s5.yml)

## 3. OEIS A343368 Conjecture 1 — killed as duplicate

Prior public work by `guirguispierre` predates this project:
- [Python/C disproof](https://github.com/guirguispierre/oeis-a343368-disproof), initial commit 27 November 2026.
- [Lean 4 proof](https://github.com/guirguispierre/oeis-a343368-lean), proving `a(101)=0` and the conjecture's negation, 27 November 2026.

Our independent `n=101,108` reproduction remains on branch `oeis-a343368-c1-20261129` as an audit record. Draft PR [#3](https://github.com/hang4309/open-math-research/pull/3) was closed without merging.

**Status:** duplicate; no novelty claim and no further proof work.

## 4. Mandatory prior-art gate

1. Read the exact latest primary statement and version history.
2. Search GitHub repositories, code, issues, PRs, commits and releases for exact and equivalent formulations.
3. Search arXiv, Crossref, Google Scholar/OpenAlex/Semantic Scholar where accessible, and relevant cited-paper chains.
4. Inspect apparent solutions rather than trusting titles or README claims.
5. Check connected email for prior correspondence and public submissions.
6. Record positive prior art and search limits in a durable audit.
7. If the exact result is already publicly proved, kill it. If only a weaker or adjacent result exists, state the remaining gap before admission.

Search-negative evidence is not proof of worldwide novelty. Public results are prioritized; traditional literature is checked before admission. Only admitted candidates proceed to proof, exact verification, formalization where appropriate, and public GitHub release.

## 5. CRIM Conjecture 4 — ordinary staircase Grundy values

Source: Bašić–Gottlieb–Krnc, [arXiv:2606.16828v1](https://arxiv.org/abs/2606.16828v1), Conjecture 4.

- Target: `G(S_n)=0` for even n; `G(S_n)=1` for n in `{1,3,5}`; `G(S_n)=2` for odd n>=7.
- The exact increment encoding is in [CRIM4_COMPOSITION_GAME.md](research/CRIM4_COMPOSITION_GAME.md). The game is decrement / adjacent merge / delete-last on finite increment sequences; it is not a disjunctive sum.
- The unrestricted P/N classifications of `Z_L`, `Z_R`, `D`, `T`, and `P` are applications of Raghav's public 17-state CRIM automaton, not claimed as new positive-Grundy results.
- The exact one-domino move taxonomy is in [CRIM4_ONE_DOMINO_OPTIONS.md](research/CRIM4_ONE_DOMINO_OPTIONS.md). The stable odd-total proof route for `P(a,b)` uses the four child families for odd totals at least 7. The previously missing total-5 base case is now listed separately with complete option-SG masks and explicit witnesses; exact fixed-base checker: [crim4_one_domino_odd_base_check.py](research/crim4_one_domino_odd_base_check.py).
- The T-family exact move taxonomy and finite mex audit are in [CRIM4_T_FAMILY_OPTION_AUDIT.md](research/CRIM4_T_FAMILY_OPTION_AUDIT.md). The infinite no-SG-2 response map remains open.
- The Q-family symbolic response reduction is in [CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md](research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md). It records the odd-spike P lemma by applying source Theorem 1 (OAE) and Theorem 2 (EAO with even Dyson rank, more than one row and column), and the exact cross-axis response index map. Q itself is not proved: a reply to SG 1 only excludes SG 1, not SG 3.
- Claude Code's independent audit issues [#6](https://github.com/hang4309/open-math-research/issues/6) and [#7](https://github.com/hang4309/open-math-research/issues/7) were inspected. Issue #7's finite checks confirm many small-range formula tables but do not prove them for unbounded parameters. Its documentation findings are being corrected; all finite checks remain labelled as finite evidence.
- Research branch: [crim4-staircase-sg-20261129](https://github.com/hang4309/open-math-research/tree/crim4-staircase-sg-20261129). Draft [PR #5](https://github.com/hang4309/open-math-research/pull/5) remains open, Draft, and unmerged.

**Status:** active proof attempt; no infinite positive-Grundy proof of Q, T, the one-domino family, or the staircase conjecture is claimed.
