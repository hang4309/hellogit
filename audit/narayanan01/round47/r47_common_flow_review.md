# ROUND47 independent C5 common-flow review

Reviewer: `/root/audit_issues`, independent REVIEWER seat. Date: 2026-12-04
(UTC+8). Repository read-only; no proof repairs authored here.

## Input binding and strict verdict

The candidate `r47_c5_flow_draft.md` was hash-checked before reading:

`c1140241fb612b80d6649d0b0d8e08ac7ee319e5de961fe5e255aa237de23c24`.

The reviewed geometry/C7 draft is
`10ed956efdf51044737c8d57f3431c263dc91a5b7f689711c7b72902126045fa`;
its exact first-checkpoint manuscript is separately bound at
`7598ad961b9cc0187e7b9b4afaf336033ee3f81e4b934c8c8eacadb0a299824b`.
Original R21/R25/R36 definitions and the actual R44/R46 auxiliary statement
interfaces were read. No other reviewer's verdict or fresh-verifier output
was used to establish the following conclusions.

**PASS:** the four-type construction supplies the claimed simultaneous
C5 table on the EXACT +5–8,+7–9,+6–10 graph, for every even q>=2 and every
actual T/U residual even cover, tour and retained direction. Combined with
the independently reviewed complete geometry and C7 continuation, matching
size permits the stated original-K-qualified R21 / original R25 auxiliary
union. No P0/P1 mathematical gap was found. This is not an unrestricted
permanent theorem or a proof of a uniform-root prescription.

## 1. Actual active types and legal exits

I independently checked all four deletion matchings and root neighborhoods.
The choices are T9: retain 0-10, borrow 7-8; T10: retain 7-9, borrow 0-8;
U9: retain 6-10, borrow 4-5; U10: retain 4-9, borrow 5-6. Their sole possible
weak cyclic neighbors are respectively 4,6,7,0. Each weak vertex sees exactly
one endpoint of its fixed borrow. It sees respectively 7,0,4,6 and misses
8,8,5,5. Ordinary vertices see both endpoints.

An affected ancestor really has m=3, M=D union {p}, with p disjoint from
the selected C5, and retains the four satellite cycles. Its active root
cannot have another core or satellite cyclic neighbor outside the stated
weak/ordinary alternatives. Two ordinary neighbors give d=a=4. One weak
neighbor gives d=2 times its number of neighbors in p, hence d in {0,2,4},
and a=2. Dead d=0 signatures are unchanged. Thus every affected row has
positive a and d<=2a, including the genuine unequal-count case.

For different active roots, each root-9 deletion matching contains vertex
10, and each root-10 deletion matching contains vertex 9. The other root
therefore cannot lie in ANY old odd channel. At root 9 the T/U retained
pairs share endpoint 10 but are distinct; at root 10 they share endpoint
9 but are distinct. Pairwise matching disjointness excludes two types at
the same root. These facts establish one active type per actual old row,
without assuming that source supports or pool labels privatize rows.

## 2. All pools and receiving columns use their actual identities

A repair matching is {C,p}. It cannot equal its own deletion matching
because p is disjoint from that support and cannot be the removed pair B.
It also cannot equal the other support's deletion matching: at root 9 it
would have to contain both 0-10 and 6-10, and at root 10 both 7-9 and 4-9.
Each pair of required edges shares an endpoint. Other roots are different
actual columns, and a two-pair target cannot be a C7 pool or repair.

The same endpoint argument proves that a fixed actual receiving matching
cannot contain retained signatures for both supports at its fixed root.
Thus it has at most one of the four repair types. This is a derived
matching fact, not a private-column assumption. A full target also fixes
all retained actual cycles and directions; differing originating groups
do not supply additional copies of its capacity.

## 3. One complete old direction and one complete column ledger

Each new source direction has two original legal half-edges, at roots 9
and 10. The two directions together give h=1 at each active pool. All old
mass at each active pool is consequently withdrawn. For one actual old
direction all d pool edges and a repair edges operate the same Q and have
the same raw beta, so the same beta/W under the COMPLETE row normalization.
Their sets are disjoint. Removing ell=d beta/W once and sharing ell/a over
the a exits conserves the full row and keeps every edge nonnegative.
The reversed Q is a separate row, not another account for this direction.

The derived edge increment is at most 2 beta/W<=2 w_R. This uses the
ORIGINAL gate K>=1 and W>=K, together with the exact receiving-channel
identity beta=w_R. No further W-1 reserve is spent after normalization.
Unchanged channels and inverses retain their original normalized weights.

For a fixed actual receiving target there is one possible repair type,
hence one fixed borrowed pair B. Its endpoints can be an adjacent block
in at most one actual circle, at most once. That actual block has at most
two inverse old orientations; qualification or zero pool loss can only
remove possible contributors. The missed vertex 8 or 5 lies in that SAME
circle, giving unavailable starts j+1 and j-2. They are distinct for every
circle length at least four, including C4, and supply four absent direction
slots. Therefore the complete selected increment is at most 4 w_R<=S0.

The full identity 1-H=S0+SK+SW retains every usable original-qualified
inverse and its whole current W. It gives final repair slack at least
SK+SW. Active pools end at load one, inactive pools stay unchanged, and
other targets either stay unchanged or obey this one receiving-column
bound. Complete unit rows also give the R36 u=1 ceiling. All actual covers
are included; no restriction to one circle or a representative tour occurs.

## 4. Analytic necessity of positive withdrawal

For each of T and U, the five-C_N construction is a full cover when N>=10
is even and q=5N-6. I checked the mixed P6 tour and the four ordinary tours.
Every ordinary-channel inverse at any of the five roots has L=N-1, m=3
and r=2, since the sole nonordinary root sees exactly two induced-support
neighbors and both borrowed ordinary endpoints. The two releases adjacent
to that root each lose four directed outputs, so literal D=12N-20.

With A=5N/[2(N-1)] this gives beta=1/(10N) and COMPLETE
K=W=(6N-10)/(5N)>=1. Satellite K terms and degrees are separately zero,
whether vertex 0 lies in M, Q or retained E. No satellite symmetry under
the core reflection is assumed. Four ordinary circles supply
H>=4N/(6N-10)>2/3 at every pool root. The total direct five-root residual
is at most 5(2N-10)/(6N-10)<5/3<2. This proves that some old mass must move
under any direct root allocation; it does not allege cross-support overload.

## 5. Qualified failure of the old T10 borrow and exact hand control

For the even-q>=4 family in §8, I checked the full cover and all Q edges.
The nonordinary matching degrees at 10,6,1,2,3,4 are 3,3,2,1,1,4, giving
r=22. The named literal release counts sum to 34; the q-4 middle ordinary
releases add 12 each. Hence D=12q-14, while satellites separately have
K term and actual degree zero. The COMPLETE values are

`K=(6q-14)/(q+6)>=1`, `W=(6q-7)/(q+6)>K`, `beta/W=1/(12q-14)`.

At root 10, weak neighbor 6 sees both endpoints of p={5,o0}, so there are
four positive active pool edges. It sees neither endpoint of the old
borrow 79, so that old exit count really is zero in an original-qualified
row. It sees only endpoint 0 of new borrow 08, giving two legal exits.
This proves failure of that old fixed repair choice, not failure of the
full I relation or of every possible allocation.

For the named q=4 target I independently hand-checked the zero positions
{2,3,4,5,8} and eight unavailable starts, leaving only blocks 14-8 and 8-0.
For the unchanged 14-8 ancestor, the nine literal release counts are
6,2,6,2,4,0,2,4,4, summing to 30. Its r=22, K=1, W=3/2. Here vertex 0
is on Q rather than matched, so the satellites have no matching-cross edge;
their complete K/degree contribution is still zero. The selected 8-0
ancestor has r=22, D=34, K=1, W=17/10 and d=4,a=2.

Both usable blocks give two directions, all original-qualified. Retaining
the unchanged pair gives exactly H=32/255, S0=4/5, SK=0, SW=19/255.
Each selected direction gains 1/17 on this receiving edge; together they
give Delta=2/17 and final slack 193/255. These are independent ANALYTIC HAND
CHECKS of the draft's proposed control, not an execution result. No expected
answer was supplied by this reviewer to a fresh numerical verifier.

## 6. Approved new finite matching-exclusivity public specification

The proposed new Lean statement is suitable if its graph-free interface
keeps these exact definitions and assumptions: arbitrary V with decidable
equality, an injective core label c:Fin11->V, four fixed types T9/T10/U9/U10,
their actual root/retain/borrow pairs as in §1, M and N finite collections
of finite endpoint sets, and separate pairwise-disjoint matching hypotheses
on M and N. Q is disjoint from the union of all M endpoints. Active means
root in Q and both retain and borrow in M. Repair signature means the
fixed target vertex equals the type's root and retain belongs to N.

Then Active(M,Q,a) and Active(M,Q,b) imply a=b, and for the SAME target
vertex v, Repair(N,v,a) and Repair(N,v,b) imply a=b. The cross-root case
uses membership of the other root in a matched edge; the same-root cases
use distinct retained pairs sharing endpoint 10 or 9. Injectivity supplies
all required distinctness. Requiring every matching edge to have two
vertices is a valid actual-matching interface, though these uniqueness
conclusions only need pairwise disjointness; the four concrete pairs have
cardinality two from injectivity.

N's matching condition must be explicit, not silently borrowed from M.
No private-column conclusion is assumed. These conclusions formalize only
matching exclusivity, not graph adjacency, R25 selectors, literal I degrees,
original K, complete W, the row restoration or the common capacity theorem.
This approves the mathematical public specification before implementation;
an implementation and actual compilation require their own later evidence.

## Execution and scope

No graph enumeration, parameter sweep, compiler invocation or CI run was
performed by this reviewer for this report. All numerical conclusions above
were derived from the stated actual edge patterns and original definitions.
No repository file, old review body or frozen evidence was edited here.


## 7. Independently checked analytic positive-repair supplement

Root proposed the following additional consequence after the main draft
review. **PASS for inclusion:** for the §8 old-rule-failure family, fix
root 10, N={79,5-o0}, and
R=(6,o1,1,2,3,4,o2,...,o(q-1),8,0). It has length q+6 and its root-word
zeros are exactly {2,3,4,5,q+4}. For even q>=6 the two shifts of those zeros
have union {0,1,2,3,4,5,6,q+2,q+5}, consisting of nine distinct starts.
The selected pair 08 is one actual adjacent block; the receiving signature
is uniquely T10, so exactly the two originally qualified directions from
the displayed family contribute selected increments. Both have positive
pool loss, d=4,a=2 and complete degree 12q-14. Therefore

`Delta=4/(12q-14)=2/(6q-7)>0`,
`S0=9/(q+6)`,
`S0-Delta=(52q-75)/[(q+6)(6q-7)]>0`.

At q=4 the start q+2 coincides with 6; there are eight unavailable starts,
so S0=4/5 instead, consistent with the independently checked finite target.
All unchanged inverse directions and the complete nonnegative SK,SW terms
remain in the actual baseline. This is an analytic unbounded positive
repair-column result, not a finite example extrapolated without proof.

The implementer's proposed representation
`(M : Set (Edge V)).Pairwise Disjoint`, and separately the same condition
for N, expresses exactly the approved finite-matching disjointness. This
API spelling changes no mathematical assumption or conclusion. It is not
yet an implementation/compilation verdict by this reviewer.

The initial common-review body is preserved exactly at pre-append SHA256
`1305634b6d98a980c59b20fa8ee0546c999b9745e2a25401bb74fd745ccc9fec`.


## 8. Actual Lean source semantic review

I hash-checked before reading the complete delivered source
`Narayanan47MatchingExclusivity.lean`, SHA256
`968f19c61369cb4539f9f0f5b887f7c2c26aa22f1ae8ef9bde7df87e7a9b0752`.
**Semantic PASS:** its definitions and uniqueness conclusions agree with
the independently approved public specification in §6.

The four roots, retained pairs and borrowed pairs match the actual graph
types exactly. M and N have separate pairwise-disjoint endpoint-set
premises; `Disjoint Q (M.biUnion id)` states the actual root/matching
separation. Active includes both retained and borrowed pairs. Its proof
may use only the retained-pair obstruction because that stronger argument
already gives uniqueness. Repair explicitly means a necessary retained
pair signature at the same target vertex, not a sufficient graph inverse
test or assumed private capacity.

I traced the proofs: shared endpoints in distinct matching edges would
contradict pairwise disjointness; core-label injectivity makes the four
retained pairs distinct. Repair uniqueness first equates the roots and
then the mates, forces the retained pairs equal, and concludes type equality.
Active uniqueness first rules out unequal roots using the other root's
membership in a matched retained pair, then applies the same-root result.
For the complete old-row application Q may be the union of all old odd
vertices. No identical-operated-cycle assumption is needed for this proof.

No graph/selector/I-degree/K/W/common-column theorem is encoded or claimed
by these definitions. The source has no sorry, admit or custom-axiom
declaration. This step is a source/semantics review, not a compiler or
axiom execution performed by this reviewer. Actual compilation and public
signature checks must be supported by their retained execution evidence.

The report before this append remains byte-preserved at SHA256
`a65be0c872da83e1fe4c11fadac127854dcec4f62712e7d04bcf0da396ff188a`.


## 9. Final integrated manuscript binding and execution-scope review

I hash-checked before reading ALL fifteen sections of the actual repository
manuscript `research/NARAYANAN_01_ROUND47.md`, SHA256
`63f95b6e55218dcd65974250d2801bd2302ef24c6a4aaa28d7d64702116bdd3b`,
and checked the same hash again before appending this binding.

**Final mathematical integration PASS.** The exact geometry and original
selector/full-cover domain remain the reviewed first-checkpoint result.
The actual checkpoint commit b372de34242cca6473cc848df4ff5b651aa8f1c3 and its
retained readback record bind the earlier approved manuscript and review.
The integrated C7 argument handles both exceptional extra pairs 79 and
6-10 using the CURRENT complete K/W ledger. The four C5 types retain their
actual-row and actual-column exclusions, legal fixed exits, one-loss
conservation, and same-circle missing-slot payment. No hypothesis from
the reviewed drafts or approved positive-column supplement was dropped.

The resulting theorem remains the specified auxiliary union on EXACTLY
the +5-8,+7-9,+6-10 carrier, all even q>=2 and all actual residual covers,
with ALL original-K-qualified R21 and ALL original R25 rows. Original-K<1
rows, other negative sources and arbitrary F are not silently admitted.
The separate necessity family, real failure of the old fixed borrow, and
exact positive repair-column family retain their distinct conclusions and
correct q bounds. Section 15 identifies what a further structural extension
would need to prove; it claims neither a new graph construction nor an
actual deficient full-I cut. The main conjecture remains explicitly open.

Section 14 accurately states the actual R44, R45 and R46 hypotheses and the
new matching-only formalization already inspected in §8. The three public
new declarations have the stated matching premises; Active retains both
matching pairs, Repair is only a necessary signature at one actual root,
and Q may be the whole old odd-vertex union. It does not inflate those
results into a formalized selector, legal-I, K/W or common-column theorem.

For execution-claim checking ONLY, after my independent analytic proofs
and hand arithmetic above, I read the retained direct q=4 execution JSON
and stdout. Source be127ba0fbeb9aba70efef84ba096a3a3b1f56e258c91bede9ef65d38bfaa1be
recorded exit0 and the same H=32/255, S0=4/5, SK=0, SW=19/255, Delta=2/17,
final load 62/255 and slack 193/255. The direct output records twenty formal
slots, four actual qualified directions and two changed directions. These
observations support Section 13's reporting of the ONE named finite control;
they are not this reviewer's execution or the proof of the all-q result.

I also inspected the implementer's retained execution metadata, including
the initial API and package-root failures and subsequent successful frozen
source compile/object/import checks. Root's local validation record names
all five explicit build targets and eleven real commands, each exit0. Its
four gate stdout files account for 23+1+1+3=28 exact declarations; the new
actual Active/Repair definitions, theorem types and axiom stdout agree with
the source already reviewed. Current source hashes match the retained
records, including unchanged Main and original/R44/R45/R46 modules.

The fresh verifier's separate raw Lean execution record additionally shows
a successful new-source compilation and independently stated public-type/
axiom wrapper under Lean 4.36.0. It honestly retains an initial PATH probe
exit 127 before the explicit-toolchain successful commands. These records
only corroborate the stated local execution boundary; no compiler or
numerical diagnostic was rerun by this reviewer. The new workflow is
restricted to the research branch, explicitly builds the new target and
prints/checks actual predicates, types, hashes and axioms. Local successes
are not reported here as remote CI; the final remote state must be given
by the evidence index and actual run/job/step/log records at the tested SHA.

No additional mathematical or wording correction is recommended for this
reviewed integrated hash. No repository file or frozen evidence was edited
by this reviewer. The previous common-review body remains byte-preserved
at SHA256 bf72c511df021c4f5d5ade816e05ba43b36c9fcd800c42067229c4470239f350.
