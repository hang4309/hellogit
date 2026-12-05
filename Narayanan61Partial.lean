import Mathlib

namespace Narayanan61Partial

noncomputable def A16 : ℝ := 6 / 5
noncomputable def beta16 : ℝ := 1 / 72
noncomputable def longBaseline16 : ℝ := 4 / 9
noncomputable def shortBaseline16 : ℝ := 2 / 9
noncomputable def alpha16 : ℝ := 2 / 3
noncomputable def completeColumn16 : ℝ := 26 / 27
noncomputable def shortSlotWeight16 : ℝ := 5 / 72

theorem e16_normalization :
    A16 = 2 / 3 + (16 : ℝ) / (2 * (16 - 1)) := by norm_num [A16]

theorem e16_raw_long_edge :
    beta16 = 1 / (4 * 15 * A16) := by norm_num [beta16,A16]

theorem e16_thirty_two_slots :
    longBaseline16 = 32 * beta16 := by norm_num [longBaseline16,beta16]

theorem e16_restoration_factor :
    alpha16 = 2 / 3 := by norm_num [alpha16]

theorem e16_complete_column :
    shortBaseline16 + (1 + alpha16) * longBaseline16 =
      completeColumn16 := by
  norm_num [shortBaseline16,alpha16,longBaseline16,completeColumn16]

theorem e16_column_margin :
    1 - completeColumn16 = (1 : ℝ) / 27 := by norm_num [completeColumn16]

theorem e16_column_strict :
    completeColumn16 < 1 := by norm_num [completeColumn16]

theorem e16_column_from_ledgers
    (C L Delta : ℝ)
    (hC : C ≤ shortBaseline16)
    (hL : L ≤ longBaseline16)
    (hDelta : Delta ≤ alpha16 * L) :
    C + L + Delta ≤ completeColumn16 := by
  have hfactor : 0 ≤ 1 + alpha16 := by norm_num [alpha16]
  have hmul := mul_le_mul_of_nonneg_left hL hfactor
  calc
    C + L + Delta ≤ shortBaseline16 + (1 + alpha16) * L := by nlinarith
    _ ≤ shortBaseline16 + (1 + alpha16) * longBaseline16 := by linarith
    _ = completeColumn16 := e16_complete_column

theorem e16_short_slot :
    shortSlotWeight16 = 1 / (12 * A16) := by norm_num [shortSlotWeight16,A16]

theorem e16_short_K_m3 :
    (7 : ℝ) / (3 * A16) = 35 / 18 := by norm_num [A16]

theorem e16_short_K_m4 :
    (8 : ℝ) / (3 * A16) = 20 / 9 := by norm_num [A16]

theorem e16_short_edge_cap :
    (1 : ℝ) / 28 < shortSlotWeight16 := by norm_num [shortSlotWeight16]

theorem e16_short_four_slots :
    4 * shortSlotWeight16 = (5 : ℝ) / 18 := by norm_num [shortSlotWeight16]

theorem e16_short_two_arrivals :
    2 * shortSlotWeight16 = (5 : ℝ) / 36 := by norm_num [shortSlotWeight16]

theorem e16_short_remaining_reserve :
    4 * shortSlotWeight16 - 2 * shortSlotWeight16 =
      (5 : ℝ) / 36 := by norm_num [shortSlotWeight16]

theorem e16_c7_mixed_exit_cap :
    (4 : ℝ) / 6 = 2 / 3 := by norm_num

theorem e16_m4_c5_mixed_exit_cap :
    (4 : ℝ) / 20 = 1 / 5 := by norm_num

theorem e16_m4_c6_ordinary_exit_cap :
    (4 : ℝ) / 36 = 1 / 9 := by norm_num

theorem e16_c5_m3_conservative_exit_cap :
    (6 : ℝ) / 16 = 3 / 8 := by norm_num

theorem e16_witness_K :
    (3 - (27 : ℝ) / 15) / A16 = 1 := by norm_num [A16]

theorem e16_witness_W :
    ((100 : ℝ) / (4 * 15)) / A16 = 25 / 18 := by norm_num [A16]

theorem e16_witness_f :
    beta16 / (25 / 18) = (1 : ℝ) / 100 := by norm_num [beta16]

theorem e16_witness_T10_loss :
    4 * ((1 : ℝ) / 100) = (1 : ℝ) / 25 := by norm_num

end Narayanan61Partial
