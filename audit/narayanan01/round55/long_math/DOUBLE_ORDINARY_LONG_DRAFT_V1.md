# R55 drafter V1: the long channel with two actual ordinary C4s

Status: analytic draft for independent review. This file does not certify
itself as independently reviewed, does not claim a Lean execution, and
does not prove the arbitrary-graph Narayanan conjecture.

Base tree: actual research commit
`805145cf9ff3cce775c50da097c60a4ea063ccda`.
Graph: EXACT R50+x, with the original R50/R51 support selector and root
allocations. F is the complement of the input graph. All actual directed
cycles and both reverse old directions are retained as distinct objects.

## 1. Scope and existing structural facts

Adjoin every actual original R25 source whose residual even cover consists
of TWO different directed C4s, each wholly ordinary, and one actual
directed even circle of length e >= 28. Include all eligible core support
choices, actual partitions, tours, retained satellite directions and both
directions of the selected induced core support. There is no assumption
that the two actual C4s have names or artificial labels in the source.

Use the complete original normalized R21 table: a row is admitted exactly
when its ORIGINAL K_s >= 1; W_s is its COMPLETE actual row weight, and
f_st = beta_st / W_s. Satellite channels have zero actual degree and zero
original K contribution, as on the exact graph in R51 section 9. Hence
the relevant row has one operative main-block odd circle Q. The selected
R25 support is one induced core odd cycle; at its pool the deletion
matching has m-1 >= 2 pairs, all core. No ordinary vertex or satellite
vertex can be a selected pool root.

Every actual pool uses its own complete old H_t and aggregate prescribed
new demand h_t. Set

    rho_t = max(0,H_t+h_t-1)/H_t when H_t>0, otherwise 0.

Then 0 <= rho_t <= h_t <= 1. All pool edges of one affected old row
operate the same actual Q, have the same beta, and produce the same
actual even length multiset. The complete loss is the sum over the SET
of its actual active pool targets, once.

The R54 exact-core allocation lemma, section 10.3 Core fact II, says

    sum_(core v) h_D(v) <= 1                            (L55.1)

for EVERY complete deletion matching D. Here h_D(v) is the prescribed
aggregate demand for the uniquely reconstructed support D+v, and is zero
if it does not reconstruct an admissible selected support or if that root
has zero allocation. This statement includes all eleven exact core
supports and all 38 positive root entries. The only repeated positive D
is {5x,9(10)}, with roots 4 and 7 having weights 2/5 each. The other
nonzero D have one positive root of aggregate weight at most one.

The value h_D(v) depends on D and v; it does NOT depend on the retained
directed even circles. This is where the original allocations, rather
than arbitrary replacements satisfying only h_t <= 1, are essential.

## 2. New complete-loss bound from the shared allocation

Fix one affected actual long old direction s, with |Q|=e-1 and actual
matching M of m pairs. Put c_s=beta_Q/W_s. Let P_s be its set of all
active pools in the new domain and

    ell_s = sum_(t in P_s) rho_t c_s.

For one borrowed pair p in M, set D=M\{p}. Every pool edge obtained by
borrowing p has singleton v in Q, with aggregate demand h_D(v). For each
fixed v,p there are at most TWO cross patterns and TWO resulting cycle
directions, hence at most FOUR actual target edges. Some may be illegal,
inactive, or identical descriptions; counting their actual union can
only reduce the bound. Thus

    sum_(t in P_s borrowing p) rho_t c_s
       <= 4 c_s sum_(v in Q) h_D(v)
       <= 4 c_s.

Sum over the actual m pairs, without making new copies for overlapping
support names or roots:

    0 <= ell_s <= 4m c_s.                              (L55.2)

This is the strict improvement over the earlier coarse 32m c_s bound.
Different actual produced long tours can have different H and rho; the
inequality uses rho_t <= h_D(v) individually and does not equate them.
Both reverse old Q directions are separate rows and each obeys (L55.2).

## 3. Legal exits and row conservation

An affected row's M contains at least four core vertices, since one of
its pool targets contains the complete core deletion matching. Q
therefore contains at most eight core vertices. Let G_s be the actual
ordinary Q vertices whose two CYCLIC Q neighbors are also ordinary.
The union of each core position and its two adjacent positions has size
at most 3*8, so

    g_s = |G_s| >= e-1-24 = e-25 > 0.                  (L55.3)

At every v in G_s borrow every p in M, use both attachment patterns,
and retain both output directions. The ordinary Q neighbors see every
matching endpoint in the main block, so all these operations are legal.
Their actual targets are distinct by singleton, remaining matching,
endpoint attachment and directed-cycle orientation. The exit set A_s
has size 4m g_s. An ordinary singleton sees all 2m-2 >= 4 remaining
matching endpoints, so it cannot be a root of an induced chordless
R25 support. Thus no exit is any original R25 pool.

Distribute the ONE complete ell_s uniformly over A_s. The old row stays
nonnegative and of mass one: subtract rho_t f_st at each active pool,
then add ell_s/(4m g_s) at each exit. The two sets are disjoint. In
particular the added mass at each actual selected edge obeys

    ell_s/(4m g_s) <= c_s/g_s
                  <= c_s/(e-25).                     (L55.4)

All unselected old edges retain their complete original normalized
weights. No separate per-pool restoration is introduced.

## 4. Every old inverse at one physical long receiving column

Fix one physical receiving column t. Its singleton is ordinary; it
retains the two original different ordinary C4s, with their actual
supports and directions, and has one actual long circle of length e.
Every contributing long row preserves those two short objects.

The exact total normalization and raw weights are

    A = 4/3 + e/[2(e-1)] = (11e-8)/[6(e-1)],
    w4 = 1/(12A), we = 1/[4(e-1)A],
    16w4 + 2e we = 1.                                 (L55.5)

The two actual short inverse channels each have eight formal directions.
All sixteen are legal because the singleton and every vertex of either
short C4 are ordinary. Every reconstructed short Q is an all-ordinary
triangle, so all Q-to-M cross pairs are F edges. Including the four
zero satellite channels, each such inverse has EXACT

    r=0, J=0, degree=12m, ORIGINAL K=COMPLETE W=m/A,
    w4/W=1/(12m).

For e>=28 one has A<2 and m>=3; hence all sixteen pass the original gate.
They have no core root in Q, so no such old short direction can reach
any R25 pool. They receive zero restoration and keep their exact weights.
Their COMPLETE combined baseline is

    C_t = 2 * 8/(12m) = 4/(3m) <= 4/9.                (L55.6)

The factor two is the two different physical circles, not a duplicate
account for an old source. Omitting either eight-direction channel
would give the wrong baseline.

For EVERY actual long inverse of t, changed or unchanged, all matching
vertices are in the main block. Its Q and M have disjoint core parts
of total size at most twelve. All cross pairs involving an ordinary
vertex are F edges. Hence r_Q <= 36. The original K and complete W obey

    W_s >= K_s >= [3-36/(e-1)]/A
                   = kappa(e) = 18(e-13)/(11e-8)>0.    (L55.7)

This inequality is used ONLY for original-qualified actual inverse
directions. In particular kappa(28)=9/10<1: it does NOT assert that every
formal long inverse passes its original gate. Rejected directions remain
rejected, and their raw weights stay in SK_long below. One may also use
W_s >= max(1,kappa(e)); the weaker (L55.7) is sufficient uniformly.

Let L_t sum ALL original-qualified normalized long inverse entries at t,
including those that lose no mass to any selected pool. The ordinary
singleton makes every formal adjacent-block inverse legal. The raw sum
is 2e we, so (L55.7), with zero contribution for rejected slots, gives

    L_t <= 2e we/kappa(e) = e/[6(e-13)].               (L55.8)

For each contributing actual long inverse, (L55.4) bounds its increment
by its own normalized old edge divided by e-25. Give every other long
inverse increment zero and sum across the COMPLETE actual inverse set:

    Delta_long(t) <= L_t/(e-25).                      (L55.9)

Different inverse matchings, roots and tours do not share an assumed
value of W. The estimate remains termwise against each actual beta/W.

## 5. ONE complete column budget, including both short channels

Equations (L55.6)--(L55.9) imply the complete final receiving load

    H_t + Delta_long(t)
      <= 4/9 + e(e-24)/[6(e-25)(e-13)] = B_55(e).

Its strict margin is the exact identity

    1-B_55(e)
      = (7e^2-308e+3250)/[18(e-25)(e-13)],
    7e^2-308e+3250 = (e-28)(7e-112)+114 > 0            (L55.10)

for EVERY real e>=28, therefore for every actual even e>=28. At e=28,
B_55(28)=116/135 and the displayed margin is 19/135. No finite range
check is being used to prove (L55.10).

Define, on this ONE column,

    B4,1 = B4,2 = 8w4, Be = 2e we,
    C_1 = C_2 = 2/(3m), H_t=C_1+C_2+L_t,
    SW4,j=B4,j-C_j,
    SK_e=sum_(rejected formal long slots) we,
    SW_e=sum_(qualified long slots) we*(1-1/W_s).

Every formal inverse is legal, hence S0=0. All short original gates
pass, hence SK4,1=SK4,2=0. The exact complete ledger is

    1-H_t = SK_e + SW4,1 + SW4,2 + SW_e.               (L55.11)

The bound (L55.10) pays ALL arriving increments from this SINGLE sum.
It does not give either short channel an entire column's spare mass.
SK_e is not discarded at e=28,30,32. For e>=34 the coarse lower bound
already gives kappa(e)>=1, so all actual long inverses are admitted and
SK_e=0 follows there; no such statement is needed below 34.

## 6. Compatibility and precise boundary

The short restoration constructed separately at core singletons uses
a C4 with two adjacent core vertices and a different retained ordinary
C4. Such a column cannot be one of the present ordinary-singleton
columns with two ordinary C4s. Conversely, these long operations retain
both ordinary short circles, so they cannot send an extra long repair
to those short-repair columns. ALL old traffic there or here is still
included in the complete original H.

At active pools the actual proportional withdrawal plus new allocation
is (1-rho_t)H_t+h_t=min(1,H_t+h_t)<=1. No restoration enters any pool.
Together with the independent short-channel proof, each old row has one
loss and one restoration, each new source direction has total one, and
each physical column is bounded once. Different earlier produced length
profiles are separate; existing empty profiles create no old losses.
The source-union certificate therefore preserves the earlier complete
R51--R54 domains and ALL original-qualified R21 rows.

This draft alone proves the long component and the shared-allocation
loss lemma. Full source-domain closure also requires the short proof
and its union check. Actual graph legality, original root allocations
and support classification are analytic dependencies; no formal Lean
encoding or independent verification is claimed in this draft.

## 7. Preserved earlier weaker bound

Before using (L55.1), the 32m c_s count gave alpha=8/(e-25), hence

    H_t+Delta_t <= 4/9 + e(e-17)/[6(e-25)(e-13)].

This is a valid weaker certificate for every e>=34, with positive
numerator 7e^2-329e+3250=(e-34)(7e-91)+156. Its failure to certify
smaller e was only failure of a sufficient bound, not an observed
overloaded physical column, a need for a relay, or a deficient full-I cut.
The shared-allocation lemma supplies the stronger uniform e>=28 result.
