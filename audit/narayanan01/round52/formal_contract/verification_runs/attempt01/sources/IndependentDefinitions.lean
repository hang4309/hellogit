import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic

/-!
Independently transcribed from the public R52 specification with SHA256
4bd8c7f1f1496bde432d8db43a9b3bcfaba60f415a91a4688b85ee5f55b718cc.
No Narayanan52MixedProfiles implementation was read to prepare this file.
These definitions deliberately import no project module.
-/

namespace Narayanan52IndependentSpec

open scoped BigOperators

noncomputable def rawMass {I : Type*} [DecidableEq I]
    (U : Finset I) (w : I → ℝ) : ℝ :=
  ∑ i ∈ U, w i

noncomputable def missingSlack {I : Type*} [DecidableEq I]
    (U L : Finset I) (w : I → ℝ) : ℝ :=
  rawMass (U \ L) w

noncomputable def gateSlack {I : Type*} [DecidableEq I]
    (L Q : Finset I) (w : I → ℝ) : ℝ :=
  rawMass (L \ Q) w

noncomputable def normalSlack {I : Type*} [DecidableEq I]
    (Q : Finset I) (w W : I → ℝ) : ℝ :=
  ∑ i ∈ Q, w i * (1 - 1 / W i)

noncomputable def mixedK (x : ℝ) : ℝ :=
  (9 * x - 117) / (8 * x - 2)

noncomputable def ordinaryAlpha (x : ℝ) : ℝ :=
  8 / (x - 25)

noncomputable def mixedMargin (x : ℝ) : ℝ :=
  (x ^ 2 - 204 * x + 2891) / ((9 * x - 117) * (x - 25))

noncomputable def twoCircleK (x : ℝ) : ℝ :=
  (18 * x - 234) / (7 * x - 4)

noncomputable def twoCircleMargin (x : ℝ) : ℝ :=
  (11 * x ^ 2 - 561 * x + 5782) / ((18 * x - 234) * (x - 25))

noncomputable def twoCircleFullBound (x : ℝ) : ℝ :=
  2 / 9 + x * (x - 17) / (6 * (x - 25) * (x - 13))

noncomputable def twoCircleFullMargin (x : ℝ) : ℝ :=
  (11 * x ^ 2 - 481 * x + 4550) / (18 * (x - 25) * (x - 13))

end Narayanan52IndependentSpec
