# Q D6: independent review and publication record

**Scope:** original D6 of X_d(6,2), namely H_d=(1^5,0,d,1,1),
and only the auxiliary statements required to prove G(H_d)=1
for every odd d>=3. Fixed accepted input:
`6eacee8f915d56d170e84354bb65e81f395f6e90`.

## 1. Result and exact mathematical boundary

The [main proof](../research/CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md)
and [terminal supports](../research/CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md)
give the complete mex proof

$$G(1^5,0,d,1,1)=1\qquad(d\ge3\text{ odd}).$$

H has seventeen raw moves and sixteen different children. The sole
collision is M56=M67, both giving the P-position X_d(5,2). Its
seven P children supply zero. Its nine N children have actual
one-move replies to proved SG-1 targets, so none of them has SG 1.
No exact positive value is assigned merely from a rejecting DFA state.

The new proof order is four elementary all-P supports B, Ev, Ej,
Ep; three W supports; A=(1^4,0,d,1); then H. Independently, the
eight terminal-support families supply four H replies without
assuming A or H. The other old inputs are D8's C=(1^5,0,d,0,0),
the five-left even interface at c=d+1>=4, exact short row values,
and specified OAE-prefix applications to the exact suffix (d,1,0).

The new Ev/Ej/Ep all-P arguments establish their own complete
even c>=2 domain. Their use at c=d-1 therefore includes c=2
when d=3. The old five-left even interface is used at c=d+1=4
there. No previously stated c>=4 theorem is extended to c=2.
There is no induction in d or circular same-task hypothesis.

The literal common child (1^4,0,0,d,1,1) of original D5 and D6
is reached from original D5 by its local D6 and from original
D6 by its local D5. It is not assigned an exact value. Its final
decrement reaches the exact OAE lift (1^4,0,0,d,1,0)=1, so its
own value differs from one. No old shared-candidate guess is used.

Consequently original D6 is excluded from two. For odd d>=5
the original parent now has twelve closed exclusions and six
open: D3,D4,D5,M23,M34,M45. At d=3 add original D7, giving
eleven closed and seven open. The parent equality, general Q
exclusion of two, exact Q=3 and staircase conclusions remain open.

## 2. Independent mathematical judgments

The exact sealed report paths and hashes are bound by
[accepted_reports.json](crim4_q_d6/accepted_reports.json).
The two roles first recomputed the frozen manuscript hashes,
then read the fixed accepted sources and wrote their own narrow
symbolic checkers. The author checkers and outputs were not
independent acceptance evidence. The fresh-context Verifier
sealed its mathematical judgment before reading the other role's
reports or publication summaries.

The [auxiliary Reviewer judgment](crim4_q_d6/reviewer/AUXILIARY_REVIEW.md)
and [auxiliary independent verification](crim4_q_d6/verifier/AUXILIARY_INDEPENDENT_JUDGMENT.md)
accept all eight auxiliary families for all odd d>=3. Their actual
new executions separately confirm 100 raw moves, 80 children,
70 P rows and 10 literal value-one replies. Their sealed bytes
remain unchanged during the main review and publication stages.

The [main Reviewer judgment](crim4_q_d6/reviewer/MAIN_REVIEW.md),
[combined Reviewer acceptance](crim4_q_d6/reviewer/COMBINED_ACCEPTANCE.md)
and [combined independent verification](crim4_q_d6/verifier/INDEPENDENT_VERIFICATION_REPORT.md)
accept the full D6 proof on every odd d>=3. Each role's main
execution independently checks nine tables, 93 raw moves, 76
within-table children, 53 P rows, 23 literal SG-1 replies and
330 exact affine pair comparisons. Both main runs exited 0
with empty stderr on their first executions. No failed main
checker or main-checker revision preceded either judgment.

Together the two manuscripts contain 17 named tables, 193 raw
operations, 156 within-table parent-child records, 123 P rows,
33 actual replies and 706 affine pair obligations. These are
summed symbolic record counts, not globally distinct evaluated
games or a finite sample being extrapolated to an infinite claim.
The Reviewer found one nonblocking P2 label/provenance issue,
addressed below; neither role found a P0/P1 mathematical defect.
The Verifier found no mathematical P2 defect.

Every mathematical check constructs only the expressly named
complete one-step tables. All-domain collision checks solve
affine coordinate equalities exactly. Each variable word has its
own fixed-prefix state, exact seed and EE fixed point, establishing
the whole domain without sampling. Prescribed replies are applied
once, not found by a successor search. The written review also
checks exact positive-value source statements, OAE hypotheses,
boundary parameters, the acyclic dependency order and the final mex.

Both frozen manuscripts contain author-output assertions inside
their evidence appendices. The Reviewer saw the auxiliary embedded
assertions; for the main manuscript it read the mathematics and
accepted-source hash rows while withholding the author-run material.
The Verifier encountered embedded assertions while reading the frozen
proofs. Neither role used those assertions as evidence. These exact
exposure distinctions are retained in their sealed reports. Neither
role read separate author checker/ledger/output files or the other
independent role's report before sealing its mathematical judgment.

These are independent model checks of a symbolic proof. They are
not CRIM Lean formalization, a CI proof of an unbounded statement,
or human peer-review endorsement. No SG evaluator/recursion,
game-tree expansion, parameter sweep, old mathematical test or
certificate, or CI execution was used.

## 3. Audit findings and retained development history

The [inherited scope review](crim4_q_d6/reviewer/INHERITED_SCOPE.md)
checked the actual root HANDOFF and the required accepted source
contracts before accepting new mathematics. No new P0/P1 defect
was found in those scoped inherited inputs. The public Q fixes
associated with issues #9, #12 and #15 remain present. No assertion
is made about their main-branch or other research-line portions;
no issue was globally closed.

A nonblocking P2 provenance wording issue was found in the frozen
main text: it called the explicitly defined common child the
"old shared D5/D6 candidate", although no precise historical
source identifies the user's intended candidate. The publication
copy clarifies that the displayed tuple is a local common-child
label. The formula, reply and exclusion are unchanged. The frozen
text remains intact and the entire nonmathematical diff is explicit.

The author development archives preserve the invalid OAE-prefix
suggestion (2,1,1,0), which was caught and replaced before freeze.
Its actual boundary word is EENENENN and the third partition row
is odd, so that proposed lift was invalid. The final terminal
support instead removes its internal zero and uses the exact S4
OAE prefix. The A2=(1,1,0,d,1) detour was rejected because its
last decrement reaches the accepted SG-1 value (1,1,0,d,0).
R/S/U named-table exploration was stopped without assigning those
families a positive value or claiming an obstruction. The short
OldT value was located in the accepted source and is reused,
not counted as a newly proved theorem.

These drafting corrections are not described as failed program
runs. Actual author and independent execution records retain
their original scope. Where an early exploratory tool invocation
had no separately saved output streams, the provenance says so;
no rerun or synthetic receipt was made to fill that gap.

The inherited historical root HANDOFF tail contains two absent
navigation targets, already recorded before this task. They are
non-current context, not dependencies of the new proof. Its
bytes are preserved exactly.

## 4. Frozen identity and publication-only binding

| Frozen manuscript | SHA-256 |
|---|---|
| D6 main proof | `3a7f326d3cedd8170b53ccaa446e6c7d57d04e6d6d439e574d577e3e9f2db3a4` |
| Eight terminal supports | `45b163fbb4c7951a0822659eb09737f31e5b6044fcd5147b267747a67b3e21de` |

The [proof bindings](crim4_q_d6/proof_bindings.json) record frozen
and publication hashes. The [complete publication diff](crim4_q_d6/proof_publication.diff)
contains only status/review navigation and the local-label
provenance clarification just described. Every mathematical tuple,
table, domain, exact reply and DFA profile stays unchanged.

The separate publication review checks those bytes, the current
root HANDOFF, Q Section 26, proof-plan checkpoint, original-parent
ledger navigation, remaining-row counts and archived evidence.
It does not rerun accepted mathematics. Its sealed reports and
their [final acceptance binding](crim4_q_d6/publication_acceptance.json)
cover the [publication core manifest](crim4_q_d6/publication_core_manifest.json).

The actual root HANDOFF is updated in the same commit as the two
proofs and this audit. Its historical tail remains exactly 17,004
bytes with SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.
Earlier Q checkpoint bodies and the original-parent mathematical
ledger remain historical text; current navigation identifies the
new D6 closure. All accepted-source hashes refer to fixed 6eacee8,
not to mutable publication files.

## 5. External state and continuation

The [initial external record](crim4_q_d6/external_status.json)
and [subsequent refresh](crim4_q_d6/external_refresh.json)
record the actual PR, branch, main and public-issue reads.
The research branch remains `crim4-staircase-sg-20261129`;
PR #5 remains Open, Draft and unmerged. Actual main remains
`f82d7321cad795548e12c22adcfe503092250e91`.
No base synchronization, merge, main edit or other branch update
is part of this continuation.

Only the already-authorized personal Gmail profile was confirmed
and its repository GitHub notifications queried. The relevant
notices remain the existing public #11 Lean Comparator suggestion
and an old failure notification about historical commit 2f51b49.
No work mailbox, reauthorization, outgoing message or PR/issue
comment was used. No private mail address, identifier or body
is included in this archive.

The last listed completed branch workflow remains the historical
successful run 46291772192 at 6316eec. It is not evidence for
this new unbounded proof. The publication commit uses `[skip ci]`.

Continue only Q at D3,D4,D5,M23,M34,M45 for the selected d=5.
At d=3, original D7 is an additional open obligation. Reuse D6,
D8, M12, D7 in its stated domain, and the completed boundary and
four-left results. Keep PR #5 Draft; do not merge or modify main.
