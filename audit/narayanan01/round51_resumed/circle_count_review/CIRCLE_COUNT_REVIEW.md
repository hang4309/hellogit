# Independent R51 circle-count extension review

Date: 2026-12-04. Reviewer: independent `circle_count_review` agent.

## Verdict and exact scope

**PASS, with the original R21 admission gate kept literally.** On the exact
twelve-core R51 graph, the proposed high-circle-count argument and the
`m`-dependent ordinary-root repair give one simultaneous table for all
originally qualified R21 rows and every original R25 source satisfying at
least one of

1. `Phi(E)>m-(2m-4)/(B-1)`, where `B` is the largest residual circle
   length; in particular this includes every `t>=2m` profile without
   an additional circle-length condition;
2. every residual even circle has length at least `lambda_m`, where
   `(lambda_3,lambda_4,lambda_5,lambda_6)=(128,130,124,108)`;
3. `1 <= t <= 5` and every residual even circle has length at least 128,
   the previously proved R51 domain.

In particular, every original R25 source whose residual even circles all
have length at least 130 is covered, with no bound on their count.
Here the R25 source's selected induced core support has size `2m-1`, so
`m` is one of `3,4,5,6`, and `t` is the number of actual residual even
circles. The ordinary-root policy is applied only once to each affected
old row. The estimates below certify that one policy; they are not
additional repair traffic to superimpose.

No mathematical obstruction was found in the proposal. This review does
not claim coverage of all remaining short-circle, low-count sources, and
does not claim the arbitrary-order Narayanan conjecture. The four possible
values of `m` are upper-bound cases; this review does not assert that each
corresponding induced core support actually occurs.

## Sources read and conventions checked

The following repository definitions were read directly:

- `research/NARAYANAN_01_ROUND21.md`, sections 2--5: source definition,
  original positive-part `K`, per-edge raw I weight, and the inverse-column
  calculation over every actual even circle;
- `research/NARAYANAN_01_ROUND25.md`, sections 2--3: original induced,
  no-domino source domain, lexicographic selector, physical pool
  reconstruction, and matching-size relation;
- `research/NARAYANAN_01_ROUND22.md`, sections 2--4: the actual recorded
  triangle-splitting operation and its no-even-circle output spectrum;
- `research/NARAYANAN_01_ROUND51.md`, sections 1 and 8--13: exact graph,
  actual original-qualified normalized table, source geometry, and the
  previously proved large-circle repair.

The fixed graph has core `C={0,...,10,x}` of size twelve, with exactly the
R50 core edges and new core neighborhood `N_F(x) intersect C={0,5,10}`.
An ordinary clique `O`, of odd size `q>=1`, is joined to every core vertex.
Four induced C5 satellites each have one bridge to core vertex 0 and no
other cross edges. Core vertices precede satellite vertices in the fixed
selector order.

Write `p` for a physical positive column in this note, reserving `t` for
the circle count. At a column, `A=Phi(E_p)` and the original raw inverse
edge weight for an actual consumed circle `R` is

    w_R = 1/[4(|R|-1) A].

Original old rows are admitted only when their original complete
positive-part bound `K_s>=1`; their actual total raw row mass is `W_s`,
and their normalized edge is `f_sp=w_R/W_s`. Their complete column load
is `H_p`. In particular `W_s>=K_s>=1` for an admitted row. Qualification
from `W_s` alone is not substituted for the original gate.

## 1. Source and inverse geometry

A bridge lies on no cycle, so every satellite in a complete original R25
cover is its entire C5. An ordinary vertex is adjacent to all other
vertices in the main block and would give a chord in any induced cycle
of length at least four. Thus every main-block induced long odd support
is contained in the twelve-core set.

The number of main-block odd supports is `k-4`, positive and odd. At most
two vertex-disjoint supports of size at least five fit in twelve core
vertices, so there is exactly one. Hence `k=5`; its unique core support
`U` has size `5,7,9,11`, and is the support chosen by the original selector.
All residual even circles lie in the main block.

At any physical R25 pool, the singleton root together with all matching
endpoints reconstructs exactly `U`; its induced graph fixes the two old
orientations and the original selector. There is one physical group and
one aggregate new demand `h_p<=1`, regardless of possible names assigned
to it. The number of target matching pairs is `(abs(U)-1)/2=m-1`.

Every original I inverse into such a pool therefore has matching size
`m`, one operated main-block odd circle `Q`, and exactly the four retained
satellite odd circles. An inverse at an ordinary-root repair receiver has
the same form. All matching endpoints are in the main block. For any
satellite, at most one of its `10m` cross pairs is an F-edge, so

    r_sat >= 10m-1,
    m-r_sat/5 <= -m+1/5 < 0.

Its original K contribution is zero. Its actual I degree is zero as
well: a legal attachment would need two distinct satellite-to-matching
F-edges. Consequently, for every relevant inverse,

    K_s = (m-r_Q/|Q|)_+/A,

and the complete `W_s` is supplied only by the `Q` channel. This single
channel fact is essential to the high-count argument; it is established
by the exact graph geometry, not by discarding other terms.

## 2. A stronger computable condition for zero original load

For a fixed actual R25 pool let `v` be its singleton root, let `D` be
its complete deletion matching, and put `B=max_(R in E_p)|R|`. Every
inverse old `Q` contains `v`, and its old matching contains every pair
of `D`. The `2m-2` endpoints of `D` are exactly `U` minus `v`. Since
`F[U]` is the induced cycle, `v` is adjacent to exactly two of them.
Consequently every such inverse has

    r_Q >= 2m-4.

For an inverse reconstructed from `R`, write `ell=|R|-1`. Here
`3<=ell<=B-1`. The numerator is positive, because

    m-(2m-4)/ell >= m-(2m-4)/3 = (m+4)/3 > 0.

The function `m-(2m-4)/ell` increases with `ell`. Thus the complete
original gate is bounded above by

    K_s <= [m-(2m-4)/(B-1)] / Phi(E_p).

It follows that the strictly checkable condition

    Phi(E_p) > m-(2m-4)/(B-1)

excludes every originally qualified inverse and proves `H_p=0` exactly.
Equality is not included by this argument. This is a criterion for R25
pools; it does not assert zero old load at ordinary-root columns, whose
root is not the degree-two root of an induced deletion support.

The criterion depends only on `m` and the even-circle length multiset,
so it has the same shared-profile compatibility used in section 6 below.
Adding the new R25 rows at such pools requires no old withdrawal or
restoration. Existing legal but originally unqualified I inverses need
not be absent.

### 2.1 The high-count condition is an immediate special case

For any finite actual even circle `R`,

    |R|/[2(|R|-1)] = 1/2 + 1/[2(|R|-1)] > 1/2.

If a pool has `t>=2m` residual even circles, every possible original I
inverse has normalization

    A = Phi(E_p) > t/2 >= m.

Since `r_Q>=0`, its complete original qualification bound satisfies

    K_s = (m-r_Q/|Q|)_+/A <= m/A < 1.

No original-qualified inverse enters this physical pool, and therefore
`H_p=0` exactly. The strict inequality at the boundary `t=2m` follows
from the positive correction for every finite circle; it is not a
limiting or approximate statement.

The proposed R25 demand can be added directly because `h_p<=1`.
There is no withdrawal, no lost old mass, and no repair demand for this
layer. This proof places no new lower bound on circle lengths beyond the
original requirement that long even circles have length at least four.
Actual legal I inverses or even rows with `W_s>=1` may exist, but they are
not admitted unless `K_s>=1`; this is why the exact original gate must be
stated in the theorem.

### 2.2 An actual short-circle, low-count example

Take `q=9`, name the ordinary vertices `o0,...,o8`, and retain the
induced support `U=T=(0,8,7,9,10)` and the four satellite C5s. Choose
these four actual residual directed C4s:

    (1,o0,2,o1), (3,o2,4,o3), (5,o4,6,o5), (x,o6,o7,o8).

They cover every remaining core and ordinary vertex exactly once. Every
displayed edge exists by the ordinary clique and complete core join.
Thus this is an actual original R25 source on the exact graph, with
`m=3,t=4,B=4` and

    Phi(E)=8/3 > 3-2/3=7/3,
    K_s<=7/8<1

at every one of its pools. It lies outside the former large-circle and
high-count sufficient domains. This is an explicit cover, not an
enumeration or an assertion that every possible support size exists.

It also illustrates why legal inverses must not be confused with admitted
old inverses. At the root-10 pool, `D={08,79}`. Consuming the adjacent
block `(x,o6)` on the last C4 reconstructs the legal old triangle
`Q=(10,o7,o8)` and matching `M={08,79,{x,o6}}`. Exactly two of its
Q-to-matching cross pairs are missing, so `r_Q=2` and `K_s=7/8`.
For pair `08` the three root releases have `4,2,2` directed outputs,
and for pair `79` they again have `4,2,2`; for pair `{x,o6}` they have
`4,4,4`. Hence the complete main-channel degree is 28, its raw edge
weight is `1/32`, and `W_s=7/8` as well. The satellites supply zero.
This inverse exists legally but is rejected by the original gate.

## 3. Low count with long circles: refined affected-row estimate

Assume `1<=t<=2m-1` and every residual even circle has length at least
`lambda`. Let an originally qualified old row `s` reach at least one
selected pool with positive withdrawal. Its complete old matching
contains the pool's deletion matching, consisting of `2m-2` core
vertices. Thus its only active odd circle `Q` contains at most

    b_m = 12-(2m-2) = 14-2m

core vertices. This is a statement about one complete matching and
remains valid when the same old row reaches several selected pools.

Every selected pool root is a core vertex. At one root and one borrowed
pair, there are at most two attachment patterns and two output
directions. For `P_s` the set of all selected active physical pool edges
of this row, and `c_s=beta_Q/W_s`,

    |P_s| <= 4m b_m,
    ell_s = sum_(p in P_s) rho_p f_sp <= 4m b_m c_s.

Each physical edge is withdrawn once. The bound needs only
`0<=rho_p<=h_p<=1` and includes all supports and all root types.

Let `G_s` be the vertices of `Q` whose two cyclic neighbors are also
ordinary. A core position excludes itself and at most its two neighbors
from this set. Since `|Q|>=lambda-1`,

    g_s = |G_s| >= |Q|-3b_m >= lambda-43+6m.

At every such root, every matching pair, both attachment patterns, and
both output directions are legal and give `4m g_s` distinct actual
targets. Distinct roots have distinct singleton paths; distinct borrowed
pairs have distinct complete remaining matchings; distinct attachments
and directions have distinct directed new circles. Put all these
outputs in `A_s` and restore `ell_s/|A_s|` on each one. The termwise bound
is

    ell_s/|A_s| <= a_m(lambda) c_s,
    a_m(lambda) = (14-2m)/(lambda-43+6m).

An ordinary output root sees every one of the `2m-2>=4` remaining
matching endpoints. Its reconstructed support therefore cannot be an
induced odd cycle with root degree two. Thus `A_s` is disjoint from
every original R25 pool, including pools outside the selected domain.

For `lambda>=lambda_m`, the lower bound on `g_s` is positive. The usual one
loss / one restoration formula preserves nonnegativity and the complete
unit old row. No local root-shift repair is superimposed.

## 4. Complete receiving-column bound

At a receiving column all residual circles have the same length
multiset as the originating selected pool. In particular the circle
count remains `t<=2m-1` and every length is at least `lambda`.

For every original inverse, including unchanged competitors, matching
and odd-circle core parts are disjoint. If their cardinalities are `a,b`,
then `a+b<=12`, hence `ab<=36`. Every cross pair involving an ordinary
vertex is an F-edge. Thus

    r_Q<=36,
    |Q|>=lambda-1,
    A <= t lambda/[2(lambda-1)]
      <= (2m-1) lambda/[2(lambda-1)].

The relevant numerator is positive for `lambda>=lambda_m`. Therefore all
these inverses satisfy the original gate bound

    W_s >= K_s >= kappa_m(lambda),
    kappa_m(lambda) = 2[m(lambda-1)-36]/[(2m-1)lambda].

The formal raw inverse-slot sum over every actual even circle is one.
Consequently the complete normalized old load satisfies

    H_p <= 1/kappa_m(lambda).

Every contributing repaired edge is one actual original inverse edge of
this same physical column. Giving unchanged inverses increment zero and
summing the termwise affected-row estimate yields

    Delta_p <= a_m(lambda) H_p,
    H_p+Delta_p <= [1+a_m(lambda)]/kappa_m(lambda).

This accounts for all consumed-circle choices, both source directions,
every actual old normalization `W_s`, and unchanged competitors. It
does not spend a second copy of any slack.

## 5. Exact thresholds and positive proofs

Define

    d_m = 43-6m,
    C_m = 101+26m-4m^2,
    B_m = (2m+72)(43-6m),
    N_m(lambda) = lambda^2-C_m lambda+B_m.

Exact expansion gives

    1-(1+a_m)/kappa_m
      = N_m(lambda)/[(2m lambda-2m-72)(lambda-d_m)].

The denominator is positive for `lambda>=lambda_m`. The following are exact
values, with no decimal approximations.

| m | b_m | N_m(lambda) | Least integer lambda for strict bound | Least even lambda |
| --- | ---: | --- | ---: | ---: |
| 3 | 8 | lambda^2-143lambda+1950 | 128 | 128 |
| 4 | 6 | lambda^2-141lambda+1520 | 130 | 130 |
| 5 | 4 | lambda^2-131lambda+1066 | 123 | 124 |
| 6 | 2 | lambda^2-113lambda+588 | 108 | 108 |

On the natural domain `lambda>d_m`, the exact real threshold is the
larger root

    lambda > [C_m + sqrt(C_m^2-4B_m)]/2.

The four discriminants are `12649, 13801, 12897, 10417`, respectively.
Indeed `N_m(d_m)=-(2m-1)d_m b_m<0`, so the smaller root lies below the
natural domain. This distinguishes the sharp threshold of this scalar
bound from the uniform sufficient value 130.

For an explicit all-length positivity certificate put `u=lambda-130`.

| m | N_m(130+u) |
| --- | --- |
| 3 | u^2+117u+260 |
| 4 | u^2+119u+90 |
| 5 | u^2+129u+936 |
| 6 | u^2+147u+2798 |

Every coefficient is strictly positive. Hence the desired strict bound
holds for every real `lambda>=130`, rather than only at the endpoint.

The stronger separate even thresholds follow from these positive-factor
identities on the respective domains:

    N_3(lambda) = (lambda-128)(lambda-15)+30,   lambda>=128;
    N_4(lambda) = (lambda-130)(lambda-11)+90,   lambda>=130;
    N_5(lambda) = (lambda-124)(lambda-7)+198,   lambda>=124;
    N_6(lambda) = (lambda-108)(lambda-5)+48,    lambda>=108.

These certify the same full repair argument at the four stated thresholds,
not only the numerical inequality at one point. An actual even-circle
length at least 123 is at least 124, so the `m=5` real/integer threshold
does not miss an even length by using the even threshold 124.

The margins at the four separate even thresholds are, respectively,
`1/2369`, `1/1184`, `11/7141`, and `4/10201`; they are all strict.

At that endpoint the full exact capacity calculations are:

| m | a_m(130) | kappa_m(130) | (1+a_m)/kappa_m | Remaining margin |
| --- | --- | --- | --- | --- |
| 3 | 8/105 | 27/25 | 565/567 | 2/567 |
| 4 | 2/37 | 96/91 | 1183/1184 | 1/1184 |
| 5 | 4/117 | 203/195 | 605/609 | 4/609 |
| 6 | 2/123 | 738/715 | 89375/90774 | 1399/90774 |

The binding case for the uniform threshold is `m=4`. Its margins at
128 and 129 are respectively `-9/6431` and `-1/3740`. The `m=3` margin
at 128 is `1/2369`, exactly the existing R51 result. The smaller thresholds
for `m=5,6` are sufficient cases of the same proof; no existence of core
C9 or C11 supports is asserted. The uniform corollary uses 130.

## 6. Why the domains combine in one physical table

For any old row that can enter an R25 pool, the only active channel is
its one main-block `Q`. Its matching size `m` is fixed. Every output has

    t=|E_s|+1,
    length multiset = lengths(E_s) union { |Q|+1 }.

Changing the release root or borrowed pair preserves these invariants.
At a fixed receiving column, the complete remaining matching determines
`m`; the actual even circles determine `t` and the same length multiset.
All contributing inverse rows therefore share these profile parameters.

Consequently an old row cannot simultaneously incur a high-count and a
low-count selected loss, or incur losses from two different length-profile
classes. High-count pools have no originally qualified incoming old row
in the first place. All long, low-count withdrawals can be merged into
one set `P_s`, with one `ell_s`, and sent once to the full ordinary-root
set `A_s`.

The previous `t<=5, min length>=128` theorem uses exactly this same
ordinary-root redistribution. Its estimates replace `b_m` by 8 and
`t` by 5. The union can therefore be certified column by column:

- a selected pool satisfying the strict zero-load criterion of section 2
  (including every high-count selected pool) uses `H=0` and `h<=1` directly;
- a profile with minimum length at least `lambda_m` and `t<=2m-1` uses the
  refined certificate above;
- any remaining selected profile satisfies the old `t<=5, min>=128`
  conditions and uses the previously proved certificate.

Equivalently, one may select the stronger applicable estimate for the
same single physical repair. These are alternate bounds on one increment,
not separate increments to add. If an implementation uses more than one
repair algorithm instead, its choice must be fixed by these shared
profile parameters or separately prove a complete mixed-column bound.

At active pools, the original proportional withdrawal and new demand
give `(1-rho_p)H_p+h_p=min(1,H_p+h_p)<=1`. No ordinary-root exit enters
any R25 pool. All other columns retain the old table except for the
increments already bounded above. The recorded one-odd and modern
tables have at most two retained odd cycles; the present columns have
four. The recorded R22 split table has no residual even circles, while
all actual new columns here have at least one. Recorded nonempty-path
extensions have longer residual paths, and connectedness excludes the
independent-component extension. Thus no additional recorded traffic is
silently omitted from this ledger.

## 7. The t=0 question

**On this exact graph there is no original R25 source with `t=0`.**
Every ordinary vertex must lie in the residual even cover: it cannot lie
in a main-block induced odd cycle of length at least five, it cannot lie
in a satellite cycle, and original R25 sources have no 2-cycles or
nonempty path. Since `q>=1`, at least one ordinary vertex exists. An
empty residual even cover would leave it uncovered. This already settles
the exact-graph boundary without adding any new clause.

No separate `t=0` extension or other-graph claim is needed for this
exact-graph theorem.

## Executed evidence and limits

`check_circle_count_bounds.py` was actually run with Python 3, exit code
zero; its full standard output is `check_circle_count_bounds.out`.
It uses only integer arithmetic and `fractions.Fraction`. It verifies
the exact coefficient identity for each of four `m` values, the threshold
boundary signs, positive shifted coefficients, and all displayed endpoint
rational values. It performs no graph-order or cycle-cover enumeration.

The script checks the scalar algebra. The graph geometry, original-gate
exclusion, physical-column uniqueness, and compatibility of the selected
domains are the analytic proofs above. No Lean, Lake, or CI command was
run by this reviewer. The main research files were not modified, and no
commit or push was performed.
