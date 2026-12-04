import Mathlib

namespace Narayanan59OrdinaryC4

noncomputable def A20 : ℝ := 68 / 57
noncomputable def beta20 : ℝ := 3 / 272
noncomputable def longBaseline20 : ℝ := 15 / 34
noncomputable def shortBaseline20 : ℝ := 2 / 9
noncomputable def alpha20 : ℝ := 4 / 7
noncomputable def completeColumn20 : ℝ := 1961 / 2142
noncomputable def shortSlotWeight20 : ℝ := 19 / 272

theorem e20_normalization :
    A20 = 2 / 3 + (20 : ℝ) / (2 * (20 - 1)) := by
  norm_num [A20]

theorem e20_raw_long_edge :
    beta20 = 1 / (4 * (20 - 1) * A20) := by
  norm_num [beta20, A20]

theorem e20_forty_long_slots :
    longBaseline20 = 40 * beta20 := by
  norm_num [longBaseline20, beta20]

theorem e20_short_baseline :
    shortBaseline20 = 2 / 9 := by
  norm_num [shortBaseline20]

theorem e20_restoration_factor :
    alpha20 = 4 / 7 := by
  norm_num [alpha20]

theorem e20_complete_column :
    shortBaseline20 + (1 + alpha20) * longBaseline20 =
      completeColumn20 := by
  norm_num [shortBaseline20, alpha20, longBaseline20, completeColumn20]

theorem e20_complete_column_margin :
    1 - completeColumn20 = (181 : ℝ) / 2142 := by
  norm_num [completeColumn20]

theorem e20_complete_column_strict :
    completeColumn20 < 1 := by
  norm_num [completeColumn20]

theorem e20_column_from_actual_ledgers
    (C L Delta : ℝ)
    (hC : C ≤ shortBaseline20)
    (hL : L ≤ longBaseline20)
    (hDelta : Delta ≤ alpha20 * L) :
    C + L + Delta ≤ completeColumn20 := by
  have hfactor : 0 ≤ 1 + alpha20 := by norm_num [alpha20]
  have hmul := mul_le_mul_of_nonneg_left hL hfactor
  calc
    C + L + Delta ≤ shortBaseline20 + (1 + alpha20) * L := by
      nlinarith
    _ ≤ shortBaseline20 + (1 + alpha20) * longBaseline20 := by
      linarith
    _ = completeColumn20 := e20_complete_column

theorem e20_looser_column_bound :
    shortBaseline20 + (1 + alpha20) * (10 / 21 : ℝ) =
      (428 : ℝ) / 441 := by
  norm_num [shortBaseline20, alpha20]

theorem e20_looser_column_strict :
    (428 : ℝ) / 441 < 1 := by
  norm_num

theorem e20_kappa_below_one :
    (63 : ℝ) / 68 < 1 := by
  norm_num

theorem e20_short_slot_weight :
    shortSlotWeight20 = 1 / (12 * A20) := by
  norm_num [shortSlotWeight20, A20]

theorem e20_short_edge_below_slot :
    (1 : ℝ) / 28 ≤ shortSlotWeight20 := by
  norm_num [shortSlotWeight20]

theorem e20_short_original_gate :
    (133 : ℝ) / 68 > 1 := by
  norm_num

theorem e20_short_core_receiver_spare :
    2 * shortSlotWeight20 = (19 : ℝ) / 136 := by
  norm_num [shortSlotWeight20]

/-- c<=5: g>=4 and ell<=4*m*f over 4*m*g exits. -/
theorem cap_core_le_five
    (m g : ℕ) (ell f : ℝ)
    (hm : 3 ≤ m) (hg : 4 ≤ g) (hf : 0 ≤ f)
    (hell : ell ≤ 4 * (m : ℝ) * f) :
    ell / (4 * (m : ℝ) * (g : ℝ)) ≤ f / 4 := by
  have hmR : (0 : ℝ) < (m : ℝ) := by exact_mod_cast (by omega : 0 < m)
  have hgR : (4 : ℝ) ≤ (g : ℝ) := by exact_mod_cast hg
  have hden : 0 < 4 * (m : ℝ) * (g : ℝ) := by positivity
  apply (div_le_iff₀ hden).2
  have hprod : 4 * (m : ℝ) * f ≤ (g : ℝ) * (m : ℝ) * f := by
    have hmg := mul_le_mul_of_nonneg_left hgR (Nat.cast_nonneg m)
    have hmgf := mul_le_mul_of_nonneg_right hmg hf
    nlinarith
  nlinarith

/-- c=8: eleven ordinary roots, four outputs per root, one active D. -/
theorem cap_core_eight :
    (4 : ℝ) / 44 = 1 / 11 := by
  norm_num

/-- c=7,g>=1: one D and twelve exits per good root. -/
theorem cap_seven_core_positive_g
    (g : ℕ) (ell f : ℝ)
    (hg : 1 ≤ g) (hf : 0 ≤ f)
    (hell : ell ≤ 4 * f) :
    ell / (12 * (g : ℝ)) ≤ f / 3 := by
  have hgR : (1 : ℝ) ≤ (g : ℝ) := by exact_mod_cast hg
  have hden : 0 < 12 * (g : ℝ) := by positivity
  apply (div_le_iff₀ hden).2
  have hprod : 4 * f ≤ 4 * (g : ℝ) * f := by
    have hmul := mul_le_mul_of_nonneg_left hgR (by positivity : 0 ≤ 4 * f)
    nlinarith
  nlinarith

/-- c=7,g=0, mixed pair: twenty safe exits. -/
theorem cap_seven_core_zero_mixed :
    (4 : ℝ) / 20 = 1 / 5 := by
  norm_num

/-- c=7,g=0, ordinary pair: forty-eight safe exits. -/
theorem cap_seven_core_zero_ordinary :
    (4 : ℝ) / 48 = 1 / 12 := by
  norm_num

/-- c=6,m=4: one D and at least sixteen old exits. -/
theorem cap_six_core_m_four :
    (4 : ℝ) / 16 = 1 / 4 := by
  norm_num

/-- c=6,m=3, one active D: twelve old exits. -/
theorem cap_six_core_single_D :
    (4 : ℝ) / 12 = 1 / 3 := by
  norm_num

/-- c=6,m=3, two D and g>=2: twenty-four old exits. -/
theorem cap_six_core_two_D_g_two :
    (8 : ℝ) / 24 = 1 / 3 := by
  norm_num

/-- c=6,m=3, two D and g=1: twelve old exits plus one two-direction port. -/
theorem cap_six_core_two_D_g_one :
    (8 : ℝ) / 14 = 4 / 7 := by
  norm_num

theorem e20_two_D_loss_bound
    (f ell1 ell2 : ℝ)
    (hD1 : ell1 ≤ 4 * f)
    (hD2 : ell2 ≤ 4 * f) :
    ell1 + ell2 ≤ 8 * f := by
  linarith

theorem e20_fourteen_exit_restoration
    (f increment : ℝ)
    (hf : 0 ≤ f)
    (h : increment ≤ (8 * f) / 14) :
    increment ≤ (4 : ℝ) / 7 * f := by
  have hden : (8 : ℝ) / 14 = (4 : ℝ) / 7 := by norm_num
  rw [hden] at h
  nlinarith

end Narayanan59OrdinaryC4
