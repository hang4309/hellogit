# Drafter proposal: one actual core vertex on C4, one actual even circle

This is an explorer/drafter proof proposal for independent review. It is not
an independent verification. The arbitrary-n Narayanan conjecture remains
OPEN. All graph statements concern the exact R50+x graph of R51 §1.

## 1. Proposed domain and unchanged original table

Add every original R25 source whose residual even cover is one actual
directed C4 containing exactly ONE core vertex and one actual directed
even circle of length e>=28. All induced core supports, actual partitions,
tours and both directions are included. The four satellites remain their
actual directed C5s. An actual support U has |U|=2m-1, 3<=m<=6; no existence
claim for every possible support length is needed.

Keep all original R21 directions passing their own ORIGINAL K>=1, with
complete original row sum W. No old row is newly admitted by actual W.
Use f_st=beta_st/W_s and the complete original H_t. At every active pool
use its own rho_t=max(0,H_t+h_t-1)/H_t (zero if H_t=0), where 0<=h_t<=1 is
the actual aggregate allocation of the two new directions. Combine every
actual loss once: ell_s=sum_{t in P_s} rho_t f_st. No repair below enters a
pool. Every changed row has one restoring distribution of total ell_s.

Throughout,

    A=2/3+e/[2(e-1)]=(7e-4)/[6(e-1)],
    w4=1/(12A), we=1/[4(e-1)A],
    8w4+2e we=1.

For e>=28, 7/6<A<=32/27 and 7/2<3A<=32/9<4.
Every relevant I source has exactly the main odd channel and the four
satellites. Each satellite has at most its one bridge to the matching,
so its actual I degree is zero and its positive-part K term is zero.
All displayed W values below are therefore COMPLETE, not channel-only.

## 2. Exact triangle formulas, including the original gate

All matching endpoints in this discussion are core or ordinary. Write
d_M(z) for the number of F-neighbors of z among all 2m matching endpoints.
For two core vertices x,y define

    T_M(x,y)=sum_{pq in M} [1_F(x,p)1_F(y,q)+1_F(x,q)1_F(y,p)].

Let J count the actual attachment patterns with BOTH tested cross edges
absent. The literal degree identity is D_I=4(3m-r)+2J. The complete
triangle formulas are:

| Actual Q | r | J | D_I | Original K | Complete W |
| --- | --- | --- | --- | --- | --- |
| three ordinary vertices | 0 | 0 | 12m | m/A | m/A |
| one core x, two ordinary; a=d_M(x) | 2m-a | 0 | 4(m+a) | (m+a)/(3A) | (m+a)/(3A) |
| two adjacent core x,y, one ordinary; a=d_M(x), b=d_M(y), T=T_M(x,y) | 4m-a-b | 2m-a-b+T | 2(a+b+T) | max(0,a+b-m)/(3A) | (a+b+T)/(6A) |

For the last row, roots x,y and the ordinary vertex have respectively
2b, 2a and 2T actual outputs. These counts include both directions.
At each root and each actual matching pair, every pattern with the two
required F edges gives exactly two actual directed outputs. This describes
all legal outputs, including every outside exit, without adding labels.

## 3. Complete short-pool classification

At a pool let v be its core singleton and D its COMPLETE induced-path
deletion matching. Its endpoints induce U-v, an even path. Vertex v sees
exactly its two path endpoints. Let c be the unique core vertex of the
actual C4. Consuming any actual adjacent block yields exactly one of:

### A. Borrowed block is mixed

The block is p={c,o}, with o ordinary. The inverse has Q=(v,a,b), with
a,b ordinary, and M=D union {p}. Put delta=1 if vc is absent, 0 otherwise.
Then

    r=2m-4+delta, J=0, D_I=4(m+4-delta),
    K=W=(m+4-delta)/(3A)>1,
    c_s=beta4/W=1/[4(m+4-delta)].

The unique core root v borrowing p gives four legal actual pool outputs.
They need not have identical H or rho. These are ALL possible R25 pool
outputs: other roots are ordinary, and any other borrowed pair leaves the
ordinary endpoint of p in the reconstructed support. Such a support cannot
be an induced odd cycle of length at least five. Thus ell_s<=4c_s.

At root v all m borrowed pairs give four outputs. At either ordinary root
there are 2(4-delta) outputs. Every output other than the four stated pool
outputs is outside all R25 pools. These are all the legal outside exits.

### B. Borrowed block is ordinary

The block is p={b1,b2}, both ordinary. The inverse is Q=(v,c,a), where a
is ordinary and vc is an actual F edge; M=D union {p}. Put

    d=d_D(c),
    t=sum_{xy in D}[1_F(v,x)1_F(c,y)+1_F(v,y)1_F(c,x)].

Here 0<=t<=2 since v sees only the two path endpoints, in distinct pairs.
The exact original values are

    r=4m-6-d, J=2m-4-d+t, D_I=2(d+t+8),
    K=max(0,6+d-m)/(3A), W=(d+t+8)/(6A),
    c_s=1/[2(d+t+8)].

Since 7/2<3A<4, the ORIGINAL gate is exactly d>=m-2. In particular every
modified B row has d>=1. No rejected B row is admitted through W.

Only roots v or c borrowing the UNIQUE ordinary pair p can reach any R25
pool. Root v gives four. Root c gives four precisely when D union {c}
closes the same induced path to an induced odd cycle and passes the
selector (the core support precedes the satellites). The geometric
condition is that c sees exactly the two path endpoints; it implies d=2,
t=0. All actual pools are counted once even in this two-support case.
Therefore ell_s<=8c_s, with the sharper 4c_s when only one core root closes.

For completeness, root v has 4+2d legal outputs: four borrowing p and two
for each c-adjacent endpoint in D. Root c has eight: four borrowing p and
four borrowing the two endpoint pairs of D. Root a has 4+2t: four borrowing
p and two per legal cross pattern on D. Every output apart from the stated
four or eight pools is a legal outside exit. This gives D_I exactly.

There is no third short-pool case: an actual one-core C4 has two mixed
blocks and two ordinary blocks. Both old directions of each legal inverse
are retained as distinct original rows.

## 4. A repair: four core-root exits, one shared missing-slot reserve

Choose canonically one endpoint pair d0 of the induced path U-v, by the
fixed vertex order. At root v borrow d0. Since both other Q vertices are
ordinary, both patterns and both output directions are legal: four exits.
They retain p, including its ordinary endpoint, and hence are outside every
R25 pool. Give each exit ell_s/4<=c_s.

One physical receiving column has core singleton v, a C4 with the two
adjacent core endpoints of d0 and the two ordinary Q vertices, and a target
matching with exactly ONE ordinary endpoint. To reconstruct a changed A
row, the removed block must be wholly core. There is exactly one such
actual block, d0. It reconstructs at most TWO old directions, each with
one complete combined loss. Thus ALL arriving A increments satisfy

    Delta_A<=2c_s<=2w4.

The singleton v sees exactly three C4 vertices: both ordinary vertices and
one endpoint of d0. Exactly two adjacent blocks are invalid inverses, giving
FOUR missing directions and ONE reserve S0_short=4w4. Therefore

    H+Delta_A<=1-4w4+2w4=1-2w4<1.

All other legal short inverses (including two-core Q where they occur),
all original qualification decisions and every unchanged long inverse
remain in H with their complete W. The exact identity is

    1-H=S0+SK+SW.

No second account is assigned to a pool name, a source direction, or a
different short inverse type. B repairs below have ordinary roots, so do
not arrive here.

## 5. B repair: four ordinary-root exits and the whole short budget

For a changed B row use its unique ordinary Q vertex a as root and borrow
its unique ordinary matching pair p. Both patterns and both directions
give four legal exits. The root is ordinary, hence no exit is an R25 pool.
Give each exit ell_s/4<=2c_s. This policy does not choose an anchor between
v and c, so a row with two pool supports still has only one distribution.

At a physical B receiver, the actual C4 consists of the adjacent core pair
v,c and the adjacent ordinary pair p; the singleton is ordinary and the
remaining matching is exactly D, all core. A changed B inverse must remove
the wholly ordinary block. It is unique, so there are at most TWO arriving
old directions. All their increments together satisfy

    Delta_B<=4c_s=2/(d+t+8)<=2/9.

The eight actual short inverse directions are all legal. Their EXACT
complete normalized baseline, including every unchanged direction, is

    C=1/(d+t+8) + 1/(6m)
       + 1/[2(m+2+d)] + 1/[2(m+4)].

The four terms are respectively the ordinary removed block (the two B
directions), the core removed block (two all-ordinary triangles), and the
two mixed removed blocks (two directions each, with core c or v).
Their original K and complete W are respectively

    B: K=max(0,6+d-m)/(3A), W=(d+t+8)/(6A);
    all ordinary: K=W=m/A;
    one core c: K=W=(m+2+d)/(3A);
    one core v: K=W=(m+4)/(3A).

All pass the original gate. With m>=3,d>=1,t>=0,

    C<=1/9+1/18+1/12+1/14=9/28,
    C+Delta_B<=9/28+2/9=137/252.

For every e>=28 the actual raw short-circle mass is

    B_short=8w4=2/(3A)>=9/16,
    B_short-(C+Delta_B)>=9/16-137/252=19/1008>0.

Every unchanged long inverse retains its actual original K decision and
complete W. Its total normalized load L is at most its single raw budget
B_long=2e we; missing or rejected directions only lower it. Consequently

    H+Delta_B=C+L+Delta_B<=1-19/1008<1.

This is one complete column ledger. More explicitly S0_short=SK_short=0,
SW_short=B_short-C, and Delta_B fits this ONE short normalization saving.
All long S0/SK/SW remain included in 1-H. No long repair described below
has a two-core retained C4, so there are no hidden long increments here.

## 6. Long repair: actual one-core C4 and exact unchanged short baseline

An affected long row has main Q length e-1. It retains the actual one-core
C4 and its matching contains at least 2m-2>=4 core vertices. Thus Q has at
most b=13-2m<=7 core vertices. Take all ordinary roots with both cyclic
Q-neighbors ordinary. At most 3b positions fail this test, so

    g_s>=e-1-3b>=e-22>0.

At each good root borrow every one of the m actual pairs, with both
patterns and both directions. There are 4m g_s distinct legal exits,
outside all R25 pools because their root is ordinary. Every pool root
lies among the at most b core vertices, so |P_s|<=4mb. Combining all
pool losses once and distributing uniformly gives

    ell_s/(4m g_s)<=alpha(e) beta_Q/W_s,
    alpha(e)=7/(e-22).

These receivers retain an actual C4 with exactly ONE core vertex c. At
their ordinary singleton, ALL formal short and long inverse blocks are
legal. The core c lies outside the main Q and M of every long inverse;
the remaining eleven core vertices split between Q and M. Therefore

    r_long<=floor(11^2/4)=30,
    W>=K>=[3-30/(e-1)]/A=18(e-11)/(7e-4)>1.

This applies to ALL actual long inverses, changed or unchanged, not merely
the rows chosen for repair. The complete long old baseline satisfies

    L<=2e we / {18(e-11)/(7e-4)}=e/[6(e-11)].

Let r_c be the number of missing F edges from c to all endpoints of the
CURRENT target matching of size m-1, so 0<=r_c<=2m-2. Removing either mixed
C4 block gives two all-ordinary triangles; four directions in total have
K=W=m/A and normalized weight 1/(12m). Removing either ordinary block gives
a one-core triangle with r=r_c,J=0,K=W=(3m-r_c)/(3A); four directions in
total have weight 1/[4(3m-r_c)]. Thus the EXACT retained short baseline is

    C=1/(3m)+1/(3m-r_c)<=1/9+1/5=14/45.

All eight directions pass their ORIGINAL gate. None receives a short
increment here: both short repair policies produce two-core C4 receivers.
The complete simultaneous long increment is Delta<=alpha(e)L. Hence

    H+Delta<=14/45+e(e-15)/[6(e-22)(e-11)],
    1-(upper bound)
      =[47e^2-1821e+15004]/[90(e-22)(e-11)]>0,
    47e^2-1821e+15004=(e-28)(47e-505)+864.

At e=28 the complete upper bound is 77/85. All formal directions here
are legal and qualified, so S0=SK=0. Keeping the actual split

    B_short=8w4, B_long=2e we,
    SW_short=B_short-C, SW_long=B_long-L,
    1-H=SW_short+SW_long,

the displayed inequality pays ALL arriving long increments from this
single sum. There is no assertion that the long increment fits a separate
per-edge raw cap at the threshold. The short baseline is not replaced by
the pure-ordinary value 2/(3m).

## 7. Simultaneity with both R52 theorems and the prior source union

The new short A and B rows have main Q length three, while the new long
rows have main Q length e-1>=27. Within short rows, A has one core Q
vertex and one ordinary matching endpoint; B has two core Q vertices and
one wholly ordinary pair. The R52 ordinary-C4 short rows have one core Q
vertex and one wholly ordinary pair. These actual rows are disjoint.
For long rows, retained C4 core counts zero versus one separate old R52
and new rows, and are unchanged by the long policy.

The receiving classes are likewise physically disjoint:

| Repair | Root | C4 core count | Ordinary endpoints in remaining matching |
| --- | --- | --- | --- |
| R52 ordinary-C4 short | core | 2 | 2 |
| new A short | core | 2 | 1 |
| new B short | ordinary | 2 | 0 |
| R52 ordinary-C4 long | ordinary | 0 | unrestricted |
| new long | ordinary | 1 | unrestricted |

No column has a separate budget for each row type: the preceding proofs
sum every arriving row at its actual physical column. Different matching
sizes and produced even-length multisets separate the older all-long and
five-circle domains. Old empty profiles cause no withdrawals. The R51
spectral exclusions still apply; all original R21 traffic is already H.

At each pool the complete old withdrawal plus actual new demand is
(1-rho)H+h=min(1,H+h)<=1. Every changed old row is restored to one, every
unchanged row is retained, and every new row receives its unit allocation.
This proposes a strict joint auxiliary source-domain enlargement, not the
arbitrary-n conjecture or an implementation-level formalization.

## 8. Literal positive-loss family at EVERY even e>=28

Take T=(0,8,7,9,10), q=e-3 ordinary vertices o_0,...,o_(e-4), all four
satellites, and actual residual circles

    C4=(x,o0,o1,o2),
    S_e=(1,o3,2,o4,3,o5,4,o6,5,o7,6,o8,o9,...,o_(e-4)).

This is a complete source on n=e+29 vertices. Every displayed consecutive
pair is an actual F edge. Use the existing T allocation, whose root-10
aggregate h equals one, on every actual residual tour and direction.

At root 10 let D={08,79}. Inverting the mixed block {x,o0} gives

    Q_A=(10,o1,o2), M_A=D union {{x,o0}},
    delta=0,r=2,J=0,D_I=28,
    K=W=7/(3A)>1,c_A=1/28.

Its four actual T10 pools all have h=1 and positive old occupation, hence
rho=1. Its exact combined loss is ell_A=1/7. Each of its four canonical
core-root exits receives 1/28. Both reverse source directions are present.

Inverting the ordinary block {o0,o1} gives

    Q_B=(10,x,o2), M_B=D union {{o0,o1}},
    d=1,t=0,r=5,J=1,D_I=18,
    ORIGINAL K=4/(3A)>1, COMPLETE W=3/(2A)>K,
    c_B=1/18.

Here x sees only 0 in D, so only root 10 can close a pool support. Exactly
four T10 pool edges have rho=1. The exact loss is ell_B=2/9. At ordinary
root o2, borrowing {o0,o1} gives four exits, each gaining 1/18. Again both
old directions arrive and are counted once each at every selected physical
receiver. This is positive ORIGINAL-qualified loss through the actual
short C4 for every even e>=28, in both genuinely different short geometries.

The profile {4,e} fails the older all-long hypotheses, the five-circle R52
profile, and the R51 strict empty-pool test. For the latter, A<=32/27 while
m-(2m-4)/(e-1)>=3-2/27>32/27. Its C4 is not ordinary, so it is outside R52.2.

## 9. Evidence status

The argument above is symbolic in arbitrary even e>=28. No graph-order
sweep is used. A named e=28 graph with full physical receiver ledgers is
being prepared as a drafter geometry control. Independent review is still
required; no independent proof status is asserted here.
