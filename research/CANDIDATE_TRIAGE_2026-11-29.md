# Candidate triage — GitHub-first sweep (2026-11-29)

## CRIM-1: every P-position has even rank

**Disposition: kill as already solved.**

GitHub public code search located Zijian Zeng's complete paper:
- [A Boundary-Word Classification of Losing Positions in CRIM](https://github.com/ArtificialZeng/AI-Has-Taste/blob/main/reproducible_source_code/BigWIN2/BW2-B02-P10/source/paper/main.tex)
- [Independent repository audit and automaton proof](https://github.com/raghavs1729/Research-Math/blob/2fbe0ded702af68698f28916cbdf5a5f3521caef/2026-11-number-theory-q-series/07-other/conj-sweep/AUDIT-2.md)

The proof is stronger than the parity conjecture: it gives a boundary-word classification of losing positions. The independent research repository records that the Zeng result was public by 16 September 2026. Do not count CRIM-1 as a new result.

## CRIM-5: Grundy values of padded staircases

**Disposition: defer; active independent attack already exists.**

GitHub search located:
- [the-omega-institute/trureturing issue #34411](https://github.com/the-omega-institute/trureturing/issues/34411), a preregistered probe of the padded-staircase Grundy conjecture;
- [Raghav's CRIM research note](https://github.com/raghavs1729/Research-Math/blob/2fbe0ded702af68698f28916cbdf5a5f3521caef/2026-11-number-theory-q-series/07-other/conj-sweep/R07-crim.md), which reports finite computation and says the Grundy-value conjectures remain open.

Issue #34411 reports an extensive finite state search, not a general proof. The target is not marked solved, but duplicating an active research effort is lower priority.

## GUPTA-5.18: sharp degree of Miura-ori boundary corrections

**Disposition: selected for a bounded partial attack; source provenance caveat applies.**

The target statement in the expanded manuscript is:
`deg_n B_d^(s) <= d-s-1` for `d >= 4`, `2 <= s <= d-2`.
The remaining central range is `d >= 10`, `5 <= s <= d-5`.

GitHub-first search found the author's public research repository:
- [ChakshuGupta13/lab](https://github.com/ChakshuGupta13/lab)
- [degree-sequence research README](https://github.com/ChakshuGupta13/lab/blob/064e1a5551c1616ca7623a06f8989e742b2b31ee/math/gupta2026degseq/README.md)
- [Lean counting project README](https://github.com/ChakshuGupta13/lab/blob/064e1a5551c1616ca7623a06f8989e742b2b31ee/math/gupta2026degseq/lean/counting/README.md)
- [Lean counting scope](https://github.com/ChakshuGupta13/lab/blob/064e1a5551c1616ca7623a06f8989e742b2b31ee/math/gupta2026degseq/lean/counting/SPEC.md)

The repository's 94-module Lean counting project proves the high-region polynomiality/degree results and a general degree-`d-3` remainder bound. Its README/SPEC explicitly exclude boundary-correction claims from the formalized release. It reports the separate Baxter leading-coefficient conjecture at `s=d-2` as open and verified through `d=11`. That is related but not the same as the sharp uniform cap.

GitHub searches for `Conjecture 5.18`, `d-s-1`, `B_d^(s)`, and exact boundary-correction phrases found no independent proof repository. The Omega Institute issue/PR pair [#19839](https://github.com/the-omega-institute/trureturing/issues/19839) / [#21588](https://github.com/the-omega-institute/trureturing/pull/21588) concerns a different rectangular-grid dispersion/diameter inequality, not this correction-degree bound.

### Source-version caveat

The canonical 89-page [arXiv:2606.22614v3 PDF](https://arxiv.org/pdf/2606.22614v3) was inspected directly; it identifies itself as [math.CO], dated 13 November 2026, and contains the exact label “Conjecture 5.18 (Sharp correction degree)” in Section 5. The author GitHub repository corroborates the underlying Miura-ori counting programme and partial Lean results, but does not itself contain a proof of Conjecture 5.18.

Accordingly, treat this as an author-attributed expanded-draft conjecture whose exact release provenance should be confirmed before any public priority claim. No author was contacted.

### First central case attacked

For `(d,s)=(10,5)`, the conjectured cap is degree at most 4. The exact transfer certificate gives `beta_5=beta_6=beta_7=0` and `beta_4=2896`, conditional on the source polynomiality theorem and exact transfer implementations. The strict CI gate passed, and the result was merged in [PR #4](https://github.com/hang4309/open-math-research/pull/4). A paper/code discrepancy in the linear coefficient of `p_10` was found; it is exactly affine and does not affect the target high-degree coefficients. See [the d=10,s=5 result note](GUPTA_D10_S5_RESULT.md).


## CRIM-4: exact Sprague–Grundy values of ordinary staircases

**Disposition: admitted after a positive prior-art audit; proof not yet obtained.**

The target is Bašić–Gottlieb–Krnc, arXiv:2606.16828v1, Conjecture 4: for the staircase `S_n=[n,n-1,...,1]`, `G(S_n)=0` for even n, `G(S_n)=1` for n in `{1,3,5}`, and `G(S_n)=2` for odd n>=7.

The source already proves the P/N staircase status, so only the exact positive Grundy values are new. GitHub-first search found Raghav's `crim_sgall.c`, which checks the formula over a finite range, and the public CRIM research note explicitly says the Grundy-value conjectures remain unsettled. The 17-state automaton proves P/N status, not the exact positive nimbers. The Omega Institute issue #34411 is about padded staircases (Conjecture 5), not this ordinary staircase target. No exact public proof or Lean theorem was found in the bounded paper/GitHub search.

A useful unproved reduction is to classify the one-row-deletion family `L_{n,i}` and its conjugate column-deletion family. Finite checks suggest the follower values `{0,3}` for n=3,5 and `{0,1,3}` for odd n>=7, which would give the desired mex values 1 and 2. The complete prior-art record and the precise auxiliary conjecture are in [CRIM4_STAIRCASE_SG_PRIOR_ART.md](../audit/priority/CRIM4_STAIRCASE_SG_PRIOR_ART.md). No proof is claimed yet.

## OEIS A397434: killed as already solved

**Disposition: kill.** GitHub-first search found a complete paper proof in [HorneSci/oeis-proofs, Theorem 9](https://github.com/HorneSci/oeis-proofs/blob/edaf348e4496629256974523f0d1b8668bb81633/proofs.md), plus public Lean proofs in [lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents/blob/18d507e40cd6b5c90beb632e55091f5a863092eb/proofs/oeis-a397434.lean) and [the-omega-institute/trureturing](https://github.com/the-omega-institute/trureturing/blob/3ff178790cfaddafb2ac686af0a50b968c8cbd0e/D5/S3/ArithSums/A397434ThresholdAnf.lean). See [the prior-art audit](../audit/priority/OEIS_A397434_PRIOR_ART.md). Do not duplicate.