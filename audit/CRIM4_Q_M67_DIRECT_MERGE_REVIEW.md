# Q M6,7: direct-merge correction and independent review

Date: 30 November 2026 (UTC+8).
Fixed input checkpoint: `58318f773fc9d1d340ce6a120122b224ab9d7089`.

**Historical correction scope:** the fifteen/three ledger below was
published before the later [complete v=4 closure](CRIM4_Q_V4_CLOSURE_REVIEW.md).
The M6,7 reply remains valid; the new record supplies the other three
exclusions. Original reviewer/verifier records remain byte-preserved.

## Corrected claim

The user identified the missed one-step reply

`(1,1,1,1,d,2,1,1) -> (1,1,1,1,d+2,1,1) = X_(d+2)(4,2)`.

The reply merges adjacent coordinates five and six of the child. The
old base has SG 2 for odd target parameter at least five, so it already
proves the exclusion for odd d>=3. The endpoint-completed base extends
the isolated-child exclusion to odd d>=1. The current eighteen-child
reduction retains odd d>=5 and has **15 excluded children / 3 remaining
exclusions**: M1,2, M2,3, and M7,8. No exact SG value for M6,7 or the
parent X_d(4,4) is assigned.

The old-input subtotal is 12, followed by the same one Z and two C
contributions. The previous 11+1+2=14 count overlooked this old-base
reply. The independent Reviewer records that as a **P2 reporting
omission in the historical record**, now corrected in the current table
and summaries. The selected J reply was legal, but proving its target
value is unnecessary for this child. No J equality follows here.

## Separate roles and exact artifact binding

The coordinator drafted the explanation of the user's reply and edited
the current reduction and summaries. An independent Reviewer checked
the move and source domains. A separate fresh-context Verifier read
fixed-commit source snapshots, independently checked the same identity
and domains, and checked the changed summaries. Neither role drafted
the correction, and the fresh Verifier did not use the Reviewer's report.

| Artifact | SHA-256 |
|---|---|
| [Final one-step proof](../research/CRIM4_Q_V4_CENTRAL_MERGE_REPLY.md) | `ea15228d5ef25c17dc8f8ffde8f9797dc8173fea3d9c8fb65db2ac6bdcc0fb9d` |
| [Corrected eighteen-child table at 064d7b7](https://github.com/hang4309/open-math-research/blob/064d7b7d2f1e389a07e329b8e4357ba1e5895bed/research/CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md) | `b3f15d725cbbe35bd3c2f9a1e04a28e5606a59d4f441735b301dfc106646000c` |
| [Reviewer record](CRIM4_Q_M67_DIRECT_MERGE_REVIEWER.md) | `1e7dc845be9ba0c0dbdf8d0a3ef4fa4eee9d2f57e807ee21d984bc4a562df25b` |
| [Fresh Verifier and scope record](CRIM4_Q_M67_DIRECT_MERGE_VERIFIER.md) | `75c8705083fbe4ac8c52a1b98298525a88bfc50c491cf5126d2059574ece895b` |

The frozen proof draft had SHA-256
`045a79072ae127149fe7a77ac4df335294aeb353c9fac3d69070305fd89bbe74`.
Its finalization changed only the Status line; both independent roles
checked the exact diff and final hash. Reports are copied byte-for-byte.
Their source hashes and domain checks are included in the records above.

The mathematical verification is a single symbolic adjacent-merge
identity and a substitution into an existing infinite theorem. It
does not compute SG, scan parameters, expand a game tree, rerun old
tests, or reprove earlier lemmas. No new checker suite is needed to
establish this one-step consequence. The complete option list and
other seventeen row classifications are unchanged.

## Scope at the correction checkpoint and historical records

The summary for this historical correction is [Q Section 16](../research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#16-a-direct-central-merge-leaves-three-exclusions-30-november-2026).
At that checkpoint the proof plan, boundary pointer and HANDOFF used
the three-child ledger, and the selected R and S4-prefixed E targets
were unproved. The later closure now proves the R target and uses a
different short E(0) reply. General Q and the staircase remain open.

The older raw audit reports, scripts and observations retain their
original bytes. The [prior audit index](CRIM4_Q_V4_PROGRESS_REVIEW.md)
marks the fourteen/four ledger as superseded, links the archived
reduction at ced35bb, and gives the old reduction checker that exact
Git version via an explicit temporary input path. Those historical
commands were not run for this correction, and the old PASS records
are not represented as having caught the omitted alternative reply.

The coordinator rechecked PR #5, public audit issues and the verified
personal Gmail connection. The newest public audit remained issue #15;
the only matching GitHub mail remained the old run 46286014849 notice.
No work mailbox, outgoing message, merge, main update, or base sync
was used. These are coordinator observations, not account access
performed by the mathematical reviewers.

Publication is limited to the existing research branch with [skip ci].
The reviewed HANDOFF prefix receives only the resulting commit SHA
substitutions, then the unchanged historical tail with SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.
File-copy hashes, staged paths, Git trees and remote readback are checked
separately from the mathematical review. PR #5 remains Draft and unmerged.
