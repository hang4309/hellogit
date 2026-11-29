# Research status checkpoint — 30 November 2026 (UTC+8)

Fresh-chat restart notes: [HANDOFF.md](HANDOFF.md).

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
- The source lists correction formulas through `d=7`, selected `d=8) formulas, and the `s=d-2` formulas through `d=10`; it does not list `B_10^(5)`.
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
- The staircase formula is the `k=r-1` slice of the paper's square-rectair Conjecture 2 because `R^(r-1)_(r,r)=S_r`. The paper already proves P/N status of staircases; exact positive Grundy values remain conjectural.
- GitHub-first search found only a Lean refutation of the broader square-rectair Conjecture 2 at the unrelated boundary `r=1,k=0`; it does not affect the staircase slice. Raghav's finite `crim_sgall.c` checks the square-rectair formula and staircases through `n=15`, but no exact public infinite proof or Lean theorem of the staircase slice was found. The near-square Conjecture 3 is a different family and its printed parity rule has finite counterexamples.
- Omega Institute issue #34411 is the adjacent padded-staircase Conjecture 5, not this target.
- Exact structural reduction: deleting row `i` gives `P(a,b)=(1^a,2,1^b)=S_a ⋄ [2] ⋄ S_b`, with `a=n-i`, `b=i-2`, and `a+b=n-2`; the top-row deletion gives `S_(n-1)`. The odd-sum family formula for `P(a,b)` is sufficient to derive the staircase conjecture by mex.
- Strict finite CI: [run 46204213833](https://github.com/hang4309/open-math-research/actions/runs/46204213833) passed at commit `3e9d0a6513a8ece7ca4c11417750f976170f3f2b` after adding direct mex-mask checks and fixing the independent Python variable binding. The C bit-mask DP checks every canonical boundary word through length 30, staircases and one-hole followers through `n=15`, and one-domino positions through `a+b=13`; the independent Python string recursion checks through `a+b=8`. The repository-wide Lean workflow also passed at [run 46204217174](https://github.com/hang4309/open-math-research/actions/runs/46204217174); this builds the existing MNS formalization, not a CRIM proof.
- The finite mex certificates check every tested SG-1 one-domino position has an option of value 0 and no option of value 1; every tested SG-3 position has options of values 0,1,2 and no option of value 3. The next induction layer is now isolated into four families with exact middle-gap parity patterns: `Z_L` has SG 2 iff its middle gap is even; `Z_R` has the reverse parity; `D` has SG 2 iff its middle gap is even; `T` is SG 2; even-sum `P` has the off-diagonal 1/3 split. Strict C and independent Python parity checks passed in [run 46205562280](https://github.com/hang4309/open-math-research/actions/runs/46205562280) and [run 46205578532](https://github.com/hang4309/open-math-research/actions/runs/46205578532); Python checked 219 child-family positions. These are finite data, not proofs. The public 17-state P/N automaton in Raghav's [R07 CRIM solution](https://github.com/raghavs1729/Research-Math/blob/2fbe0ded702af68698f28916cbdf5a5f3521caef/2026-11-number-theory-q-series/07-other/conj-sweep/R07-crim.md) proves the full SG-zero classification of all four child families, with no restriction on total parameter parity; the exact transition derivation is in [CRIM4_AUTOMATON_FAMILY_REDUCTION.md](research/CRIM4_AUTOMATON_FAMILY_REDUCTION.md). Specifically, `Z_L` is SG 0 iff its outer lengths `u,w` have opposite parity, `Z_R` iff `u,w` have the same parity, `D` iff its outer lengths `a,c` have the same parity, and `T` iff `a,b` have opposite parity. The same automaton proves `P(a,b)` is never SG 0. These are P/N results only; the complementary positive nimbers and the even-sum `P` SG formula remain unproved. Earlier direct OAE/EAO and balanced-rectair proofs are preserved in [CRIM4_PROVED_SUBFAMILIES.md](research/CRIM4_PROVED_SUBFAMILIES.md) as independent cross-checks. The expanded transition transcription audit passed 37,884 parameter tuples across every total-parity class through total 40 in [CI run 46238697015](https://github.com/hang4309/open-math-research/actions/runs/46238697015); this finite audit supplements, but does not replace, the symbolic automaton derivation.
- T-family positive-nimber attack: [CRIM4_T_FAMILY_OPTION_AUDIT.md](research/CRIM4_T_FAMILY_OPTION_AUDIT.md) gives an exhaustive move taxonomy for `T(a,b)` and records the exact mex obligations. C finite CI checked 40 even-total splits (`m=6,8,10,12`) with option-value union `{0,1,3,4,5}`; independent Python checked the same 40 T splits plus candidate SG-1 witnesses and independently found the same option-value union in [run 46245359361](https://github.com/hang4309/open-math-research/actions/runs/46245359361). Both are finite evidence: the infinite no-SG-2 response map is open. C run: [46245096213](https://github.com/hang4309/open-math-research/actions/runs/46245096213).
- Latest T-family option audit: [CRIM4_T_FAMILY_OPTION_AUDIT.md](research/CRIM4_T_FAMILY_OPTION_AUDIT.md) exhaustively lists all legal moves from `T(a,b)` and matches the list against literal boundary-word deletions. [CI run 46246815508](https://github.com/hang4309/open-math-research/actions/runs/46246815508) checked 40 parent splits and 840 child instances; observed category SG sets contain no 2. This is finite evidence only; the infinite no-SG-2 response map is still open.
- Full prior-art audit: [CRIM4_STAIRCASE_SG_PRIOR_ART.md](audit/priority/CRIM4_STAIRCASE_SG_PRIOR_ART.md). Research branch: [crim4-staircase-sg-20261129](https://github.com/hang4309/open-math-research/tree/crim4-staircase-sg-20261129), with the [one-hole follower proof plan](https://github.com/hang4309/open-math-research/blob/crim4-staircase-sg-20261129/research/CRIM4_STAIRCASE_SG_PROOF_PLAN.md), the [exact composition-game encoding](https://github.com/hang4309/open-math-research/blob/crim4-staircase-sg-20261129/research/CRIM4_COMPOSITION_GAME.md), the [complete one-domino option taxonomy](https://github.com/hang4309/open-math-research/blob/crim4-staircase-sg-20261129/research/CRIM4_ONE_DOMINO_OPTIONS.md), and draft [PR #5](https://github.com/hang4309/open-math-research/pull/5).

**Status:** admitted for a fresh proof attempt; both independent finite verifiers and the direct mex-mask checks pass, but no infinite proof claimed yet.

## 6. OEIS A397434 — killed as duplicate

GitHub-first search found a complete paper proof and multiple public Lean proofs in HorneSci/oeis-proofs, lefttosolve2/open-math-agents, and the-omega-institute/trureturing. See [the prior-art audit](audit/priority/OEIS_A397434_PRIOR_ART.md). No duplicate proof work will be done.

