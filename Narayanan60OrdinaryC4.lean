import Mathlib

namespace Narayanan60OrdinaryC4

noncomputable def A18 : ℝ := 61 / 51
noncomputable def beta18 : ℝ := 3 / 244
noncomputable def longBaseline18 : ℝ := 27 / 61
noncomputable def shortBaseline18 : ℝ := 2 / 9
noncomputable def alpha18 : ℝ := 2 / 3
noncomputable def completeColumn18 : ℝ := 527 / 549
noncomputable def shortSlotWeight18 : ℝ := 17 / 244

theorem e18_normalization :
    A18 = 2 / 3 + (18 : ℝ) / (2 * (18 - 1)) := by
  norm_num [A18]

theorem e18_raw_long_edge :
    beta18 = 1 / (4 * (18 - 1) * A18) := by
  norm_num [beta18, A18]

theorem e18_thirty_six_long_slots :
    longBaseline18 = 36 * beta18 := by
  norm_num [longBaseline18, beta18]

theorem e18_restoration_factor :
    alpha18 = 2 / 3 := by
  norm_num [alpha18]

theorem e18_complete_column :
    shortBaseline18 + (1 + alpha18) * longBaseline18 =
      completeColumn18 := by
  norm_num [shortBaseline18, alpha18, longBaseline18, completeColumn18]

theorem e18_complete_column_margin :
    1 - completeColumn18 = (22 : ℝ) / 549 := by
  norm_num [completeColumn18]

theorem e18_complete_column_strict :
    completeColumn18 < 1 := by
  norm_num [completeColumn18]

theorem e18_column_from_actual_ledgers
    (C L Delta : ℝ)
    (hC : C ≤ shortBaseline18)
    (hL : L ≤ longBaseline18)
    (hDelta : Delta ≤ alpha18 * L) :
    C + L + Delta ≤ completeColumn18 := by
  have hfactor : 0 ≤ 1 + alpha18 := by norm_num [alpha18]
  have hmul := mul_le_mul_of_nonneg_left hL hfactor
  calc
    C + L + Delta ≤ shortBaseline18 + (1 + alpha18) * L := by
      nlinarith
    _ ≤ shortBaseline18 + (1 + alpha18) * longBaseline18 := by
      linarith
    _ = completeColumn18 := e18_complete_column

theorem e18_sixteen_is_twice_eight :
    (16 : ℝ) = 2 * 8 := by
  norm_num

theorem e18_all_core_g_zero_cap :
    (8 : ℝ) / 16 = 1 / 2 := by
  norm_num

theorem e18_all_core_g_positive_cap :
    (8 : ℝ) / 12 = 2 / 3 := by
  norm_num

theorem e18_single_D_twelve_exit_cap :
    (4 : ℝ) / 12 = 1 / 3 := by
  norm_num

theorem e18_single_D_twenty_exit_cap :
    (4 : ℝ) / 20 = 1 / 5 := by
  norm_num

theorem e18_c7_mixed_g_zero_cap :
    (4 : ℝ) / 12 = 1 / 3 := by
  norm_num

theorem e18_c7_ordinary_pair_g_zero_cap :
    (4 : ℝ) / 40 = 1 / 10 := by
  norm_num

theorem e18_c8_cap :
    (4 : ℝ) / 36 = 1 / 9 := by
  norm_num

theorem e18_c_le_five_m_ge_four_cap :
    (136 : ℝ) / (7 * 32) = 17 / 28 := by
  norm_num

theorem e18_m_four_c_six_cap :
    (136 : ℝ) / (7 * 44) = 34 / 77 := by
  norm_num

theorem e18_c_le_five_m_ge_four_below_universal :
    (17 : ℝ) / 28 < 2 / 3 := by
  norm_num

theorem e18_m_four_c_six_below_universal :
    (34 : ℝ) / 77 < 2 / 3 := by
  norm_num

theorem e18_short_slot_weight :
    shortSlotWeight18 = 1 / (12 * A18) := by
  norm_num [shortSlotWeight18, A18]

theorem e18_short_original_gate :
    (119 : ℝ) / 61 > 1 := by
  norm_num

theorem e18_short_edge_below_slot :
    (1 : ℝ) / 28 < shortSlotWeight18 := by
  norm_num [shortSlotWeight18]

theorem e18_four_missing_slots :
    4 * shortSlotWeight18 = (17 : ℝ) / 61 := by
  norm_num [shortSlotWeight18]

theorem e18_two_direction_increment :
    2 * shortSlotWeight18 = (17 : ℝ) / 122 := by
  norm_num [shortSlotWeight18]

theorem e18_short_receiver_reserve :
    4 * shortSlotWeight18 - 2 * shortSlotWeight18 =
      (17 : ℝ) / 122 := by
  norm_num [shortSlotWeight18]

theorem e18_g0_witness_normalization :
    (3 : ℝ) - (27 : ℝ) / 17 = (24 : ℝ) / 17 := by
  norm_num

theorem e18_g0_witness_original_K :
    ((3 : ℝ) - (27 : ℝ) / 17) / A18 = (72 : ℝ) / 61 := by
  norm_num [A18]

theorem e18_g0_witness_complete_W :
    ((106 : ℝ) / (4 * 17)) / A18 = (159 : ℝ) / 122 := by
  norm_num [A18]

theorem e18_g0_witness_edge_weight :
    beta18 / ((159 : ℝ) / 122) = (1 : ℝ) / 106 := by
  norm_num [beta18]

theorem e18_g0_witness_positive_loss :
    4 * ((1 : ℝ) / 106) = (2 : ℝ) / 53 := by
  norm_num

end Narayanan60OrdinaryC4
