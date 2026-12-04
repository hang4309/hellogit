import Narayanan46RowRestoration

open scoped BigOperators
open Narayanan45RowRestoration

-- Print the actual imported definitions and the actual delivered theorem type.
#print Narayanan45RowRestoration.withdrawnMass
#print Narayanan45RowRestoration.repairIncrement
#print Narayanan45RowRestoration.restoredRow
#check @Narayanan46RowRestoration.finite_row_restoration_at_most_twice
#print axioms Narayanan45RowRestoration.finite_row_restoration
#print axioms Narayanan46RowRestoration.finite_row_restoration_at_most_twice

-- A separately written public-spec signature.  No row-conservation or final
-- column-capacity conclusion is an assumption of this check.
namespace R46FreshVerification

theorem delivered_theorem_has_public_spec
    {T : Type*} [DecidableEq T] [Fintype T]
    (P A : Finset T) (f lambda : T → ℝ) (c h : ℝ)
    (hdisjoint : Disjoint P A)
    (hcard : P.card ≤ 2 * A.card) (hpositive : 0 < A.card)
    (hc : 0 ≤ c) (hh : 0 ≤ h ∧ h ≤ 1)
    (hlambda : ∀ t ∈ P, 0 ≤ lambda t ∧ lambda t ≤ h)
    (hfnonnegative : ∀ t, 0 ≤ f t)
    (hfpool : ∀ t ∈ P, f t = c) :
    0 ≤ repairIncrement P A lambda c ∧
    repairIncrement P A lambda c ≤ 2 * h * c ∧
    (∑ t ∈ P, lambda t * f t) =
      (A.card : ℝ) * repairIncrement P A lambda c ∧
    (∀ t ∈ P, restoredRow P A f lambda c t = (1 - lambda t) * f t) ∧
    (∀ t ∈ A, restoredRow P A f lambda c t = f t + repairIncrement P A lambda c) ∧
    (∀ t, t ∉ P → t ∉ A → restoredRow P A f lambda c t = f t) ∧
    (∀ t, 0 ≤ restoredRow P A f lambda c t) ∧
    (∑ t, restoredRow P A f lambda c t) = ∑ t, f t := by
  exact Narayanan46RowRestoration.finite_row_restoration_at_most_twice
    P A f lambda c h hdisjoint hcard hpositive hc hh hlambda hfnonnegative hfpool

#print axioms delivered_theorem_has_public_spec

end R46FreshVerification
