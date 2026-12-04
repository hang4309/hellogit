import Mathlib

namespace Narayanan58OrdinaryC4

noncomputable def e22LongK : ℝ := 27 / 25
noncomputable def e22LongBaseline : ℝ := 11 / 27
noncomputable def e22ShortBaseline : ℝ := 2 / 9
noncomputable def e22WorstColumn : ℝ := 5 / 6

theorem e22_long_gate :
    1 < e22LongK := by
  norm_num [e22LongK]

theorem e22_long_baseline :
    e22LongBaseline = (22 : ℝ) / (6 * (22 - 13)) := by
  norm_num [e22LongBaseline]

theorem e22_complete_column :
    e22ShortBaseline + (1 + (1 : ℝ) / 2) * e22LongBaseline =
      e22WorstColumn := by
  norm_num [e22ShortBaseline, e22LongBaseline, e22WorstColumn]

theorem e22_complete_column_margin :
    1 - e22WorstColumn = (1 : ℝ) / 6 := by
  norm_num [e22WorstColumn]

theorem e22_column_from_actual_ledgers
    (C L Delta : ℝ)
    (hC : C ≤ e22ShortBaseline)
    (hL : L ≤ e22LongBaseline)
    (hDelta : Delta ≤ L / 2) :
    C + L + Delta ≤ e22WorstColumn := by
  calc
    C + L + Delta ≤ e22ShortBaseline + L + L / 2 := by linarith
    _ ≤ e22ShortBaseline + e22LongBaseline +
          e22LongBaseline / 2 := by
      nlinarith
    _ = e22WorstColumn := by
      norm_num [e22ShortBaseline, e22LongBaseline, e22WorstColumn]

/-- c<=6: at most 4*m*g actual ordinary-root exits and ell<=4*m*f,
    with g>=3, so every equal-share increment is at most f/3. -/
theorem row_cap_core_count_le_six
    (m g : ℕ) (ell f : ℝ)
    (hm : 3 ≤ m) (hg : 3 ≤ g) (hf : 0 ≤ f)
    (hell : ell ≤ 4 * (m : ℝ) * f) :
    ell / (4 * (m : ℝ) * (g : ℝ)) ≤ f / 3 := by
  have hmpos : 0 < (m : ℝ) := by exact_mod_cast (by omega : 0 < m)
  have hgpos : 0 < (g : ℝ) := by exact_mod_cast (by omega : 0 < g)
  have hgR : (3 : ℝ) <= (g : ℝ) := by exact_mod_cast hg
  have hden : 0 < 4 * (m : ℝ) * (g : ℝ) := by positivity
  apply (div_le_iff₀ hden).2
  have hprod : 3 * (m : ℝ) * f <= (g : ℝ) * (m : ℝ) * f := by
    have hmg := mul_le_mul_of_nonneg_left hgR (Nat.cast_nonneg m)
    have hmgf := mul_le_mul_of_nonneg_right hmg hf
    nlinarith
  nlinarith

/-- c=7, g>=1: only one borrowed pair can reach a pool, so ell<=4*f.
    The 12*g original exits give at most f/(3*g)<=f/3 per exit. -/
theorem row_cap_seven_core_positive_g
    (g : ℕ) (ell f : ℝ)
    (hg : 1 ≤ g) (hf : 0 ≤ f)
    (hell : ell ≤ 4 * f) :
    ell / (12 * (g : ℝ)) ≤ f / 3 := by
  have hgpos : 0 < (g : ℝ) := by exact_mod_cast (by omega : 0 < g)
  have hgR : (1 : ℝ) <= (g : ℝ) := by exact_mod_cast hg
  have hden : 0 < 12 * (g : ℝ) := by positivity
  apply (div_le_iff₀ hden).2
  have hprod : 4 * f <= 4 * (g : ℝ) * f := by
    have hmul := mul_le_mul_of_nonneg_left hgR (by positivity : 0 <= 4 * f)
    nlinarith
  nlinarith

/-- c=8: the unique ordinary pair supplies 13*4 actual exits. -/
theorem row_cap_eight_core :
    (4 : ℝ) / 52 = 1 / 13 := by
  norm_num

/-- c=7, g=0, ordinary-ordinary p: all 14 ordinary roots supply
    14*4 actual exits. -/
theorem row_cap_seven_core_ordinary_pair :
    (4 : ℝ) / 56 = 1 / 14 := by
  norm_num

/-- c=7, g=0, mixed p: each actual pool root supplies eight safe exits.
    With r distinct pool roots and ell<=4*f, each exit receives <=f/2. -/
theorem row_cap_seven_core_mixed_pair
    (r : ℕ) (ell f : ℝ)
    (hr : 1 ≤ r) (hf : 0 ≤ f)
    (hell : ell ≤ 4 * f) :
    ell / (8 * (r : ℝ)) ≤ f / 2 := by
  have hrpos : 0 < (r : ℝ) := by exact_mod_cast (by omega : 0 < r)
  have hrR : (1 : ℝ) <= (r : ℝ) := by exact_mod_cast hr
  have hden : 0 < 8 * (r : ℝ) := by positivity
  apply (div_le_iff₀ hden).2
  have hprod : 4 * f <= 4 * (r : ℝ) * f := by
    have hmul := mul_le_mul_of_nonneg_left hrR (by positivity : 0 <= 4 * f)
    nlinarith
  nlinarith

/-- The R52 short-channel local gate remains strict at e=22. -/
theorem e22_short_original_gate (m : ℕ) (hm : 3 ≤ m) :
    (m : ℝ) + 4 > 3 * (25 / 21 : ℝ) := by
  have hmR : (3 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
  norm_num
  linarith

theorem e22_short_edge_fits_missing_slot (m : ℕ) (hm : 3 ≤ m) :
    1 / (4 * ((m : ℝ) + 4)) ≤ 1 / (12 * (25 / 21 : ℝ)) := by
  have hmR : (3 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
  have hleft : 0 < 4 * ((m : ℝ) + 4) := by positivity
  have hright : 0 < 12 * (25 / 21 : ℝ) := by positivity
  apply (div_le_iff₀ hleft).2
  norm_num
  nlinarith

end Narayanan58OrdinaryC4
