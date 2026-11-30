# Q audit: a complete value-two reply closes O-local D2

Date: 1 December 2026 (UTC+8).
Fixed accepted mathematical input:
ad41ccec394051a4014da064dd8f3180041d728f.

## Result and exact scope

The [complete C proof](../research/CRIM4_Q_O_D2_REPLY_TWO.md) establishes

\[
\boxed{G(1,0,1,0,0,1,d,0,1)=2\qquad(d\ge3\text{ odd}).}
\]

O_d=(1,1,1,0,0,1,d,1,1) has the local D2 child
A_d=(1,0,1,0,0,1,d,1,1). Its actual D8 move reaches the new
C_d=(1,0,1,0,0,1,d,0,1)=2, so A_d differs from two. Exactly
O-local D2 is newly closed. No exact A value is asserted.

C's complete table has 14 raw legal operations and ten distinct
children. Its drop is zero and its D9 child
(1,0,1,0,0,1,d,0,0) is exactly one by the new terminal support.
The other eight rows have these literal value-two replies:

| C row | Actual reply from that child | Full target and exact domain |
|---|---|---|
| D1 | drop | (1,0,0,1,d,0)=2, odd d>=3 |
| D3 | drop | (1,0,0,0,0,1,d,0)=2, odd d>=3 |
| D6 | D7 | (1,0,1,0,0,0,d-1,0,1)=2, even d-1>=2 |
| D7 | D6 | The same even d-1 target, including its actual parameter-two base |
| M12,M23 | M56 | (1,1,0,0,d+1,0,1)=2, old CF at even d+1>=4 |
| M34,M45,M56 | M56 | (1,0,1,0,d+1,0,1)=2, new even support at d+1>=4 |
| M67 | M12 | The same old CF tuple at even d+1>=4 |
| M78,M89 | drop | (1,0,1,0,0,1,d)=2, odd d>=3 |

Each reply starts in C's child, not in C itself. Thus no C option
equals two and both zero and one occur, giving the complete mex two.
The separate A-to-C edge then excludes two from O's D2 child.

Only one universal noncentral O obligation remains:

\[
G(V_d)\ne2,\qquad V_d=(1,1,1,0,0,1,d,2),
\qquad d\ge3\text{ odd}.
\]

This is O-M89, and remains unproved. The old central O child
B_d=(1,1,1,0,0,1,d-1,1,1) is different from the new C_d.
For a general fixed odd d>=3, the exact criterion is

\[
G(O_d)=2\iff G(B_d)\ne2\ \text{and}\ G(V_d)\ne2.
\]

At d=3, B3 has the accepted actual reply to O1=2, leaving only
V3!=2. For larger d, B_d's reply reaches O_(d-2); its value two
must be proved before using that reply to discharge B_d. With
the actual O1 base and strict descent, all-odd O=2 is equivalent
to the sole noncentral inequality holding over the whole odd
domain. Neither side of that equivalence has been proved here.

The original X_d(6,2) parent remains 13/18 closed for odd d>=5,
with D3,D4,D5,M23,M45 open, and 12/18 at d=3, where original
D7 also remains open. O=2, original D4, the original-parent
equality, general Q=3 and the staircase formula remain unproved.

## Frozen mathematical inputs

| Manuscript | SHA-256 | Exact contribution |
|---|---|---|
| [Short supports](../research/CRIM4_Q_O_D2_SHORT_SUPPORT.md) | 010a6b0f083f142b83b39054c09d0133a617c84b51c1d75964efdbf08ade5255 | (1,0,0,0,0,1,d)=1 for positive odd d, and (1,0,1,0,0,1,d)=2 for odd d>=3; two candidate exclusions |
| [D3 candidate obstruction](../research/CRIM4_Q_O_D2_D3_REPLY_OBSTRUCTION.md) | 559f9a6d2c9c91f379cb48b38581c58a8b1b7b63e0e8e6128012b3601ffe0391 | (1,0,0,0,0,1,d,2)=2, odd d>=3; excludes A's D3 candidate, independently of the main C proof |
| [Even central support](../research/CRIM4_Q_O_D2_EVEN_CENTRAL_SUPPORT.md) | 4524fce4387efacec804437093eaf8b45012af2f8389ed60ebb807b3ed27c9be | (1,0,1,0,0,0,c,0,0)=1 and (1,0,1,0,0,0,c,0,1)=2 for even c>=2; fixed E2=2 |
| [Even zero-gap reply](../research/CRIM4_Q_O_D2_EVEN_ZERO_REPLY.md) | 9372f88dfb1516cec7349852c307e02362d61035a25fa73fbd771ee4819d8622 | (1,0,1,0,c)=2, (1,0,1,0,c,0,0)=1 and (1,0,1,0,c,0,1)=2, only even c>=4 |
| [Terminal supports](../research/CRIM4_Q_O_D2_C_TERMINAL_SUPPORTS.md) | ed8c80556cfb3ccb4a1163ad4457cb6c964fc349ec29ea0469248e17d1b96d15 | The C terminal child has value one; (1,0,0,1,d,0) and (1,0,0,0,0,1,d,0) have value two, odd d>=3 |
| [Main C and scope](../research/CRIM4_Q_O_D2_REPLY_TWO.md) | 1a9a1a23a74ad23bdc236e14f5f195ec6804eb0b337b092e7caa54ddd72d3d16 | C_d=2, A_d!=2 and the exact one-row noncentral reduction |

The author-stage headings identify the point at which the files
were frozen. Final independent decisions are bound to these exact
bytes in the [acceptance gate](q_od2_reply/acceptance_gate.json).
The terminal-two J_d in the obstruction manuscript and terminal-zero
J4_d in the terminal-support manuscript are distinct full tuples.
The obstruction is accepted separately and is not a premise of C=2.

## Actual parameter-two boundary and dependency order

The two C-central replies call
T_c=(1,0,1,0,0,0,c,0,1)=2 at c=d-1. Therefore the actual
T2 base is indispensable. Its proof is not an extension of an old
c>=4 theorem. The even-central manuscript proves the following in
an acyclic order:

1. Z_c=(1,0,1,0,0,0,c,0,0)=1 for every even c>=2, using the
   separately accepted actual S2 boundary when c=2.
2. E2=(1,0,1,0,0,0,2)=2 by a complete fixed six-row table.
3. Two actual fixed value-two replies, with literal conjugate words:

| Actual target | Actual conjugate and accepted value |
|---|---|
| (1,0,0,0,0,0,2,0) | (2,0,6)=2 |
| (1,0,1,0,0,0,1,0) | (2,4,2)=2 |

The uniform eight-row T table at c=2 now uses Z2=1, old R3(2),
the two displayed fixed targets, old actual CF2 and the new fixed
E2. This establishes T2 before T is used. For even c>=4 its
central reply reaches T_(c-2), so induction on (c-2)/2 is strictly
decreasing. No T0 is called, and T2 is not counted as a second
complete table.

Separately, the short L theorem uses its actual old d=1 base and
decreases the odd parameter by two. It supplies K and the
terminal-support J4 theorem without any dependency on C. The
even-zero support uses only old inputs and its own earlier short
supports; its c>=4 domain remains unchanged. All four direct main
dependencies precede C, so C does not participate in a circular
induction. O's conditional induction belongs only to the remaining
reduction and is not used to prove C or A!=2.

## Independent reconstruction and honest denominators

The [Reviewer package](q_od2_reply/reviewer/) and
[fresh-context Verifier package](q_od2_reply/verifier/) supply
separate reconstructions. The fresh Verifier started without the
author's or Reviewer's conversation, implementation, output or
decisions. The Reviewer did not author the mathematical repairs
or read author checking code. Author runs are supporting evidence.

Both final independent reports accept all six exact final hashes,
with P0=0, P1=0 and no unresolved P2. The Reviewer completed six
initial and six final portable mathematical executions, all exit
zero; its full execution ledger separately counts source and intake
checks. The fresh Verifier's final complete mathematical execution
also exited zero, after the preserved source-anchor failure below.

Actual UTC times, command arguments, input and script hashes,
pre-execution script copies, exit codes and raw streams are retained
in the role packages. The unchanged fresh verifier must also run
from the final repository paths; its observed result is recorded in
[publication checks](q_od2_reply/publication_checks.json).

| New proof objects | Complete tables | Raw operations | Within-table rows | Affine pairs | Fixed pairs | EE profiles | Fixed child words | Complete mex proofs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Short L and K | 2 | 21 | 14 | 43 | 0 | 12 | 2 | 2 |
| D3 obstruction support and candidate inventory | 2 | 26 | 18 | 73 | 0 | 18 | 0 | 1 |
| Even Z, fixed E2 and even T | 3 | 35 | 20 | 43 | 15 | 14 | 6 | 3 |
| Even-zero N, T and P | 3 | 29 | 20 | 58 | 0 | 19 | 1 | 3 |
| Terminal T1, J0 and J4 | 3 | 33 | 20 | 58 | 0 | 20 | 0 | 3 |
| Main C | 1 | 14 | 10 | 45 | 0 | 10 | 0 | 1 |
| Total | 14 | 158 | 102 | 320 | 15 | 93 | 9 | 13 |

There are two new fixed conjugate applications. The 335 pair
comparisons comprise 320 whole-domain affine comparisons and 15
fixed comparisons. The 102 rows are summed within tables; they
are not globally unique positions. The nine fixed words are not
EE profiles. The D3 candidate has a complete inventory and an
exclusion, not a new exact-value mex proof, so fourteen tables do
not mean fourteen exact mex conclusions. These are symbolic proof
objects, not sampled parameter values or numerical SG data.

No SG evaluator, recursive game tree, numerical parameter sweep,
old mathematical checker/certificate or CI is executed. The results
are relative to accepted Game/DFA theorems and precise old positive
contracts. These programs do not re-prove every transitive old
theorem and are not proof-assistant-kernel formalizations.

## Actual revision and execution history

The main manuscript's first frozen version was
4fa23877d3405fcb92d570249d731620e629b687fd238e6df83daa32afb12696.
Both independent readers identified its non-premise naming error:
the separate terminal-two support was called J4 instead of its
defined J_d. The author corrected exactly that sentence and wrote
out the full tuple. The initial file, exact delta and actual runs
are preserved. The proof tables, values, moves, domains and
quantifiers did not change. Final acceptance is attached only to
the corrected main hash in the table above.

The root short-support author ran once with the original absolute
repository locator, then made a portability-only helper change
and ran again. Both actual runs and their different helper versions
are preserved; neither is relabeled as an independent verification.
The two main-author runs likewise preserve their respective bound
manuscript hashes. Their mathematical stdout is byte-identical.
The left and right authors have separate actual runs for their two
frozen manuscripts, with their own original delivery manifests.

An exploratory C-inventory command completed its named table before
a subsequent rg lookup failed on an unescaped regex brace. A
fixed-string lookup then succeeded. This is recorded as a source
search error, not disguised as a successful formal run or a failed
mathematical proof. Earlier unused candidate inventories and fixed
conjugates retain their historical labels and do not add to the
accepted proof counts.

The fresh Verifier's first mathematical execution (003) exited one
at an additional check of the old S2 conjugate input. Its proposed
text anchor combined a parameter-domain declaration and a value
statement into a sentence that the source did not contain. The
actual Four Part I Section 4.1 first declares even c>=2 and later
states that the terminal-decrement target (3,0,c,0) has value one.
The verifier corrected its locator to that actual passage; it did
not change a mathematical input. The complete execution 004 then
exited zero. Both script versions, actual traceback, UTC records
and raw streams are preserved in the independent package.

## Remote audit and publication boundary

The [initial audit](q_od2_reply/remote_incremental.json), completed
at 2026-12-01 06:41:04 (UTC+8), confirmed that the prior O-D8
commit ad41ccec394051a4014da064dd8f3180041d728f already existed on
the research branch and PR #5. Its tree was
8afa81cd789f07a100f3eb48ed823cbf20cf67b8 and its sole parent was
e223fab2ac62853f5fba48fcc040e4f5ea14294a. That commit is not
recreated or recommitted.

All 17 issue/PR records were compared. No non-PR issue had changed;
Claude issues #16 and #17 had no new comments, and PR discussion,
inline comments and reviews were empty. The initial PR-discussion
request had one actual RemoteProtocolError; its one read-only retry
succeeded and the failure is preserved. Gmail was accessible: the
incremental GitHub audit-mail query returned zero messages, no
unavailable IDs and no next page. No new proof-gap report was found.

The [final prepublication refresh](q_od2_reply/remote_prepublication.json)
at 2026-12-01 07:09:48 (UTC+8) records the later read-only GitHub
and Gmail observations. All 17 issue/PR records were unchanged
from the initial audit; Claude #16/#17 and all retrieved comment
or review lists had no new entries. Gmail was accessible with
zero matching incremental messages, and all fourteen requests
succeeded. The
branch is updated only after the expected parent, PR Draft/open/
unmerged state and unchanged main ref are rechecked. Publication
uses one new commit with the fixed accepted input as its sole
parent and a non-forced expected-head ref update. No branch upload
or resulting commit identifier is assumed in this in-commit note;
postpublication read-back establishes those facts separately.

PR #5 remains Draft, with no merge, main change or baseline
synchronization. No email or issue comment is sent. Continue Q at
O-M89, preserving the central premise and all actual endpoint
contracts.

## Preserved historical navigation limitation

The independent navigation inspection found two pre-existing broken
relative links inside the byte-protected HANDOFF historical suffix:
`research/CRIM4_AUTOMATON_FAMILY_REDUCTION.md` and
`research/CRIM4_PROVED_SUBFAMILIES.md`. Those paths are absent at
the fixed accepted input as well. They are retained as historical
P2 navigation limitations to preserve the required old bytes; they
are not current mathematical premises or new links introduced by
this work. The separate navigation report records them without
changing the mathematical acceptance findings.
