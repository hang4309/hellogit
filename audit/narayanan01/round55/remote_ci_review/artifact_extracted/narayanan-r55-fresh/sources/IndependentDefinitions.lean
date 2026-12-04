import Narayanan54SharedCoreC4

/-! Independent R55 definition bodies, fixed from the approved public specification
before the production R55 module exists. The seven inherited definitions are
restated directly from their pinned original source bodies. -/

namespace Narayanan55IndependentSpec
open scoped BigOperators

noncomputable def Phi (x : ℝ) : ℝ :=
  (4 / 3 : ℝ) + x / (2 * (x - 1))

noncomputable def oneCoreOriginalK (x : ℝ) (m d : ℕ) : ℝ :=
  max 0 ((m : ℝ) - (2 * (m : ℝ) - (d : ℝ)) / 3) / Phi x

noncomputable def oneCoreW (x : ℝ) (m d : ℕ) : ℝ :=
  ((m : ℝ) + (d : ℝ)) / (3 * Phi x)

noncomputable def twoCoreOriginalK (x : ℝ) (m a b : ℕ) : ℝ :=
  max 0 ((m : ℝ) -
    (4 * (m : ℝ) - (a : ℝ) - (b : ℝ)) / 3) / Phi x

noncomputable def longOriginalK (x m r : ℝ) : ℝ :=
  max 0 (m - r / (x - 1)) / Phi x

noncomputable def longK (x : ℝ) (j : Fin 3) : ℝ :=
  if j = 0 then 18 * (x - 13) / (11 * x - 8)
  else if j = 1 then 18 * (x - 11) / (11 * x - 8)
  else 6 * (3 * x - 28) / (11 * x - 8)

noncomputable def longAlpha (x : ℝ) (j : Fin 3) : ℝ :=
  if j = 0 then 1 / (x - 25)
  else if j = 1 then 1 / (x - 22)
  else 1 / (x - 19)

noncomputable def longRawMass (x : ℝ) : ℝ :=
  x / (2 * (x - 1) * Phi x)

noncomputable def shortMassBound (x : ℝ) (j : Fin 3) (m d : ℕ) : ℝ :=
  if j = 0 then 4 / (3 * (m : ℝ))
  else if j = 1 then 1 / (m : ℝ) +
    (if 6 ≤ d then 1 / (d : ℝ) else 0)
  else 4 / (3 * Phi x)

noncomputable def completeBound (x : ℝ) (j : Fin 3) : ℝ :=
  if j = 0 then (4 / 9 : ℝ) +
    x * (x - 24) / (6 * (x - 25) * (x - 13))
  else if j = 1 then (1 / 2 : ℝ) +
    x * (x - 21) / (6 * (x - 22) * (x - 11))
  else 8 * (x - 1) / (11 * x - 8) +
    x * (x - 18) / (2 * (x - 19) * (3 * x - 28))

noncomputable def completeCeiling (j : Fin 3) : ℝ :=
  if j = 0 then (116 / 135 : ℝ)
  else if j = 1 then (251 / 306 : ℝ)
  else (449 / 450 : ℝ)

noncomputable def qualified {I : Type*} [DecidableEq I]
    (U : Finset I) (K : I → ℝ) : Finset I := by
  classical
  exact U.filter (fun i => 1 ≤ K i)

end Narayanan55IndependentSpec

namespace Narayanan55InheritedSpec
open scoped BigOperators

noncomputable def withdrawalFraction (H h : ℝ) : ℝ :=
  if H = 0 then 0 else max 0 (H + h - 1) / H

noncomputable def normalizedLoad {I : Type*} [DecidableEq I]
    (S : Finset I) (w W : I → ℝ) : ℝ :=
  ∑ i ∈ S, w i / W i

noncomputable def addedLoad {I : Type*} [DecidableEq I]
    (S : Finset I) (d : I → ℝ) : ℝ :=
  ∑ i ∈ S, d i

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

end Narayanan55InheritedSpec
