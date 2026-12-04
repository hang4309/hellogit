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

end Narayanan55TwoShort
