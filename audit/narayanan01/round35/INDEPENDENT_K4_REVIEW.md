# Independent review: ROUND35 K4 replacement family

Reviewed against repository HEAD `1c8d25b8d7532f6b45b98682cac70b80bb433514`.
Read ROUND21/22/23/24/25/27/32/34. This is an independent mathematical
review of the user-supplied construction, not an assertion about the full
Narayanan conjecture. No Lean/Lake/CI run. No repository edits or push.

## 1. Precisely quantified family

Let B >= 4, M = 2B-5, N = 2M+1. The graph F has an induced cycle
U = C_N, B disjoint K4 blocks X_i, and four induced C5 satellites S_h.
Every U-to-X_i pair is an F edge. There are no edges between distinct
X_i. Each S_h has exactly one bridge to the same fixed U vertex, and no
other cross edges. Vertex order puts U before every S_h. Thus F is
connected. There are n = 8B+11 vertices.

Write D_v for the unique consecutive matching on U-v. The original
zero-domino pool consists of all targets

  t(v; R_1,...,R_B; epsilon_1,...,epsilon_4),

with singleton v, matching D_v, one actual directed Hamilton 4-cycle R_i
in each X_i, and the four directed S_h. Each X_i has SIX actual directed
4-cycle identities, not merely two orientations of a fixed tour. There
are 6^B * 2^4 groups, each with N targets and two U-orientation sources.

In fact these are ALL ROUND25 empty-path zero-domino sources in F. To
see this, a bridge lies on no cycle. An induced cycle of length >= 5 in
the core cannot contain an X_i vertex with >= 3 U vertices, since that
vertex would have induced degree >= 3. If there are at most two U
vertices, deleting them leaves paths inside cliques; the complete U-X_i
joins imply each segment between the two U vertices has at most one
internal clique vertex in an induced cycle. Its length is then at most
four. Thus the only induced odd cycles of length >= 5 are U and the four
S_h. ROUND25 requires odd k >= 5, so all five are used. All remaining
vertices lie in disjoint K4s, and with no 2-cycles the even cover is
exactly one directed 4-tour per block.

## 2. All old inverses of all pool columns

Fix one actual directed target and one displayed R_i. Its four adjacent
two-vertex blocks p give four distinct old matchings p + D_v. The other
two vertices a,b, together with v, form a triangle T. Its two directions
are distinct old sources. All these reconstructions are legal, with no
additional choice of a retained odd cycle. Thus there are exactly 8B
structural I inverse identities. No other I inverse is possible since
every displayed even cycle has length four.

Every inverse has k=5, old matching size m=M+1, B-1 retained C4s, and

  A = 2(B-1)/3 + 2/3 = 2B/3,     w = 1/(12A) = 1/(8B).

Let s have T={v,a,b}, p=X_i\{a,b}, D_v as above. Its full triangle-channel
output count is exactly

  D = 4M + 8 + 12 = 8B.

The terms are: root v borrows any of M U pairs (two patterns, two
directions); root a or b borrows either of the two endpoint U pairs (one
pattern, two directions for each choice); any of the three roots borrows
p (two patterns, two directions). Other root-a/root-b U pairs are
illegal. Distinct roots change the singleton; distinct borrowed pairs
change the remaining matching; the two patterns have distinct cycle
edge sets and reversal is distinct. Thus there are no within-row
duplicates.

Every S_h has at most one edge to matching vertices, whereas an I move
needs two different cross edges. Its actual degree is zero and its K
summand is zero. In the triangle channel only v-to-D_v has missing F
edges: r=2M-2. Therefore

  K_k = ((M+1) - (2M-2)/3)/(2B/3) = (M+5)/(2B) = 1,
  W_I = D w = 1.

All 8B inverse identities are qualified. Pool-column old load is exactly
1. This calculation is invariant under every displayed R_j tour and
each S_h direction, so it establishes all groups simultaneously.

## 3. Exact collision mass and deletion-only obstruction

An old s enters the original pool iff it operates at root v and borrows
p. That operation produces four distinct directed tours in X_i, the
ones containing both complementary pair edges {a,b} and p. The other
two directed tours in K4 have neither as adjacent blocks.

All other old outputs also fail the exact ROUND25 induced-cycle inverse
test, not just membership in this chosen pool:

* Root v borrowing a U pair q leaves p in the output matching. The
  recovered support contains v, both p endpoints, and at least one
  remaining U neighbor of v. Thus its induced degree at v is >= 3.
* Root a or b borrowing p has at least 2M U neighbors in the recovered
  support. Borrowing a U pair leaves 2M-2 U vertices plus the two p
  endpoints, still giving degree 2M >= 6.

Thus B_s = 4w = 1/(2B), while W_I-1=0. With h0=2/N,

  h0 B_s = 1/(B N) > 0 = W_I-1.

This is a genuine original-domain failure of ROUND27's exact per-row
condition. Every original group has C_g=0 and d_g=2. Every row entering
it has a_s=0, and any other row has B_sg=0. Hence ROUND32's deletion-only
cut fails even for one group: 2 <= 0 is false. The replacement below is
not a feasible instance of that deletion-only network.

An s is shared by exactly four original groups, all differing only in
the displayed tour of X_i; root v, p, the other displayed cycles, and S
directions are recoverable from its actual identity. Removing its four
edges once removes exactly 4w, not a budget per group.

## 4. Uniform redistribution to mixed C4 columns

Delete all four original-pool edges of each such s. For the 4M existing
legal outputs at root v borrowing q in D_v, increase each edge by w/M.
The added row mass is 4M(w/M)=4w, so every modified old row remains 1.
All other qualified ROUND21 rows retain every baseline edge.

Fix any increased target. It has singleton v, matching

  {p} union (D_v minus {q}),

the mixed actual C4 C on {a,b} union q (which contains both pair edges
ab and q), the B-1 untouched R_j, and the four S_h. Its total Phi is
2B/3, so every inverse baseline I edge is w, including ones which were
not increased.

### 4.1 Every untouched-R_j inverse is unqualified

Such an inverse triangle contains v and two X_j vertices, j != i. Its
matching consists of p, M-1 U pairs, and a borrowed pair in X_j. Let d'
be the number of F neighbors of v among those 2(M-1) remaining U
vertices. It is 1 when q is an endpoint pair, and 2 otherwise. The G
cross-edge count is

  r' = 4 + 2(M-1) - d'.

The first 4 are the two triangle X_j vertices to the two p vertices in
the different block X_i. It is essential that d' is an F-neighbor count
and is SUBTRACTED from the number of possible G cross pairs. The K bound
is exactly

  K' = (M+1+d')/(2B) <= 1-1/B < 1.

Again S_h summands vanish. No inverse from an untouched R_j is in the
ROUND21 selected row set. This excludes all four adjacent blocks and
both triangle directions of every possible displayed tour, not a
representative orientation.

### 4.2 The mixed-C4 inverse ledger is exact

There are four adjacent borrowed blocks on C.

* Borrow q: gives the original triangle on v,a,b, with its two
  directions. Both are qualified and modified rows.
* Borrow ab: requires v adjacent to both endpoints of q. This is
  impossible because the two U-neighbors of v lie in different D_v
  pairs.
* The other two blocks are mixed (one U and one X_i vertex). Such an
  inverse is legal only if the remaining U endpoint is adjacent to v.
  For an internal q neither is legal. For an endpoint q exactly one is
  legal, with two old triangle directions. Writing q={y,x} with y the
  neighbor of v, its old triangle is {v,b,y}, and its matching includes
  p, D_v minus q, and {a,x}. The G cross count is exactly

    r'' = (2M-3) + 1 + (2M-2) = 4M-4.

  These terms come from v-to-remaining-U, v-to-x, and y-to-remaining-U.
  Thus K''=max(0,7-M)/(2B)<1 for all B>=4. Both are unqualified.

Consequently an increased mixed column has exactly TWO qualified
baseline inverse edges, both increased by w/M. Its exact total is

  2w(1+1/M) = (M+1)/(4 B M) < 1.

This is stronger than the sufficient coarse bound
(1+1/M)/B obtained by retaining up to eight mixed-cycle inverse slots.

### 4.3 Other already admitted traffic

ROUND22 triangle splitting has E empty, so it cannot reach a column with
B long even cycles. The formal triangle v+p exists but its inverse has
nonempty E and is outside that admitted splitting layer. No ROUND25
zero-domino inverse enters a mixed column, by the degree >=3 test in
§3. ROUND23/24 empty-path zero-domino rows are included in this same
exclusion; nonempty-path versions output path length at least two.
Old one-odd S/C/P and modern A/P/B outputs have at most two odd cycles,
whereas the present targets have four. Connected F excludes the
independent-odd-component extension. The inverse I list above is
complete for the k=5 target spectrum.

## 5. One common column table

Original pool columns: all old I load is removed; the two new
U-orientation rows send 1/N each, giving load 2/N < 1. Each new row has
N outputs and mass 1.

Increased mixed columns: exact load (M+1)/(4BM) < 1 as above.

All other columns: no edge is increased and no new row enters; their
previous load bound is preserved.

Every modified old row is exactly 1; every unmodified qualified ROUND21
row remains at least 1; all new zero-domino rows have mass 1. These
three column classes are disjoint and each shared row is counted once.
This proves a common weighted Hall certificate for ALL qualified
ROUND21 full-cover I rows together with ALL ROUND25 empty-path
zero-domino sources in F_B. It does not prove per(I+Adj(G))>=H(G) for
these graphs, since these are selected source layers rather than all
negative objects of the signed identity, and certainly is not the
arbitrary-n conjecture.

## 6. Independent double-defect alternative

Since M>=3, D_v has at least M-2>=1 internal pairs q, neither endpoint
adjacent to v in F. For each actual old row s choose one such pair by
the fixed vertex order and one of the two legal cross patterns
deterministically. Delete the same four pool edges. Increase only the
chosen pattern's two directed outputs by 2w each. The row gains 4w and
remains 1.

Every used mixed column is an internal-q column. By §4.2 it has only
the two qualified baseline inverse identities. Each of their edges is
either unchanged at w or increased to 3w, so its total load is at most
6w=3/(4B)<1. The all-group and all-tours source recovery above applies
unchanged. This gives a second valid replacement certificate. The two
certificates may be convexly mixed; they do not require a duplicate
row-capacity reservation. This confirms the proposed double-endpoint
defect rule on the present family, without claiming its general
cross-pool extension.

## 7. Targeted mechanical corroboration

`check_k4_local.py` uses only the Python standard library and no
repository code. It constructs F_4 and checks all seven U roots, four
blocks, six borrowed pairs per block, and both old triangle directions
(336 actual old rows). It explicitly generates all legal I outputs in
all five channels. It then checks all six actual directed tours at
every varying block and all inverse slots of every touched mixed
column. Spectator tours/directions are covered analytically above,
not falsely claimed to have been exhaustively instantiated.

Observed output:

* all 336 old rows: D=32, K=W=1;
* six actual C4 tours found in each block;
* 168 pool-column checks: each has 32 K=1 inverses;
* 2016 distinct mixed columns: mixed-cycle formal inverse count 2 or 4,
  qualified inverse count always 2;
* untouched-K4 inverse K is 5/8 or 3/4;
* extra endpoint-mixed inverse K is 1/2;
* mixed baseline 1/16, after uniform redistribution 1/12.

The script is a local-identity reproduction, not a proof by finite
graph-order enumeration. The unbounded result rests on §§1-6.

## 8. Remaining obligation

The family succeeds because the other displayed-K4 inverse rows on the
replacement columns fail the ORIGINAL K gate, and induced support
recovery excludes every other zero-domino group from those columns.
For general F these exclusions need not hold. A general replacement
network must use all actual baseline occupation, count each old row's
deficit once across the union of cleared pools, and reserve each
invalid inverse block's capacity once across all claimants. Universal
feasibility remains unproved. No conclusion is claimed for k=3,
nonempty residual paths outside the earlier conditional results, or
the entire Narayanan inequality.

## Appendix A. Independent restoration of ROUND29's near-join example

Read ROUND29 §4-5. This graph has Q=C5 and one induced R=C4, with a
matching of FOUR missing F cross pairs between Q minus v0 and R; it is
not the complete-join example. The four satellites have only one core
bridge each and cannot operate in I. Each inverse triangle has A=2/3
and edge weight 1/8.

At v0 all four borrowed adjacent R pairs are legal, each with two old
triangle directions. The exact missing-cross count is 2 inside R, 2
from v0 to Q minus v0, and 2 from the two R-complement vertices to their
matched Q vertices: r=6, hence K=3/2. Thus H_I(t_v0)=1.

For a root v != v0, let r0 be its unique R non-neighbor in F. A legal
borrowed R pair p must contain r0, and exactly two adjacent R pairs do.
The inverse triangle avoids r0. Its missing-cross count is now 2 inside
R, 2 from v to Q minus v, 1 from v to p, and 2 from the two other
triangle vertices to their matched Q vertices: r=7. Thus K=1, and all
four formal inverse identities are still qualified. Therefore

  H_I(t_v0)=1,    H_I(t_v)=1/2 for every v != v0.

This is exact, not merely an upper bound. Each Q-orientation row can
send 1/4 to the four nonexceptional roots and zero to v0. Every one of
the five columns then has total load exactly 1, with every old I edge
unchanged. The same construction works simultaneously for both actual
R directions and all 16 S-direction assignments: those components are
visible in, and recovered from, each target. Other zero-domino groups
have disjoint targets by the induced-support inverse test. No row
budget is spent at all.

For the comparison with ROUND27, the nonexceptional inverse rows have
K=1 but still have W_I>=3/2. Here is the missing justification if a
complete all-roots comparison is desired. Relabel R=(0,1,2,3), p={0,1},
and let 0 be v's missing neighbor. On this one borrowed pair there are
two double-G patterns: at root v the two missing diagonals 2-0 and
3-1; and at root 2 the two missing edges v-0 and 3-1. The actual degree
identity is D=4Lm-4r+2u=36-28+2u, with u>=2, so D>=12 and W_I>=12/8.
The v0 inverse rows already have W_I>=K=3/2.

Every such old row has only the root-v/borrow-p collision. There is one
legal pattern, hence exactly two directed collision outputs and
B_s=1/4. For either root in R minus p, borrowing p leaves three F
neighbors in Q minus v, incompatible with an induced C5. Borrowing a Q
pair leaves matching support p plus another Q pair, with at least two
cross F edges in addition to its two internal pair edges. This has at
least four edges and is not P4, regardless of the root. Thus the
complete collision loss is h0 B_s=(2/5)(1/4)=1/10, well below the old
surplus at least 1/2. ROUND27 also covers this example, as claimed.
For all-root prose, write the generic root v rather than applying the
name v0 to nonexceptional rows; their K bound is different even though
their actual W bound suffices.

## Appendix B. Independent restoration of ROUND31's 45-C4 example

Read ROUND31 §5. Its Q=C189 has 94 target dominoes, so an inverse old
row has m=95. The 45 displayed induced C4s give Phi=30 and edge
weight 1/360. For each root and every actual displayed R_j, all four
adjacent borrowed pairs are legal and both old triangle directions
occur. The inverse row has r=186+2=188: the 186 are v-to-Q minus v G
edges, and the 2 are the C4 diagonals between p and its complement.
Thus K=97/90>1. Each of the four S channels has zero degree and zero K
contribution, since it has only one core bridge.

The exact full triangle degree is

  D=4*94+8+6=390,     W_I=390/360=13/12.

At every original target there are exactly 45*8=360 qualified inverse
identities, of weight 1/360, so the old column is exactly 1. There are
no other I inverse types. The standard four-retained-odd-cycle and
connectedness exclusions remove the older single-odd, modern and
component-extension traffic. ROUND22 has E empty; zero-domino source
groups are target-disjoint by recovery.

Take h0=2/189. For every old row, scaling all its edges that enter the
union of the selected groups by 1-h0 costs at most h0 W_I, counted once
across that union. Since h0<1-1/K=7/97, the remaining mass is at least
(187/189)(97/90)>1. Each target old load becomes 187/189; the two new
Q-direction rows contribute 1/189 each, filling it to 1. This remains
true simultaneously for all 2^45 actual C4-direction assignments and
all 16 S-direction assignments. The directed retained cycles remain
visible in the targets, and the per-row fraction bound is global, not
one budget for each group.

The structural gate evaluates to exactly 2, while ROUND30's sufficient
gate fails at 95<493. ROUND27 also succeeds (indeed the exact collision
mass is two edges, 1/180, far below surplus 1/12 after h0 scaling).
Thus the old source example and its advertised comparison with the
ROUND30 sufficient gate are valid. It gives no expansion beyond
ROUND27 and no answer to the general ROUND30/ROUND27 domain comparison.

No additional numerical enumeration was used for either appendix.
