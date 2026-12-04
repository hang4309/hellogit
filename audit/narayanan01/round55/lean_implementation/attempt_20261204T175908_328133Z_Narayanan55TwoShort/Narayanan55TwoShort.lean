import Narayanan54SharedCoreC4

namespace Narayanan55TwoShort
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

private theorem phi_facts (x : ℝ) (hx : 28 ≤ x) :
    Phi x = (11 * x - 8) / (6 * (x - 1)) ∧
    (11 / 6 : ℝ) < Phi x ∧ Phi x ≤ (50 / 27 : ℝ) ∧ 0 < Phi x := by
  have hx1 : 0 < x - 1 := by linarith
  have hid : Phi x = (11 * x - 8) / (6 * (x - 1)) := by
    unfold Phi
    field_simp (disch := linarith)
    ring
  have hsplit : Phi x = (11 / 6 : ℝ) + 1 / (2 * (x - 1)) := by
    unfold Phi
    field_simp (disch := linarith)
    ring
  have hlo : (11 / 6 : ℝ) < Phi x := by
    rw [hsplit]
    have : 0 < 1 / (2 * (x - 1)) := div_pos (by norm_num) (by positivity)
    linarith
  have hhi : Phi x ≤ (50 / 27 : ℝ) := by
    have hfrac : x / (2 * (x - 1)) ≤ (14 / 27 : ℝ) := by
      apply (div_le_iff₀ (by positivity : 0 < 2 * (x - 1))).mpr
      nlinarith
    unfold Phi
    linarith
  exact ⟨hid, hlo, hhi, by linarith⟩

theorem one_core_gate_and_normalization
    (x : ℝ) (m d : ℕ) (hx : 28 ≤ x) (hm : 3 ≤ m) :
    oneCoreOriginalK x m d = oneCoreW x m d ∧
    (1 ≤ oneCoreOriginalK x m d ↔ 6 ≤ m + d) ∧
    (1 / (12 * Phi x)) / oneCoreW x m d =
      1 / (4 * ((m : ℝ) + (d : ℝ))) := by
  obtain ⟨_, hPhiLower, hPhiUpper, hPhiPos⟩ := phi_facts x hx
  have hmR : (3 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
  have hdR : (0 : ℝ) ≤ (d : ℝ) := Nat.cast_nonneg d
  have hsum : 0 < (m : ℝ) + (d : ℝ) := by linarith
  have heq : oneCoreOriginalK x m d = oneCoreW x m d := by
    unfold oneCoreOriginalK oneCoreW
    rw [max_eq_right (by linarith : 0 ≤ (m : ℝ) - (2 * (m : ℝ) - (d : ℝ)) / 3)]
    ring
  have hgate : (1 ≤ oneCoreOriginalK x m d ↔ 6 ≤ m + d) := by
    rw [heq]
    unfold oneCoreW
    constructor
    · intro hg
      have hreal := (le_div_iff₀ (by positivity : 0 < 3 * Phi x)).mp hg
      have hgt : (5 : ℝ) < (m : ℝ) + (d : ℝ) := by linarith
      have hnat : 5 < m + d := by exact_mod_cast hgt
      omega
    · intro hg
      have hreal : (6 : ℝ) ≤ (m : ℝ) + (d : ℝ) := by exact_mod_cast hg
      apply (le_div_iff₀ (by positivity : 0 < 3 * Phi x)).mpr
      nlinarith
  refine ⟨heq, hgate, ?_⟩
  unfold oneCoreW
  field_simp
  <;> ring

theorem two_core_original_exclusion
    (x : ℝ) (m a b : ℕ) (hx : 28 ≤ x) (hm : 3 ≤ m)
    (ha : a ≤ 4) (hb : b ≤ 4) :
    twoCoreOriginalK x m a b < 1 := by
  obtain ⟨_, hPhiLower, _, hPhiPos⟩ := phi_facts x hx
  have hmR : (3 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
  have haR : (a : ℝ) ≤ 4 := by exact_mod_cast ha
  have hbR : (b : ℝ) ≤ 4 := by exact_mod_cast hb
  have hnum : max 0 ((m : ℝ) -
      (4 * (m : ℝ) - (a : ℝ) - (b : ℝ)) / 3) ≤ (5 / 3 : ℝ) := by
    apply max_le <;> linarith
  unfold twoCoreOriginalK
  apply (div_lt_iff₀ hPhiPos).mpr
  linarith

end Narayanan55TwoShort
