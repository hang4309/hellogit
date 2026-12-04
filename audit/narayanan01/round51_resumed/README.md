# R51 resumed evidence index

The exact resumed graph is R50 plus a core x having core neighbors
{0,5,10}, ordinary clique completely joined to all twelve core points,
and four single-bridge C5 satellites. This is distinct from both stopped
draft graphs. The main Narayanan inequality is OPEN.

## Strict checkpoint and independent review

- [Proof](../../../../research/NARAYANAN_01_ROUND51.md).
- [Fresh independent N=60 control](candidate_review/independent_control.py).
- [Execution receipt](candidate_review/execution_receipt.json), exact
  [summary](candidate_review/summary.json), [columns](candidate_review/columns.json),
  and all compressed full source/slot ledgers in the same directory.
- [Frozen initial reviewed text](candidate_review/ROUND51_checkpoint_reviewed.md).
  A subsequent analytical addition shows all R25 pool edges of a coupled
  shifted row are exactly the four T/V edges, using all three possible
  complete matching subsets. The reviewer separately confirmed this addition.
- Independent mathematical review reports are in `candidate_review/`.
  Same-model fresh contexts provide role separation, not human peer review.

The named control actually exited 0, with empty stderr. At N=60 it checks
the one specified witness, four actual pools and two shifted exits:
3,600 formal inverse slots, 3,512 legal and originally qualified slots,
3,192 distinct complete old directions. Every full ledger equals one
exactly. It does not enumerate graph orders or prove the infinite theorem
by testing finitely many examples.

The slot and source records retain actual directed cycle identities. No
type label makes a private row or column. Full W and original K are
computed for every old row in the recorded columns.

## Fresh issues and original statement/formal contracts

- [Issue audit](issues/ISSUE_AUDIT.md), all current bodies/comment pages,
  full inventory, actual job logs, independent check code and frozen hashes.
  Latest issue #27, all #20--27 had zero comments at retrieval.
- [Fresh baseline Lean audit](formal_audit/BASELINE_FORMAL_AUDIT.md):
  eight baseline modules were compiled from current source with empty
  project-object storage; only external dependency objects were reused.
  Forty-four public theorem and nine definition closures were checked.
- The original wrapper's comment-scanner error is preserved as a failed
  attempt; the separately recorded corrected wrapper succeeded. Likewise,
  an issue-audit assertion expecting `Built` rather than the actual
  `Replayed Narayanan01` is preserved and corrected without changing
  the underlying CI log.

The existing R50 GENERAL two-pool theorem handles the two-element sets.
Its four-element corollary is not described as the new graph theorem.
The public R51 spec is being independently reviewed; no new R51 module
or unexecuted CI is claimed at this initial strict checkpoint.

## Publication

[Initial remote readback](initial_remote_readback.json) records the actual
starting research HEAD and Draft PR #5 state. Checkpoint and later proof
publication receipts will identify their own exact SHA. Remote CI is
reported only for runs actually retrieved on that SHA.

Only `narayanan-01-20261201` advances; main, CRIM and Draft PR #5 are
protected. No issue reply or closure is made.
