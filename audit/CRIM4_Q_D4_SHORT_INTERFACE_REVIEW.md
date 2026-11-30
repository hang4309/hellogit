# CRIM4 Q / original D4: both short gaps are one

## 1. Accepted result and unchanged outer obligation

For every odd d>=3, this continuation proves

$$G(B^{gap}_d)=G(C^{gap}_d)=1,\qquad G(A_d)\ge3,$$

where

$$B^{gap}_d=(1,0,0,1,1,d,1),\quad C^{gap}_d=(1,1,0,0,1,d,1),
\quad A_d=(1,1,0,1,1,d,1).$$

The two former Bgap witness candidates U1 and U2 each avoid one by an
actual move to a newly proved value-one short family. The prior complete
Bgap equivalence therefore gives Bgap=1. Cgap=1 is proved separately,
without the U2 theorem or the Bgap conclusion. Either value-one child,
together with A's established zero and two children, gives A>=3.
This is a rigorous obstruction to the proposed A=1 shortcut. It is
not a retraction of an accepted A=1 theorem: no such theorem was accepted.

**Original D4 remains open.** No exact A value, R value, original-parent
value, general Q exclusion, exact Q=3 or staircase formula is proved.
The original X_d(6,2) ledger is unchanged: thirteen exclusions closed
and five open for odd d>=5 (D3,D4,D5,M23,M45); at d=3, original D7
is additionally open, giving twelve closed and six open.

Current mathematical entry: [Q Section 29](../research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#29-both-short-gaps-equal-one-the-a1-shortcut-is-refuted-30-november-2026).
The [root handoff](../HANDOFF.md) and current proof plan carry the same scope.

## 2. Previous-window recovery was verified before new publication

The first remote read found research head
`b7084d4cd0c3bdc12126109f3278a7b51a7d896c`. The previous conversation's
retrieved ending said publication was starting, but did not report a
successful ref update or readback. The original D4 package was still local.
Its first actual publication in this continuation was
[e4f01b60ba7d5db1d141c203be992667b8ca277f](https://github.com/hang4309/open-math-research/commit/e4f01b60ba7d5db1d141c203be992667b8ca277f),
with parent b7084d4 and tree
`f4b292ed3104daba41a08c014339a6023debd113`.

The recovery readback matched the parent, full tree, all 649 changed
path/blob pairs and the complete root HANDOFF. The PR remained Open,
Draft and unmerged. Main was still
`f82d7321cad795548e12c22adcfe503092250e91`.
See [readback receipt](crim4_q_d4_short_interface/PREVIOUS_REMOTE_READBACK.json)
and [independent recovery verdict](crim4_q_d4_short_interface/recovery/PUBLICATION_VERDICT.md).
The 649 figure is publication bookkeeping, not a count of theorems or tests.

That recovery contains the four original D4 manuscripts, their ten narrow
supports and complete conditional reductions. This new package is a child
of that published checkpoint. It does not republish earlier M34 or external
audit fixes as new mathematical work. The previous complete conditional
equivalences remain valid; descriptions of the short gaps as unsettled are
historical and superseded by Section 29.

## 3. Frozen mathematical inputs and published copies

Each handoff was hash-checked before independent reading. The final research
copy changes only its status/navigation header. Every byte from its accepted-input
marker onward equals the corresponding frozen author manuscript, including
historical review requests and conditional-acceptance wording. The first U1
body describes the intermediate stage before U2 was settled; its new header
points to the combined current result.

| Manuscript | Frozen SHA-256 | Published copy |
|---|---|---|
| U1 and four short parity families | `a59686b57120a01968bc0b19ed0917c084d9488f071e2cd8a79e4e9bfe347a02` | [U1](../research/CRIM4_Q_D4_U1_OBSTRUCTION.md) |
| U2, even V, Bgap=1 and A>=3 | `38e3397e8e8b4b283e7c588f7218680ccd9862cb3725b5191381f8b26f235a3f` | [U2](../research/CRIM4_Q_D4_U2_OBSTRUCTION.md) |
| Cgap=1, terminal exclusion and A>=3 | `f7ee7c65095195ca590778a2ed261a905d88962b12e76773b95aeecfca0b99b2` | [Cgap](../research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md) |

Exact originals are in [frozen](crim4_q_d4_short_interface/frozen/).
[PUBLICATION_BINDING.json](crim4_q_d4_short_interface/PUBLICATION_BINDING.json)
binds each published file, unchanged mathematical body and frozen navigation.
It also records preservation of the original-parent proof body, Q Sections
1-28, the prior plan prefix, and the 17,004-byte historical HANDOFF tail.

Old mathematical sources are fixed at b7084d4. The original D4 frozen
main manuscript has SHA-256
`c0890f4f98208aaee82b2afd04bd9435401bd747928b0ea0aa153c17d5e7ed75`;
its e4f01b6 published version has SHA-256
`e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2`.
The frozen odd-gap premise used for Bgap has SHA-256
`c59dc979f2eacfa1289d9c85786c37f0844f07bf2729b9bf4cb72930f754f51b`.
All source domains remain those in the actual accepted statements.

## 4. Separate Reviewer and fresh Verifier decisions

The authors wrote the mathematical manuscripts. A separate Reviewer
independently reconstructed named one-step tables, exact all-domain affine
collisions, actual conjugate bases, literal replies and finite-state
identities. A Verifier started without inherited conversation history,
received the mathematical texts and exact source bindings, and built its
own checks without first reading author or new Reviewer programs/outputs.

Each role sealed its verdict before receiving the later integration
drafts. No author self-report substitutes for these judgments. Reports
below state their exact reading, execution and residual scope.

| Role / scope | Report | SHA-256 |
|---|---|---|
| Reviewer / U1 | [REPORT_U1](crim4_q_d4_short_interface/reviewer/u1/REPORT_U1.md) | `72687c0e85277ba9b4f43ea0c73a0fa1ede9bcb820b74f9e43db1941477bb95a` |
| Reviewer / U2 | [REPORT_U2](crim4_q_d4_short_interface/reviewer/u2/REPORT_U2.md) | `a22341b68492b91cce40fc476ea89b52cdec315cfe4ef7bb42487e5f8ce54cd7` |
| Reviewer / Cgap | [REPORT_CGAP](crim4_q_d4_short_interface/reviewer/cgap/REPORT_CGAP.md) | `b4200f19d8f174373a50d85c5330fee387b3be956d651cb69833570128af4d69` |
| Fresh Verifier / U1 and U2 | [U1_U2_VERIFIER_REPORT](crim4_q_d4_short_interface/verifier/u1_u2/U1_U2_VERIFIER_REPORT.md) | `f93c151977fa5ecc7df9842ab0a19177d24f0f90cad6acafdef33ce966867134` |
| Fresh Verifier / Cgap | [CGAP_VERIFIER_REPORT](crim4_q_d4_short_interface/verifier/cgap/CGAP_VERIFIER_REPORT.md) | `abd5c02a9c8fd05650567649ff3cbd276d4cc42bdd2d12cf52da5d2aad9d32e8` |

All five reports accept their stated mathematical scope with no P0/P1.
The Reviewer explicitly leaves author execution-history certification
outside its mathematical verdict (a disclosed P2 scope limitation).
The fresh Verifier reports no P0/P1/P2 in its own stated mathematical
verification scope. These statements do not certify unrelated author
experiments, future publications or the original D4 obligation.

The Reviewer ran three newly written mathematical checks once each,
with actual exit 0 and empty stderr. The fresh Verifier's final U1/U2
and Cgap mathematical runs also exited 0. The full records retain
source, stdout, stderr, exit and hashes; counts in those records describe
named finite symbolic obligations, never finite parameter sampling.

## 5. Actual bases, boundary domains and dependency order

The U1 proof has actual c=1 bases for R3,R4,F3,F4, obtained by
conjugation to `(2,4)`, `(2,5)`, `(1,1,4)`, `(1,1,5)` with values
0,3,2,1 respectively. Complete parity recurrences give the declared
values for every c>=1. U1's D4 reply is F4(d)=1.

The U2 proof starts E(c)=(1,0,0,0,1,c) at its actual c=0 base,
conjugate to `(2,4)=0`. Its parity proof then supports the complete
even V_c=(1,0,0,0,1,c,1) mex, for even c>=2. At d=3 the U2
reply is the explicitly covered V2, not an extrapolation from c>=4.

The Cgap proof uses actual J1, L1 and Cgap1 conjugate bases. Its
same-family recurrences decrease odd d by two and reach these bases
when d=3. K and N use already established supports. The old even-L
theorem is invoked only at c=d+1>=4, never at c=2. Cgap depends on
the U1 R4/F3 formulas but not on U2 or Bgap. Its terminal candidate
moves to N_d=1, so only its exclusion from one is asserted.

The original Bgap iff is reused in its correct direction: both residual
children avoid one, hence Bgap equals one. A has actual options with
values 0,1,2, hence A>=3. Neither rejecting DFA states nor replies
to a target of undetermined positive value are turned into exact
positive-value assignments.

## 6. The smaller R witness set has its own logical review

The new A>=3 fact removes A from the old complete R=2 equivalence's
value-one disjunction. The four independent no-two conditions on
C^R,M^R,I,E^R remain unchanged. The remaining possible value-one
witnesses are exactly C^R,M^R,E^R,T.

T must stay: its old value-two reply excludes T=2, not T=1.
I was already excluded from one by a different accepted reply; its
no-two obligation is still open. This sharpening does not prove R=2.

| Role / exact scope | Report | SHA-256 |
|---|---|---|
| Reviewer / three current-entry drafts' logic and scope | [integration review](crim4_q_d4_short_interface/reviewer/integration/REPORT_INTEGRATION_LOGIC.md) | `a2da6cef3df27ae5c19219e3c90c695dd5f8ee51d33c47ef9513ed559356d674` |
| Fresh Verifier / Q29.4 and HANDOFF4 only | [logic addendum](crim4_q_d4_short_interface/verifier/integration_logic/integration/LOGIC_VERIFIER_ADDENDUM.md) | `bfbec9975f6e6556c4d6204e91c127052a21f68d69552a5653cbf46a76e817ec` |

The fresh Verifier only hash-bound PLAN_CURRENT; it did not judge
that document's content. The Reviewer did read all three drafts.
The frozen draft hashes are retained in the reports and publication
binding. Both supplements were sealed after their mathematical reports.
Neither role reran completed mathematics to perform this substitution.

## 7. Failures and execution limits are retained

The author's earlier exploratory U2 c=2 EE-fixed check was false.
That source/output remains in the author archive. It is not a premise
of the V2 mex or any accepted theorem.

The fresh Verifier initially tried `ast.literal_eval` on a
`frozenset(...)` call while reading literal DFA data and actually
exited 1. Its failed source, stderr and exit are preserved. The fix
reads only the set literal argument; it does not execute the old
source. Final verification used the corrected reader. This was a
Verifier parsing failure, not a defect silently removed from the proof.

Recovery byte-checking failures are likewise preserved in the separate
recovery archive. Interpreter caches are excluded from the published
text records; they were not deleted or rerun to produce a cleaner history.
The earlier U1/U2 seal predates the later helper-import cache, and the
later seals explicitly exclude caches.

There was no SG evaluation, SG recursion, recursive game-tree expansion,
parameter sweep, execution of old mathematical scripts/tests/certificates,
or CI request in this continuation. Old DFA code was read as literal
data through AST, not imported or run. New one-step symbolic algebra,
conjugation and state identities support the mathematical arguments.
This is model-role-reviewed symbolic mathematics, not CRIM Lean
formalization and not a claim that the general Q task is complete.

## 8. External issues, personal-mail check and publication boundary

The related public audit issues #6,#7,#8,#9,#11,#12,#14,#15 and PR
conversation/review/inline channels were checked. #6/#7 were already
closed. The Q formatting and balanced-square condition fixes were
already present at `cfbce8cdcc91f74368b9e0dc856d51dada21d583`;
research-branch backticks were already fixed at
`58c5a5cbb7adf9173e71f47709b0449a51d23286`.
No new external Q mathematical defect was found, and no duplicate
fix or global issue closure was made. Older issue #14 audits an older
checkpoint and is not certification of these new proofs.

The authorized personal Gmail account was accessible and actually
checked for this repository's GitHub notifications since 28 November
2026. The query had 16 matches, no further page; 14 relevant bodies
were read. The latest relevant audit notification corresponded to
[the public #11 comment](https://github.com/hang4309/open-math-research/issues/11#issuecomment-7269691164),
concerning MNS Lean comparator hardening, not a Q counterexample.
The remaining relevant notifications were historical CRIM failures.
Two unrelated OEIS notifications were not read. No work mailbox,
reauthorization, outgoing mail or comments were involved.

The public [external status record](crim4_q_d4_short_interface/EXTERNAL_STATUS.json)
contains these scope facts without a personal profile or private mail
body. It also states the conversation-access limit honestly: the relevant
ending was retrieved through history search, while the full linked web
transcript could not be opened without its originating browser context.

Only the research branch is a publication target. PR #5 stays Draft;
no merge, base synchronization or main edit is authorized here. The
commit uses `[skip ci]`; historical CI success is not represented as
verification of the new unbounded mathematical claims. New remote
publication is only established by the actual expected-head ref update
and subsequent commit/tree/HANDOFF/PR/main readback, not by this document
or a local commit. The final publication manifest binds the content
reviewed for this update; it cannot predeclare its own future commit SHA.
