# R51 resumed evidence index

The accepted graph is EXACTLY R50 plus a core x with core neighbors
{0,5,10}, a universal ordinary clique of odd size, and the four original
single-bridge C5 satellites. It differs from both stopped draft graphs.
The arbitrary-n permanent inequality remains OPEN.

## Accepted proofs and independent review

- [Resumed manuscript](../../../research/NARAYANAN_01_ROUND51.md):
  sections 1--6 give the all-cover local x-shift certificate; sections
  8--12 prove a complete large-circle auxiliary table; section 14 enlarges
  that domain; section 15 states the CURRENT remaining obligation.
- [Strict candidate review](candidate_review/REPORT.md), frozen initial
  manuscript and separately confirmed exhaustive three-matching pool test.
- [Large-circle review](candidate_review/EXTENSION_REVIEW.md), with its
  frozen manuscript. Requested explicit parameter and unit-new-row
  wording was incorporated without weakening any premise.
- [Circle-count and profile review](circle_count_review/CIRCLE_COUNT_REVIEW.md):
  original-K empty-pool criterion and matching-sensitive column estimates.
- [Actual short-circle receiving class](circle_count_review/NEXT_PROFILE_REVIEW.md):
  an independently checked partial result, not a deficient R36 cut.
- [Final mathematical binding](circle_count_review/FINAL_BINDING.md) and
  [single-line wording binding](circle_count_review/WORDING_FINAL_BINDING.md)
  bind the final manuscript SHA256
  957db9e1c6169cb557e3fc872f0e0587439acc9dd5b1c035fdff10e3f61a4b9e.

The joint source union is stated precisely in ROUND51 section 14. It
includes all original-K-qualified R21 rows. One ordinary-root policy is
applied ONCE to all included R25 pools. Every t>=2m profile has no qualified
old pool occupation even with short circles, and every profile with minimum
circle length >=130 is covered without a circle-count limit. The earlier
>=128/at-most-five domain and finer matching-size thresholds are retained.

These graph proofs are analytical, with role-separated same-model review
contexts. They are not human peer review or a general-conjecture proof.

## One named N=60 diagnostic and actual replay

The [independent control](candidate_review/independent_control.py),
[execution receipt](candidate_review/execution_receipt.json),
[summary](candidate_review/summary.json), and
[all six columns](candidate_review/columns.json) are accompanied by the
compressed COMPLETE old-source and inverse-slot records.

The first run exited 0 with empty stderr. It checked:

- 6 actual columns: 4 pools and 2 shifted exits;
- 3,600 formal inverse slots;
- 3,512 legal originally qualified slots;
- 3,192 distinct complete old directions.

Every full ledger H+S0+SK+SW equals one exactly. The main row has
r=27,D=600,K=W=1 and both losses strictly positive.
No graph-order sweep or extrapolated infinite proof is used.

[Portable replay](reproduce_witness.py) executes the frozen control in a
NEW output directory. The
[actual replay receipt](local_integration/replay_receipt.json) confirms
all four scientific files match exactly after decompression. Gzip
timestamps are not mistaken for scientific differences. N=60 is below
the >=128/>=130 theorem domains and does not numerically certify them.

## Precise formal specification and fresh verification

- [Approved public specification](public_spec.md), SHA256
  8e31cd0c226523ef7458d358eeaba61a7a6d676bb95b6f0ad68445255a0f5e1d.
- [Independent specification approval](candidate_review/PUBLIC_SPEC_REVIEW.md).
- [New Lean source](../../../Narayanan51ShiftedRoot.lean), SHA256
  c32e7e37bcfebb070dbbabbf6624df4e3a65a483f7d0805fc54e64da397be28d.
- [Implementation report](lean_implementation/IMPLEMENTATION_REPORT.md),
  with all original failed/successful source attempts and exact receipts.
- [Independent final verification](formal_audit/FINAL_FORMAL_VERIFICATION.md).
  Seven independent definitions, seven rfl checks and seven complete typed
  wrappers were frozen BEFORE implementation was read.
- [Freeze record](formal_audit/new_contract/freeze_receipt.json),
  [call-only adapter](formal_audit/new_contract/adapter_change_record.json),
  and [final summary](formal_audit/final_verification_summary.json).

Seven public definitions and seven theorems actually compile under pinned
Lean 4.36.0. All 28 successful public/audit closures use only propext,
Classical.choice and Quot.sound. The initial wrapper omitted an explicit
n and failed; its error-recovery sorryAx was detected and rejected.
A separate call-only adapter compiled in another empty project-object
directory, with all statement and independent-definition bytes unchanged.

Graph embeddings, complete physical source/column identity sets, graph
K/W/H and the matching-sensitive thresholds remain analytical. The formal
>=128 certificate quantifies over ALL real parameters >=128; it is not
itself a graph theorem. Narayanan01.Conjecture remains unproved.

[Portable CI runner](run_ci.py) freshly compiles R50/R51, independent
definitions and the accepted wrapper in empty project-object storage,
then applies the frozen 28-closure checker. The
[actual local receipt](local_integration/fresh_receipt.json) binds exact
source hashes. That local run used the checkpoint as its Git parent plus
the new working-tree sources; it does not claim R51 was in the parent.
The [final isolated run](local_integration/isolated_receipt.json) also
passed after removing the current project's build-cache tree from the
search path and enforcing six frozen specification/contract/checker hashes.
Its receipt records the deliberately injected project-cache path that was
successfully excluded; dependency library caches remain allowed.
The new research workflow executes these checks on the actual published
SHA and preserves execution artifacts.

## Issues and original foundational contracts

[Fresh issue audit](issues/ISSUE_AUDIT.md) contains full current bodies and
appendices, all comment pages, full inventory, actual old workflow logs,
independent calculations and frozen hashes. Initially the latest issue
was #27 and #20--27 had zero comments. No new mathematical defect was
confirmed; a missing factual later-CI reference was added to the old REVIEW.
The [final read-only refresh](issues/FINAL_REFRESH.json), at
2026-12-04 12:33:51 UTC, found the same complete bodies, no comments or
newer issue, and no further audit obligation.

[Fresh baseline audit](formal_audit/BASELINE_FORMAL_AUDIT.md) recompiled
Narayanan01 and R44--R50 and checked 44 theorem plus 9 definition closures.
Its comment-scanner failure and correction remain recorded. The
[current-graph clarification](formal_audit/CURRENT_GRAPH_CLARIFICATION.md)
corrects its initial conflation of two distinct weak-x graphs.

The issue check initially expected a new Built Narayanan01 line, while
the actual old CI said Replayed Narayanan01. The failed assertion and
accurate classification are preserved. Cached replay is not described
as fresh source compilation.

## Recovered stopped work

[Archive explanation and reassembly](recovered_unpublished/README.md)
and [per-file/part manifest](recovered_unpublished/MANIFEST.json) preserve
395 original unpublished files in 27 parts. Every archived file was
reread and hash-checked. This includes the stopped alternate eight-core
manuscript, the distinct two-edge-deletion exploration, numerical/source/
review records and failed attempts. Their old PASS claims do not certify
the current graph.

## Publication and protected work

[Initial readback](initial_remote_readback.json),
[strict-checkpoint publication](checkpoint_publication.json), and
[seven successful checkpoint CI runs](checkpoint_ci.json) bind the first
publication to 342bd92dd00871d880482a2ad67ae71cb1bcff34.
Further publication and remote CI receipts are recorded only AFTER actual
GitHub readback. A local successful build is not a remote CI result.

The [full proof publication](proof_publication.json) is
9882c517fb5946e292169329d423a19a77a038b0, independently fetched as the
same tree bcab01b60d2440ccb3681828e71d9ea99314a16d. The
[actual exact-commit CI inventory](proof_ci.json) records all EIGHT push
workflows completed successfully, each with the requested proof head SHA.
The new R51 workflow is
[run 47335992747](https://github.com/hang4309/open-math-research/actions/runs/47335992747).
It runs the explicitly fresh project compiler and frozen-input checks;
inherited workflow successes are not all called fresh source builds.
The [independent remote audit](formal_audit/publication_ci_review/REPORT.md)
and its [machine-readable verification](formal_audit/publication_ci_review/remote_9882c517/REMOTE_VERIFICATION.json)
directly inspect the exact run's downloaded artifact. Four source compiles
and the frozen checker exited zero; all 28 closures and six frozen hashes
passed; the current project-cache path was actually removed. All four
replayed scientific files are equal after decompression. The artifact ZIP
digest agrees with GitHub and its 30-member manifest; text evidence is
preserved without committing compiled objects or temporary download URLs.

The [remote archive readback](archive_remote_readback.json) read all 27
parts from the published Git commit and verified all 395 original file
hashes after in-memory decompression. Subsequent evidence-only changes
preserve the accepted proof, specification, Lean module and CI runner.

Only narayanan-01-20261201 advances. Main, CRIM and Draft PR #5 remain
protected. No issue reply/closure, merge, promotion, reset or force push.
