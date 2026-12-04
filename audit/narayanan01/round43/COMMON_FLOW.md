# ROUND43 author proof: one common flow on the double-C7 theta join

Date: 2026-12-04 (UTC+8). Author/coauthor derivation, not a fresh review.
Starting research commit: fa73944d2d500d151fa66d23f19114366a836f60.
This note concerns the stated R21/R25 auxiliary source union only.
The arbitrary-n symmetric 0/1 Narayanan inequality remains open.

## 1. Fixed graph, original source domain, and current baseline

Write A=(a0,a1,a2,a3,a4)=(0,1,2,3,4), B={b1,b2}={5,6},
and C={c1,c2}={7,8}. The theta T has precisely the edges of

- a0-a1-a2-a3-a4;
- a4-b1-b2-a0;
- a4-c1-c2-a0.

Its two induced long odd circles are
U_B=(0,1,2,3,4,5,6) and U_C=(0,1,2,3,4,7,8).
The third theta circle is (0,6,5,4,7,8), of even length six.
Let O be a clique of even size q>=2, completely joined to T. Attach four
vertex-disjoint induced C5 satellites, each by one bridge to a0, with
no further satellite cross edges. There are n=q+29 vertices. Put every
theta vertex before every satellite vertex in the fixed selector order.

Every ordinary vertex is universal inside O union T, so no induced
circle of length at least four through O can have length at least five.
The theta has only its three path-pair circles; its long odd ones are
U_B and U_C. A bridge cannot lie in a circle. Therefore the complete
induced odd-support list of length at least five consists of U_B,U_C
and the four satellites. U_B and U_C intersect, so an R25 source uses
exactly one of them and all four satellites. Its original selector is
that theta support. No ambient triangle-free restriction is introduced.

For either selected support U_sigma, the leftover core O union (T minus
U_sigma) induces K_(q+2), because the two leftover branch vertices are
adjacent. ALL its actual even covers by circles of length at least four,
ALL directed tours, ALL retained satellite directions, and BOTH selected
odd directions are included. Such covers exist for every even q>=2.
No restriction to one residual Hamilton circle is imposed.

Each group fixes the actual directed retained data and leaves the two
selected C7 directions separate. It has seven actual pool columns,
one for each v in U_sigma, with matching D^sigma_v: pair the consecutive
path U_sigma-v. A pool target recovers its selected support from its root
plus every matching endpoint. Thus distinct groups and the two supports
never create a second copy of one pool column. Its new total flow is
h=2/7, namely 1/7 from each actual new direction.

Start with ALL original-K-qualified R21 rows, each normalized by its
COMPLETE actual weight W_s. For its actual edge st put

    beta_st=1/(4 L_i A_i),  f_st=beta_st/W_s,
    W_s=sum_t beta_st >= K(s) >= 1.

All positive parts in original K remain. This is the same old table for
both supports. Earlier allocations of the newly included R25 rows are
replaced by the common construction below, not frozen and counted again.
The theorem does not include unspecified extra same-spectrum traffic.

An old row incident to a pool has one consumed core odd circle Q,
the four unchanged odd satellites, matching size m=4, and

    M = D^sigma_v union {p},    Q = v + (R minus p),

where p is an actual adjacent pair on a residual core even circle R.
In particular Q meets U_sigma in just v and meets T in at most three
vertices. Every satellite has at most one F edge to the eight matching
vertices. Its missing count is at least39>5m, so its original positive
K term is zero. An I operation there needs two different cross edges
at its old cyclic neighbors; the single bridge supplies at most one,
so its actual degree is also zero. The bridge condition establishes both
claims independently, rather than inferring zero degree from zero K.

All changed edges below operate Q, retain its even skeleton, and create
an even circle of length |Q|+1. Thus one row's raw edge weight beta_s
is the same on its pool and designated repair edges. In a target's
operated channel R it equals w_R=1/[4(|R|-1)Phi(E_t)].

## 2. Actual matching signatures and the eight-pool-edge exception

A signature (sigma,v) of an actual old row means v belongs to Q and
D^sigma_v is a subset of the actual four-pair matching M. There is at
most one root for one support: a different root would belong to the
first D and hence to M, contradicting its membership in Q.

For two different supports, distinct proposed roots must belong to the
two disjoint branch-only parts. Otherwise one again lies in the other
matching. The union of the two D endpoint sets would then be T minus
the two roots, with seven vertices, impossible for a compatible union
of matching edges. Hence two actual signatures must have the SAME root
v in the common path A.

Their matching must cover T-v. The branch pairs B and C are forced;
the remaining path A-v must have an internal perfect matching. This
holds exactly for v=a0,a2,a4. The three double-signature matchings are

| v | Actual four-pair matching M |
| --- | --- |
| 0 | {12,34,56,78} |
| 2 | {01,34,56,78} |
| 4 | {01,23,56,78} |

Here ij denotes the unordered matching edge {i,j}. All T-v vertices
are in M, so Q=v+ordinary vertices and every retained even circle is
ordinary. This is ONE old row with two signatures, not two row budgets.

For any valid signature, the cyclic neighbors of v in Q and the two
endpoints of its conflict pair p all lie in the residual clique
O union (T minus U_sigma). Hence both patterns and both output directions
are legal: there are exactly FOUR actual pool outputs per signature.
The two supports have distinct reconstructed root/matching supports,
so a double row has EIGHT actual pool outputs. No row has more.

For reference, a double row with L=|Q| and d=deg_T(v) has

    r=8-d,   D=16(L-2)+4d=16L-4r,
    K=W=(4-r/L)/Phi.

This equality includes the complete row because the satellite degrees
vanish. It does not authorize counting W-1 again after normalization.

## 3. Deterministic actual repair recipes

These choices are properties of the actual row, using its actual cyclic
adjacencies and original matching. They are invariant under reversal;
both actual old directions and both new directions remain separate.
All designated outputs use legal R21 I operations.

### A. Both cyclic neighbors of the pool root are ordinary

This includes every double-signature row. For a single-signature row,
keep its unique root v and borrow the unique type-0 pair of D^sigma_v:
both endpoints are nonneighbors of v in the induced selected C7.
Its old cyclic neighbors are ordinary, so both patterns and both new
directions give FOUR distinct outputs.

For a double row, keep v and borrow BOTH common-path matching pairs,
using both patterns and both directions for each: EIGHT distinct outputs.
At v=0 the common pairs are12,34; at v=2 they are01,34; at v=4 they
are01,23. Every such pair has at least one endpoint nonadjacent to v.

Every output is outside every pool. In a single row, an output that is
a pool for the other support would supply a second actual signature,
contrary to the case. It cannot remain in its original pool because
it borrows from D rather than the original conflict pair. In a double
row, both branch pairs remain in the target matching after borrowing a
common pair; neither selected C7 has both branch pairs.

Each created actual circle contains the borrowed pair, and hence at
least one zero in its root word. The single-row case has two zeros.

### B. The pool root meets one other-branch vertex, without a theta chain

The only possibility for a nonordinary cyclic neighbor of v is that
v=a0 or a4 and its neighbor x is the adjacent vertex of the other branch.
Suppose x's other old cyclic neighbor is ordinary. Release x instead
of v. The two neighbors of v on the selected C7 lie in different pairs
of D^sigma_v. Borrow these two pairs in turn. Each has exactly one
endpoint adjacent to v; the other old neighbor of x is ordinary.
Thus each borrowed pair gives one legal pattern and two new directions,
for FOUR distinct actual exits in total.

The conflict pair p is disjoint from U_sigma and from x. Consequently
it contains at least one ordinary endpoint. It remains in the repair
matching, so root plus matching endpoints cannot be either theta C7.
The repair is outside every pool.

The released root x has only v and its branch partner as theta neighbors.
Both endpoints of either borrowed D pair are therefore root-word zeros
in the created circle. This argument includes Q=(v,x,o), a triangle,
whose actual created circle is C4.

### C. An actual three-theta chain v-x-y is consecutive on Q

Here v=a0 or a4, x is its other-branch neighbor, and y is x's branch
partner. All three are on Q in that actual cyclic order or its reverse.
Release the leaf y and borrow the ORIGINAL conflict pair p. Since both
other-branch vertices lie on Q, p has two ordinary endpoints. Both old
neighbors of y are adjacent to each endpoint of p, so both patterns and
both new directions supply FOUR distinct actual exits.

The remaining matching is N=D^sigma_v. Its endpoints together with y
do not form U_sigma, since v is missing, and do not form the other C7,
since the original selected branch remains in N. Thus these are outside
all pools, despite retaining one original D matching.

The created circle contains precisely the two theta vertices v,x and
the surviving ACTUAL edge v-x. The new root y sees x and misses v.
Thus its root word has at least one zero. Other retained even circles
are ordinary. Since v and y are not adjacent in F, this chain cannot be
an old triangle; its odd old length is at least five.

These cases are exhaustive. Relative to a valid signature, Q contains
v and at most the two vertices of the other branch. The root v has at
most one neighbor among them. If no such edge is used in Q, case A
applies. Otherwise x's other actual neighbor is ordinary (B) or the
branch partner y (C). Double rows are already entirely in A.

## 4. All shared repair inverse directions, counted at the actual column

Fix one actual repair column t with root z, matching N of three pairs,
all retained directed circles, and its COMPLETE old normalized load H_t.
For any actual even circle R, an incoming old row reconstructs by an
actual adjacent block b of R. There are only two actual old directions
for that block. Source/support labels never create extra directions.

### 4.1 Case-A arrivals

Their old pool root is z. For each selected support containing z, their
matching satisfies D^sigma_z subset N union {b}. Since all designated
outputs are outside pools, N cannot already equal D^sigma_z. Therefore

    D^sigma_z minus N = {b}

is a UNIQUE borrowed pair. There are at most two supports if z is in A,
and one if z is on a branch. Thus case A has at most four actual incoming
directions in the former situation and two in the latter, globally over
all originating pools. Coincident blocks from both supports are one
actual inverse and are not duplicated. The pair is contained in only
one actual R, if it is an adjacent block at all.

### 4.2 Case-B arrivals

The root z lies on a branch. It is outside the old selected support,
which must be the OTHER theta C7. The old pool root v is the unique
common-path endpoint adjacent to z. Both sigma and v are therefore
determined by z. The recipe borrowed a D^sigma_v pair, so again

    D^sigma_v minus N = {b}

is the unique missing pair. This gives at most TWO actual old directions
across all pools and channels for case B. If the difference is not one
compatible adjacent pair, no such arrival exists.

### 4.3 Case-C arrivals: the cyclic condition prevents many-block charging

The root z=y is on a branch. Its partner x is determined, and v is
the OTHER common-path endpoint, the endpoint adjacent to x. The old
selected support is the other C7; these data are unique. The matching
is necessarily N=D^sigma_v. To be routed by case C, an inverse source
must have v-x-z consecutive on its actual odd circle, not merely have
these three vertices on the same support.

Hence R must contain the surviving actual edge v-x. Restoring z adjacent
to x requires the borrowed block to consist of the two vertices next
to x on one side in the actual cyclic order. The side through v would
borrow v and cannot preserve the required chain. Only the two vertices
immediately after x AWAY from v remain possible. They form one unique
ordinary-ordinary block. Thus case C adds at most TWO actual directions.

There may be many other formally usable ordinary borrowed blocks on R.
Their restored old circles lack the selected v-x-z consecutive chain,
so they are routed by A or B instead, to other columns as appropriate.
They remain in the current baseline here, but are not all marked as
case-C increments. This is a selected-recipe inverse count, not deletion
of unchanged qualified traffic. In a case-C output all other R are
ordinary and cannot contain the required v,x pair.

### 4.4 One combined bound, with no support-private capacities

If z is on the common path, only A can arrive, giving at most FOUR
actual increased directions per R. If z is on a branch, A,B,C together
give at most TWO+TWO+TWO=SIX actual increased directions per R. These
are safe upper bounds even if some candidate identities coincide or
the matching constraints make recipe classes disjoint at that column.
No such disjointness is assumed to spend capacity twice.

Every actual R receiving any increment is created by one of the recipes
and contains at least one zero of its actual root word. A zero at j
forbids borrowed-block starts j+1 and j-2. These starts differ modulo
every even |R|>=4, because such an even integer cannot divide three.
Therefore this SAME R has at least two absent blocks and at least FOUR
absent actual old-direction slots.

Let A(t) be the set of actual even circles receiving an increment.
The exact R42 ledger, including all unchanged ancestors, gives

    1-H_t = S0(t)+SK(t)+SW(t)
          >= sum_(R in A(t)) 4 w_R.

Each channel's own missing slots are used once. There is no empty-channel
assumption, private donor, repeated W-1 budget, or omission of an
unmodified inverse direction. The K and W deficits may help further,
but are not needed for this carrier's simultaneous bound.

## 5. One withdrawal/restoration table for both supports and all covers

At each actual pool t insert h=2/7 and withdraw only its actual overload:

    delta_t=(H_t+h-1)_+,
    lambda_t=delta_t/H_t if H_t>0, otherwise0.

The original complete normalized column has H_t<=1, hence
0<=lambda_t<=h. Withdraw lambda_t f_st from every old incoming edge.
For each actual old row, combine its losses over ALL pool columns ONCE:

    ell_s=sum_(pool t) lambda_t f_st.

For a single-signature row, ell_s<=4h beta_s/W_s. Restore ell_s/4 on
the four designated outputs in A, B or C. For a double row,
ell_s<=8h beta_s/W_s. Restore ell_s/8 on its eight designated A outputs.
Thus every single marked actual repair edge receives at most

    h beta_s/W_s <= h beta_s = h w_R.

This is why the actual eight-pool-edge exception cannot simply be
assigned R42's four-exit loss bound. It is handled by eight real exits.

At each outside actual column, section4 bounds the total increment by

    Delta_t <= sum_(R in A(t)) 6h w_R
            = sum_(R in A(t)) (12/7) w_R.

Consequently

    1-H_t-Delta_t >= sum_(R in A(t)) (16/7) w_R >= 0,

strictly positive for a column with actual positive restoration.
Columns with common-path roots have the sharper four-direction bound.
All old baseline channels remain in H_t throughout.

Every old row finishes at one, because it restores exactly its combined
loss. Every new actual direction has seven outputs of weight1/7, also
one. Each pool finishes at H_t-delta_t+h<=1. Every outside column obeys
the shared channelwise bound above. All prescribed edges are legal I
or original R25 deletion edges. No pool is precleared and no artificial
ceiling failure is used as a Hall obstruction.

**Analytic auxiliary-union theorem.** For every even q>=2, on the fixed
theta-plus-K_q graph with four singly bridged C5 satellites, ALL original
K-qualified R21 rows and ALL R25 rows admit one actual common unit-row,
at-most-unit-column table. This includes both selected supports, every
residual even cover, every tour and every direction simultaneously.

The table is an explicit feasible realization of the R36 residual
criterion / R42 (42.25), not just a max-flow reformulation. R21 and R25
source rows are disjoint by positive versus zero matching count.
Old rows meeting both supports are conserved once, and actual columns
shared by inverse recipes have one budget. No relay is required for
this fixed carrier after the actual cyclic-chain restriction is used.

## 6. Status, limits and failed shortcuts

The same-root type-0 transfer can hit the OTHER pool: the double row
at v=a2 has type-0 pairs56 and78, and borrowing either lands in one of
the two supports' pools. Common-path pair exits handle this exception.

The chain case cannot generally keep v and borrow D_v; some real
qualified long rows have no such escape. Releasing a leaf and borrowing
the original ordinary conflict pair is legal. Counting ALL formal OO
inverse blocks as increments is then too coarse: the actual consecutive
chain condition selects one block. Unselected incoming rows remain
present in the baseline, rather than being declared absent.

This proof extends beyond R42's unique selected support theorem. It does
not show that all negative sources are covered, even on this graph.
Original K<1 rows, k=3 shared layers, unrelated residual-path classes,
more general overlapping induced supports or weaker ordinary joins,
and the main symmetric 0/1 inequality remain outside the theorem.

A read-only fourteen-signature table was printed while deriving the
matching intersections and type-0 choices. The arguments above are
structural and do not infer an infinite result from that finite table.
No graph-order sweep, Lean, Lake or CI was run for this author note.
No git operation, external service, protected file or other agent's file
was modified by this author. Only this COMMON_FLOW.md was written.
