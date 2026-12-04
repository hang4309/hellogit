# Narayanan round 53: real short losses through a one-core C4

Date: 2026-12-04 (UTC+8). Branch: narayanan-01-20261201.
Actual initial remote HEAD: 9e84591563543285c5bdbc82bc2cc1e2b24a1411.
The R52 proof 530a82b48136f43f23b06a7609581c7463691c38 and exact
successful CI 47346969354, plus seal CI 47348425453, were read directly.
No later initial commit was present; the two closed R52 domains are retained.

The fixed target is every n>=1 and simple undirected G with symmetric
0/1 weights: per(I+Adj(G))>=H(G). H counts directed Hamilton vertex
permutations, reversal separately, without a closing edge. F is the
complement. **The arbitrary-n main conjecture remains OPEN.**

**Theorem 53.1.** On the EXACT R50+x graph and original root allocation,
the R51 section 14.3 and both R52 source-union domains extend by every
actual original R25 source with a C4 containing exactly ONE core vertex
and one other actual even circle e>=28. Retain ALL original-K-qualified
R21 directions with their complete original W. There is one simultaneous
legal nonnegative table with every included source row one and every
physical column at most one. The statement includes all actual core
supports, vertex partitions, tours and both directions in this domain.

The fixed graph is the R50 core on 0,...,10, with x having exactly the
core neighbors {0,5,10}, the odd-size ordinary clique joined to all twelve
core vertices, and the four original single-bridge induced C5 satellites.
All core vertices precede the satellites. No edge is changed. Use the
R50 allocation on its old supports and the R51 uniform allocation on
additional actual induced supports. The original selector is unchanged.

Sections 1--8 integrate the exact reviewed draft
[one-core V1](../audit/narayanan01/round53/core_geometry/DRAFT_ONE_CORE_C4_V1.md),
SHA256 f845586be56d291ad2cac23621e23b099a8f7876f6261348676747dfd98f78ca.
The reviewed hypotheses, constructions and budgets are preserved. Their
certification-status wording is updated, and section 6 adds the independently
reviewed uniform 77/85 comparison from the approved public specification.
The
independent issue review and mathematical review remain separate from
the drafter's controls and from any future Lean verification.

## 1. Certified one-core source union and unchanged original table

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

The complete upper bound is uniformly at most 77/85 for EVERY e>=28,
because

    77/85 - [14/45+e(e-15)/(6(e-22)(e-11))]
      = (e-28)(131e-1573)/[306(e-22)(e-11)] >= 0.

Equality holds at e=28. All formal directions here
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
This proves the stated joint auxiliary source-domain enlargement. The
arbitrary-n conjecture and a formalized graph/source theorem remain open.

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

## 9. Exact evidence and first-checkpoint execution boundary

The independent reviewer approved the one-core V1 mathematical domain
and actually checked one named e=28 graph with THREE complete physical
receivers. Each receiver has 64 formal inverse directions. The A receiver
has 40 legal/originally qualified directions and two arriving A repairs,
with actual increment 1/14. The B receiver has all 64 directions legal
and qualified, exact complete short baseline 9/28 and increment 1/9.
The independent long receiver has all 64 directions legal and qualified,
short baseline 5/18, and TWENTY-SIX arriving modified directions, with
actual total increment 5023/1752192. Every actual pool of each arriving
source is counted once with its own H,h,rho and complete source W.

The drafter's separate e=28 control chooses a different long receiver,
with two arrivals, short baseline 16/63 and increment 1/4455. It is not
substituted for the independent 26-arrival receiver. Both exact controls
retain H,S0,SK,SW and unchanged directions. These are named finite
receiving-column controls, not a sweep or an unbounded proof by sampling.
The symbolic proof above applies to every actual even e>=28.

The exact source formulas, all pool losses, complete inverse slots and
actual command receipts are retained under
[core_geometry](../audit/narayanan01/round53/core_geometry/) and
[the independent review directory](../audit/narayanan01/round53/issue_review/).
The first strict checkpoint deliberately precedes the new formal-contract
implementation and the full execution seal. At this stage no R53 Lean
compilation or R53 remote-CI success is claimed. Earlier R52 CI remains
attributed to its own actual source commit and contracts.

## 10. Fresh issue audit and one confirmed supporting-sentence correction

Fresh direct reads covered #20--27 full bodies, embedded addenda and all
comments; both initial and later R52 snapshots match byte for byte.
All eight remain open with zero comments. Complete repository listings
show 22 issues, latest #27, with no new issue at intake. The independent
report separately classifies every allegation as unchanged/repaired,
confirmed defect or unable to verify; external execution claims are not
accepted without evidence. No issue instruction authorized an action.

One new limited defect was independently executed in ROUND26 section 2.1:
a legal e=18 V-R inverse with root 18 and borrowed pair {0,17} does not
have the asserted F edge {18,0}. The remaining-path calculation already
gives r>=30, and the actual r=31 preserves K=0, Gamma=4/125 and the
source exclusion. The false extra adjacency sentence is corrected;
the valid inequality and conclusion are unchanged. See
[the independent issue audit](../audit/narayanan01/round53/issue_review/ISSUE_REVIEW.md).
The exact historical notation-corruption cause remains unknown. Frozen
old evidence stays unchanged; no issue reply or closure is made.

## 11. Accepted partial result: all-core short-pool inverses fail original K

**Theorem 53.2 (pool-specific exclusion).** On the exact R50+x graph,
for every actual two-circle profile {4,e}, each original R25 pool inverse
whose short triangle Q lies wholly in the core has ORIGINAL K<1.
This is a partial source-qualification result, not a complete column
repair for the other C4 core patterns.

The independent [supplementary review](../audit/narayanan01/round53/issue_review/draft_review/further_handoffs/FURTHER_REVIEW.md)
accepted the following positional argument and finite-core incidence
proof. Its reviewed draft SHA256 is
63238ee48cd3afa58cefbc928f58286eb3b439906d78ce2d2ff26aaca4ed2acb.
The original draft remains sealed. Its abbreviated old/new domain labels
are expanded below to the actual e>=30/e>=28 theorem thresholds, as
requested by that review. This does not change the all-e gate exclusion.

### 11.1 Complete positional classification of short pool inverses

Fix an original R25 pool from a core induced support U, |U|=2m-1,
3<=m<=6, root v, and deletion matching D of size m-1. Its actual even
cover is a C4 and an even circle of length e. Let k be the number of
core vertices of the C4. Invert one ACTUAL adjacent block p, containing
h core vertices. The remaining two C4 vertices contain j=k-h core
vertices; the inverse Q is the triangle formed by those two vertices
and v. A formal inverse is legal exactly when v sees both remaining
vertices. Its complete old matching is M=D union {p}, with

    |Q intersect core|=1+j, |V(M) intersect core|=2m-2+h.

The entire positional list is (the geometric classification itself has no e>=28 or e>=30 restriction):

| k | j in Q minus v | h in borrowed block | Status |
| --- | --- | --- | --- |
| 0 | 0 | 0 | Original R52 ordinary-C4 theorem requires e>=30 |
| 1 | 0 | 1 | Theorem 53.1 type A, complete domain e>=28 |
| 1 | 1 | 0 | Theorem 53.1 type B, original K gate and complete domain e>=28 |
| 2 | 0 | 2 | One-core Q, all-core matching; whole source-union repair still open |
| 2 | 1 | 1 | Two-core Q, mixed borrowed block; whole source-union repair still open |
| 2 | 2 | 0 | All-core Q: excluded below by ORIGINAL K |
| 3 | 1 | 2 | Two-core Q, all-core matching; whole source-union repair still open |
| 3 | 2 | 1 | All-core Q: excluded below by ORIGINAL K |
| 4 | 2 | 2 | All-core Q: excluded below by ORIGINAL K |

This table describes positional possibilities, not existence or
qualification of each listed cell. Opposite core positions of a C4,
missing closing edges of Q, and actual adjacent borrowed blocks must
still be respected. No fictitious short or long circle is substituted.

For every actual triangle Q and matching M define r as its number of
missing F cross pairs and J as its number of double-missing attachment
patterns, before the two output directions. Then

    A=2/3+e/[2(e-1)]>1,
    D_I=4(3m-r)+2J,
    ORIGINAL K=max(0,m-r/3)/A,
    COMPLETE W=D_I/(12A).

All satellite degrees and all their positive-part K terms are zero
on this same graph. These are complete K and W, not copied channels.
For each actual root z of Q and each pair {a,b} in M, the two literal
patterns use the two OTHER Q vertices. A pattern contributes two
directed outputs exactly when both required F cross edges exist.
This exhausts all legal I outputs; all pool losses must subsequently
be combined once per actual directed source.

### 11.2 Exact core-triangle lemma

The seven triangles of the fixed core are

    068, 06(10), 0(10)x, 457, 479, 568, 578.

This list follows directly from the specified adjacency lists. An
explicit twelve-vertex adjacency/triangle table is produced by
check_fixed_core_triangles.py; it never varies graph order or e.
Every core triangle Q has at most seven F incidences from Q to the
rest of the core. The two lower-degree triangles, 0(10)x and 479,
have respectively six and five such incidences. For the other five,
the seven incidences meet FIVE distinct external vertices:

| Q | External vertex union |
| --- | --- |
| 068 | {1,5,7,10,x} |
| 06(10) | {1,5,8,9,x} |
| 457 | {3,6,8,9,x} |
| 568 | {0,4,7,10,x} |
| 578 | {0,4,6,9,x} |

Thus ANY four core vertices disjoint from Q meet at most six of
these incidences: when there are seven, at least one of their five
distinct endpoints is omitted. This is a direct finite-core incidence
argument, independent of any long-circle order or length.

### 11.3 Unbounded original-K exclusion

Suppose a legal short pool inverse has all three Q vertices in the
core. Write b=2m-2+h for the number of core matching endpoints.
Every ordinary matching endpoint is F-adjacent to Q, so

    r=3b-e_F(Q, core matching endpoints).

If m=3 and b=4, the four-vertex incidence lemma gives r>=6. Hence
K<=1/A<1. If m=3 and b>=5, the total-incidence bound gives r>=8,
and K<=1/(3A)<1. If m>=4, b>=2m-2 and

    r>=3(2m-2)-7=6m-13,
    m-r/3<=13/3-m<=1/3,
    K<=1/(3A)<1.

Thus EVERY all-core triangle pool inverse is rejected by the
ORIGINAL gate, for every actual even e. In particular a wholly-core
actual C4 has no originally qualified SHORT pool inverse. This says
nothing about its long-channel occupation and does not close its
whole profile. Legal all-core short receiver inverses outside pools
are not discarded on this pool-specific reasoning.

### 11.4 Remaining mixed positions and limits

All originally qualified short pool inverses therefore have at least
one ordinary Q vertex. The one-core-C4 domain has only the two types
treated in Theorem 53.1 above. The genuine next cases have
(k,j,h)=(2,0,2),(2,1,1),(3,1,2), if legal and originally qualified.
Their distinct supports can share an actual old row or receiving
column; the positional table does not supply private capacities.

For j=0, writing xi for the number of borrowed core endpoints adjacent
to v gives exact values

    r=2m-4+h-xi, J=0,
    D_I=4(m+4-h+xi),
    K=W=(m+4-h+xi)/(3A).

For j=1, the general two-core/one-ordinary formula in section 2 above remains valid, but its matching degrees and cross
pattern count must be computed on the ACTUAL mixed or core borrowed
pair. The one-core type-B receiver baseline and its four-exit policy
cannot be imported without this new calculation.

Exploration note: when Q has one core vertex and the entire matching
is core, several borrowed pairs can reconstruct different induced
supports at the same root. An endpoint repair chosen separately for
each support would split one source's loss into different policies
and can silently duplicate receiving reserves. No such choice is
asserted as a completed proof here. The original R36 residual network
is reserved for an actual COMPLETE direct-column failure; none has
been proved by this note.

## 12. FIRST remaining obligation

The one-core C4 class with e>=28 and genuine short loss is now closed by
Theorem 53.1. The next joint short-loss class is a C4 with TWO or THREE
core vertices, one arbitrary long even circle, and actual originally
qualified short pool loss. Several borrowed core blocks or core roots
may identify different pool supports of the SAME actual old direction.
Combine all its losses once, enumerate every real arriving competitor,
and keep every unchanged short/long W on its original physical column.

The two-core short inverse formulas remain available, but the one-core
B receiver baseline and exit choice cannot be transferred to a mixed
borrowed block or all-core matching without a new actual calculation.
One shared S0+SK+SW budget must pay all types together. Theorem 53.2 concerns pool qualification, not arbitrary short receiver
qualification or a complete long-only profile certificate. The actual
remaining positional cells are (k,j,h)=(2,0,2),(2,1,1),(3,1,2), subject
to their own actual legality and original qualification.

Only after a genuine COMPLETE direct-column deficit should an original
R36 legal relay be constructed, with explicit arc qualification, capacity
and conservation. No such deficit, necessary relay or deficient full-I
cut is proved here. Shorter e and other multiple-short profiles outside
prior certified domains remain open. The arbitrary-n conjecture is OPEN.

## 13. Preserved routes, execution limits and unused backup

The shorter endpoint-pair repair of the already closed ordinary-C4 R52
case is not copied to the new B geometry: B has J>0 in the literal
witness, so complete W>K and the four actual inverse block classes have
different normalized weights. The proof therefore uses all eight short
directions and their single shared normalization saving. At e=28 the
long repair factor alpha=7/6 also prevents asserting the stronger
per-long-edge beta comparison from the available bound; the proved
complete-column inequality is the actual certificate. This observation
is not an executed local deficit or a full-I cut obstruction.

For remaining (2,0,2), an exploratory count splits the all-core matching
pairs according to whether the sole core Q root sees zero, one or two
endpoints. Different removable pairs can leave different induced support
paths for the SAME actual source. Choosing a separate endpoint repair
for each such support has not yielded a common actual receiver ledger;
that proposal is not accepted as a new policy. The analogous mixed-pair
(2,1,1) and all-core-pair (3,1,2) cases still need their own complete
old baseline and joint arrival accounting. No failure of all possible
legal direct policies, and no need for a relay, follows from this gap.

The optional ordinary-C4 plus three long circles of lengths at least 80
suggested for this round was not used or certified. Its proposed
short/long numerical bounds remain candidates; the completed main
one-core-C4 theorem already provides a core-intersecting unbounded
positive-short-loss domain. No finite length sweep was enlarged.

The issue checker attempt 001 failed because it looked for a literal
lake-build shell command instead of the existing lean-action build
arguments. Its exact input, traceback and corrected parser attempt 002
are preserved separately. This was an evidence-parser failure, not a
mathematical counterexample. Any later formal implementation failures
will likewise remain in their actual execution records.

## 14. Exact local Lean contracts and independent actual execution

The approved public specification is
[audit/narayanan01/round53/PUBLIC_SPEC.md](../audit/narayanan01/round53/PUBLIC_SPEC.md),
SHA256 7bdbb7b6457d5943c68984f9e855c16f2b53b36c2606e0e19ba08c8ec58a205d.
The independent verifier froze nine definitions, nine rfl checks and five
COMPLETE typed theorem wrappers before the production module existed.
The frozen manifest explicitly names all 37 axiom closures and every
required definition-body/type print. Its freeze receipt SHA256 is
31c8991f3a1eba6033f27bbc093e59541e5adf20464c697af1c2b0c3f4ca0d43.

The new [Narayanan53CoreC4.lean](../Narayanan53CoreC4.lean), SHA256
03c60aba943dd8363663c4d1bef77eb97d3403c439e801127b83d650e93dfd18,
implements the exact nine public definition bodies and five full theorem
signatures. The implementation agent received only the approved public
specification, unchanged R50/R51/R52 sources and pinned dependencies; it
was not shown the future verifier package or mathematical review records.

| Exact public theorem | Verified conclusion and preserved inputs |
| --- | --- |
| typeB_original_gate_nat | Literal original positive-part K admission iff the discrete Nat threshold d>=m-2, for every real x>=28 and Nat m>=3 |
| typeB_complete_column | Four disjoint two-slot groups yield the exact complete short baseline and raw mass; the same increment fits their ONE normalization saving with margin 19/1008, including every unchanged complement direction |
| one_core_long_original_gate | The literal original gate with 0<=r<=30, ell>=x-1 and m>=3 is at least 18(x-11)/(7x-4) |
| one_core_parameter_certificate | Exact Phi and margin identities, all needed positivity, and the uniform complete-column bound <=77/85<1 for EVERY real x>=28 |
| one_core_complete_column | Two distinct four-slot short groups and arbitrary heterogeneous long W derive the full short/long baselines, total increment, single raw budget and complete repaired load <=77/85 |

The Type A shared missing-slot statement is the unchanged R52 theorem,
not a duplicate new R53 theorem. Neither full finite-column contract
assumes its desired normalized short baseline or final column bound.
Original K, complete W, full Q, actual complements and increment supports
remain distinct in the public types.

The implementer's complete attempt 007 exited zero. Attempts 005 and 006
failed at local algebraic tactic normalization; their exact sources,
commands and diagnostics are retained. Attempt 004 was only the scalar
stage and is not claimed as a complete five-contract compilation.

A SEPARATE verifier then actually compiled all six sources fresh, in
order: R50, R51, R52, R53, independent definitions, and the ORIGINAL
frozen full wrappers. All six exited zero on the exact Lean 4.36.0
compiler, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9. No adapter
or contract change was made. The original 37-closure checker also
exited zero; only propext, Classical.choice and Quot.sound occur.
All required actual bodies and types were printed. Four unused public
binder warnings remain in R53; there are no compiler errors and every
stderr file is empty. The source contains no sorry/admit/new axiom,
native_decide, custom elaborator or kernel-check bypass.

The [actual independent receipt](../audit/narayanan01/round53/formal_contract/verification_runs/attempt01/receipt.json)
has SHA256 dae9d3f53b783065fb317202b7fee37d2934ea835661c0d040567f7c44139b18.
The actual frozen-contract stdout has SHA256
cd6566df80ef3da71d2efcc57ef6795c5823e4bc8c903777effb92214470e34c.
The execution used a newly created empty project-object directory,
excluded inherited project objects, checked all nine external dependency
revisions against the pinned manifest, and verified every frozen/source
hash before and after. Six new objects were actually produced.

The receipt's local checkout base c46bdddfd922fe3d41bb88e7efead29a0cce4806
DID NOT contain the then-uncommitted R53 implementation. This is an exact
source-byte local verification, not a remote R53 run on that checkpoint.
The complete continuation's own remote SHA, CI run/job/artifact and source
readback must be reported separately in HANDOFF and the evidence index.

## 15. Evidence levels, publication sequence and remaining boundary

The complete mathematical text THROUGH section 13 was independently
approved at SHA256
2588477fc6c326c54b56e3afce2ab5cf46853a1efc20c7fb3b2fe0a227780c78;
that exact prefix remains preserved as
[the reviewed snapshot](../audit/narayanan01/round53/issue_review/draft_review/integration_review/manuscript_final_reviewed.md).
Sections 14--15 append actual execution and attribution, without changing
those mathematical bytes. The independent integrated review and original
proof/specification seals are retained separately from the implementation
and fresh-verifier records.

The first strict result was published and doubly read back at
c46bdddfd922fe3d41bb88e7efead29a0cce4806 before formal implementation.
All NINE inherited exact-checkpoint push workflows succeeded. Those old
runs are not R53 contract evidence. The complete continuation adds a
research-branch-only R53 workflow running the fresh six-source driver,
original frozen gate, unchanged named controls and notation check.
Successful new CI is claimed only after its own actual remote response,
job and artifact are inspected. See the live
[HANDOFF](../HANDOFF.md) and [evidence index](../audit/narayanan01/round53/README.md)
for that later publication attribution.

The three portable scientific controls were actually replayed by the
integrator and independently by the mathematical reviewer, with identical
stdout and full saved ledger bytes. These are one named e=28 family with
different receiver choices and the fixed twelve-core incidence check;
no growing graph-order or length sweep was used. The final independent
GitHub refresh again found #20--27 bodies/addenda/comments unchanged,
no new issue, and unchanged main/CRIM/Draft PR #5. The only historical
source fix is the independently accepted R26 supporting sentence.

**Formal boundary:** graph legality, triangle r/J/W identities as graph
counts, actual pool reconstruction and selector, original-root geometry,
complete inverse/receiver identity, source-union compatibility and the
fixed-core incidence lemma are analytic. The new Lean statements certify
finite-weight and real-parameter implications under their exact stated
hypotheses. They do not encode or prove the graph-level Theorems 53.1/53.2
or Narayanan01.Conjecture. The arbitrary-n main conjecture remains OPEN.
The precise first unclosed short-loss cells are stated in section 12;
no necessary R36 relay or deficient unrestricted I cut has been shown.
