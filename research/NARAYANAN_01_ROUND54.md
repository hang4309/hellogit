# Narayanan round 54: two- and three-core C4 shared columns

Date: 2026-12-04 (UTC+8). Branch: narayanan-01-20261201.
Actual initial remote HEAD: 0431d35c9c40e7db2587a9b116de8cc653c66a8b,
confirmed independently by GitHub API and Git fetch. No newer commit was present.
The supplied R53 proof 064c8e2f821043d7bd9194bf02550b9a534144db,
proof CI 47359078702, seal HEAD and seal CI 47361686903 remain their
historical execution evidence; they do not certify a new R54 module.

Fixed target: every n>=1, simple undirected G, symmetric 0/1,
per(I+Adj(G))>=H(G), with directed Hamilton vertex permutations,
reversal separate and no closing edge; F is the complement.
**The arbitrary-n main conjecture remains OPEN.**

## First published strict result: Theorem 54.1

The remaining (3,1,2) short-pool class has exactly one originally
qualified local signature, but its actual withdrawal is ZERO for every
even e>=6. Its pool is occupied; neither its old baseline nor its complete
W is removed. This does not yet close the entire two-/three-core source
union. The positive-short-loss two-core classes remain under development
at this first checkpoint.

Sections 1--6 below preserve the mathematics of the independently approved
draft db0601f87265468e25236fd784db3eaa79933bf59eec1b27daf88a54dc15702c.
The independent approval has no P0/P1/P2 findings and is recorded in
[the exact review](../audit/narayanan01/round54/issue_review/allcore_v1_review/REVIEW.md).
The drafter is not the reviewer; named controls are distinguished from
the fixed-core completeness argument and the unbounded e inequality.

## 1. Statement and scope

On the exact R50+x graph, consider any original R25 pool with actual
residual circles of lengths 4 and e, where e is even and e>=6. Consider
an original R21 inverse obtained by consuming the C4, whose triangle
has exactly two adjacent core vertices and one ordinary vertex, and
whose old matching is wholly core. This is precisely positional case
(k,j,h)=(3,1,2). If that inverse passes its ORIGINAL K>=1, its main
triangle and matching must, up to the two actual triangle directions,
be

    Q=(5,7,z),                 z ordinary,
    M={ {4,9}, {6,8}, {10,x} }.

Its only possible actual R25 pools have singleton 5, deletion matching
D={49,10x}, selected induced support U={4,5,9,10,x}, and an actual C4 on
{6,7,8,z}. There are exactly two such outputs for each old direction.
Both have positive old occupation but ZERO withdrawal coefficient rho
under the prescribed aggregate demand h=2/5. Therefore all actual short
losses in this positional cell are zero, for every even e>=6.

This is a pool-specific no-withdrawal result. It does not delete any
original inverse baseline, does not replace the complete W by K, and
does not close other positional cells or the whole new source union.
For simultaneous application, h means the total actual new demand at
this unique physical pool. Existing R52/R53 two-circle source domains
have C4 core count zero or one and cannot add traffic to this three-core
C4 pool. The two R25 directions of U are each counted once.

## 2. Exact original triangle formula

For ANY Q=(u,v,z) with adjacent core u,v, ordinary z, and a matching M
of m pairs, put

    a=d_M(u), b=d_M(v),
    T=sum_{pq in M}[up*vq+uq*vp],
    A=2/3+e/[2(e-1)]=(7e-4)/[6(e-1)].

Adjacency indicators refer to actual F edges. At roots u,v,z there are
respectively 2b, 2a, 2T legal outputs, with both output directions included.
The total missing incidence count and double-missing pattern count are

    r=4m-a-b, J=2m-a-b+T.

Thus the ORIGINAL positive-part gate and COMPLETE weight are

    K=max(0,a+b-m)/(3A),
    W=(a+b+T)/(6A),
    beta4/W=1/[2(a+b+T)].

Each satellite has at most its single bridge into the matching. Its
literal I degree and its positive-part K term are zero. The formulas
above are consequently the complete old K and W, not one selected
channel. For e>=6, 7/2<3A<4, so the integer-valued gate is exactly

    a+b>=m+4.

## 3. An explicit finite-core completeness argument

Here x denotes the twelfth core vertex (label 11 in the controls).
The exact core adjacency lists are:

| Vertex | Core neighbors |
| --- | --- |
| 0 | 1,6,8,10,x |
| 1 | 0,2 |
| 2 | 1,3 |
| 3 | 2,4 |
| 4 | 3,5,7,9 |
| 5 | 4,6,7,8,x |
| 6 | 0,5,8,10 |
| 7 | 4,5,8,9 |
| 8 | 0,5,6,7 |
| 9 | 4,7,10 |
| 10 | 0,6,9,x |
| x | 0,5,10 |

Only 0 and 5 have core degree five, and they are nonadjacent. Since u,v
are adjacent and are not matching endpoints, a+b<=7. A pool inverse has
m>=3. The original gate therefore forces m=3 and a+b=7. One of u,v must
be 0 or 5, and the other must have degree four. Moreover every neighbor
of u other than v, and every neighbor of v other than u, must occur
among the SIX matching endpoints.

The following table is the complete candidate list. Each required set
comes directly from the two displayed adjacency lists. Every possible
matching on six endpoints that contains that set is displayed. In a
five-vertex required set, its sixth endpoint is forced by pairing a
vertex that otherwise has no available mate; all alternative mates
are read directly from the same lists. No graph order or long-circle
length is enumerated.

| Core edge uv | Required matching endpoints | All possible matchings |
| --- | --- | --- |
| 06 | 1,5,8,10,x | {12,58,10x} |
| 08 | 1,5,6,7,10,x | none: 1 has no mate |
| 0(10) | 1,6,8,9,x | none: 1 forces 2, then x has no mate |
| 45 | 3,6,7,8,9,x | none: 3 has no mate |
| 56 | 0,4,7,8,10,x | {08,47,10x} |
| 57 | 4,6,8,9,x | {0x,49,68}, {49,68,10x} |
| 58 | 0,4,6,7,x | {06,47,10x}, {0x,47,6(10)} |

For clarity, the last three nonempty rows are equally forced. For 56,
4 must pair with 7, then 8 with 0, leaving 10x. For 57, 4 and 9 must
pair and 6 and 8 must pair; x then pairs with either 0 or 10. For 58,
4 must pair with 7; the remaining required vertices 0,6,x pair using
one extra vertex, which yields precisely the two displayed matchings.

Now check the R25 induced-support requirement at each possible core
root and each borrowed pair. In the next table, borrowed pairs are in
the displayed matching order. A notation v:d is a vertex whose degree
inside U={root} union V(M minus borrowed pair) is d!=2; it certifies
that U is not an induced cycle. A dash marks the unique all-degree-two
case. This is a direct 36-case incidence table on the fixed twelve-core.

| Q core edge | Ordered M | Root | Witnesses for the three borrowed pairs |
| --- | --- | --- | --- |
| 06 | (12,58,10x) | 0 | 0:3; 0:3; 2:1 |
| 06 | (12,58,10x) | 6 | 5:3; 1:1; 1:1 |
| 56 | (08,47,10x) | 5 | 5:3; 0:3; 0:1 |
| 56 | (08,47,10x) | 6 | 4:1; 0:4; 4:1 |
| 57 | (0x,49,68) | 5 | 5:3; 0:3; 0:1 |
| 57 | (0x,49,68) | 7 | 6:1; 0:3; 0:1 |
| 57 | (49,68,10x) | 5 | 5:3; —; 5:3 |
| 57 | (49,68,10x) | 7 | 7:1; 9:3; 6:1 |
| 58 | (06,47,10x) | 5 | 5:3; 0:3; 0:1 |
| 58 | (06,47,10x) | 8 | 4:1; 0:4; 4:1 |
| 58 | (0x,47,6(10)) | 5 | 5:3; 0:3; 0:1 |
| 58 | (0x,47,6(10)) | 8 | 4:1; 0:4; 4:1 |

The unique survivor is the induced cycle

    (5,4,9,10,x),

with root 5 and consecutive deletion matching {49,10x}. The actual
selector passes because this core support precedes all four retained
satellites. The other triangle core vertex is 7. It sees 8 but not 6,
so borrowing 68 gives exactly one attachment pattern and both actual
C4 directions. No ordinary root is an R25 pool: an ordinary vertex is
adjacent to all four remaining matching endpoints and cannot have
induced-cycle degree two. This proves both existence and completeness.

## 4. Complete old source, all legal outputs and pool losses

For the surviving row, a=4, b=3, T=2. Thus

    r=5, J=1, D_I=18,
    ORIGINAL K=4/(3A), COMPLETE W=3/(2A), c=1/18.

K>1 for every e>=6. At core root 5, borrowing 49,68,10x gives respectively
4,2,0 outputs. At core root 7 the corresponding counts are 2,4,2. At
ordinary root z they are 2,2,0. These are ALL 18 actual legal outputs.
The two root-5/borrow-68 outputs are all the R25 pools; the other sixteen
outputs are outside every R25 pool. The reversed old triangle is another
actual direction with the same counts. Each direction has ONE combined
loss over the two physical pools. We next prove that loss equals zero.

## 5. One COMPLETE pool column, with the original short gate retained

Fix either actual pool. Its singleton is 5, its matching is {49,10x},
and its C4 can be written (7,z,6,8), up to reversal. The complete eight
short inverse slots are:

| Removed block | Reconstructed Q | Old M | r | J | Degree | Original K | Complete W | Qualified directions |
| --- | --- | --- | ---: | ---: | ---: | --- | --- | ---: |
| 68 | (5,7,z) | {49,68,10x} | 5 | 1 | 18 | 4/(3A) | 3/(2A) | 2 |
| 78 | (5,6,z) | {49,78,10x} | 6 | 2 | 16 | 1/A | 4/(3A) | 0 |
| 7z | (5,6,8) | {49,7z,10x} | 10 | 7 | 10 | 0 | 5/(6A) | 0 |
| z6 | (5,7,8) | {49,z6,10x} | 9 | 5 | 10 | 0 | 5/(6A) | 0 |

All eight short directions are structurally legal, but exactly the first
two pass their OWN ORIGINAL K. Their normalized total is exactly

    C_short=2*(1/18)=1/9.

Every actual long inverse is retained with its own original qualification
and full W. The original R21 raw inverse count on the e-circle implies
that their aggregate normalized load is at most the ONE raw long budget

    L<=B_long=2e/[4(e-1)A]=3e/(7e-4).

This bound uses W>=K>=1 only for each qualified direction. It neither
admits rejected directions nor removes unchanged directions. Therefore
for the complete original H, not a selected subcolumn,

    H=C_short+L <= 1/9+3e/(7e-4).

The support U contains x and is not one of the eight original R50
supports. R51 uses weight 1/5 per root on EACH of its two R25 directions,
so its aggregate h at root 5 is exactly 2/5. Consequently

    H+h <= 1/9+2/5+3e/(7e-4)
         = 1-(19e-88)/[45(7e-4)] < 1       for even e>=6.

The margin is at least 13/855 at e=6. At e=28 it is 37/720. Both physical
pools have H>=1/9>0, so the actual definition gives

    rho=max(0,H+h-1)/H=0,
    ell_s=sum_{p in P_s}rho_p*f_sp=0.

The complete R21 slot ledger is still present:

    S0_short=0,
    SK_short=6w4,
    SW_short=2w4-1/9,
    1-H=S0_short+SK_short+SW_short+S0_long+SK_long+SW_long.

No repair is necessary, no second row surplus is spent, and no receiver
budget or missing-slot reserve is issued to a zero-loss row.

## 6. A literal unbounded occupied family

For each even e>=6 use q=e-3 ordinary vertices o0,...,o_(e-4), all four
original satellites, and the actual original R25 source

    U=(5,4,9,10,x),
    C4=(7,o0,6,8),
    S_e=(0,1,2,3,o1,o2,...,o_(e-4)).

Every consecutive displayed pair is an actual F edge. This is a complete
source on n=e+29 vertices. Its support U is induced and is selected
before the satellites. Root 5 has the stated matching {49,10x} and h=2/5.
The legal inverse Q=(5,7,o0), M={49,68,10x} has original K>1, complete
W=3/(2A), and positive normalized edge weight 1/18. Both actual old
directions contribute to its pool. The proved column inequality makes
both actual pool losses zero for every member of this family.

This family witnesses genuine original-qualified occupation, not positive
withdrawal. Positive-short-loss examples for the distinct two-core-C4
cells remain a separate obligation.

## 7. First-checkpoint evidence and exact scope

The independent reviewer reconstructed the exact twelve-core without
using the drafter's checker. The seven degree-seven edges yield exactly
six candidate matchings, and all 36 root/borrow tests were checked,
including each of the 35 degree witnesses excluding an induced support.
The sole survivor, all 18 legal outputs, and all eight short inverse
slots with their OWN original K and COMPLETE W agree with the proof.

Two named complete columns provide finite controls, not an extrapolation:
at e=6 the exact H is 1/9 and H+h is 23/45; at e=28 H is 7495/28359
and H+h is 94193/141795. Both have genuine qualified occupation and
rho=0. Full short and long inverse inventories and H,S0,SK,SW are in the
[sealed independent execution](../audit/narayanan01/round54/issue_review/allcore_v1_review/).
The mathematical statement for every even e>=6 follows from the fixed
adjacency tables and the displayed symbolic margin.

The [drafter's replay](../audit/narayanan01/round54/mixed_geometry/check_allcore_matching_zero_loss.py)
checks only the fixed-core cases and is separately labelled. Its source,
output and reviewed draft are sealed by
[the drafter manifest](../audit/narayanan01/round54/mixed_geometry/ALLCORE_ZERO_LOSS_V1_SHA256.json).
No R54 Lean implementation or R54 CI run is claimed at this checkpoint.

Fresh direct GitHub reads covered #20--27 entire bodies, embedded addenda
and all-page comments, plus the complete issue collection. All eight
match the R53 bodies, titles, states and updated timestamps; comments
remain zero and #27 remains latest. Independent verification of historical
claims continues in the R54 issue review. No issue response or closure.
A latent overly broad C7 branch in the frozen R53 drafter checker was
independently traced: it is unreachable in its three named e=28 columns;
all 24 exercised supports were T C5 and all reported complete ledgers
remain unchanged under the exact R51 allocation. Frozen evidence is kept;
new R54 controls enumerate the original four C7 allocations explicitly.

## 8. FIRST remaining obligation at this checkpoint

Complete a simultaneous extension for ALL two-core C4 profiles and one
arbitrarily long actual even circle, retaining every original-K-qualified
R21 row. For (2,0,2), combine all actual pool losses of one direction
once, choose a real nonpool borrowing operation, and prove its full
receiving column. For (2,1,1), include BOTH possible core roots of the
same two-core Q, using actual cross and double-missing counts and the
original root allocation. Any ordinary-root three-core C4 receiver may
also receive long-channel restoration from three-core sources. Its
complete old short and long baseline and all arrivals require ONE budget.

Theorem 54.1 removes short withdrawals in (3,1,2), but does not erase
short receiver baselines or discharge its long channel by itself.
Long-channel drafts and other exploratory work are not promoted by this
checkpoint. No actual complete direct-column failure, necessary R36 relay,
or deficient full-I cut has been established. No graph-order/e sweep
replaces the pending unbounded proof.
