# Narayanan round 56: three actual C4s and one unbounded even circle

Date: 2026-12-05 (UTC+8). Research branch only.

Fixed target: arbitrary n>=1, simple undirected G, symmetric 0/1,
per(I+Adj(G)) >= H(G), where H counts directed Hamilton vertex
permutations, reversals separately, with no closing edge; F=complement.
**The arbitrary-graph conjecture remains OPEN.**

This round gives an analytic auxiliary source-union theorem on the exact
R50+x graph, preserving the original R50/R51 root allocations and every
original-K-qualified R21 row with complete W. It adds every actual
{4,4,4,e} profile for every even e>=28. All three actual C4s may have
arbitrary core intersections, tours and partitions with the actual
e-circle. The proof is a three-channel extension of the R55 ledgers;
it is not a proof of the arbitrary-graph conjecture.

## 1. Exact profile and common normalization

Use the exact R50+x graph and unchanged original selector/root allocation:
the R50 core, x adjacent in the core only to 0,5,10, the odd ordinary
clique O joined to all twelve core vertices, and the four original
single-bridge C5 satellites. Keep all original R50/R51 allocations.
Every source and target is reconstructed from its actual support,
complete matching, actual directed cycles and directions. No cycle is
identified with another merely because its length agrees.

For three actual C4s and one actual even circle of length e>=28, put

    A3 = 3*(2/3) + e/[2(e-1)]
       = (5e-4)/[2(e-1)]
       = 5/2 + 1/[2(e-1)],
    w4 = 1/(12 A3),
    we = 1/[4(e-1)A3],
    beta = 1/[4(e-1)A3] = 1/[2(5e-4)].

Thus

    5/2 < A3 <= 68/27 < 8/3,
    15/2 < 3A3 <= 68/9 < 8,
    24 w4 + 2e we = 1.

For an actual inverse Q of length L, with matching M of m pairs, let r
be the number of missing F incidences from Q to all matching endpoints
and J the number of double-absent attachment patterns. The unchanged
original definitions give

    K = max(0,m-r/L)/A3,
    D_I = 4Lm - 4r + 2J,
    W = D_I/(4 L A3),
    normalized edge = beta_Q/W, beta_Q=1/(4 L A3).

Admission is always the ORIGINAL K>=1. W is the complete row mass over
all actual legal I directions. No row is admitted by W alone and no
old-graph K/W is imported.

## 2. The three actual short channels: pool-only source classification

A short old row that can lose mass at an R25 pool has exactly one core
vertex in its operated triangle:

    Q=(v,a,b), v core, a,b ordinary.

The pool-specific exclusions are unchanged geometrically from R55.
For a two-core Q, the complete external-incidence table gives matching
degrees a0,b0<=4, hence

    K <= 5/(3 A3) < 1.

For an all-core Q, the R53 core-triangle incidence bounds remain valid;
their upper bounds are 1/A3 or 1/(3A3), hence also <1. These are
POOL exclusions only. They do not erase any unchanged receiving-column
inverse: every such inverse with its actual K>=1 and complete W remains
in H.

For the one-core Q above, with d=d_M(v), the exact original values are

    r=2m-d, J=0, D_I=4(m+d),
    K=W=(m+d)/(3 A3), f=1/[4(m+d)].

Since m+d is integral and 3A3 is strictly between 15/2 and 8, the
original gate is exactly

    m+d >= 8.                                             (56.1)

In particular f<=1/32<=w4. The last inequality follows from A3<8/3.

The matching geometry is exactly the R55 O/A/C classification; the
number of retained short circles does not change its core matching
incidences or the fixed-core obstruction.

* O: one wholly ordinary pair p, all other pairs core. Only p can
  produce a pool; d=4 and there are four actual outputs.
* A: one mixed pair p, all other pairs core. Only p can produce a pool;
  d=3 or 4 and there are four actual outputs.
* C: every pair is core. Let C(v,M) be the set of matching pairs passing
  the full original induced-support/deletion/selector test. Each such
  pair has four actual outputs. The R54 fixed-core classification gives:

    d=2: |C(v,M)|<=2, choose a type-1 noncollision pair q;
    d=3, m>=4: |C(v,M)|<=3, choose a type-0 noncollision pair q;
    d=3, m=3: |C(v,M)|<=2;
    d=4: |C(v,M)|<=1, choose a type-1 noncollision pair q.

The new gate (56.1) excludes d=2,m<=5, d=3,m<=4, and d=4,m<=3.
Thus every admitted C row lies in d=2,m>=6; d=3,m>=5; or d=4,m>=4.
The d=3,m=3 exception is not admitted. The table still supplies one
global q=(v,M) outside every collision pair.

For O/A, choose once the canonical endpoint pair q of the induced path
U-v, where U is the selected main odd support. For C, choose the one
global noncollision q from the table. In every case borrow q at root v,
use both attachment patterns and both directions, and obtain exactly
four legal exits. The matching-type obstruction proves these four exits
are outside EVERY R25 pool, not merely outside the pool from which a
particular loss was withdrawn. The choice is made once per actual row,
not once per circle or pool.

For one actual old row s, combine all its losses over all its actual
pools exactly once:

    ell_s = sum_(actual pools t of s) rho_t f_st,
    rho_t = max(0,H_t+h_t-1)/H_t (H_t>0), else 0.

Then 0<=rho_t<=h_t<=1. Send ell_s/4 to each of its four chosen exits.
All other edges remain unchanged. The row stays nonnegative and has
total mass exactly one. There is no additional W-1 budget.

## 3. One core-root receiving column, including THREE simultaneous channels

Fix one physical receiving column with core singleton. A short repair
arriving through an actual C4 R removes its unique wholly core block q;
the other two vertices of R are ordinary. The complete matching and
the two possible old Q directions are reconstructed from that physical
column and that actual circle. Therefore at most TWO reverse old
directions arrive through any one physical R.

The R55 missing-slot calculation applies with the new f and w4:

* For O/A, q is an endpoint pair of the induced deletion path. The
  root's adjacency word on R has three ones and one zero. Exactly two
  adjacent blocks fail the closing test, giving four actual missing
  directions. The two arriving directions contribute

      Delta_R <= 2 f <= 2 w4 <= S0_R=4 w4.

* For C with a type-1 q, at most two collision pairs exist. The same
  four missing directions pay

      Delta_R <= 2 |C(v,M)| f <= 4 f <= 4 w4 = S0_R.

* For C with a type-0 q, at most three collision pairs exist. Exactly
  three adjacent blocks fail, giving six actual missing directions, and

      Delta_R <= 2 |C(v,M)| f <= 6 f <= 6 w4 = S0_R.

The three physical C4s are distinct actual cycles. Their formal inverse
slots are indexed by (physical column, actual circle, adjacent block,
direction), so missing-slot sets from different circles are disjoint.
All THREE channels may arrive at the same physical column: sum the
three actual Delta_R terms, not a private copy of the column slack.

Let H be the complete original qualified normalized load, S0 the sum
of all structurally missing formal slots, SK the sum of all original-K
rejected slots, and SW=sum w_R(1-1/W_s) over all originally admitted
slots. Every actual circle, every direction, every unchanged qualified
inverse and every complete W is retained. The exact identity is

    1-H = S0 + SK + SW.

Only circles with actual arrivals spend their own disjoint S0_R slots.
Consequently

    Delta_short = sum_(actual arriving C4 R) Delta_R
                <= sum_(actual arriving C4 R) S0_R
                <= S0,
    H + Delta_short <= 1.                                (56.2)

This also handles the case of three simultaneous channels. A direction
that is merely another description of the same physical inverse is
deduplicated; it is never counted as a second arrival or a second slot.
The unchanged long baseline remains in H. Long restoration below uses
ordinary singleton roots and adds nothing to core-root columns.

## 4. Long old rows: one combined loss and ordinary safe roots

For a long old row s, the operated odd Q has length e-1 and its matching
has m>=3 pairs. Use the unchanged original R50/R51 allocation. For every
complete deletion matching D, its exact allocation satisfies

    sum_v h_D(v) <= 1.

For each borrowed pair p, each root v has at most four actual outputs.
Since rho_t<=h_D(v), summing first over roots and then over all m pairs
gives the one combined row-loss bound

    ell_s <= 4m beta/W_s.

No active support, tour, direction or pool receives another copy of the
same row loss. The total number k of core vertices in the THREE retained
actual C4s is an invariant of this long row. At least four further core
vertices lie in a pool deletion matching, so an actually affected row
must have k<=8 and Q has at most 8-k core positions. If k>8, no pool
matching can exist and the row has zero loss, so it is left unchanged.
If b_s is the actual number of core vertices of Q, the number g_s of
ordinary Q vertices whose two cyclic neighbors are ordinary satisfies

    g_s >= e-1-3 b_s,
    g_s >= e-25  if k=0,
    g_s >= e-22  if k=1,
    g_s >= e-19  if 2<=k<=8.

All active-row bounds are positive for e>=28. Borrow every actual matching pair at every
such root, with both patterns and both directions. These are 4m g_s
distinct legal exits. An ordinary root sees all remaining matching
endpoints, so none is an R25 pool. Distribute the ONE ell_s uniformly
over all these exits. Each edge receives at most

    ell_s/(4m g_s) <= beta/(g_s W_s).

At an ordinary-root receiving column, let L be the complete original
normalized load of all qualified long inverses. The unchanged shared
allocation, grouped by actual borrowed pair and root, gives the
termwise bound

    Delta_long <= L/g,

where g=e-25, e-22 or e-19 according as k=0, k=1 or k>=2. All admitted
long inverses keep their complete W. There are 2e formal long directions,
each of raw weight beta, and W>=K>=1 on admitted rows, so

    L <= 2e beta = e/(5e-4).                              (56.3)

The long policy is one distribution per actual old row. A row with
zero loss is unchanged.

## 5. Complete ordinary-root column bounds without pool-only exclusions

Fix an ordinary singleton receiving column. There are at most 24 formal
short inverse directions: eight for each of the three actual C4s. For
ANY such direction that is actually admitted by the ORIGINAL K gate,
with its own complete m,r,J and L=3, we have

    K=max(0,m-r/3)/A3 >= 1,
    3m-r >= 3A3 > 15/2.

Since 3m-r is an integer and 3A3<8, this forces

    3m-r >= 8.

The complete original row denominator is

    D_I=4Lm-4r+2J=12m-4r+2J
       =4(3m-r)+2J >= 32.

Its actual normalized edge weight is exactly

    beta_Q/W = [1/(12A3)]/[D_I/(12A3)]
             =1/D_I <=1/32.

This is an ordinary receiving-column estimate from the actual original
K and complete W. It does NOT use the pool-only two-core/all-core
exclusions from section 2. It applies to every admitted short inverse,
whatever the core intersection of its actual C4. Summing all three
physical circles, including the possibility that all three channels
arrive in this same column, gives the complete short baseline bound

    H_short <=24/32=3/4.                                  (56.4)

If k=0, all three C4s are wholly ordinary. Then every short inverse has
r=J=0, W=m/A3, and exact weight 1/(12m). The sharper complete baseline is

    H_short =24/(12m)=2/m<=2/3.                           (56.5)

Combine these with (56.3) and Delta_long<=L/g. The COMPLETE physical
column, retaining all three actual short baselines and the entire
qualified long baseline, is bounded by:

    k=0:
      2/3 + (1+1/(e-25))*e/(5e-4) <= 16/17;

    k=1:
      3/4 + (1+1/(e-22))*e/(5e-4) <= 101/102;

    k>=2:
      3/4 + (1+1/(e-19))*e/(5e-4) <= 101/102.

All three inequalities hold for every real e>=28. Exact differences
are respectively

    16/17 - bound(k=0)
      = (e-28)(19e-50)/[51(e-25)(5e-4)] >= 0,

    101/102 - bound(k=1)
      = (e-28)(41e-154)/[204(e-22)(5e-4)] >= 0,

    101/102 - bound(k>=2)
      = (41e^2-1179e+3724)/[204(e-19)(5e-4)] > 0.

The last numerator is positive at e=28 and has positive derivative
for e>=28. These are full-column estimates, not per-channel copies of
residual capacity. The proof does not use pool-only exclusions to
discard any receiving-column inverse. In particular the three short
baselines remain together in H while the long increment is charged once.

## 6. Source-union compatibility and the genuine positive-loss witness

The new residual profile has exactly four actual even circles:
three C4s and one e-circle. It is disjoint by actual cycle-count
invariant from the earlier {4,e} and {4,4,e} domains, the R52
five-circle domain, and the all-long domains. No source is duplicated
under a second profile name. The R51 local C6 witness is not a source
union and is not promoted.

The old empty-pool estimate does not dispose of this profile. At m=3,

    m-(2m-4)/(e-1) - A3 = (e-6)/[2(e-1)] > 0.

Thus the strict empty-pool hypothesis fails throughout e>=28; the
positive-loss case below is real and must be handled by the new table.

For every even e>=28, use the actual C7_56 root-1 witness with
q=e+7, n=e+39 and complete matching

    M={06,23,45,o0o1}.

The original root allocation is h=2/3. The operated triangle has
m+d=8, so

    K=W=8/(3A3)>1, f=1/32.

There are four actual pools. At every one, all three actual short
circles remain and each supplies eight qualified inverse directions
of weight 1/32. Hence the complete original pool load satisfies
H>=24/32=3/4. Its exact withdrawal fraction obeys

    rho=1-1/(3H)>=5/9.

The row therefore has one genuine combined positive loss

    ell_s = (1/32) sum_(four pools) rho >= 5/72 > 0.

This is an unbounded analytic witness, not a finite graph-order
extrapolation. It proves that the new short policy is needed on actual
qualified rows. It does not assert a deficient full-I cut.

### 6.1 A named full physical column with THREE simultaneous positive-loss channels

A separate exact target is recorded in
[audit/narayanan01/round56/THREE_CHANNEL_POOL_COLUMN.md](../audit/narayanan01/round56/THREE_CHANNEL_POOL_COLUMN.md).
It has root 1, matching {06,23,45}, three actual ordinary C4s
R1=(o0,o1,o2,o3), R2=(o4,o5,o6,o7), R3=(o8,o9,o10,o11), and L_e.
The selected core support is U=(0,1,2,3,4,5,6), with the four original
single-bridge C5 satellites. For each actual C4, its four adjacent
blocks and two old-triangle orientations give eight distinct original
R21 inverse rows. Thus the same physical target has 24 qualified short
inverse directions, eight from each actual circle.

For every such old row, m=4, d_M(1)=4, r=4, J=0, D_I=32, and its
complete normalization is
A3=Phi(two retained C4s + L_e)+2/3
   =3*(2/3)+e/[2(e-1)].
Consequently its ORIGINAL K=W=8/(3A3)>1 and its actual normalized
edge is 1/32. The full old short baseline is at least 24/32=3/4.
The new R25 source has demand h=2/3 at this target, so the one shared
withdrawal fraction is rho=1-1/(3H)>=5/9. Each actual C4 channel
therefore loses at least (8/32)*(5/9)=5/36 at this SAME physical
column; all three together lose at least 5/12. The long inverse traffic
is retained in H and only increases the common rho.

The 24 old inverse rows have residual profile {4,4,e} and belong to
the already-covered R55 old-source domain. The new R25 source row has
profile {4,4,4,e}. This is one named actual column with three positive
channels, not a claim that these 24 ancestors are newly admitted R56
sources or that every R56 column has this pattern. The exact-rational
checker and output are
[audit/narayanan01/round56/verify_three_channel_pool.py](../audit/narayanan01/round56/verify_three_channel_pool.py)
and [three_channel_pool_output.json](../audit/narayanan01/round56/three_channel_pool_output.json);
the execution receipt is
[audit/narayanan01/round56/three_channel_pool_receipt.json](../audit/narayanan01/round56/three_channel_pool_receipt.json).


## 7. Evidence boundary and remaining obligations

The analytic statements in sections 1--6 establish the auxiliary
{4,4,4,e} source-union extension on exact R50+x, subject to the
inherited R50/R51 selector, fixed-core incidence and shared-allocation
lemmas cited above. The new arithmetic bounds were independently
recomputed symbolically; no finite e sweep is used.

The original analytic R56 proof was not itself a Lean theorem. A
separate arithmetic/capacity contract was subsequently added in
Narayanan56ThreeShort.lean and independently compiled successfully by
R56 run 47417170129 (job 145335854296), source SHA256
f3ad7749cd880ca24ec3888e52d3ee188a8c37891c81b4424f035aca8a7c003f.
That module formalizes the A3 bounds, original one-core integer gate,
1/32 edge cap, 24-slot 3/4 sum, three-reserve additivity and ordinary-root
rational ceilings. It does NOT formalize the graph geometry, original
source identities, pool exclusions, selector compatibility, allocation
provenance or full source-union theorem. The arbitrary-graph conjecture
remains OPEN.

No direct-column failure, necessary R36 relay, or deficient unrestricted
full-I cut is claimed. The R36 residual-network method remains available
only if a later actual direct-column ledger fails. The arbitrary-graph
Narayanan conjecture remains OPEN.
