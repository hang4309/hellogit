# Narayanan round 58: ordinary C4 plus an actual C22, complete shared-column repair

Date: 2026-12-05 (UTC+8). Research branch only.

The fixed target is unchanged: for every n>=1 and simple undirected G,
with symmetric 0/1 weights,
    per(I+Adj(G)) >= H(G),
where H counts directed Hamilton vertex permutations, reversals
separately, with no closing-edge requirement, and F is the complement.
**The arbitrary-n conjecture remains OPEN.**

## 1. Result and exact domain

**Theorem 58.1 (ordinary C4 plus one actual directed C22).** On the
exact R50+x graph, with the unchanged R50/R51 root allocation and all
original R21 qualification gates, the complete R52/R57 source-union
repair extends to every source whose residual even cover consists of
one actual directed C4 wholly in O and one actual directed C22.
The C4 is an actual directed 4-cycle in the ordinary clique O; it is
NOT claimed to be induced (O is a clique). All actual supports,
matchings, tours, partitions, directions, and complete W values are
retained. This is an auxiliary source-union theorem, not the
arbitrary-graph Narayanan theorem.

The new issue is only the long-row exit count at e=22. The R55
shared deletion-matching allocation remains
    sum_v h_D(v) <= 1
for each complete actual deletion matching D. The proof below classifies
all possible core counts and matching types, including a mixed-pair
zero-g case and the additional ordinary-pair zero-g case.

## 2. Exact inherited graph and ledger

Use the exact R50+x graph:
- the twelve-vertex core and its unchanged R50/R51 F-adjacencies;
- the odd ordinary clique O joined in F to every core vertex;
- the four original single-bridge C5 satellites;
- the original fixed vertex order, core-support selector, R50 root
  allocations, and R36 physical reconstruction.

For each actual old directed row s retain its original qualification
K_s>=1 and complete normalization W_s. Write
    f_s = beta_Q/W_s
for the common normalized weight of every actual pool edge of this
one long row. The complete old row is still one row even if several
pool descriptions name it.

At a physical pool with complete old load H_t and new demand h_t,
use the unchanged R50 withdrawal
    rho_t=max(0,H_t+h_t-1)/H_t  (H_t>0), otherwise 0.
Then 0<=rho_t<=h_t<=1. The complete loss of row s is
    ell_s = f_s * sum_(t in P_s) rho_t,
where P_s is the set of all distinct actual active pool columns reached
by this row. No pool is counted twice.

The R55 identity is used on the complete deletion matching D=M\{p}:
    sum_v h_D(v)<=1.
For each fixed borrowed pair p and root v, there are at most four
actual pool outcomes: two attachment patterns and two directions.
Therefore, for each p,
    sum_(v,t in B(D,v)) rho_t <= 4 sum_v h_D(v) <= 4.
If at most m borrowed pairs can leave an all-core D, then
    ell_s <= 4m f_s.                                    (58.1)
If only one pair p can leave an all-core D, the sharper bound is
    ell_s <= 4 f_s.                                     (58.2)
These are complete row losses, not independent per-pool budgets.

## 3. Core-count dichotomy for every actual long old row

The operated odd circle Q has length 21. Let c be its number of core
vertices. Its old matching M has m pairs, with m in {3,4,5,6}, as in
R52. An actual R25 pool has a selected induced core C5 support. If
p is the borrowed pair and D=M\{p}, all 2(m-1) endpoints of D must
be core vertices. Consequently
    c <= 12-2(m-1)=14-2m <= 8.                           (58.3)

Let g_s count ONLY ordinary vertices z of Q whose two cyclic neighbors
in the actual cyclic order of Q are both ordinary. It never counts a
core vertex. Since each core vertex can be adjacent to at most two
ordinary vertices, at most 2c ordinary vertices fail this condition.
There are 21-c ordinary vertices, so
    g_s >= (21-c)-2c = 21-3c.                             (58.4)

### 3.1 Case c<=6

By (58.4), g_s>=3. Use the original R52 ordinary-root exit set:
for each of the g_s ordinary roots, borrow each of the m actual
matching pairs, use both attachment patterns and both directions.
There are exactly 4m g_s distinct legal outputs. Every output has an
ordinary singleton root, so it cannot reconstruct an original R25
core-supported pool. By (58.1), distribute the one loss ell_s uniformly:
    ell_s/(4m g_s) <= f_s/g_s <= f_s/3.                  (58.5)
Thus the per-edge increment is at most one third of its original
normalized weight.

### 3.2 Case c=8

Equation (58.3) forces m=3. The deletion matching D has four core
endpoints and Q already has eight core vertices, so all twelve core
vertices are used by Q and D. For a row with positive pool loss, the
other two matching pairs must be core-core; hence p is the unique
ordinary-ordinary pair. If M instead has one core-core pair and two
mixed pairs, no deletion leaves an all-core D, so ell_s=0 and no
restoration is needed.

There are exactly 13 ordinary vertices on Q. At EACH ordinary root z,
borrow p and use both attachment patterns and both directions. This
gives 4*13=52 distinct legal outputs. Both patterns are legal because
both endpoints of p are ordinary and hence F-adjacent to both Q
neighbors, whether those neighbors are core or ordinary. All outputs
are non-pool because their singleton root is ordinary. By (58.2),
    ell_s/52 <= 4f_s/52 = f_s/13.                        (58.6)

### 3.3 Case c=7

Again (58.3) forces m=3 and D has four core endpoints. Since Q and D
use eleven core vertices, M can have at most five core endpoints.
For a row with positive pool loss, the other two matching pairs must
be core-core. Therefore the unique eligible p is either:
- mixed, with five core endpoints and one ordinary endpoint in M; or
- ordinary-ordinary, with four core endpoints and two ordinary
  endpoints in M (the twelfth core vertex then lies in the remaining
  even-circle cover).

A configuration with one core-core pair and two mixed pairs has no
eligible p and hence ell_s=0. A core-core p itself cannot be eligible:
deleting it would leave a mixed or ordinary endpoint in D. Thus every
positive-loss c=7 row has exactly one eligible p, and (58.2) applies.

If g_s>=1, use all 4m g_s=12g_s original ordinary exits. They are
legal and outside every R25 pool. Hence
    ell_s/(12g_s) <= 4f_s/(12g_s) <= f_s/3.              (58.7)

It remains to handle g_s=0. There are 14 ordinary vertices distributed
among the seven cyclic gaps between consecutive core vertices. Since
g_s=0, every ordinary vertex has at least one core cyclic neighbor;
therefore every gap has length at most two. The total is 14, so
EVERY gap has exactly two ordinary vertices. In particular, each
core vertex v is flanked by two ordinary Q-neighbors z_-,z_+, and
the other Q-neighbor of each z_± is also ordinary.

There are two matching subcases.

**(a) p is ordinary-ordinary.** At each of the 14 ordinary Q roots
z, borrow p. Both attachment patterns and both directions are legal.
The 56 actual outputs are distinct by their physical singleton root,
and are all outside every R25 pool. Thus
    ell_s/56 <= 4f_s/56 = f_s/14.                        (58.8)

**(b) p is mixed.** Fix an actual positive-loss pool root v of this
old row. Its selected support is one of the four original induced
core C5 supports T,U,V,W, and D is the four other vertices of that
support. Because the support is an induced C5, v has exactly two
F-neighbors a_1,a_2 in D. They are distinct. Let P_i be the core
matching pair of D containing a_i.

For each side z in {z_-,z_+}, let z' be the other cyclic Q-neighbor
of z. By the exact two-ordinary-per-gap structure, z' is ordinary.
For i=1,2, borrow P_i at root z and use the attachment pattern
    v -- a_i,     z' -- (the other endpoint of P_i).
The first edge is an actual F edge by the selected C5 support; the
second is an actual F edge because z' is ordinary and every ordinary
vertex is F-adjacent to every core vertex. Keep both output directions.
This gives 2 sides * 2 actual v-to-D adjacencies * 2 directions = 8
legal exits for this pool root v.

These eight physical outputs are distinct. If a_1,a_2 lie in the
same matching pair, the two choices are the two different attachment
patterns; if they lie in different pairs, the retained matching differs.
The two side roots are distinct. If the same old row has multiple
actual positive-loss pool roots v for this D, their adjacent ordinary
root sets are disjoint: every cyclic gap has exactly two ordinary
vertices, one adjacent to each endpoint core vertex. Thus the 8-exit
sets for different v do not collide.

Let V_s be the set of actual pool roots of this row for the unique
D. The R55 allocation is over all roots, so
    sum_(v in V_s) h_D(v) <= 1.
Each v contributes at most four actual pool outcomes and
rho_t<=h_D(v). Therefore the ONE complete row loss satisfies
    ell_s <= 4 f_s sum_(v in V_s) h_D(v) <= 4f_s.
There are at least 8*|V_s| distinct safe exits. Distribute ell_s
uniformly over their union. Since |V_s|>=1 for a positive-loss row,
    increment per exit <= 4f_s/[8|V_s|] <= f_s/2.       (58.9)
Every exit has an ordinary singleton and is outside every R25 pool.

Combining (58.5)--(58.9), for EVERY affected long old row in the
ordinary {4,22} profile, each restored long edge receives at most
    alpha f_s,       alpha=1/2.                           (58.10)
Zero-loss rows remain unchanged. Every changed row is restored by
exactly its one combined loss, so row conservation is exact.

## 4. Complete physical ordinary-column capacity

At one physical ordinary-root receiver, retain the complete unchanged
short C4 baseline C_t and complete long-circle baseline L_t, including
every originally qualified inverse direction and its own complete W.
The short inverse directions reconstruct all-ordinary triangles, so
the exact R52 calculation remains
    C_t = 2/(3m) <= 2/9.                                 (58.11)
No pool-only exclusion is used at this receiver.

For every actual long inverse, the twelve-core cross-count remains
r<=36. At e=22,
    A=(7e-4)/[6(e-1)] = 25/21,
    kappa(22)=[3-36/21]/A = 27/25 > 1.
Thus every actual long inverse passes the ORIGINAL K>=1 gate, and
its complete W is at least K. The complete unchanged long baseline
obeys
    L_t <= [2e beta_e]/kappa(22)
         = e/[6(e-13)] = 11/27.                           (58.12)

By (58.10), every arriving long increment is at most one half of its
corresponding original normalized long edge. Summing over the SAME
complete 2e long slots, including unchanged directions, gives
    Delta_t <= (1/2)L_t.
Therefore the entire physical column satisfies
    H_t+Delta_t
      <= C_t + (1+1/2)L_t
      <= 2/9 + (3/2)(11/27)
      = 5/6 < 1.                                         (58.13)
The strict column margin is 1/6. This is one shared physical-column
budget, not separate capacities for c=6,7,8 types or for different
root policies.

The short-circle repair of R52 section 11 still arrives only at
core-singleton receivers. Its local algebra also remains valid at
e=22: A=25/21 and, for m>=3,
    (m+4)/(3A) >= 49/25 > 1,
    1/[4(m+4)] <= 1/(12A).
Thus the original single shared four-missing-direction reserve pays
all short repairs exactly once. These columns have core singleton
roots and are physically disjoint from the ordinary-root long
receivers above.

## 5. Genuine positive-loss g=0 mixed witness

The mixed-pair zero-g case is realized on the exact R50+x graph.
Take the 12 core vertices, the four satellites (20 vertices), and
an ordinary clique O of size 41. The graph has n=73 vertices.

Choose fourteen ordinary vertices o_0,...,o_13 and set
    Q=(10,o_0,o_1,1,o_2,o_3,2,o_4,o_5,3,o_6,o_7,
       4,o_8,o_9,5,o_10,o_11,x,o_12,o_13).
This is an actual F-cycle of length 21: every consecutive edge is
ordinary-ordinary or core-ordinary. Its seven core vertices are
10,1,2,3,4,5,x, and its fourteen ordinary gaps all have length two.
Thus g_s=0.

Take the complete old matching
    M={08,79,6a},
where 08 and 79 are the two actual core F-edges and a is one further
ordinary vertex. The pair p={6,a} is mixed; deleting it leaves
D={08,79}, all-core. Use the actual directed ordinary C4
    C4=(c_0,c_1,c_2,c_3)
and an actual directed all-ordinary C22
    C22=(d_0,d_1,...,d_21),
with all displayed ordinary vertices distinct. The four satellites
and these cycles, Q, and M partition all 73 graph vertices:
- Q: 7 core + 14 ordinary;
- M: 5 core + 1 ordinary;
- C4 and C22: 26 ordinary;
- satellites: 20 vertices.
The core total is 12 and the ordinary total is 41.

The selected support at root 10 is the actual induced C5
    T=(0,8,7,9,10),
with D={08,79}. Root 10 sees exactly 0 and 9 in D, the two
cycle-neighbors in T. Among the four original core C5 supports
T,U,V,W, only T has D as its four non-root vertices. Deleting either
other matching pair 08 or 79 leaves the mixed pair 6a in D, so no
other deletion can be a pool. Hence this row has exactly the four
T10 pool outputs from the unique borrowed pair p={6,a}, and no
additional active pool edges. The R50 T allocation gives aggregate
pool demand h=1 at T10. The four actual outputs are legal because
both Q-neighbors of 10 are ordinary.

For completeness, compute the original long-row gate and complete W.
Among the seven core vertices of Q and the five core matching endpoints
{0,8,7,9,6}, the number r of missing F cross pairs is exactly 25
(using the unchanged R50+x core adjacency list). Every ordinary Q
vertex is F-adjacent to every matching endpoint. Every release vertex
of Q has at least one ordinary cyclic neighbor, so the double-absent
pattern count is J=0. Therefore
    D_I=4(3*21-25)+2J=152,
    A=25/21,
    ORIGINAL K=COMPLETE W
      =(3-25/21)/A = 38/25 > 1,
    beta_Q=1/[4*21*A]=1/100,
    f_s=beta_Q/W_s=1/152 > 0.
This is a genuine originally qualified old row.

At each of its four actual T10 pool outputs, h=1 and H_t>0
(the old row itself contributes f_s), so rho_t=1. Hence this one
directed old row loses exactly
    ell_s=4f_s=1/38 > 0.
The witness proves that the c=7, g_s=0, mixed-pair branch is real;
it is not a vacuous case or a synthetic load vector.

## 6. First e=20 boundary: the all-core, three-pair, two-support collision

The easy e=20 cases already have better structural exit counts:
- c<=5 gives g_s>=4, hence alpha<=1/4 using all 4mg_s exits;
- c=8 forces m=3 and, for positive loss, a unique ordinary-ordinary
  pair; its 11 ordinary roots give 44 exits, alpha<=1/11;
- c=7,g_s>=1 has a unique eligible mixed or ordinary pair and
  alpha<=1/(3g_s)<=1/3;
- c=7,g_s=0 has 12 ordinary vertices in seven gaps, each of length
  at most two. The only possible gap multisets are five 2s and two 1s,
  or six 2s and one 0. Thus at least five gaps have length two. If p
  is ordinary-ordinary, all 12 roots give 48 exits. If p is mixed,
  each of the ten ordinary vertices in any five length-two gaps has
  one core and one ordinary cyclic neighbor; borrow p, connect the
  core neighbor to p's ordinary endpoint and the ordinary root to
  p's core endpoint, and keep both directions. This gives 20 distinct
  non-pool exits, so alpha<=1/5;
- c=6,m=4 forces the unique eligible pair to be ordinary-ordinary,
  and g_s>=1 gives alpha<=1/4;
- c=6,m=3 with a unique mixed or ordinary pair has alpha<=1/3.

The remaining structural case is c=6,m=3 with all three matching
pairs core-core. The old R50-only statement that the unique dual-active
pair is T10/V10 does NOT survive the R50+x extension. The two new
induced core C5 supports
    X1=(4,5,x,10,9),   X2=(5,7,9,10,x)
are actual selected-support possibilities under R51's uniform root
allocation. There are four, not one, possible two-active-D patterns:
- M={08,56,79}: T10 and V10;
- M={08,5x,79}: T10 and X2 at root 10;
- M={5x,78,9-10}: W6 at root 6 and X1 at root 4;
- M={45,78,9-10}: W6 at root 6 and X1 at root x=11.

All four patterns have actual old-source witnesses with original
K>=1. The d=2 X1-at-x candidate is retained: it has zero root-neighbors
in its borrowed pair and must not be removed by an extra root-to-borrowed-pair
adjacency filter. The full selector-aware fixed-core matching
classification proves that no matching has three active deletion
matchings. Hence the valid universal fallback is
    ell_s <= 8 f_s,
not the stronger 6 f_s T10/V10-only estimate. The exact 455-matching
classification, all four witnesses and their full K/W arithmetic,
and the complete {4,20} column repair are tabulated in ROUND59 §2.

### 6.1 Exact e=20 positive-loss witness

On the same R50+x graph, take O of size 37 and the actual old source
    Q=(10,o_0,o_1,1,o_2,o_3,o_4,2,o_5,o_6,3,
       o_7,o_8,4,o_9,o_10,x,o_11,o_12),
    M={08,56,79}.
The Q core vertices are {1,2,3,4,10,x}; its thirteen ordinary
vertices lie in six cyclic gaps of lengths 2,3,2,2,2,2. Hence
c=6 and g_s=1. Use the actual directed C4 and C20 wholly in O,
the four satellites, and all remaining vertices; the source has
n=69.

The actual T10 and V10 supports are
    T=(0,8,7,9,10),   V=(5,6,10,9,7).
Their deletion matchings and borrowed pairs are exactly D_T,p_T
and D_V,p_V above. Root 10 has ordinary Q-neighbors o_0,o_12,
so both attachment patterns and both directions are legal for each
pool description. The unchanged R50 allocation gives h_T10=1 and
h_V10=1/2. The T10 pool has H>0 from this old row, so rho_T10=1
and this row has genuine positive loss 4f there.

The exact complete long-row arithmetic, recomputed from the literal
R50+x F-core adjacency and this Q,M, is
    A=68/57, r=27, J=0, D_I=120,
    ORIGINAL K=COMPLETE W=45/34>1,
    beta_Q=3/272, f=1/120,
    four T10 withdrawals = 4f = 1/30.
The previous r=31,J=4,D_I=112,K=39/34,W=21/17,f=1/112
values were incorrect for the displayed Q,M.
The V10 pool is a second actual legal channel with demand 1/2, but
its actual rho is NOT asserted positive without independently
computing its complete old H. The witness establishes one actual dual-D geometry and one forced
positive loss, not a full-column overload.

The R50/R51 common-root restoration is the natural route for this
exception. It must be revalidated on the actual {4,20} cover with
the extra core vertex x: if x is adjacent to 10 in Q, use the R51
shifted-root ledger; if not, the R50 root-10 common exit is the
candidate. In either case, explicitly prove the complete physical
receiver's S0+SK+SW reserve pays the combined T10/V10 traffic and
does not collide with the inherited R52 short-C4 repair. Until that
one shared-column compatibility is checked, e=20 remains OPEN.

If the e=22 factor alpha=1/2 were available at e=20, the scalar
column estimate would be
    2/9 + (3/2)*20/[6(20-13)] = 59/63 < 1.
This is only conditional scalar arithmetic. The all-core
three-pair T10/V10 collision is the first real structural obligation;
it is not an actual overloaded column or a counterexample.
Do not mechanically enumerate small graphs in place of the shared
physical-column proof.

The {4,22} source profile is disjoint from the sealed {4,e>=24}
ordinary-C4 profiles and from the R53/R54 core-intersecting C4
positional classes. I operations preserve the complete matching size
and actual produced even-length multiset. The complete source table
retains every original R21 row passing its original K gate and its
complete W; no source is counted twice. The inherited R52 short-row
repair occupies core-singleton receivers, while the long-row repairs
above occupy ordinary-root receivers.

## 7. Formal boundary

The exact symbolic checker derives the e=22 original K=27/25 from
the displayed normalization A and the exact cross-missing count r=36,
and verifies the complete long baseline 11/27 and the resulting 5/6
column bound. The Lean module does NOT derive K from A: its theorem
e22_long_gate checks the literal constant 27/25 against 1, while
e22_long_baseline checks the literal constant 11/27 against
22/[6(22-13)]. Lean separately certifies the exact scalar identities,
the 5/6 complete-column arithmetic, and the four row-restoration
counting inequalities under their explicit cardinality hypotheses.
They do NOT formalize:
- the exact R50+x graph embedding and four-support selector;
- the fact that every active D is all-core;
- the core-count and matching-type classification;
- the actual root v / two F-neighbor geometry in the c=7 mixed case;
- disjointness of the physical safe exits across pool roots;
- R55's graph-derived allocation identity on the actual source;
- R52/R53/R54 source-union compatibility.

These are the analytic graph-level proof obligations stated in
sections 2--6. Lean success certifies only the exact local arithmetic
and abstract finite-set contracts, not the graph theorem or the
arbitrary-n conjecture.
