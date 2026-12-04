# Narayanan round 49: two actual borrowed blocks and one missing-slot budget

Date: 2026-12-04 (UTC+8). Research branch: `narayanan-01-20261201`.
Actual initial local/remote HEAD: `fbc369a525f854b531299f1a9b3e16c8eddd007a`.

For arbitrary n>=1 and simple undirected G, the fixed target remains
\[
\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G).
\]
H counts directed Hamilton vertex orderings, reversal separately, with no
last-to-first requirement. F is the complement. **The main conjecture is OPEN.**
The graph below adds ONLY 68 to R48; the old exact added-57 table is not
reproved. Original R21/R25/R36 and the actual local Lean contracts were reread.

This first strict checkpoint establishes exact geometry, actual eight-type
legality and inactive-pool returns, and the shared two-block capacity lemma.
It includes an originally qualified unbounded positive witness. Full current
C7/common-table assembly, a reusable union-slot criterion, the specified
five-circle witness and new formalization are the continuing obligations.
No new Lean or R49 CI execution is claimed at this checkpoint.

The completed continuation is in §§9--15: the exact carrier's all-q/all-cover
auxiliary table, the reusable union-slot condition, the strengthened positive
family, and the actual finite/formal execution boundary. The checkpoint
sentences above describe the earlier publication stage.

## 1. Exact graph and complete induced long-odd classification

Start from the R48 core: A=(0,1,2,3,4), closures 4-5-6-0,
4-7-8-0,4-9-10-0, and extra edges 58,79,6-10,57. Add ONLY the
edge 6-8. O is an even clique of size q>=2 joined to all eleven core
vertices. Four disjoint induced C5 satellites are each singly bridged
to 0. Core labels precede satellites in the fixed original order.

**Proposition.** The entire induced odd-cycle list of length >=5 consists
of the four satellites, four C7s

    U_B=(0,1,2,3,4,5,6), U_C=(0,1,2,3,4,7,8),
    U_D=(0,1,2,3,4,9,10), U_X=(0,1,2,3,4,5,8),

and exactly four core C5s

    T=(0,8,7,9,10), U=(4,5,6,10,9),
    V=(5,6,10,9,7), W=(6,8,7,9,10).

There are no other induced odd lengths >=5. All seven old core supports
remain induced.

Proof. Satellite bridges cannot occur on cycles. An ordinary vertex
inside a core/O cycle of length >=4 supplies a chord. It remains to
classify core cycles. Delete 68 to recover exactly the R48 core and
its complete previously proved list. None of the seven old supports
contains BOTH 6 and 8, so none acquires a new chord.

Any newly induced cycle must use 68 as a cycle edge. It cannot contain
0, which sees both 6 and 8, or 5, which also sees both 6 and 8: either
would give a triangle or chord. Excluding 0 also excludes 1,2,3 by the
core degree-two A path. Thus the cycle lies in {4,6,7,8,9,10}. The induced
graph there is exactly the theta with endpoints 7 and 9 and paths

    7-9, 7-4-9, 7-8-6-10-9.

A cycle through 68 uses the last path. Pairing it with 7-9 gives the
displayed induced C5 W; pairing it with 7-4-9 gives a C6 with chord 79.
This proves exhaustive classification structurally, without enumerating
core subsets, cycle orders or graph sizes. In the A-containing case,
the new same-side edge 68 is also excluded from an induced complementary
0-to-4 path because both endpoints see 0. Thus the C7 incidence set
J={56,78,9-10,58} stays unchanged.

## 2. Complete original R25 source/selector and actual residual graphs

The eight core supports are pairwise intersecting. The seven old ones
already were; W meets U_B at 6, U_C at {7,8}, U_D at {9,10}, U_X at 8,
T at {7,8,9,10}, U at {6,9,10}, and V at {6,7,9,10}. Hence an original
vertex-disjoint R25 cover has at most one core long odd cycle.

Each satellite must be its whole C5: its bridge is not a cycle edge,
there is no internal even cycle, and original R25 has no 2-cycles.
Its k>=5 odd-cycle condition therefore forces EXACTLY one of these
eight core supports and all four satellites, with k=5. The original
lexicographic support selector picks that one core cycle, including W
whose least label is 6. Smaller core vertices inside an even cycle are
not odd-support selector competitors.

The entire actual residual graph is the join of O with the graph below:

| Selected support | Exact residual core graph | One actual spanning path |
| --- | --- | --- |
| U_B | P4=(8,7,9,10) | (8,7,9,10) |
| U_C | P4=(5,6,10,9) | (5,6,10,9) |
| U_D | K4 on {5,6,7,8} minus edge 67; exact edges 56,57,58,68,78 | (6,5,8,7) |
| U_X | P4=(7,9,10,6) | (7,9,10,6) |
| T | P6=(1,2,3,4,5,6) | (1,2,3,4,5,6) |
| U | P6=(3,2,1,0,8,7) | (3,2,1,0,8,7) |
| V | P6=(8,0,1,2,3,4) | (8,0,1,2,3,4) |
| W | P6=(5,4,3,2,1,0) | (5,4,3,2,1,0) |

The U_D residual is now K4 minus 67, not R48's triangle-with-tail.
Every actual long-even cycle cover of these EXACT graphs is included;
its circles need not be induced, and their tours/directions remain
unrestricted. Replacing the U_D residual by the displayed spanning path
would improperly discard valid covers.

For q=2, append 11,12 to each displayed path and close to its first
vertex. These are actual C6s for the C7-selected cases and C8s for
the four C5-selected cases. In particular W has the true residual
C8=(5,4,3,2,1,0,11,12). Appending all q ordinary vertices instead
proves nonemptiness for EVERY even q>=2. These are witnesses only:
the full domain includes all actual multi-circle covers as well.

## 3. Eight literal types and ALL possible weak-neighbor patterns

Allocate each new directed C5 source half to each of U9/U10, V7/V9,
T9/T10, or W6/W8. Aggregate new mass at each active group pool is h=1.
An actual old I ancestor has M={B,C,p}, with D={B,C} the actual deletion
matching, root r on its operated odd Q, and p disjoint from the entire
origin C5 support. Its other four odd cycles are the satellites.

| Type | D | Fixed borrow B | Retain C | All possible weak Q-neighbors | B endpoint missed by root |
| --- | --- | --- | --- | --- | --- |
| U9 | {45,6-10} |45|6-10|7|5|
| U10 | {56,49} |56|49|0|5|
| V7 | {56,9-10} |56|9-10|4,8|6|
| V9 | {57,6-10} |57|6-10|4|5|
| T9 | {78,0-10} |78|0-10|4|8|
| T10 | {08,79} |08|79|6|8|
| W6 | {78,9-10} |78|9-10|0,5|7|
| W8 | {6-10,79} |6-10|79|0,5|10|

These weak sets are obtained by taking the root's exact core neighborhood
and removing all D endpoints. There is no satellite neighbor at these
nonzero roots. Actual Q-neighbors are distinct, even if Q=C3, so a type
with one possible weak vertex has either two ordinary neighbors or that
weak vertex plus one ordinary neighbor. V7,W6,W8 can also have TWO
different weak neighbors; those cases must not be omitted.

For actual cyclic neighbors x,y and p={a,b}, define the literal pattern
count

    nu_xy(p)=1_(xa and yb in F)+1_(xb and ya in F).

Then the actual active-pool degree is d=2 nu_xy(p), including the two
output directions. The fixed-borrow repair degree is a=2 nu_xy(B).
With two ordinary neighbors d=a=4. With one weak z and one ordinary
neighbor, d=2|N_F(z) intersect p|, so d is 0,2 or 4. Its exact a is:

| Type and weak z | B endpoints seen by z | Actual a |
| --- | --- | ---: |
| U9, z=7 |4 and 5|4|
| U10, z=0 |6 only|2|
| V7, z=4 |5 only|2|
| V7, z=8 |5 and 6|4|
| V9, z=4 |5 and 7|4|
| T9, z=4 |7 only|2|
| T10, z=6 |0 and 8|4|
| W6, z=0 |8 only|2|
| W6, z=5 |7 and 8|4|
| W8, z=0 |6 and 10|4|
| W8, z=5 |6 only|2|

The three double-weak cases are also exact:

| Type | Two weak neighbors | Unique legal B attachment pattern | Actual a |
| --- | --- | --- | ---: |
| V7 |4,8|4-5 and 8-6|2|
| W6 |0,5|0-8 and 5-7|2|
| W8 |0,5|0-10 and 5-6|2|

For V7 with neighbors 4,8, both are on Q and hence outside p. The only
remaining possible core endpoints of p are 0,1,2,3. If p has two ordinary
ends then d=4. If p={0,o} or {3,o}, d=2. If p={1,o} or {2,o}, d=0. A
wholly core p is one of 01,12,23, and all give d=0. This is exhaustive:
4 sees only 3 and ordinary vertices outside the origin support and Q's
two weak vertices, while 8 sees only 0 and ordinary vertices there.

For W6/W8 with neighbors 0,5, the corresponding available core endpoints
are 1,2,3,4. Again two ordinary ends give d=4; p={1,o} or {4,o} gives d=2;
p={2,o} or {3,o} gives d=0; the wholly core possibilities 12,23,34 give
d=0. Here 0 sees only 1 plus ordinary vertices and 5 sees only 4 plus ordinary
vertices in that remaining domain. In particular positive double-weak
pool flow requires an ordinary-containing p; formal D signatures alone
are not counted as actual flow.

Thus every affected row d>0 has actual legal fixed-borrow exits with

    U9,V9,T10: 0<d<=a=4;
    all other five types: 0<d<=2a, a>=2.

The table proves legality directly from F-edges, not from an assumed
signature. When d=0 the row is unchanged. All chosen edges operate the
same actual Q and retain its same old even skeleton.

## 4. No old directed row has two selected active types

Every pair of types is excluded by an actual matching/root obstruction.
The following table lists all 28 unordered pairs. A root obstruction
places one proposed odd-cycle root among matching endpoints; an edge
obstruction requires distinct intersecting matching edges.

| Pair | Obstruction |
| --- | --- |
| U9,U10 |10 in D_U9|
| U9,V7 |9 in D_V7|
| U9,V9 |45 and 57 share 5|
| U9,T9 |6-10 and 0-10 share 10|
| U9,T10 |10 in D_U9|
| U9,W6 |6 in D_U9|
| U9,W8 |9 in D_W8|
| U10,V7 |10 in D_V7|
| U10,V9 |9 in D_U10|
| U10,T9 |9 in D_U10|
| U10,T10 |49 and 79 share 9|
| U10,W6 |6 in D_U10|
| U10,W8 |10 in D_W8|
| V7,V9 |9 in D_V7|
| V7,T9 |9 in D_V7|
| V7,T10 |10 in D_V7|
| V7,W6 |6 in D_V7|
| V7,W8 |7 in D_W8|
| V9,T9 |6-10 and 0-10 share 10|
| V9,T10 |10 in D_V9|
| V9,W6 |6 in D_V9|
| V9,W8 |9 in D_W8|
| T9,T10 |10 in D_T9|
| T9,W6 |9 in D_W6|
| T9,W8 |8 in D_T9|
| T10,W6 |10 in D_W6|
| T10,W8 |8 in D_T10|
| W6,W8 |8 in D_W6|

The proof applies to the union of all old odd-cycle vertices, disjoint
from the actual matching. It therefore excludes different operated odd
channels too, not just two signatures at one root on one Q. Within the
unique type, all actual pool outputs and group contexts belong to this
ONE old directed row; its total loss is accounted once. Reversal is a
different old row. This is a new eight-type instance of the GENERIC
R48 sufficient condition, not the old six-type instance itself.

## 5. Exact pool-return classification: four REAL inactive destinations

A selected repair has actual root r and matching N={C,p}, where p is
disjoint from its origin support. It cannot be its own pool, since that
would force p=B. Every other same-root C5 pool is covered below; different
roots identify different actual columns. Three-pair C7 pools are excluded
by matching size.

| Repair type | Other possible same-root pools | Exact conclusion |
| --- | --- | --- |
| U9 | V9:{57,6-10}; T9:{78,0-10}; W9:{78,6-10} |V9 would need p=57 meeting origin at 5; T9 has a conflicting 10-partner; W9 occurs precisely when p=78|
| U10 | T10:{08,79}; V10:{56,79}; W10:{68,79} |49 is in none and conflicts with 79; no return|
| V7 | T7:{08,9-10}; W7:{68,9-10} |T7 occurs precisely when p=08; W7 would need p=68 meeting origin at 6|
| V9 | U9:{45,6-10}; T9:{78,0-10}; W9:{78,6-10} |p=45 meets origin at 5; T9 conflicts at 10; p=78 meets origin at 7; no return|
| T9 | U9:{45,6-10}; V9:{57,6-10}; W9:{78,6-10} |0-10 conflicts with 6-10; no return|
| T10 | U10:{49,56}; V10:{56,79}; W10:{68,79} |U10 conflicts at 9; V10 occurs precisely when p=56; p=68 meets origin at 8|
| W6 | U6:{45,9-10}; V6:{57,9-10} |U6 occurs precisely when p=45; p=57 meets origin at 7|
| W8 | T8:{79,0-10} |p=0-10 would meet origin at 10; no return|

Consequently the only possible other-pool returns are

    U9 -> W9 with p=78,
    V7 -> T7 with p=08,
    T10 -> V10 with p=56,
    W6 -> U6 with p=45.

ALL four destination types are inactive under this allocation. No
selected repair hits an active pool, but the stronger claim that all
repairs avoid all R25 pools is FALSE on this graph and rule.

These four possibilities are genuine originally qualified unbounded
families, not just matching signatures. For each row of the following
table use the displayed M, empty old E, the four satellite cycles, and
the five remaining core vertices listed in the last column:

| Active type | Actual M | Remaining core vertices with root first |
| --- | --- | --- |
| U9 |{45,6-10,78}|(9,0,1,2,3)|
| V7 |{56,9-10,08}|(7,1,2,3,4)|
| T10 |{08,79,56}|(10,1,2,3,4)|
| W6 |{78,9-10,45}|(6,0,1,2,3)|

Write the last-column tuple as(v,x1,x2,x3,x4). For ANY even q>=8 take

    Q=(v,o1,x1,o2,x2,o3,x3,o4,x4,o5,...,oq).

Every consecutive edge exists by the ordinary joins/clique. The row
covers every vertex, has m=3,k=5,L=q+5, and both cyclic neighbors of
the active root are ordinary. Thus its pool and fixed-borrow degrees
are d=a=4, including all actual directions. There are only five core
vertices on Q, giving r_Q<=30; ordinary vertices miss no M endpoints.
Each satellite has at most one matching-cross edge, so its original
positive-part K channel and actual I degree are separately zero.
The ORIGINAL complete qualification satisfies

    K = 2(3(q+5)-r_Q)/(q+6)
      >= (6q-30)/(q+6) >=1  for even q>=8.

No actual degree is replaced by this lower bound, and no value is
asserted for the complete W_s beyond its defining normalization and
W_s>=K>=1. Every named fixed-borrow output reconstructs the destination
induced support from its root and all matching endpoints. Its actual
even I output and the four satellites supply a complete original R25
source with the original core selector. Hence each of the four return
types is real, with positive old pool traffic. Under full active-pool
withdrawal its selected exit receives the positive increment beta_s/W_s.
This is a certificate feature to budget, not a deficient cut.

## 6. Physical receiving columns: exactly one possible two-type merger

Receiving signatures at different roots are different actual columns.
At root 10, U10 retains 49 and T10 retains 79; these distinct edges share 9,
so one actual matching cannot support both. At root 9, T9 retains 0-10,
which conflicts with the 6-10 retained by U9 and V9. Roots 7,6,8 each
have only one selected receiving type, V7,W6,W8 respectively.

The exceptional pair is U9/V9: BOTH retain 6-10. Thus one physical
root-9 column with N={6-10,p} can receive both types. If both actually
occur then p avoids the union of their origin supports, and the actual
selected borrowed blocks are 45 and 57. Since they share vertex 5, they
lie on the SAME actual even circle R and occupy the two sides of 5;
the circle contains the consecutive triple 4-5-7 or its reverse. There
cannot be a third selected type or additional occurrence of either
block in another circle. Each block reconstructs at most two old
directions. The two old matching sets differ, so their rows are distinct;
within each such row §4 still applies.

This merger has a current-graph budget without separate support shares.
For U9 and V9, §3 gives d/a<=1 in every possible neighbor pattern. Thus
restoring its one combined pool loss equally gives increment at most
beta_s/W_s<=w_R per selected inverse direction, using ORIGINAL K>=1
and the COMPLETE W_s. Both types together give at most four directions,
so Delta_t<=4w_R. Root 9 misses their COMMON endpoint 5. On the SAME R,
if 5 has index j, starts j+1 and j-2 are unavailable. They are distinct for
every |R|>=4, even C4, and yield four missing direction slots. Hence

    Delta_t <=4w_R <= S0_R <= S0(t).

The shared endpoint's reserve is issued ONCE. Calling this a separate
four-slot budget for U9 and for V9 would double count it. The sharper
d<=a, rather than a factor-two estimate for each type, is what pays
both types from this same reserve.

Every other receiving column has one selected type and one fixed block.
For T10 the sharp cap gives Delta<=2w_R<=S0_R/2. For the remaining
five types the cap 2w_R per old direction gives Delta<=4w_R<=S0_R from
their displayed missing endpoint. These statements use all actual
retained even circles; no column is split according to support names.

Where a receiving column is one of §5's inactive pools, its new mass
is ZERO, but its full old H_t is still present. It must be treated as
the SAME receiving column and paid using

    1-H_t=S0(t)+SK(t)+SW(t),

with every current original-K-qualified inverse and its whole W_s.
No traffic is discarded because the destination is called a pool, and
there is no extra W_s-1 reserve after normalization. The present section
isolates the structural common-column bound; a complete flow theorem
must explicitly assemble all these rows and columns with that ledger.

## 7. The two-type receiving merger really occurs on qualified rows

Here is an unbounded analytic witness with no graph-order enumeration.
For every even q>=10 use zero-based O={o0,...,o(q-1)}, the four satellite
directions, root 9, matching N={6-10,1-o0}, and ONE actual even circle

    R=(o1,4,5,7,o2,8,0,o3,2,3,o4,...,o(q-1)).

Its length is q+6. Every listed edge is a core edge or an ordinary join/
clique edge. Together with the root, N and satellites it covers all
q+31 vertices exactly once. The two adjacent blocks 45 and 57 are genuine
inverse blocks: deleting 45 leaves endpoints o1,7 adjacent to root 9;
deleting 57 leaves endpoints 4,o2 adjacent to root 9.

The U9 inverse has M_U={6-10,1-o0,45}; the V9 inverse has
M_V={6-10,1-o0,57}. Each has empty E, L=q+5, and six core vertices on
its operated odd Q. Therefore r_Q<=36 and its ORIGINAL complete gate is

    K >= (6q-42)/(q+6) >=1  for every even q>=10.

The satellite channels again have zero original K contribution and zero
actual degree. Their complete W_U,W_V are not replaced by those lower
bounds. At U9 the weak cyclic neighbor is 7; at V9 it is 4. Both see
exactly the ordinary endpoint o0 of p={1,o0}, so d=2. Each sees both
ends of its fixed borrow, so a=4. Thus BOTH types have positive true
pool loss and positive selected increments into THIS one actual column.

There are two old directions per selected block. With
w_R=1/[2(q+6)], their total increment under the stated restoration is

    Delta_t = w_R/W_U + w_R/W_V >0.

The structural upper bound in §6 applies using the same physical zero
at 5. This proves real receiving overlap and positive movement from both
support types; it does not assert overload, failure of a complete I cut,
or a counterexample to the main conjecture.


## 8. First-checkpoint evidence and continuing obligations

The analytical statements above include every actual residual cover, tour
and retained direction in their stated domains. The source and column
identities use the ORIGINAL K gate and the COMPLETE W; a missing-slot budget
is not a second copy of the already removed normalization excess.

The strict geometry, literal-edge and shared-column arguments receive an
independent hash-bound review before this checkpoint is published. See
[the evidence index](../audit/narayanan01/round49/README.md). Existing R48
source/evidence bytes and its historical seal remain untouched. The actual
R48 seal was verified before these new live handoff/status updates.

Root and an independent reviewer directly fetched all issue #20–#27 bodies,
appendices and complete comment collections; all comments were empty and
no later issue was listed. No new unfixed old defect was confirmed. The
compact issue report records each fresh body hash and its prior binding;
unchanged bodies are not duplicated. No issue was replied to or closed.

The first continuation is to assemble one legal current R21/R25 table,
including the four inactive receiving pools and the changed C7 residual,
and to prove a reusable sufficient condition using UNIONs of actual missing
direction slots. A separate continuation verifies the user's five-circle
N>=62 candidate analytically and precisely scopes any new compiled theorem.
No complete-I deficient cut or main-conjecture counterexample is asserted.

## 9. One constructive current C5 table, all q and all actual covers

Sections 1--8 above were frozen in the first checkpoint
`a5d01f68aa7bfa0c139dcf97e8b62866c8e464b0`. The following continuation
settles its common-table and union-slot obligations on the exact R49 carrier.

Start from ONE current original I table on this graph. Include EVERY actual
R21 row s satisfying its ORIGINAL gate K(s)>=1, not only rows named by a
repair type. Let beta_st be its original raw channel weight, W_s the sum
over ALL actual I edges and ALL old odd channels, and set f_st=beta_st/W_s.
The original R21 identities give W_s>=K(s)>=1, unit old row sums, and
complete old column load H_t=sum_s f_st<=1. No earlier modified table or
old-graph K/W is used. All R25 rows have m=0 and are distinct from these
old m>=1 rows; each actual R25 direction is added once.

R36 reconstructs an actual C5 group from its singleton, ALL matching
endpoints and its retained actual directed cycles. Therefore the same
physical pool is never repeated under different support or cover labels.
For every group selected at T,U,V,W, give each of its two directed source
rows half to each chosen root in §3. Each new row sums to one. Aggregate
new mass is h_t=1 at an active pool and zero at all its other roots.

At an active pool the exact excess is (H_t+1-1)_+=H_t. Withdraw its complete
old load. For each actual affected old direction, §4 gives ONE active type.
Let P_s be ALL its actual pool outputs, d_s=|P_s|, and let A_s contain ALL
its fixed-borrow exits at the SAME root on the SAME operated Q, a_s=|A_s|.
The other matching pair p and retained cycles are kept literally. These
are actual edge sets. The legality calculation in §3 gives a_s>0 when
d_s>0; §5 gives disjointness of P_s and A_s and proves that every repair
destination has zero new mass, including the four possible inactive pools.

All P_s/A_s edges have the same c_s=beta_s/W_s, with W_s still the complete
normalization of this actual row. Set the pool edges to zero and add

    ell_s/a_s = d_s c_s/a_s

to each selected exit, where ell_s=d_s c_s is this direction's TOTAL lost
mass, counted once. Every other old direction, channel and edge remains
unchanged. The row stays nonnegative with sum one, so every final old edge
is at most one, as required by the legal R36 ceiling u_st=1. A row with
d_s=0 is unchanged. Reversing Q is a different direction, never another
loss account for this one.

For an exit producing actual circle R in the WHOLE target cover E_t,
the R21 identity is

    beta_s=w_R=1/[4(|R|-1)Phi(E_t)].

Hence the true incremental caps are c_s<=w_R for U9,V9,T10 and 2c_s<=2w_R
for the other five types. These use d_s/a_s<=1 or <=2, respectively;
the bound c_s<=w_R uses ORIGINAL K>=1 and COMPLETE W_s>=K. It does not
replace qualification by a large actual W. In particular, equal-cardinality
restoration is not invoked for a weak row with d_s=2,a_s=4.

For every physical receiving column, §6 bounds the sum of ALL selected
increments by S0(t). The exceptional U9/V9 merger is one cluster of two
actual blocks sharing one missing endpoint; it receives four, not eight,
units of w_R. The four inactive-pool destinations also use this same whole
column inequality, with their entire H_t retained.

For precision, write b_R for the number of structurally usable adjacent
blocks on actual R and Q_R for ALL original-K-qualified inverse directions.
Put

    S0(t)=sum_R 2(|R|-b_R)w_R,
    SK(t)=sum_R (2b_R-|Q_R|)w_R,
    SW(t)=sum_R sum_(alpha in Q_R) w_R(1-1/W_(s_alpha)).

These are nonnegative and satisfy the EXACT current ledger

    1-H_t=S0(t)+SK(t)+SW(t).

Every retained circle and every unchanged qualified inverse remains in
this identity. Receiving targets have h_t=0 and finish at H_t+Delta_t<=1.
Active pools receive no repair and finish at one; all other columns retain
their old bound. No additional W_s-1 or privately named pool capacity is
spent. This proves a constructive common table for all original qualified
R21 rows and ALL current C5-selected R25 rows, for every even q>=2 and
EVERY actual even residual cover, tour and direction from §2. The construction
specifies each removal and each actual exit; no max-flow existence theorem
is substituted for it.

## 10. The current C7 layer, including the new pair 68

The C7 incidence set is still J={56,78,9-10,58}. This is a consequence of
§1, not an assumption about the old graph. Section 2 gives the current
residual graphs; in particular U_D now admits the additional actual core
cycle (5,6,8,7) and all compatible ordinary residual covers. For q>=4 it
can be retained alongside an ordinary even cover. All such covers are
included below; the old triangle-with-tail description is not reused.

For closure 4-a-b-0 allocate each directed source thirds at roots 1,2,3.
The corresponding group mass is h=2/3. Actual deletion matchings are

    D_1={23,4a,0b}, D_2={01,34,ab}, D_3={12,4a,0b}.

An old ancestor has M=D_v union {p}, m=4, the four retained satellites,
and one operated Q. Each D_v matches the other two internal roots, so
there is at most one active root across the whole old direction. At 1 or 3
the pairs incident to 4 and 0 determine the closure. At 2 there is one
active closure unless the extra pair p is a second disjoint member of J;
then there are exactly two. Both root-2 signatures are part of ONE old
row, not separate loss accounts. The root's core neighbors are matched,
and the new edge is not incident to 1,2,3, so its two actual Q-neighbors
are ordinary. Each legal borrowed pair therefore gives exactly four
actual outputs (two patterns and two directions).

For a single root-2 signature the complete list of wholly core non-J
extra pairs and compatible first closures is now

| Extra pair p | Disjoint closure ab in J |
| --- | --- |
|79|56 or 58|
|6-10|78 or 58|
|57|9-10 only|
|68|9-10 only|

Any other p contains an ordinary vertex. The last row is the new current
repair type; 68 is not a new induced C7 closure. Satellite endpoints cannot
belong to p because the satellite cycles are retained in full.

This new p=68 type has an actual originally qualified unbounded realization.
For every even q>=2 take E empty, four satellite odd cycles,
M={01,34,9-10,68}, and Q=(2,o1,5,7,o2,...,oq). The only Q core vertices
are 2,5,7; their missing matching counts are respectively 6,5,5. Thus
r_Q=16, L=q+3, and every satellite has r=39. Each satellite's original K
term and actual degree are separately zero. The COMPLETE ORIGINAL gate is

    K=(8q-8)/(q+4)>=1.

For q=2 the five actual release counts are 16,2,6,6,2, so D=32 and
W=8/3 while K=4/3. For q>=4, releases 2,o1,5,7,o2,oq contribute
16,2,6,6,6,4; the other q-3 ordinary releases contribute 16 each. Hence
D=16q-8 and COMPLETE W=(8q-4)/(q+4)>K. Root 2 has two ordinary neighbors,
so borrowing p=68 gives four true U_D pool outputs with the full original
selector and residual cover. Borrowing 9-10 gives four true exits with
matching {01,34,68}. This proves real qualification and edge legality;
it does not by itself assert positive proportional withdrawal lambda_t.

Borrow 4a at root 1, 0b at root 3, ab at a single root 2, and BOTH 01 and
34 at a double root 2. Actual pool and exit degrees are respectively 4/4
or 8/8; both sets operate the same Q and have a common beta_s/W_s. Every
exit avoids all C7 pools: at 1 it has no matching edge at 4; at 3 none at 0;
at a single 2 its matching is {01,34,p} with p not in J; at a double 2 it
lacks exactly one of the required common pairs 01,34. In the new case
{01,34,68}, the reconstructed support A union {6,8} contains triangle
0-6-8 and is not an induced C7. Different roots are different physical
columns. C7 targets have three pairs, so they cannot be any two-pair C5
pool or C5 repair destination, including the four inactive returns.

Use the SAME current original baseline from §9, with full K/W recomputed
on this graph, including every newly available literal I direction. At an
active C7 pool withdraw delta_t=(H_t+h-1)_+ proportionally, using
lambda_t=delta_t/H_t for H_t>0 and zero otherwise. Since H_t<=1,
0<=lambda_t<=h. Combine all affected pool losses of ONE old direction
into ell_s and distribute ell_s equally over its four or eight exits.
This preserves the complete row and gives each selected inverse direction
the true incremental cap

    0<=Delta_st<=h beta_s/W_s<=h w_R.

The double-signature case uses the combined eight-edge loss once. All
other old edges and all other odd channels remain unchanged.

Fix one physical receiver. At root 1 or 3 every selected borrowed block
has BOTH endpoints missed by the root. At root 2 there are two disjoint
matching classes: a single-signature receiver contains both 01,34, and
its selected closure blocks ab have two missed endpoints; a double-signature
receiver contains exactly one common pair, and its selected block is the
uniquely missing pair 01 or 34. These classes remain distinct for p=68.

In the double-zero case, on EACH actual R the map from every selected
block start j to j+1 is injective. The block at j+1 is unavailable because
its inverse requires adjacency to the missed left endpoint R_j. This
map accounts for ALL selected starts together, not a separate map with
private capacity for each closure. Each selected block has at most two
inverse directions of cap h w_R; each mapped unavailable block contributes
two actual missing directions. Thus Delta_R<=h S0_R.

In the double-signature class, the uniquely omitted common pair appears
at most once on one actual R. Root 2 misses its endpoint 0 or 4. That
one zero gives two distinct unavailable starts j+1,j-2 even for |R|=4,
and therefore four missing directions. At most two selected old directions
are charged, so Delta_t<=h S0(t)/2. No circle is copied by support.

Using the full current ledger from §9, every C7 receiver therefore satisfies

    Delta_t<=(2/3)S0(t),
    1-H_t-Delta_t>=(1/3)S0(t)+SK(t)+SW(t)>=0.

Every active pool finishes at load at most one and receives no repair.
The m=4 old rows/three-pair target layer and the m=3 old rows/two-pair
target layer are disjoint. Combining the explicit constructions proves:

**R49 auxiliary theorem.** On exactly the R48 carrier plus ONLY edge 68,
for every even q>=2, the union of ALL original-K-qualified R21 rows and
ALL complete original R25 sources admits the specified nonnegative
unit-row, column-at-most-one table, through their original legal I/R25
relations. It includes every actual residual even cover and every direction.
Every previously qualified inverse is kept in the baseline; only the
specified actual pool edges are decreased, and their combined loss is
restored once. This is an unbounded structural theorem for this carrier,
not a theorem for arbitrary F or the main permanent conjecture.

## 11. A reusable sufficient condition using unions of actual missing slots

Fix one physical column and one of its actual even circles R, of length
n>=4, with root-adjacency word epsilon. Direction slots have actual
identities (block start, old orientation), where the second coordinate
has exactly two values. For a missed neighbor at position z set

    Z(z)={z+1,z-2} x {0,1}.

It is a subset of the actual unavailable direction set and has size four.
The two blocks incident to z start at z-1,z. Any selection of their old
directions has size at most four. If each of its actual increments is at
most w_R, their combined increase is at most |Z(z)|w_R. This is the
R49 U9/V9 application with z the actual position of 5. Its graph proof
supplies the literal inverse embedding and d/a<=1; the word lemma does
not assert that an arbitrary formal matching is a legal graph edge.

For more blocks let B be the set of actual selected blocks, counted once,
and x_b>=0 their TOTAL increments from all selected inverse directions.
Derive bounds x_b<=c_b w_R, c_b>=0, from the actual combined row restorations
and whole W. Assign each block a witness Z_b contained in the actual
missing direction set. Partition B into finite clusters C and define

    Z_C=UNION_(b in C) Z_b.

Witnesses inside a cluster MAY overlap. Require that these cluster SLOT
UNIONS are disjoint between different clusters and that

    sum_(b in C) c_b <= |Z_C|             for every cluster C.

Then finite summation over the block partition gives

    sum_b x_b <= sum_C |Z_C|w_R
             = |UNION_C Z_C|w_R <= S0_R.

An explicit accounting spreads the total increase of a cluster equally
over its actual Z_C slots; if Z_C is empty the stated condition forces
that increase to be zero. Different actual circles carry their own weights
and distinct slot identities, so summing once gives Delta_t<=S0(t).
This certifies the already specified legal restoration; it is not a
max-flow existence argument and does not create new legal I edges.

Intersecting cluster-slot unions can always be merged until the remaining
ones are disjoint. The local sum-cap-versus-UNION-cardinality condition
must then be proved again for each merged cluster: merging does NOT imply
it. Similarly, if one old direction has several active types, its total
net loss must first be restored ONCE and the resulting combined x_b bounded.
Separate typewise d/a estimates are not enough. Repair destinations must
have zero new mass for the simple H_t+Delta_t argument; inactive pools
are allowed, but their full old H_t stays present. None of S0, SK, SW or
the already removed normalization excess may be counted twice.

There is an exact unbounded WORD-LEVEL limitation to separate zero budgets.
Take n=6r and zeros at the positions congruent to 0 modulo 3. Unavailable
starts are exactly the class 1, giving 4r missing direction slots. All
blocks incident to zeros have starts in classes 0 and 2, and all are
structurally usable: there are 4r such blocks, hence 8r possible direction
claims. Assigning the upper cap w_R to every claim would demand 8r w_R
against structural reserve 4r w_R. Zeros three positions apart share
witness slots. This refutes summation of separate local cap certificates,
not the local two-block lemma. It does NOT realize all those caps as
actual qualified R21 traffic, prove positive overload, include SK/SW,
or exhibit a full-I deficient cut or a main-conjecture counterexample.
No claim is made that every choice of two roots and fixed borrows fails.

The new exact Lean interface for these finite-set statements is recorded
in `audit/narayanan01/round49/slot_union_public_spec.md`. The graph embedding,
original K, complete W, actual inverses and auxiliary theorem above remain
analytical; they are not replaced by its explicit local cap hypotheses.

## 12. The requested five-circle candidate: exact unbounded positive flow

The specified N>=62 candidate succeeds, with the stronger exact range
all even N>=44. The following analytic calculation includes all original
channels and uses the common construction of §§9--10.

### 12.1. Exact graph and strengthened parameter range

Start from the R48 graph: core path 0-1-2-3-4, closures 4-5-6-0,
4-7-8-0 and 4-9-10-0; extra core edges 58,79,6-10,57. Add ONLY the
further edge 68. An ordinary clique O is completely joined to all eleven
core vertices. Four disjoint induced satellite C5s are singly bridged to
0, and core labels precede satellite labels in the fixed vertex order.

The supports used here are the still-induced cycles

    U=(4,5,6,10,9), V=(5,6,10,9,7).

The new W=(6,8,7,9,10) is not used as a new source in this witness. The complete support classification is proved in §1.

Let N be ANY EVEN integer with N>=44, and set q=5N-6. This strengthens
the proposed even N>=62 range. The concrete separated placement below
only needs N>=20; ORIGINAL K qualification imposes the stronger N>=44.
There is no claim of original qualification for the intervening smaller
parameters.

### 12.2. A fully specified actual target

Partition the q ordinary vertices into the following disjoint named sets:

    {a,b};
    X_i={x_(i,0),...,x_(i,N-1)} for i=1,2,3,4;
    Z={z_0,...,z_(N-9)}.

Z has N-8 vertices, so the total is 2+4N+(N-8)=5N-6=q.
Let p={a,b}. Fix the four directed pure-ordinary circles

    R_i=(x_(i,0),...,x_(i,N-1)), i=1,2,3,4.

All edges are ordinary-clique edges. Fix the directed mixed circle

    R=(4,5,7,z_0,z_1,0,z_2,z_3,1,z_4,z_5,2,
       z_6,z_7,3,z_8,z_9,8,z_10,...,z_(N-9)).

This is an actual C_N: it has eight core vertices and N-8 ordinary
vertices; 45 and 57 are core edges, and every other consecutive pair is
an ordinary join or ordinary-clique edge. The closing edge from z_(N-9)
to 4 is also present. In particular 4-5-7 is a consecutive triple with
ordinary vertices on both outer sides. Each of 0,1,2,3,8 is separated
from the next core block by AT LEAST TWO ordinary vertices; the last
ordinary segment has length N-18>=26.

Fix any actual directed orientation of each satellite S_i. Define target t
by

    singleton root=9,
    matching M_t={6-10,p},
    even cover E_t={R,R_1,R_2,R_3,R_4},
    retained odd circles={S_1,S_2,S_3,S_4}.

These data are pairwise vertex-disjoint and cover all q+31=5N+25 vertices:
root 9 and matched 6,10 use three core vertices; R uses the other eight;
p uses two ordinary vertices; the five even circles use 5N vertices;
the satellites use 20. The target has exactly two matching pairs and four
retained odd circles, as required for an m=3 original I output.

The target is outside every original R25 pool. With two matching pairs,
a C5 pool would reconstruct support {9,6,10,a,b}; ordinary a has degree 4
inside that induced five-vertex graph, so it is not induced C5. A C7 pool
has three matching pairs. Thus no direct new R25 load is silently added
to this receiving column.

### 12.3. Two actual inverse families, four distinct old directions

The adjacent blocks 45 and 57 of THIS SAME R are both usable I inverse
blocks at root 9. For 45, its outside endpoints are z_(N-9) and 7, both seen
by 9. For 57, the outside endpoints are 4 and z_0, also both seen by 9.

The 45 inverse family has matching

    M_U={6-10,4-5,p}

and operated old odd circle

    Q_U=(9,7,z_0,z_1,0,z_2,z_3,1,z_4,z_5,2,
         z_6,z_7,3,z_8,z_9,8,z_10,...,z_(N-9)).

The 57 inverse family has matching

    M_V={6-10,5-7,p}

and operated old odd circle

    Q_V=(4,9,z_0,z_1,0,z_2,z_3,1,z_4,z_5,2,
         z_6,z_7,3,z_8,z_9,8,z_10,...,z_(N-9)).

Both Qs have length L=N-1, which is odd. Q_U closes from its last ordinary
vertex to 9, and Q_V closes from its last ordinary vertex to 4. Every edge
exists. Each old source retains E={R_1,R_2,R_3,R_4} and the four satellites.
It is a full original R21 source with k=5,m=3. Old Q need not be induced;
no additional induction assumption is inserted into R21.

For each family include BOTH directed orientations of Q, keeping all
retained directions fixed. These are four distinct actual old rows:
within a family reversal is distinct, and between families the matchings
differ. The two supports are not labels attached to a duplicated old row.
Each family has precisely the two original inverse directions for its
fixed actual adjacent block of R.

### 12.4. ORIGINAL K and COMPLETE W, exactly

Every ordinary vertex of Q sees all six matching endpoints. Each core Q
vertex sees both ordinary endpoints a,b of p, so its missing count comes
only from the four matched core endpoints. The following tables count
those core matching adjacencies explicitly; the new edge 68 is included.

For Q_U, the four matched core vertices are {6,10,4,5}:

| Core Q_U vertex | Adjacent matched core vertices | Missing count |
| --- | --- | ---: |
| 9 | 4,10 | 2 |
| 0 | 6,10 | 2 |
| 1 | none | 4 |
| 2 | none | 4 |
| 3 | 4 | 3 |
| 7 | 4,5 | 2 |
| 8 | 5,6 | 2 |

For Q_V, they are {6,10,5,7}:

| Core Q_V vertex | Adjacent matched core vertices | Missing count |
| --- | --- | ---: |
| 9 | 7,10 | 2 |
| 0 | 6,10 | 2 |
| 1 | none | 4 |
| 2 | none | 4 |
| 3 | none | 4 |
| 4 | 5,7 | 2 |
| 8 | 5,6,7 | 1 |

Thus BOTH families have the exact original missing count

    r_Q=19.

The old E consists of four C_Ns, and L=N-1. Hence

    A_Q=4N/[2(N-1)]+N/[2(N-1)]=5N/[2(N-1)],
    beta_Q=1/(4 L A_Q)=1/(10N).

For BOTH old sources vertex 0 lies in Q, not the matching. Every satellite
therefore has ZERO matching-cross adjacency: r_sat=5*6=30. Its ORIGINAL
positive-part K contribution is zero, since (3-30/5)_+=0. Its ACTUAL I
degree is separately zero because no satellite vertex can attach to a
matching endpoint. These arguments account for all four satellite channels,
whose denominators need not equal A_Q.

Consequently the COMPLETE ORIGINAL qualification is

    K=(3-19/(N-1))/A_Q=(6N-44)/(5N)>=1  iff N>=44.

In particular it verifies, and strengthens, the user's candidate bound
K>=(6N-62)/(5N)>=1 when N>=62. The difference between the exact value and
that coarse bound is 18/(5N). No W gate is substituted for the original K.

To compute W exactly, inspect the literal release counts rather than
replacing the degree by a lower bound. Each Q has just one two-core block
(9,7 for Q_U; 4,9 for Q_V); all remaining core vertices are separated by
at least two ordinary vertices. Therefore the two cyclic neighbors of
EVERY release position contain at most one core vertex.

If both neighbors are ordinary, all three matching pairs give two legal
patterns and two output directions, so the release count is 12. If the
unique core neighbor is x, let r_x be its displayed missing count. The
other neighbor is ordinary, so exactly 6-r_x matching endpoints can be
used by x. The literal directed release count is 2(6-r_x)=12-2r_x.
Each core x is a cyclic neighbor of exactly two distinct release positions,
and no position contains two core neighbors. Summing these ACTUAL counts
therefore gives, in each family,

    D_Q=12L-4 sum_x r_x=12(N-1)-4*19=12N-88.

This equality is justified by the separated placement, not inferred from
the general R21 degree lower bound. Since satellite actual degrees are 0,
the COMPLETE normalization and every actual main-channel normalized edge
are

    W=beta_Q D_Q=(6N-44)/(5N)=K,
    f=beta_Q/W=1/(12N-88)>0.

All releases, all three matching-pair choices, all legal patterns and both
output directions are included. The four retained even circles are fully
included in A_Q; no hidden channel or normalization surplus is discarded.

### 12.5. Genuine original R25 pools and exact d/a=4/4

At root 9, Q_U has cyclic neighbors 7 and z_(N-9). Borrowing p removes p
from M_U and leaves D_U9={45,6-10}. Both endpoints a,b are ordinary, so
both attachment patterns are legal. With two output orientations there
are EXACTLY d=4 actual U9 pool outputs.

For example one mixed output circle is

    C_U=(7,z_0,z_1,0,z_2,z_3,1,z_4,z_5,2,
         z_6,z_7,3,z_8,z_9,8,z_10,...,z_(N-9),b,a).

It is a real C_N and covers exactly the core/ordinary vertices outside U,
apart from the four retained pure-ordinary circles. The original R25
source consists of U, the four satellites, and {C_U,R_1,...,R_4}, with
no matching pairs. All vertices are covered exactly once. Its selected
odd cycles are induced and have length 5, and U is the lexicographically
first odd support. Vertex 0 is in an even circle and does not compete in
the original odd-support selector. The other pattern and either output
direction satisfy the same original R25 tests.

For Q_V the cyclic neighbors of 9 are 4 and z_0. Borrowing p leaves
D_V9={57,6-10}; again two patterns and two output directions give EXACTLY
four actual V9 pool outputs. One mixed circle is

    C_V=(z_0,z_1,0,z_2,z_3,1,z_4,z_5,2,
         z_6,z_7,3,z_8,z_9,8,z_10,...,z_(N-9),4,b,a).

Together with V, four satellites and the four R_i this is a full original
R25 source, with V as its original selector. This proves genuine pool
incidences with complete actual residual covers for BOTH supports, not
just matching signatures. Reversing U or V supplies the two new source
directions of each actual group.

The selected U9 repair borrows 45 and retains 6-10. Its weak neighbor 7 sees
BOTH endpoints 4 and 5, and its other neighbor is ordinary. Thus its exact
selected exit count is a=4. One of these four outputs is the target t
from §12.2: insert 4,5 between z_(N-9) and 7.

The selected V9 repair borrows 57 and retains 6-10. Its weak neighbor 4 sees
BOTH endpoints 5 and 7, so again a=4. One of these four outputs is the SAME
target t: insert 5,7 between 4 and z_0. All matching, retained circle, tour
and direction data of t agree, not merely its length profile.

Thus each of the four old directions has the actual local counts d=a=4.
Its U9/V9 pool edges and selected repair edges are disjoint: the former
retain its support-internal B, whereas the latter retain ordinary p.
The U and V old families cannot share one old matching because 45 and 57
are distinct overlapping edges.

### 12.6. Positive withdrawal, one row account, and the true combined increase

Under the R49 half/half allocation being considered, each U9 or V9 active
actual group pool receives aggregate new mass h=1. Its excess is exactly
H_pool, the COMPLETE original normalized old load. Every displayed pool
edge has f>0 from an originally qualified old row, so H_pool>0. In fact
both old Q directions give that same actual pool at weight f each, so
H_pool>=2f. Withdrawal is therefore genuinely positive.

For EACH actual old direction, combine its four pool losses ONCE:

    ell=4f=4/(12N-88).

Spread this loss equally among its four actual selected repair edges.
Each edge gains f, and all other old edges and channels stay unchanged.
The complete old row retains unit mass and nonnegativity. This is a
literal equal-cardinality repair, not two loss accounts for two labels.

At the fixed receiving target t there are precisely two selected old
directions for block 45 and two for block 57. The combined increase FROM
THESE TWO ACTUAL BLOCKS is therefore

    Delta_(45,57)=4f=4/(12N-88)=1/(3N-22)>0.

The four baseline edges from these rows were already part of H_t; their
new increments are additional f each, not replacements for their old
normalized traffic. All other original-K-qualified inverse directions
into t, on R or on ANY of the four R_i, remain in the original H_t.
This note does not set their loads to zero or assume their W equals the
W of these four selected rows.

### 12.7. The ONE shared missing-5 budget and the complete column ledger

All five actual even circles in t have length N. Thus

    Phi(E_t)=5N/[2(N-1)], w_R=1/(10N).

In the ZERO-BASED mixed-circle order of §12.2, vertex 5 is at index 1. Root 9
misses 5. The two unavailable adjacent-block starts caused by this single
zero are

    1+1=2 and 1-2=N-1 modulo N.

They are distinct; each supplies two absent old inverse direction slots.
Their total raw resource is ONE quantity

    4w_R=2/(5N).

The two selected blocks 45 and 57 start at 0 and 1, respectively, and share
that missed vertex 5. Their combined four old directions must use that one
resource, not one copy per support. The exact inequality is

    Delta_(45,57)=4w_R/W <= 4w_R,
    4w_R-Delta_(45,57)=(N-44)/[5N(3N-22)]>=0.

At N=44, ORIGINAL K=W=1 and the shared four-slot budget is exactly used.
For every requested even N>=62 the inequality is strict. No finite
enumeration is used in either assertion.

For additional precision, root 9's complete mixed-circle zero positions
are {1,5,8,11,14,17}: the missed core vertices are 5,0,1,2,3,8. The actual
unavailable starts are exactly

    {2,3,6,9,12,15,18,N-1}.

All entries are distinct for N>=44. Every pure-ordinary R_i has no root
zero. Therefore the COMPLETE structural deficit at this target is

    S0(t)=16w_R=8/(5N).

Only the four direction slots from the zero at 5 were needed for the two
selected blocks; the other twelve structural missing directions remain
unspent. This distinction is essential at N=44, where the selected local
resource is saturated but the full structural residual is larger.

Keep the COMPLETE original normalized ledger on the exact new graph:

    1-H_t=S0(t)+SK(t)+SW(t),
    SK(t)=sum_C (2b_C-|Q_C|)w_C,
    SW(t)=sum_C sum_(alpha in Q_C) w_C(1-1/W_(s_alpha)).

C runs through all five actual circles, b_C counts all usable blocks,
Q_C contains ALL original-K-qualified inverse directions, and each W is
that source's complete normalization. In particular, unchanged pure-circle
and mixed-circle inverses remain present. SK and SW are nonnegative by
the original K gate and W>=K>=1. Hence, for the two-block increase,

    1-H_t-Delta_(45,57)
      = S0(t)-Delta_(45,57)+SK(t)+SW(t)
      >= (19N-176)/[5N(3N-22)] + SK(t)+SW(t) >0.

This is a real shared-column capacity calculation with an unbounded
positive increase. It is not a column split by support and not a claim
that the selected inverse rows exhaust H_t. By §6 no other selected type reaches this root-9 matching: U9/V9 are the
only retained-6-10 types. Thus these four directions are the entire selected
increment at this actual column; all other inverse traffic remains in H_t.

### 12.8. Optional stronger nonvacuity at these actual U/V groups

The displayed actual U/V pool groups have precisely four pure-ordinary
C_Ns plus one actual mixed C_N. The already-established induced-C5
nonvacuity argument therefore applies to THESE actual covers on the new
graph. To check that its normalization remains valid: an inverse from a
pure-ordinary channel has m=3,L=N-1, a single core vertex on Q, r=2,
literal D=12N-20, and zero satellite K/degree contributions. Its complete
K=W=(6N-10)/(5N)>=1 and normalized edge is 1/(12N-20).

Those four channels supply H_pool>=4N/(6N-10)>2/3 at each of all five
roots. Their total direct residual is therefore at most
5(2N-10)/(6N-10)<5/3<2. Thus these particular actual groups require some
old-mass movement under ANY legal direct root allocation, in addition
to the explicit positive U9/V9 withdrawals under h=1. This is an application
of the existing analytic calculation, not a new support-classification
or global-flow claim.

## 13. Two named finite controls: complete literal ledgers, not the proof

A fresh-context verifier received only the original R21/R25/R36 definitions,
the original R27 selector/literal-operation definitions, the exact graph and
eight public root/borrow choices, and the two named control inputs. It did
not receive these drafts, predicted answers or prior verifier code. Its
script SHA256 was frozen BEFORE execution as
`0fc8384cee894b1f325aa8f55488a34e019e4bcd055945ebc4f2a78e952a961a`,
and input SHA256 as
`05036d8eddfb6b841e0b03926e6056d9e2936faabf02db2e34c3284f57d41f71`.
The actual first run began 2026-12-04 09:02:39 UTC, ended 09:03:24 UTC,
returned exit 0, and had empty stderr. The original full ledgers, stdout,
stderr and execution receipt are preserved losslessly in the evidence tree.

### 13.1 q=2: every complete original R25 source

The program tests all induced long-odd vertex subsets in core plus O and
all compatible disjoint odd-support families. Actual bridge deletion checks
force the four satellite C5s. Residual even covers are generated by their
least remaining vertex and every actual directed simple tour of even length
at least four, with rotation identified and no artificial circle labels.
The observed residual counts are:

| Selected core support | Directed residual covers | Actual even length types |
| --- | ---: | --- |
| U_B |20|20 C6|
| U_C |20|20 C6|
| U_D |72|72 C6|
| U_X |20|20 C6|
| Each of T,U,V,W |44|36 C8 and 8 covers C4+C4|

All eight core supports are found, with no other long-odd length or support.
There are 308 directed residual-cover records, 616 directed selected-support
source templates, and all 16 satellite direction contexts are explicitly
recorded. They reconstruct 9,856 actual directed R25 sources, 4,928 actual
groups and 57,728 original all-root output edges. Every template/context
passes actual full coverage, literal edges, induced odd cycles, the original
selector, consecutive deletion matching, and the specified halves/thirds
row sum. The finite check does not replace the structural classification or
the all-cover proof in §§1--2 and 9--10.

### 13.2 N=62: the full actual receiving column

The second control uses exactly §12's mixed circle and four pure C62s,
q=304 and n=335. It examines ALL 620 adjacent-block/direction slots across
the five actual circles. There are 604 distinct actual old inverse directions,
all qualified by their ORIGINAL K. The other 16 fail literal inverse edges.
No duplicate actual inverse identity or active-type overlap is found.

For every actual old inverse, the program enumerates every old odd channel,
every release root, every matching pair, both attachment patterns and both
actual output directions. It retains 293,544 pattern records, including
illegal patterns, and 434,540 actual oriented operation records. It tests
actual pools by reconstructing the whole support and retained context, not
by a formal D lookup. All 604 complete W values include these entire rows.

The complete old-source statistics, with the two selected types combined
only in this summary table, are:

| Actual old directions | r on main Q | r on each satellite | Original K | Complete W | Full actual D | Status |
| ---: | ---: | ---: | --- | --- | ---: | --- |
|4|19|30|164/155|164/155|656|U9 and V9, two directions each|
|4|19|29|164/155|331/310|662|unchanged|
|4|17|30|166/155|167/155|668|unchanged|
|12|17|30|166/155|67/62|670|unchanged|
|78|13|30|34/31|171/155|684|unchanged|
|6|13|30|34/31|343/310|686|unchanged|
|496|1|30|182/155|182/155|728|unchanged|

Thus exact full old load, retaining ALL 600 unchanged directions, is

    H=4/656+4/662+4/668+12/670+78/684+6/686+496/728
     =648479588829019/771872286215940.

Every selected direction has d=a=4, total old-row loss 1/164, and increment
1/656 at each of its four fixed exits. Its final complete row mass is one.
Exactly four selected directions reach this physical target, giving total
Delta=1/164. All selected exits are actual I edges and have no active new
pool traffic. The target itself is not an R25 pool.

On the mixed circle b_R=54, with 108 qualified directions and four selected;
on EACH pure circle b_R=62, with 124 qualified directions and none selected.
Each pure circle contributes H_R=31/182 and SW_R=27/910. The exact total
ledger and final column are

    S0=4/155, SK=0,
    SW=3207675790021799/23928040872694140,
    H+S0+SK+SW=1,
    H+Delta=163296531789901/192968071553985 <1,
    1-H-Delta=29671539764084/192968071553985 >0.

These Fraction equalities are checked per slot, per actual circle and in
total. In particular the complete W of unchanged rows is often strictly
greater than K; the selected-family equality W=K cannot be generalized to
all inverses. This is a precise finite corroboration of the unbounded
proof, not an extrapolation from samples and not a search for a new cut.

## 14. Exact formalization boundary and executed checks

The approved public specification is SHA256
`a72b06172bb62d487d2d32d476d7ea5b36e07a41c6f2b7a46f181f7de4d56ece`.
The new source `Narayanan49MissingSlotUnion.lean` has SHA256
`9561fe1f886b3f5ca69e4e0c2c6137904386c588770c87ace95e8d77255aa07e`.
It formalizes precisely four public theorems:

| Theorem | Actual statement and explicit boundary |
| --- | --- |
| zero_witness_subset | For n with NeZero n and epsilon z=false, the actual set {z+1,z-2} times Fin 2 is contained in unavailableDirections. No n>=4 assumption is needed. |
| zero_witness_card | For 4<=n its cardinality is exactly four, using modular distinctness rather than a caller-supplied cardinality. |
| two_blocks_shared_zero_budget | A finite selection at starts z-1 or z, with each actual increment between zero and w>=0, has at most four claims, nonnegative total, and total at most the one four-slot witness budget and then the full missing-slot budget. |
| cluster_union_budget | For finite actual block clusters, disjoint block sets and disjoint cluster SLOT UNIONS, witnesses inside the actual missing set, nonnegative caps/masses, pointwise mass<=cap*w, and each cluster's sum-cap<=its UNION cardinality, the full total is bounded by the slot UNION and the whole missing set. |

The cluster theorem uses arbitrary types with DecidableEq, not an ambient
Fintype. Witnesses within a cluster may overlap. The cap hypotheses are
explicit sufficient conditions; the theorem does not assert that arbitrary
graph traffic satisfies them. The actual graph embedding, literal eight-type
legality, original K, whole W, selectors, all-cover auxiliary table and the
unbounded positive family remain analytical. The main conjecture remains
unproved and its statement is unchanged.

R44 supplies actual cyclic slots and its modular distinctness lemma. R45's
restoration contract requires disjoint loss/exit sets of equal positive
cardinality; R46 permits d<=2a and returns the corresponding factor-two
pointwise bound. Neither is used with its hypotheses dropped. R48's generic
row-conflict condition applies to the newly proved 28-pair table, while its
old concrete six-type receiving uniqueness does NOT apply to U9/V9.

Actual implementation builds and printed public definitions/types/axioms
are retained, including the initial successful compile before its unused
section instance was made explicit to match the approved interface exactly.
No failed execution is relabelled as a success. The independent fresh-object
check and the branch CI receipts are recorded separately in the evidence
index; only executions already present there are asserted as completed.

The actual local seven-target build and all seven compiler declaration
checks exited 0. The first new output-parser gate exited 1 because it
expected whitespace immediately after a theorem name, while Lean prints
the polymorphic cluster theorem with a .{universe-parameters} suffix.
Only that parser was corrected; the same actual compiler stdout then
passed. Both the failed checker/receipt and corrected successful gate are
retained, with the Lean source unchanged. The fresh-context verifier also
compiled copied R44, copied R49 and its independent exact-interface wrapper
from an empty project-object directory; all three exited 0 with empty
stderr. Its dependency path excludes repository project objects. All four
new public closures, and its four wrapper closures, use only propext,
Classical.choice and Quot.sound. Root's portable control replay exited 0
and reproduced all 26 scientific files byte for byte. Actual remote CI
statuses and decoded logs are recorded against their real commit in the
evidence index, never inferred from these local successes.

## 15. Failed routes, verified issues, and the first unclosed obligation

The new support W and its original sources are real. The candidate does not
overload the shared column. The R49 all-q/all-cover auxiliary table closes
for the stated carrier using the specified root/borrow policy. These facts
leave the following boundaries clear:

- The old receiving-type uniqueness route fails: qualified U9/V9 inverses
  really co-occur in one physical column and one actual circle. The sharper
  d<=a cap pays their total from ONE missing-5 resource.
- The stronger claim that all selected exits avoid all pools fails at the
  four real inactive returns in §5. Avoiding positive NEW pool traffic is
  enough here, provided their complete old H is kept in the shared budget.
- The old U_D residual graph and old-graph K/W cannot be reused after 68.
  The current residual and every original admitted inverse are included.
- A separate four-slot charge for every missed vertex or every named block
  can reuse actual slots. The exact n=6r word example in §11 exposes that
  cap-certificate defect without supplying a qualified graph overload.
- Independent typewise row losses are invalid when an actual old direction
  has several active types. This carrier excludes that in the C5 layer and
  explicitly merges the C7 double signature; the generic problem does not
  inherit those exclusions.

The first unclosed obligation is therefore a general actual-graph mechanism
for the coupled ROW and SLOT problem: combine every old direction's net
withdrawal once, route it along real legal exits, and prove a sufficient
UNION-cardinality budget for each resulting overlap cluster on each physical
circle. If the explicit condition fails, one must use the still-unspent
complete SK/SW or a genuinely legal longer residual route and verify its
whole-column conservation. Failure of a chosen cluster cap, two-root policy
or fixed borrow is not failure of the unrestricted R36 network. An actual
full-I deficient cut would require the complete R36 cut calculation, which
has not been produced here. It would still be distinct from a counterexample
to the original permanent inequality.

Direct issue #20--#27 body/appendix/comment checks and the later-item inventory
are in `audit/narayanan01/round49/issue_review.md`. No new unfixed old defect
was confirmed; past frozen evidence remains intact. Issue text was treated
as material for verification, never as authorization to reply, close, change
scope or modify protected work. No claim of unavoidable failure for every
root choice or unrestricted borrow policy is made.
