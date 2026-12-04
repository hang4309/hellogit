# Narayanan round 48: a third C5 and actual cross-pool return

Date: 2026-12-04 (UTC+8). Research branch only: `narayanan-01-20261201`.
Actual initial local/remote HEAD:
`193f84e458e65ea3d7d5cbf7a4412cb7c494f8d3`.

For arbitrary \(n\ge1\) and simple undirected \(G\), the fixed target is
\[
\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G).
\]
H counts directed Hamilton vertex orderings, reversal separately, with no
last-to-first requirement; \(F=\overline G\). **The main conjecture remains
OPEN.** The statements below concern the original R21/R25 auxiliary source
union on the stated carrier, not every negative source or arbitrary F.

The first strict geometry/shared-row/matching checkpoint was committed and
read back BEFORE the common proof at
`3e3909a102abfbc13c6fb8f0ae1fb6d89b387684`. Sections 1–9 preserve that
analytical starting point. The continuation below proves the stated exact
carrier's full original R21/R25 auxiliary common table for all even q>=2
and all actual residual covers. Execution/formalization status is separately
reported in §§16–17; it is not inferred from an analytical review.
Original R21/R25/R36 and the exact R44–R47 Lean contracts were reread;
the R47 four-type uniqueness theorem is not applied to six types.

## 1. Exact graph and exhaustive long induced odd supports

Let A=(0,1,2,3,4). The eleven-vertex core has the three closures

    4-5-6-0, 4-7-8-0, 4-9-10-0,

and EXACTLY the four additional edges

    5-8, 7-9, 6-10, 5-7.

Thus this is the R47 core with ONLY 5-7 added. An ordinary clique O of
even size q>=2 is completely joined to all eleven core vertices. Four
vertex-disjoint C5 satellites are each joined to 0 by one bridge and have
no other outside adjacency. The vertex order keeps the core before the
satellites and 0<1<...<10 within the core. F is connected on q+31 vertices.

**Exact support proposition.** All induced odd cycles of length at least
five are the four satellite C5s and exactly these seven core supports:

| Name | Actual cyclic order |
| --- | --- |
| U_B | (0,1,2,3,4,5,6) |
| U_C | (0,1,2,3,4,7,8) |
| U_D | (0,1,2,3,4,9,10) |
| U_X | (0,1,2,3,4,5,8) |
| T | (0,8,7,9,10) |
| U | (4,5,6,10,9) |
| V | (5,6,10,9,7) |

There is no other induced odd length >=5. Ambient triangles are present;
they are not banned by this proposition or by the original R25 definition.

Proof. A cycle cannot cross a satellite bridge. Within core union O,
an ordinary vertex on a cycle of length >=4 is adjacent to every other
vertex of that cycle and therefore gives a chord. A satellite internally
has only its displayed C5. It remains to classify the eleven-core cycles.

First delete the new edge 5-7. The resulting graph is exactly the R47
core, whose analytical classification in ROUND47 §1 gives U_B,U_C,U_D,
U_X,T,U and no other long induced odd support. For completeness, that
reduction uses the following structural facts: a cycle through 1,2,3
forces A; its induced complementary 0-to-4 path must be 0-c-b-4 with
bc in J={56,78,9-10,58}; a core odd cycle avoiding A's three interior
vertices must use 7-9 or 6-10. Using both excludes 0,4 and leaves the even
hexagon (5,6,10,9,7,8); using exactly one reduces to the theta giving T
or its reflected copy U. None of the six resulting supports contains
both 5 and 7. Consequently adding 5-7 destroys none of these six induced
cycles, and they all remain induced.

Any newly induced cycle must use the new edge 5-7 as a cycle edge. Such
a long induced cycle cannot contain 4, because 4 is adjacent to BOTH
endpoints 5 and 7; including it makes a triangle or a chord. It also
cannot contain 8, because 8 is adjacent to BOTH 5 and 7. Once 4 is
excluded, the core degree-two path A prevents the cycle from containing
1,2,3. Thus it is contained in {0,5,6,7,9,10}.

The induced graph on these six vertices is EXACTLY the theta with
endpoints 6 and 10 and three internally disjoint paths

    6-10, 6-0-10, 6-5-7-9-10.

A cycle containing 5-7 must use the last path. Pairing it with 6-10
gives precisely the induced C5 V. Pairing it with 6-0-10 gives an even
C6 with chord 6-10, so it is not a long induced odd cycle. This exhausts
all cases without a vertex-subset or cycle-order enumeration. Directly,
the support V has no chord in the current graph.

An equivalent A-containing check is useful for the C7 layer: the same-side
edges 5-7,7-9 are forbidden on an induced complementary 0-to-4 path because
both ends see 4; 6-10 is forbidden because both ends see 0. The remaining
incidence J is unchanged, so the four and only four C7s are the original
four supports. In particular the new edge creates no C9 or longer odd
support.

## 2. FULL original R25 source domain and original selector

All seven core long odd supports are pairwise intersecting. The six old
ones have the intersections recorded in R47: C7s share A, every C7 meets
T at 0 and U at 4, and T meets U at {9,10}. The new V meets:

    U_B in {5,6}; U_C in {7}; U_D in {9,10}; U_X in {5};
    T in {7,9,10}; U in {5,6,9,10}.

Therefore a vertex-disjoint original R25 source contains at most one
core long odd support. Every satellite must be covered by its whole C5:
the bridge cannot lie on any cycle, the satellite has no internal even
cycle, and the original R25 source has no 2-cycles. There are no other
available induced odd cycles of length >=5. Its original odd-count
condition k>=5 consequently forces EXACTLY ONE of the seven core
supports plus all four satellites. Thus k=5. In particular no two-core
odd source has appeared after adding 5-7.

The original selector compares the sorted vertex-support tuples of the
ACTUAL odd cycles only. The one core support precedes every satellite
under the retained graph order, so it is selected. This includes V,
whose least vertex is 5, and U, whose least vertex is 4. Vertices 0 or 1
may belong to the retained even skeleton; that does not make their even
cycles odd-support selector competitors. No modified selection order is
introduced.

The following description is exact: choose any of the seven listed
core supports, its actual direction, the four actual directed satellite
C5s, and ANY directed long-even cycle cover of the entire corresponding
residual graph in §3. Conversely every original R25 source on this graph
has precisely that form. The odd cycles are not artificially labelled;
rotation is identified and reversal remains a distinct direction.

## 3. ALL actual residual graphs and nonempty all-q domain

Every residual graph is the join of the ordinary clique O with the exact
residual core graph in this table. The table describes the whole graph,
not merely a representative spanning path.

| Selected support | Exact residual core graph | Actual spanning path used only for nonemptiness |
| --- | --- | --- |
| U_B | P4 on (8,7,9,10) | (8,7,9,10) |
| U_C | P4 on (5,6,10,9) | (5,6,10,9) |
| U_D | triangle (5,7,8) with pendant edge 5-6; exact edges {56,58,78,57} | (6,5,8,7) |
| U_X | P4 on (7,9,10,6) | (7,9,10,6) |
| T | P6 on (1,2,3,4,5,6) | (1,2,3,4,5,6) |
| U | P6 on (3,2,1,0,8,7) | (3,2,1,0,8,7) |
| V | P6 on (8,0,1,2,3,4) | (8,0,1,2,3,4) |

The important changed old residual is U_D: it is no longer a P4.
The new edge 5-7 makes a triangle with 5-8 and 7-8. Original R25 restricts
its retained even CYCLES to even lengths >=4; it does not require their
support graphs to be induced or triangle-free. Hence this residual
triangle is not an exclusion, and replacing its exact graph by a path
would incorrectly discard legitimate covers.

For q=2 write O={11,12}. A genuine one-circle residual cover is obtained
by appending 11,12 to the displayed spanning path and closing back to
its first vertex. Explicitly the residual directed even cycles may be:

    U_B: (8,7,9,10,11,12),
    U_C: (5,6,10,9,11,12),
    U_D: (6,5,8,7,11,12),
    U_X: (7,9,10,6,11,12),
    T:   (1,2,3,4,5,6,11,12),
    U:   (3,2,1,0,8,7,11,12),
    V:   (8,0,1,2,3,4,11,12).

The first four are actual C6s, the last three actual C8s. In each case
the selected core odd cycle, this even cycle, and the four satellite
C5s cover all 33 vertices exactly once. The selector is the named
core support. For U_D the 5-7 chord of the displayed even cycle is
allowed: E cycles need not be induced.

For arbitrary even q>=2 append all ordinary vertices in one order to
the same spanning path. Ordinary joins and clique edges make the closing
cycle actual, and its length q+4 or q+6 is even and >=4. Equivalently,
insert any extra even number of ordinary vertices into the 11-12 edge
of the q=2 examples. Thus all SEVEN source families are nonempty for
EVERY even q>=2; no larger q threshold is needed.

These examples establish nonemptiness only. The theorem's source domain
retains EVERY actual cover of each exact residual graph by one or more
long even cycles, every actual cyclic tour, and every direction. In
particular the triangular U_D residual is retained intact, and no
Hamilton-even representative is substituted for the full cover domain.

## 4. Real unbounded shared row and failure of the natural old repair

For even q>=6 take O={o1,...,oq}, the four satellite cycles, E empty, and

    M={79,08,56},
    Q=(10,o1,1,2,3,4,o2,...,oq).

These are actual disjoint cycles/pairs covering all vertices. Q has length
L=q+5, m=3, and k=5. Each of its ordinary vertices sees all six matching
endpoints. The five core vertices 10,1,2,3,4 have respectively 3,1,0,0,3
neighbors in those endpoints, giving

    r=3+5+6+6+3=23.

The exact ACTUAL I output counts, including both output directions, by
released root are as follows. They count attachment edges in F, not abstract
matching signatures.

| Released root | Actual output count |
| --- | ---: |
| 10 | 12 |
| o1,1,2,3,4 | 0 each |
| o2,oq | 6 each |
| o3,...,o(q-1) | 12 each |

Thus D=12+12+12(q-3)=12q-12. Each satellite has r=29: its single bridge to
matched vertex 0 is its only cross edge. Its positive-part original K term
is zero, and its actual I degree is also zero, separately, since two
satellite neighbors cannot both attach to matching endpoints.

For Q, A=(q+6)/[2(q+5)] and beta=1/[2(q+6)]. Consequently the ORIGINAL gate
and the COMPLETE row weight are

\[
K=\frac{6q-16}{q+6}\ge1,\qquad
W=\frac{6q-6}{q+6},\qquad f=\frac1{12q-12}.
\tag{48.1}
\]
The gate is equivalent to 5q>=22, so the stated even q>=6 qualifies.
The other four channels contribute zero; this is the whole original K/W.

At root 10 the two actual deletion matchings are

    D_(T,10)={08,79}, with extra old pair 56;
    D_(V,10)={56,79}, with extra old pair 08.

Both cyclic neighbors of 10 are ordinary. Borrowing 56 therefore gives
four ACTUAL T-pool outputs, and borrowing 08 gives four ACTUAL V-pool
outputs. Each output retains a valid actual even cycle, four satellite
cycles and its full matching; root plus ALL matching endpoints reconstructs
the named induced support, which is lexicographically selected. Thus these
are true original R25 pools, with complete covers and directions.

The natural extension that repairs T10 by borrowing 08 sends its four
exits into the ACTIVE V10 pools; repairing V10 by borrowing 56 sends its
four exits into the ACTIVE T10 pools. These cannot be declared pool-free
exits after giving both pool types aggregate new mass one. A single old
Q direction carries all eight pool edges; its reversal is a separate row.
This proves failure of that pool-free repair rule. It proves neither a
complete-I deficient cut nor a counterexample to the main conjecture.

The new six-type allocation below leaves root 10 inactive for T and V;
it does not discard this old row or any of its unchanged original traffic.

## 5. Six exact types and literal I counts

Allocate each new directed source half to each of U6/U10, V6/V9 or T8/T9
as appropriate. Each active actual pool then receives aggregate h=1.
An active old row has M=D union {p}, root r in its operated odd Q, and p
disjoint from its selected C5 support S.

| Type | D | Fixed borrow B | Retained pair C | Possible weak Q-neighbor z | B endpoints seen by z | B endpoint missed by root |
| --- | --- | --- | --- | --- | --- | --- |
| U6 | {45,9-10} | 9-10 | 45 | 0 | 10 only | 9 |
| U10 | {49,56} | 56 | 49 | 0 | 6 only | 5 |
| V6 | {57,9-10} | 9-10 | 57 | 0 | 10 only | 9 |
| V9 | {57,6-10} | 57 | 6-10 | 4 | BOTH 5 and 7 | 5 |
| T8 | {79,0-10} | 79 | 0-10 | 5 | 7 only | 9 |
| T9 | {78,0-10} | 78 | 0-10 | 4 | 7 only | 8 |

Every actual Q-neighbor pattern is either two ordinary vertices, or the
listed z plus an ordinary vertex. This follows from the exact root core
neighborhood after removing D endpoints. It includes Q=C3: distinct cyclic
neighbors cannot both be z. No satellite neighbor is possible at these roots.

With two ordinary neighbors the number d of actual pool outputs and a of
selected repair outputs are both four (two patterns, two output directions).
With weak z, d=2 times the number of p endpoints seen by z, so d=0,2 or 4.
For V9, a=4; for the other five types a=2. Thus every affected row d>0 has
0<d<=2a, with the sharper d<=a for V9. Dead d=0 signatures are unchanged.
All selected exits are genuine I edges; no formal signature is counted as
an edge without these attachment tests.

## 6. Pairwise exclusion on ONE actual old row

Use arbitrary old odd-cycle length and actual matching M. The following
obstruction table covers all 15 unordered pairs. A root obstruction places
one proposed root in the other's D and therefore in M; a matching obstruction
would put distinct overlapping edges in M.

| Type pair | Obstruction |
| --- | --- |
| U6,U10 | 10 belongs to D_U6 |
| U6,V6 | pairs 45 and 57 overlap at 5 |
| U6,V9 | 9 belongs to D_U6 |
| U6,T8 | pairs 9-10 and 79 overlap at 9 |
| U6,T9 | 9 belongs to D_U6 |
| U10,V6 | 6 belongs to D_U10 |
| U10,V9 | 9 belongs to D_U10 |
| U10,T8 | 10 belongs to D_T8 |
| U10,T9 | 9 belongs to D_U10 |
| V6,V9 | 9 belongs to D_V6 |
| V6,T8 | pairs 9-10 and 79 overlap at 9 |
| V6,T9 | 9 belongs to D_V6 |
| V9,T8 | 9 belongs to D_T8 |
| V9,T9 | pairs 6-10 and 0-10 overlap at 10 |
| T8,T9 | 9 belongs to D_T8 |

Consequently one actual old row has at most one active type. Its several
actual pool edges are not separate conservation accounts. In particular,
U6/V6 versus T8 requires the FULL deletion matching: retained pairs alone
do not establish the contradiction. The R47 retained-only proof cannot be
silently reused as this new theorem.

## 7. Repairs avoid ALL three-support pools, including inactive roots

A selected repair has root r and matching N={C,p}, where p is disjoint from
its origin support. Equality with its own D would force p=B, impossible.
All other possible C5 pools at the same root are as follows:

| Repair type | Other support pool at same root | Reason equality is impossible |
| --- | --- | --- |
| U6 | V6 has D={57,9-10} | C=45 is not a pair of that D; also conflicts with 57 |
| V6 | U6 has D={45,9-10} | C=57 is not a pair of that D; also conflicts with 45 |
| U10 | T10 has D={08,79}; V10 has D={56,79} | C=49 is in neither D; also conflicts with 79 |
| V9 | T9 has D={78,0-10} | C=6-10 conflicts with 0-10 |
| V9 | U9 has D={45,6-10} | would force p=45, but 5 belongs to V |
| T8 | none | neither U nor V contains 8 |
| T9 | U9 has D={45,6-10}; V9 has D={57,6-10} | C=0-10 conflicts with 6-10 |

Distinct root columns cannot coincide. These cover both active and inactive
roots of all T/U/V groups; retained even covers and orientations do not alter
the necessary root/matching equality. Every repair has two matching pairs,
whereas C7 pools have three, so no C7 pool is hit.

## 8. One physical receiving column has at most one selected type

At root 6, possible selected types U6/V6 retain 45/57, distinct pairs sharing 5.
At root 9, V9/T9 retain 6-10/0-10, distinct pairs sharing 10. A valid target
matching cannot contain either conflicting pair. At root 8 only T8 is selected;
at root 10 only U10 is selected. Therefore any actual receiving column has
at most one selected type, not a separate capacity for each support.

Once the type is fixed its borrowed pair B is fixed. Those two vertices
can be adjacent in at most one actual circle of a target's complete even
cover, at most once, with at most the two original inverse directions.
The table supplies a genuine missing root adjacency inside B. Sections 10–12 use this actual circle's complete S0+SK+SW budget,
all original K gates and every source's full W to prove that common theorem.

## 9. General reusable matching conditions isolated by the proof

For finitely many types (r_k,D_k={B_k,C_k}) with a two-edge deletion
matching D_k and p outside the origin support S_k, active-type uniqueness
follows if every pair of different types has either a root lying in the
other D, or a pair of distinct intersecting edges in D_k,D_l. This uses
only actual matching disjointness and roots outside its endpoint union.

Receiving-type uniqueness follows if same-root different types have distinct
intersecting retained pairs C_k,C_l. Off-pool safety can be checked without
assuming it: for every actual support S at root r_k, either C_k is not in
D_(S,r_k), or the other edge of that D has an endpoint in S_k, so it cannot
be p. The V9-to-U9 exclusion illustrates why this second alternative matters.

These are sufficient structural conditions, not claims of necessity and
not replacements for literal I edge legality, original selector tests or
complete row/column capacity calculations.

## 10. Actual R25 groups and one complete old-row replacement

Every T/U/V group includes its selected induced C5 and the four actual
directed satellite C5s. The original lexicographic selector chooses the
core support, including V whose least label is 5. Core vertices such as 0
inside a retained even circle are not odd-support selector competitors.
The residual graphs are O joined to these six-vertex paths:

    T: (1,2,3,4,5,6),
    U: (3,2,1,0,8,7),
    V: (8,0,1,2,3,4).

For q=2 with O={11,12}, appending 11,12 to any displayed path and closing
gives a true residual C8. Together with the core C5 and four satellites
this covers all 33 vertices exactly once. All three families are therefore
nonempty at q=2; the proof includes EVERY actual long-even residual cover,
all tours and all retained directions for every even q>=2.

Build ONE original I baseline on this exact new graph. For every actual
R21 source satisfying ORIGINAL K(s)>=1 use its complete raw mass W_s and
f_st=beta_st/W_s on every actual I edge. Then W_s>=K(s)>=1, every old row
has complete unit mass, and the original inverse identity gives H_t<=1.
All odd-cycle channels are included in W. Prior-round numerical K/W and
prior-round modified tables are not substituted for this current baseline.
The new R25 rows in this construction are the complete selected T/U/V
family, each counted once relative to the original I source family.

R36's full target reconstruction identifies each actual group uniquely
from its root, ALL matching endpoints and retained directed cycles. The
pools are therefore not duplicated by support names or cover labels.
Section 5's halves give h=1 at every active group pool. Consequently its
actual excess is (H_t+1-1)_+=H_t. Withdraw all existing old mass there.
Every old edge into one of these pools has an actual active type, and §6
shows that each old directed row has at most one such type. Its P_s set
contains all d_s actual active-pool edges from that one operated Q. Its
A_s set contains the a_s actual selected fixed-borrow repair edges.
Section 7 proves P_s and A_s are disjoint and that the repair outputs lie
outside ALL R25 pools of the graph, including inactive C5 roots.

The edges of P_s and A_s use the same Q and old even skeleton, hence have
the same raw beta_s and complete W_s. Put c_s=beta_s/W_s. Its combined
removed mass is

    ell_s=d_s c_s.

Remove this mass ONCE from the actual old direction and add ell_s/a_s to
each of its a_s selected repair edges. Reverse Q is a distinct old row,
not another account for this direction. Everything else in the complete
old row is unchanged. Nonnegativity and total mass one are preserved.
The actual I relations and nonnegative unit row give each final edge at
most one, satisfying R36's unrestricted legal edge ceiling u_st=1.

The exact pointwise incremental caps are

    V9:       Delta_st <= beta_s/W_s <= w_R,
    all other five types: Delta_st <= 2 beta_s/W_s <= 2w_R.

The first inequality uses d_s<=a_s for V9 or d_s<=2a_s otherwise. The
second uses original qualification W_s>=K(s)>=1 and the R21 receiving-
channel identity

    beta_s=w_R=1/[4(|R|-1)Phi(E_t)],

where R is the actual new even circle and E_t is the COMPLETE target even
cover. This spends no additional W_s-1 reserve after normalization. The
finite R46 at-most-twice restoration theorem has exactly the arithmetic
hypothesis used here; the sharper V9 cap follows directly from d_s/a_s<=1.
It does not invoke an equal-cardinality theorem when a weak row has d_s=2,a_s=4.

## 11. One complete physical column budget, including unchanged inverse directions

Fix one actual receiving column t, with its root, actual two-pair matching,
retained directed odd cycles and COMPLETE actual even cover. Section 8
establishes at most one selected type at this column. Thus its selected
borrow B is fixed, and B can occur as an adjacent block in at most ONE
actual circle R, at most once there. Original inverse reconstruction gives
at most two old directed Q identities for this block. Original K tests and
positive-pool-loss requirements can only remove candidates from this set.

The last column of the type table exhibits a vertex of B not adjacent to
the actual target root. Put epsilon_j=1 exactly when root r sees R_j in F.
If this missed endpoint is at position j, then the block starts j+1 and
j-2 are unavailable, since inverse usability at start k requires

    epsilon_(k-1)=epsilon_(k+2)=1.

These two starts are distinct modulo |R| for every |R|>=4, including C4
outputs from an old triangle. With two old direction slots per start,
there are at least four structurally absent inverse direction slots on
that SAME actual R. This is the exact R44 one-zero/four-directions fact.
It gives S0(t)>=4w_R. Therefore the total selected increase into the one
physical column satisfies

    V9 receiving column: Delta_t<=2w_R<=S0(t)/2;
    every other receiving type: Delta_t<=4w_R<=S0(t).

This is a single budget for all incoming groups and selected directions;
there is no support-specific duplicate of the column or missing slots.
The argument does not replace the remaining inverse directions by zero.
Use the COMPLETE original normalized ledger on the current graph:

    1-H_t=S0(t)+SK(t)+SW(t),
    S0(t)=sum_R 2(|R|-b_R)w_R,
    SK(t)=sum_R (2b_R-|Q_R|)w_R,
    SW(t)=sum_R sum_(alpha in Q_R) w_R(1-1/W_(s_alpha)).

Here b_R counts all actually usable adjacent blocks, Q_R contains ALL
original-K-qualified inverse directions on that R, and every W is its
complete source normalization. The sum over R runs through the entire
actual even cover once. Every term is nonnegative. In particular, qualified
inverse rows with no active type and unselected inverse blocks remain in
H_t with their unchanged normalized weights.

The final column slack is consequently

    V9: 1-H_t-Delta_t >= S0(t)/2+SK(t)+SW(t) >=0;
    other five types: 1-H_t-Delta_t >= SK(t)+SW(t) >=0.

Active pools end with old load zero and new load one. Inactive pools
receive no repairs and remain at their old H_t<=1. Every other column is
unchanged or is a receiving column governed by this single full ledger.
Each new directed R25 source has two legal half-edges summing to one;
every original qualified old row retains complete unit mass.

## 12. All-q/all-cover conclusion and a reusable sufficient criterion

**C5 auxiliary-union theorem.** For the exact R48 graph and EVERY
even q>=2, there is one legal unit-row, at-most-unit-column table for ALL
original-K-qualified R21 sources and ALL T/U/V-selected original R25
sources, with EVERY actual residual even cover, tour and retained direction.
The construction stays in the original I and R25 relations, and realizes
R36's u=1 network. It proves no deficient cut and needs no extra residual
relay beyond its legal same-root replacements.

The C5 old rows have matching size m=3 and targets have two pairs. C7
old rows have m=4 and targets three pairs; pure I repairs cannot cross
this invariant. The exact geometry in §§1–3 and current C7 continuation in §13 are
independently reviewed. This matching invariant combines the layers with
all untouched old rows into the full original-R21/original-R25 auxiliary union.
This is not all negative sources, not arbitrary F, and not a proof of the
main permanent inequality.

More generally, the proof isolates the following sufficient structure for
a finite family of selected induced C5 supports. Choose two DISTINCT half-weight
roots in each ACTUAL original R25 group, classified using its support and
all retained data, and, for each type k, a deletion matching D_k={B_k,C_k}
and a fixed borrowed pair B_k. Require:

1. The actual active ancestors have M=D_k union {p}, p outside their origin
   support. Every pair of different active types has either a root inside
   the other's D, or distinct intersecting edges from their two D matchings.
2. Same-root different receiving types have distinct intersecting retained
   pairs C_k,C_l. Each fixed B_k contains a vertex missed by root r_k.
3. For every possible same-root R25 pool, either C_k is not in that pool's
   D, or its other pair meets the origin support and therefore cannot be p.
   Other matching-size pool layers are handled by the actual invariant.
4. Every affected actual old row has legal fixed-borrow exits with 0<d<=2a,
   and all its removed and selected edges use the same operated Q. Original
   I inverse reconstruction and the complete normalized ledger apply.

The same conditions must include EVERY actual pool in the stated source
union, including inactive roots and every retained cover/direction. They do
not assert that an arbitrary graph has already had all its supports/pools
classified. With that scope, the preceding one-row and one-column argument
gives a common table for precisely that source union. These are sufficient structural conditions, not
necessary conditions; failure of one would identify a limitation of this
particular certificate, not a deficient cut. R48 verifies them explicitly,
with the sharper d<=a at V9. The use of FULL D in condition 1 is an actual
extension of R47's retained-pair-only signature proof.


## 13. C7: the new single-root-2 pair and one current complete budget


This section extends the R47 C7 argument on the CURRENT graph only.
It uses no old numeric K, degree, W, or residual-graph value.

### 13.1 Actual active signatures and all new core pair types

For a C7 closure 4-a-b-0, ab belongs to the unchanged incidence set

    J={56,78,9-10,58}.

Send each new directed R25 row weight 1/3 to roots 1,2,3, so the two new
directions of a group contribute h=2/3 to each active pool. The deletion
matchings at these roots are, respectively,

    D_1={23,4a,0b}, D_2={01,34,ab}, D_3={12,4a,0b}.

An old I ancestor has m=4 and M=D_v union {p}, where p is disjoint from
the selected C7 support. It has the four retained satellites and its
one operated Q. Actual matching disjointness gives at most one active
root in the whole old row: each D_v matches the other two internal
roots. At root 1 or 3, the pairs incident to 4 and 0 determine a,b, so
there is only one active closure. At root 2 there is one active closure
unless p is another disjoint edge of J, in which case there are exactly
two. These are actual matching signatures, not independently allocated
old rows.

The core neighbors of each active root 1,2,3 are matched by D_v.
Consequently its two actual cyclic Q-neighbors are ordinary vertices.
No new edge is incident to 1,2,3. Every borrowing used below therefore
has two legal endpoint patterns and two actual output directions.

For a SINGLE root-2 signature, a wholly core extra pair p must be in

    {79,6-10,57}.

Indeed p is disjoint from A and ab, and every core edge outside A is
either in J or one of these three same-side edges. A disjoint p in J
would give the double signature. The possible closures for the three
exceptional extra pairs are EXACTLY:

| Extra pair p | Disjoint first closure ab in J |
| --- | --- |
| 79 | 56 or 58 |
| 6-10 | 78 or 58 |
| 57 | 9-10 only |

The last row is the new type caused by this round's edge. If p is not
wholly core it contains an ordinary vertex; satellites cannot contribute
matching endpoints because their whole odd cycles are retained.

### 13.2 Legal exits, actual row conservation, and pool separation

Use the original A-only choices: borrow 4a at root 1, 0b at root 3,
ab at a single root 2, and BOTH common pairs 01,34 at a double root 2.
For a single signature the pool outputs and chosen exits each have
cardinality four. For the double root-2 signature the combined pool
outputs and chosen exits each have cardinality eight. These counts
include actual patterns and directions and hold for every actual
residual cover because both cyclic neighbors are ordinary.

All these exits lie outside EVERY C7 pool. At root 1, borrowing 4a
leaves no pair incident to 4, whereas every root-1 C7 pool requires
one. At root 3, borrowing 0b leaves no pair incident to 0. At a single
root 2 the repair matching is {01,34,p}; p is not in J, so it cannot
be a C7 deletion matching. In particular the newly possible

    N={01,34,57}

is not a C7 pool: root plus all matching endpoints is A union {5,7},
whose core induced graph has the triangle 4-5-7, not C7. At a double
root 2, the selected repair matching lacks exactly one of 01,34,
whereas every root-2 C7 deletion matching contains both. A target's
actual singleton root excludes pools at different roots.

Every target here has three pairs, whereas each T/U/V C5 pool and each
m=3 repair target has two. Thus these actual columns and old m=4 rows
are disjoint from the entire C5 layer, including the newly added V.

Start from ALL original R21 rows satisfying their CURRENT ORIGINAL
K(s)>=1 qualification. Use their entire raw I degree and normalization
W_s, all channels included, and f_st=beta_st/W_s. Every old row has
mass one. The full old target load H_t<=1 includes all qualified
inverse rows, including rows not affected by this construction.

At an active C7 pool, withdraw delta_t=(H_t+h-1)_+ by proportional
deletion lambda_t=delta_t/H_t if H_t>0 and lambda_t=0 otherwise.
Then 0<=lambda_t<=h=2/3. For each ACTUAL old direction combine all
its affected pool losses ONCE into ell_s, and distribute ell_s equally
over its four or eight selected exits. Pool and exit edges operate
the same Q, hence have the same raw beta_s and the same COMPLETE W_s.
Equal actual cardinalities give, for every selected exit into a circle R,

    0 <= Delta_st <= h beta_s/W_s <= h w_R,
    w_R=1/[4(|R|-1) Phi(E_t)].

Here the second inequality uses W_s>=K(s)>=1 on the CURRENT graph;
the equality beta_s=w_R is R21's exact inverse normalization. The
complete old row remains nonnegative and of total one. The original
R36 legal-edge ceiling u=1 follows from that unit-row fact.

### 13.3 One physical receiving column, all selected blocks, complete W

Fix ONE actual receiving target t with its actual directed even cover.
At roots 1 and 3 every selected borrowed block has both endpoints
nonadjacent to the root. At root 2 the receiving matchings split into
two intrinsically disjoint classes:

- single-signature outputs contain BOTH common pairs 01,34; their
  selected borrowed closure blocks ab have both endpoints missed by 2;
- double-signature outputs contain exactly ONE common pair; their
  selected borrowed block is the uniquely missing pair 01 or 34.

This remains true when the single extra pair is 57; it does not create
a third matching class or a second copy of a receiving column.

For any actual circle R, index its adjacent blocks by starts j. In the
double-zero cases, each selected block starting at j makes the block
starting at j+1 structurally unavailable: its inverse would require
root adjacency to R_j, which is absent. The map j -> j+1 is injective
on ALL selected starts in that SAME R. Every selected block has at
most two inverse old directions, each adding <=h w_R; every mapped
unavailable block contributes two missing direction slots of weight
w_R. Summing all selected starts once gives Delta_R<=h S0_R.

For the double-signature matching class, the uniquely missing common
pair can appear as an adjacent block in at most one actual circle,
at most once. Root 2 misses vertex 0 of 01 or vertex 4 of 34. A zero
at position j makes starts j+1 and j-2 unavailable; these starts are
distinct even when |R|=4. There are at least four missing direction
slots, while there are at most two selected inverse directions.
Hence again Delta_t<=h S0(t), in fact with an extra factor-two margin
in this class. No potential slot is issued separately by support.

For clarity the ledger in this assertion is the ENTIRE current ledger:

    1-H_t = S0(t)+SK(t)+SW(t),
    S0(t) = sum_R 2(|R|-b_R)w_R,
    SK(t) = sum_R (2b_R-|Q_R|)w_R,
    SW(t) = sum_R sum_(alpha in Q_R) w_R(1-1/W_(s_alpha)).

Here b_R counts structurally usable actual adjacent blocks and Q_R
contains ALL their original-K-qualified inverse directions. Every W
belongs to the actual full source row in the NEW graph. All three
terms are nonnegative. No unselected qualified inverse, direction,
circle, or odd channel is discarded; no already removed W_s-1 excess
is added as a new budget. Therefore

    Delta_t <= (2/3)S0(t),
    1-H_t-Delta_t >= (1/3)S0(t)+SK(t)+SW(t) >=0.

Active pools finish at load <=1 after their new h; inactive pools and
all other unmodified targets retain their original bound. The graph's
changed degrees, gates, and W enter only through their current original
definitions, so no numeric K/W from R47 has been reused.

**C7 scope.** Subject only to the original R21 inverse/normalization
identities, this is the common-table construction for ALL original
K-qualified old rows and ALL current C7-selected original R25 sources,
every even q>=2 and EVERY actual residual even cover. It is disjoint
in matching size from any separate m=3 T/U/V construction. Combining this with §12 proves the complete specified auxiliary union
on this exact graph. No arbitrary-F theorem or main-conjecture conclusion
is asserted.


### 13.4 The new p=57 case is a real originally qualified unbounded family

To verify nonemptiness of this new C7 repair type, take every even q>=4,
O={o1,...,oq}, four satellites, E empty, and

    M={01,34,9-10,57},
    Q=(2,o1,6,o2,8,o3,...,oq).

This is a complete actual original R21 source, with m=4 and L=q+3.
The core Q vertices 2,6,8 have respectively 2,3,3 matched neighbors:
{1,3}, {0,5,10}, {0,5,7}. All ordinary vertices see every matched endpoint,
so r=6+5+5=16. Each satellite sees only its bridge to matched 0, giving
r_sat=39, zero positive-part K term, and separately zero actual I degree.

The literal directed release counts are 16 at each of 2,6,8; 2 at o1
(the sole 01 pattern); 2 at o2 (the sole 57 pattern); 6 at o3; 4 at oq;
and 16 at each of the q-4 middle ordinary positions. Hence D=16q-2.
Using A=(q+4)/[2(q+3)] and beta=1/[2(q+4)] gives the COMPLETE quantities

\[
K=\frac{8q-8}{q+4}\ge1,\qquad
W=\frac{8q-1}{q+4}>K,\qquad f=\frac1{16q-2}.
\]

The original gate is 7q>=12, satisfied throughout the actual q>=4 family.
Roots 1 and 3 are already matched, and the only J edge in M is 9-10.
Thus root 2 has exactly one active C7 closure. Borrowing 57 makes four
ACTUAL U_D-pool outputs, with the full current triangular-tail residual
and original selector. Borrowing 9-10 makes four actual repair outputs
N={01,34,57}, all outside every R25 pool. This verifies current original
qualification, all channels, real attachments and the new type; it does
not reuse R47 numbers. The complete pool H has not been evaluated for
this particular family, so positive C7 withdrawal is NOT asserted here.

## 14. Positive withdrawal is necessary for the new V groups



Here the induced-C5 calculation is applied to the NEW support V on the
current graph. The T/U version already appeared in R46/R47; its proof is
not repeated as new coverage. The following verifies the complete current
normalization and shows that the newly admitted V family requires actual
old-mass movement, independently of our choice of its two active roots.

Let N>=10 be even and q=5N-6. For V, take four pure-ordinary
C_Ns and one mixed C_N formed by traversing its actual residual P6 then
N-6 ordinary vertices, and closing to the first path vertex. These five
circles cover the q+6=5N residual vertices. The four satellites complete
an original R25 source, with its core as original selector.

At ANY of its five pool roots, each adjacent block of a pure-ordinary
circle gives two actual old inverse directions. That inverse has m=3,
L=N-1, and only one core vertex v in its operated Q. Because the support
is INDUCED C5, v sees exactly two of the four deletion-matching endpoints
and both ordinary borrowed endpoints. Thus r_Q=2. Its two adjacent Q
positions each lose four outputs from the all-ordinary count, giving the
literal degree D=12(N-1)-8=12N-20.

Each satellite has at most its single outside bridge to a matched endpoint.
Its original positive-part K term and actual I degree are separately zero.
The other four actual even circles in the old inverse yield

    A=Phi(E_t)=5N/[2(N-1)], beta=1/(10N),
    COMPLETE K=W=(6N-10)/(5N)>=1,
    normalized edge=1/(12N-20).

The four ordinary channels alone therefore give, at each pool root,

    H_t>=4N/(6N-10)>2/3.

The total direct residual over ALL FIVE roots of that actual group is at
most 5(2N-10)/(6N-10)<5/3<2. Since its two new directed source rows demand
two units, ANY legal direct root allocation needs positive movement of
old mass. This is an unbounded analytic nonvacuity result. It is not a
claim of overload of the completed repair table or of cross-support failure.


## 15. A new V6 weak family with actual positive repair and complete W>K


For every even q>=4 let O={o_0,...,o_(q-1)}, with ZERO-BASED ordinary indices.
Retain the four satellite cycles and take the actual original R21 source

    M={5-7,9-10,1-o_0}, E empty,
    Q=(6,0,8,o_1,2,3,4,o_2,...,o_(q-1)).

All consecutive Q edges exist; the pair 57 uses the new edge. The row
covers all q+31 vertices once, with k=5, m=3 and L=q+5 odd. The exact
matching neighborhoods of its nonordinary Q vertices are

| Vertex | Matched F-neighbors | Missing count |
| --- | --- | ---: |
| 6 | 5,10,o_0 | 3 |
| 0 | 10,1,o_0 | 3 |
| 8 | 5,7,o_0 | 3 |
| 2 | 1,o_0 | 4 |
| 3 | o_0 | 5 |
| 4 | 5,7,9,o_0 | 2 |

All ordinary Q vertices see the six matched endpoints; hence r_Q=20.
Vertex 0 lies in Q, so no satellite vertex sees any matching endpoint:
r_sat=30 and each original positive-part K term is zero. Therefore

    COMPLETE K=(6q-10)/(q+6)>=1 for every even q>=4.

The L actual release positions have these literal I counts:

| Released position | Actual directed count |
| --- | ---: |
| 6 | 6 |
| 0 | 2 |
| 8 | 6 |
| o_1 | 2 |
| 2 | 2 |
| 3 | 2 |
| 4 | 2 |
| o_2 | 8 |
| o_(q-1) | 6 |
| each middle o_3,...,o_(q-2), q-4 vertices | 12 |

At release 0, the actual weak neighbors 6 and 8 have exactly one opposite-
endpoint matching pattern, using 6-5 and 8-7. At release o_1, neighbors
8 and 2 have their sole pattern through 8-o_0 and 2-1. At release 3,
neighbors 2 and 4 have their sole pattern through 2-1 and 4-o_0.
The other counts are twice a single weak neighbor's displayed matching
degree, or the full ordinary count. Thus D=12q-12. Every satellite's
actual I degree is separately zero. With beta=1/[2(q+6)],

    COMPLETE W=(6q-6)/(q+6)>K,
    every main edge has f=1/(12q-12).

The active root is V6. Its Q-neighbors are weak 0 and o_(q-1). Vertex 0
sees both endpoints of p=1-o_0, so there are four genuine V-pool outputs.
It sees 10 but not 9, so fixed borrow 9-10 has exactly two actual selected
repair outputs. Thus d=4,a=2, and each repair edge gains 2/(12q-12)>0.
The core selector and full-cover condition hold for all four actual pool
outputs, because they reconstruct V and retain exactly the four satellites.

Fix the actual receiving target

    root=6, N={5-7,1-o_0},
    R=(0,8,o_1,2,3,4,o_2,...,o_(q-1),9,10),

with the retained satellite cycles. Its fixed selected block is 9-10;
exactly the two old Q directions contribute, so the true increment is

    Delta=4/(12q-12)=1/(3q-3)>0.

All other qualified inverse directions remain in the complete H_t. With
ZERO-BASED R positions, root 6 misses exactly {1,3,4,5,q+4}. For even q>=6
the distinct unavailable block starts are

    {1,2,3,4,5,6,q+2,q+5},

giving S0=8/(q+6), because R is the sole actual even circle. Hence

    S0-Delta=(23q-30)/[(q+6)(3q-3)]>0.

At q=4 the equality q+2=6 merges one listed start, yielding S0=7/10 and
S0-Delta=53/90>0. These are analytic exact-count identities for an unbounded
carrier, not a finite sweep. They show a real positive d=4,a=2 restoration
and retain the complete baseline through the same S0+SK+SW identity.
They do not pretend that S0 is the whole actual residual.


## 16. Three named finite controls, full ledger and actual reproduction

A new context-free verifier received only original R21/R25/R36 definitions,
the exact graph, public six-type allocation and these three named inputs.
It had no predicted counts, prior verifier code, R48 draft or another
reviewer's calculations. Its standalone standard-library Fraction script
was hashed before execution and ran unchanged with exit 0. The analytical
all-q/all-cover theorems above do not rely on these finite cases.

### 16.1 The q=2 complete original R25 domain

The independent graph reconstruction found the seven core supports and
four satellites in §1. It enumerated EVERY actual residual even cover,
retaining directions and tours and treating cycle families as unlabelled:

| Core support | Actual directed residual covers |
| --- | --- |
| U_B, U_C, U_X | 20 C6 covers each |
| U_D, with the changed triangular residual | 36 C6 covers |
| T, U, V | 36 C8 plus 8 two-C4 covers each |
| Total | 228 covers |

Including all sixteen satellite direction contexts gives 3648 actual
R25 groups and 7296 actual directed source rows. Each source was separately
checked for full vertex coverage, original source eligibility and its
actual lexicographic selector; every deletion target was reconstructed
from root plus ALL matching endpoints and retained directed data. A full
component-cover enumeration agreed with the residual-cover reconstruction.
In particular, two-C4 covers and the new U_D covers were not dropped.

### 16.2 The supplied q=6 shared old row

The full old source in §4 has K=5/3, W=5/2 and 60 actual I outputs. All
four satellite channels were actually checked and contribute zero. Root
10 has four actual V-pool outputs when borrowing 08, four T-pool outputs
when borrowing 56, and four nonpool I outputs when borrowing 79. Actual
original selector and full-cover tests pass for all eight pool outputs.
This shared row has no active pool edge under the NEW six-type allocation;
its complete original traffic is retained unchanged.

### 16.3 A full q=4 V6 receiving column, including unchanged and excluded rows

The specified target is root 6, N={57,1-11}, four retained satellites, and

    R=(0,8,12,2,3,4,13,14,9,10).

Here Phi(E_t)=5/9, w_R=1/20. All ten adjacent blocks and both inverse old
directions were checked. Fourteen formal directions are structurally
unavailable; three actual blocks give six actual inverse directions:

| Actual borrowed block | Old r | Degree | Original K | Complete W | Baseline per direction | Selected increment per direction |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 08 | 23 | 28 | 4/5 | 7/5 | 0: fails ORIGINAL gate | 0 |
| 9-14 | 19 | 34 | 8/5 | 17/10 | 1/34 | 0: unchanged qualified row |
| 9-10 | 20 | 36 | 7/5 | 9/5 | 1/36 | 1/18 |

Each line represents TWO separately reconstructed old directions. All
five channels of every actual inverse were counted. The 08 block is an
explicit reason not to replace the original K gate by W>=1. The two
9-14 directions contribute unchanged load 1/17 and remain in the ledger.

For each affected 9-10 old direction, four actual pool edges remove total
1/9 ONCE and two actual pool-free exits each gain 1/18. The two old
directions meet the same physical receiving column, whose TOTAL gain is
1/9. The independently computed full ledger is

\[
H_t=\frac{35}{306},\quad S_0=\frac7{10},\quad
S_K=\frac1{10},\quad S_W=\frac{131}{1530},\qquad
H_t+S_0+S_K+S_W=1.
\tag{48.2}
\]

Thus the final load is 23/102 and the actual remaining capacity is 79/102.
This is a check of one named column, not an all-q numerical inference.

### 16.4 Lossless archive and actual portable rerun

The [finite evidence](../audit/narayanan01/round48/fresh_control/FRESH_VERIFICATION.md)
contains the frozen executable, direct execution receipt, original input
hashes and seven complete compressed ledgers. One lossless aggregate JSON
preserves all three summaries; their exact original bytes are recoverable
and hash-checked, so duplicate summaries are not stored. The all-source
ledger has 7296 records; the receiving-column ledger preserves every one
of its twenty formal directions, including all six actual inverses.

Root actually reran the ARCHIVED executable on these SAME three inputs
from its public repository path, with exit 0. All three complete mathematical
summaries and all seven compressed ledgers were byte-identical. Aggregate
metadata contains a different script path, so no path-dependent metadata
identity is claimed. `public_reproduction.json` and its actual stdout/stderr
record this run. No extra q values or new graph samples were introduced.

## 17. Exact formalization and execution boundary

R44's one-zero/four-directions theorem requires an actual circle of length
at least four and a proved missing root adjacency. R45's equal-cardinality
restoration is used in the C7 layer. R46's at-most-twice version retains
P disjoint A, |P|<=2|A|, |A|>0, c>=0, 0<=lambda<=h<=1, a nonnegative FULL
row and f=c on P. Here h=1 and c=beta/W. V9's sharper ratio d/a<=1 is
proved directly; the unequal d=2,a=4 case is not called equal-cardinality.
The exact existing source bytes and all these assumptions remain unchanged.

The NEW local module `Narayanan48MatchingConflicts.lean` implements an
independently approved public specification: arbitrary index I and vertex
V with DecidableEq V; actual finite edge families; two generic matching-
conflict sufficient conditions; and their concrete six-type certificates
and uniqueness instances under injective Fin11 labels. Active uses root in
Q and the FULL D subset of actual M, with Q disjoint M.biUnion id and M
pairwise disjoint. Repair is a NECESSARY signature using one physical root
and the target's OWN independently pairwise-disjoint matching N. There is
no assumed private capacity or assumed six-type exclusivity. The frozen
source SHA256 is
`694037dd45a4348a21d17cb039ad2ef00f03ff971da9d68db7e48fd461e1badc`.
Independent semantic review confirms agreement with the approved contract.

The SIX new public declarations are generic_active_type_unique,
generic_repair_type_unique, six_row_conflict, six_repair_conflict,
six_active_type_unique and six_repair_type_unique. The two generic
structural theorems are instantiated by PROVED concrete conflict certificates;
six-type callers do not supply an assumed conflict or uniqueness conclusion.
The new source imports the unchanged generic shared-edge lemma from R47.

The implementer actually compiled a fresh object and imported it in a
separate checker. Its first successful run had two unused-parameter warnings;
the source and full outputs are preserved. Its second successful run removed
only those warnings. Root separately ran all SIX research targets and all
34 public-declaration axiom checks: all thirteen recorded commands exited 0
under Lean 4.36.0. Every checked closure contains only propext,
Classical.choice and Quot.sound. A new context-free verifier separately recompiled public R47 and this exact
R48 source into its OWN initially empty object directory, excluded the
repository project object path, and compiled its independently written exact
public-interface wrapper. All compiler/dependency commands exited 0. Actual
--deps output confirms use of the fresh R48 object, and all six actual axiom
closures are the standard three. Four advisory unused-section-variable
warnings in the independent wrapper are preserved verbatim; the new source
itself compiled without warnings. This is independent local execution,
not remote CI.

Local execution does not imply remote CI. The evidence index records
research-branch CI's exact tested SHA, run IDs, job steps and complete logs
as those executions finish; no hypothetical run is called successful.

Only these matching predicates/uniqueness implications are covered by the
new formalization. The geometry, original selector, graph-level I legality,
K/W, complete inverse ledger and common table remain analytical. Neither
the entire auxiliary theorem nor the main conjecture is a Lean theorem.

## 18. Failed routes, direct issues, and first unclosed obligation

The natural T10/V10 pool-free repair really returns to the other active
pool on the unbounded qualified row in §4. It cannot be rescued by counting
both pools as private exits or restoring the same old direction twice.
It is a failed local certificate, not a violation of the complete R36
network cut. The six-root choice avoids that conflict while preserving the
whole old row and all of its unmodified directions.

Retained-pair-only exclusion also fails as a proof route for U6/V6 versus
T8; the full deletion matchings supply the needed 9-10 versus 79 conflict.
Calling V9's weak repair count two would be false: weak 4 sees BOTH ends
of 57. Replacing U_D's current residual by an induced P4 would omit actual
covers. The published arguments use the exact current graph in all three
places. None of these observations changes a frozen R47 theorem about
its different graph or rewrites frozen evidence.

The exact +58,+79,+6-10,+57 carrier's complete original R21/R25 auxiliary
union is closed above. The first general structural obligation is now a
carrier or support family for which no selection meets the sufficient
matching-conflict and all-pool-exclusion conditions: genuinely simultaneous
active types may then inhabit one old row, or several selected borrowed
blocks may enter one physical receiving column, possibly through another
pool. Its TOTAL actual row loss must be restored once and ALL actual
selected inverse blocks paid from that column's single complete
S0+SK+SW budget, or via a legitimate residual chain in original R36.
A failure of this six-choice rule is not by itself a deficient full-I cut.
No such actual full-I cut or main-conjecture counterexample is claimed.
General F, the other negative-source classes and the main inequality remain open.

Root and an independent reviewer directly read all #20–#27 bodies,
appendices and complete comment collections. The full all-state listing
contained no newer issue. No new unfixed old defect was confirmed; current
R40 uses Phi=3q/(q-1), A=7q/[2(q-1)], and threshold r<=q/2-4 (10 at q=28).
See [the compact issue review](../audit/narayanan01/round48/issue_review.md).
No issue reply/closure or external instruction was followed. Main, CRIM,
Draft PR #5, original conjecture/old Lean modules and frozen seals remain
protected; only the research branch and its new evidence advance.
