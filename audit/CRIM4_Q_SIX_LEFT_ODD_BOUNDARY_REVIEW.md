# Independent review: closing the six-left odd boundary

**Outcome:** the separate Independent Reviewer and fresh-context Verifier
approve the ten final frozen proof objects, relative to their fixed accepted
inputs. Each actually executed its own new symbolic checks. A real false
P assertion in the first K draft was rejected, repaired by an explicit
SG-2 reply, and independently checked again. The rejected original and
both roles' failure evidence are preserved.

The completed result is

$$\boxed{G(X_d(6,0))=G(1,1,1,1,1,1,d)=2\qquad(d\ge3\text{ odd}).}$$

It includes the selected X5(6,0) and supplies direct SG-2 options of
Q(7,0) and Q(6,1), excluding value 2 from those two Q positions.
General Q exclusion, exact Q=3 and the staircase conclusion remain open.

## 1. Proof objects and exact dependencies

All old inputs are fixed at
`f03275461ca53370cce7fc7686566c8dbeb6a59d`. Each role's source manifest
binds the actual Git blobs, including sources whose current navigation
changes in this publication. A rejecting DFA state never determines a
positive SG value.

| Published proof | New mathematical scope |
|---|---|
| [B and D4](../research/CRIM4_Q_SIX_LEFT_D4_ODD_B.md) | Lambda_even=(2,0,1,c)=2 for even c>=2; B_odd=(1,1,0,1,1,d)=2; the D4 reply. |
| [L parity row](../research/CRIM4_Q_THREE_TWO_ZERO_ROW.md) | L_c=(3,0,0,c), positive odd value 2 and positive even value 1. |
| [Odd U](../research/CRIM4_Q_SIX_LEFT_ODD_U_SUPPORT.md) | U_d=(2,1,1,0,d)=2, odd d>=3; two failed shorter-reply certificates. |
| [G response](../research/CRIM4_Q_SIX_LEFT_G_RESPONSE.md) | (2,1,1,1,0,t), even t>=0 value 1 and odd t>=3 value 2; D6/M12 replies. |
| [W response](../research/CRIM4_Q_SIX_LEFT_D5_M23_REPLY.md) | W_d=(1,2,1,0,1,d)=2 for odd d>=3, with complete short supports; D5/M23 replies. |
| [Corrected Pi/K support](../research/CRIM4_Q_SIX_LEFT_K_SUPPORT_R2.md) | Pi positive parity row and K=(1,1,2,0,t), even t>=0 value 1 and odd t>=3 value 2. |
| [Y one-support](../research/CRIM4_Q_SIX_LEFT_MIDDLE_ONE_SUPPORT.md) | Y_d=(2,2,1,0,d)=1 for odd d>=3, with E, even T/A, and J supports. |
| [H-star support](../research/CRIM4_Q_SIX_LEFT_H_STAR_SUPPORT.md) | (1,0,2,0,0,t), even t>=0 value 1 and odd t>=3 value 2. |
| [Z and M34](../research/CRIM4_Q_SIX_LEFT_M34_Z_RESPONSE.md) | Z_d=(1,1,2,1,0,d)=2 by odd d-to-d-minus-two induction; the last M34 reply. |
| [Complete parent assembly](../research/CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_CLOSURE.md) | All fourteen parent children, all odd d>=3, exact parent mex and the two direct Q exclusions. |

The dependency graph is acyclic after separating its explicitly decreasing
inductions. Fixed sources prove L, Pi and the original even-X helpers;
L gives odd U. B only needs its own new Lambda row and fixed inputs.
G uses fixed even U, its own even G induction and odd U. W uses L and
Lambda with its own short supports. K uses Pi. Y uses L/Pi/odd U and
its own E/T/A/J chain. H-star uses L. Those results precede Z, whose
only self-premise is Z_(d-2) from the actual old Z1 base. The parent
assembly comes last and is a premise of none of the helpers.

## 2. Role separation and actual evidence

The proof authors did not serve as their own Independent Reviewer or
fresh-context Verifier. Each review role hashed every new original before
reading it and checked the actual source statements and domains. Each
wrote and actually executed its own symbolic checker. Neither read the
authors' checker/results or the sibling role's mathematical results before
finishing its own review. The fresh Verifier began from a separate context.
This is role-separated model review, not human peer review or a formal
proof-assistant certificate.

| Scope | Independent Reviewer | Fresh-context Verifier |
|---|---|---|
| Lambda/B/D4 | [Report](crim4_q_six_left_odd_boundary/reviewer/b/REVIEW.md) | [Report](crim4_q_six_left_odd_boundary/verifier/b/INDEPENDENT_REPORT.md) |
| L/U | [Continuation report](crim4_q_six_left_odd_boundary/reviewer/continuation/REVIEW.md) | [L/U report](crim4_q_six_left_odd_boundary/verifier/lu/INDEPENDENT_REPORT.md) |
| G/W | Same continuation package | [G/W report](crim4_q_six_left_odd_boundary/verifier/gw/INDEPENDENT_REPORT.md) |
| K R1 failure and R2 repair | [Two-round report](crim4_q_six_left_odd_boundary/reviewer/k/REVIEW.md) | [Two-round report](crim4_q_six_left_odd_boundary/verifier/k/INDEPENDENT_REPORT.md) |
| Y/H-star | [Support report](crim4_q_six_left_odd_boundary/reviewer/y_h/REVIEW.md) | [Final support and assembly report](crim4_q_six_left_odd_boundary/verifier/final/INDEPENDENT_REPORT.md) |
| Z and full odd parent | [Assembly report](crim4_q_six_left_odd_boundary/reviewer/z_parent/REVIEW.md) | Same final package |

The [role-package manifest](crim4_q_six_left_odd_boundary/role_packages.json)
binds each original package checksum list. Raw checker sources, complete
results, source hashes and actual execution logs are archived unchanged.
Both K first-round executions exited 1 on the false assertion. Every final
mathematical package completed with exit 0. Completed B/LU/GW checks were
not rerun when later supports or publication summaries were added.

The fresh Verifier's final-package program also retained a separate initial
failure in its own bookkeeping: it had hard-coded the collision-pair total
as 445 instead of the directly summed 345. The original program and failure
log are preserved. Correcting that arithmetic constant required no author
proof change; the subsequent full execution completed with exit 0. This
checker correction is distinct from the real K mathematical repair.

## 3. The D4 candidate and the real repaired gap

The user-specified B_d has eleven legal operations and ten distinct
children, with only M23=M34 duplicated. Four children are P, two are
exactly 1, and the remaining four have the proposed SG-2 replies:

| B child | Actual SG-2 target |
|---|---|
| M12=(2,0,1,1,d) | Merge the last 1+d to (2,0,1,d+1) |
| Final deletion=(1,1,0,1,1) | Drop the last 1 to (1,1,0,1) |
| D6=B_(d-1) | Merge local coordinates 2,3 to (1,1,1,1,d-1) |
| D1=(1,0,1,1,d) | Drop d to (1,0,1,1) |

The first target required a genuinely new complete short mex: the fixed
old Four text had only excluded value 1 from Lambda_even, not proved
its exact value 2. Both roles checked the new six-child Lambda table,
including its c=2 endpoint. The other three targets are fixed exact
theorems in their actual domains. Thus B has zero, one and no two.

The first K draft falsely called `(1,3,0,d)` P at every odd d>=3.
Both independent checks found the exact orbit

$$0\xrightarrow{ENEEENN}12\xrightarrow{E^3}15
\xrightarrow{EE}15\xrightarrow{N}12,$$

whose final state is nonaccepting. The rejected assertion is not a
proof of an exact positive value or a refutation of K=2; it leaves
that draft's mex incomplete. R2 supplies the literal single move

$$(1,3,0,d)\xrightarrow{M12}(4,0,d)=\mathrm{Pi}_d=2.$$

Pi's positive odd domain includes d=3. R2 correctly counts two zero
children, one exact one and five SG-2 reply rows. The
[rejected original](crim4_q_six_left_odd_boundary/frozen/k_r1_rejected_author.md),
both failed executions, and the [exact repair diff](crim4_q_six_left_odd_boundary/k_r1_to_r2.diff)
remain available. Z and the parent bind only the corrected K object.

## 4. Boundaries and complete mex arguments

The substantive all-parameter checks include these distinct issues:

- Every named table includes all positive decrements, adjacent merges
  and final deletions, with leading-zero trimming and retained trailing
  zeros. Affine collision systems prove the stated duplicate groups and
  rule out additional coincidences throughout the parameter domains.
- L and W's P parity rows start at their actual positive F bases 1.
  They make no parameter-zero call. W uses its A at even>=2 and E only
  at even>=4, so d=3 calls A2 and E4, never the unproved E2 extension.
- G0, K0 and H-star0 are the exact old conjugate bases. Y's T0/A0
  have separately complete finite tables because final deletion joins
  merge-duplicate groups there. Their exceptional children are old
  F_(4,1)(0) and F_(3,2)(0) under literal conjugation.
- The even inductions decrease by two and never assume their later
  odd equalities. At c=2 each central reply reaches its actual proved
  zero base; no silent deletion of a trailing zero is allowed.
- Z has ten distinct children: two P, the actual Y_d=1 merge child,
  and seven rows with SG-2 replies. Its central child Z_(d-1) replies
  to Z_(d-2), so d=3 uses the fixed Closure §4A.3 Z1=2. No exact
  even-Z theorem is assumed.
- The final fourteen-child parent table uses the accepted even-X
  theorem for its exact one-witness. The old d=5 ledger's three
  lower-bound rows are explicitly checked at symbolic d,d+1,d+2
  against the full old Four domains. This validates the extension to
  every odd d>=3 instead of merely asserting it by analogy.

The programs verify transcription, literal moves, equality, conjugation,
source binding and exact finite-state identities. Their accompanying
mathematical readings verify the positive theorem inputs, complete mex
logic and well-founded dependencies. Every unbounded DFA claim is proved
by an exact finite EE orbit, not by sampling values of d or c. Assertion
counts are diagnostic inventories, not a measure of proof strength.

No SG evaluator, SG recursion, exploratory game-tree search or expansion,
parameter sweep, old test/certificate execution or CI run was used.
Accepted old proofs were reused, not redone.

## 5. Publication binding and preserved evidence

The [proof bindings](crim4_q_six_left_odd_boundary/proof_bindings.json)
map each original draft hash to its publication copy. The
[proof-publication diff](crim4_q_six_left_odd_boundary/proof_publication.diff)
changes only the status/navigation paragraph; all frozen mathematical
bodies remain identical. The K mathematical repair preceded its final
review and is separately bound by the R1-to-R2 diff, not disguised as a
publication edit.

The [summary diff](crim4_q_six_left_odd_boundary/summary_publication.diff)
records current Q Section 21, the proof-plan breakpoint, the historical
boundary-ledger notice and the HANDOFF template. Older proof sections and
the historical HANDOFF block are preserved. The latter is exactly
17,004 bytes with SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.

The [publication-input manifest](crim4_q_six_left_odd_boundary/publication_inputs.json)
binds those exact candidates. Separate
[Reviewer publication binding](crim4_q_six_left_odd_boundary/reviewer/publication_binding.md)
and [fresh Verifier publication binding](crim4_q_six_left_odd_boundary/verifier/publication_binding.md)
check the final copies and summaries without rerunning the mathematics.
The [archive manifest](crim4_q_six_left_odd_boundary/archive_manifest.json)
also binds those final reports; no manifest hashes itself.

After the mathematical commit exists, the HANDOFF publication may replace
only its two `__ODD6_SHA__` placeholders and one `__ODD6_SHORT__`
placeholder with that commit's actual full and short identifiers. Its
historical suffix must remain byte-identical. Scratch paths in archived
raw reports describe their original execution context, not required paths
for later review; the manifest maps them to the preserved objects.

## 6. External state and the exact next Q task

The coordinator checked PR #5, public audit issues and the verified
personal Gmail GitHub notifications at the start and before publication.
The [external-state record](crim4_q_six_left_odd_boundary/external_status.json)
contains only the relevant status, without personal account identifiers,
mail bodies or mail tracking URLs. PR #5 remained Open Draft and unmerged
at the fixed input head; actual main remained
`f82d7321cad795548e12c22adcfe503092250e91`.

The refresh detected a new [issue #11 comment](https://github.com/hang4309/open-math-research/issues/11#issuecomment-7269691164),
dated 2026-11-30T05:27:46Z, and its matching personal-mail notification.
The comment proposes Lean statement-comparison evidence for a Miller
theorem entry; it asserts no Q mathematical counterexample or proof gap.
It was recorded as a CI suggestion, with no CI changes or execution in
this Q continuation. Issue #15 remained unchanged. The mail query now
returned two messages, the old workflow notice and the new comment
notification, with no next page. No work mailbox was accessed and no
email, issue message or PR comment was sent.

All six previously open parent exclusions D4,D5,D6,M12,M23,M34 are now
closed by B,W,G,Z, completing X5(6,0)=2 and the stated whole odd row.
The next selected local Q target is X5(6,2). Its zero and one witnesses
are already fixed by the odd-total P theorem and Old Corollary 3.1;
its complete no-two condition remains to be proved. No exact value for
that target follows from the present boundary theorem. The old direct-D3
route is no longer needed, and no general Q or staircase conclusion is
claimed. Keep PR #5 Draft; do not merge, change main or synchronize its base.
