# Independent review and publication record: Q M12

**Outcome:** the separate independent Reviewer and fresh-context Verifier
accept the two frozen manuscripts for their stated domains. The new support
G(2,1^4,d)=1 for every odd d>=3 closes original M12 through the already
accepted first-merge equivalence. For the selected X5(6,2), ten exclusions
of 2 are closed and eight remain. The parent equality is still open.

Fixed mathematical input:
`e3bf7bd655826ed87601ad3cf81e2b456bc33f2b`.
The intervening `bbcba53` commit corrected the root handoff only; it changed
none of the accepted mathematical source files.

## 1. Exact mathematical scope

| Published proof | Accepted scope |
|---|---|
| [Even terminal supports](../research/CRIM4_Q_M12_EVEN_TERMINAL_SUPPORT.md) | G(M_c)=G(C_c)=1 for even c>=0, where M_c=(2,1,2,c), C_c=(2,1,1,2,c). Hence odd (2,1,1,2,d) is not SG 1 for d>=3. |
| [Odd terminal support and M12](../research/CRIM4_Q_SIX_LEFT_M12_ODD_SUPPORT.md) | G(A_c)=1 for A_c=(2,1,0,1,1,c), even c>=0; G(W_d)=1 for W_d=(2,1^4,d), odd d>=3; T_d=(2,1^4,d,1) is not SG 1; original M12=L_d=(2,1^4,d,1,1) is exactly SG 1. |

The complete M0 base has seven operations and six different children,
all P. M_even has eight different children; C_even has ten. Their
non-P children have the explicitly justified value-one replies. C0
is a fixed accepted value. A_even has eleven operations and ten
children, with only its two zero-adjacent merges coinciding; its A0
is also a fixed accepted value. Each even induction decreases c by
two and reaches the actual retained-zero base at c=2.

W_odd has twelve distinct children: six P, five with actual SG-1
replies, and a final-deletion child with the accepted bound at least
3. These facts prove the complete mex is 1. The argument is uniform
in odd d>=3 and does not assume W1 or induct through an unproved
odd value. T_d deletes its final 1 to W_d, excluding 1 from T_d;
the accepted equivalence then gives L_d=1. It does not require the
obsolete I_d=1 candidate.

No exact value of T_d, no equality X_d(6,2)=2, no general Q theorem
or staircase theorem is claimed. For odd d>=5 the eight remaining
parent exclusions are D3,D4,D5,D6,D8,M23,M34,M45. At d=3, D7
is additionally open: the earlier D7 theorem requires even central
parameter c>=4. The new M12 proof itself includes d=3.

## 2. Role separation and actual independent evidence

The authors did not grade their own drafts. Before reading, each
independent role recomputed both frozen manuscript hashes. Neither
used author checkers or their output as evidence. The Verifier began
in a fresh context and completed its mathematical judgment without
reading the Reviewer's report or program.

- [Independent Reviewer report](crim4_q_m12/reviewer/INDEPENDENT_MATHEMATICAL_REVIEW.md).
- [Fresh-context Verifier report](crim4_q_m12/verifier/INDEPENDENT_VERIFICATION_REPORT.md).
- [Exact report bindings](crim4_q_m12/accepted_reports.json).

Both roles wrote and actually executed their own new symbolic checker.
The programs check only the named one-step tables, exact affine
collision equations across the whole parameter domains, concrete
legal replies, literal fixed-source identities and the complete DFA
seed/EE-fixed-point identities. They do not replace the mathematical
mex, source-domain or acyclicity analysis, which is recorded in the
reports. The two mathematical executions finished with process exit
0 and empty stderr; the actual commands and raw observations are
preserved in the corresponding role directories.

For a variable exponent b+2h, the finite-state checks prove the seed
after E^b is fixed by another EE, then evaluate the remaining suffix.
This establishes every h>=0, rather than sampling parameters. The
collision checks solve affine equalities over all nonnegative integer
h. Operation or assertion counts are diagnostics, not measures of
proof strength. Rejecting DFA states receive no exact positive value.

The source ledger fixes the old A0/C0 values, V/R/G even supports,
Y_odd support, fixed final-drop lower bound, and the earlier L/T
equivalence at e3bf7bd. Their identities and domains match. None
depends on the new W equality. The dependency order is old inputs;
M_even then C_even; independently A_even; W_odd; T exclusion; old
L/T equivalence. This is acyclic apart from the three explicitly
decreasing even inductions.

No SG evaluator/recursion, game-tree expansion, parameter sampling
or sweep, old mathematical test/certificate execution or CI rerun
was used. The evidence is separate model verification of a symbolic
proof, not a Lean formalization or human peer-review endorsement.

## 3. Inherited audit gap handled first

The [inherited review](crim4_q_m12/reviewer/INHERITED_AUDIT_REPORT.md)
found a concrete P1 continuation/publication gap at e3bf7bd. Root
HANDOFF still said ten original obligations were open and proposed
I_d=1, while Q Section 23 and the accepted proofs already closed D7
for odd d>=5 and refuted I_d=1 for odd d>=3. The new handoff existed
only as an uninstantiated archived template.

The [reviewed root correction](crim4_q_m12/reviewer/HANDOFF_CORRECTION_REVIEW.md)
was published first in
[bbcba53](https://github.com/hang4309/open-math-research/commit/bbcba53eadbdbf393d2c3e1cd2e00e1507aeb28d).
Its exact frozen bytes are retained in
[handoff_correction_frozen.md](crim4_q_m12/handoff_correction_frozen.md).
The GitHub file was read back and matched those bytes. The present
publication updates the actual root HANDOFF again, together with
the new M12 proofs and current summaries; it is not merely a template.

The related public document requests were already corrected in the
research-branch Q scope: #9's Q/positive-plan/one-domino formatting,
#12's all-v balanced-square condition, and #15's three historical
handoff backticks. This does not certify their main-branch or other
research-line portions, and those issues were not globally closed.

The new inherited-document diagnostic initially produced a false
positive because a line-start-only display-math parser mishandled
valid multiline formulas. Its first failure and the diagnostic
revision are preserved in the reviewer package. A complete-block
scan found no content defect; no manuscript was changed to make
that diagnostic pass. No mathematical draft correction was required
by either independent role in this M12 review.

## 4. Frozen identity and publication binding

| Frozen author object | SHA-256 |
|---|---|
| Even terminal support | `6047b19b2715336034040bc99fff6516266c0dcef9e43e03f6d9119320d025c3` |
| Odd terminal support/M12 | `888f2966b824ba75629cf66b0891e5b708a7f8407c1066cfff0d95af8ab8c6d7` |

The [proof bindings](crim4_q_m12/proof_bindings.json) give each
published path and hash alongside the exact frozen copy. The
[publication diff](crim4_q_m12/proof_publication.diff) changes only
status and review-navigation text; both mathematical bodies are
unchanged. Old checkpoint bodies are retained, with current
navigation updates where the M12 residual has been superseded.

The root HANDOFF historical tail remains exactly 17,004 bytes,
SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.
The current header, Q Section 24, positive-nimber plan and original
ledger navigation all use the same domain-sensitive remaining set.
Separate publication checks bind bytes, source scope, summaries,
archived evidence and the preserved historical tail without rerunning
the completed mathematics. Their role records are archived under
the reviewer and verifier publication subdirectories.

Author checks are retained under the author directory as provenance;
they are not counted as independent acceptance. Fixed source hashes
refer to the actual git checkpoint, not mutable current files.

## 5. External state and continuation

The [external status snapshot](crim4_q_m12/external_status.json)
records the actual initial PR/ref, public audit and mail checks.
PR #5 remains open, Draft and unmerged. No main or other research
branch was changed. The actual main reference remained
`f82d7321cad795548e12c22adcfe503092250e91`.

Only the already authorized personal Gmail profile's repository
GitHub notifications were searched. The latest relevant notice
corresponded to the existing public issue #11 Lean
Challenge/Comparator suggestion; older failure notices concerned
historical commits. No work mailbox or reauthentication was used,
and no message was sent. Private mail identifiers, addresses and
bodies are not included in this public record.

The latest listed completed branch workflow, 46291772192, was a
successful historical finite check at 6316eec. It is not CI evidence
for this new unbounded proof. This continuation does not rerun CI.

Next remain only Q's eight original-parent exclusions for d=5.
A concrete continuation is D8=(1^6,5,0,1), using the already
complete seventeen-operation/sixteen-child ledger. The four-left
F theorem cannot be silently promoted to six left ones. Do not
reopen M12 or the completed D7 route, assume I5=1, or promote the
parent/general-Q/staircase statements. Keep PR #5 Draft without
merging, synchronizing the base or modifying main.
