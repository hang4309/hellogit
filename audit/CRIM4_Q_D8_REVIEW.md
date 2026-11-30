# Independent review and publication record: Q D8

**Outcome:** the independent Reviewer and fresh-context Verifier accept
the two frozen manuscripts in their stated scopes, relative to the fixed
accepted inputs. The odd-domain proof gives G(1^6,d,0,1)=1 for odd
d>=5; the separate fixed endpoint supplies d=3. The assembled result
therefore closes original D8 for every odd d>=3.

Fixed mathematical input:
`b0d32b10887aee19d98c3dde1443591f208e63d5`.

The original parent X_d(6,2) has eleven exclusions of 2 closed and
seven open for odd d>=5. At d=3 there are ten closed and eight
open: original D7 remains additional. Neither the parent equality
nor the general Q/staircase statements are certified by this record.

## 1. Exact proof scope and the two domains

| Published proof | Accepted conclusion |
|---|---|
| [Odd D8 support](../research/CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md) | G(K_d)=1 for K_d=(1^6,d,0,1), odd d>=5; five principal and eleven shorter double-zero support families each have SG 1 for odd d>=3. |
| [Separate d=3 endpoint](../research/CRIM4_Q_SIX_LEFT_D8_D3_ENDPOINT.md) | G(J)=G(T6)=1 for J=(1^6,2,0,0), T6=(3,0,1^6); C=(1^6,2,0,1) has an actual move to J and hence is not SG 1. |

K has seventeen operations and sixteen different children. Its sole
collision is M78=M89. Seven children are P; the nine N children have
explicit SG-1 replies. D1 and final deletion use the accepted five-left
odd terminal-zero theorem; M12 uses the accepted initial-2 double-zero
support; five rows use the new principal supports. The remaining K
row, D7, decrements its final 1 to (1^6,d-1,0,0).

For odd d>=5 that last reply is covered by the old OAE protected
suffix at the valid even parameter c=d-1>=4. At d=3 it is replaced
by the new fixed J proof. All other K replies and the complete
P/N classification are valid already at d=3. In each case, zero
occurs and every child avoids 1, so the complete mex is 1.

The fixed endpoint is proved through conjugate T6, with fourteen
distinct children: seven P and seven actual SG-1 replies. Two new
short supports A=(3,0,3,1,1,1), B=(3,0,1,1,3,1), six all-P
terminal-zero positions, and the exact old T2/TR/T4 values close
the finite argument. The two-left all-P suffix lift is applied to
the specific W=(3,1,2,0,0), whose children and those of W^{+2}
are P and remain EE-initial. The older even protected-suffix
theorem is used in this endpoint only at actual c=4.

The proof does not extend an arbitrary OAE prefix theorem to c=2.
It does not close original D7 at d=3: that is the different tuple
(1^6,2,1,1), while J is the double-zero reply used inside D8.
No I_d=1 guess, unknown parent value or general Q formula is used.

## 2. Independent mathematical evidence

The authors did not grade their own drafts. Each independent role
first recomputed the manuscript hashes, then read the exact accepted
source versions. The Verifier began without the authors' or Reviewer's
context, programs or outputs and sealed its mathematical judgment
before seeing publication summaries or the other role's report.

- [Independent Reviewer report](crim4_q_d8/reviewer/INDEPENDENT_MATHEMATICAL_REVIEW.md).
- [Fresh-context Verifier report](crim4_q_d8/verifier/INDEPENDENT_VERIFICATION_REPORT.md).
- [Exact acceptance/report bindings](crim4_q_d8/accepted_reports.json).

Both independent roles wrote and actually executed new narrow
symbolic checkers. Their source, raw observations, commands, exit
codes, and any failed diagnostic attempts are retained separately.
The completed mathematical executions have exit code 0. Program
output is supporting transcription evidence; acceptance also requires
the written mex, source-domain and dependency analysis in each report.

The checks cover every named one-step operation, leading-zero
normalization, all duplicate groups, exact affine noncollisions
throughout the parameter domains, actual one-move replies, fixed
conjugations, source identities and domains, and acyclic dependency
order. For variable E blocks, a seed and an exact EE fixed point
establish the whole domain, without parameter sampling. A rejecting
DFA state is used only as an N classification, never as an exact
positive nimber. The new support order uses no induction in d and
does not depend back on K.

No SG evaluator/recursion, game-tree expansion, parameter sweep,
old mathematical test/certificate or CI execution was used. The
evidence is separate model verification of a symbolic proof, not
CRIM Lean formalization or human peer-review endorsement.

## 3. Audit findings and their disposition

The [inherited scope review](crim4_q_d8/reviewer/INHERITED_SCOPE_REVIEW.md)
checked the b0d32b D8 ledger and the two specifically requested old
supports before new acceptance. It found no P0/P1 defect in those
inputs. The c=2 restriction was an explicit new endpoint obligation,
not an inherited proof error; it is discharged by the separate proof.

The related public issue timestamps were unchanged from the preceding
checkpoint. The Q portions of #9, #12 and #15 remained corrected.
No claim is made about their main-branch or other research-line
portions, and no issue was globally closed. The historical root
HANDOFF tail retains its previously recorded non-current missing
relative link; it is not a dependency of this proof.

A new nonblocking P2 formatting defect was found in the frozen
odd manuscript: one blank line after each of two appendix table
delimiter rows broke their GitHub table rendering. The publication
copy removes exactly those two gaps. Frozen author bytes remain
unaltered, and the status/navigation plus whitespace diff is explicit.
No mathematical correction is hidden in this formatting repair.

Author evidence is archived as provenance only. The endpoint author's
first tool call exposed one combined output field, not separate
stdout/stderr files. Its later [verbatim transcript preservation](crim4_q_d8/author/endpoint/d8_d3_endpoint_execution_transcript.json)
is explicitly labeled as such and records unavailable separate
streams and timestamp as unknown; the checker was not rerun to
manufacture a fresh execution record.

## 4. Frozen identity and publication binding

| Frozen manuscript | SHA-256 |
|---|---|
| Odd D8 proof | `222c8d15b0ed5e384326cbeaab5f3dbd5561242b6830fd778c5e561f5864b2a1` |
| Separate d=3 endpoint | `5533bd729bd95ab99fbf0ab51463e54c0d11ab828ae9c7eef45157040ae0c4a4` |

The [proof bindings](crim4_q_d8/proof_bindings.json) record both frozen
and published hashes. The [publication diff](crim4_q_d8/proof_publication.diff)
contains only the status/review navigation and the two specified
table-gap repairs. All mathematical claims, tables, replies and
source statements remain identical to the independently reviewed
frozen manuscripts.

Publication-only review separately checks these byte identities,
the current root HANDOFF, Q Section 25, the proof-plan checkpoint,
historical-ledger navigation, source domains, remaining-row counts,
and archived evidence. It does not repeat the completed mathematics.
The publication reports and exact bound manifests are archived in
the corresponding role publication directories.

The actual root HANDOFF is updated in the same commit as the new
proofs. Its historical tail remains exactly 17,004 bytes, SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.
Older checkpoint bodies are retained as historical text, with current
navigation where the D8 residual is now superseded. Accepted source
hashes always refer to b0d32b, not to mutable publication files.

## 5. External state and continuation

The [external status record](crim4_q_d8/external_status.json) gives
the actual initial ref, PR, public issue and notification reads.
PR #5 remains Open, Draft and unmerged on the same research branch.
The actual main reference remains
`f82d7321cad795548e12c22adcfe503092250e91`.
No base synchronization, merge, main edit or other research-branch
update is part of this continuation.

Only the previously authorized personal Gmail profile was confirmed
and its repository GitHub notifications queried. The latest relevant
notice is the existing public #11 Lean Comparator comment; the old
failure notice concerns historical commit 2f51b49. No work mailbox,
reauthentication or outgoing email/comment was used. Private mail
identifiers, addresses and bodies are not included in the archive.

The most recent listed completed branch workflow is the historical
successful run 46291772192 at 6316eec. It is not CI certification
of this new unbounded proof, and this continuation does not rerun CI.

For the selected X5(6,2), only D3,D4,D5,D6,M23,M34,M45 remain
to exclude from SG 2. At d=3 add original D7. This turn pursued
only D8 and its necessary supports; no conclusion about those other
rows is claimed. Keep PR #5 Draft and continue only Q.
