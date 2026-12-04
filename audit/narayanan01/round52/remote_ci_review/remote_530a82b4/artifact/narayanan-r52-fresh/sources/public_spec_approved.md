# R52 public Lean contract: selective complete-column accounting

Status: proposed for independent review before implementation.
Module: Narayanan52MixedProfiles.lean.
Namespace: Narayanan52MixedProfiles.
Import unchanged Narayanan51ShiftedRoot plus required mathlib modules.
Pinned Lean 4.36.0 and current repository manifest.

This contract proves finite real-weight ledger statements and unbounded
real arithmetic. It does NOT encode the graph, legal I operations,
original K classification, source identity, physical-column completeness,
the source-union theorem, or Narayanan01.Conjecture. Those remain analytical.

All finite statements quantify over arbitrary I : Type* [DecidableEq I].
All scalars/functions have values in Real. Use open scoped BigOperators.
The implementer receives only this approved contract. An independent
verifier must freeze separate definitions, full typed wrappers, and an
axiom checker BEFORE reading any implementation. No sorry, admit, new
axiom, native_decide, hidden final-load premise, or finite substitution.
Preserve all failed compilation attempts.

## Exact definitions

For U,L,Q,C:Finset I and w,W,d:I->Real:

    rawMass U w := sum i in U, w i
    missingSlack U L w := rawMass (U \ L) w
    gateSlack L Q w := rawMass (L \ Q) w
    normalSlack Q w W := sum i in Q, w i * (1 - 1/W i)

Use R51.normalizedLoad Q w W and R51.addedLoad Q d, unchanged.

For x:Real:

    mixedK x := (9*x-117)/(8*x-2)
    ordinaryAlpha x := 8/(x-25)
    mixedMargin x :=
      (x^2-204*x+2891)/((9*x-117)*(x-25))
    twoCircleK x := (18*x-234)/(7*x-4)
    twoCircleMargin x :=
      (11*x^2-561*x+5782)/((18*x-234)*(x-25))
    twoCircleFullBound x :=
      2/9 + x*(x-17)/(6*(x-25)*(x-13))
    twoCircleFullMargin x :=
      (11*x^2-481*x+4550)/(18*(x-25)*(x-13))

## 1. exact_slot_ledger

Arguments U L Q:Finset I, w W:I->Real.
Hypotheses:

    L ⊆ U
    Q ⊆ L
    rawMass U w = 1
    for i in U: 0 <= w i
    for i in Q: 1 <= W i

Conclude the conjunction:

    1 - R51.normalizedLoad Q w W
      = missingSlack U L w + gateSlack L Q w + normalSlack Q w W
    0 <= missingSlack U L w
    0 <= gateSlack L Q w
    0 <= normalSlack Q w W
    0 <= R51.normalizedLoad Q w W
    R51.normalizedLoad Q w W <= 1

U indexes all FORMAL slots, L legal slots, and Q originally qualified
slots in the analytical application. The theorem itself is finite
algebra and does not assume that graph interpretation.

## 2. selective_normalization_repair

Arguments U L Q C:Finset I, w W d:I->Real, a k:Real.
Hypotheses:

    L ⊆ U
    Q ⊆ L
    C ⊆ Q
    rawMass U w = 1
    for i in U: 0 <= w i
    for i in Q: 1 <= W i
    0 <= a
    1+a <= k
    for i in C: k <= W i
    for i in Q: 0 <= d i
    for i in Q: i not in C -> d i = 0
    for i in C: d i <= a*(w i/W i)

Conclude the conjunction:

    for i in Q: w i/W i + d i <= w i
    R51.addedLoad Q d <= normalSlack Q w W
    R51.normalizedLoad Q w W + R51.addedLoad Q d
      <= 1 - (1-(1+a)/k)*rawMass C w
    R51.normalizedLoad Q w W + R51.addedLoad Q d <= 1

The selected set C may be empty; weights may be zero and heterogeneous;
all unselected qualified directions retain their complete original W and
zero increment in this SAME finite column. No common lower bound k is
imposed on Q\C. The pointwise beta surplus is a CONCLUSION, not a premise.
The strict analytical margin uses C equal to all actual long slots.

## 3. shared_missing_slot_repair

Arguments U L Q C Z:Finset I, w W d:I->Real, c:Real.
Hypotheses:

    L ⊆ U
    Q ⊆ L
    C ⊆ Q
    Z ⊆ U \ L
    rawMass U w = 1
    for i in U: 0 <= w i
    for i in Q: 1 <= W i
    0 <= c
    C.card <= 2
    4 <= Z.card
    for i in C ∪ Z: w i = c
    for i in Q: 0 <= d i
    for i in Q: i not in C -> d i = 0
    for i in C: d i <= w i/W i

Conclude:

    R51.addedLoad Q d <= 2*c
    4*c <= missingSlack U L w
    R51.normalizedLoad Q w W + R51.addedLoad Q d <= 1-2*c

There is ONE actual invalid-slot set Z shared by all selected directions.
The cardinalities arise from graph analysis separately. No private copies
of Z and no assumed full-column load bound are permitted.

## 4. short_gate_exclusion

Arguments A r:Real.
Hypotheses:

    8/3 < A
    2 <= r

Conclude:

    max 0 (3-r/3)/A < 7/8

The strict original gate comparison is proved; a large W is not a
replacement gate.

## 5. mixed_original_gate

Arguments x ell m r A:Real.
Hypotheses:

    190 <= x
    x-1 <= ell
    3 <= m
    0 <= r
    r <= 36
    0 < A
    A <= (8*x-2)/(3*(x-1))

Conclude:

    mixedK x <= max 0 (m-r/ell)/A

## 6. mixed_parameter_certificate

Argument x:Real, hypothesis 190<=x.
Conclude:

    0 < x-25
    1 < mixedK x
    0 <= ordinaryAlpha x
    0 < mixedMargin x
    1-(1+ordinaryAlpha x)/mixedK x = mixedMargin x
    1+ordinaryAlpha x < mixedK x

Permitted factorization:
x^2-204*x+2891=(x-190)*(x-14)+231.

## 7. two_circle_original_gate

Arguments x ell m r A:Real.
Hypotheses:

    30 <= x
    x-1 <= ell
    3 <= m
    0 <= r
    r <= 36
    0 < A
    A <= (7*x-4)/(6*(x-1))

Conclude:

    twoCircleK x <= max 0 (m-r/ell)/A

## 8. two_circle_parameter_certificate

Argument x:Real, hypothesis 38<=x.
Conclude:

    0 < x-25
    1 < twoCircleK x
    0 <= ordinaryAlpha x
    0 < twoCircleMargin x
    1-(1+ordinaryAlpha x)/twoCircleK x = twoCircleMargin x
    1+ordinaryAlpha x < twoCircleK x

Permitted factorization:
11*x^2-561*x+5782=(x-38)*(11*x-143)+348.

## 9. threshold_values

No hypotheses. Conclude:

    mixedK 190 = 531/506
    ordinaryAlpha 190 = 8/165
    mixedMargin 190 = 77/87615
    twoCircleK 38 = 225/131
    ordinaryAlpha 38 = 8/13
    twoCircleMargin 38 = 58/975
    twoCircleFullBound 30 = 151/153
    twoCircleFullMargin 30 = 2/153

## 10. pure_ordinary_short_baseline

Arguments S:Finset I, w W:I->Real, A m:Real.
Hypotheses:

    S.card = 8
    0 < A
    0 < m
    for i in S: w i = 1/(12*A)
    for i in S: W i = m/A

Conclude:

    R51.normalizedLoad S w W = 2/(3*m)

This is the exact unchanged short baseline, not an assumed load.

## 11. two_circle_complete_repair

Arguments Q C:Finset I, w W d:I->Real, x m:Real.
Put A=(7*x-4)/(6*(x-1)); this is a local expression, not an extra
free parameter or a new public definition.
Hypotheses:

    C ⊆ Q
    30 <= x
    3 <= m
    for i in Q: 0 <= w i
    for i in Q: 1 <= W i
    (Q \ C).card = 8
    for i in Q \ C: w i = 1/(12*((7*x-4)/(6*(x-1))))
    for i in Q \ C: W i = m/((7*x-4)/(6*(x-1)))
    rawMass C w <= x/(2*(x-1)*((7*x-4)/(6*(x-1))))
    for i in C: twoCircleK x <= W i
    for i in Q: 0 <= d i
    for i in Q: i not in C -> d i = 0
    for i in C: d i <= ordinaryAlpha x*(w i/W i)

Conclude:

    R51.normalizedLoad (Q \ C) w W = 2/(3*m)
    R51.normalizedLoad C w W <= x/(6*(x-13))
    R51.normalizedLoad Q w W + R51.addedLoad Q d
      <= twoCircleFullBound x
    R51.normalizedLoad Q w W + R51.addedLoad Q d < 1

Here C is the long-inverse subset, and Q\C is the SAME COLUMN's
unchanged actual short-inverse subset. The statement permits unequal W
on long directions. The raw long bound, the eight exact short weights,
and full original normalizers are explicit inputs. Neither the total
old load nor the final complete load is assumed. For 30<=x<38 this
contract DOES NOT assert per-long-edge final weight <= raw beta;
short and long normalization slack are combined at the physical column.

## 12. two_circle_full_parameter_certificate

Argument x:Real, hypothesis 30<=x.
Conclude:

    0 < x-25
    0 < x-13
    1 < twoCircleK x
    0 < twoCircleFullMargin x
    1-twoCircleFullBound x = twoCircleFullMargin x
    twoCircleFullBound x < 1

Permitted factorization:
11*x^2-481*x+4550=(x-30)*(11*x-151)+20.

## Execution and exactness record

Freeze all ELEVEN definition bodies and TWELVE complete theorem signatures
independently. Print all implementation and audit theorem/definition axiom
closures and types. Allow only propext, Classical.choice, Quot.sound;
reject sorryAx, Lean.ofReduceBool, additional axioms, incomplete manifests,
and nonzero compile exit codes.

Compile fresh project objects for unchanged R50, unchanged R51, new R52,
independent definitions, and frozen typed wrapper. Dependency caches are
permitted only at the pinned manifest revisions. Exclude project build
objects from LEAN_PATH. Record exact commands, source hashes, outputs,
exit codes and axiom inventory. Every failed attempt is preserved.

Only root integrates lake target/workflow/HANDOFF and publishes. The
implementer changes only the new Lean module and its own attempt evidence.
The independent verifier changes only its new frozen-contract/evidence
directory. Neither posts, commits, pushes or changes prior evidence.

