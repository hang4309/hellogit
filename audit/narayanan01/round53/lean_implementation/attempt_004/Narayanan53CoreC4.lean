import Narayanan52MixedProfiles

/-!
# R53: one-core C4 finite weights and real parameter arithmetic

The public contracts concern finite weighted columns and scalar inequalities.
Their graph interpretation and the arbitrary-n conjecture remain outside this
module. The unchanged R52 shared missing-slot theorem supplies the Type A
algebra; this module introduces only the specified Type B and long-column work.
-/

namespace Narayanan53CoreC4

open scoped BigOperators

noncomputable def Phi (x : ℝ) : ℝ :=
  (2 / 3 : ℝ) + x / (2 * (x - 1))

noncomputable def typeBOriginalK (x : ℝ) (m d : ℕ) : ℝ :=
  max 0 ((m : ℝ) - (4 * (m : ℝ) - 6 - (d : ℝ)) / 3) / Phi x

noncomputable def typeBNormalizer
    (x : ℝ) (m d t : ℕ) (j : Fin 4) : ℝ :=
  if j = 0 then
    ((d : ℝ) + (t : ℝ) + 8) / (6 * Phi x)
  else if j = 1 then
    (m : ℝ) / Phi x
  else if j = 2 then
    ((m : ℝ) + 2 + (d : ℝ)) / (3 * Phi x)
  else
    ((m : ℝ) + 4) / (3 * Phi x)

def typeBSlots {I : Type*} [DecidableEq I]
    (B : Fin 4 → Finset I) : Finset I :=
  (Finset.univ : Finset (Fin 4)).biUnion B

noncomputable def typeBShortBaseline (m d t : ℕ) : ℝ :=
  1 / ((d : ℝ) + (t : ℝ) + 8) +
  1 / (6 * (m : ℝ)) +
  1 / (2 * ((m : ℝ) + 2 + (d : ℝ))) +
  1 / (2 * ((m : ℝ) + 4))

noncomputable def actualLongK (x : ℝ) : ℝ :=
  18 * (x - 11) / (7 * x - 4)

noncomputable def ordinaryAlpha (x : ℝ) : ℝ :=
  7 / (x - 22)

noncomputable def completeColumnBound (x : ℝ) : ℝ :=
  (14 / 45 : ℝ) + x * (x - 15) / (6 * (x - 22) * (x - 11))

noncomputable def completeColumnMargin (x : ℝ) : ℝ :=
  (47 * x ^ 2 - 1821 * x + 15004) /
    (90 * (x - 22) * (x - 11))

private theorem phi_facts (x : ℝ) (hx : 28 ≤ x) :
    Phi x = (7 * x - 4) / (6 * (x - 1)) ∧
    (7 / 6 : ℝ) < Phi x ∧ Phi x ≤ (32 / 27 : ℝ) ∧ 0 < Phi x := by
  have hx1 : 0 < x - 1 := by linarith
  have hidentity : Phi x = (7 * x - 4) / (6 * (x - 1)) := by
    unfold Phi
    field_simp (disch := linarith)
    ring
  have hsplit : Phi x = (7 / 6 : ℝ) + 1 / (2 * (x - 1)) := by
    unfold Phi
    field_simp (disch := linarith)
    ring
  have hlower : (7 / 6 : ℝ) < Phi x := by
    rw [hsplit]
    have : 0 < 1 / (2 * (x - 1)) := div_pos (by norm_num) (by positivity)
    linarith
  have hupper : Phi x ≤ (32 / 27 : ℝ) := by
    have hfrac : x / (2 * (x - 1)) ≤ (14 / 27 : ℝ) := by
      apply (div_le_iff₀ (by positivity : 0 < 2 * (x - 1))).mpr
      nlinarith
    unfold Phi
    linarith
  exact ⟨hidentity, hlower, hupper, by linarith⟩

private theorem raw_budget_identity (x : ℝ) (hx : 28 ≤ x) :
    2 / (3 * Phi x) + x / (2 * (x - 1) * Phi x) = 1 := by
  rw [(phi_facts x hx).1]
  field_simp (disch := linarith)
  ring

theorem typeB_original_gate_nat
    (x : ℝ) (m d : ℕ)
    (hx : 28 ≤ x)
    (hm : 3 ≤ m) :
    (1 ≤ typeBOriginalK x m d ↔ m - 2 ≤ d) := by
  obtain ⟨_, hPhiLower, hPhiUpper, hPhiPos⟩ := phi_facts x hx
  constructor
  · intro hgate
    unfold typeBOriginalK at hgate
    have hmax : Phi x ≤
        max 0 ((m : ℝ) - (4 * (m : ℝ) - 6 - (d : ℝ)) / 3) := by
      simpa using (le_div_iff₀ hPhiPos).mp hgate
    have hnum : Phi x ≤ (m : ℝ) - (4 * (m : ℝ) - 6 - (d : ℝ)) / 3 := by
      rcases le_max_iff.mp hmax with hzero | hnum
      · linarith
      · exact hnum
    have hreal : (m : ℝ) < (d : ℝ) + 3 := by linarith
    have hnat : m < d + 3 := by exact_mod_cast hreal
    omega
  · intro hgate
    have hnat : m ≤ d + 2 := by omega
    have hreal : (m : ℝ) ≤ (d : ℝ) + 2 := by exact_mod_cast hnat
    unfold typeBOriginalK
    apply (le_div_iff₀ hPhiPos).mpr
    have hmax := le_max_right (0 : ℝ)
      ((m : ℝ) - (4 * (m : ℝ) - 6 - (d : ℝ)) / 3)
    nlinarith

theorem one_core_long_original_gate
    (x ell m r : ℝ)
    (hx : 28 ≤ x)
    (hell : x - 1 ≤ ell)
    (hm : 3 ≤ m)
    (hr0 : 0 ≤ r)
    (hr30 : r ≤ 30) :
    actualLongK x ≤ max 0 (m - r / ell) / Phi x := by
  obtain ⟨hPhi, _, _, hPhiPos⟩ := phi_facts x hx
  have hx1 : 0 < x - 1 := by linarith
  have hellpos : 0 < ell := lt_of_lt_of_le hx1 hell
  have hratio : r / ell ≤ 30 / (x - 1) := by
    calc
      r / ell ≤ 30 / ell := div_le_div_of_nonneg_right hr30 hellpos.le
      _ ≤ 30 / (x - 1) := div_le_div_of_nonneg_left (by norm_num) hx1 hell
  have hnum : 3 - 30 / (x - 1) ≤ max 0 (m - r / ell) := by
    have : 3 - 30 / (x - 1) ≤ m - r / ell := by linarith
    exact this.trans (le_max_right _ _)
  calc
    actualLongK x = (3 - 30 / (x - 1)) / Phi x := by
      rw [hPhi]
      unfold actualLongK
      field_simp (disch := linarith)
      ring
    _ ≤ max 0 (m - r / ell) / Phi x :=
      div_le_div_of_nonneg_right hnum hPhiPos.le

theorem one_core_parameter_certificate
    (x : ℝ) (hx : 28 ≤ x) :
    Phi x = (7 * x - 4) / (6 * (x - 1)) ∧
    (7 / 6 : ℝ) < Phi x ∧
    Phi x ≤ (32 / 27 : ℝ) ∧
    0 < x - 22 ∧
    0 < x - 11 ∧
    1 < actualLongK x ∧
    0 ≤ ordinaryAlpha x ∧
    1 - completeColumnBound x = completeColumnMargin x ∧
    (77 / 85 : ℝ) - completeColumnBound x =
      (x - 28) * (131 * x - 1573) /
        (306 * (x - 22) * (x - 11)) ∧
    (8 / 85 : ℝ) ≤ completeColumnMargin x ∧
    completeColumnBound x ≤ (77 / 85 : ℝ) ∧
    completeColumnBound x < 1 := by
  obtain ⟨hPhi, hPhiLower, hPhiUpper, _⟩ := phi_facts x hx
  have hx22 : 0 < x - 22 := by linarith
  have hx11 : 0 < x - 11 := by linarith
  have hden : 0 < 7 * x - 4 := by linarith
  have hk : 1 < actualLongK x := by
    exact (lt_div_iff₀ hden).mpr (by nlinarith)
  have ha : 0 ≤ ordinaryAlpha x := div_nonneg (by norm_num) hx22.le
  have hmargin : 1 - completeColumnBound x = completeColumnMargin x := by
    unfold completeColumnBound completeColumnMargin
    field_simp (disch := linarith)
    ring
  have hcomparison : (77 / 85 : ℝ) - completeColumnBound x =
      (x - 28) * (131 * x - 1573) /
        (306 * (x - 22) * (x - 11)) := by
    unfold completeColumnBound
    field_simp (disch := linarith)
    ring
  have hbound : completeColumnBound x ≤ (77 / 85 : ℝ) := by
    have hnonnegative : 0 ≤
        (x - 28) * (131 * x - 1573) /
          (306 * (x - 22) * (x - 11)) := by
      apply div_nonneg
      · exact mul_nonneg (by linarith) (by linarith)
      · positivity
    linarith
  exact ⟨hPhi, hPhiLower, hPhiUpper, hx22, hx11, hk, ha,
    hmargin, hcomparison, by linarith, hbound, by linarith⟩

end Narayanan53CoreC4
