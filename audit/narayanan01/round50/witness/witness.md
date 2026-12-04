# R50: an unbounded same-row, double-positive witness

This is an independent analytical derivation from the original R21/R25/R36
definitions and the exact R49 `+68` graph. It supplies no new graph-order
sweep and no maximum-flow construction. The main permanent conjecture remains
open. The finite `N=52` control below corroborates these analytical claims.

## 1. Exact construction for every even N >= 52

The core edges are exactly

```
01,12,23,34,45,56,60,47,78,80,49,9-10,10-0,58,79,6-10,57,68.
```

Use the same ordinary clique, joined to all eleven core vertices, and the
same four induced satellite C5s, each singly bridged to 0. Set `q=5N-6`.
Partition the ordinary vertices into four disjoint N-sets `X_i` and an
`(N-6)`-set `Z={z_0,...,z_(N-7)}`. On the `X_i` use four directed pure
circles `R_i=C_N`. Set

```
M={08,79,56},
Q=(10,z_0,z_1,1,z_2,z_3,2,z_4,z_5,3,z_6,z_7,4,z_8,...,z_(N-7)).
```

Q has five core vertices and N-6 ordinary vertices, hence odd length N-1.
Every cyclic gap between successive core vertices contains at least two
ordinary vertices. All its edges are ordinary joins or clique edges. The
four pure circles, Q, M, and the four satellite C5s are disjoint and cover
all `q+31=5N+25` vertices exactly once. They define an actual original R21
source with `k=5,m=3`. Reverse Q to obtain its other actual direction, keeping
every retained direction fixed. These are two old rows, not separate rows
for the labels T10 and V10.

## 2. Original K and complete W, independently derived

Ordinary Q vertices see all six matching endpoints. The core counts are:

| Core Q vertex | Neighbors in {0,8,7,9,5,6} | Missing count |
| --- | --- | ---: |
| 10 | 0,9,6 | 3 |
| 1 | 0 | 5 |
| 2 | none | 6 |
| 3 | none | 6 |
| 4 | 5,7,9 | 3 |

Thus `r_Q=3+5+6+6+3=23`. Every satellite has exactly ONE matching-cross
edge, its bridge to matched vertex 0. Consequently its missing count is
`r_sat=5*6-1=29`, not 30. Its original K term is zero because
`(3-29/5)_+=0`. Its actual I degree is separately zero: at most one satellite
vertex has any matching neighbor, whereas an attachment pattern requires
both distinct cyclic neighbors of the released vertex to attach.

For the operated Q, the four retained pure C_Ns give

```
A_Q = 4N/[2(N-1)] + N/[2(N-1)] = 5N/[2(N-1)],
beta_Q = 1/[4(N-1)A_Q] = 1/(10N).
```

Therefore the complete ORIGINAL gate is

```
K = (3-23/(N-1))/A_Q = (6N-52)/(5N).
```

It is at least one exactly when `N>=52`. This does not substitute a W gate
for the required K gate.

For complete W, count actual I patterns. A release with two ordinary cyclic
neighbors has 3 pairs times 2 patterns times 2 output directions, namely 12
outputs. If one cyclic neighbor is a core vertex x, and x misses r_x matching
endpoints, the other neighbor is ordinary and there are exactly
`2(6-r_x)=12-2r_x` actual outputs. There cannot be two core neighbors of one
release, by the separated placement. Each core x appears as a neighbor of
exactly two releases. Hence the actual degree, including every release,
matching pair, pattern and output direction, is

```
D_Q = 12(N-1)-4 sum_x r_x = 12N-104.
```

All other odd channels have actual degree zero. Thus

```
W = beta_Q D_Q = (6N-52)/(5N) = K,
f = beta_Q/W = 1/(12N-104) > 0.
```

The equality `W=K` is proved for these two explicit old directions only.
It is not asserted for the other inverses in their receiving columns.

## 3. Eight actual active-pool edges on one old direction

The two cyclic neighbors of root 10 are ordinary. Borrowing 56 yields four
actual I outputs, leaving the matching `{08,79}`. In each output the root
and all matching endpoints reconstruct the induced support

```
T=(0,8,7,9,10),   D_T10={08,79}.
```

Borrowing 08 yields four different actual I outputs, leaving `{56,79}` and
reconstructing

```
V=(5,6,10,9,7),   D_V10={56,79}.
```

For either borrowed pair `ab`, let `P` be the directed path Q-10, from z_0
to z_(N-7). The four actual mixed circles are `P,a,b`, `P,b,a` and their
reversals. Each has length N. Together with four pure C_Ns they form the
actual even cover for the corresponding complete R25 source. That source
has T or V, the four induced satellite C5s, and no matching pairs. The core
support is lexicographically first among the five odd supports, so this is
the ORIGINAL selector. Core vertices occurring in even circles do not compete
in that selector. The two support directions reconstruct the same pool.

The T10 and V10 pool sets each have four actual columns, are disjoint by
their full matchings, and all eight edges belong to ONE old direction.
Reversing Q gives the same eight target columns, but a second actual old row.

## 4. Complete H at every pool forces both types to withdraw

Keep the complete original normalized old load `H_t`, containing EVERY
original-K-qualified I inverse and its complete W. The R21 column theorem
gives `0<=H_t<=1`.

Each T pool receives aggregate new mass `h_T=1`. It has `H_t>=2f>0` from
the two displayed old Q directions alone. Its proportional withdrawal is

```
lambda_T = (H_t+1-1)/H_t = 1.
```

Each V pool receives `h_V=1/2`. More than the displayed old rows is needed
to certify positive withdrawal. Each of its FOUR actual pure C_N circles
has N adjacent blocks, both original old directions, and all these inverses
are distinct. A pure-circle inverse has one core vertex, root 10, in its
old Q; its matching consists of `{56,79}` and the borrowed ordinary pair.
Root 10 misses exactly the core endpoints 5 and 7, so `r_Q=2`. Its sole
core vertex is separated from itself by ordinary vertices, and direct
release counting gives

```
D=12(N-1)-4*2=12N-20,
K=W=(6N-10)/(5N)>=1,
normalized edge = 1/(12N-20).
```

The satellite matching-cross edges are zero here because 0 is not matched;
their K terms and actual degrees are zero. This includes every old channel
of each pure inverse. Across four actual pure circles there are `8N` distinct
directions. Hence, SEPARATELY AT EACH OF THE FOUR ACTUAL V POOLS,

```
H_t >= 8N/(12N-20) = 4N/(6N-10) > 1/2.
```

All mixed-circle contributions remain in H_t. Therefore

```
lambda_V,t = (H_t-1/2)/H_t > 0,
(N+5)/(4N) <= lambda_V,t <= 1/2.
```

The upper bound uses the complete `H_t<=1`. The lower bound uses the proved
pure-channel contribution. No average over pool groups substitutes for an
individual pool's H. The same pure-channel lower bound also holds for each T
pool, although `H_t>=2f` already suffices for its positive withdrawal.

## 5. One combined loss, four shared exits

For ONE actual old direction the loss is precisely

```
ell = f(4 + sum_(four actual V pools t) lambda_V,t),
5(N+1)f/N <= ell <= 6f.
```

Its T part is `4f>0`, and its V part is separately positive. These are
summands of one account. Restore ell once, equally over the four actual
outputs borrowing 79, retaining the full matching `{08,56}` and every
unchanged even and satellite circle. These four exits exist because both
root neighbors are ordinary. They are disjoint from all eight loss columns
by their actual matchings. Each increment is

```
ell/4 <= 3f/2 <= 3w_R/2,
w_R=1/[4(N-1)Phi(E_target)]=1/(10N).
```

The old row stays nonnegative and has mass `1-ell+4(ell/4)=1`.
Its original mass on these exits is retained; ell/4 is an increment, not a
replacement value.

The exit root plus matching endpoints is `{10,0,8,5,6}`, which contains
triangles and has vertices of degree above two. It is not an induced C5
pool. A C7 pool would have three matching pairs. Thus these exits have zero
new R25 mass. They are actual original I edges, not introduced paths.

At a fixed exit column the adjacent block 79 reconstructs exactly the two
old Q directions, with the same complete retained context. Their combined
increase is `ell/2<=3w_R`. Root 10 misses vertex 7. Its two actual unavailable
starts at the position j of 7 are `j+1,j-2` modulo N, distinct for N>=4;
the two old directions at each start give ONE reserve of `4w_R`. This is
spent once for both loss types and both old directions.

The complete column ledger remains

```
1-H = S0+SK+SW,
H+ell/2 <= 1,
1-H-ell/2 >= S0-3w_R+SK+SW >= w_R+SK+SW >= 0.
```

All other qualified inverse traffic stays in H. SK counts genuinely
unqualified original-K slots; SW uses each source's complete normalization.
The separated zero positions elsewhere on the mixed circle may overlap
their witness sets. None is needed beyond the ONE four-slot witness at 7.

## 6. Executed single-input N=52 control

`control.py` was hashed before execution:

```
c92aa680289c3971e81db0373be54647396ea5a774aea96cb0714f779097880e
```

Its only input is N=52, q=254, n=285. It constructs the exact graph, actual
two old directions, all eight actual pools and four shared exits. For each
of twelve physical columns it enumerates ALL five-circle adjacent blocks
and both old directions, tests literal inverse edges, recomputes original K
and complete W from every channel/release/pair/pattern, and sums the exact
Fraction ledger. There are 6,240 actual direction slots and 5,528 distinct
reconstructed old directions across all columns. The scientific output
retains the full source identities, every original operation pattern, slot
admission and all column ledgers. No maximum flow is used.

Execution began `2026-12-04T09:39:34.100901+00:00`, ended
`2026-12-04T09:39:48.703484+00:00`, exited 0, and had empty stderr. The
receipt records hashes of all scientific files. At N=52, `r=23,D=520`,
`K=W=1`, and `f=w=1/520`.

Each numbered pair in the table consists of reversal-distinct target
columns; the two attachment patterns genuinely have different full H.

| Actual columns | Complete old H | Original-qualified directions |
| --- | --- | ---: |
| T10_0, T10_1 | 423103722408937 / 493787490175980 | 506 each |
| T10_2, T10_3 | 849850600849259 / 987574980351960 | 508 each |
| V10_0, V10_1 | 2153852006789 / 2502721000260 | 508 each |
| V10_2, V10_3 | 107231084551 / 125136050013 | 506 each |
| exit79_0, exit79_1 | 3157625667 / 3719718145 | 500 each |
| exit79_2, exit79_3 | 76121172203 / 89273235480 | 502 each |

All pool SK values are zero. Each exit has `SK=3/260`, so six literal
inverse directions fail their ORIGINAL K gate; they are not admitted merely
because their W might pass. All twelve ledgers satisfy `H+S0+SK+SW=1` exactly.
Every pool has pure-channel contribution `104/151>1/2`.

For one old direction the exact losses are

```
ell_T = 1/130,
ell_V = 385945526972737067545439 / 120099141058172788208704280,
ell   = 261957014714813241522479 / 24019828211634557641740856,
ell/4 = 261957014714813241522479 / 96079312846538230566963424.
```

Both parts are strictly positive; the final row is exactly one. Each shared
exit receives exactly two selected old directions and total increment
`ell/2<=3/520<4/520`. The complete final exit loads are respectively

```
11743512185909284406329328269075643 / 13745690898246148333697210992466480,
35386737590662468540961816750323139 / 41237072694738445001091632977399440,
```

both strictly below one. These finite exact values do not replace the
all-even-N analytical argument above and do not formalize the graph proof.

## 7. Limits and rejected shortcuts

- The two active types are not two old sources. Their eight actual losses
  are combined at one old-direction vertex before the four-edge restoration.
- Borrowing 08 to repair T10 would return to the now-active V10 pool;
  borrowing 56 for V10 would return to T10. Their common borrow 79 avoids
  that circular local repair.
- The full H at distinct attachment-pattern pools need not be equal. The
  N=52 exact values above explicitly differ. Reversal symmetry alone does
  not identify the two patterns.
- A lower bound on H can certify positive withdrawal but cannot replace H
  in the coefficient defining the actual flow. The code uses exact full H;
  the analytic construction defines the coefficient by full H and bounds it.
- W=K holds for the specified witness rows and the pure inverse subfamilies;
  unchanged mixed inverses retain their own complete W.
- This witness and the local four-slot argument do not settle arbitrary
  graph overlap clusters, every choice of roots, the full R36 network, or
  the main Narayanan inequality.
