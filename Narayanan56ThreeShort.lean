import Mathlib

namespace Narayanan56

noncomputable def A3 (e : ℝ) : ℝ := (5 : ℝ) / 2 + 1 / (2 * (e - 1))

noncomputable def oneCoreK (m d : ℕ) (e : ℝ) : ℝ :=
  ((m : ℝ) + (d : ℝ)) / (3 * A3 e)

noncomputable def oneCoreEdgeWeight (m d : ℕ) : ℝ :=
  1 / (4 * ((m : ℝ) + (d : ℝ)))

noncomputable def longBound0 (e : ℝ) : ℝ :=
  (2 : ℝ) / 3 + (1 + 1 / (e - 25)) * e / (5 * e - 4)

noncomputable def longBound1 (e : ℝ) : ℝ :=
  (3 : ℝ) / 4 + (1 + 1 / (e - 22)) * e / (5 * e - 4)

noncomputable def longBound2 (e : ℝ) : ℝ :=
  (3 : ℝ) / 4 + (1 + 1 / (e - 19)) * e / (5 * e - 4)

theorem A3_original_formula (e : ℝ) (he : 1 < e) :
    A3 e = (5 * e - 4) / (2 * (e - 1)) := by
  unfold A3
  have h : e - 1 ≠ 0 := ne_of_gt (by linarith)
  field_simp [h]
  <;> ring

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
        <;> ring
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
  have hdiff :
      (16 : ℝ) / 17 - longBound0 e =
        ((e - 28) * (19 * e - 50)) /
          (51 * (e - 25) * (5 * e - 4)) := by
    unfold longBound0
    have h25 : -25 + e ≠ 0 := by linarith
    have h4 : -4 + e * 5 ≠ 0 := by nlinarith
    have hprod : 100 - e * 129 + e ^ 2 * 5 ≠ 0 := by
      have hfact : 100 - e * 129 + e ^ 2 * 5 = (e - 25) * (5 * e - 4) := by ring
      rw [hfact]
      exact mul_ne_zero (by linarith) (by nlinarith)
    field_simp [h25, h4, hprod]
    <;> ring_nf
  have hnum : 0 ≤ (e - 28) * (19 * e - 50) := by
    have h1 : 0 ≤ e - 28 := by linarith
    have h2 : 0 < 19 * e - 50 := by nlinarith
    exact mul_nonneg h1 (le_of_lt h2)
  have h25pos : 0 < e - 25 := by linarith
  have h4pos : 0 < 5 * e - 4 := by nlinarith
  have hden : 0 < 51 * (e - 25) * (5 * e - 4) := by positivity
  have hnonneg :
      0 ≤ ((e - 28) * (19 * e - 50)) /
        (51 * (e - 25) * (5 * e - 4)) :=
    div_nonneg hnum (le_of_lt hden)
  linarith

theorem long_bound1_le (e : ℝ) (he : 28 ≤ e) :
    longBound1 e ≤ (101 : ℝ) / 102 := by
  have hdiff :
      (101 : ℝ) / 102 - longBound1 e =
        ((e - 28) * (41 * e - 154)) /
          (204 * (e - 22) * (5 * e - 4)) := by
    unfold longBound1
    have h22 : -22 + e ≠ 0 := by linarith
    have h4 : -4 + e * 5 ≠ 0 := by nlinarith
    have hprod : 88 - e * 114 + e ^ 2 * 5 ≠ 0 := by
      have hfact : 88 - e * 114 + e ^ 2 * 5 = (e - 22) * (5 * e - 4) := by ring
      rw [hfact]
      exact mul_ne_zero (by linarith) (by nlinarith)
    field_simp [h22, h4, hprod]
    <;> ring_nf
  have hnum : 0 ≤ (e - 28) * (41 * e - 154) := by
    have h1 : 0 ≤ e - 28 := by linarith
    have h2 : 0 < 41 * e - 154 := by nlinarith
    exact mul_nonneg h1 (le_of_lt h2)
  have h22pos : 0 < e - 22 := by linarith
  have h4pos : 0 < 5 * e - 4 := by nlinarith
  have hden : 0 < 204 * (e - 22) * (5 * e - 4) := by positivity
  have hnonneg :
      0 ≤ ((e - 28) * (41 * e - 154)) /
        (204 * (e - 22) * (5 * e - 4)) :=
    div_nonneg hnum (le_of_lt hden)
  linarith

theorem long_bound2_le (e : ℝ) (he : 28 ≤ e) :
    longBound2 e ≤ (101 : ℝ) / 102 := by
  have hdiff :
      (101 : ℝ) / 102 - longBound2 e =
        (41 * e ^ 2 - 1179 * e + 3724) /
          (204 * (e - 19) * (5 * e - 4)) := by
    unfold longBound2
    have h19 : -19 + e ≠ 0 := by linarith
    have h4 : -4 + e * 5 ≠ 0 := by nlinarith
    have hprod : 76 - e * 99 + e ^ 2 * 5 ≠ 0 := by
      have hfact : 76 - e * 99 + e ^ 2 * 5 = (e - 19) * (5 * e - 4) := by ring
      rw [hfact]
      exact mul_ne_zero (by linarith) (by nlinarith)
    field_simp [h19, h4, hprod]
    <;> ring_nf
  have hnum : 0 ≤ 41 * e ^ 2 - 1179 * e + 3724 := by
    have hfactor : 0 ≤ (e - 28) * (41 * e - 31) := by
      apply mul_nonneg
      · linarith
      · nlinarith
    nlinarith
  have h19pos : 0 < e - 19 := by linarith
  have h4pos : 0 < 5 * e - 4 := by nlinarith
  have hden : 0 < 204 * (e - 19) * (5 * e - 4) := by positivity
  have hnonneg :
      0 ≤ (41 * e ^ 2 - 1179 * e + 3724) /
        (204 * (e - 19) * (5 * e - 4)) :=
    div_nonneg hnum (le_of_lt hden)
  linarith

end Narayanan56
