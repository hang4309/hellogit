# Q audit: a complete value-two reply closes O-local D8

Date: 1 December 2026 (UTC+8).
Fixed accepted mathematical input:
e223fab2ac62853f5fba48fcc040e4f5ea14294a.

## Result and exact scope

The [complete E proof](../research/CRIM4_Q_O_D8_REPLY_TWO.md) establishes

\[
\boxed{G(2,1,0,0,1,d,0,1)=2\quad(d\ge3\text{ odd}).}
\]

This is a new complete mex proof for the exact family that previously
had only a no-one conclusion. Its parent S_d=(1,1,1,0,0,1,d,0,1)
has the actual M12 move to E_d, so S_d differs from two. O_d's D8
child is S_d. Exactly O's local D8 row is newly closed.

The complete E table has 13 raw legal operations and ten distinct
children. Its drop is zero and its D8 child is the previously proved
U_d=(2,1,0,0,1,d,0,0)=1. The remaining eight children have these
actual value-two replies:

| E row | Actual reply from that child | Full value-two target |
|---|---|---|
| D1 | M56 | (1,1,0,0,d+1,0,1), old CF at even d+1>=4 |
| D2 | M56 | (2,0,0,0,d+1,0,1), new R at even d+1>=4 |
| D5 | M12 | (3,0,0,0,d,0,1), new V at odd d>=3 |
| D6 | M56 | (2,1,0,0,d,0,1), new F at odd d>=3 |
| M12 | D4 | (3,0,0,0,d,0,1), the same V |
| M23,M34,M45 | D4 | (2,1,0,0,d,0,1), the same F |
| M56 | D1 | (1,1,0,0,d+1,0,1), the same old CF |
| M67,M78 | drop | (2,1,0,0,1,d), old short B at odd d>=3 |

Each reply begins at an E child, not at E. Consequently no E option
has value two, while zero and one occur; the complete mex is two.
The separate S-to-E edge then excludes two from S.

The noncentral O residual is now exactly D2 and M89:

| O row | Full unresolved child |
|---|---|
| D2 | (1,0,1,0,0,1,d,1,1) |
| M89 | (1,1,1,0,0,1,d,2) |

The central C_d=(1,1,1,0,0,1,d-1,1,1)!=2 remains an additional
pointwise condition. There are three conditions in general, two
at d=3 after the actual O1=2 reply. At larger d the reply to
O_(d-2) requires that smaller value first. The equivalence of all-odd
O=2 with the two universal noncentral exclusions is retained;
neither side of that equivalence is proved by this work.

The original parent remains 13/18 closed for odd d>=5, with
D3,D4,D5,M23,M45 open, and 12/18 at d=3, with original D7 also open.
O's local D8 and the original parent's already closed D8 are
different positions. O=2, original D4, original-parent equality,
general Q=3 and the staircase formula remain unproved.

## Frozen mathematical inputs

| Manuscript | SHA-256 | Exact contribution |
|---|---|---|
| [Odd middle](../research/CRIM4_Q_O_D8_ODD_MIDDLE_SUPPORT.md) | c814b13cd399d19d1f3e060ef6b2e1f550eac75857be837801fab0d0b1e06405 | T_d=(2,1,0,0,d,0,0)=1 and F_d=(2,1,0,0,d,0,1)=2, odd d>=3 |
| [Even reply](../research/CRIM4_Q_O_D8_EVEN_LEFT_REPLY.md) | a9c49488915c42e3d66319e1fc3bff1be0420aa71d73347bc853daf48eb0cbb4 | R_c=(2,0,0,0,c,0,1)=2, even c>=4 |
| [Actual boundary and V](../research/CRIM4_Q_O_D8_THREE_ZERO_REPLY.md) | 742657471d4409ef2ef7f6284030e8d9b20270d0cbbb51de87df48aa74e825bd | R2=(2,0,0,0,2,0,1)=2 and V_d=(3,0,0,0,d,0,1)=2, odd d>=3 |
| [Main E and scope](../research/CRIM4_Q_O_D8_REPLY_TWO.md) | 07d662aa4e973596554fe9011ad242e8074813f9da1aab58115c99d7d719b5db | E_d=2, O-local D8 exclusion and the exact two-row residual |

These author-stage mathematical bytes remain immutable after the
independent handoffs. Their author/pending headings identify the
freezing stage; the [acceptance gate](q_od8_reply/acceptance_gate.json)
binds the final independent decisions to these exact hashes.

## Actual endpoint proofs

Two small boundaries are essential. F_3 uses the already accepted
CF2=(1,1,0,0,2,0,1)=2, proved separately in the old base-closure
Section 3.6. V_3 needs the new, separately proved R2 above.
The even R theorem itself remains restricted to c>=4.

The complete R2 table uses three actual conjugations:

| Actual boundary input | Actual conjugate | Imported value |
|---|---|---:|
| (2,0,0,0,1,0) | (2,4,0) | 2 |
| (2,0,0,0,2) | (1,0,4,0) | 2 |
| (2,0,0,0,2,0,0) | (3,0,4,0) | 1 |

The full canonical words, their reversal and E/N exchange, and the
exact old contracts at parameter 4 are in the boundary manuscript.
The other R2 rows use the old exact bases (1,0,0,0,2,0)=2 and
(2,0,2,0,1)=2. No theorem restricted to c>=4 is extended to 2.
This gives the actual smallest V input without a new induction.

## Independent reconstruction and honest denominators

The [Reviewer package](q_od8_reply/reviewer/) and
[fresh-context Verifier package](q_od8_reply/verifier/) independently
reconstruct the frozen mathematics. The fresh Verifier starts without
the author's or Reviewer's conversation, implementation, output or
decision. The Reviewer does not author mathematical repairs or use
author code. Author checks remain supporting evidence only.

Actual commands, UTC start/finish, source bindings, script identities,
exit status and raw streams are preserved in the role packages.
The independent implementations retain their actual pre-execution
bytes. The unchanged fresh verifier is also replayed from the final
repository paths; its actual result is recorded in
[publication checks](q_od8_reply/publication_checks.json).

| New proof objects | Complete tables | Raw operations | Within-table rows | Affine pairs | Fixed pairs | EE profiles | Fixed child words |
|---|---:|---:|---:|---:|---:|---:|---:|
| T and F | 2 | 21 | 14 | 43 | 0 | 14 | 0 |
| Even R | 1 | 10 | 6 | 15 | 0 | 6 | 0 |
| Fixed R2 and odd V | 2 | 20 | 12 | 15 | 15 | 6 | 6 |
| E | 1 | 13 | 10 | 45 | 0 | 10 | 0 |
| Total | 6 | 64 | 42 | 118 | 15 | 36 | 6 |

There are six complete mex arguments and three actual fixed
conjugacies. The 133 pair comparisons comprise 118 whole-domain
affine pairs and 15 fixed pairs. The six fixed words are not EE
profiles. Counts are table instances, not globally unique positions
or numerical SG samples. Supplemental reconstruction of accepted
parent context is reported separately by each independent role.

No SG evaluator, recursive game tree, numerical parameter sweep,
old mathematical checker/certificate or CI is executed. Accepted
Game/DFA results and precise old positive-value contracts are the
fixed mathematical inputs; transitive old proofs are not all
re-proved by these programs.

## Execution and exploration history

All four frozen manuscripts have real author execution records.
The initial odd-middle tool-construction attempt failed with a
JavaScript SyntaxError before file writing or Python execution;
it created no mathematical run. The subsequent manuscript-bound
odd-middle run and the main E run each exited zero.

The Reviewer initially rejected its own source-location gate because
historical audit snapshots share research-file basenames. That
actual failed command and its script/streams are retained. The
location was then restricted to the exact pinned research path.
This was an evidence-location correction, not a mathematical repair.

An earlier five-table L=1 route was explored by the even-support
author. It was not needed once the shared V=2 reply was available.
Its provenance index is retained, but its unreviewed mathematics
and its objects are excluded from this accepted package and counts.
No independent acceptance is inferred for that unused route.

## Remote audit and publication boundary

The [initial read-only audit](q_od8_reply/remote_incremental.json)
at 2026-12-01 05:40:34 (UTC+8) confirmed the prior O-M12 package
already existed at e223fab2. Its sole parent was 30f25b37 and its
tree was b1ceb57b3eff7cbb459dce288dce5fc89cdf35d2.
That package was not recommitted.

All 17 issue/PR records were read. Only PR #5's updated timestamp
reflected the previous publication; non-PR issues were unchanged.
Claude #16/#17 bodies and comments were unchanged. PR conversation
comments, inline comments, reviews and incremental repository
comments were empty. Personal Gmail was accessible and the
100-second-overlap query returned zero messages, zero unavailable
IDs and no next page. No email or GitHub comment was sent and no
account was reconnected.

The [prepublication refresh](q_od8_reply/remote_prepublication.json)
contains the final actual observations. Publication uses one commit
on the research branch with its verified head as sole parent and
a leased non-force ref update. Resulting commit/ref/tree/file
identities are confirmed afterward; this file does not prefill its
own future commit identifier. PR #5 stays Open/Draft/unmerged.
Actual main remains f82d7321cad795548e12c22adcfe503092250e91;
no merge, main edit or baseline synchronization is performed.

## Preservation, evidence and continuation

The protected HANDOFF historical suffix remains exactly 17,004
bytes, SHA-256
a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45.
Old Q Sections 1-34, the previous O headers and mathematical
body, the original-parent body and the proof-plan prefix remain.
New current entries and Section 35 state the superseding scope.
The independent navigation report checks the actual assembled
bytes, links, anchors and precise conclusion boundaries.

The [evidence README](q_od8_reply/README.md),
[evidence map](q_od8_reply/EVIDENCE_MAP.json) and
[global manifest](q_od8_reply/SHA256SUMS) bind the assembled artifacts.
Frozen source/report whitespace is retained; actual formatting
observations are recorded separately from mathematical verdicts.

Continue only Q with O-D2 and O-M89, preferably the complete O-D2
source (1,0,1,0,0,1,d,1,1). The central premise stays explicit.
Do not reopen the completed O-D8/O-M12 or identify a no-two
inequality with an exact source value.
