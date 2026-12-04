private theorem complete_bound_ceilings (x : ℝ) (hx : 28 ≤ x) :
    ∀ j : Fin 3, completeBound x j ≤ completeCeiling j := by
  have hx25 : 0 < x - 25 := by linarith
  have hx22 : 0 < x - 22 := by linarith
  have hx19 : 0 < x - 19 := by linarith
  have hx13 : 0 < x - 13 := by linarith
  have hx11 : 0 < x - 11 := by linarith
  have hx328 : 0 < 3 * x - 28 := by linarith
  have hxD : 0 < 11 * x - 8 := by linarith
  have hx28 : 0 ≤ x - 28 := by linarith
  have hzero : (4 / 9 : ℝ) +
      x * (x - 24) / (6 * (x - 25) * (x - 13)) ≤ 116 / 135 := by
    have hfrac : x * (x - 24) / (6 * (x - 25) * (x - 13)) ≤
        (56 / 135 : ℝ) := by
      apply (div_le_iff₀ (by positivity : 0 < 6 * (x - 25) * (x - 13))).mpr
      have hp : 0 ≤ (x - 28) * (67 * x - 1300) :=
        mul_nonneg hx28 (by linarith)
      nlinarith
    linarith
  have hone : (1 / 2 : ℝ) +
      x * (x - 21) / (6 * (x - 22) * (x - 11)) ≤ 251 / 306 := by
    have hfrac : x * (x - 21) / (6 * (x - 22) * (x - 11)) ≤
        (49 / 153 : ℝ) := by
      apply (div_le_iff₀ (by positivity : 0 < 6 * (x - 22) * (x - 11))).mpr
      have hp : 0 ≤ (x - 28) * (47 * x - 847) :=
        mul_nonneg hx28 (by linarith)
      nlinarith
    linarith
  have htwo : 8 * (x - 1) / (11 * x - 8) +
      x * (x - 18) / (2 * (x - 19) * (3 * x - 28)) ≤ (449 / 450 : ℝ) := by
    have hpoly : 0 ≤ 1542 * x ^ 2 - 24265 * x - 152 := by
      nlinarith [sq_nonneg (x - 28)]
    have hid : (449 / 450 : ℝ) -
        (8 * (x - 1) / (11 * x - 8) +
          x * (x - 18) / (2 * (x - 19) * (3 * x - 28))) =
        (x - 28) * (1542 * x ^ 2 - 24265 * x - 152) /
          (450 * (x - 19) * (3 * x - 28) * (11 * x - 8)) := by
      field_simp (disch := linarith)
      <;> ring
    have hdiff : 0 ≤ (449 / 450 : ℝ) -
        (8 * (x - 1) / (11 * x - 8) +
          x * (x - 18) / (2 * (x - 19) * (3 * x - 28))) := by
      rw [hid]
      exact div_nonneg (mul_nonneg hx28 hpoly) (by positivity)
    linarith
  intro j
  fin_cases j
  · simpa [completeBound, completeCeiling] using hzero
  · simpa [completeBound, completeCeiling] using hone
  · simpa [completeBound, completeCeiling] using htwo

theorem parameter_certificate (x : ℝ) (hx : 28 ≤ x) :
    Phi x = (11 * x - 8) / (6 * (x - 1)) ∧
    (11 / 6 : ℝ) < Phi x ∧ Phi x ≤ (50 / 27 : ℝ) ∧
    0 < Phi x ∧
    16 / (12 * Phi x) + longRawMass x = 1 ∧
    (∀ j : Fin 3, 0 < longK x j ∧ 0 ≤ longAlpha x j ∧
      completeBound x j ≤ completeCeiling j ∧ completeCeiling j < 1) ∧
    1 < longK x 1 ∧ 1 + longAlpha x 2 < longK x 2 := by
  obtain ⟨hPhi, hPhiLo, hPhiHi, hPhiPos⟩ := phi_facts x hx
  have hx1 : 0 < x - 1 := by linarith
  have hxD : 0 < 11 * x - 8 := by linarith
  have hx25 : 0 < x - 25 := by linarith
  have hx22 : 0 < x - 22 := by linarith
  have hx19 : 0 < x - 19 := by linarith
  have hmass : 16 / (12 * Phi x) + longRawMass x = 1 := by
    unfold longRawMass
    rw [hPhi]
    field_simp (disch := linarith)
    <;> ring
  have hpositive : ∀ j : Fin 3, 0 < longK x j ∧ 0 ≤ longAlpha x j := by
    intro j
    fin_cases j
    · simp only [longK, longAlpha, ↓reduceIte]
      exact ⟨div_pos (by linarith) hxD, div_nonneg (by norm_num) hx25.le⟩
    · norm_num only [longK, longAlpha, Fin.reduceEq, ↓reduceIte]
      exact ⟨div_pos (by linarith) hxD, div_nonneg (by norm_num) hx22.le⟩
    · norm_num only [longK, longAlpha, Fin.reduceEq, ↓reduceIte]
      exact ⟨div_pos (by linarith) hxD, div_nonneg (by norm_num) hx19.le⟩
  have huniform : ∀ j : Fin 3, 0 < longK x j ∧ 0 ≤ longAlpha x j ∧
      completeBound x j ≤ completeCeiling j ∧ completeCeiling j < 1 := by
    intro j
    refine ⟨(hpositive j).1, (hpositive j).2, complete_bound_ceilings x hx j, ?_⟩
    fin_cases j <;> norm_num [completeCeiling]
  have hKone : 1 < longK x 1 := by
    norm_num only [longK, Fin.reduceEq, ↓reduceIte]
    apply (lt_div_iff₀ hxD).mpr
    nlinarith
  have hKtwo : 1 + longAlpha x 2 < longK x 2 := by
    norm_num only [longK, longAlpha, Fin.reduceEq, ↓reduceIte]
    apply (lt_div_iff₀ hxD).mpr
    have hratio : 1 + 1 / (x - 19) = (x - 18) / (x - 19) := by
      field_simp (disch := linarith)
      <;> ring
    rw [hratio]
    rw [div_mul_eq_mul_div]
    apply (div_lt_iff₀ hx19).mpr
    nlinarith [sq_nonneg (x - 28)]
  exact ⟨hPhi, hPhiLo, hPhiHi, hPhiPos, hmass, huniform, hKone, hKtwo⟩

theorem double_channel_positive
    (x H : ℝ) (hx : 28 ≤ x) (hH : H ≤ 1)
    (hlower : (31 / 84 : ℝ) + (x - 8) / (6 * (x - 4)) ≤ H) :
    (1 / 2 : ℝ) < H ∧
    0 < Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2) ∧
    Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2) ≤ (1 / 2 : ℝ) ∧
    0 < Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2) / 7 ∧
    (1 / 14 : ℝ) <
      (1 + Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2)) / 14 ∧
    (1 + Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2)) / 14 ≤
      (3 / 28 : ℝ) := by
  have hx4 : 0 < x - 4 := by linarith
  have hfrac : (5 / 36 : ℝ) ≤ (x - 8) / (6 * (x - 4)) := by
    apply (le_div_iff₀ (by positivity : 0 < 6 * (x - 4))).mpr
    nlinarith
  have hHhalf : (1 / 2 : ℝ) < H := by linarith
  have hHpos : 0 < H := by linarith
  have hpos : 0 < Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2) := by
    unfold Narayanan50CoupledRestoration.withdrawalFraction
    rw [if_neg (ne_of_gt hHpos)]
    rw [max_eq_right (by linarith : 0 ≤ H + (1 / 2 : ℝ) - 1)]
    exact div_pos (by linarith) hHpos
  have hupper : Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2) ≤
      (1 / 2 : ℝ) :=
    (Narayanan50CoupledRestoration.withdrawal_fraction_contract H (1 / 2)
      hHpos.le hH (by norm_num) (by norm_num)).2.1
  refine ⟨hHhalf, hpos, hupper, ?_, ?_, ?_⟩ <;> linarith

