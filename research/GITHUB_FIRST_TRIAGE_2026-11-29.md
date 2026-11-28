# GitHub-first candidate triage — 2026-11-29

This log records public-repository checks performed before committing further research time. Search results are evidence of public prior art or active work, not proof that every global literature source has been exhausted.

## CRIM-1 — even rank for P-positions

**Killed: already solved in public prior art.**

- Zijian Zeng, [A Boundary-Word Classification of Losing Positions in CRIM](https://github.com/ArtificialZeng/AI-Has-Taste/blob/main/reproducible_source_code/BigWIN2/BW2-B02-P10/source/paper/main.tex).
- Independent audit and automaton proof: [Raghav's Research-Math repository](https://github.com/raghavs1729/Research-Math/blob/2fbe0ded702af68698f28916cbdf5a5f3521caef/2026-11-number-theory-q-series/07-other/conj-sweep/AUDIT-2.md).

The public proof gives a stronger boundary-word classification, so the even-rank statement is not a new result.

## CRIM-5 — padded-staircase Grundy values

**Deferred: an active public attack exists, but no complete proof was found.**

- [the-omega-institute/trureturing issue #34411](https://github.com/the-omega-institute/trureturing/issues/34411) preregisters a probe of the same padded-staircase Grundy conjecture.
- [Raghav's CRIM research note](https://github.com/raghavs1729/Research-Math/blob/2fbe0ded702af68698f28916cbdf5a5f3521caef/2026-11-number-theory-q-series/07-other/conj-sweep/R07-crim.md) reports extensive finite search and says the Grundy conjecture remains open.

The issue reports finite computation, not an infinite proof. It is deferred to avoid duplicating an active investigation.

## OEIS A397434 — adjacent majority ANF support counts

**Killed: a public proof and Lean formalization already exist.**

- [Lean file](https://github.com/the-omega-institute/trureturing/blob/558242debfba9cd879c56cef410882e0af9ba1f0/D5/S3/ArithSums/A397434ThresholdAnf.lean).
- [Blueprint](https://github.com/the-omega-institute/trureturing/blob/558242debfba9cd879c56cef410882e0af9ba1f0/Blueprint/D5/S3/ArithSums/A397434ThresholdAnf.md).
- [Open-math-agents proof submission](https://github.com/lefttosolve2/open-math-agents).

The Lean file proves the central Lucas-theorem classification for the reduced coefficient count and states the coefficient-reduction bridge separately. The main theorem does not visibly compose that bridge into the OEIS-facing theorem, so the formalization boundary should be read carefully; nevertheless, the mathematical proof route is public prior art and this is not a fresh target.

## Miura-ori sharp boundary-degree conjecture

**Exploratory only: source-version provenance is unresolved.**

The author's public [ChakshuGupta13/lab](https://github.com/ChakshuGupta13/lab) repository contains extensive counting code and a 94-module Lean project for polynomiality and the general degree-`d-3` remainder bound. Its README/SPEC explicitly exclude the sharp boundary-correction conjecture from the formalized results.

The exact label “Conjecture 5.18 (Sharp correction degree)” appears in a 73-page expanded manuscript available at an unofficial mirror, https://arxiv.cnoctave.top/pdf/2606.22614. The official [arXiv record](https://arxiv.org/abs/2606.22614) currently exposes v2 only; the earlier candidate database's “v3” designation is not confirmed by the official version history. Treat the expanded text as an author-attributed draft pending provenance confirmation, not an official arXiv v3.

A bounded d=10,s=5 computation is being audited separately in [the GUPTA research branch](https://github.com/hang4309/hellogit/tree/gupta-d10-s5-20261129). It is not a proof of the uniform conjecture.

## Cube-floor representation claim

**Refuted, but already solved in public prior art before this project began.**

The exact source is [OEIS A343368](https://oeis.org/A343368); its definition is the displayed cube-floor representation count and Conjecture 1 asserts a(n)>0 for all n>=0. A343326 is a related cross-reference, not the source entry. Exact exhaustive enumeration finds no representation for n=101 or n=108 under the literal strict condition a>b, while both numbers are representable if a=b is allowed. The same disproof had already been published by guirguispierre on 27 November 2026: [Python/C repository](https://github.com/guirguispierre/oeis-a343368-disproof) and [Lean 4 repository](https://github.com/guirguispierre/oeis-a343368-lean). Their commits predate this project's work. Our draft PR #3 was closed; this branch is retained only as an independent reproduction, not as a novel discovery.
