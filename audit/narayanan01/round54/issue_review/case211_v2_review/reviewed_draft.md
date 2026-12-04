# R54 drafter theorem: mixed short losses and the complete three-core receiver

Status: strict mathematical draft for independent review. This is not its
own independent verification. Exact baseline HEAD
0431d35c9c40e7db2587a9b116de8cc653c66a8b; the graph is exactly R50+x.
All old R21 directions retain their ORIGINAL K gate and COMPLETE W.
The R50 allocations on its eight supports and the R51 uniform allocations
on additional actual induced supports are unchanged. The main arbitrary-n
conjecture remains open.

## 1. Scope and the physical column being proved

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

## 2. Exact old row, both core roots, and every legal output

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

## 3. Exact finite-core geometry: the complete induced-support list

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

### Core fact I: at most two incidences into a deletion path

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

### Core fact II: one shared allocation bound for every D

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

## 4. Complete receiver geometry and ORIGINAL short qualifications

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

## 5. ALL arriving mixed increments at this one physical column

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

## 6. Analytic bound for every actual mixed receiving column

If no qualified inverse pair has a positive h at either endpoint, every
qualified increment coefficient in (*) is zero. Each U term is at most
1/8, and each qualified P is at least m+5+eta>=8, so (*) is at most
1/2. Otherwise there is a qualified inverse pair with some positive h
at one of its core roots. Use symmetry to call it ab. This split proves
the stronger scalar statement directly from the displayed hypotheses;
it does not need an assumption that an actual withdrawal is positive.

### eta=0: the two outside core vertices are nonadjacent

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

### eta=1: the three C4 core vertices form a triangle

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

## 7. Full long baseline, long arrivals, and one shared complete ledger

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

## 8. Genuine positive short loss for every even e>=28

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

## 9. Evidence and remaining boundaries

The exact twelve-core support and allocation tables may be replayed by
a finite-core control. That control is supporting drafter evidence only.
The proof of the unbounded e statement is the adjacency argument,
shared-allocation inequality, complete four-inverse-pair expression (*),
and the displayed symbolic long bound and polynomial.

The separate (3,1,2) no-withdrawal draft keeps its original qualifications
and exact short column. The (2,0,2) core-root missing-slot proof and its
physical-column uniqueness require their own independent review before
claiming the full two/three-core-C4 source-union theorem. No Lean execution,
remote CI, or independent approval is claimed by this draft.
