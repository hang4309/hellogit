# Q audit: even-gap replies close O-D6 and O-M78

Date: 1 December 2026 (UTC+8). Fixed accepted repository input:
`72d33fcc7e748547fafff40c010b604be76cd7a2`.

## Accepted result and exact limit

Independent review and a separate fresh-context verification accept

\[
G(K_c)=2,\qquad K_c=(1,1,1,0,0,0,c,1),\qquad c\ge4\text{ even}.
\]

The [main proof](../research/CRIM4_Q_O_EVEN_GAP_REPLY.md) gives actual
single-step replies from two children of
`O_d=(1,1,1,0,0,1,d,1,1)` for every odd d>=3:

| Local O row | Complete child | Its actual value-two reply |
|---|---|---|
| D6 | U_d=(1,1,1,0,0,0,d,1,1) | M78 -> K_(d+1) |
| M78 | V78_d=(1,1,1,0,0,1,d+1,1) | D6 -> K_(d+1) |

Thus both children avoid two, including d=3 by c=4. The previous
eight noncentral O obligations decrease to **six**:
`D2,D8,M12,M23,M67,M89`.

At an arbitrary fixed d the central child C_d remains a separate
condition. At d=3 it has the actual O1=2 reply; at larger d the
smaller-O premise must first be proved. O=2, original D4 and the
parent equality are not proved. The original parent remains
13/18 closed for odd d>=5 and 12/18 at d=3. General Q=3 and
the staircase formula remain open. No c=2 even-K theorem is claimed.

The main theorem uses seven complete direct mex tables and four
lower bounds supplied by genuine options of values 0,1,2. Its
only new companion is the odd terminal-candidate note, whose
even E=1 and odd M=2 supports were independently accepted first.
It does not rely on any unproved O value or on the other three
new obstruction notes.

## Frozen manuscripts and role separation

Each mathematical file was hashed before its independent handoff
and copied into `research` without editing the reviewed bytes.
Author/pending language preserved inside a frozen file describes
its pre-review state; this acceptance record states its current scope.

| Manuscript | SHA-256 | Accepted contribution |
|---|---|---|
| [Odd terminal candidate](../research/CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md) | `55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c` | Exact A/E/B supports, M_d=2 on positive odd d, K^O6_d!=2 on odd d>=3; complete U table |
| [Four-zero candidate](../research/CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md) | `dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d` | Exact R=2, even A=1 including 2, terminal-two L=1, B=2 and Z!=2 |
| [Middle candidate](../research/CRIM4_Q_O_D6_MIDDLE_REPLY_OBSTRUCTION.md) | `d5e25e753119c84630d06659dd54864956c3b04bb4e6cb0d3647c9051f69ee88` | J=(1,0,1,0,0,0,d,2)=2 and P!=2, using the preceding exact L theorem |
| [First-decrement candidate](../research/CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md) | `c7e6df9c3f4b0cd2e80b2ffaea771cc7c443b62d37c3ff83205c4b7b66237055` | Fixed double-zero support chain, even A3=2, T=2, A4odd!=2 and Y!=2 |
| [Even-gap reply](../research/CRIM4_Q_O_EVEN_GAP_REPLY.md) | `c62f4451e8ac4c433fd30b945264b3b877ffc04c55fd32c23f17a481606dcd15` | Even K=2 for c>=4 and the two genuine local O exclusions |

The drafter and Reviewer roles were separate. The Reviewer did not
write repairs or use author code/output as its independent evidence.
The fresh Verifier began without the author's or Reviewer's conversation
history and did not read either party's scripts or review results.
It rebuilt the proof objects independently from the frozen mathematical
text and fixed inputs. The publication assembler did not substitute its
own author checks for either independent verdict.

The Reviewer found no P0/P1 defect and recorded the still-open parent
claims as acknowledged scope limitations. The fresh Verifier accepted
all five files on their stated domains. These are mathematical reviews
plus mechanical proof-object checks, not Lean formalization or a new
audit of every transitive old theorem.

## Independent executions and sensitive boundaries

The independent implementations enumerate the complete legal **one-layer**
operation list, compare full affine tuples, solve collision equations
over the whole parity domain, reconstruct canonical words, and prove
their DFA states by exact seed/EE/suffix identities. Positive values
come from the complete mex arguments and exact old contracts, not from
rejecting DFA states.

| Proof object | Complete table instances | Raw operations | Sum of within-table distinct rows | Affine row pairs |
|---|---:|---:|---:|---:|
| Terminal | 6 | 63 | 44 | 166 |
| Four-zero | 4 | 42 | 28 | 86 |
| Middle | 2 | 26 | 18 | 73 |
| First decrement | 11 | 96 | 48 | 92 |
| Even gap | 7 | 68 | 48 | 152 |
| Total | 30 | 295 | 186 | 569 |

These totals count symbolic table instances. They do not count sampled
parameter values, globally unique game positions or independent holdout
tests. The fresh Verifier additionally records 175 variable profiles,
11 fixed words, 71 context-specific legal-edge assertions and 53
domain-inclusion records. Extra profiles establish the four lower-bound
zero witnesses and the fourth manuscript's direct P families.

The independently checked boundaries include:

- The odd M1 is the actual conjugate `(1,1,4,0,1)`, and every M
  recurrence lowers `(d-1)/2` by one; the d=3 response reaches M1.
- Four-zero A's central row has a genuine c=2 transient: run state
  6, EE image 11, suffix state 5; the c>=4 periodic suffix state is
  12. The manuscript does not claim a false fixed point at c=2.
- The double-zero supports use actual D2(1)=D4(1)=0 and actual
  D2(2)=D4(2)=3. The width-two, height-three rectangle is not
  confused with the even width>=4 case.
- The two OAE calls use their actual row/column parities and only
  the old theorem's specified `(d,1,0)` suffix.
- The main even-K proof uses c-1>=3, c+1>=5 and EvenL at c>=4.
  Its d=3 application is precisely c=4, with no hidden c=2 call.
- Every reply index is local. Two-edge candidate-obstruction paths
  are not counted as U's single-step replies. The successful U and
  V78 replies are separately checked.

See the [Reviewer evidence](q_od6_even_reply/reviewer/PORTABILITY.md),
its [main theorem review](q_od6_even_reply/reviewer/REVIEW_EVEN_REPLY.md),
and the [fresh Verifier's complete acceptance](q_od6_even_reply/verifier/REPORT_ALL_FIVE.md).
Real argv, stdout, stderr, exit status and hashes are retained.
The early Reviewer/Verifier middle-alias parser corrections are
disclosed in their reports; the frozen proof bytes did not change.
The later portability edits change I/O locations only and preserve
the Reviewer's mathematical assertion/function ASTs.

No SG evaluator, recursive game-tree expansion, numerical parameter
sweep, old mathematical checker/certificate or CI was executed.
The old Python automaton file was read only for literal data.
Existing CI success is not evidence for these new positive values.

## GitHub, mailbox and publication checks

At resumption the live branch and PR #5 were both at `72d33fcc...`.
The prior O-D3 recovery was already published and was not recommitted.
The live main ref was independently checked as
`f82d7321cad795548e12c22adcfe503092250e91`; a different PR base snapshot
was not mistaken for current main.

The [read-only incremental audit](q_od6_even_reply/remote_incremental.json)
checked all 17 returned GitHub issue/PR items, the Claude #16/#17
issues and their empty comment lists, and PR discussion/review
timeline. There was no new proof-gap report. Existing finite positive
SG statements in #16/#17 remain attributed external reports, not new
unbounded premises or values recomputed in this continuation.

Personal Gmail was accessible and checked. The increment after the
prior check returned zero messages, zero unavailable IDs and no next
page. A [second refresh](q_od6_even_reply/remote_refresh.json) through
2026-12-01 03:46:12 (UTC+8) again found no matching notification
after the 03:23:46 check. The [final prepublication refresh](q_od6_even_reply/remote_prepublication.json)
through 03:59:03 again confirmed the same branch/main refs, Open/Draft
PR and unchanged latest issues. Its Gmail increment after 03:46:12
returned zero messages, zero unavailable IDs and no next page.
No email or GitHub comment was sent.

Publication changes only the research branch. PR #5 remains Draft;
there is no merge, main edit or baseline synchronization. The
HANDOFF historical marker-to-EOF suffix remains exactly 17,004 bytes,
SHA-256 `a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.
The independent navigation review checks the six-row scope and links;
the publication check records the actual assembled hashes and a replay
from the final research paths. Remote publication success is established
by the subsequent branch/file readback, not by prefilled text here.

## Evidence entry and next step

The [evidence README](q_od6_even_reply/README.md) gives portable commands.
[EVIDENCE_MAP.json](q_od6_even_reply/EVIDENCE_MAP.json) binds roles and
files, and [SHA256SUMS](q_od6_even_reply/SHA256SUMS) binds the actual
publication artifacts. `author_only_w/` preserves an explicitly
unreviewed exploration checkpoint and is outside this acceptance.
It is not needed for either completed O exclusion.

Continue Q with the six residual O rows, preferably the local M67
child `(1,1,1,0,0,d+1,1,1)`, using new even K and
J_c=(2,1,0,0,c,1)=2 only on c>=4. Do not redo the completed
O-D6/M78 rows, assume O=2, or erase a central/endpoint condition.
