# R55 drafter V1: all long channels for TWO actual C4s and e >= 28

Status: analytic DRAFTER proof, pending independent review. It does not
certify the short-channel component, claim a Lean run, or settle the
arbitrary-graph Narayanan conjecture.

Base: actual research commit `805145cf9ff3cce775c50da097c60a4ea063ccda`.
Graph: EXACT R50+x; fixed original R50/R51 selector and allocations.
Every original R21 source is admitted ONLY by its ORIGINAL K>=1 and
normalized by its COMPLETE W. Reverse directed cycles remain separate.

The earlier double-ordinary draft remains byte-for-byte unchanged:
`DOUBLE_ORDINARY_LONG_DRAFT_V1.md`, SHA256
`96a6aa2204afff0c265a331ac7a04d22e77e8d8d27aef5237be0dd16b3d7efd2`.
Its detailed loss/exit proof is retained; this note extends the actual
long receiving geometry to arbitrary two short C4s.

## 1. Domain, shared loss, and a single exit distribution

Adjoin all original R25 source directions with residual profile {4,4,e},
where e is even and e>=28. The two C4s are different physical directed
circles; they may have arbitrary core intersections, actual tours and
vertex partitions. Let k be the TOTAL number of core vertices in their
disjoint supports. All eligible selected induced supports and the four
satellite directions are included.

For one affected actual long old direction s, |Q|=e-1. Its actual
matching M has m pairs, with m>=3. At each included physical pool use
its complete H_t, prescribed aggregate h_t and

    rho_t=max(0,H_t+h_t-1)/H_t when H_t>0, otherwise 0.

All its pool losses are combined ONCE:

    c_s=beta_Q/W_s,
    ell_s=sum_(actual active pools t of s) rho_t c_s.

The EXACT original allocation has sum_v h_D(v)<=1 for every complete
deletion matching D, by R54 section 10.3 Core fact II. For each actual
borrowed pair p in M, D=M\{p} is fixed; each root v has at most four
actual I outputs borrowing p, and each has rho_t<=h_D(v). The allocation
does not depend on the retained actual directed even cycles. Summing
first over v and then over p gives the new shared bound

    ell_s <= 4m c_s.                                  (G55.1)

It applies even if different supports, roots or actual output tours give
different H and rho. No support-specific extra loss is added afterward.

The actual matching contains at least four core vertices from one pool's
deletion matching. The retained two C4s contain k further core vertices,
so Q has at most 8-k core positions. Let G_s be the ordinary Q vertices
whose TWO cyclic Q neighbors are ordinary. If b_s is the actual core
count of Q, then

    g_s=|G_s| >= e-1-3b_s,
    g_s>=e-25 (k=0), e-22 (k=1), e-19 (k>=2).          (G55.2)

All these lower bounds are positive at e>=28. For every v in G_s,
borrow every actual matching pair, with both attachment patterns and
both output directions. These are exactly 4m g_s distinct legal exits.
The ordinary root sees all 2m-2>=4 remaining matching endpoints, so no
exit is an original R25 pool. Distribute the ONE ell_s uniformly over
this actual exit set. Each row remains nonnegative and of mass one, and
each selected actual receiving edge gains at most

    (1/g_s) c_s <= alpha_k(e)c_s,
    alpha_0=1/(e-25), alpha_1=1/(e-22),
    alpha_ge2=1/(e-19).                               (G55.3)

This is one policy per actual row. The parameter k is an invariant of
its two actual retained C4s. It is never changed by a long I operation.

## 2. Complete original ledger at an ordinary-root receiving column

Fix one actual receiving column t. It has ordinary singleton, two
actual retained directed C4s of total core count k, one actual directed
e-circle, and a matching of m-1 pairs. Its complete normalization is

    A=(11e-8)/[6(e-1)], w4=1/(12A), we=1/[4(e-1)A],
    16w4+2e we=1.                                     (G55.4)

ALL formal adjacent-block inverse identities are legal: the singleton
is ordinary and is F-adjacent to every main-block path endpoint. There
are eight directions per physical C4 and 2e for the actual long circle.
Each inverse retains all four satellites. Their degree and original K
contributions are zero, so every displayed W is complete.

For each physical circle R, partition its formal inverse directions
into those rejected by their ORIGINAL K and those admitted. Write

    B_R=(number of formal directions) w_R,
    C_R=sum_(admitted actual inverse s) w_R/W_s,
    SK_R=sum_(rejected formal directions) w_R,
    SW_R=sum_(admitted actual inverse s) w_R(1-1/W_s).

Then S0=0 and the SINGLE exact column ledger is

    H=C_4,1+C_4,2+L,
    1-H=SK_4,1+SK_4,2+SK_e+SW_4,1+SW_4,2+SW_e.       (G55.5)

The actual inverse identity determines the relevant row, matching,
normalization and original gate. No replacement of those quantities
by a formal all-slots-admitted claim is allowed below.

Every arriving long increment is bounded termwise by its own original
normalized entry times alpha_k. Unchanged inverses get increment zero.
Thus, using the COMPLETE admitted long inverse set,

    Delta_long <= alpha_k L.                          (G55.6)

## 3. Total retained core count k=0

Both actual C4s are wholly ordinary. Each of their sixteen inverse
directions has an all-ordinary triangle Q, with complete exact

    r=J=0, degree=12m, K=W=m/A>1, f=1/(12m).

Therefore C_4,1+C_4,2=4/(3m)<=4/9. Both short channels remain in the
same physical column. They have no selected core pool root and no short
restoration arrives here under the proposed core-root short policies.

For every long inverse, missing Q-to-M incidences are exclusively between
disjoint core parts of total size at most twelve. Hence r<=36. For every
ORIGINAL-qualified inverse,

    W>=K>=[3-36/(e-1)]/A=18(e-13)/(11e-8)>0.

At e=28 this coarse lower bound is 9/10, NOT an admission guarantee.
Rejected long directions remain in SK_e. The inequality is nevertheless
valid for each admitted direction, and summing over all formal slots
as an upper bound gives L<=e/[6(e-13)]. Hence

    H+Delta_long <= 4/9+e(e-24)/[6(e-25)(e-13)].        (G55.7)

The remaining margin has numerator

    7e^2-308e+3250=(e-28)(7e-112)+114>0

over the positive denominator 18(e-25)(e-13). The complete bound is
uniformly <=116/135 because

    116/135 - RHS(G55.7)
      =(e-28)(67e-1300)/[270(e-25)(e-13)]>=0.

Both original short gates pass; SK_e is retained, and all increments
are paid from the ONE ledger (G55.5). No individual short circle is
given the whole unused column capacity.

## 4. Total retained core count k=1

Exactly one C4 is ordinary and the other has exactly one core vertex c.
Let r_c count absent F incidences from c to the current target matching
endpoints; 0<=r_c<=2m-2. The ordinary C4 contributes exactly 2/(3m).

In the one-core C4, removal of either mixed adjacent block gives an
all-ordinary triangle: four directions contribute 1/(3m). Removal of
either ordinary block gives a one-core triangle: four directions have

    d=3m-r_c>=m+2,
    ORIGINAL K=COMPLETE W=d/(3A), f=1/(4d).

Now 3A=11/2+3/[2(e-1)] is strictly between 5 and 6 for e>=28. Because
d is an integer, the original qualification is EXACTLY d>=6. Thus the
complete two-short baseline, with rejected directions kept rejected, is

    C_4,1+C_4,2 = 1/m + 1_(d>=6)/d
      <=1/m+1/max(6,m+2)<=1/2.                        (G55.8)

All ordinary-triangle directions pass. If d<6 the four one-core
directions contribute to SK, not to C. This rejection is material and
cannot be replaced by the old one-short-circle gate.

The remaining eleven core vertices split between Q and M in every long
inverse, hence r<=30. Its ORIGINAL K is at least

    kappa_1=18(e-11)/(11e-8)>1,
    kappa_1-1=(7e-190)/(11e-8)>0 for e>=28.

Therefore all actual long inverse directions pass the original gate and
L<=e/[6(e-11)]. Equations (G55.3), (G55.6), (G55.8) give

    H+Delta_long<=1/2+e(e-21)/[6(e-22)(e-11)].          (G55.9)

The positive margin numerator is

    2e^2-78e+726=(e-28)(2e-22)+110>0

over 6(e-22)(e-11). The bound is uniformly <=251/306, since

    251/306 - RHS(G55.9)
      =(e-28)(47e-847)/[306(e-22)(e-11)]>=0.

Here SK_e=0; SK may remain in the actual one-core short channel. Both
physical short baselines and all complete W stay in (G55.5).

## 5. Total retained core count k>=2

This case does NOT require either C4 to be ordinary. The k retained
core vertices leave at most ten core vertices split between Q and M of
every actual long inverse, so r<=25. All original long gates pass:

    W>=K>=kappa_2=6(3e-28)/(11e-8)>1.

The loss/exit bound is alpha_ge2=1/(e-19). The exact difference is

    kappa_2-(1+alpha_ge2)
      = [7e^2-304e+3048]/[(11e-8)(e-19)],
    7e^2-304e+3048=(e-28)(7e-108)+24>0.                (G55.10)

For EVERY original-qualified actual long inverse, its baseline plus its
entire arriving increment is therefore at most its original RAW weight
we. This holds termwise with its complete actual W, including inverses
with zero increment. All actual short inverse entries remain exactly at
their original normalized values and qualifications. They total at most
their TWO actual raw budgets 16w4. Thus the whole column is at most one.

More explicitly the complete strict upper bound is

    H+Delta_long <= 8(e-1)/(11e-8)
                     + e(e-18)/[2(e-19)(3e-28)].       (G55.11)

Its positive margin is

    e(7e^2-304e+3048)/[2(e-19)(3e-28)(11e-8)].

For a convenient uniform check, RHS(G55.11)<=449/450. Their difference is

    (e-28)(1542e^2-24265e-152)
      /[450(e-19)(3e-28)(11e-8)],

and the quadratic equals
(e-28)(1542e+18911)+529356>0 for e>=28. At e=28 the
strict margin is 1/450.

Here S0=SK_e=0. Equation (G55.10) ensures that the TOTAL arriving long
increment fits the actual single SW_e. The two actual short SK and SW
terms remain in the same full ledger; none is spent twice. No assertion
is made that every short inverse passes its original gate.

## 6. Source union and limits of this component

All newly proposed short repairs use a CORE singleton. Every long
repair above uses an ORDINARY singleton. Subject to the separate short
proof establishing that exhaustive classification, no short increment
arrives at these columns. Their two short channels nonetheless remain
fully present in H, with all original qualifications and complete W.

Different long source descriptions that arrive at one column use its
same actual k, m, e and three physical circles, so one of the preceding
three complete bounds covers ALL of them together. At most one policy
is assigned to each actual old row, and its original loss is summed over
all actual pools once. No R36 relay is required by these bounds.

Combining this component with a correct exhaustive short core-root
policy would close the complete actual {4,4,e>=28} source domain on the
exact graph, together with the prior source union and every original
K-qualified R21 row. This note does not substitute for that short proof
or an independent review of the combined theorem.

Finite controls, if later run, are diagnostic evidence only. The
inequalities here hold symbolically for the unbounded real parameter
range e>=28; the actual source theorem restricts e to even integers.
