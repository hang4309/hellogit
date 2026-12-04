# R51 complete long-cover extension: bound independent review

## Verdict and exact revision

**APPROVED for the auxiliary source union stated in sections 8--13.**
No P0 or P1 mathematical defect was found. One P2 parameter-domain
clarification is recommended in section 12: explicitly declare
`t_max` to be an integer with `t_max>=1`, since it bounds the number of
circles and occurs in a denominator. Its intended positive domain is already
implicit in the description of covers with between one and t_max circles.

The entire reviewed research manuscript was hash-verified before reading
and frozen as `ROUND51_extension_reviewed.md`, SHA256
`81c02e465002c377d00c6c35bb469e436400976a00b742d9db83dac2fe214c3d`.
This verdict binds that snapshot. The prior local checkpoint, the executed
N=60 diagnostic and the public Lean contract approvals remain separately
bound. No new R51 implementation was read by this reviewer.

The approval is not a claim to cover all short-circle R25 sources, arbitrary
graphs, every negative source layer, or the permanent conjecture. The text
keeps those boundaries explicit. Remote publication claims in the manuscript
belong to the root agent's publication/readback receipts; this review does
not assert an additional independent remote publication check.

## 1. The complete new-source domain and allocation

The statement includes every original R25 direction with one to five actual
residual even circles, each of length at least 128, for every odd q>=1 on
the exact current graph. Unequal circle lengths, arbitrary actual tours,
all directions, and any partition of residual vertices are retained. The
proof never replaces this domain by a five-equal-circles witness.

The satellite bridge argument forces four complete satellite C5s. All main
induced long odd supports lie in the twelve core vertices, since an ordinary
vertex would create a chord. The number of such core supports is both
positive odd and at most two, so it is exactly one. The original selector
therefore picks this core support. This is sufficient source classification;
no exhaustive new-support list is needed or tacitly imported from R50.

For each actual group, the stated R50 allocation on an original support has
unit source rows and physical h<=1. The uniform allocation on any other
support gives each direction total one and aggregate h=2/|U|<=2/5. R36's
full-matching reconstruction prevents multiple groups from claiming the same
physical column. The more general allowance of any unit-row allocation with
h<=1 is thus also sound.

## 2. Every affected old row is accounted once

An old inverse into any selected pool has exactly five old odd cycles:
the four retained satellites and one main Q. Its matching lies in the main
graph and contains at least four core endpoints from the new source's
deletion matching. The extra pair is an actual block on one of the pool's
even circles. Hence m>=3 and Q contains at most eight core vertices.

Every satellite has at most one matching-cross F edge. This gives actual
I degree zero, independently of its K estimate. The stated bound
r_sat>=10m-1 gives m-r_sat/5<=-m+1/5<0, so its positive-part K term is also
zero. There is one common Q-channel coefficient across the whole actual loss
of the old row; no extra odd-channel mass is discarded.

All selected pool roots lie in those at most eight core vertices. At most
4m outputs occur per root, so the union of active pool edges has size at most
32m. The loss sum uses every physical edge once. Uniformly restoring that one
loss at ordinary triple positions does not create separate accounts by
support, root type or origin pool.

The cyclic union bound gives at least |Q|-24>=lambda-25 good roots. At each,
all m pairs, both cross patterns and both output directions are genuinely
legal and have distinct target identities. Ordinary-root degree at least
2m-2>=4 excludes every induced R25 pool. Thus the exact exit count is 4mg,
the full old row remains one, and every selected edge receives at most
[8/(lambda-25)] times its own old normalized coefficient.

## 3. Every receiving inverse, including unchanged ones

Rerouting on the same Q preserves the complete even-length profile, including
the number of circles. Thus every receiving column has at most five actual
circles, each of length at least lambda. Its retained odd cycles are still
exactly the satellites, and its matching lies in the main graph with at least
two pairs.

For any actual old inverse of this column, the Q and matching core subsets
are disjoint and have total size at most twelve. All ordinary-main cross
pairs are F-edges. Therefore r_Q<=36. The argument correctly does not assert
that every receiving inverse retains four core matching vertices; that
stronger fact was used only to count roots of the affected rows.

All receiving inverses satisfy their ORIGINAL gate bound

    K >= (6 lambda-78)/(5 lambda) = kappa(lambda)>1,

with W>=K and the full normalization A=Phi(E_target). Raw inverse weights
sum to at most one when restricted to actual directions. Hence H<=1/kappa.
Summing the pointwise increment bounds over the whole actual inverse set
gives Delta<=alpha H, including all unchanged directions with increment zero.
No common-W or equal-circle-weight premise appears in this step.

At these particular ordinary-root columns every formal adjacent-block
inverse is legal: the root is ordinary and both remaining path endpoints
lie in the main graph. All these inverses satisfy the original gate above.
Therefore the stronger stated conclusion S0=SK=0 is valid, and the complete
remaining budget is exactly SW=1-H. This is an actual use of normalized
column slack, with no second W-1 account.

The scalar identity and positivity in section 11 are correct. At lambda=128
they give kappa=69/64, alpha=8/103, final load at most 2368/2369 and residual
at least 1/2369. All active pools are disjoint from receiving columns and
are covered by the exact proportional-withdrawal identity. Every included
new row has mass one; every old row remains a nonnegative unit row. Thus the
announced complete auxiliary table and the corresponding R36 cuts follow.

## 4. Other traffic and nonvacuity checks

The section 11 exclusion of the recorded R22 triangle-split layer was
directly checked against `research/NARAYANAN_01_ROUND22.md`: that result
explicitly assumes E empty and has no long even target cycle. Its extension
to E nonempty is explicitly listed as unproved there. The present changed
targets all have at least one long even circle. The singleton-path versus
extended-path distinction agrees with R23/R24, and the retained-four-odd
signature excludes the recorded one-odd/modern layers. Future additional
same-spectrum traffic would require a fresh joint ledger, as the manuscript
correctly states.

The claimed new support (x,5,7,9,10) is an induced C5: its five displayed
edges exist, and none of x7,x9,59,5-10,7-10 exists. Its complementary core
set has seven vertices. With q=5N-7 and four pure C_Ns retained, exactly N-7
ordinary vertices remain; together with those seven core vertices they form
one actual C_N by separating successive core vertices with ordinary vertices.
For even N>=128 there are more than enough ordinary vertices, and every
needed cross edge exists. This supplies a complete selected R25 source with
five actual circles of length N, so new-support coverage is nonempty.

The old coupled witness with even N>=128 likewise lies in the new domain.
The manuscript correctly states that its N=60 diagnostic is below the new
threshold and does not numerically verify the long-cover theorem.

## 5. Section 12: general finite-core sufficient condition

For a core of integer size c>=5 put b=c-4 and d=floor(c^2/4). Select exactly
the stated R25 groups: one induced core support of length at least five,
the four single-bridge satellites, and a nonempty residual even cover with
at most t_max circles, each length at least lambda. This explicit one-core
support condition is essential for a general larger core and is present.

The proof generalizes without losing a matching or channel contribution:

- Every affected old matching contains at least four core vertices, so Q
  has at most b core positions. The pool bound is 4mb and the good-root
  bound is |Q|-3b>=lambda-1-3b>0.
- All matching and Q vertices of a receiving inverse are in the main graph.
  Their disjoint core parts give r<=d. This includes every unchanged inverse.
- Each satellite has at most one matching-cross F edge, hence zero actual
  I degree and zero positive-part K contribution. The main Q term is complete.
- With m>=3, ell>=lambda-1 and
  A<=t_max lambda/[2(lambda-1)], original K and complete W are at least
  `kappa=2[3(lambda-1)-d]/(t_max lambda)`.
- The extra load on each actual edge is at most
  `a=b/[lambda-1-3b]` times its original normalized weight. The assumption
  kappa>=1+a proves H+Delta<=(1+a)/kappa<=1 jointly over the complete column.

The other two inequalities in (51.12) make both denominator comparisons
legitimate and the numerator positive. Because c>=5 gives b>=1, the final
inequality also forces kappa>1, so no receiving inverse is admitted on W
alone. The proof requires unit new rows in addition to h<=1; the preceding
allocation convention and the phrase "same ... policy" supply that intended
condition. It would be helpful, but is not a mathematical change, to repeat
"each new source direction has row sum one" in the general statement.

For c=12,t_max=5,lambda=128, these definitions give b=8,d=36,
lambda-1-3b=103 and kappa=69/64, exactly matching the special theorem.
The sufficient condition is not satisfiable for t_max>=6 under the coarse
m>=3 bound: kappa<6/t_max<=1 whereas its required right side exceeds one.
That is a limitation of this sufficient criterion, not a contradiction or
a claim of an actual Hall obstruction.

Recommended P2 clarity edits are therefore limited to making t_max a positive
integer and restating the unit-new-row convention in section 12. No graph
legality, hidden matching-size, multi-channel or column-collision repair is
needed for the proposed theorem.

## 6. Review and formalization boundaries

The changes to local sections 1--7 were checked against the previously
approved snapshot. The added complete-C_shift collision classification is
valid, and the R50 theorem naming correction resolves the earlier P2 item.
The phrase "exactly four retained odd cycles" would make the intended
local source tuple more explicit, but later statements already identify
those four retained odd cycles as the satellites.

The seven approved Lean contracts cover finite counts and real inequalities.
Actual graph structure, full profile preservation, all inverse identities,
new-row allocation, nonvacuity and section 12's general graph embedding remain
analytical. This mathematical verdict does not claim that a compiled file
automatically proves the whole graph theorem. The original permanent
inequality remains open.
