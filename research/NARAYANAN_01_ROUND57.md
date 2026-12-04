# Narayanan round 57: ordinary C4 plus one even circle, extended to e >= 26

Date: 2026-12-05 (UTC+8). Research branch only.

Fixed target: arbitrary n>=1, simple undirected G, symmetric 0/1,
per(I+Adj(G)) >= H(G), where H counts directed Hamilton vertex
permutations, reversals separately, with no closing edge; F=complement.
**The arbitrary-graph conjecture remains OPEN.**

## 1. Result and exact source domain

**Theorem 57.1 (ordinary C4 and one actual even circle).** On the exact
R50+x graph and unchanged R50/R51 root allocation, the R52.2 source
union can be extended from every even e>=30 to every even e>=26 for
the actual profile consisting of one wholly ordinary induced C4 and
one other actual even circle of length e. All original R21 directions
passing the original K>=1 gate remain included with their complete W.
All actual supports, matchings, tours, partitions and directions are
retained. The extension is an auxiliary source-union theorem, not the
arbitrary-graph Narayanan theorem.

The new input is ONLY the R55 shared allocation identity
sum_v h_D(v)<=1 for each complete deletion matching D, replacing the
coarse |P_s|<=32m count in R52 (52.23). No original gate, graph edge,
selector, root allocation, target definition or complete normalization
is changed.

## 2. Exact R52 data retained

Put
    A = 2/3 + e/[2(e-1)] = (7e-4)/[6(e-1)],
    beta_4 = 1/(12A),
    beta_e = 1/[4(e-1)A].

For an affected long old row s, its main odd Q has length e-1 and
matching M of size m in {3,4,5,6}. At an active pool its deletion
matching has at least four core vertices, so Q contains at most eight
core vertices. Let g_s be the number of Q vertices whose two cyclic
neighbors are ordinary. The exact cyclic-neighborhood count from R52
gives
    g_s >= e-25.                                      (57.1)
For e>=26 this is positive.

At an ordinary singleton receiving column, all eight actual short
inverse directions reconstruct an all-ordinary triangle. Their exact
values, including the four zero satellite channels, are
    r=0, J=0, D_I=12m,
    ORIGINAL K=COMPLETE W=m/A>1,
    edge weight = 1/(12m),
    C_p = 8/(12m) = 2/(3m) <= 2/9.                    (57.2)
No pool-only exclusion is used in this receiving column.

For each of the 2e actual long inverse directions, both directions
of every adjacent block are legal. The twelve-core cross count gives
r<=36, hence
    ORIGINAL K >= kappa(e)
      = [3-36/(e-1)]/A
      = (18e-234)/(7e-4).                              (57.3)
For e>=26,
    kappa(e)-1 = (11e-230)/(7e-4) > 0.
Thus every one of these actual long directions passes the original
K gate. Its complete W is at least K. The complete old long baseline
therefore satisfies
    L_p <= [2e beta_e]/kappa(e)
         = e/[6(e-13)].                                (57.4)
All qualified directions, including unchanged directions, remain
in the same physical column with their own complete W.

## 3. Replace the coarse long-row loss count by the R55 shared allocation

Fix one actual long old row s, its complete matching M, and an
actual borrowed pair p in M. Write D=M minus {p}. The exact R55
allocation is indexed by the complete deletion matching D and obeys
    sum_v h_D(v) <= 1.                                 (57.5)
For each root v and this fixed borrowed pair p, there are at most
four actual outcomes: two attachment patterns and two directed
outputs. The source/target reconstruction uses the actual root,
all matching endpoints, retained cycles and direction. Hence a
physical pool/output identity is counted once; alternate support names
do not create duplicate pool edges. For every actual pool t reached
from (D,v), its actual withdrawal fraction satisfies
    0 <= rho_t <= h_D(v).                               (57.6)

Let P_s be the set of all actual active pools reached by this old row.
Partition P_s by its actual borrowed pair p and root v. For fixed p,
(57.5), (57.6), and the four-outcome cap give
    sum_(v,t in B(D,v)) rho_t <= 4 sum_v h_D(v) <= 4.
There are m actual borrowed pairs. Since every pool edge of this old
row has the same actual normalized weight beta_Q/W_s, its ONE combined
loss is bounded by
    ell_s = sum_(t in P_s) rho_t beta_Q/W_s
          <= 4m beta_Q/W_s.                             (57.7)
This is the R55 shared-pair/root argument, applied to the exact R52
old row. It replaces, rather than supplements, the previous
|P_s|<=32m estimate. No per-pool or per-root loss is charged twice.

## 4. Actual ordinary exits and per-edge restoration

Use exactly the R52 ordinary-root exit set. For every one of the g_s
ordinary vertices whose two cyclic Q-neighbors are ordinary, borrow
each of the m actual matching pairs, use both attachment patterns and
both output directions. This gives exactly 4m g_s distinct legal exits.
The ordinary root sees all remaining matching endpoints, so its
reconstructed support cannot be an induced R25 odd support. Thus every
exit is outside every original R25 pool, not merely outside the pool
that caused a particular withdrawal. The actual old source row,
matching, root, patterns and directions determine the exits uniquely.

Distribute the ONE loss ell_s uniformly over these exits. By (57.7),
    ell_s/(4m g_s) <= beta_Q/(g_s W_s)
                    <= beta_Q/[(e-25)W_s].             (57.8)
The old edge is beta_Q/W_s. Therefore every arriving long edge is
bounded by its old value times
    1 + alpha(e),  alpha(e)=1/(e-25).                   (57.9)
Zero-loss rows remain unchanged. Every changed row is restored by
exactly its one total loss, so row conservation is exact.

The exits are ordinary-root columns. The short repair of R52 section
11 arrives only at core-singleton columns. Hence these two repairs
remain physically disjoint. At core-singleton columns the original
R52 single-short missing-slot proof remains unchanged:
there is one actual wholly-core removed block, at most two arriving
directions, and one shared four-slot reserve. No extra reserve is
created by the new long-row argument.

## 5. Complete ordinary receiving-column ledger

At one physical ordinary-root column, retain the entire unchanged
short baseline C_p and the entire qualified long baseline L_p.
The long restoration is bounded using (57.8) over the same 2e actual
long slots, so
    H_p + Delta_p
      <= C_p + (1+alpha(e)) L_p
      <= 2/9 + (1+1/(e-25))*e/[6(e-13)]
      = 2/9 + e(e-24)/[6(e-25)(e-13)]
      =: B(e).                                          (57.10)

The exact margin is
    1-B(e)
      = (11e^2-460e+4550)/[18(e-25)(e-13)]
      = [(e-26)(11e-174)+26]/[18(e-25)(e-13)] > 0
                                                        (57.11)
for every real e>=26. The denominator is positive, and both terms
in the final numerator are nonnegative with the constant term 26
strictly positive. This is an analytic all-real-parameter proof,
not a finite even-e sweep.

Exact endpoints:
    B(26)=8/9,       1-B(26)=1/9,
    B(28)=86/135,    1-B(28)=49/135.                   (57.12)

In particular the ordinary {4,28} boundary profile closes, and the
same argument also proves every even e>=30 already covered by R52.2.

## 6. Genuine positive-loss witness at e=26 and e=28

The R52 section 13 literal family extends unchanged to every even
e>=26. Let q=e-3 and use the ordinary clique
O={o_0,...,o_(e-4)}, the selected support
T=(0,8,7,9,10), the four original single-bridge C5 satellites, and
the actual residual cover
    C4=(o_0,o_1,o_2,o_3),
    S_e=(1,o_4,2,o_5,3,o_6,4,o_7,5,o_8,6,o_9,x,
         o_10,...,o_(e-4)).
The seven core vertices in S_e are 1,2,3,4,5,6,x; its other e-7
vertices are ordinary. Together with the C4 this uses every ordinary
vertex exactly once. Since e is even, q=e-3 is odd. At e=26 the
ordinary clique has 23 vertices and S_e has 19 ordinary vertices,
so the construction is literal already at the lower endpoint.
The total order is n=e+29.

At the T10 pool the complete deletion matching is {08,79}. Invert
the actual ordinary block {o_0,o_1}. The old main triangle and matching
are
    Q=(10,o_2,o_3),  M={08,79,{o_0,o_1}}.
The exact original row values are
    D_I=28,
    ORIGINAL K=COMPLETE W=14(e-1)/(7e-4)>1,
    f=1/28.
The four actual T10 pools each have h=1. The two reverse old Q
directions contribute H>=1/14 at each such pool, so rho=1 there.
This one old row has the genuine combined loss
    ell_s=4*(1/28)=1/7>0.
The canonical noncollision-pair repair and four actual legal exits
are exactly those in R52 section 11. Thus the improved budget is
being used on real positive loss at e=26 and e=28, not merely on a
formal worst-case estimate.

## 7. Compatibility with R53/R54 and earlier source domains

The new sources have an actual C4 with zero core vertices. They are
disjoint by the actual C4 core-intersection invariant from the R53
one-core C4 domain and the R54 two-/three-core C4 domains. The
remaining actual even circle has length e>=26; no circle is renamed
by length alone. The source profile {4,e} remains disjoint from the
R52 five-circle profile and from the all-long source domains. An I
operation preserves the complete actual matching size and produced
even-length multiset, so the existing source-union compatibility
argument of R52 section 13 is unchanged. Every unchanged original
R21 source remains in the complete table with its original K gate
and complete W.

No core-intersecting short profile is admitted by this theorem; those
remain covered only by their own R53/R54 results. No receiving inverse
is discarded using a pool-only exclusion. No R36 relay, deficient
full-I cut, or private column reserve is invoked.

## 8. Formal and evidence boundary

Narayanan57OrdinaryC4.lean formalizes:
- the exact scalar complete-column bound and its positive margin for
  every real e>=26;
- the exact e=26 and e=28 values;
- the short baseline 2/(3m)<=2/9 for m>=3;
- the abstract shared-pair/root loss lemma under explicit hypotheses
  (pair/root partition, disjoint actual outputs, at most four outcomes,
  sum_v h_D(v)<=1, and rho<=h_D(v)).

It does NOT formalize the graph embedding, R50/R51 root allocations,
the R55 allocation identity on the actual graph, the selector,
actual source/target uniqueness, graph-derived g_s>=e-25, actual
inverse legality, or R53/R54 source-union compatibility. Those remain
analytic and are stated explicitly above. A successful Lean compile
certifies only the exact local contract, not the graph-level theorem
or arbitrary-n conjecture.

The lower next length e=24 is not covered: (57.1) only gives
g_s>=-1, so the ordinary-exit argument supplies no positive uniform
exit count. This is not a counterexample and does not prove an
overload. The next task is an actual e=24 row with g_s=0, or a
verified reusable safe-root / original R36 legal common relay.
The main conjecture remains OPEN.


## 9. Actual e=24 zero-exit witness

The next boundary has now been made concrete. On the same R50+x graph,
there is an actual qualified old row with long Q of length 23, eight
core vertices and fifteen ordinary vertices, whose ordinary runs are
2,2,2,2,2,2,2,1. Thus g_s=0. It has a real T10 pool withdrawal with
h=1 and positive old occupation; its original long K is at least
kappa(24)=99/82>1. The explicit Q, matching, C4, satellite cover,
selector and pool are recorded in
[audit/narayanan01/round57/E24_G0_WITNESS.md](../audit/narayanan01/round57/E24_G0_WITNESS.md).

The witness also has a row-specific safe-root repair: at z=o_0, borrow
the same ordinary pair ab. Both patterns and both directions are legal
because every required cross edge from 10/o_1 to a/b is present in F.
The four exits are outside every R25 pool because z is ordinary.
Deleting either core pair 08 or 79 leaves ab in the matching, so only
p=ab can have pool withdrawals. The R55 shared bound then gives
ell_s<=4 beta_Q/W_s, exactly restored over those four exits at no more
than the old edge weight per exit.

This repairs the displayed g=0 row, but not yet the whole e=24 profile:
a simultaneous receiving-column budget for all rows is still missing.
Other rows may have all-core matchings or multiple deletion channels
whose safe exits collide. No complete-column deficit or deficient R36
cut has been proved. The e=24 whole-profile theorem remains OPEN.
