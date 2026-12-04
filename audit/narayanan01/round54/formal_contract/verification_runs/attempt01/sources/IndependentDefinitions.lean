import Narayanan53CoreC4

/-! Independent definitions transcribed only from the approved R54 public specification.
No production R54 source or object was present or used at this pre-implementation freeze. -/

namespace Narayanan54IndependentSpec

open scoped BigOperators

noncomputable def mixedOriginalK (x : ℝ) (m a b : ℕ) : ℝ :=
  max 0 ((m : ℝ) -
    (4 * (m : ℝ) - (a : ℝ) - (b : ℝ)) / 3) /
      Narayanan53CoreC4.Phi x

noncomputable def zeroLossOriginalK (x : ℝ) (j : Fin 4) : ℝ :=
  if j = 0 then
    max 0 ((3 : ℝ) - 5 / 3) / Narayanan53CoreC4.Phi x
  else if j = 1 then
    max 0 ((3 : ℝ) - 6 / 3) / Narayanan53CoreC4.Phi x
  else if j = 2 then
    max 0 ((3 : ℝ) - 10 / 3) / Narayanan53CoreC4.Phi x
  else
    max 0 ((3 : ℝ) - 9 / 3) / Narayanan53CoreC4.Phi x

noncomputable def zeroLossNormalizer (x : ℝ) (j : Fin 4) : ℝ :=
  if j = 0 then
    3 / (2 * Narayanan53CoreC4.Phi x)
  else if j = 1 then
    4 / (3 * Narayanan53CoreC4.Phi x)
  else
    5 / (6 * Narayanan53CoreC4.Phi x)

noncomputable def receiverOriginalK
    (x : ℝ) (m da db dc eta : ℕ) (j : Fin 4) : ℝ :=
  if j = 0 then
    ((m : ℝ) + (dc : ℝ) + 1 + (eta : ℝ)) /
      (3 * Narayanan53CoreC4.Phi x)
  else if j = 1 then
    ((m : ℝ) + (da : ℝ) + 1 + (eta : ℝ)) /
      (3 * Narayanan53CoreC4.Phi x)
  else if j = 2 then
    mixedOriginalK x m (da + eta + 1) (db + 2)
  else
    mixedOriginalK x m (db + 2) (dc + eta + 1)

noncomputable def receiverNormalizer
    (x : ℝ) (m da db dc eta tab tbc : ℕ) (j : Fin 4) : ℝ :=
  if j = 0 then
    ((m : ℝ) + (dc : ℝ) + 1 + (eta : ℝ)) /
      (3 * Narayanan53CoreC4.Phi x)
  else if j = 1 then
    ((m : ℝ) + (da : ℝ) + 1 + (eta : ℝ)) /
      (3 * Narayanan53CoreC4.Phi x)
  else if j = 2 then
    ((da : ℝ) + (db : ℝ) + (tab : ℝ) + 4 + 2 * (eta : ℝ)) /
      (6 * Narayanan53CoreC4.Phi x)
  else
    ((db : ℝ) + (dc : ℝ) + (tbc : ℝ) + 4 + 2 * (eta : ℝ)) /
      (6 * Narayanan53CoreC4.Phi x)

noncomputable def qualifiedShortSlots
    {I : Type*} [DecidableEq I]
    (K : Fin 4 → ℝ) (B : Fin 4 → Finset I) : Finset I := by
  classical
  exact ((Finset.univ : Finset (Fin 4)).filter
    (fun j => 1 ≤ K j)).biUnion B

noncomputable def receiverPairMass
    (m da db dc eta tab tbc : ℕ) (j : Fin 4) : ℝ :=
  if j = 0 then
    1 / (2 * ((m : ℝ) + (dc : ℝ) + 1 + (eta : ℝ)))
  else if j = 1 then
    1 / (2 * ((m : ℝ) + (da : ℝ) + 1 + (eta : ℝ)))
  else if j = 2 then
    if m + 1 ≤ da + db + eta then
      1 / ((da : ℝ) + (db : ℝ) + (tab : ℝ) + 4 + 2 * (eta : ℝ))
    else 0
  else
    if m + 1 ≤ db + dc + eta then
      1 / ((db : ℝ) + (dc : ℝ) + (tbc : ℝ) + 4 + 2 * (eta : ℝ))
    else 0

noncomputable def receiverIncrementFactor
    (eta : ℕ) (ha hb hc : ℝ) (j : Fin 4) : ℝ :=
  if j = 0 then 0
  else if j = 1 then 0
  else if j = 2 then hb + 2 * ha / (1 + (eta : ℝ))
  else hb + 2 * hc / (1 + (eta : ℝ))

noncomputable def longK25 (x : ℝ) : ℝ :=
  6 * (3 * x - 28) / (7 * x - 4)

noncomputable def longAlpha6 (x : ℝ) : ℝ :=
  6 / (x - 19)

noncomputable def longK20 (x : ℝ) : ℝ :=
  6 * (3 * x - 23) / (7 * x - 4)

noncomputable def longAlpha5 (x : ℝ) : ℝ :=
  5 / (x - 16)

noncomputable def commonColumnBound (x : ℝ) : ℝ :=
  (2 / 3 : ℝ) +
    x * (x - 11) / (2 * (x - 16) * (3 * x - 23))

noncomputable def commonColumnMargin (x : ℝ) : ℝ :=
  (3 * x ^ 2 - 109 * x + 736) /
    (6 * (x - 16) * (3 * x - 23))

end Narayanan54IndependentSpec
