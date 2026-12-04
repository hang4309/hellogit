import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Data.Finset.Union

/-!
Independent definition transcription from the approved public R53 specification
SHA256 7bdbb7b6457d5943c68984f9e855c16f2b53b36c2606e0e19ba08c8ec58a205d.
No project implementation is imported or was read to prepare this file.
The original Type B gate retains Real subtraction and Nat parameters exactly.
-/

namespace Narayanan53IndependentSpec

open scoped BigOperators

noncomputable def Phi (x : ℝ) : ℝ :=
  (2 / 3 : ℝ) + x / (2 * (x - 1))

noncomputable def typeBOriginalK (x : ℝ) (m d : ℕ) : ℝ :=
  max 0 ((m : ℝ) - (4 * (m : ℝ) - 6 - (d : ℝ)) / 3) / Phi x

noncomputable def typeBNormalizer
    (x : ℝ) (m d t : ℕ) (j : Fin 4) : ℝ :=
  if j = 0 then
    ((d : ℝ) + (t : ℝ) + 8) / (6 * Phi x)
  else if j = 1 then
    (m : ℝ) / Phi x
  else if j = 2 then
    ((m : ℝ) + 2 + (d : ℝ)) / (3 * Phi x)
  else
    ((m : ℝ) + 4) / (3 * Phi x)

def typeBSlots {I : Type*} [DecidableEq I]
    (B : Fin 4 → Finset I) : Finset I :=
  (Finset.univ : Finset (Fin 4)).biUnion B

noncomputable def typeBShortBaseline (m d t : ℕ) : ℝ :=
  1 / ((d : ℝ) + (t : ℝ) + 8) +
  1 / (6 * (m : ℝ)) +
  1 / (2 * ((m : ℝ) + 2 + (d : ℝ))) +
  1 / (2 * ((m : ℝ) + 4))

noncomputable def actualLongK (x : ℝ) : ℝ :=
  18 * (x - 11) / (7 * x - 4)

noncomputable def ordinaryAlpha (x : ℝ) : ℝ :=
  7 / (x - 22)

noncomputable def completeColumnBound (x : ℝ) : ℝ :=
  (14 / 45 : ℝ) + x * (x - 15) / (6 * (x - 22) * (x - 11))

noncomputable def completeColumnMargin (x : ℝ) : ℝ :=
  (47 * x ^ 2 - 1821 * x + 15004) /
    (90 * (x - 22) * (x - 11))

end Narayanan53IndependentSpec
