# Q audit: the O-M12 child has exact value one

Date: 1 December 2026 (UTC+8).
Accepted mathematical input: 30f25b37b1f39a9080e8f2e5ce915bb01853c821.

## Accepted result and exact scope

The [complete V12 proof](../research/CRIM4_Q_O_M12_VALUE_ONE.md) establishes

\[
G(2,1,0,0,1,d,1,1)=1\qquad(d\ge3\text{ odd}).
\]

This is the actual M12 child of O_d=(1,1,1,0,0,1,d,1,1).
Its exact value one excludes two, closing precisely O-M12. The
four noncentral O residuals at the input become three: D2,D8,M89.
The main proof contains the complete fourteen-operation/twelve-row
table: eight rows are zero, and each other row has a checked
single-move reply to an exact value-one target.

| V12 child | Actual reply | Value-one target and contract |
|---|---|---|
| (2,1,0,0,0,d,1,1) | D8 | (2,1,0,0,0,d,1,0), new left support |
| (2,1,0,0,1,d,0,1) | D8 | (2,1,0,0,1,d,0,0), new right support |
| (2,1,0,0,1,d+1,1) | M56 | (2,1,0,0,d+2,1), old Wj at odd d+2>=5 |
| (2,1,0,0,1,d,1) | D1 | (1,1,0,0,1,d,1), old Cgap at odd d>=3 |

The replies exclude one from V12's children. They are not options
of V12 itself. Zero occurs and every option avoids one, so the
complete mex is one. This makes the single O-to-V12 edge a
completed no-two row.

The separate central condition C_d=(1,1,1,0,0,1,d-1,1,1)!=2
remains. There are four pointwise conditions in general, three at
d=3 using the actual O1=2 reply. At larger d the smaller O_(d-2)=2
premise is required. The all-odd O=2 statement is equivalent to
the three universal noncentral exclusions, not proved by this note.

The original parent remains 13/18 closed for odd d>=5 and 12/18
at d=3. Its open rows remain D3,D4,D5,M23,M45, with D7 additionally
open at d=3. No O equality, original D4 closure, original-parent
equality, general Q=3 or staircase formula is promoted to a theorem.
The new no-one result for (2,1,0,0,1,d,0,1) is not an exact
value-two result and does not close O-D8.

## Frozen mathematical inputs

| Manuscript | SHA-256 | Accepted contribution |
|---|---|---|
| [Left support](../research/CRIM4_Q_O_M12_LEFT_SUPPORT.md) | 5a91b5675e8758fef64223ccd4702bf096c0dbb6323acbc88d7ad41bf2bd8f0c | G(2,1,0,0,0,d,1,0)=1, odd d>=3, and its stated J exclusion |
| [Right supports](../research/CRIM4_Q_O_M12_RIGHT_SUPPORT.md) | 2f4b251fc9b079013973df963b32f37c3a8da6894d59528adf9608e74194ff8b | G(2,0,0,1,d,0,0)=G(2,1,0,0,1,d,0,0)=1, odd d>=3, and two precisely scoped replies |
| [Main V12 theorem](../research/CRIM4_Q_O_M12_VALUE_ONE.md) | f4ce591e5120bd3e459fda8f9b11b67abee258d3b7e2d8f3d69ed441a5c8c76c | V12=1, O-M12 closure and the exact three-row residual |

The mathematical hashes were checked before independent handoffs.
The final accepted files keep those exact bytes. Author/pending labels
inside them record the author's freezing stage; the independent
decisions in this audit establish acceptance within their stated scope.
Local short names in different notes refer only to their full tuples.

The left note's v1 had two stray plus characters in a prose paragraph.
The author archived those original bytes and replaced only those
characters with newlines before the final v2 author run and independent
reading. The revision history is retained. No mathematical statement,
operation table, parameter domain or proof dependency changed.

## Independent decisions and real execution

The [Reviewer package](q_om12_reply/reviewer/) accepts all three exact
manuscripts with no P0/P1 defect. Its scope reminders preserve the
unproved parent claims. The [fresh Verifier package](q_om12_reply/verifier/)
independently accepts the same three files. It began without the
author's or Reviewer's conversation and read none of their code,
observations, outputs or decisions. The Reviewer did not author
repairs or read author code. Both independently rebuilt the
mathematical objects from the frozen text and exact pinned inputs.

The roles' real commands, UTC timestamps, exit status, stdout/stderr,
source hashes and executed script bytes are retained. The assembler
also replays the unchanged independent verifier from the final
repository paths and records the actual result. Author checks are
supporting evidence, never counted as independent acceptance.

| Manuscript/table | Complete tables | Raw operations | Within-table distinct rows | Exact row pairs |
|---|---:|---:|---:|---:|
| Left Z | 1 | 12 | 8 | 28 |
| Right R and U | 2 | 22 | 14 | 43 |
| Main V12 | 1 | 14 | 12 | 66 |
| Total new proof objects | 4 | 48 | 34 | 137 |

All 34 canonical-word profiles use the actual minimum exponent,
an exact EE identity, and the actual suffix. There are four complete
mex certificates. These denominators are table instances and sums
within tables, not globally unique positions, numerical samples or
a held-out success rate. Supplemental independent reconstruction of
old O/original-parent context is reported separately and is not added.

The main author's first two checker runs failed at its own old-checkpoint
text guards: first a heading substring also matched a subsection;
then a comma-list assertion expected prose where the source has a
four-row table. The final version anchors the section headings and
compares the actual four literal table rows. Both failed runs, their
executed bytes and raw outputs are retained beside the successful
third run. The frozen mathematical manuscript was not changed by
these harness corrections.

No SG evaluator, recursive game tree, numerical parameter sweep, old
mathematical checker/certificate or CI was executed. The old DFA
module was read only for literal data. These are exact symbolic
proof checks relative to already accepted theorem contracts; no
Lean formalization or re-audit of every transitive old proof is claimed.

## Sensitive proof boundaries

- The left support's sole nonzero option is exactly the old
  (1,1,0,0,0,d,1,0)=2 theorem, at the same odd d>=3.
- Right U=(2,1,0,0,1,d,0,0) is not all-P. Its first child
  (1,1,0,0,1,d,0,0) ends at rejecting state 9, but its actual
  M12 move reaches the previously proved R=(2,0,0,1,d,0,0)=1.
  That reply excludes one without assigning a positive value
  from the rejecting state.
- The smallest main calls are Cgap_3, Wj_5 and both new supports
  at d=3. The d-1=2 zero child uses its real DFA seed, not an
  out-of-domain positive theorem.
- No new support induction, smaller V12 assumption or d=1 value
  is used. The old O induction remains explicitly conditional.

## Remote audit, publication and preservation

The [initial incremental audit](q_om12_reply/remote_incremental.json)
at 2026-12-01 05:01:54 (UTC+8) confirmed that the prior shared-A/Y
package already existed at 30f25b37. It was not recommitted.
PR #5 remained Open/Draft/unmerged, and actual main remained
f82d7321cad795548e12c22adcfe503092250e91.

All 17 issue/PR records were checked. Only PR #5 had updated from
the previous publication; non-PR issues had not. Claude #16/#17
bodies and timestamps were unchanged. Comments and reviews were
empty. Personal Gmail was accessible; its query overlapped the
previous check by 85 seconds and returned zero matching messages,
zero unavailable IDs and no next page. No email or GitHub comment
was sent and no account was reconnected. The
[prepublication refresh](q_om12_reply/remote_prepublication.json)
records the final actual checks.

Publication uses one commit on the research branch, based on its
verified current head, with a leased, non-force ref update. Remote
success is established by subsequent ref/tree/file readback, not by
an assumed upload or a prefilled self-commit hash. PR #5 stays Draft;
there is no merge, main edit or baseline synchronization.

The HANDOFF historical suffix is unchanged: 17,004 bytes, SHA-256
a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45.
Q Sections 1-33 and the old O/original-parent mathematical bodies
are preserved; current headers and the new Section 34 state the
superseding scope. The independent navigation report checks actual
links, headings, tuples, domains and history preservation.

## Evidence and next step

The [evidence README](q_om12_reply/README.md),
[publication checks](q_om12_reply/publication_checks.json),
[evidence map](q_om12_reply/EVIDENCE_MAP.json) and
[global SHA256SUMS](q_om12_reply/SHA256SUMS) bind the actual package.
The global manifest excludes itself and any subsequently generated
Git commit identifier.

Continue only Q with O-D2,D8,M89, preferably D8's complete source
(1,1,1,0,0,1,d,0,1). A no-one inequality for its M12 child is
not a value-two reply; its exact value or another actual reply
requires a separate proof. Do not reopen the completed O-M12.
