# Independent review: the six-left, two-right Q reduction

**Outcome:** the separate Independent Reviewer and fresh-context Verifier
accept the five final proof objects for their stated auxiliary lemmas,
conditional reductions, complete one-step inventories and failed-route
certificates. They do not establish G(X5(6,2))=2. The parent still has
ten independent exclusions of 2 to discharge.

All accepted old inputs are fixed at
`5275716774783ba7434176e07e4f6d64d6062fac`. The previous six-left odd
zero-right proof and the u=4 strip are reused, not reproved.

## 1. Exact mathematical scope

| Published note | Accepted new scope |
|---|---|
| [Parent ledger](../research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md) | Eighteen distinct children of X_d(6,2), odd d>=3; eight direct fixed-input exclusions and the exact ten remaining parent rows. |
| [Central reduction R2](../research/CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md) | Eight specified extended even row families have SG 1 for even c>=4, with their terminal-zero supports; G(X_c(6,2))=1 iff G(X_c(5,2))!=1. Also records the complete open D8 table. |
| [First-merge reduction](../research/CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md) | New narrow terminal-zero supports; G(2,1^4,d,1,1)=1 iff G(2,1^4,d,1)!=1, odd d>=3; complete unresolved I_d=(1^5,d,1) table and failed shortcuts. |
| [Interface reduction](../research/CRIM4_Q_SIX_LEFT_V2_INTERFACE_REDUCTION.md) | Direct M56 exclusion; a complete fourteen-child conditional criterion for L_d=(1^3,2,1,d,1); the failed terminal-two S2 lift. No L or M45 value is assigned. |
| [Zero-reply obstruction](../research/CRIM4_Q_SIX_LEFT_V2_ZERO_REPLY_OBSTRUCTION.md) | G(2,0,1,1,d,0)=1 and G(1,1,0,1,1,d,0)!=1, odd d>=3; the precise limit of that terminal-decrement certificate. |

The parent exclusions closed by old inputs are D1,D2,D9,M56,M67,M78,
M89 and final deletion. Its unresolved rows are exactly
D3,D4,D5,D6,D7,D8,M12,M23,M34,M45. The old zero and one witnesses
only give a lower mex bound; they do not fill any missing no-two row.

The central and first-merge equivalences concern the value one. Their
residual conditions are sufficient ways to exclude two from the original
parent children, but are not claimed necessary for that weaker exclusion.
The shared I_d=1 candidate is itself unproved and is not an input to
any accepted new support lemma. Rejecting DFA states are used only for N.

## 2. Independent roles and executed evidence

The authors did not review their own drafts. Both review roles recomputed
each frozen draft hash before reading, bound every accepted source to the
fixed git object, and independently rebuilt the required symbolic checks.
Neither read author checker/results nor the sibling role's mathematics
before finishing its own mathematical review. The fresh Verifier began
in a separate context.

- [Independent Reviewer entry](crim4_q_six_left_two_right/reviewer/FINAL_MATHEMATICAL_REVIEW.md).
- [Fresh-context Verifier entry](crim4_q_six_left_two_right/verifier/INDEPENDENT_REPORT.md).
- [Frozen package bindings](crim4_q_six_left_two_right/role_packages.json).

The archived packages include the actual newly written checker sources,
literal source/draft hashes, complete observations, raw execution logs
and exit codes. Their final approved checks completed successfully.
The checks establish exact transcription and finite identities; the
reports separately assess mex reasoning, source domains and dependency
order. Diagnostic operation and assertion counts are not measures of
proof strength. This is role-separated model verification, not a Lean
formalization or human peer-review endorsement.

The mathematical checks cover complete decrement/merge/deletion lists,
retained trailing zeros, leading-zero trimming, exact affine collision
equations over the stated parameter domains, all proposed single-move
replies, finite DFA seed/orbit identities, and source endpoint conditions.
They do not use SG evaluation, recursion, game-tree search or expansion,
parameter sampling/sweeps, old script or certificate execution, or CI.

## 3. Repaired precision and preserved unsuccessful routes

The central R1 draft said that a paired prefix reply makes the whole
canonical word shorter by exactly two letters. Both roles independently
noticed the trimming qualification: for an S2 prefix, deleting its two
E letters can also trim the two leading Ns, shortening by four. R2 says
"at least two letters" and explicitly allows additional leading-N
trimming. The strict length descent used by the proof remains valid.
The [R1-to-R2 diff](crim4_q_six_left_two_right/central_r1_to_r2.diff)
and both frozen versions are preserved. The final accepted object is R2;
this proof clarification is not hidden inside a publication-status edit.

The interface author also preserved an earlier distinctness sentence
that omitted D4 from the two no-zero decrement rows. Its R2 describes
D4 and D6 correctly. The actual fourteen tuples and collision equations
were unchanged; the [revision record](crim4_q_six_left_two_right/author/interface/revision_note.md)
binds that author-stage correction.

The Reviewer's first execution for the final first-merge package stopped
on its own Markdown parser: it interpreted a grouped support-identity
row as a parent-operation label and raised a KeyError. The failed checker,
raw output, exit 1, execution receipt and parser-only repair diff are
preserved in that role's package. The corrected execution completed with
exit 0 and required no mathematical draft change. This execution failure
is distinct from both the central precision correction and the verified
failed reply certificates. The fresh Verifier's first full independent
mathematical run completed with exit 0.
Its preliminary literal-data reader had separately rejected a frozenset
Call node; the actual failure transcript is retained. The corrected
reader inspected only that call's literal set argument and never executed
the old program. This preparatory reader failure was not a mathematical
counterexample or a successful assertion.

The accepted failed-route certificates are substantive:

1. Appending 11 to the old B_d=2 tuple produces a position with an
   actual SG-2 option X_d(4,2); the enlarged tuple is not 2.
2. The shifted suffix (3,2,1,d,2) in the proposed S2 terminal-two
   lift is P. This invalidates that sufficient certificate, not the
   larger candidate equality itself.
3. I1=S7 has the accepted SG-1 option (2,1^5); it cannot serve as
   a value-one induction base. Also (3,1,1,d,1) has the newly justified
   SG-1 option (3,1,1,d,0), so that shifted value-one input is false.
4. The short V* theorem makes Delta_d not 1. Thus decrementing the
   last 1 of the I_d D3 child to Delta cannot be an SG-1 reply.

Three provisional P guesses for I_d children D4,M12,M34 were rejected
before adoption by exact terminal state 5. They are recorded as discarded
working guesses, not as repaired accepted-source theorems. The central
author's preliminary attempt to include c=2 also remains outside the
final domain c>=4; its scope note is archived. None of these unsuccessful
routes is reported as proving the current parent.

## 4. Publication binding

The [proof bindings](crim4_q_six_left_two_right/proof_bindings.json)
map the original frozen hashes to the published notes. The
[publication diff](crim4_q_six_left_two_right/proof_publication.diff)
changes only status and review-navigation text. Every mathematical body
is identical to its final accepted draft. R1/R2 mathematical precision
changes are recorded separately above.

The [summary diff](crim4_q_six_left_two_right/summary_publication.diff)
adds Q Section 22, moves Research hygiene to Section 23, updates the
current proof-plan entry, and supplies the new root HANDOFF template.
Older Q proof sections are unchanged. The historical HANDOFF tail stays
exactly 17,004 bytes with SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.

The two publication roles separately bind these summaries and evidence
copies to the already approved objects, without rerunning completed
mathematics. Their reports and hashes are added as publication evidence.
The final HANDOFF commit substitutes only the actual mathematical commit
SHA tokens into the reviewed template; it makes no proof change.

## 5. External state and continuation

The [external status record](crim4_q_six_left_two_right/external_status.json)
records the live read-only checks. At the pre-publication check the PR
was open, Draft and unmerged, still headed by the fixed input. Actual
main remained `f82d7321cad795548e12c22adcfe503092250e91`.
The public audit issue update set was unchanged. The existing
[#11 comment](https://github.com/hang4309/open-math-research/issues/11#issuecomment-7269691164)
concerns Lean CI Challenge/Comparator evidence, and alleges no Q
mathematical counterexample or proof gap. Issue #15 was unchanged.

The current profile's nonempty email and account ID matched the previously
verified personal profile. The narrow GitHub notification search returned
the same two message IDs as the previous turn, without another page;
there were no new messages to read. Personal addresses, mail IDs and
message bodies are not archived here. No work mailbox was accessed and
no outgoing messages were sent.

The next concrete task is X4(5,2)!=1 or the independent first-merge
residual (2,1^4,5,1)!=1. I5=1 remains only a candidate sufficient
certificate. General Q!=2, exact Q=3 and the staircase conclusion
remain open. Publication stays on the existing research branch with
PR #5 Draft, no merge, no main modification and no base synchronization.
