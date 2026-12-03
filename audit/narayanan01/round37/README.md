# ROUND37 evidence and reproduction

Research branch: narayanan-01-20261201. Date: 2026-12-04 (UTC+8).
Actual starting remote/local commit:
5e092666c464e0a037bc4f7171c4aeac1610178e.

Main mathematical record:
[ROUND37](../../../research/NARAYANAN_01_ROUND37.md).
Live continuation:
[HANDOFF](../../../HANDOFF.md).
The main manuscript is the current combined statement; the three exploratory
reports are scoped mathematical contributions, not self-issued certificates
of the completed round.

## Analytic results

- The actual-cycle sparse-block reserve and a simultaneous shared-cap
  restoration theorem. It covers all induced long old-cycle collision
  edges without same-root universality, triangle collisions with a missing
  borrowed endpoint, and the remaining roots under the explicitly stated
  matching-complete-neighbor and matching-size conditions.
- Unbounded induced and dense C5 families with original \(K=W=1\),
  positive true collision mass and no legal same-root escape. They refute
  a forcing inference; their direct slack prevents calling them joint Hall
  counterexamples.
- An unbounded K8/C7 family with saturated old pool columns and \(K=W=1\).
  Direct group addition truly fails. Explicit partial residual augmentation
  succeeds for all qualified R21 and all R25 rows, including all directed
  Hamilton tours and all C4+C4 partitions.
- The exact remaining dense non-universal-root obligation, distinguished
  from a fixed-cap or preclear failure. The arbitrary-n conjecture remains open.

| Exploratory contribution | File |
| --- | --- |
| Sparse actual-cycle reserve, induced/triangle consequences, all-root shared-cap restoration | [JOINT_ODD_REVIEW.md](JOINT_ODD_REVIEW.md) |
| Exact C5 local-forcing obstructions, including the dense variant and complete K audit | [C5_ESCAPE_REVIEW.md](C5_ESCAPE_REVIEW.md) |
| Saturated long-cycle family, all R25 sources, qualification, full and partial repairs | [LONG_SATURATED_REVIEW.md](LONG_SATURATED_REVIEW.md) |

The primary author independently checked the mathematics and the handed-off
hashes. The root proposed the dense C5 variant; the C5 contributor separately
verified its whole-row and inverse calculations. The final proof does not
infer its universal statements from the scripts.

## Executed focused diagnostics

Run from the repository root:

    python audit/narayanan01/round37/LONG_focused_diagnostic.py
    python audit/narayanan01/round37/C5_ESCAPE_check.py
    python audit/narayanan01/round37/C5_ESCAPE_check.py --e 3 --dense
    python audit/narayanan01/round37/FRESH_independent_check.py
    python audit/narayanan01/round37/FRESH_C5_independent_check.py
    python audit/narayanan01/round37/check_integrity.py

The author diagnostic outputs are LONG_focused_diagnostic.json,
C5_ESCAPE_check.json and C5_ESCAPE_dense_check.json. They retain the
actual finite graphs and named-source/target evidence. Independent
execution records use the FRESH_ prefix.

| Named actual-F diagnostic | Observed exact result | Evidentiary scope |
| --- | --- | --- |
| K8 family, t=1, n=75 | Three named Hamilton columns have 96 qualified inverses, each full row \(K=W=1,D=96\), with exactly four collision outputs. Direct uniform load would be \(9/7\). | Complete inverse and row calculations for those named targets; not all parameter values. |
| One K8 split into C4+C4 | K histogram \(7/11\) sixteen times, \(9/11\) eighty times; no qualified inverse. | Original gate verified on a named split target. |
| Both mixed C8 directions | K histogram \(1:2,\ 5/6:6,\ 7/12:80\); baseline \(1/48\), partial final \(11/336\), full-clearing final \(1/16\). | All formal inverses of each named actual column, including unchanged cycles. |
| Induced C5, e=2, n=47 | Both old directions have \(D=36,K=W=1,B=1/9\), zero same-root outside edges; each of four collision columns has four formal/two qualified inverses and load \(1/18\). | One named member of the symbolic local obstruction. |
| Dense C5, e=3, n=55 | Both old directions have \(D=48,K=W=1,B=1/12\), zero same-root outside edges; each collision column has twelve formal/two qualified inverses and load \(1/24\). | Dense word does not imply all formal inverses pass K. |

All output counts preserve actual directions. Spectator-direction invariance
and all-tour coverage in the unbounded theorems are proved analytically;
a finite script does not certify them by sampling.

## Independent verification

The fresh verifier received hashes and files without the drafting
conversation. It checked the final manuscript and exploratory proofs,
executed the author long-family diagnostic, and wrote an independent
actual-F checker without importing the author implementation.
A separate fresh C5 verifier checked both local-obstruction diagnostics.

The independent long-family check uses a different actual C8 tour and
spectator directions at a different U root. It checks 96 complete old
rows and all 96 changed actual columns in that context, including both
old directions at each shared replacement column. A separate 49-vertex
actual-F column tests mixed triangle/induced-long/dense traffic, whole-row
K with multiple active channels, and the shared-cap hazard of the
C6 word 110110. The deliberately unshared allocation exceeds the one
invalid-block resource; the correctly shared allocation fits.

The complete scoped findings, exact reviewed hashes, execution records,
and any limitations are in [FRESH_VERIFICATION.md](FRESH_VERIFICATION.md)
and [FRESH_C5_AUDIT.md](FRESH_C5_AUDIT.md). No hidden test or whole-graph search is claimed.
These checks support identity bookkeeping and falsification of erroneous
allocations; they are not a substitute for the analytic proofs.

The final main-manuscript hash reviewed was
4f2e1ecfedb1b044c9146551626fe20e0b6cc4650c74b836fa8dae7a6ff0e231.
The fresh review found no P0/P1 mathematical defect in that scoped version;
it explicitly retains the P2 mathematical and formalization limitations.
The staged whitespace check then found a surplus final blank line in four
new files. The final main differs from the reviewed version by removal of
exactly one terminal LF byte; no mathematical text changed. Its final SHA256 is
b959cf1e39643eb8d3c81a19d8dcc75b6e82f5b120c7d77fd0769a9c87c84e86.
REVIEWED_MANUSCRIPT.json preserves the exact earlier UTF-8 bytes as its
content field. FRESH_FINAL_HASH_GATE.json independently binds the archived
reviewed content to the final file. Mathematical diagnostics were not
rerun after this whitespace-only cleanup; their unchanged code/output
hashes and original executions remain recorded.
The separate C5 check covers all 128 direction rows of the named induced
fixture and all 256 of the named dense fixture, not an expanding graph-order
search. Both author C5 outputs reproduced byte-for-byte.

## Direct issue audit and repository integrity

The primary agent personally fetched and read #20–#26 bodies, all appendices
and complete comment collections, plus the current repository collection.
The recorded refresh at 2026-12-03 19:59:55 UTC found no item above #26;
all seven issue bodies matched the initial reads, and all comments were empty.

- [ISSUE_AUDIT.md](ISSUE_AUDIT.md) records item-by-item independent checks.
- issues_20_26_snapshot.json preserves the fetched bodies and initial state.
- prepublication_readback.json records the refreshed heads, PR state, issue
  body comparisons and empty comment collections.
- integrity_checks.json records the actual completed integrity command.
- SHA256SUMS.txt binds every changed publication artifact except itself.

The issue check found one remaining wrong retrospective numerator in ROUND16:
\(47e-2\) is corrected to \(17e-2\). Two stale ROUND16 local status statements
now identify the later fixed-carrier resolution in ROUND17 and the
superseding ROUND18 proof. Frozen historical originals are preserved.

The embedded main-history block is still exactly 16,943 bytes with SHA256
23c169a82185229bf2aecb67f4e7d85086ac63119b4b66129a9811c2053699c4.
Narayanan01.lean remains
7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9.
Main.lean, Narayanan01.lean, lakefile.lean and lean.yml are unchanged.

## Formalization and protected boundaries

**Lean, Lake and CI were not run.** No new Lean declaration is claimed.
Issue #20 remains an explicitly open target/CI evidence gap.

No main, CRIM, Draft PR #5, issue comment/closure, reset, force-push or
unrelated external contact is part of ROUND37. At the recorded prepublication
read, main was f82d7321cad795548e12c22adcfe503092250e91 and PR #5 remained
open, draft and unmerged with CRIM head
e9800af1bcff47dffb8afcf181f580f859370f96.
