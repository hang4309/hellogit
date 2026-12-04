import Narayanan50CoupledRestoration
import Mathlib.Data.ZMod.Basic

/-!
Independently written mathematical definitions from the public specification
8e31cd0c226523ef7458d358eeaba61a7a6d676bb95b6f0ad68445255a0f5e1d.
Written before any implementation of Narayanan51ShiftedRoot was inspected.
-/

namespace Narayanan51IndependentSpec

open scoped BigOperators

noncomputable def ordinaryTriples {n : ℕ} [NeZero n]
    (C : Finset (ZMod n)) : Finset (ZMod n) := by
  classical
  exact Finset.univ.filter (fun i => i ∉ C ∧ i - 1 ∉ C ∧ i + 1 ∉ C)

noncomputable def normalizedLoad {I : Type*} [DecidableEq I]
    (S : Finset I) (w W : I → ℝ) : ℝ :=
  ∑ i ∈ S, w i / W i

noncomputable def addedLoad {I : Type*} [DecidableEq I]
    (S : Finset I) (d : I → ℝ) : ℝ :=
  ∑ i ∈ S, d i

noncomputable def completeSlack {I : Type*} [DecidableEq I]
    (S : Finset I) (w W : I → ℝ) : ℝ :=
  (1 - ∑ i ∈ S, w i) + ∑ i ∈ S, w i * (1 - 1 / W i)

noncomputable def kappa (L : ℝ) : ℝ := (6 * L - 78) / (5 * L)

noncomputable def alpha (L : ℝ) : ℝ := 8 / (L - 25)

noncomputable def margin (L : ℝ) : ℝ :=
  (L ^ 2 - 143 * L + 1950) / ((6 * L - 78) * (L - 25))

end Narayanan51IndependentSpec
