import Mathlib

namespace Narayanan56

noncomputable def A3 (e : ℝ) : ℝ := (5 : ℝ) / 2 + 1 / (2 * (e - 1))

noncomputable def oneCoreK (m d : ℕ) (e : ℝ) : ℝ :=
  ((m : ℝ) + (d : ℝ)) / (3 * A3 e)

noncomputable def oneCoreEdgeWeight (m d : ℕ) : ℝ :=
  1 / (4 * ((m : ℝ) + (d : ℝ)))

noncomputable def longBound0 (e : ℝ) : ℝ :=
  (2 : ℝ) / 3 + e * (e - 24) / ((e - 25) * (5 * e - 4))

noncomputable def longBound1 (e : ℝ) : ℝ :=
  (3 : ℝ) / 4 + e * (e - 21) / ((e - 22) * (5 * e - 4))

noncomputable def longBound2 (e : ℝ) : ℝ :=
  (3 : ℝ) / 4 + e * (e - 18) / ((e - 19) * (5 * e - 4))

theorem A3_original_formula (e : ℝ) (he : 1 < e) :
    A3 e = (5 * e - 4) / (2 * (e - 1)) := by
  unfold A3
  have h : e - 1 ≠ 0 := ne_of_gt (by linarith)
  field_simp [h]
  ring

theorem three_A3_bounds (e : ℝ) (he : 28 ≤ e) :
    (15 : ℝ) / 2 < 3 * A3 e ∧ 3 * A3 e < 8 := by
  have hden : 0 < e - 1 := by linarith
  have hinv : 1 / (e - 1) ≤ (1 : ℝ) / 27 := by
    apply (div_le_iff₀ hden).2
    norm_num
    nlinarith
  constructor
  · unfold A3
    have hpos : 0 < 3 * (1 / (2 * (e - 1))) := by positivity
    nlinarith
  · unfold A3
    have hterm : 3 * (1 / (2 * (e - 1))) ≤ (1 : ℝ) / 18 := by
      have hmul := mul_le_mul_of_nonneg_left hinv (by norm_num : 0 ≤ (3 : ℝ) / 2)
      have hrewrite : (3 : ℝ) * (1 / (2 * (e - 1))) =
          ((3 : ℝ) / 2) * (1 / (e - 1)) := by
        field_simp [ne_of_gt hden]
      rw [hrewrite]
      norm_num at hmul
      linarith
    nlinarith

theorem original_one_core_integer_gate
    (m d : ℕ) (e : ℝ) (he : 28 ≤ e) :
    (1 : ℝ) ≤ oneCoreK m d e ↔ 8 ≤ m + d := by
  have hb := three_A3_bounds e he
  have hden : 0 < 3 * A3 e := by linarith
  constructor
  · intro hk
    have hmul :
        3 * A3 e ≤ (m : ℝ) + (d : ℝ) := by
      unfold oneCoreK at hk
      simpa using (le_div_iff₀ hden).mp hk
    have hseven : (7 : ℝ) < (m : ℝ) + (d : ℝ) := by linarith
    have hnat : 7 < m + d := by exact_mod_cast hseven
    omega
  · intro hmd
    have hreal : (8 : ℝ) ≤ (m : ℝ) + (d : ℝ) := by exact_mod_cast hmd
    unfold oneCoreK
    apply (le_div_iff₀ hden).2
    linarith

theorem one_core_edge_weight_le_one32
    (m d : ℕ) (hmd : 8 ≤ m + d) :
    oneCoreEdgeWeight m d ≤ (1 : ℝ) / 32 := by
  have hreal : (8 : ℝ) ≤ (m : ℝ) + (d : ℝ) := by exact_mod_cast hmd
  have hden : 0 < 4 * ((m : ℝ) + (d : ℝ)) := by positivity
  unfold oneCoreEdgeWeight
  rw [div_le_iff₀ hden]
  norm_num
  nlinarith

theorem twenty_four_short_slots_le_three_quarters
    (x : Fin 24 → ℝ) (hx : ∀ i, x i ≤ (1 : ℝ) / 32) :
    (∑ i : Fin 24, x i) ≤ (3 : ℝ) / 4 := by
  calc
    (∑ i : Fin 24, x i) ≤ ∑ _i : Fin 24, (1 : ℝ) / 32 := by
      apply Finset.sum_le_sum
      intro i hi
      exact hx i
    _ = (3 : ℝ) / 4 := by norm_num

theorem three_actual_circle_reserves_are_additive
    (delta reserve : Fin 3 → ℝ)
    (h : ∀ i, delta i ≤ reserve i) :
    (∑ i : Fin 3, delta i) ≤ ∑ i : Fin 3, reserve i := by
  apply Finset.sum_le_sum
  intro i hi
  exact h i

theorem long_bound0_le (e : ℝ) (he : 28 ≤ e) :
    longBound0 e ≤ (16 : ℝ) / 17 := by
  have hD : 0 < (e - 25) * (5 * e - 4) :=
    mul_pos (by linarith) (by nlinarith)
  have hnum : 0 ≤ (e - 28) * (19 * e - 50) := by
    apply mul_nonneg
    · linarith
    · nlinarith
  have hfactor :
      14 * ((e - 25) * (5 * e - 4)) - 51 * e * (e - 24) =
        (e - 28) * (19 * e - 50) := by ring
  have hfrac :
      e * (e - 24) / ((e - 25) * (5 * e - 4)) ≤ (14 : ℝ) / 51 := by
    apply (div_le_iff₀ hD).2
    nlinarith
  unfold longBound0
  norm_num
  linarith

theorem long_bound1_le (e : ℝ) (he : 28 ≤ e) :
    longBound1 e ≤ (101 : ℝ) / 102 := by
  have hD : 0 < (e - 22) * (5 * e - 4) :=
    mul_pos (by linarith) (by nlinarith)
  have hnum : 0 ≤ (e - 28) * (41 * e - 154) := by
    apply mul_nonneg
    · linarith
    · nlinarith
  have hfactor :
      49 * ((e - 22) * (5 * e - 4)) - 204 * e * (e - 21) =
        (e - 28) * (41 * e - 154) := by ring
  have hfrac :
      e * (e - 21) / ((e - 22) * (5 * e - 4)) ≤ (49 : ℝ) / 204 := by
    apply (div_le_iff₀ hD).2
    nlinarith
  unfold longBound1
  norm_num
  linarith

theorem long_bound2_le (e : ℝ) (he : 28 ≤ e) :
    longBound2 e ≤ (101 : ℝ) / 102 := by
  have hD : 0 < (e - 19) * (5 * e - 4) :=
    mul_pos (by linarith) (by nlinarith)
  have hnum : 0 ≤ 41 * e ^ 2 - 1179 * e + 3724 := by
    have hfactor : 0 ≤ (e - 28) * (41 * e - 31) := by
      apply mul_nonneg
      · linarith
      · nlinarith
    nlinarith
  have hfactor :
      49 * ((e - 19) * (5 * e - 4)) - 204 * e * (e - 18) =
        41 * e ^ 2 - 1179 * e + 3724 := by ring
  have hfrac :
      e * (e - 18) / ((e - 19) * (5 * e - 4)) ≤ (49 : ℝ) / 204 := by
    apply (div_le_iff₀ hD).2
    nlinarith
  unfold longBound2
  norm_num
  linarith

end Narayanan56
