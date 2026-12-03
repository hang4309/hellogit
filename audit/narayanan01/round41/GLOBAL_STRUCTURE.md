# ROUND41 global-port all-cover theorem: author derivation

Date: 2026-12-04 (UTC+8). Author: research subagent
`round41_global_structure`, not an independent verifier.
Starting research HEAD: `3cbca09c21ce742ef0540a15e6acd5af7a3f8cb2`.

This note proves a single simultaneous extension on the SAME global-port
graph of ROUND40, for every even q >= 28: all original-qualified ROUND21
old rows together with ALL ROUND25 rows, including every mixed and split
even cover. Pure groups are included once and rerouted in this one table.
The permanent/Hamilton inequality and source classes outside this union
remain open. No finite experiment is used as an infinite proof.

## 1. Actual graph, all source identities, and one initial table

Use U=C7, vertices u_0,...,u_6, and seven original clique supports B_i of
size q. Each B_i has a marked vertex y_i and seven ordinary ports P_i.
Put P=union_i P_i, |P|=49. Every port is adjacent to every core vertex
in union_i B_i. Other interblock edges are absent. Every ordinary core
vertex is adjacent to all of U; y_i is adjacent only to u_i in U.
Four C5 satellites are each singly bridged to u_0. There are no other
satellite edges. Let N_i=B_i minus P_i, so |N_i|=q-7; N_i includes y_i.
Distinct N_i are anticomplete. All y_i are nonports.

The graph is connected, has 7q+27 vertices, and is exactly ROUND40's
global-port graph. No interface-region graph is substituted.

The ROUND40 induced-support classification remains applicable to ALL
covers: each mark is simplicial; after excluding marks a port is universal
on core union U; the remaining core pieces are cliques complete to U.
An induced cycle of length at least five using an ordinary core vertex
cannot contain three U vertices, and with at most two U vertices the
clique segments make it length at most four. Satellite bridges are on no
cycle. Therefore the only induced odd supports of length at least five
are U and the four satellites. Every ROUND25 source uses all five, and
the original fixed order selects U. Its remaining core vertices have an
arbitrary actual even cover E; no pure-support assumption is imposed.

Each group consists of the two actual U directions with all retained
actual cycle directions fixed. Its seven pool columns have singleton v
in U, the unique alternating matching D_v of U minus v, all four
satellite directions and the same E. Different groups' actual pools are
disjoint by the original ROUND25 reconstruction. The two source directions
remain separate rows. Reversal is never identified.

Start with the FULL original-K-qualified ROUND21 table, normalized once:

    beta_st = 1/(4 L Phi),  W_s = sum_t beta_st >= K(s) >= 1,
    f_st = beta_st/W_s,     sum_t f_st = 1.

Here for an I output through old odd cycle C, L=|C| and Phi=Phi(E_t).
The full W includes every old root, borrowed pair, legal pattern, actual
output direction and odd channel. There is no extra W-1 allowance.
No unspecified prior R40 increments are frozen on top: this replaces the
previous pure-group allocation with one joint table for the entire union.

## 2. Which actual old rows can lose pool flow

An actual inverse of a pool column consumes an actual R in E and one
adjacent core pair p in R. It restores

    C = v + (R minus p),  old matching M = D_v union {p}.

Thus m=4, C contains exactly one U vertex v, and the four retained odd
cycles are the satellites. Each satellite has at most one F edge to M,
so its r=e_G(satellite,V(M)) is at least 39. Its positive K term is zero
(5*m=20), and it has no legal I operation, which would require two
distinct cross edges. In particular

    K(s) = (4-r_C/L)_+ / Phi(E_t).

If E has e>=8 actual cycles, Phi(E)>e/2>=4, so every pool inverse has
K<1. Such a pool has zero old load and needs no withdrawal. Thus all
changed rows arise from e<=7, though the outside estimates below need no
enumeration and do not use a further small-e assumption.

For any actual pool-incident old row, v and p are determined by its old
matching and old C. A pool operation must release that same v and borrow
that same p. There are at most four pool outputs, across all groups,
because of two cross patterns and two output directions. For a mixed
circle some patterns may be illegal. We use only the upper bound four.
All these outputs and all replacement outputs below have the same actual
even-length multiset, hence the same Phi and beta=1/(4L Phi).

## 3. Four exits when C contains a nonport

Choose a root z deterministically as follows.

1. If C contains a mark, choose its least mark. Distinct marks are
   nonadjacent, so both of its cyclic neighbors are ordinary core vertices
   except possibly the unique U vertex v.
2. If C has no mark but contains a nonport, choose the least ordinary
   nonport. Again both neighbors are ordinary except possibly v.

If neither neighbor is v, borrow any fixed D_v pair. Both ordinary
neighbors see both endpoints, so both patterns and both directions give
four distinct legal I outputs.

If one neighbor is v, the other is ordinary. The two U-neighbors of v
lie in two different D_v pairs. Borrow each of those two pairs in the
unique pattern connecting v to its U-neighbor, and take both directions.
These are four distinct legal I outputs; the borrowed pairs differ and
therefore so do the remaining actual matchings.

Every chosen output has nonport root z. Its matching contains four U
vertices and the two core vertices of p, and its created actual even
circle R_* contains exactly three U vertices. Other actual even circles
contain no U. Its recovered seven-vertex new support is not U and cannot
be a satellite, so every exit is outside EVERY ROUND25 pool.

### 3.1 At most four marked actual directions, globally

Fix an actual replacement column t from this recipe. An old source whose
flow is increased here must have an actual U-pool output, so its old
matching contains six U vertices. The current matching of t contains
four. Its inverse borrowed block must therefore be a U-U pair in R_*.
There is no U vertex in another actual even circle. The three U vertices
in R_* induce at most two C7 edges, so R_* has at most two adjacent U-U
borrow blocks. Each reconstructs at most two old directions. Thus at
most FOUR actual incoming edges can be increased at t, across every
originating group, every old root and every source orientation.

This proves the multiplicity afresh for arbitrary mixed covers. It does
not import ROUND40's two-direction claim or ten-donor assignment.

### 3.2 All inverse channels share enough actual structural deficit

Let t have nonport root z in N_i. Each of the six foreign N_j consists
of root nonneighbors. The even circles of t contain 7q vertices in total:
7q-3 core vertices and three U vertices. Among foreign nonports, only the
two vertices of p can be missing from these circles. Hence the number Z
of root nonneighbors in all actual even circles obeys

    Z >= 6(q-7)-2 = 6q-44.

For an actual directed R=(a_j) of length l, write x_j=1_{z a_j in F}.
The adjacent borrow block (a_(j+1),a_(j+2)) is inverse-usable only if
x_j=x_(j+3)=1. Every zero x_j forbids a DISTINCT such block. If z_R is
the number of zeros on R, at least z_R blocks are unusable. Each block
has two old-direction slots of formal weight

    w_R=1/[4(l-1)Phi].

Both unusable slots have actual old weight zero. Retaining ALL other
baselines, original-qualified or not, gives the lower bound

    sum_R (B_R-L_R)
       >= sum_R 2 z_R w_R
       >= (6q-44)/[2(7q-1)Phi].                 (GS.1)

We used l<=7q, not an assumed missing block in a particular mixed channel.
The actual complete L_R may be smaller still because of K exclusion or
normalization, but no such extra deficit is spent.

If each of the at most four marked incoming edges is increased by at
most h w_R*, h=2/7, then because |R_*|-1>=3,

    total increment <= 4h w_R* <= 2/(21Phi).   (GS.2)

The exact remaining column margin is at least

    [(6q-44)/(2(7q-1)) - 2/21]/Phi
      = (49q-460)/[21(7q-1)Phi] > 0           (GS.3)

for every q>=28 (indeed this estimate alone holds for q>=10).
This is a single actual-column sum over all channels, including every
unchanged old competitor. No source row receives a private copy of it.

## 4. Four exits when C consists of v and ports only

There remains the case C={v}+ports. This includes old triangles and
circles with only two ports; no stock of seven ports is assumed.

In D_v there is exactly one pair a with BOTH endpoints nonadjacent to v
in U=C7. The other two pairs each contain one of v's two U-neighbors.
Release v itself and borrow this type-0 pair a. Both old cyclic neighbors
of v are ports and see both endpoints of a. Thus the two patterns and
two output directions give four distinct actual legal I outputs.

The output root remains v in U, while its matching is (D_v minus {a})
union {p}. The recovered seven-vertex support includes core pair p and
omits a, so it is not U and not a satellite. These outputs are outside
all ROUND25 pools. Their root class U is disjoint from the nonport-root
outputs in section 3.

At any such actual target, the only U vertices in all even circles are
the two adjacent vertices of a in R_*. Every old pool-incident source
increased at this target must recover six U matching vertices, hence
must borrow that very block a. There are at most TWO marked actual old
directions, even after combining all originating groups.

The root word on R_* has two consecutive zeros (a) and ones at all the
ports. A block with endpoint word x_j=x_(j+3)=1 is usable. Directly from
these two zero positions, the number of unusable blocks is exactly three
when |R_*|=4 and four when |R_*|>=6. In particular, the real missing-slot
deficit in this same actual R_* is at least 6 w_R*. All other channels'
complete baselines remain included. The two possible increments sum to
at most

    2h w_R* = (4/7) w_R* < 6 w_R*.             (GS.4)

Thus the shared actual-column budget is more than sufficient, including
for the short ports-only old triangle. The defect of always moving to
another root disappears by choosing a legal same-root type-0 output.

## 5. One simultaneous flow for every actual group

For every R25 pool column t, calculate its FULL initial normalized old
load H_t=sum_s f_st. Put h=2/7 and

    delta_t=(H_t+h-1)_+,
    lambda_t=delta_t/H_t if H_t>0, else 0.

Since H_t<=1, 0<=lambda_t<=h. Withdraw exactly lambda_t f_st from each
old incoming edge into that pool. This is the minimum column withdrawal,
not preclearing a pool. Pool columns are disjoint across actual groups.

For each actual old row s, add its losses across ALL pools ONCE:

    ell_s=sum_(pool t) lambda_t f_st
         <=4h beta/W_s <=4h beta.

Choose the four exits from section 3 or 4 according to its actual C,
and add ell_s/4 to each. Each individual increased edge is at most
h beta. Old rows with ell_s=0 remain unchanged; all rows have exactly
their initial total one after the transfer. Sections 3 and 4 already
proved all outside budgets before this withdrawal, and their root
classes are disjoint. They therefore protect all losses simultaneously.

Give each of the two actual new directions weight 1/7 at every one of
its seven pool columns. Its row sum is one. A pool ends at
H_t-delta_t+h<=1. Every other changed column retains its complete old
baseline and satisfies (GS.1)-(GS.4). Every unchanged column remains at
most one. Consequently all original-qualified R21 rows and ALL R25 rows
on this same graph have a common unit-row, at-most-unit-column table.

There is no old/new row overlap: old rows have m=4 when affected, whereas
new rows have zero 2-cycles. Previously admitted actual pure rows are
members of this union once, not another demand of size two. Different
satellite directions, actual tours, roots and old orientations remain
separate throughout. The proof gives all joint cuts for this source union
by one explicit legal flow; it does not claim a deficient unrestricted cut
or a proof of the main inequality.

## 6. Strictness, routes discarded, and remaining scope

The graph and original selector are unchanged from ROUND40. The already
proved pure pools still have total direct residual below two, and the
q=28 boundary rows still have K=W=1 and no same-root outside output.
Those rows contain a nonport mark, so they now use section 3. Mixed covers
with no actual pure B_i donor circle are included without a donor-circle
hypothesis; genuinely cross-block nonport segments and arbitrary port
counts are allowed. Pure and mixed proofs are not merely placed side by
side: section 5 is a new single all-group table using their combined losses.

An initial candidate only repartitioned seven ports among seven circles
with monochromatic nonport supports. Its pool and donor formulas transfer
from ROUND40 but it is close to port-twin symmetry and does not address
short/strongly mixed consumed circles. It is superseded by the all-cover
proof above and is not the mathematical endpoint.

A second attempted route kept global-port roots and sought a large pure
or almost-pure donor J. Such a J need not exist in mixed covers. This note
does not repair that hypothesis; it uses nonport roots and their proven
foreign-clique missing slots instead. The ports-only residual branch uses
the actual type-0 matching pair. Neither static cap failure nor absence of
a chosen donor is labelled Hall failure.

Still open: arbitrary F; arbitrary selector support beyond this U=C7
structure; source classes not in R21-qualified union R25; k=3 shared target
layers; unqualified K<1 old rows; unhandled nonempty residual paths; and
the original arbitrary-n symmetric 0/1 permanent/Hamilton inequality.
The global-port ALL-R25 gap of ROUND40 section 10 is closed by the scoped
theorem here, subject to independent verification of this author draft.

No Lean, Lake, CI or diagnostic script was run in writing this author note.
The primary agent is responsible for independent verification, publication,
issue audit and the final accurate evidence statement.
