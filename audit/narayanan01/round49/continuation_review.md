# ROUND49 independent continuation review

Reviewer: `/root/audit_issues`, independent REVIEWER seat.
Date: 2026-12-04 (UTC+8). Repository read-only; no proof repair or new
Lean implementation authored here.

## Inputs and current review scope

Both inputs were hash-checked before their complete contents were read:

| Input | SHA256 |
| --- | --- |
| `r49_slot_union_spec.md` | `a72b06172bb62d487d2d32d476d7ea5b36e07a41c6f2b7a46f181f7de4d56ece` |
| `r49_double_positive.md` | `9025c8671905c4c9c21590d8d19103b23cec854104e438142a8d228c33c734c4` |

**APPROVED:** the exact new public finite-slot Lean specification.
**PASS, analytically:** the five-circle double-block positive witness,
including its strengthened entire even N>=44 range.
These verdicts do not yet bind a full R49 common-table manuscript or a
new implementation. The strict geometry/eight-type checkpoint was separately
reviewed in `r49_checkpoint_review.md`, SHA256
`cf9a6e5753c6c7e8c81e20fa72686aa3c8d863ab64a3fa47a4fa67db6d8b1f9f`.

## 1. General slot-UNION sufficient condition

The analytical statement indexes selected blocks once by actual adjacent
blocks of ONE actual receiving circle. Its mass x_b includes every selected
old direction for that block. Thus the pointwise cap c_b*w_R is explicitly
required to come from the combined actual row restorations and whole W,
not from an independent account per type label.

Blocks form an actual finite partition into clusters. For each cluster,
the witness set is the UNION of its blocks' actual unavailable direction
slots. Within-cluster overlaps are permitted; different cluster unions
must be disjoint. The explicit condition sum c_b<=card(Z_C), combined
with nonnegative w_R and x_b<=c_b*w_R, bounds that cluster's increase by
card(Z_C)*w_R. Summing over the actual block partition and disjoint cluster
slot unions proves the stated total bound. Empty clusters or empty slot
unions cause no division issue: the nonnegative mass is then zero under
the local condition. The construction of an equal slot accounting is not
claimed to produce new legal graph edges.

Merging intersecting cluster unions gives disjoint unions on a finite set,
but the text correctly refuses to infer the local cap condition merely
from merging. Different actual circles have separate identities and their
own weights. Their already-proved bounds may then be summed once. The
whole current normalized ledger applies at receivers with ZERO new direct
traffic, including inactive pools. Active pools and each old direction's
combined restoration remain explicit separate obligations. No theorem
about arbitrary actual graphs satisfying these conditions is assumed.

## 2. Shared-zero specialization and precise four-theorem contract

For a zero at z, the finite set
Z(z)={z+1,z-2} x Fin2 consists of actual unavailable direction slots.
The subset implication is valid without n>=4, under NeZero n. For n>=4
the two starts are distinct, yielding card(Z(z))=4. Both incident selected
blocks start at z-1 or z; their actual direction-slot set has cardinality
at most four. Nonnegative pointwise increments bounded by w then give the
sum bound by card(Z(z))*w and by the entire unavailable-direction reserve.
This uses the real finite set, not a multiset or support-labelled copies.

All FOUR requested public theorem interfaces are mathematically correct:
zero_witness_subset, zero_witness_card, two_blocks_shared_zero_budget,
and cluster_union_budget. The first two retain their exact different
length requirements. The third derives its at-most-four count from the
two incident starts and Fin2, instead of assuming the cardinality or the
desired sum bound. It need not assume graph usability or original K:
the graph application must embed the actual selected inverse directions
into these slots and prove their pointwise bounds. This stronger finite-
word theorem is consistent with its actual-even-circle application.

The cluster theorem uses arbitrary vertex/block/cluster-slot types with
DecidableEq and only finite sets, not an unnecessary ambient Fintype.
Its two disjointness premises are correctly distinguished: actual block
sets form a partition, while CLUSTER SLOT UNIONS are disjoint. Individual
witnesses within a cluster need not be disjoint. Nonnegative caps/mass,
nonnegative w, witness containment and the explicit local sum-cap condition
are all present. No hidden finite graph capacity or private column premise
is inserted. Approval authorizes this exact specification for implementation;
it is not a compilation or graph-formalization verdict.

## 3. Exact unbounded WORD-level limitation

For n=6r, r>=1, take zeros in residue class 0 modulo 3. The endpoints
k-1,k+2 have the same residue. Thus unusable starts are exactly class 1,
with 2r starts and 4r direction slots. Incident starts at the zeros lie
in classes 0 and 2, giving 4r distinct structurally usable blocks and
8r possible directed claims at cap w_R. Consecutive zeros three positions
apart share their witness starts, so adding their separate four-slot
budgets would double count.

The stated factor-two excess of the proposed cap over this structural
reserve is therefore correct. The document explicitly confines it to a
cyclic-word sufficient-certificate limitation. It constructs no actual
R21/R25 graph traffic, excludes no SK/SW reserve, proves no deficient cut,
and does not rule out other root or borrowing choices.

## 4. Fully actual five-circle target and inverse identities

The positive witness's partition contains 2+4N+(N-8)=5N-6 ordinary
vertices. The mixed R contains exactly eight core vertices and N-8
ordinary vertices. Its only three-core consecutive block is 4-5-7;
all other core vertices 0,1,2,3,8 are separated by at least two ordinary
vertices. The final ordinary segment has N-18 vertices. This placement
is actual already for even N>=20 and certainly for the claimed N>=44.

The root-9 target with matching {6-10,{a,b}}, the mixed R, four pure
ordinary C_Ns and four satellites covers all q+31=5N+25 vertices once.
It is outside every original R25 pool: a reconstructed C5 would contain
an ordinary vertex adjacent to the other four vertices, while a C7 pool
has a different matching size.

The borrowed blocks 45 and 57 are actually usable at this SAME directed R,
with respective outside attachments z_last/7 and 4/z_0. The displayed
Q_U and Q_V are actual odd cycles of length N-1 and retain all four
ordinary C_Ns and all satellite directions. Their different matching
sets, together with the separate reversals, give four distinct old rows.
The target data agree completely, not merely by length spectrum.

## 5. Independent ORIGINAL K and literal COMPLETE W calculation

I independently checked all seven core matching-neighborhood rows in
each table. The U missing counts are 2,2,4,4,3,2,2; the V counts are
2,2,4,4,4,2,1. Both sum to r_Q=19. In particular 8 sees the new 68 edge
in each family. Ordinary Q vertices see all six matching endpoints.
Vertex 0 lies in Q in both families, so each satellite has r=30, zero
positive-part K contribution and separately zero actual I degree.

The four retained C_Ns are included in Phi and give
A=5N/[2(N-1)] and beta=1/(10N). Hence the COMPLETE ORIGINAL gate is
K=(6N-44)/(5N)>=1 exactly when N>=44. The proposed N>=62 range is
therefore valid, and the stronger range is justified, not extrapolated.
The improvement over the stated coarse bound is exactly 18/(5N).

Each old Q has a single TWO-core block, and every other pair of neighboring
core blocks has at least two ordinary vertices between them. Consequently
every release position has at most one core cyclic neighbor. If that
neighbor has missing count r_x, its literal count is 12-2r_x; otherwise
it is 12. Every core vertex neighbors exactly two release positions and
no position sees two such vertices. Therefore the literal equality is
D=12(N-1)-4*19=12N-88, rather than an assumed degree lower bound.
All satellite degrees are zero, so COMPLETE W=beta*D=K and
f=1/(12N-88). All actual attachment patterns and output directions, and
all even-skeleton contributions to A, are accounted for.

## 6. Actual pools, one loss per direction and exact positive increase

At U9 the weak neighbor 7 sees both ordinary endpoints of p and both
borrowed endpoints 4,5. At V9 the weak neighbor 4 sees both ordinary
endpoints of p and both borrowed endpoints 5,7. Thus all four old
directions have exactly d=a=4. I checked the displayed mixed output
cycles: with U or V, the four satellites and four ordinary C_Ns they
are complete original R25 sources with the actual core selector.
The retained vertex 0 in an even circle does not compete in that selector.

The actual repair outputs reconstruct the SAME target, including its
directed mixed tour and all retained data. Pool and repair sets are
disjoint. Under aggregate new pool mass h=1 all old pool load must be
withdrawn, and each of these qualified old pool edges has f>0. Reversal
also enters the same actual pool, so H_pool>=2f; no nonvacuity is assumed.

Each ACTUAL old direction loses 4f once and adds f to each of its four
legal selected exits. All other traffic remains in its unit row. At the
fixed receiving target there are two directions for each actual block,
giving the true simultaneous increase
Delta_(45,57)=4f=1/(3N-22)>0. The four baseline weights are already
included in H; they are not replaced by the increments. Other qualified
mixed or pure-circle inverse rows retain their complete normalized loads.

## 7. One shared resource, full zero UNION and strict remaining capacity

All five circles have length N, so w_R=1/(10N). Vertex 5 is at mixed
position 1 and is missed by root 9. It supplies the two unavailable
starts 2 and N-1, hence ONE four-direction resource 4w_R=2/(5N).
The two selected blocks start at 0 and 1. Their combined increase obeys

`4w_R-Delta=(N-44)/[5N(3N-22)]>=0`.

At N=44, K=W=1 and this LOCAL four-slot resource is saturated. For every
requested even N>=62 the inequality is strict. No second resource copy
is allocated to the other support.

The complete root-zero set is exactly {1,5,8,11,14,17}. Its unavailable
start UNION is {2,3,6,9,12,15,18,N-1}, eight distinct starts on the stated
range. Pure ordinary circles have no root zeros. Thus full S0=16w_R
=8/(5N), leaving twelve structural direction slots beyond the four used.
I checked the exact remaining expression

`S0-Delta=(19N-176)/[5N(3N-22)]>0`.

Adding the nonnegative COMPLETE SK and SW gives the stated strict actual
remaining capacity. The note never sets the other inverse loads to zero
or assigns them the four displayed sources' W. The complete all-type
assembly remains a separately stated obligation, as required.

The optional all-five-root nonvacuity application also holds for these
actual U/V pool covers: their four pure channels give r=2,D=12N-20,
K=W=(6N-10)/(5N), and H>=4N/(6N-10)>2/3 at each root. Their total
direct residual is <5/3<2. This is explicitly an application of the
existing induced-C5 calculation, not new support-classification coverage.

## Review and execution boundary

These are independent analytical and exact-interface reviews. No other
reviewer's verdict or finite control was used to obtain the calculations.
No graph enumeration, q/N sweep, compiler command or CI job was run here.
No new implementation had been supplied when this initial report body was
written. Full R49 common-table integration, exact new source semantics and
actual execution evidence require later accurately scoped hash bindings.
No repository file, old seal, protected branch, issue or PR was modified.

## 8. Full current common-table manuscript: independent analytical PASS

This is an appended continuation, not a revision of the initial review above.
The complete mathematical manuscript was hash-checked and reviewed at
`ae51b523471101ea60a0579c8732877528e60e6e9ebe01db2437a64aa6a9b46c`.
The subsequent section-12 spacing/internal-reference correction was read at
`fcfd1e22a5e9422042d528ebec404f5ac7f646dd3a6337453ecf366665f14d21`.
The verdict on the stated R49 all-even-q/all-actual-cover auxiliary table is
**PASS, analytically**, with the original main conjecture still open.

Section 9 starts from ONE fresh original-I baseline on the CURRENT graph:
every old row passes its original K gate and uses its COMPLETE W. The full
old H includes all qualifying inverse rows, every odd channel and every
actual retained even circle. No R48 modified table or discarded inactive-
pool traffic is substituted. The eight-type conflict proof excludes two
active C5 types in one actual old direction, including different odd
channels. All d active pool outputs are withdrawn once, and their total
d*beta/W is divided among the a actual fixed-borrow exits. The exits are
legal, disjoint from the loss set, and have zero new direct traffic; the
four genuine inactive-pool returns keep their entire old H.

The resulting per-direction increments are at most beta/W<=w_R for
U9,V9,T10, and at most 2*beta/W<=2w_R for the other five types. Section 6's
physical receiving classification therefore bounds the ENTIRE selected
increment at each C5-layer column by its structural S0. For U9/V9 this
means the two incident blocks, at most four actual old directions in
total, use ONE four-slot witness at vertex 5. It does not add two private
support reserves. Each other receiving column has one selected block.
The complete identity 1-H=S0+SK+SW pays these increments; active pools are
cleared for their aggregate new mass one. Rows stay nonnegative and have
mass one, so every individual legal edge also respects the ceiling one.

Section 10's C7 continuation is on the same current original-I baseline.
The incidence set J={56,78,9-10,58} is unchanged, but the U_D residual is
the full K4-minus-67, including its valid core C4 and all multi-circle
covers. The new single-root-2 borrow p=68 can coexist only with closure
9-10; its output matching {01,34,68} is outside all C7 pools. The existing
non-J core-borrow list is retained with its disjointness conditions.
Internal roots 1,2,3 cannot have weak cyclic neighbors: their two core
neighbors are already matched. Hence each actual single-signature pool/
exit set has 4/4 edges, and a double-closure old root-2 row has a combined
8/8 set. That row's loss across BOTH groups is restored ONCE. The formula
lambda_t=(H_t+h-1)_+/H_t, with its zero-load case and h=2/3, gives
0<=lambda_t<=h; each selected exit gains at most h*beta/W<=h*w_R.

At a fixed C7 receiving column the intrinsic matching classes are
disjoint: root-2 single-signature repairs retain BOTH common pairs 01,34,
whereas double-signature repairs retain exactly ONE. In the first class,
and for roots 1/3, ALL actually selected double-zero blocks on one physical
circle share the one injection j -> j+1 into unavailable starts. It is
not repeated separately for originating closures or matching signatures.
At most two old directions reconstruct each actual block. The second
root-2 class has the unique missing common-pair block, with one zero
providing four missing directions. These give respectively Delta<=h*S0
and the sharper Delta<=h*S0/2, while retaining every other qualified
inverse and its own complete W. Thus every C7 receiving column satisfies
Delta<=2*S0/3, with full SK and SW untouched.

The C5 and C7 modifications operate disjoint old matching layers m=3
and m=4; original I reduces m by one, so their actual target layers are
also disjoint. Other original R21 rows stay unchanged. The exhaustive
eight-support R25 classification therefore supplies all required new
sources in the stated carrier, for every even q>=2 and every actual
residual cover/tour/direction. This is a restricted-carrier auxiliary
table theorem, not a theorem for arbitrary F or the permanent conjecture.

Section 11 faithfully integrates the already approved union-slot
sufficient condition and its explicit local cap premise. The n=6r word
example remains a WORD-level limitation, not a qualified-graph cut.
Section 12 faithfully integrates the independently checked even-N>=44
positive family. Its stronger statement that the four displayed old
directions give the ENTIRE selected increment at that column is now
justified by the completed receiving classification: only U9/V9 can
retain 6-10 there, their blocks 45/57 each occur once in the mixed circle,
and neither occurs in a pure ordinary circle. All 600 other directions
in the later N=62 diagnostic are baseline traffic, not missing from H.

## 9. Exact frozen Lean implementation: semantic-contract PASS

Before reading the complete source, I directly checked its SHA256:

`Narayanan49MissingSlotUnion.lean`:
`9561fe1f886b3f5ca69e4e0c2c6137904386c588770c87ace95e8d77255aa07e`.

I also rechecked the approved specification hash a72b0617... above, read
the imported original R44 definitions and relevant modular lemmas, and
read the actual printed public types at SHA256
`fed01088954613ebf5470e2eecab277c4f08df9aa0471170f7b45ef99cbadcc1`.
The implementation contains exactly the two specified definitions and
FOUR public theorems. Their interfaces and source proofs receive **PASS**.

`zeroWitnessDirections` is the actual Finset product
{z+1,z-2} x Fin2, with no epsilon argument and an explicit NeZero n
binder. All three cyclic theorems also explicitly retain NeZero n.
`zero_witness_subset` has no unnecessary n>=4 premise: it uses the two
original R44 unavailable-start lemmas. `zero_witness_card` requires
4<=n and derives distinctness from R44 modular arithmetic. The shared-
zero budget theorem has all approved premises and all four conclusions.
Its cardinality bound is derived from containment in {z-1,z} x Fin2,
not assumed, and its sum bound follows from the actual pointwise caps
and the one witness-set cardinality. No graph or final-capacity premise
is hidden in that theorem.

`clusterSlots` is exactly the finite biUnion of a cluster's witnesses.
`cluster_union_budget` is universe-polymorphic in arbitrary B,C,S with
DecidableEq, without Fintype. It retains the separate hypotheses for
disjoint ACTUAL BLOCK sets and disjoint CLUSTER SLOT UNIONS, witness
containment, 0<=w, the explicit nonnegative-cap premise `_hcap`, the
full nonnegative-mass/pointwise-cap premise, and the per-cluster UNION-
cardinality bound. The proof uses sum_biUnion on the block partition and
card_biUnion only across distinct cluster unions. It never requires the
individual witnesses within a cluster to be disjoint. All three public
conclusions match the approved contract. The unused nonnegative-cap
premise is intentionally retained in the public type, not silently
elided. Source inspection found no axiom, sorry, altered conjecture,
or assumed final capacity conclusion.

This is my independent SOURCE/CONTRACT review, not my own compiler run.
I did not execute Lean, Lake, a graph control or CI during this review.
The actual implementation printout and root's actual axiom stdout were
read as separately produced evidence; all four displayed closures list
only propext, Classical.choice and Quot.sound. Independent fresh-object
compilation and branch CI remain separately attributable executions.

## 10. Final integrated scope binding and evidence boundaries

The final complete manuscript was hash-checked before the appended
sections 13--15 were read:

`research/NARAYANAN_01_ROUND49.md`:
`4f0cc68fa9538f86c1ec0d22ef02aebd97a66046e285595f0a7c8ad1c02c3e68`.

A direct read-only content comparison confirms its first-checkpoint
prefix agrees with commit a5d01f68aa7bfa0c139dcf97e8b62866c8e464b0,
apart from boundary whitespace. Its mathematical prefix through section
12, with its two terminal newlines, hashes exactly to the already
reviewed fcfd1e22... manuscript. Thus this final binding preserves the
approved geometry and full mathematical continuation rather than relying
only on a verbal assertion of unchanged text.

**Final integration verdict: PASS** for this exact hash and the stated
restricted mathematical/formalization scope. Section 13 clearly labels
the q=2 and N=62 results as named finite controls, not the all-q proof.
I read their archived freeze/manifest and A/B summaries: the script and
input hashes, freeze-before-start ordering, actual exit 0 and empty stderr,
308 residual records/9,856 directed sources, 620 slots/604 actual inverse
directions, four selected directions, the full H/S0/SK/SW ledger, and
the stated final load agree with the manuscript. These are checked
REPORT TRANSCRIPTIONS, not a control I reran or an independent enumeration
of the large operation files. Their finite values were not used to prove
the analytical common table or the unbounded family.

Section 14's four-theorem description agrees with the reviewed Lean
source. It keeps graph classification, actual I legality, original K,
complete W, selectors, the common table and the unbounded graph family
outside the claimed formalization. It distinguishes the R45 equal-card,
R46 factor-two and R48 generic-conflict contracts, and explicitly rejects
the old six-type receiving-uniqueness conclusion for U9/V9. Fresh Lean
and remote CI are referred to their own evidence entries, with no status
invented by this review.

I read the existing local-validation receipt and the separate gate49
correction receipt. The original gate49 failure is preserved; the later
successful parser run used the SAME actual compiler stdout and corrected
only recognition of a polymorphic theorem's .{universe...} suffix. This
is not a replacement of a failed Lean proof by a fabricated success.
No claim here treats those commands as executed by this reviewer.

Section 15 retains the concrete failed routes, the word/graph distinction,
and the first open coupled-row/slot obligation. It does not promote a
failed local cap or fixed borrowing choice into an unrestricted network
cut, nor a cut into a main-conjecture counterexample. The issue refresh
is accurately linked to the single compact report. No new blocker was
found. This appended review changed only this scratch report; no repo,
implementation, old evidence, issue, PR or branch was modified here.

## 11. Additional p=68 nonempty-family candidate: analytical PASS

After the preceding binding, root supplied a further plaintext candidate
for the new C7 borrow type; it was not yet in the bound manuscript.
For every even q>=2 it has empty old E, four satellites,
M={01,34,9-10,68}, and Q=(2,o1,5,7,o2,...,oq).
I independently checked this actual full cover and its original gate.
The main matching-neighborhood counts of 2,5,7 are 2,3,3, respectively,
so r_Q=6+5+5=16 and L=q+3. Each satellite has r=39 from its one bridge
to matched vertex 0, zero original positive-part K term, and separately
zero literal degree. Thus the ORIGINAL K=(8q-8)/(q+4)>=1 for every
stated even q, including K=4/3 at q=2.

At q=2 the release counts around (2,o1,5,7,o2) are exactly
16,2,6,6,2. In particular the final o2 has TWO core neighbors 7 and 2;
only matching pair 34 supplies one attachment pattern. Hence D=32 and
COMPLETE W=8/3. For even q>=4 the o2 and oq roles split: release counts
are 16 at root 2, 2 at o1, 6 each at 5,7,o2, 4 at oq, and 16 at each
of the other q-3 ordinary vertices. Thus D=16q-8 and COMPLETE
W=(8q-4)/(q+4)>K. These are literal all-release counts, not a borrowed
lower bound, and the satellite-zero calculation completes W.

Both cyclic neighbors of root 2 are ordinary, giving four genuine
p=68 pool outputs and four genuine borrow-9-10 repair exits. The pools
are complete original U_D R25 sources with the actual current residual
graph and selector. The repair matching {01,34,68} is outside all pools:
its reconstructed seven-set has the triangle 0-6-8 and cannot be an
induced C7; the C5 matching size differs. This proves originally qualified
nonempty traffic for the new type. It does NOT by itself prove positive
proportional withdrawal, because the aggregate pool H has not been
computed. No additional control or compiler execution was performed.

## 12. Final publication-candidate binding

I hash-checked the final publication candidate before reading its three
new passages:

`research/NARAYANAN_01_ROUND49.md` SHA256
`ed6cde6326f1137f431683dfa371d3de89a4c87903696d3d2ebbfaef8e0d47bc`.

**PASS for publication within the explicitly stated restricted scope.**
The introduction now distinguishes the earlier first-checkpoint sentences
from the completed continuation. Section 10 incorporates exactly the
qualified p=68 family independently verified in section 11 of this review,
including its separate q=2 literal count and the explicit absence of a
positive-withdrawal assertion. Section 14 adds actual execution boundaries.
Removing exactly these three inserted passages from the current bytes
recovers SHA256 4f0cc68fa9538f86c1ec0d22ef02aebd97a66046e285595f0a7c8ad1c02c3e68.
Thus the other mathematics, finite reported values and prior formalization
statements are unchanged from the preceding full integration review.

For the additional execution text I read the archived fresh source freeze
and build receipt: the copied R44 and R49 hashes match the reviewed sources,
the initial project-object directory is recorded empty, the repository's
project-object path is excluded, and R44/R49/independent-wrapper compiler
commands all have recorded exit 0 with empty stderr. I also read the actual
wrapper stdout: all four public closures AND four independent wrapper
closures list exactly propext, Classical.choice and Quot.sound. The local
seven-target build and seven compiler declaration checks were already read
in the original receipt; the failed initial parser gate and corrected
same-stdout result remain separately recorded, without changing Lean.

The portable reproduction receipt records exit 0, empty stderr, and 26
scientific-file comparisons all marked byte-identical, with the overall
summary compared separately after removing runtime only. This supports
the manuscript's precise replay statement; it is not a claim that runtime
logs or timestamps were identical. These are executions by the implementer,
root and fresh verifier whose retained evidence I read, not commands I
executed. This review asserts no remote-CI outcome beyond the manuscript's
separate evidence-index rule. No new mathematical or contract blocker was
found, and no repository file was edited by this reviewer.

### Final EOF-only binding

The publication file's final SHA256 is
`639fbdaf36085d93d8b1aef6d3ce469c25ba27f838f48a5c2aed087caccb4203`.
I directly verified that restoring exactly one terminal LF byte recovers
the reviewed ed6cde63... hash. This removes one blank line at EOF and
changes no text, formula, claim or scope. The preceding PASS therefore
binds this final 639fbdaf... manuscript. All earlier report bodies remain
intact as the truthful sequence of reviewed inputs.
