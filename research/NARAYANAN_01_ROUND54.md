# Narayanan round 54: all two-/three-core C4 short losses and shared columns

Dates: 2026-12-04--05 (UTC+8). Research branch: narayanan-01-20261201.
Actual initial remote HEAD: 0431d35c9c40e7db2587a9b116de8cc653c66a8b,
confirmed independently by GitHub API and Git fetch; no newer initial
commit was present. The supplied R53 proof 064c8e2f821043d7bd9194bf02550b9a534144db,
proof CI 47359078702 and seal CI 47361686903 remain prior-round evidence.

Fixed target: every n>=1, simple undirected G, symmetric 0/1,
per(I+Adj(G))>=H(G), directed Hamilton vertex permutations, reversal
separate, no closing edge, and F the complement. **The arbitrary-n main
conjecture remains OPEN.** Narayanan01.lean and its exact target are unchanged.

**Theorem 54.3 (main auxiliary result).** On the EXACT R50+x graph and
ORIGINAL root allocation, the previously certified R51/R52/R53 source
union extends simultaneously by EVERY original R25 source with an actual
C4 containing TWO or THREE core vertices and one other actual even circle
of every even length e>=28. ALL original-K-qualified R21 rows keep their
complete original W. Every included actual row has mass one; every
physical column has mass at most one. All supports, partitions, actual
tours and both directions are included.

The wholly-core C4 profile is an additional long-channel corollary at the
same threshold. Together with R53 and the R52 ordinary-C4 theorem, this
covers ALL actual {4,e} R25 profiles at e>=30, and every core-intersecting
{4,28} profile, on this same graph and in one source union. It does not
cover all negative sources or the arbitrary-G conjecture.

The two-core cases have genuinely positive short-loss families for EVERY
even e>=28: exact losses 1/6 and 1/4. The three-core short case is occupied
but has zero actual loss; this is proved from its complete old column and
original h, not by deleting its inverse rows. The shared ordinary-root
three-core receiving column has complete bound

    2/3+e(e-11)/[2(e-16)(3e-23)] <= 121/122 < 1.

The first strict partial result, Theorem54.1 below, was independently
reviewed and actually published EARLY at
[04dfdcdc6283b5ccee2616df3ed40877045807b5](https://github.com/hang4309/open-math-research/commit/04dfdcdc6283b5ccee2616df3ed40877045807b5).
API and independent Git fetch confirmed its exact tree and parent. Its ten
inherited workflows succeeded; no new R54 module existed there. The wider
proof was reviewed later, with separate component and integration reports.

Sections 1--6 preserve the mathematics of the approved initial draft
SHA256 db0601f87265468e25236fd784db3eaa79933bf59eec1b27daf88a54dc15702c.
Sections 7--8 retain the historical early-checkpoint scope. Sections 9--11
supply the now independently approved wider theorem. The [joint review](../audit/narayanan01/round54/issue_review/joint_v1_review/REVIEW.md)
has no P0/P1/P2 findings in its stated auxiliary scope. Formal algebra and
graph geometry are distinguished in section 13.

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
cells remained separate obligations at this first-checkpoint stage;
their subsequent joint closure is proved in sections 9--11.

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

## 8. Historical first-checkpoint obligation — discharged by sections 9--11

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

## 9. Theorem 54.2: complete (2,0,2) restoration

The following proof is from the independently approved draft
SHA256 a539c4ba879bb014d2a7c0c091bb9d874bcaaf05cf35937045104048f5c8840c;
see [its review](../audit/narayanan01/round54/issue_review/case202_v1_review/REVIEW.md).
Its local internal references to section j mean subsection 9.j here;
references explicitly naming another round retain their original meaning.
All formulas, gates, global choices and actual receiving budgets are
preserved. The draft's separate-component scope is joined in section 11.

### 9.1. Scope and complete original row

Consider all original R25 pools with actual even profile {4,e}, e>=28,
whose C4 contains two core vertices, and the positional short inverse
(k,j,h)=(2,0,2). The actual inverse triangle is Q=(v,a,b), where v is
core and a,b are ordinary. Its complete matching M has m all-core pairs.
Because an R25 support has 2m-1>=5 vertices and {v} union V(M) is in
the twelve-core, 3<=m<=5. All four satellites remain their actual C5s.

Write d=d_F(v,V(M)). A pair p is a collision pair precisely when the
full original R25 inverse test holds for U_p={v} union V(M minus {p}):
F[U_p] is the selected induced odd support, M minus {p} is the alternating
deletion matching, and the original selector is satisfied. This definition
includes geometrical pools whose assigned root weight is zero; excluding
all of them is stronger than avoiding only positive-new-traffic pools.
Let C(v,M) be the SET of these actual pairs and c its cardinality.

At root v every pair gives both legal attachment patterns and both
resulting directions, hence four distinct outputs. At either ordinary
root a or b, a pair with j neighbors of v gives 2j outputs. Thus

    r=2m-d, J=0, D_I=4m+4d,
    A=2/3+e/[2(e-1)]=(7e-4)/[6(e-1)], beta4=1/(12A),
    ORIGINAL K=COMPLETE W=(m+d)/(3A), f=beta4/W=1/[4(m+d)].    (1)

The equality is complete: every satellite has at most its one bridge
to the matching; a satellite cross pattern needs two cross edges, so its
actual degree is zero, and its positive-part K contribution is zero.
There are no other odd channels. If c>0 then d in {2,3,4}; therefore
m+d>=5, while 3A<=4 even for every actual e>=4. In particular all these
pool rows pass their ORIGINAL K gate strictly. W is not used in place of K.

No ordinary root can yield an R25 support: its reconstructed support
would have the root adjacent to all 2m-2>=4 remaining core endpoints.
Consequently the COMPLETE pool set consists exactly of the four root-v
outputs of each p in C(v,M), with any zero-allocation targets omitted from
actual withdrawal. The complete outside set consists of the 4(m-c)
other root-v outputs and all 4d ordinary-root outputs. Nothing is labelled
by an originating pool to make another copy of a source or column.

Let H_t be the complete original normalized R21 load, h_t the original
R50/R51 aggregate new allocation, and

    rho_t=max(0,H_t+h_t-1)/H_t (rho_t=0 if H_t=0).

The one actual source-row loss is

    ell_s=f * sum_(p in C(v,M)) sum_(t in four outputs at p) rho_t,
    0<=ell_s<=4c f.                                           (2)

Every pool retains its own actual H_t and rho_t. The inequality uses only
0<=rho_t<=h_t<=1. It does not assume equal pools, uniform new allocations,
positive loss at all geometric pools, or private loss accounts.

### 9.2. Complete pair classification and a single global choice

A type-j pair has j endpoints adjacent to v. At a collision pair p,
removing p must leave exactly two neighbors of v, in DISTINCT remaining
pairs, because they are the two endpoints of the induced even path.
This gives the following complete alternatives.

| d | Matching pair types when c>0 | Collision pairs | One chosen q |
|---|---|---|---|
| 2 | two type-1 pairs, m-2 type-0 pairs | type 0, c<=2 | least type-1 pair |
| 3, m>=4 | three type-1 pairs, m-3 type-0 pairs | type 1, c<=3 | least type-0 pair |
| 3, m=3 | three type-1 pairs | type 1, c<=2 by section 3 | least NONcollision pair |
| 4 | one type-2 pair, two type-1 pairs, m-3 type-0 pairs | unique type 2, c<=1 | least type-1 pair |

Here least uses the original fixed vertex order, and q is chosen from
the COMPLETE (v,M), once per actual source, without choosing one pool
support first. Reversal has the same q but remains a separate actual row.

The d=2 bound is the accepted R28 fixed-endpoint deletion lemma, also
used explicitly in R36 section 4.1. Briefly, three disjoint candidate
deleted pairs would leave three induced spanning paths with the same
endpoints. At a common endpoint u, the equations deg(u)-|N(u) intersect
p_i|=1 force deg(u)=1; its successor lies outside all three pairs. At
each subsequent common internal vertex x, the equations with right side
2 and a common predecessor imply 3(deg(x)-2)<=deg(x)-1, so deg(x)=2.
The three paths therefore follow one common sequence avoiding all three
deleted pairs, contradicting their different spanning vertex sets.

For d=3, the collision pair has one neighbor, and the remaining two
neighbors lie in different pairs; hence all three neighbor-containing
pairs have type 1. For d=4, the collision pair contains two neighbors;
the remaining two are in two distinct type-1 pairs. Thus there is just
one type-2 pair, so c<=1. These are actual matching constraints, not
an enlargement by formal incompatible borrowed blocks.

### 9.3. New exact-core lemma: m=3,d=3 cannot have three collision pairs

Suppose all three type-1 pairs a_i b_i, i=1,2,3, were collision pairs,
where v sees a_i and misses b_i. Removing pair i leaves an induced C5
on v,a_j,b_j,b_k,a_k. Therefore:

* B={b_1,b_2,b_3} is a core triangle;
* each a_i is adjacent to b_i and to neither other B vertex;
* the three a_i form an independent set;
* v misses B and sees all three distinct a_i.

The exact twelve-core edges are

    01,12,23,34,45,56,60,47,78,80,49,9-10,10-0,
    58,79,6-10,57,68,x0,x5,x10.

Its seven triangles are 068, 06(10), 0(10)x, 457, 479, 568, 578.
For a triangle B and b in B, let E_b be the external vertices seeing
exactly b of B. The following table follows by reading those edge lists;
it exhausts B independently of any long circle or ordinary set.

| B in listed order | Exclusive neighbor sets E_b | Obstruction |
|---|---|---|
| (0,6,8) | {1,x}, empty, {7} | no a for vertex 6 |
| (0,6,10) | {1}, {5}, {9} | no core vertex sees 1,5,9 simultaneously |
| (0,10,x) | {1,8}, {9}, {5} | the only possible v is 7, forcing A={8,9,5}; 58 is a chord |
| (4,5,7) | {3}, {6,x}, empty | no a for vertex 7 |
| (4,7,9) | {3}, {8}, {10} | no core vertex sees 3,8,10 simultaneously |
| (5,6,8) | {4,x}, {10}, empty | no a for vertex 8 |
| (5,7,8) | {x}, {9}, {0} | the only possible v is 10, forcing A={x,9,0}; 0x is a chord |

For the two common-neighbor claims: N(1)={0,2}, neither candidate sees
both 5 and 9; and N(3)={2,4}, neither sees both 8 and 10. For B=0(10)x,
N(9) intersect N(5)={4,7}; vertex 4 sees neither 1 nor 8, and vertex 7
sees only 8 of {1,8}. For B=578, N(x) intersect N(9)={10}, and 10 also
sees 0. The displayed chords contradict independence of A. This proves
c<=2 without an e sweep, a graph-order bound, or relying on a computer
enumeration of the old sources.

### 9.4. Four genuine exits and their complete shared column budget

Use root v and the single q from section 2. Both other Q vertices are
ordinary, so both attachment patterns and both output directions are
legal: exactly four exits. They are outside EVERY R25 pool. For a type-1
choice the remaining matching degree of v is 1 (d=2) or 3 (d=4), failing
the necessary degree-2 support condition. For the type-0 choice it is
3. At m=3,d=3 the chosen q explicitly fails the full collision test.

Give EACH of the four actual exits ell_s/4. This restores the one
complete old row once. It changes no other channel, and zero-loss rows
are left unchanged. In particular the ordinary-root legal exits exist
and were fully counted in (1), but the proposed restoration uses none.

At a physical receiving column t, the singleton v is core; the created
C4 has exactly two adjacent core vertices, the endpoints of q, and two
adjacent ordinary vertices. All remaining matching endpoints are core.
Every changed (2,0,2) inverse MUST remove the wholly core block of this
actual C4. It is UNIQUE. Hence there are at most TWO changed arriving
old directions in the entire physical column, independent of how many
pools each direction lost to. Removing a different actual block may
give an unchanged qualified short inverse, whose COMPLETE W remains
part of H_t; every legal long inverse also remains part of H_t.

Put w4=1/(12A). If q has type 1 then the root adjacency word around
the actual C4 has three ones and one zero. Exactly TWO adjacent blocks
have an absent closing edge, so the genuine missing-direction reserve
is S0_short=4w4. Every such chosen row has c<=2; both arrivals together
obey

    Delta_t<=2*(4c f)/4<=4f<=4w4=S0_short.                    (3)

If q has type 0, the word has two adjacent ones and two adjacent zeros.
Only the wholly core removed block is legal: exactly THREE blocks are
invalid, yielding S0_short=6w4. Here c<=3, and

    Delta_t<=2*(4c f)/4<=6f<=6w4=S0_short.                    (4)

All ancestors of the unique block have the same (v,M), f and q; equivalently
one may bound each of the at most two arrivals separately by c f. The
inequality f<=w4 is justified by the ORIGINAL K admission and complete W.
The actual complete physical ledger remains

    1-H_t=S0(t)+SK(t)+SW(t),   H_t+Delta_t<=1.                 (5)

This spends the one actual short missing-slot reserve once, not once for
each pool, pair type, reverse direction or source support. SK and SW are
not deleted from the ledger, and W-1 is not spent as a second budget.

### 9.5. Physical compatibility with the inherited and other new policies

These receiving columns have signature

    (core singleton; actual C4 with two core vertices;
     zero ordinary endpoints in the remaining matching).

The R52 ordinary-C4 short repair has TWO remaining ordinary endpoints;
the R53 type-A repair has ONE; the R53 type-B repair has an ordinary
singleton. The established long repairs and the proposed R54 ordinary-
root long repair have ordinary singletons. The mixed (2,1,1) ordinary-
root policy also has an ordinary singleton. Thus none of these increments
arrives at the columns in (3)--(5). The earlier all-long/five-circle domains
have different actual even-length multisets. This is a physical signature
argument; there is still only one H_t and one reserve at every receiver.

Conversely, no increment from this policy enters their receivers or any
R25 pool. Therefore the (2,0,2) part introduces no competing increment
in the ordinary-root three-core C4 ledger. It does not by itself prove
the remaining mixed or long cases; those require their own complete
shared budgets.

### 9.6. Named genuinely positive family for EVERY even e>=28

Let the ordinary clique be O={o_0,...,o_(e-4)}, of odd size e-3, with the
unchanged complete join to the twelve-core and the four fixed satellites.
Put x=11. Consider the actual old source

    Q=(10,o_0,o_1),  M={08,79,5x},
    E=(1,2,3,4,o_2,6,o_3,o_4,...,o_(e-4)),

with each of the four actual satellite C5 directions fixed arbitrarily.
E has five core vertices and e-5 ordinary vertices, hence length e.
Every displayed adjacency is an actual F edge, and all vertices are
covered once. Reverse Q is a different actual old source; E reversal or
satellite reversals are separate spectator contexts.

Root 10 sees exactly 0,9,x among M, so d=3,m=3. Every satellite sees
only its bridge to matching endpoint 0, and the COMPLETE values are

    r=3, J=0, D_I=24, K=W=2/A>1, f=1/24.                  (6)

The collision pairs are EXACTLY 5x and 08. Borrowing 5x gives four real
T10 pools, with induced support T=(0,8,7,9,10), actual two-core C4, and
original h=1. Their complete H is positive since both Q directions
enter with f=1/24 each. Thus each rho=1 and this row loses 4f=1/6 there.

Borrowing 08 gives four pools from the ADDITIONAL induced C5
U=(5,x,10,9,7), with original R51 uniform aggregate h=2/5. These pools
have zero actual withdrawal. To see this without replacing H by a subset:
their root 10 sees three of the four actual C4 vertices (08 and two
ordinary vertices). The core removed block gives the two rows in (6),
of total short load 1/12. The other legal adjacent block gives a two-core
triangle with matching degrees 3,3 and original K=1/A<1. Thus it is
REJECTED at the original gate; the two other blocks are structurally
absent. Every long inverse has matching size 3. Since the retained C4
uses two core vertices, at most ten core vertices split between Q_long
and M_long, and hence r_long<=25. All satellite K terms and degrees are
again zero, while

    W_long>=K_long>=[3-25/(e-1)]/A
                  =6(3e-28)/(7e-4)>1,
    H_long<=2e*we/K_bound=e/[2(3e-28)]<=1/4  (e>=28).

This includes ALL formal long directions; missing or rejected directions
only lower the load. Therefore the COMPLETE H<=1/12+1/4=1/3 and
H+2/5<=11/15<1 at each additional-C5 pool. Its actual rho is zero.
There are no other pool pairs. The complete ONE row loss is exactly

    ell_s=1/6>0.                                           (7)

The least noncollision pair is q=79. Its recovered putative support
{10,0,8,5,x} contains the core triangle 0,10,x and is not an induced C5.
Each of its four actual exit columns receives precisely the two reverse
Q rows, each adding ell_s/4=1/24; the total increment is 1/12. Root 10
misses 7 and sees 9, so S0_short=4w4 and the complete column obeys (5).
All other short and long old ancestors remain in H with their own
original qualification and complete W.

The named finite control at e=28 is supplementary evidence, to be executed
and archived separately. Equations (1)--(7), the literal e-parameterized
cover and the fixed-core triangle argument prove the unbounded statement;
no finite control is extrapolated to all e.


## 10. Complete (2,1,1) losses and the shared three-core receiver

The following proof preserves the approved mixed V2 draft, SHA256
051613a1f1c161d5ab55b56270e08badef3e8032dbcbbdd71b15c24a9b99ee7f.
See [the independent review](../audit/narayanan01/round54/issue_review/case211_v2_review/REVIEW.md).
Its local internal references to section j mean subsection 10.j here.
It includes both actual core roots, all original inverse groups and one
shared allocation bound. The unbounded inequality is analytic; finite
core maxima are supplementary controls only.

### 10.1. Scope and the physical column being proved

This draft treats the remaining short positional cell (k,j,h)=(2,1,1):
Q=(x,y,z) has adjacent core x,y and ordinary z, and M has exactly one
mixed pair p={c,o}, with c core and o ordinary. All other pairs D are
core. A short inverse reaches an admitted two-core-C4 pool only by
borrowing p at one of the two core roots. Both possible core-root pool
sets of each ACTUAL old direction are combined into ONE loss.

The policy sends the loss uniformly to the ordinary-root outputs that
borrow this same mixed pair. These exits have an ordinary singleton,
a C4 with exactly THREE core vertices, and an all-core remaining matching
D. Every such physical receiver retains ALL eight original short inverse
directions with their own original qualifications and complete weights.
The bound proved here is

    C_short + Delta_mixed <= 2/3.

This is a bound on the entire normalized short baseline and ALL arriving
mixed repairs. It is not a claim that the increment fits the separate raw
short budget. Combining the full long baseline and long repair on the
same physical column gives, for every even e>=28,

    H+Delta_mixed+Delta_long
      <= 2/3 + e(e-11)/[2(e-16)(3e-23)] < 1.

At e=28 the complete bound is 121/122. All larger e follow from the
symbolic inequality in section 7, with no graph-order or e enumeration.
The (2,0,2) policy used in this joint statement must have core-root exits;
its proof is a separate draft. The earlier ordinary-root candidate for
that cell would add traffic here and is NOT part of this statement.

### 10.2. Exact old row, both core roots, and every legal output

For any Q=(x,y,z) as above, let

    a=d_M(x), b=d_M(y),
    T=sum_{uv in M}[xu*yv+xv*yu],
    A=2/3+e/[2(e-1)]=(7e-4)/[6(e-1)], w4=1/(12A).

Indicators are actual F adjacencies. At roots x,y,z there are respectively
2b,2a,2T legal outputs, counting both output directions. At each actual
borrowed pair q={u,v}, the corresponding counts are

    root x: 2(yu+yv),
    root y: 2(xu+xv),
    root z: 2(xu*yv+xv*yu).

These exhaust every legal I output. The literal R36 identity yields

    r=4m-a-b, J=2m-a-b+T, D_I=2(a+b+T),
    ORIGINAL K=max(0,a+b-m)/(3A),
    COMPLETE W=(a+b+T)/(6A), c=w4/W=1/[2(a+b+T)].

All four satellite channels have zero actual degree and zero positive-part
K term: each has at most its one bridge to M, while every attachment
requires two cross edges. Thus these K and W are complete. For e>=6,
7/2<3A<4 and the original gate is exactly a+b>=m+4.

Suppose D+x is the induced support at one pool. Put

    d=d_D(y), t=T_D(x,y), u=xc, v=yc.

The root x sees exactly the two endpoints of the induced path D, whence

    a=3+u, b=d+1+v, T=t+u+v,
    r=4m-d-4-u-v, J=2m-d-4+t,
    K=max(0,d+4+u+v-m)/(3A),
    W=(d+4+t+2u+2v)/(6A).

The original gate is d+u+v>=m. Core fact I below gives d<=2; therefore
u+v>=1 for every qualified row reaching such a pool. In particular the
proposed ordinary-root exit set is nonempty.

For a fixed all-core D, define h_D(w) to be its prescribed aggregate R25
root allocation if D+w is an actual induced support with the correct
alternating matching and selector, and zero otherwise. This allocation
depends only on the support and root, not on a residual-circle tour.

Only borrowing the UNIQUE mixed pair p at roots x or y can enter any
R25 pool: any other borrowed pair leaves an ordinary matching endpoint,
and an ordinary vertex in an induced support of size at least five
would have degree at least four. The ordinary root likewise cannot be
an R25 pool. Root x contributes exactly 2(1+v) pool outputs if h_D(x)>0;
root y contributes 2(1+u) if h_D(y)>0. A zero h is allowed and contributes
zero loss even when its support is geometrically present. The actual
loss of each original direction is

    ell_s=sum_{t in P_s}rho_t*c,
    rho_t=max(0,H_t+h_t-1)/H_t if H_t>0, otherwise zero.

Use the COMPLETE original H and each target's own rho. Since rho_t<=h_t,

    ell_s <= 2c[(1+v)h_D(x)+(1+u)h_D(y)].

When both core roots close the same D, both sets are included in this
one formula and one row balance. They are distinct physical targets
because their singleton roots differ.

At ordinary root z, borrowing p has exactly 2(u+v) legal outputs. Every
one is outside ALL R25 pools. Distribute ell_s uniformly over these
2(u+v) actual exits. Each increment is at most

    c[(1+v)h_D(x)+(1+u)h_D(y)]/(u+v).

All other legal outputs remain in the complete original W and in their
actual baseline columns. No root label manufactures a separate row or
a second loss account.

### 10.3. Exact finite-core geometry: the complete induced-support list

Use x_* for the twelfth core vertex in this section; x_*=11 in the
controls. The adjacency table is the exact one in the separate
DRAFT_ALLCORE_MATCHING_ZERO_LOSS_V1.md. The following argument classifies
all core induced odd supports of size at least five without varying e.

Vertices 1,2,3 have core degree two. An induced cycle containing any one
must contain the full path 0-1-2-3-4. A chordless closing path from 4 to 0
must start in {5,7,9} and end in {6,8,10,x_*}. These disjoint sets cover
all remaining core vertices. No additional internal vertex is possible:
it would be a nonconsecutive neighbor of 4 or 0. The five edges between
these sets are 56,58,5x_*,78,9(10), giving exactly five C7 supports.

Now omit 1,2,3. If an induced cycle of length at least five contains 9,
it must use 9(10), since its other two neighbors 4,7 are adjacent. If it
contains 10 but not 9, its two cycle neighbors must be 6,x_* (the pairs
06 and 0x_* are adjacent). Vertex 0 is then forbidden by a chord; x_*
forces the predecessor 5, and the edge 56 makes every longer 6-to-x_*
path chorded. This gives only a C4. If it contains neither 9 nor 10,
remove simplicial 4 (neighbors 5,7), then simplicial 7 (neighbors 5,8).
The remaining vertices are {0,5,6,8,x_*}. Vertices 6 and 8 are adjacent
and have the same other neighbors 0,5; a chordless cycle of length at
least four cannot use both. What remains can give only a C4. Thus every
odd induced support of size at least five avoiding 1,2,3 must use edge
9(10). Enumerating its chordless return paths is immediate: after 9 the
first vertex is 4 or 7, and before 10 the last is 0,6 or x_*. The odd
cycles are precisely the six C5 tours below.

The full support list is therefore:

| Support | An actual induced tour |
| --- | --- |
| C7_56 | (0,1,2,3,4,5,6) |
| C7_58 | (0,1,2,3,4,5,8) |
| C7_5x | (0,1,2,3,4,5,x_*) |
| C7_78 | (0,1,2,3,4,7,8) |
| C7_9t | (0,1,2,3,4,9,10) |
| T | (0,8,7,9,10) |
| U | (4,5,6,10,9) |
| U_x | (4,5,x_*,10,9) |
| V | (5,6,10,9,7) |
| V_x | (5,x_*,10,9,7) |
| W | (6,8,7,9,10) |

For completeness, the six C5 return paths from 9 to 10 are
9-7-8-0-10, 9-4-5-6-10, 9-4-5-x_*-10,
9-7-5-6-10, 9-7-5-x_*-10, and 9-7-8-6-10.
Any longer chordless return path has exactly five edges, giving an even
cycle, because its permitted intermediate vertices lie in {5,8} and
cannot be repeated.

#### Core fact I: at most two incidences into a deletion path

For every listed support U, each external core vertex has at most THREE
neighbors on U. The following table records all positive external
incidences; omitted external vertices have zero incidence. It is obtained
by direct addition in the twelve adjacency lists, independent of any
ordinary vertex or residual tour.

| U | External vertex : number of neighbors on U |
| --- | --- |
| C7_56 | 7:2, 8:3, 9:1, 10:2, x_*:2 |
| C7_58 | 6:3, 7:3, 9:1, 10:1, x_*:2 |
| C7_5x | 6:2, 7:2, 8:2, 9:1, 10:2 |
| C7_78 | 5:3, 6:2, 9:2, 10:1, x_*:1 |
| C7_9t | 5:1, 6:2, 7:2, 8:1, x_*:2 |
| T | 1:1, 4:2, 5:2, 6:3, x_*:2 |
| U | 0:2, 3:1, 7:3, 8:2, x_*:2 |
| U_x | 0:2, 3:1, 6:2, 7:3, 8:1 |
| V | 0:2, 4:3, 8:3, x_*:2 |
| V_x | 0:2, 4:3, 6:2, 8:2 |
| W | 0:3, 4:2, 5:3, x_*:1 |

If U=D+v and an external core w is adjacent to v, one of these at most
three incidences is wv. Hence d_D(w)<=2, as required.

#### Core fact II: one shared allocation bound for every D

For every deletion matching D,

    sum_{core w} h_D(w)<=1.

Here is a complete table of the POSITIVE prescribed root allocations
and their deletion matchings. A notation v:D lists one positive root;
all roots in an old C7 row have h=2/3, roots in U_x,V_x have h=2/5, and
roots in C7_5x have h=2/7. The specified other weights are the exact R50
ones. In this table x denotes x_* only to keep pairs short.

| Support and h | Positive roots and their complete D |
| --- | --- |
| C7_56, h=2/3 | 1:{06,23,45}; 2:{01,34,56}; 3:{06,12,45} |
| C7_58, h=2/3 | 1:{08,23,45}; 2:{01,34,58}; 3:{08,12,45} |
| C7_78, h=2/3 | 1:{08,23,47}; 2:{01,34,78}; 3:{08,12,47} |
| C7_9t, h=2/3 | 1:{0(10),23,49}; 2:{01,34,9(10)}; 3:{0(10),12,49} |
| T, h=1 | 9:{0(10),78}; 10:{08,79} |
| U, h=1 | 9:{45,6(10)}; 10:{49,56} |
| V | 7:{56,9(10)}, h=3/4; 9:{57,6(10)}, h=3/4; 10:{56,79}, h=1/2 |
| W, h=1 | 6:{78,9(10)}; 8:{6(10),79} |
| U_x, h=2/5 | 4:{5x,9(10)}; 5:{49,10x}; 9:{45,10x}; 10:{49,5x}; x:{45,9(10)} |
| V_x, h=2/5 | 5:{79,10x}; 7:{5x,9(10)}; 9:{57,10x}; 10:{5x,79}; x:{57,9(10)} |
| C7_5x, h=2/7 | 0:{12,34,5x}; 1:{0x,23,45}; 2:{01,34,5x}; 3:{0x,12,45}; 4:{01,23,5x}; 5:{0x,12,34}; x:{01,23,45} |

The only repeated D among these positive entries is {5x,9(10)}. Its
roots 4 and 7 have h=2/5 each, summing to 4/5. Every other D has one
positive closing root with h<=1. Zero-weight roots do not change the sum.
This proves the bound for ALL D, including D that has no valid support.
It explicitly includes the genuine two-root mixed rows and uses the
uniform allocation on the added C7_5x, not the older C7 allocation.

### 10.4. Complete receiver geometry and ORIGINAL short qualifications

Fix one physical ordinary-root receiver. Write its actual directed C4,
up to rotation, as (a,b,c,o), where a,b,c are core and o ordinary. Its
singleton r is ordinary, distinct from o. Its matching D consists of
m-1 core pairs. Let

    eta=1_F(a,c),
    d_a=d_D(a), d_b=d_D(b), d_c=d_D(c),
    T_ab=T_D(a,b), T_bc=T_D(b,c),
    h_a=h_D(a), h_b=h_D(b), h_c=h_D(c).

The edges ab and bc are actual C4 edges. The possible chord ac is exactly
eta in {0,1}. All eight short inverse directions are structurally legal
because the singleton is ordinary. There are four inverse blocks, each
with its two distinct original directions:

| Removed block | Reconstructed Q | Complete K and W | Exact pair baseline |
| --- | --- | --- | --- |
| ab | (r,c,o), one core | K=W=(m+d_c+1+eta)/(3A) | U_c=1/[2(m+d_c+1+eta)] |
| bc | (r,o,a), one core | K=W=(m+d_a+1+eta)/(3A) | U_a=1/[2(m+d_a+1+eta)] |
| co | (r,a,b), two core | K=max(0,d_a+d_b+3+eta-m)/(3A); W=P_ab/(6A) | B_ab=1/P_ab if qualified, zero otherwise |
| oa | (r,b,c), two core | K=max(0,d_b+d_c+3+eta-m)/(3A); W=P_bc/(6A) | B_bc=1/P_bc if qualified, zero otherwise |

where

    P_ab=d_a+d_b+T_ab+4+2eta,
    P_bc=d_b+d_c+T_bc+4+2eta.

The one-core directions all pass their original gate since their numerator
is at least m+1>=4>3A. The two-core gates are EXACTLY

    G_ab: d_a+d_b+eta>=m+1,
    G_bc: d_b+d_c+eta>=m+1.

Rejected two-core directions remain rejected even if their W exceeds one.
Thus the entire complete short baseline is

    C=U_a+U_c+1_(G_ab)/P_ab+1_(G_bc)/P_bc.

This includes the unchanged one-core directions and unchanged two-core
directions. No selected repair type replaces this whole baseline.

### 10.5. ALL arriving mixed increments at this one physical column

For the co inverse, the triangle core pair is a,b, with mixed matching
pair {c,o}. In the row formula, u=eta and v=1. Applying the single-row
combined loss bound and summing its TWO actual old directions gives

    Delta_ab <= [h_b+2h_a/(1+eta)]/P_ab.

For the oa inverse, the analogous pair increment is

    Delta_bc <= [h_b+2h_c/(1+eta)]/P_bc.

An unqualified pair contributes no baseline and no increment. These are
ALL arriving mixed directions: the policy removes its unique mixed pair,
and the physical C4 has exactly these two mixed blocks. Hence

    C+Delta_mixed <= U_a+U_c
      +1_(G_ab)[1+h_b+2h_a/(1+eta)]/P_ab
      +1_(G_bc)[1+h_b+2h_c/(1+eta)]/P_bc.             (*).

The core-fact sum is h_a+h_b+h_c<=1. It is one shared bound on this
matching, not a private account assigned separately to the two inverse
blocks or to either original direction.

### 10.6. Analytic bound for every actual mixed receiving column

If no qualified inverse pair has a positive h at either endpoint, every
qualified increment coefficient in (*) is zero. Each U term is at most
1/8, and each qualified P is at least m+5+eta>=8, so (*) is at most
1/2. Otherwise there is a qualified inverse pair with some positive h
at one of its core roots. Use symmetry to call it ab. This split proves
the stronger scalar statement directly from the displayed hypotheses;
it does not need an assumption that an actual withdrawal is positive.

#### eta=0: the two outside core vertices are nonadjacent

A positive h means its root has d_D=2, and core fact I bounds the other
endpoint's d_D by two. The exact gate d_a+d_b>=m+1 and m>=3 then force

    m=3, d_a=d_b=2.

If BOTH gates pass, G_bc further gives d_c>=2. Therefore

    U_a+U_c<=1/6,
    P_ab>=8, P_bc>=8.

The two terms in (*) sum to at most

    [2+2h_a+2h_b+2h_c]/8<=1/2.

Thus C+Delta_mixed<=2/3. If ONLY G_ab passes, then
U_a=1/12 and U_c<=1/8, while
(1+h_b+2h_a)/P_ab<=3/8. This gives

    C+Delta_mixed<=5/24+3/8=7/12<2/3.

Both core-root losses are still included when both h_a,h_b are positive.
In particular the shared h bound controls that case without picking a
preferred support or duplicating the row.

#### eta=1: the three C4 core vertices form a triangle

For m>=3, each U term is at most 1/10. Every qualified mixed inverse has
P>=m+6>=9. Its coefficient in (*) is 1 plus the h values at its two core
vertices. The sum of whichever qualified terms are present is therefore
at most

    [2+h_a+2h_b+h_c]/9<=4/9.

Consequently

    C+Delta_mixed<=1/5+4/9=29/45<2/3.

This proves the uniform 2/3 bound analytically from the two finite-core
facts. No maximum over graph orders, long lengths, or numerical receiving
columns is substituted for the proof.

### 10.7. Full long baseline, long arrivals, and one shared complete ledger

The C4 at these receiving columns contains three core vertices. Every
actual long inverse, changed or unchanged, distributes the other NINE
core vertices between its reconstructed long Q and M. Missing incidences
occur only between those core parts. Thus

    r_long<=floor(9^2/4)=20,
    W>=K>=[3-20/(e-1)]/A=6(3e-23)/(7e-4)>1.

All its original long gates pass for e>=28. The COMPLETE original long
baseline satisfies

    L<= [2e we]/[6(3e-23)/(7e-4)] = e/[2(3e-23)].

For each affected long row retaining this three-core C4, a pool's deletion
matching already contains at least four core vertices. Its main Q has at
most five core vertices. At least e-16 ordinary Q roots have both cyclic
neighbors ordinary. At each of these roots use ALL m borrowed pairs,
BOTH legal patterns and BOTH output directions. These 4m g_s exits are
outside every R25 pool; all actual pool edges number at most 20m. Combining
each row's pool losses once yields at each selected exit

    increment <= [5/(e-16)]*(beta_Q/W_s).

This estimate applies to every arriving long inverse at the receiver;
unchanged long inverses contribute zero increment and remain in L. Hence

    L+Delta_long <= e(e-11)/[2(e-16)(3e-23)].

Together with section 6,

    H+Delta_mixed+Delta_long
       <=2/3+e(e-11)/[2(e-16)(3e-23)]<1,

because the difference has positive numerator

    3e^2-109e+736=(e-28)(3e-25)+36>0    for e>=28.

At e=28 the bound is 121/122. This uses the complete physical column:
all formal short and long blocks are legal, all long directions qualify,
and

    S0=0,
    SK=SK_short,
    1-H=SK_short+SW_short+SW_long.

The total arriving short and long increments are paid from this SINGLE
sum. We do not assert that the mixed short increment fits its separate
8w4-C saving, or that the long increment is independently allowed to
spend all long normalization savings as a second account.

For simultaneity: the (2,0,2) core-root policy has core singleton, C4 with
two core vertices and all-core remaining matching. The R53 A and earlier
R52 short policies also have core singletons and different ordinary
matching counts. R53 B has an ordinary singleton but a two-core C4.
Their receiving columns are disjoint from the ordinary singleton /
three-core C4 / all-core-D columns here. Long rows retain their C4; only
the actual three-core-C4 long domain arrives here. Older source profiles
with different actual length multisets or matching sizes are separate;
all original old traffic is already included in H.

### 10.8. Genuine positive short loss for every even e>=28

Take q=e-3 ordinary vertices o0,...,o_(e-4), the four original satellites,
and the complete original R25 source with

    W=(6,8,7,9,10),
    C4=(5,o0,4,o1),
    S_e=(0,1,2,3,o2,o3,...,o_(e-4),x_*).

Every consecutive edge is an actual F edge, and this full source has
n=e+29 vertices. Root 8 of W has prescribed aggregate h=1 and deletion
matching D={6(10),79}. The original short inverse is

    Q=(5,8,o0), M=D union {{4,o1}}.

Its exact values are

    a=4, b=3, T=1, r=5, J=0, D_I=16,
    ORIGINAL K=COMPLETE W=4/(3A)>1, c=1/16.

At root 8 borrowing {4,o1}, both patterns and both directions give four
actual two-core-C4 pools. Each has positive original occupation and h=1,
so each rho=1. Root 5 also closes the same deletion matching, to support
V=(5,6,10,9,7), but its prescribed h is ZERO; it causes no loss. These
are all possible pool outputs of the old row. Therefore

    ell_s=4c=1/4.

The ordinary root o0 borrowing {4,o1} has exactly TWO legal exits. Each
receives ell_s/2=1/8. At either receiver the directed C4 is, up to reversal,
(4,5,8,o1), the singleton is o0, and D remains {6(10),79}.

The four exact short inverse PAIR baseline values are

    1/12, 1/12, 1/9, 1/8,

so the full short baseline is 29/72. The mixed Q=(4,5,o0) pair has zero
loss because neither core root has positive h on this D. BOTH actual
Q=(5,8,o0) directions arrive with increment 1/8 each, giving

    Delta_mixed=1/4,
    C+Delta_mixed=47/72.

All unchanged directions remain in the physical column. The bound in
section 7 includes every actual long direction and every arriving long
repair there, for every even e>=28. This is genuine short positive loss,
not a virtual circle, a changed original gate, or a finite-order sweep.


## 11. Simultaneous source union and the first remaining obligation

The following integration was independently approved against draft
SHA256 86c51deafd29cb4486e16def551b391202d31b3a75002bd640e016b90e65175e.
Its references to sections 1--7 mean the corresponding local subsections
11.1--11.7. [The joint review](../audit/narayanan01/round54/issue_review/joint_v1_review/REVIEW.md)
explicitly checks overlap with R53 B rather than treating those columns
as separate capacities. The optional all-core C4 corollary follows the
two-core positive-loss main theorem, and does not replace it.

### 11.1. Theorem 54.3: simultaneous auxiliary source union

On the EXACT R50+x graph, for every odd ordinary-clique size q>=1,
extend the certified R51 section 14.3, both R52 domains and the R53
one-core-C4 domain by EVERY original R25 source having an actual C4
with TWO or THREE core vertices and one other actual even circle of
length e>=28. Keep the original R50 allocations on its eight supports,
the R51 uniform allocations on additional supports, the original selector,
and ALL original-K-qualified R21 rows with COMPLETE original W.
There is a simultaneous legal nonnegative table with every included
actual source row one and every physical column at most one.

All actual supports, partitions, tours and both directions are included.
The claim is unbounded in e and graph order; no graph or long circle is
replaced. It is an auxiliary source-union theorem, not Narayanan01.Conjecture.

As a separate immediate corollary of the long-channel estimate, the same
union may also include the wholly-core-C4 profile at e>=28. This optional
corollary is not used instead of the genuine two-core short-loss proof.

### 11.2. Complete source geometry and one original table

Use the R53 geometric reduction without repeating its closed theorem:
each satellite is its whole C5 because its only external edge is a bridge;
an ordinary vertex cannot lie on an induced main odd support of length
at least five; twelve core vertices allow at most two disjoint such
supports, so the odd number of main supports is exactly one. Its order
is 2m-1, m>=3. All I inverses in the relevant columns have this matching
size, one main odd channel, and four zero-degree/zero-K satellite channels.

For one actual old direction use f_st=beta_st/W_s with its COMPLETE W.
At every included R25 pool use its complete original H_t and actual
aggregate h_t<=1, and withdraw rho_t f_st, where

    rho_t=max(0,H_t+h_t-1)/H_t if H_t>0, otherwise zero.

The included original group is reconstructed uniquely from the root,
all matching endpoints, the actual retained directed cycles and the
selector. Its two directions are not duplicated by a later theorem.
For an affected old row combine ALL its pool losses into one ell_s,
then apply exactly one policy below. No repair enters any R25 pool.

### 11.3. Exhaustive short cases and their actual policies

The positional classification and original all-core-Q exclusion are
R53 Theorem 53.2, used only at actual pools. They do not remove any
short receiver baselines. The remaining rows are:

* (2,0,2): one-core Q and all-core M. Use the single globally selected
  noncollision core-root block in DRAFT_202_CORE_ROOT_V1.md, SHA256
  a539c4ba879bb014d2a7c0c091bb9d874bcaaf05cf35937045104048f5c8840c.
  Complete K=W=(m+d)/(3A); total loss is at most 4c/[4(m+d)]. All four
  selected exits receive ell_s/4. The exact seven-triangle argument
  excludes the otherwise problematic three-collision m=3,d=3 claw.

* (2,1,1): two adjacent core vertices in Q and one mixed matching pair.
  Use DRAFT_MIXED_SHORT_COLUMN_V2.md, SHA256
  051613a1f1c161d5ab55b56270e08badef3e8032dbcbbdd71b15c24a9b99ee7f.
  Both possible core-root pool sets belong to the same original row.
  Original K=max(0,a+b-m)/(3A), full W=(a+b+T)/(6A). The original gate
  and fixed-core incidence lemma imply u+v>=1. Restore the entire ell_s
  uniformly over all 2(u+v) ordinary-root outputs borrowing its unique
  mixed pair. All other legal outputs remain unchanged.

* (3,1,2): use the already independently approved and published
  DRAFT_ALLCORE_MATCHING_ZERO_LOSS_V1.md, SHA256
  db0601f87265468e25236fd784db3eaa79933bf59eec1b27daf88a54dc15702c.
  Its unique qualified short signature has occupied pools but rho=0
  for e>=6. Thus there is no short restoration from this class.

The three actual row classes are separated by the number of core
vertices in Q and ordinary endpoints in M. Prior R52/R53 short rows
have different counts. Long rows have Q length e-1>=27, so none is a
short row. Every actual old row is normalized and restored once.

### 11.4. Long rows and all actual long receiving competitors

For retained C4 core count k in {2,3,4}, an affected long row has at
most b=8-k core vertices in its actual Q. Use every ordinary root whose
two cyclic Q neighbors are ordinary, all m actual matching pairs, both
patterns and both directions. There are at least

    4m [e-1-3(8-k)]

legal exits, all outside every R25 pool, against at most 4m(8-k) pool
edges. The actual combined loss therefore gives per-edge increment at
most alpha_k beta/W, with alpha_k=(8-k)/(e-1-3(8-k)).

At every ordinary-root receiver ALL formal long inverse blocks are
legal, and each long inverse has at most 12-k core vertices split
between its Q and M. Missing cross edges are only core-to-core, hence
r<=floor((12-k)^2/4). All long original gates pass at e>=28. For k>=2,

    W>=K>=kappa_2=6(3e-28)/(7e-4),
    alpha_k<=6/(e-19),
    kappa_2-(1+6/(e-19))
      =[(e-28)(11e-107)+144]/[(7e-4)(e-19)]>0.

Thus every actual long direction, after its entire restoration, is at
most its original unnormalized beta. Its original complete W is not
changed. For k=3 a stronger complete-column estimate keeps the actual
short geometry and gives

    L<=e/[2(3e-23)],
    Delta_long<=5L/(e-16),
    L+Delta_long<=e(e-11)/[2(e-16)(3e-23)].

These are the actual channel lemmas in LONG_CHANNEL_DRAFT_V1.md,
SHA256 79febc172bcb35b8010dc41ad0ffe9219b85e54d0d04c992284bcd8eaa3ba477.
Its old conditional 49/72 discussion is superseded here by the reviewed
mixed draft's analytic 2/3 bound; it is not promoted as a separate theorem.

### 11.5. One complete budget at each physical receiver

Let A=(7e-4)/(6(e-1)), w4=1/(12A), we=1/[4(e-1)A]. The exact raw
mass is 8w4+2e we=1. Every physical column uses its full original

    1-H=S0+SK+SW,

with all missing, rejected and qualified inverse directions accounted for.
No separate budget is given to a source support, repair type or orientation.

### 5.1 Core-root (2,0,2) receivers

The signature is core singleton, two-core C4, and all-core remaining M.
The unique wholly-core removed block yields at most two changed rows.
A type-1 selected block has four genuinely missing directions, paying
Delta<=4w4 from the one S0_short. A type-0 selected block has six,
paying Delta<=6w4. All other original short and long W remain in H.

R52 ordinary-C4 and R53 A short receivers have respectively two and one
ordinary remaining matching endpoints. R53 B and all long receivers
have ordinary singletons. Therefore no other repair arrives here.
The actual target cannot be an R25 pool by the full selected-block test.

### 5.2 Ordinary-root, two-core-C4 receivers

These may receive the old R53 B short repairs AND new k=2 long repairs.
They must not be called disjoint. The R53 B full short ledger proves
C+Delta_B<=8w4-19/1008 whenever that short repair is present. The new
long policy proves L+Delta_long<=2e we, including ALL long inverses.
Together the same physical column has load at most 1-19/1008.
If no B short increment arrives, unchanged qualified short entries
have total at most their raw 8w4, and the full load is at most one.
No R53 B short budget is spent a second time.

### 5.3 Ordinary-root, three-core-C4 receivers

If the remaining matching is all-core, the complete short ledger is
the four actual inverse pairs in the mixed draft, with the two literal
original-K decisions, exact W, and BOTH arriving mixed row pairs. The
fixed-support geometry and ORIGINAL allocation table give one shared
h_D(a)+h_D(b)+h_D(c)<=1, implying

    C+Delta_mixed<=2/3.

Combine the complete actual long baseline and all long arrivals from
section 4 in this SAME column:

    H+Delta_mixed+Delta_long
      <=B(e)=2/3+e(e-11)/[2(e-16)(3e-23)]<=121/122<1.

The uniform comparison is the exact identity

    121/122-B(e)
      =(e-28)(87e-782)/[183(e-16)(3e-23)]>=0.

Here S0=0, SK=SK_short, and 1-H=SK_short+SW_short+SW_long. This single
sum pays all short and long increments. The shorter short-only raw
budget can fail: the positive named family has C+Delta_mixed=47/72,
larger than 8w4. It is not a complete-column deficit.

If the remaining matching has an ordinary endpoint, no mixed short
policy arrives. Retain its actual short baseline at most 8w4 and use
the long per-direction raw bound. Its total is at most one. This case
does not apply the all-core short formula to a different actual M.

### 5.4 Other columns and optional wholly-core C4

Ordinary-root four-core-C4 columns receive only long restoration: the
all-core-Q pool inverses fail original K, and (3,1,2) supplies no short
withdrawal. Their exact old short baseline stays at most 8w4, and the
complete long final load is at most 2e we. No other new increment arrives.
The inherited ordinary-/one-core-C4 receivers are otherwise unchanged.
Earlier all-long/five-circle domains are separated by the actual produced
length multiset or matching size. Any ordinary prior old inverse is
already included in the complete H, regardless of source description.

### 11.6. Row and pool conservation; genuine unbounded positive losses

Each pool has final old plus new load (1-rho_t)H_t+h_t
=min(1,H_t+h_t)<=1. No restoration enters a pool. Each old row gains
exactly its one combined ell_s back over legal exits; every unchanged
row remains at one. Each new direction uses its unchanged unit original
allocation. The physical-column cases above cover all receiving traffic.

For EVERY even e>=28, the literal (2,0,2) family in its draft has
Q=(10,o0,o1), M={08,79,5x}, COMPLETE K=W=2/A and exact ell=1/6>0.
The literal (2,1,1) family has Q=(5,8,o0), M={6(10),79,4o1},
COMPLETE K=W=4/(3A), and exact ell=1/4>0. Both use q=e-3 and actual
long covers of length e. Every vertex and edge is specified in those
drafts; both reverse directions and every original R21 baseline remain.
The first gives four actual nonpool exits; the second gives two.

These examples lie outside the R52 ordinary-C4 and R53 one-core domain,
fail the inherited empty-pool test, and do not satisfy all-long profile
hypotheses. They witness genuine short losses, not merely K-qualification.

### 11.7. Exact boundary

This argument constructs direct legal restoration with complete columns;
it needs no R36 relay. No full-I deficient cut is exhibited. All fixed-
core tables are finite geometric proofs about the one specified twelve-
core, and all dependence on e is symbolic. Named controls check actual
weights and collisions but are not an e/order extrapolation.

The new union remains a partial domain of the fixed arbitrary-n target.
Two-circle profiles with smaller long e, the ordinary-C4 e=28 gap left
by the R52 threshold, and multiple-short low-count profiles remain open
within this approach. Unrestricted G and the main conjecture remain open.
Graph legality, completeness of the pool classification, allocation facts
and the source-union interpretation are not yet formalized in Lean.

### 11.8. A concrete remaining unbounded two-short profile

The next unbounded obligation is an actual profile {4,4,e}, with TWO
actual C4 channels entering the same complete inverse ledger. The
[explicit remaining-profile note](../audit/narayanan01/round54/FIRST_REMAINING_PROFILE.md)
gives q=e+1, n=e+33, original support T, two ordinary C4s and an actual
long cover for every even e>=28. Its prospective short old direction has

    A=Phi({4,4,e})=(11e-8)/[6(e-1)],
    ORIGINAL K=COMPLETE W=7/(3A)>1, f=1/28,
    four genuine T10 pools with prospective h=1, ell=1/7.

These new R25 rows are NOT claimed admitted. The note identifies actual
positive-loss data for the next extension; there is no completed direct
column budget or full-I cut for that extension here. In particular its
A and both short inverse channels cannot be replaced by the {4,e}
normalization just proved. Smaller e and the ordinary {4,28} interface
also remain outside the present new theorem.

## 12. Independent evidence, failed routes and issue review

The finite controls are separate from the analytic proofs. The independent
review reconstructs the fixed twelve-core and original allocation and
then checks named complete physical columns, retaining every original
K and complete W. It does not extrapolate a finite e sweep.

| Named independent control | Exact result |
| --- | --- |
| (3,1,2), e=6 pool | H=1/9; H+h=23/45; rho=0 |
| (3,1,2), e=28 pool | H=7495/28359; H+h=94193/141795; rho=0 |
| (2,0,2), e=28 | K=W=27/16; exact loss 1/6; four exits, each two arrivals and increment 1/12; final 38039/117585 |
| (2,1,1), e=28 | K=W=9/8; exact loss 1/4; two exits with all 64 formal directions; short 29/72 plus increment 1/4; final 7681195825118/8957201351805 |
| Independent long k=2 / k=3 receivers | all 56 actual long inverses retained; actual combined source losses 2/137 and 2/141; total long increments 1/5343 and 1/6345 |

At the named mixed short receiver, the COMPLETE old long baseline is
14673070652629/71657610814440 and actual long increment is ZERO.
It is not advertised as a physical column with positive increments of
both kinds. The finite public-contract probe allowing both kinds is a
synthetic finite-weight test, not a graph realization. The analytic
common-column theorem nevertheless bounds all actual possible arrivals.

The earlier ordinary-root candidate for (2,0,2) had a coarse joint short
cap 49/72, exceeding the short raw lower budget 9/16. This was a failed
sufficient short-only estimate, not an actual complete-column deficit.
The final global core-root choice separates those increments. The initial
explorer's overly broad C7 allocation is preserved as failed input; all
final controls use exactly the four old C7 allocations and uniform
additional supports. No R36 relay or necessity claim is inferred.

The independent long control's first attempt incorrectly applied a changed-
row good-root bound to unchanged long inverses. Its failure and corrected
scope are retained; the mathematical draft was unchanged. The root replay
driver's first attempt rejected a mistyped expected hash BEFORE running any
scientific control. Its driver and receipt are preserved; the corrected
pin is the independently sealed original hash, and attempt02 actually
replayed all FOUR unchanged independent scientific controls with complete
stdout byte-identical in every case. No scientific expected output was
changed to obtain the pass.

Direct issue reads and final per-issue conclusions are recorded in the
R54 issue-review directory. The initial complete bodies/addenda of #20--27,
all-page comments and repository listing match R53; comments are empty and
#27 is latest. The R53 C7-helper issue is a latent reuse/scope defect, not
an error in its published named ledgers: independent instrumentation found
all 24 exercised supports were T C5 and exactly reproduced those ledgers
under the correct allocation. Frozen evidence remains unchanged. No issue
reply, closure or third-party instruction was acted upon.

## 13. Approved public Lean contract and formalization boundary

The [public specification](../audit/narayanan01/round54/PUBLIC_SPEC.md),
SHA256 04079432c7b69931775d8b09b208ee100428120128a0d3e09cbea59ba134dd84,
is byte-identical to the independently approved proposal. Its original
authorship/status wording is retained; approval is an external immutable
record, not a later edit to its signatures. It has FOURTEEN exact new
definition bodies and NINE complete theorem contracts:

1. Counted shared missing-slot repair, including coefficients 2 and 3.
2. Literal original mixed-triangle Nat admission equivalence.
3. Complete eight-slot (3,1,2) pool, heterogeneous long W, and actual rho=0.
4. Original long gate from r<=25.
5. Original long gate from r<=20.
6. All-real threshold and uniform 121/122 parameter certificate.
7. Literal receiver qualifications, exact W and complete pair masses.
8. Shared-allocation scalar bound 2/3, derived from transparent degree data.
9. Complete physical column with all formal slots, literal original-K
   filter, heterogeneous long K/W, all increments and one shared ledger.

No final 2/3 or 121/122 inequality is an assumption. The existing R52
coefficient-one missing-slot theorem is NOT misrepresented as covering
coefficients 2/3: the new counted theorem states those caps explicitly.
The unchanged R50 combined-row theorem and R52 exact complete-slot ledger
supply their original finite algebra.

The fixed-core support/adjacency classification, actual legal outputs,
selector, exact original root allocation, source identity, geometric
completeness and conversion to the graph source union remain analytic.
No new theorem proves Narayanan01.Conjecture. The independent verifier
froze all fourteen definitions, fourteen definition-body equalities and
nine complete signatures before the production module existed. The
freeze receipt is 896244ff31cc4294160d2b6b44da3e275b8e582afa0905ff8e9b11596d23be57.
Its expected types actually syntax-compiled against freshly compiled old
R50--R53. Production proof execution and exact new CI attribution are
recorded only after those executions happen.

## 14. Publication and execution attribution

The first approved partial checkpoint was actually published at
04dfdcdc6283b5ccee2616df3ed40877045807b5, parent 0431d35c9c40e7db2587a9b116de8cc653c66a8b,
tree 13310fdc962053189ea001c790c1c4259d005018. Its exact ten inherited
push workflows all succeeded, including R53 run 47368357774. This is not
new R54 formal evidence. [Publication receipt](../audit/narayanan01/round54/checkpoint_publication.json)
and [exact CI inventory](../audit/narayanan01/round54/checkpoint_ci_summary.json)
preserve this distinction.

The wider mathematical review, public specification, independent controls,
failed routes and first remaining obligation are retained in this research
branch continuation. The new R54 source, full frozen wrappers, actual local
execution and exact new workflow will receive their own proof-commit and
remote execution attribution. Main, CRIM and Draft PR #5 remain outside write
scope. No merge, promotion, reset or force-push is part of this work.
