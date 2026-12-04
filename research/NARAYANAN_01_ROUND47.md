# ROUND47 — two C5 supports on one matching layer

Date: 2026-12-04 (UTC+8). Initial actual local/remote HEAD:
`9bc3a099ed1c1eeab9f0569287d603d32688cc92`.
Research branch only: `narayanan-01-20261201`.

Fixed target: for every n>=1 and simple undirected G, with symmetric 0/1
I+Adj(G), prove per(I+Adj(G))>=H(G). Here H counts directed Hamilton
vertex orderings, reversal separately, with no closing-edge requirement;
F is the complement. **The main conjecture remains OPEN.**

This FIRST strict checkpoint proves the exact induced-long-odd classification,
original full R25 source domains/selector, and a true shared old-row family
on the R46 graph with ONLY edge 6-10 added. It precedes the common-flow
continuation. Original definitions are [R21](NARAYANAN_01_ROUND21.md),
[R25](NARAYANAN_01_ROUND25.md), [R36](NARAYANAN_01_ROUND36.md).
R44 missing-direction and R45/R46 row-restoration hypotheses are unchanged.
No graph-order sweep, new Lean compilation or new CI execution is claimed
for this checkpoint. See [evidence](../audit/narayanan01/round47/README.md).

## 1. Exact graph and COMPLETE long-odd support classification

Start with A=(0,1,2,3,4), closures 4-5-6-0, 4-7-8-0,4-9-10-0, and
EXACTLY the extra core edges 5-8,7-9,6-10. O is a clique of even size
q>=2, completely joined to all eleven core vertices. There are four
vertex-disjoint induced C5 satellites, each joined only by one bridge to
0. All parts are disjoint. Retain core-before-satellite vertex order and
0<1<...<10 in the core. Thus F is connected and has q+31 vertices.

**Exact support lemma.** Induced odd cycles of length at least five are
exactly the four satellite C5s, the four C7s

    U_B=A union {5,6}, U_C=A union {7,8},
    U_D=A union {9,10}, U_X=A union {5,8},

and exactly TWO core C5s

    T=(0,8,7,9,10), U=(4,5,6,10,9).

There is no other induced long odd length. Ambient triangles are present;
the lemma and the original R25 source restriction do not prohibit them.

Proof. No cycle can cross a satellite bridge. Within core union O, an
ordinary vertex in any cycle of length at least four creates a chord,
since it is adjacent to every other vertex there. Satellite-internal
cycles are exactly their C5s. It remains to classify core induced cycles.

If a core cycle contains 1,2 or 3, their degree-two property forces the
whole path A. Its complementary induced path from 0 to 4 avoids those
three vertices. It cannot use 7-9: both ends see 4, so at least one such
edge is a chord (or the path revisits endpoint 4). Similarly it cannot
use 6-10 because both ends see 0. Delete these two forbidden edges.
The remaining complementary graph has the old bipartite incidence
J={56,78,9-10,58}, with 4 joined to {5,7,9} and 0 to {6,8,10}.
An induced 0-to-4 path is necessarily 0-c-b-4 with bc in J: a later C
vertex would be a chord to 0 and an earlier B vertex a chord to 4.
Thus exactly the four listed C7s occur in this case. Neither new
same-side edge has both ends on any one of these four supports, so each
remains induced.

Now avoid 1,2,3. Removing 7-9 and 6-10 leaves the bipartition
{0,5,7,9}/{4,6,8,10}, so an odd cycle must use at least one of those
two edges. A long induced cycle using 7-9 cannot also contain 4, because
4-7-9 is a triangle; likewise one using 6-10 cannot contain 0.

If it uses BOTH same-side edges, it avoids 0 and 4. The entire induced
graph on the six remaining vertices is the chordless EVEN circle
(5,6,10,9,7,8), with no other edges. Hence it has no odd cycle.
If it uses 7-9 but not 6-10, it lies in the core graph minus 4 with 6-10 deleted.
This graph is a theta with endpoints 0,8 and paths

    0-8, 0-6-5-8, 0-10-9-7-8.

The pair of longer paths forms a C7 with chord 0-8; the other two
pairings give an even C4 and precisely T. Therefore T is the only long
induced odd possibility. The case using 6-10 but not 7-9 is its reflected
counterpart, giving U. Formally the core involution

    0<->4, 1<->3, 2 fixed, 5<->8, 6<->7, 9<->10

interchanges the two same-side edges and T,U while preserving the core.
The listed T/U have no chord. This proves completeness analytically.

## 2. Original R25 selector and ALL actual residual covers

The six listed core long-odd supports are pairwise intersecting: any two
C7s contain A; a C7 meets T at 0 and U at 4; T meets U at {9,10}.
Therefore a vertex-disjoint R25 source contains at most one core odd
support. Every satellite is forced as its entire C5: a bridge is not a
cycle edge, there is no other long cycle inside a satellite, and R25 has
no matching pairs with which to cover its five vertices. The original
odd-count condition k>=5 then forces exactly ONE core odd support plus
all four satellites. There are no two-core-odd R25 sources here.

The selector compares the actual odd supports only. The one core support
is lexicographically first under the retained order. This includes U,
whose least core label is 4: even if 0 lies in the retained even skeleton,
it is not an odd-support competitor. Retained actual directed even
cycles, tours and directions are otherwise unrestricted.

The COMPLETE actual residual graph is O joined to the indicated graph:

| Selected support | Exact residual core graph |
| --- | --- |
| U_B | P4=(8,7,9,10) |
| U_C | P4=(5,6,10,9) |
| U_D | P4=(6,5,8,7) |
| U_X | P4=(7,9,10,6) |
| T | P6=(1,2,3,4,5,6) |
| U | P6=(3,2,1,0,8,7) |

In particular U_C is no longer 2K2 and U_X is no longer P3 plus an
isolated vertex. These changes must not be suppressed by importing the
old R46 residual list. The two C5 residual graphs are both actual P6s.

All SIX families are nonempty at q=2. For O={u,v}, take each displayed
path in its displayed order, append u,v, and close from v to the first
path vertex. This is an actual C6 for the four C7-selected groups, and
an actual C8 for T or U. With u=11,v=12 the U cycle is exactly
(3,2,1,0,8,7,11,12). Adding the four actual satellite cycles gives a
full original R25 source on all 33 vertices, no triangles or matching
pairs in its cover, and original selector U. Any additional even number
of ordinary vertices can be inserted along the ordinary edge u-v, so
nonemptiness holds for every even q>=2.

These examples prove nonemptiness only. The source domain includes ALL
actual long-even covers of each listed residual graph, including several
circles and every permitted tour/direction. No representative cover or
clique replacement is made.

## 3. Real same-layer shared old row, original K and COMPLETE W

For every even q>=6 write O={o_1,...,o_q}, retain all four satellite
cycles and take

    M={0-8,5-6,9-10}, E empty,
    Q=(7,o_1,4,o_2,3,2,1,o_3,...,o_q).

The actual row covers all q+31 vertices; Q has length L=q+5, k=5 and
m=3. All Q edges exist (core 3-2,2-1 or ordinary joins/clique edges).
The two deletion identities are

    D^T_7={0-8,9-10}, D^U_4={5-6,9-10}.

Both roots really belong to Q and their two actual cyclic neighbors are
ordinary. Borrowing 56 at root 7 gives two patterns and two directions,
hence four genuine T pool outputs. Borrowing 08 at root 4 similarly gives
four U outputs. Each output reconstructs its support from root plus ALL
matching endpoints, retains four satellite odd cycles, passes the original
selector, and includes the actual residual even I output. Thus ONE actual
old direction has eight genuine pool incidences across two C5 supports.
Reversal of Q is a separate row.

The five nonordinary Q vertices have exact matching neighborhoods:

| Q vertex | Matching neighbors | Missing count |
| --- | --- | ---: |
| 7 | 8,9 | 4 |
| 4 | 5,9 | 4 |
| 3 | none | 6 |
| 2 | none | 6 |
| 1 | 0 | 5 |

All ordinary vertices see all six matched endpoints. Hence r_Q=25.
The literal directed I counts at released positions are

| Released position(s) | Actual count |
| --- | ---: |
| 7 and 4 | 12 each |
| o_1,o_2,3,2,1 | 0 each |
| o_3 | 2 |
| o_q | 4 |
| o_4,...,o_(q-1), q-4 vertices | 12 each |

For o_1, weak neighbors 7 and 4 do not see opposite endpoints of any
matched pair: both only see endpoint 9 in 9-10; for 08 only 7 sees 8,
and for 56 only 4 sees 5. The next four zero counts have a cyclic neighbor
2 or 3 of matching degree zero. At o_3, vertex 1 supplies one endpoint;
at o_q, vertex 7 supplies two. The other listed positions have two ordinary
neighbors. This proves D_Q=12q-18 from actual patterns.

Each satellite has just one matching-cross edge, its bridge to matched
vertex 0. Thus r_sat=29, its original positive-part K term is zero, and
its ACTUAL I degree is separately zero because two distinct cyclic
neighbors cannot both use that one bridge. Therefore, with
A_Q=(q+6)/(2(q+5)), the COMPLETE quantities are

    K=(6q-20)/(q+6)>=1, W=(6q-9)/(q+6)>K,
    beta/W=1/(12q-18).

At q=6, K=4/3 and W=9/4. The original gate follows from 5q>=26; no
replacement by W>=1 is made. In particular the lower degree 12L-4r
equals 12q-40 and is not used as the literal degree.

This establishes real same-m=3 old-row sharing. It establishes no
overload: the displayed roots 7 and 4 are inactive under R46's T choice
9,10, and 9,10 are matched in this row. It gives no failed allocation,
full-I deficient cut or main-conjecture counterexample.

## 4. First unresolved common-capacity obligation at this checkpoint

The geometry proves real same-m=3 T/U row sharing, not an overload. The
C5 task is to choose original legal roots and exits while conserving each
actual old direction once and paying every selected inverse block inside
one actual column's complete original-K/full-W ledger. C7 residuals and
new p=6-10 repair types must be checked on the current graph, rather than
importing R46 numerical normalizations. A candidate is under separate
independent review; this checkpoint asserts no completed common flow.

Issues #20–27, including full appendices and all comments, were directly
refreshed. Bodies are unchanged, comments empty, and the complete listing
contains no newer issue. No new old defect was confirmed. Frozen evidence,
main, CRIM and Draft PR #5 are unchanged; no issue/PR message was sent.
