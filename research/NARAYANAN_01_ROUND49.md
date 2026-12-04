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

The U_D residual is now K4 minus67, not R48's triangle-with-tail.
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
two weak vertices, while8 sees only 0 and ordinary vertices there.

For W6/W8 with neighbors 0,5, the corresponding available core endpoints
are 1,2,3,4. Again two ordinary ends give d=4; p={1,o} or {4,o} gives d=2;
p={2,o} or {3,o} gives d=0; the wholly core possibilities12,23,34 give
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
| U9 | V9:{57,6-10}; T9:{78,0-10}; W9:{78,6-10} |V9 would need p=57 meeting origin at 5; T9 has a conflicting10-partner; W9 occurs precisely when p=78|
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
which conflicts with the 6-10 retained by U9 and V9. Roots7,6,8 each
have only one selected receiving type, V7,W6,W8 respectively.

The exceptional pair is U9/V9: BOTH retain 6-10. Thus one physical
root-9 column with N={6-10,p} can receive both types. If both actually
occur then p avoids the union of their origin supports, and the actual
selected borrowed blocks are 45 and 57. Since they share vertex 5, they
lie on the SAME actual even circle R and occupy the two sides of 5;
the circle contains the consecutive triple4-5-7 or its reverse. There
cannot be a third selected type or additional occurrence of either
block in another circle. Each block reconstructs at most two old
directions. The two old matching sets differ, so their rows are distinct;
within each such row §4 still applies.

This merger has a current-graph budget without separate support shares.
For U9 and V9, §3 gives d/a<=1 in every possible neighbor pattern. Thus
restoring its one combined pool loss equally gives increment at most
beta_s/W_s<=w_R per selected inverse direction, using ORIGINAL K>=1
and the COMPLETE W_s. Both types together give at most four directions,
so Delta_t<=4w_R. Root9 misses their COMMON endpoint5. On the SAME R,
if 5 has indexj, starts j+1 and j-2 are unavailable. They are distinct for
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
inverse blocks: deleting45 leaves endpoints o1,7 adjacent to root 9;
deleting57 leaves endpoints 4,o2 adjacent to root 9.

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
