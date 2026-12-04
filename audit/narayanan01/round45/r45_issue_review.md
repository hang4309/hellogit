# ROUND45 independent issue refresh and R44 carry-forward review

Reviewer: independent `/root/audit_issues` seat. Date: 2026-12-04 (UTC+8).
Repository/branch: `hang4309/open-math-research`, `narayanan-01-20261201`.
Directly observed remote and local R44 HEAD:
`eace4a2ad1882f496ea6b1943094408e17736841`.
R44 manuscript SHA256:
`a6a75780b6da6dece0c28d4699d693b988762b50a7eac0dd8dde57f21fde6643`.

## Verdict and exact limits

**No new issue content or new/unfixed substantive mathematical defect was
identified in this refresh.** All eight issue body hashes match the frozen
R44 inventory, including appendices embedded in the bodies. All eight
direct comment fetches return empty arrays, agreeing with each issue's
reported comment count of zero. The repository-wide `state=all` listing
returns 27 issue/PR entries with `per_page=100`; its greatest actual issue
number is 27 and there is no later item. This is a fresh remote read, not
an inference from local snapshots.

The compact machine record is `r45_issue_refresh_inventory.json`. It stores
hashes, timestamps, completeness/count evidence, and observed CI status;
it deliberately does not duplicate bodies or old frozen proof artifacts.
The comparison input is
`audit/narayanan01/round44/issue_review_inventory.json` at the stated HEAD.

This review does not establish the proposed single-cross-edge extension.
That extension requires a fresh structural/common-flow proof. No graph-order
sweep was run and the earlier finite-short-branch or double-weak proofs were
not repeated here. Repository and GitHub issue/PR state were read only.

## Per-issue disposition after reading full body/appendices and comments

| Issue | Fresh-content result | Current mathematical/document disposition |
| --- | --- | --- |
| #20 | Identical body; 0 comments | Explicit Lake targets and research-branch-only workflow now exist. Remote successful runs and decoded logs independently confirm actual compilation and the precise 23-declaration axiom gate. The old 2026-12-01 `audit/narayanan01/REVIEW.md` statement about that historical checkpoint is not a new R44 CI assertion and should remain frozen. |
| #21 | Identical body; 0 comments | The earlier mutable escaping/control-character corrections and adjacent corrections for frozen originals remain in force; no new evidence requires another edit. |
| #22 | Identical body and every appended subsection; 0 comments | R15 withdrawal, correct complete C4 normalization/external-load scope, and actual inverse/qualification distinctions remain necessary. The later fixed-carrier R26 argument is not retracted merely because this older issue remains open. |
| #23 | Identical body; 0 comments | The created I cycle has even length L+1 at least 4; the L=3 old-triangle case is included. No new correction. |
| #24 | Identical body and appendix; 0 comments | E-safe concerns an actual consecutive three-edge arc. A shortest-distance reinterpretation remains invalid. The C4 1/4+1 overload control and the later fixed-carrier restriction remain as documented. |
| #25 | Identical body; 0 comments | The stronger sufficient K condition is subsumed by R25; the W comparison only shows a nonempty parameter region, not established additional graph coverage. Existing delimiter corrections remain adequate. |
| #26 | Identical body and appendix; 0 comments | The additional no-matching-triangle hypothesis forces K=0, hence is vacuous for qualified rows. The actual example has K=W=73/3, B=1/3, and (2/5)B=2/15<70/3=W-1: it refutes W-K>=B, not its own R27 condition. The R25 inverse is a different row. No issue instructions requesting a response were followed. |
| #27 | Identical body; 0 comments | R40 uses the complete A in the qualification threshold, and the current mutable text has the correct equation. Frozen glue defects have exact-line/hash-bound adjacent readings. No new symbol loss is established by this refresh. |

## R40 normalization check and frozen-evidence discipline

At `research/NARAYANAN_01_ROUND40.md` immediately after (40.14), with
L=q-1, m=4 and six retained length-q circles,

\[
\Phi(E_s)=\frac{3q}{q-1},\qquad
A=\Phi(E_s)+\frac{q}{2(q-1)}=\frac{7q}{2(q-1)}.
\]

Satellite K terms are zero. Thus the literal original qualification gives

\[
K\ge1\iff r_J\le4L-LA=\frac q2-4.
\]

For q=28 the right side is 10, while using Phi alone would incorrectly give
24. The exclusion `r_J>=q-10>q/2-4` remains valid throughout q>=28.
The current R40 passage and R44 §1.1 agree with this calculation.

The notation checker has explicit frozen-evidence hash checks and exact-line
exceptions, and distinguishes indexed vertex names from omitted equalities.
Its retained R44 result records 100 scanned files, 103 reviewed exception
lines, and no unresolved/stale entry. This is a statement about the retained
result and read checker, not a claim that a finite regular expression detects
every possible future prose or mathematical error. No frozen file or seal
was edited in this review.

## Independently observed Lean/CI status

The previously frozen run
[47269244654](https://github.com/hang4309/open-math-research/actions/runs/47269244654)
at proof commit `23fcad905943ba7336ade6eb4caf361c385be1ce` is completed/success.
Its job `144827481300` and decoded log were fetched directly. The log is
42,875 bytes with SHA256
`076505d33bda3f013b6bc7f265c47e59a8e20ef794a936e49f1e2d9094efd773`, exactly
matching the frozen R44 record. It contains the successful build and all
23 exact declarations passing the standard-axiom checker.

**Additional execution fact:** final R44 HEAD itself has completed/success
[run 47269895598](https://github.com/hang4309/open-math-research/actions/runs/47269895598),
job `144829652484`, updated at 2026-12-04 12:55:32 UTC+8. Its directly fetched
decoded log records checkout of `eace4a2ad1882f496ea6b1943094408e17736841`,
successful build (2,791 jobs), and all 23 exact declaration checks. Its
40,406 decoded bytes have SHA256
`9b7765a00ef6b671f5f6d7b0dd8876ea7adc95f2f80ae94f646bcec010e4d7cd`.
Only compact metadata is retained here; the old full logs are not duplicated.

Both remote logs report the same source hashes as the local R44 files:

| File | SHA256 |
| --- | --- |
| `Narayanan01.lean` | `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9` |
| `Narayanan44RootWord.lean` | `8add3c2e212541d4a206eacb403c00dee5d9bd16ee964d9f08f989fcc7df7de8` |

The two Lean files, Lake targets, research workflow and axiom-check inputs
also have no diff between proof commit `23fcad9...` and final HEAD `eace4a2...`.
The accepted formalization remains the exact conjecture definitions/old
named lemmas plus twelve cyclic-word slot lemmas. It does not formalize the
graph/support/selector/repair classification, the common-flow theorem, or
the unrestricted permanent inequality. No local Lean rerun is claimed for
this R45 issue refresh.

One optional workflow-specific listing URL was rejected by the connector;
the supported repository Actions-runs collection then returned both runs,
and their actual job/log reads succeeded. No omitted or failed compilation
is represented as a successful new execution.

## Handoff to independent R45 proof review

Proceed to the one-added-edge 5-8 carrier. Its known different-root boundary
is outside the R44 same-root argument; the issue refresh supplies no remedy.
Await an exact structural draft/hash, then review actual signatures, legal
pool edges and common-column accounting without authoring the fix or
importing another reviewer's verdict as independent evidence.
