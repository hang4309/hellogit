# ROUND43 author note: exact two-support theta signatures

Date: 2026-12-04 (UTC+8). Author/coauthor derivation, not fresh verification.
Read baseline: fa73944d2d500d151fa66d23f19114366a836f60.
Original definitions read in ROUND21/25, ROUND36 §5 and ROUND42 §§1–7,10.
No git/network/protected-file mutation and no Lean/Lake/CI execution.

## 1. The actual carrier and all original R25 sources

Write A=(a0,a1,a2,a3,a4), B={b1,b2}, C={c1,c2}, and
T=A union B union C. The theta edges are exactly the common path A,
a4-b1-b2-a0 and a4-c1-c2-a0. Define

    U_b=(a0,a1,a2,a3,a4,b1,b2),
    U_c=(a0,a1,a2,a3,a4,c1,c2).

Join a clique O of even order q>=2 completely to T. Attach four disjoint
C5 satellites, each by exactly one bridge to a0, and add no other satellite
edges. Put T before all satellite vertices in the fixed vertex order.
The graph is connected and has n=q+29 vertices.

Every ordinary vertex is universal in the core T union O, so an induced
cycle of length at least four in the core contains no ordinary vertex.
A simple theta cycle uses two of the three internally disjoint a0-a4
paths. Their lengths are4,3,3: the only core cycles are U_b,U_c and the
even C6 on B union C union {a0,a4}. All three are induced. Bridges belong
to no cycle. Thus the only induced odd supports of length at least five
are U_b,U_c and the four C5 satellites.

The two C7 supports overlap in A, so an original R25 source uses exactly
one of them and all four satellites. If U_b is used, its leftover core
is O union C, which induces K_(q+2); similarly U_c leaves O union B.
Consequently BOTH supports occur, with EVERY actual even cycle cover of
that leftover complete graph whose cycle lengths are at least four.
All tours, all retained satellite directions, and the two selected-C7
directions remain actual data. No claim is restricted to a Hamilton cover.
The original lexicographically least odd-support selector picks that C7,
because it precedes all satellite supports. The other C7 is not a second
odd cycle of the same source object; it is not contained in its disjoint
odd family.

## 2. Satellite qualification and actual degree

Every old R21 inverse of an R25 pool has four matching pairs. Its retained
odd cycles are exactly the four satellites and its operated old cycle C_s.
The eight matching endpoints lie in T union O. A satellite has at most
one F edge to these endpoints, so

    r_sat >= 5*8-1 =39 >5*4,

and its original positive K term is zero. Its actual I degree is also
zero: every I connection requires two different old-circle endpoints
to meet a borrowed pair, whereas at most one satellite/core edge exists.
The bridge is not silently omitted; the two statements remain valid if
a0 is one of the matching endpoints.

Hence every pool-incident old row has the complete original gate

    K(s)=(4-r(C_s)/L)_+/Phi,

where L=|C_s| and Phi is the full target even-skeleton normalization.
Its complete W still requires ALL operations in C_s. Zero satellite K
alone would not establish zero degree; both have been separately proved.

## 3. The fourteen D signatures

Let D_b(v) be the three consecutive pairs on U_b-v; define D_c(v) alike.
The following table records actual unordered matching edges. It is a
fixed symbolic table, not graph-order enumeration.

| Root | D_b(root) | D_c(root) |
| --- | --- | --- |
| a0 | {a1a2,a3a4,b1b2} | {a1a2,a3a4,c1c2} |
| a1 | {a2a3,a4b1,b2a0} | {a2a3,a4c1,c2a0} |
| a2 | {a3a4,b1b2,a0a1} | {a3a4,c1c2,a0a1} |
| a3 | {a4b1,b2a0,a1a2} | {a4c1,c2a0,a1a2} |
| a4 | {b1b2,a0a1,a2a3} | {c1c2,a0a1,a2a3} |
| b1 | {b2a0,a1a2,a3a4} | not in U_c |
| b2 | {a0a1,a2a3,a4b1} | not in U_c |
| c1 | not in U_b | {c2a0,a1a2,a3a4} |
| c2 | not in U_b | {a0a1,a2a3,a4c1} |

A pool signature of an ACTUAL old row (C_s,E,M; four fixed satellites)
is (sigma,v) such that v is in C_s, D_sigma(v) is contained in M, and
the actual operation releases v and borrows p=M minus D_sigma(v).
The root-outside-M condition is essential. Matching containment alone
does not define an actual pool ancestor.

## 4. Exact intersection theorem for one actual old row

For a fixed support there is at most one signature: two different proposed
roots would each belong to the other's D and hence M, contradicting their
membership in C_s.

Suppose one actual old row has signatures (b,v) and (c,w). If v differs
from w and v lies in U_c, then v lies in D_c(w) and hence M, impossible.
Similarly w cannot lie in U_b. Thus different roots would have to lie in
B and C respectively. But the union of the two D endpoint sets would
then be T minus {v,w}, of odd size7. A compatible union of matching edges
has an even number of endpoints. This rules out different roots without
assuming a table entry or an original K value.

Therefore v=w lies in A. The union of D endpoint sets is T minus {v},
of size8, so M is exactly their four-edge union. The vertices in B must
be paired together, and likewise C: a B vertex has no C-support identity
to accommodate pairing it to A. The four vertices A minus {v} must be
paired internally along the path A. This is possible precisely when
v is a0,a2 or a4: both components after deleting v then have even order.

**Exact conclusion:** double-signature rows occur only at

    v in {a0,a2,a4},
    M = two common A-path pairs plus {b1b2,c1c2},
    C_s = v plus ordinary vertices only.

Conversely every such actual row has both signatures. Its old circle
neighbors of v are ordinary. The leftover graph for each selected support
is a clique, so borrowing the appropriate other-branch pair gives both
patterns and both new directions.

Each single-signature actual row has exactly FOUR pool outputs; each
double-signature actual row has exactly EIGHT. In the single-signature
case, the same four-output conclusion holds even when C_s includes
alternative-branch vertices: its two old neighbors of v and all endpoints
of p lie in the leftover clique O union the alternative pair.

The eight dual outputs are eight different actual columns, four with
matching D_b(v) and four with matching D_c(v). Neither the pool demand
nor the old row is duplicated. Reversing the OLD cycle supplies a second
actual source row, with the same set of outputs but its own single row
mass. The two NEW even-circle directions are separate actual columns.

The syntactic D union table has four extra pairs besides the three valid
ones: (a0,c1),(a4,c2),(b1,a0),(b2,a4). In each extra case one proposed
root is inside the other D, so the putative root lies in M. They must
not be promoted to actual double-signature sources.

## 5. Exact dual-row K and complete W

For a dual row, all old-cycle vertices except v are ordinary, and all
matching endpoints are T minus {v}. Put d=deg_T(v): d=3 at a0,a4 and
d=2 at a2. Then r(C_s)=8-d. There are L-2 old roots whose two cyclic
neighbors are ordinary, each with16 actual outputs. The two cyclic
neighbors of v each have2d outputs. This includes old L=3.

    D(s)=16(L-2)+4d,
    K(s)=W_s=(4-(8-d)/L)/Phi.

The satellites contribute zero operation degree. These are complete
row values, not an operated-only estimate. Original qualification still
requires K>=1; the signature theorem itself does not grant qualification.

## 6. All pools are disjoint actual column sets

A current R25 target identifies its selected support as its singleton
root plus all six matching endpoints. This set is U_b or U_c and cannot
be both. Its actual even cover and retained satellite directions recover
the rest of the group. Thus different support groups do not share an
actual pool column. They can share old rows and outside repair columns.

For ANY I operation on an actual old row, releasing z and borrowing q
lands in a pool exactly when M minus {q}=D_sigma(z) for one of its actual
signatures. For a single-signature row, its one conflict pair is the only
pool-producing pair. For a dual row, the two branch pairs are exactly
the pool-producing pairs. The two common-path pairs land outside BOTH
support pools. This uses the actual alternating matching, not just an
induced support test.

## 7. The dual boundary has eight legal outside exits

In a dual row, release v and borrow either common-path matching pair.
Its old neighbors are ordinary, giving four outputs per pair, eight
distinct exits altogether. Their matching retains BOTH branch pairs,
so no output is any R25 pool.

At any one such target, the matching N has B,C and one common A pair.
Any pool-incident inverse must add a pure A edge to complete a D. A D
for a branch root, or for a1/a3, has at most one edge already in N and
cannot be completed by one borrowed pair. For the remaining signatures,
the new borrowed pair must be the missing common A pair. Its two T
vertices are in one actual created circle; every other retained circle
is ordinary. Thus only that one actual adjacent block can restore a
pool-incident source, yielding exactly the two old directions when the
original K gate holds. No distinct single-signature source can enter
such a column as a pool-incident inverse.

Each chosen common pair has at least one endpoint nonadjacent to v.
At a2 both pairs are type1; there is NO type0 common pair there. A single
zero forbids the two distinct block starts j+1,j-2 in every even output
length>=4, providing at least four absent actual direction slots.

If h=2/7 and actual pool overloads are withdrawn proportionally with
lambda<=h, the one-row combined dual loss is at most8h beta/W_s.
Splitting it among the eight exits gives per-edge increment<=h beta.
The shared-column increase from both actual directions is<=2h w,
strictly below4w structural slack. This is a complete certificate for
the dual boundary, without assuming four pool edges or double-spending
one row. It is a component of, not a substitute for, an all-row flow.

## 8. Weak theta chains and selected versus formal inverse counts

A real boundary exists beyond the dual rows. Take selected U_b and
old cyclic segment a0-c2-c1-ordinary. Both alternative vertices lie in
C_s, so its conflict pair p is ordinary. Keeping a0 and borrowing any
D_b(a0) pair is impossible: its old neighbor c2 has no D_b(a0) neighbor.
Releasing c2 also gives no D-borrow operation: c1 can meet only a4, whose
partner a3 is not adjacent to a0. Releasing c1 gives none because its
neighbor c2 has no D neighbor. The a4-c1-c2 case is symmetric.

Nevertheless releasing the leaf c1 and borrowing the ordinary conflict
pair p gives four legal outside exits. The new target has root c1,
matching N=D_b(a0), and created order

    ... a0-c2-p1-p2-o ... .

There can be many FORMAL usable/qualified OO inverse blocks at this
column; their full old flow belongs in H_t. However, to be increased
by THIS specified chain recipe, an inverse must restore the actual
cyclic chain a0-c2-c1. Its borrowed block must be precisely the two
vertices immediately after c2 away from a0. That is one actual block,
and thus at most two actual old directions.

The actual a0-c2 block can simultaneously restore a different source
with only theta vertex c1 in its old circle, matching
D_b(a0) plus {a0c2}, and U_c signature at c1. Its two old directions
can use the same target through a same-root repair. This is a genuine
cross-support shared column, with four potential marked directions
from these two recipes. The zero at a0 gives four absent direction
slots. All other formal ancestors retain their old baseline.

The distinction is essential: a bound on selected repair directions
does not assert that only those directions are structurally reversible
or originally qualified. It is not permissible to delete the other
Q_R ancestors from the current column.

## 9. Three structural cases supporting the joint flow

The following combinatorial classification was checked jointly with the
common-flow author. It concerns the ACTUAL old cyclic order.

A. If both old neighbors of a pool root v are ordinary, keep v. For a
single-signature row use a type0 D pair; for a dual row use both common
pairs as above. There are respectively four or eight exits.

B. Otherwise v has an alternative-branch neighbor x. If the other old
neighbor of x is ordinary, release x and use the two D pairs containing
v's selected-C7 neighbors, one legal pattern and two directions per pair.
There are four exits, also for an old triangle. Its created C4 then has
two zero theta positions.

C. If x's other old neighbor is the other alternative vertex y, the
actual theta chain is v-x-y. Release y and borrow the ordinary conflict
pair. There are four exits as in §8. An old triangle is impossible in
this case because v and y are nonadjacent; old L>=5.

These cases are exhaustive: a pool-incident old circle has theta vertices
only among v and the two alternative vertices, and v is adjacent to at
most one of those alternatives. Every repair target is outside both pools.

For an ACTUAL target rooted at a branch vertex z, recipe A has at most
two marked directions: only the support containing z can be its original
support, and the missing D pair is uniquely fixed by the target matching.
Recipe B also has at most two: the original support is the other C7 and
its root v is forced to be z's unique neighbor in that C7; the missing
D pair is fixed. Recipe C has at most two: v is the opposite endpoint
and the borrowed OO block is fixed by the chain-restoration rule above.
These are global bounds across all origin groups, not counts per group.
Thus any one actual R has at most six marked old directions. A target
rooted in A can only receive recipe A and has at most four directions
over the two supports. Every used actual R contains a root-word zero
from its construction, hence at least four missing directions in that R.

These counts provide a simple shared cap4w>6h w at h=2/7 after each
row's combined loss is divided among its four/eight legal exits. Complete
K/W, all other channel baselines and the final simultaneous conservation
table remain part of the common-flow manuscript. This note supplies the
matching and cyclic-arc justification; it does not replace those checks.

## 10. Actual fixed control and its scope

SIGNATURES_check.py is an AUTHOR transcription using only the standard
library. It checks the14 fixed signatures, the seven syntactic compatible
pairs and the three actual root-outside-matching pairs. It also constructs
one q=4,n=33 actual carrier, with ordinary vertices9,10,11,12 and labels
a0..a4=0..4,b1,b2=5,6,c1,c2=7,8.

The named weak chain is

    C=(0,8,7,9,10), M={12,34,56,(11,12)}, E empty,

where12,34,56 in the matching mean the theta edges(1,2),(3,4),(5,6).
Its full channel data are r=(15,40,40,40,40), D=(26,0,0,0,0),
originalK=5/3 and completeW=13/6. The ordinary-root degrees are included;
the checker does not replace W by K. Root7 borrowing(11,12) reaches

    t: root7, N={(1,2),(3,4),(5,6)}, R=(0,8,11,12,9,10).

The same actual target has the different old source

    C'=(7,11,12,9,10), M'=N union {(0,8)},

with U_c signature at7, r6,D56, originalK=completeW=14/3. Both old
orientations remain distinct, and both target membership checks succeed.
The root word is(0,1,1,1,1,1), with two invalid borrowed blocks.

This control proves neither positive overload nor a shortage of direct
group capacity. It is a named actual-qualification/shared-column control.
An unbounded forced-competition witness requires its own full ledger.
The one real recorded script execution returned exit0 and empty stderr;
command, timestamps, hashes and raw output are in SIGNATURES_execution.json
and SIGNATURES_stdout/stderr.txt. Finite checks are not the analytic proof.

The author's first concern was that N=D_b(a0) permits many inverse OO
blocks. That observation remains correct for the FORMAL/current baseline
set but does not defeat the fixed chain recipe: only the unique actual
chain-restoring OO block is increased. No failed private cap is claimed
to be an unrestricted I Hall obstruction or a main-conjecture counterexample.
