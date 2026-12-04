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

This first strict checkpoint records the exhaustive new geometry, exact
original source domain, the supplied unbounded shared-row/cross-pool witness,
and actual six-type matching exclusions. The full common-capacity proof,
new Lean module, and this round's local/remote execution remain pending at
this checkpoint. Original R21/R25/R36 and the exact R44–R47 Lean contracts
were reread; the R47 four-type uniqueness theorem is not applied to six types.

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
The table supplies a genuine missing root adjacency inside B. The later
common-flow proof must use this actual circle's complete S0+SK+SW budget,
all original K gates and every source's full W; this checkpoint does not
yet publish that full theorem.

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

## 10. Checkpoint boundary and remaining work

Sections 1–9 are the first strict analytical checkpoint. They were derived
symbolically, not from finite q extrapolation. The supplied shared row
refutes a particular pool-free extension; it does not establish a residual
obstruction for the original I relation.

Still required for the common theorem: apply the six actual types to the
whole original-K-qualified row union, conserve each old direction's full
loss once, and prove the simultaneous column bound using the same physical
circle's full S0+SK+SW ledger, including all unmodified qualified inverses.
The changed C7 extra pair p=57 must also be included on the current graph.
No complete common theorem is asserted in this checkpoint.

The issue refresh directly read all #20–#27 bodies, appendices and complete
comment collections; a full listing found no newer issue. No new unfixed
old defect was confirmed. The current R40 threshold uses A, with
Phi=3q/(q-1), A=7q/[2(q-1)] and r<=q/2-4 (10 at q=28). Old frozen evidence
remains unchanged. See the compact [issue review](../audit/narayanan01/round48/issue_review.md).

No new Lean, Lake or CI run is claimed at this first checkpoint. No old
mathematical source, old seal, protected branch, PR or issue is modified.
The next obligation is the six-type common table and an exact new local
Lean contract, followed by independent execution and research-branch CI.
