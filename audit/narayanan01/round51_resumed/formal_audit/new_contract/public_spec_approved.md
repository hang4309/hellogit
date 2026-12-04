# R51 resumed public Lean specification — proposed for independent review

## Scope

Implement `Narayanan51ShiftedRoot.lean`, namespace `Narayanan51ShiftedRoot`,
importing the unchanged `Narayanan50CoupledRestoration` and mathlib.
This file formalizes finite counting and real inequalities. It does NOT
encode F, prove legal I operations, enumerate induced supports, establish
physical source/column identities, or prove Narayanan01.Conjecture.

The analytical application is the exact R50 graph with a twelfth core x
having core neighborhood {0,5,10}, universal ordinary clique, four C5
satellites, and the ORIGINAL K gate. It has a local two-exit certificate
and a separate ordinary-root certificate for residual even covers of at
most five circles, each of length at least 128. No old eight-core R51
graph/control result can certify this application.

The verifier must freeze independently written definitions/type wrappers
BEFORE seeing implementation. Standard axioms only; no sorry/admit,
additional axioms, hidden capacity assumptions, native_decide, or replacing
these quantified statements by numerical examples. Preserve failed attempts.

## Public definitions

Use these exact mathematical definitions (ordinary def/noncomputable def
choice may follow Lean requirements), with `open scoped BigOperators`.

For n:Nat with [NeZero n], C:Finset (ZMod n):

    ordinaryTriples (C : Finset (ZMod n)) :=
      Finset.univ.filter (fun i => i ∉ C ∧ i-1 ∉ C ∧ i+1 ∉ C).

For any I with DecidableEq and S:Finset I, functions w W d:I->Real:

    normalizedLoad S w W := sum i in S, w i / W i
    addedLoad S d := sum i in S, d i
    completeSlack S w W :=
      (1 - sum i in S, w i) + sum i in S, w i * (1 - 1 / W i).

For real L:

    kappa L := (6*L-78)/(5*L)
    alpha L := 8/(L-25)
    margin L := (L^2-143*L+1950)/((6*L-78)*(L-25)).

Use R50's exact `totalLoss` and `uniformIncrement` for row statements;
do not redefine them with changed normalization.

## 1. Two-exit coefficient theorem

Name: `two_exit_three_halves_bound`.
For T [DecidableEq T], P1 P2 A:Finset T, f rho:T->Real, c:Real,
assume pairwise disjoint P1,P2,A; P1.card=P2.card=A.card=2;
0<=c; f t=c on P1 union P2;
on P1, 0<=rho t and rho t<=1;
on P2, 0<=rho t and rho t<=1/2.
Conclude

    0 <= Narayanan50CoupledRestoration.uniformIncrement (P1 ∪ P2) A f rho
    AND that increment <= 3*c/2.

This is the exact TWO-element corollary, not the old four-element theorem.
The general R50 two-pool theorem may be instantiated.

## 2. Cyclic good-position count

Name: `ordinary_triples_count`.
For every n:Nat [NeZero n] and C:Finset (ZMod n), with no size premise,

    n <= (ordinaryTriples C).card + 3*C.card.

This is an actual finite cyclic-set count, not an assumed lower bound on
the number of good positions. A union bound on the three translated bad
sets is allowed. The bound holds also at the small cyclic boundaries.

## 3. Actual finite loss divided among many exits

Name: `counted_uniform_increment`.
For T [DecidableEq T], P A:Finset T, f rho:T->Real,
natural m b g, real c, assume

    0 < m, 0 < g, 0 <= c,
    P.card <= 4*m*b,
    4*m*g <= A.card,
    for every t in P: f t = c,
    for every t in P: 0 <= rho t AND rho t <= 1.

Conclude

    0 <= R50.uniformIncrement P A f rho
    AND R50.uniformIncrement P A f rho <= ((b:Real)/(g:Real))*c.

No pre-summed loss bound or final increment bound is an assumption. The
hypotheses are the actual finite cardinalities and pointwise coefficients.
P need not be disjoint from A for this arithmetic statement; the analytical
flow uses their disjointness and the existing R50 conservation theorem.

## 4. Complete weighted column and slack

Name: `complete_weighted_column`.
For I [DecidableEq I], S:Finset I, w W d:I->Real, a k:Real, assume

    1 <= k, 0 <= a,
    for every i in S: 0 <= w i,
    for every i in S: k <= W i,
    sum i in S, w i <= 1,
    for every i in S: 0 <= d i AND d i <= a*(w i/W i).

Conclude all of

    0 <= normalizedLoad S w W,
    normalizedLoad S w W <= 1/k,
    0 <= addedLoad S d,
    addedLoad S d <= a * normalizedLoad S w W,
    normalizedLoad S w W + addedLoad S d <= (1+a)/k,
    completeSlack S w W = 1 - normalizedLoad S w W,
    0 <= completeSlack S w W,
    (1+a <= k -> addedLoad S d <= completeSlack S w W).

Weights may differ by actual circle; W may differ by actual source.
No equal-weight, common-W, private-column, or assumed H+Delta<=1 premise
is allowed. Zero weights and empty finite S remain covered.

## 5. Original qualification arithmetic

Name: `original_gate_arithmetic`.
For reals L ell m r A assume

    128 <= L,
    L-1 <= ell,
    3 <= m,
    0 <= r, r <= 36,
    0 < A,
    A <= 5*L/(2*(L-1)).

Conclude

    kappa L <= max 0 (m-r/ell)/A.

This proves the quantitative implication from the analytical matching-cross
and circle-length bounds. It does not establish those graph bounds or
assert that a large W replaces the original K admission criterion.

## 6. Unbounded threshold certificate and exact boundary

Name: `long_circle_parameter_certificate`.
For every real L with 128<=L conclude

    0 < L-25,
    1 < kappa L,
    0 <= alpha L,
    0 < margin L,
    (1+alpha L)/(kappa L) = 1-margin L,
    (1+alpha L)/(kappa L) < 1.

The polynomial identity
L^2-143L+1950=(L-128)*(L-15)+30 may be used to prove positivity.

Name: `threshold_values`, no hypotheses, concludes

    kappa 128 = 69/64,
    alpha 128 = 8/103,
    margin 128 = 1/2369,
    (1+alpha 128)/(kappa 128) = 2368/2369.

## Required mechanical record

Compile the exact new module using Lean 4.36.0 and current manifest.
Print all seven public theorem types, all seven public definition bodies
(ordinaryTriples; normalizedLoad; addedLoad; completeSlack; kappa; alpha;
margin), and all theorem/definition axiom closures. The verifier supplies
independent definitions, rfl equality checks and typed wrappers. All graph
interpretation remains explicitly analytical in the final report.

Only this new Lean module may be implemented. Do not change baseline Lean
source, Main, CRIM, HANDOFF or lakefile; root handles integration after
review. No commit, push or external comment by the implementer/verifier.
