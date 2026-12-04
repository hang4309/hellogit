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

private theorem typeB_sum {I : Type*} [DecidableEq I]
    (B : Fin 4 → Finset I) (f : I → ℝ)
    (hdisjoint : ∀ j k : Fin 4, j ≠ k → Disjoint (B j) (B k)) :
    (∑ i ∈ typeBSlots B, f i) =
      (∑ i ∈ B 0, f i) + (∑ i ∈ B 1, f i) +
      (∑ i ∈ B 2, f i) + (∑ i ∈ B 3, f i) := by
  unfold typeBSlots
  rw [Finset.sum_biUnion (fun j _ k _ hjk => hdisjoint j k hjk)]
  exact Fin.sum_univ_four _

theorem typeB_complete_column
    {I : Type*} [DecidableEq I]
    (Q : Finset I) (B : Fin 4 → Finset I)
    (w W δ : I → ℝ) (x : ℝ) (m d t : ℕ)
    (hx : 28 ≤ x)
    (hm : 3 ≤ m)
    (hgate : 1 ≤ typeBOriginalK x m d)
    (hsub : ∀ j : Fin 4, B j ⊆ Q)
    (hdisjoint : ∀ j k : Fin 4, j ≠ k → Disjoint (B j) (B k))
    (hcard : ∀ j : Fin 4, (B j).card = 2)
    (hw : ∀ i ∈ Q, 0 ≤ w i)
    (hwshort : ∀ j : Fin 4, ∀ i ∈ B j,
      w i = 1 / (12 * Phi x))
    (hWshort : ∀ j : Fin 4, ∀ i ∈ B j,
      W i = typeBNormalizer x m d t j)
    (hWrest : ∀ i ∈ Q \ typeBSlots B, 1 ≤ W i)
    (hrawrest :
      Narayanan52MixedProfiles.rawMass (Q \ typeBSlots B) w ≤
        x / (2 * (x - 1) * Phi x))
    (hδ : ∀ i ∈ Q, 0 ≤ δ i)
    (hδzero : ∀ i ∈ Q, i ∉ B 0 → δ i = 0)
    (hδcap : ∀ i ∈ B 0, δ i ≤ 2 * (w i / W i)) :
    Narayanan51ShiftedRoot.normalizedLoad (typeBSlots B) w W =
      typeBShortBaseline m d t ∧
    Narayanan52MixedProfiles.rawMass (typeBSlots B) w =
      2 / (3 * Phi x) ∧
    Narayanan51ShiftedRoot.normalizedLoad (typeBSlots B) w W ≤
      (9 / 28 : ℝ) ∧
    Narayanan51ShiftedRoot.addedLoad Q δ ≤
      2 / ((d : ℝ) + (t : ℝ) + 8) ∧
    Narayanan51ShiftedRoot.normalizedLoad (typeBSlots B) w W +
        Narayanan51ShiftedRoot.addedLoad Q δ ≤
      (137 / 252 : ℝ) ∧
    Narayanan51ShiftedRoot.normalizedLoad (typeBSlots B) w W +
        Narayanan51ShiftedRoot.addedLoad Q δ ≤
      Narayanan52MixedProfiles.rawMass (typeBSlots B) w -
        (19 / 1008 : ℝ) ∧
    Narayanan51ShiftedRoot.addedLoad Q δ ≤
      Narayanan52MixedProfiles.normalSlack (typeBSlots B) w W -
        (19 / 1008 : ℝ) ∧
    Narayanan52MixedProfiles.rawMass Q w ≤ 1 ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q δ ≤
      1 - (19 / 1008 : ℝ) := by
  obtain ⟨_, _, hPhiUpper, hPhiPos⟩ := phi_facts x hx
  have hmR : (3 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
  have hdNat : 1 ≤ d := by
    have hqual := (typeB_original_gate_nat x m d hx hm).mp hgate
    omega
  have hdR : (1 : ℝ) ≤ (d : ℝ) := by exact_mod_cast hdNat
  have htR : (0 : ℝ) ≤ (t : ℝ) := Nat.cast_nonneg t
  have hSQ : typeBSlots B ⊆ Q := by
    intro i hi
    obtain ⟨j, _, hij⟩ := Finset.mem_biUnion.mp hi
    exact hsub j hij
  have hgroup : ∀ j : Fin 4,
      Narayanan51ShiftedRoot.normalizedLoad (B j) w W =
        2 * ((1 / (12 * Phi x)) / typeBNormalizer x m d t j) := by
    intro j
    unfold Narayanan51ShiftedRoot.normalizedLoad
    rw [Finset.sum_congr rfl (fun i hi => by rw [hwshort j i hi, hWshort j i hi])]
    simp [hcard j]
  have h0 : Narayanan51ShiftedRoot.normalizedLoad (B 0) w W =
      1 / ((d : ℝ) + (t : ℝ) + 8) := by
    rw [hgroup]
    norm_num [typeBNormalizer]
    field_simp (disch := linarith)
    ring
  have h1 : Narayanan51ShiftedRoot.normalizedLoad (B 1) w W =
      1 / (6 * (m : ℝ)) := by
    rw [hgroup]
    norm_num [typeBNormalizer]
    field_simp (disch := linarith)
    ring
  have h2 : Narayanan51ShiftedRoot.normalizedLoad (B 2) w W =
      1 / (2 * ((m : ℝ) + 2 + (d : ℝ))) := by
    rw [hgroup]
    norm_num [typeBNormalizer]
    field_simp (disch := linarith)
    ring
  have h3 : Narayanan51ShiftedRoot.normalizedLoad (B 3) w W =
      1 / (2 * ((m : ℝ) + 4)) := by
    rw [hgroup]
    norm_num [typeBNormalizer]
    field_simp (disch := linarith)
    ring
  have hshortsplit : Narayanan51ShiftedRoot.normalizedLoad (typeBSlots B) w W =
      Narayanan51ShiftedRoot.normalizedLoad (B 0) w W +
      Narayanan51ShiftedRoot.normalizedLoad (B 1) w W +
      Narayanan51ShiftedRoot.normalizedLoad (B 2) w W +
      Narayanan51ShiftedRoot.normalizedLoad (B 3) w W :=
    typeB_sum B (fun i => w i / W i) hdisjoint
  have hbaseline : Narayanan51ShiftedRoot.normalizedLoad (typeBSlots B) w W =
      typeBShortBaseline m d t := by
    rw [hshortsplit, h0, h1, h2, h3]
    rfl
  have hrawgroup : ∀ j : Fin 4,
      Narayanan52MixedProfiles.rawMass (B j) w = 2 * (1 / (12 * Phi x)) := by
    intro j
    unfold Narayanan52MixedProfiles.rawMass
    rw [Finset.sum_congr rfl (fun i hi => hwshort j i hi)]
    simp [hcard j]
  have hraw : Narayanan52MixedProfiles.rawMass (typeBSlots B) w =
      2 / (3 * Phi x) := by
    have hsplit : Narayanan52MixedProfiles.rawMass (typeBSlots B) w =
        Narayanan52MixedProfiles.rawMass (B 0) w +
        Narayanan52MixedProfiles.rawMass (B 1) w +
        Narayanan52MixedProfiles.rawMass (B 2) w +
        Narayanan52MixedProfiles.rawMass (B 3) w := typeB_sum B w hdisjoint
    rw [hsplit, hrawgroup, hrawgroup, hrawgroup, hrawgroup]
    ring
  have hb0 : 1 / ((d : ℝ) + (t : ℝ) + 8) ≤ (1 / 9 : ℝ) :=
    div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
  have hb1 : 1 / (6 * (m : ℝ)) ≤ (1 / 18 : ℝ) :=
    div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
  have hb2 : 1 / (2 * ((m : ℝ) + 2 + (d : ℝ))) ≤ (1 / 12 : ℝ) :=
    div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
  have hb3 : 1 / (2 * ((m : ℝ) + 4)) ≤ (1 / 14 : ℝ) :=
    div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
  have hshortbound : Narayanan51ShiftedRoot.normalizedLoad (typeBSlots B) w W ≤
      (9 / 28 : ℝ) := by
    rw [hbaseline]
    unfold typeBShortBaseline
    linarith
  have haddsupport : Narayanan51ShiftedRoot.addedLoad Q δ =
      Narayanan51ShiftedRoot.addedLoad (B 0) δ :=
    (Finset.sum_subset (hsub 0) hδzero).symm
  have haddgroup : Narayanan51ShiftedRoot.addedLoad Q δ ≤
      2 * Narayanan51ShiftedRoot.normalizedLoad (B 0) w W := by
    rw [haddsupport]
    unfold Narayanan51ShiftedRoot.addedLoad Narayanan51ShiftedRoot.normalizedLoad
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum hδcap
  have hadd : Narayanan51ShiftedRoot.addedLoad Q δ ≤
      2 / ((d : ℝ) + (t : ℝ) + 8) := by
    rw [h0] at haddgroup
    exact haddgroup.trans_eq (by ring)
  have haddbound : Narayanan51ShiftedRoot.addedLoad Q δ ≤ (2 / 9 : ℝ) := by
    have hcap : 2 / ((d : ℝ) + (t : ℝ) + 8) ≤ (2 / 9 : ℝ) :=
      div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
    exact hadd.trans hcap
  have hshortupdated : Narayanan51ShiftedRoot.normalizedLoad (typeBSlots B) w W +
      Narayanan51ShiftedRoot.addedLoad Q δ ≤ (137 / 252 : ℝ) := by linarith
  have hrawlower : (9 / 16 : ℝ) ≤ Narayanan52MixedProfiles.rawMass (typeBSlots B) w := by
    rw [hraw]
    apply (le_div_iff₀ (by positivity : 0 < 3 * Phi x)).mpr
    nlinarith
  have hshortslack : Narayanan51ShiftedRoot.normalizedLoad (typeBSlots B) w W +
      Narayanan51ShiftedRoot.addedLoad Q δ ≤
        Narayanan52MixedProfiles.rawMass (typeBSlots B) w - (19 / 1008 : ℝ) := by
    linarith
  have hnormalslack : Narayanan52MixedProfiles.normalSlack (typeBSlots B) w W =
      Narayanan52MixedProfiles.rawMass (typeBSlots B) w -
        Narayanan51ShiftedRoot.normalizedLoad (typeBSlots B) w W := by
    unfold Narayanan52MixedProfiles.normalSlack Narayanan52MixedProfiles.rawMass
      Narayanan51ShiftedRoot.normalizedLoad
    rw [← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro i _
    ring
  have haddslack : Narayanan51ShiftedRoot.addedLoad Q δ ≤
      Narayanan52MixedProfiles.normalSlack (typeBSlots B) w W - (19 / 1008 : ℝ) := by
    linarith
  have hrawsplit : Narayanan52MixedProfiles.rawMass (Q \ typeBSlots B) w +
      Narayanan52MixedProfiles.rawMass (typeBSlots B) w =
        Narayanan52MixedProfiles.rawMass Q w := Finset.sum_sdiff hSQ
  have hrawQ : Narayanan52MixedProfiles.rawMass Q w ≤ 1 := by
    have hbudget := raw_budget_identity x hx
    linarith
  have hrest : Narayanan51ShiftedRoot.normalizedLoad (Q \ typeBSlots B) w W ≤
      Narayanan52MixedProfiles.rawMass (Q \ typeBSlots B) w := by
    unfold Narayanan51ShiftedRoot.normalizedLoad Narayanan52MixedProfiles.rawMass
    apply Finset.sum_le_sum
    intro i hi
    have hiw := hw i (Finset.mem_sdiff.mp hi).1
    have hiW := hWrest i hi
    apply (div_le_iff₀ (by linarith : 0 < W i)).mpr
    nlinarith [mul_nonneg hiw (sub_nonneg.mpr hiW)]
  have hnormsplit : Narayanan51ShiftedRoot.normalizedLoad (Q \ typeBSlots B) w W +
      Narayanan51ShiftedRoot.normalizedLoad (typeBSlots B) w W =
        Narayanan51ShiftedRoot.normalizedLoad Q w W := Finset.sum_sdiff hSQ
  have hfull : Narayanan51ShiftedRoot.normalizedLoad Q w W +
      Narayanan51ShiftedRoot.addedLoad Q δ ≤ 1 - (19 / 1008 : ℝ) := by
    linarith
  exact ⟨hbaseline, hraw, hshortbound, hadd, hshortupdated, hshortslack,
    haddslack, hrawQ, hfull⟩

theorem one_core_complete_column
    {I : Type*} [DecidableEq I]
    (Q L SOrd SCore : Finset I)
    (w W δ : I → ℝ) (x m r : ℝ)
    (hx : 28 ≤ x)
    (hm : 3 ≤ m)
    (hr0 : 0 ≤ r)
    (hrmax : r ≤ 2 * m - 2)
    (hLQ : L ⊆ Q)
    (hshort : Q \ L = SOrd ∪ SCore)
    (hshortdisjoint : Disjoint SOrd SCore)
    (hcardOrd : SOrd.card = 4)
    (hcardCore : SCore.card = 4)
    (hw : ∀ i ∈ Q, 0 ≤ w i)
    (hwshort : ∀ i ∈ Q \ L, w i = 1 / (12 * Phi x))
    (hWOrd : ∀ i ∈ SOrd, W i = m / Phi x)
    (hWCore : ∀ i ∈ SCore, W i = (3 * m - r) / (3 * Phi x))
    (hWLong : ∀ i ∈ L, actualLongK x ≤ W i)
    (hrawLong : Narayanan52MixedProfiles.rawMass L w ≤
      x / (2 * (x - 1) * Phi x))
    (hδ : ∀ i ∈ Q, 0 ≤ δ i)
    (hδzero : ∀ i ∈ Q, i ∉ L → δ i = 0)
    (hδcap : ∀ i ∈ L,
      δ i ≤ ordinaryAlpha x * (w i / W i)) :
    Narayanan51ShiftedRoot.normalizedLoad SOrd w W =
      1 / (3 * m) ∧
    Narayanan51ShiftedRoot.normalizedLoad SCore w W =
      1 / (3 * m - r) ∧
    Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W =
      1 / (3 * m) + 1 / (3 * m - r) ∧
    Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W ≤
      (14 / 45 : ℝ) ∧
    Narayanan52MixedProfiles.rawMass (Q \ L) w =
      2 / (3 * Phi x) ∧
    Narayanan51ShiftedRoot.normalizedLoad L w W ≤
      x / (6 * (x - 11)) ∧
    Narayanan51ShiftedRoot.addedLoad Q δ ≤
      ordinaryAlpha x *
        Narayanan51ShiftedRoot.normalizedLoad L w W ∧
    Narayanan52MixedProfiles.rawMass Q w ≤ 1 ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q δ ≤
      completeColumnBound x ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q δ ≤
      (77 / 85 : ℝ) ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q δ < 1 := by
  obtain ⟨hPhi, _, _, hPhiPos⟩ := phi_facts x hx
  obtain ⟨_, _, _, hx22, hx11, hk, ha, _, _, _, hbound, hfull⟩ :=
    one_core_parameter_certificate x hx
  have hmpos : 0 < m := by linarith
  have hcorepos : 0 < 3 * m - r := by linarith
  have hkpos : 0 < actualLongK x := by linarith
  have hOrdshort : SOrd ⊆ Q \ L := by
    intro i hi
    rw [hshort]
    exact Finset.mem_union_left SCore hi
  have hCoreshort : SCore ⊆ Q \ L := by
    intro i hi
    rw [hshort]
    exact Finset.mem_union_right SOrd hi
  have hOrd : Narayanan51ShiftedRoot.normalizedLoad SOrd w W = 1 / (3 * m) := by
    calc
      Narayanan51ShiftedRoot.normalizedLoad SOrd w W =
          ∑ i ∈ SOrd, 1 / (12 * m) := by
        apply Finset.sum_congr rfl
        intro i hi
        rw [hwshort i (hOrdshort hi), hWOrd i hi]
        field_simp (disch := linarith)
      _ = 1 / (3 * m) := by
        simp only [Finset.sum_const, hcardOrd, nsmul_eq_mul, Nat.cast_ofNat]
        ring
  have hCore : Narayanan51ShiftedRoot.normalizedLoad SCore w W = 1 / (3 * m - r) := by
    calc
      Narayanan51ShiftedRoot.normalizedLoad SCore w W =
          ∑ i ∈ SCore, 1 / (4 * (3 * m - r)) := by
        apply Finset.sum_congr rfl
        intro i hi
        rw [hwshort i (hCoreshort hi), hWCore i hi]
        field_simp (disch := linarith)
        ring
      _ = 1 / (3 * m - r) := by
        simp only [Finset.sum_const, hcardCore, nsmul_eq_mul, Nat.cast_ofNat]
        field_simp (disch := linarith)
        ring
  have hshortload : Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W =
      1 / (3 * m) + 1 / (3 * m - r) := by
    have hsplit : Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W =
        Narayanan51ShiftedRoot.normalizedLoad SOrd w W +
        Narayanan51ShiftedRoot.normalizedLoad SCore w W := by
      unfold Narayanan51ShiftedRoot.normalizedLoad
      rw [hshort, Finset.sum_union hshortdisjoint]
    rw [hsplit, hOrd, hCore]
  have hshortbound : Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W ≤
      (14 / 45 : ℝ) := by
    have hOrdBound : 1 / (3 * m) ≤ (1 / 9 : ℝ) :=
      div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
    have hCoreBound : 1 / (3 * m - r) ≤ (1 / 5 : ℝ) :=
      div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
    rw [hshortload]
    linarith
  have hcardShort : (Q \ L).card = 8 := by
    rw [hshort, Finset.card_union_of_disjoint hshortdisjoint, hcardOrd, hcardCore]
  have hrawShort : Narayanan52MixedProfiles.rawMass (Q \ L) w =
      2 / (3 * Phi x) := by
    unfold Narayanan52MixedProfiles.rawMass
    rw [Finset.sum_congr rfl (fun i hi => hwshort i hi)]
    simp only [Finset.sum_const, hcardShort, nsmul_eq_mul, Nat.cast_ofNat]
    ring
  have hlong : Narayanan51ShiftedRoot.normalizedLoad L w W ≤ x / (6 * (x - 11)) := by
    calc
      Narayanan51ShiftedRoot.normalizedLoad L w W ≤
          Narayanan52MixedProfiles.rawMass L w / actualLongK x := by
        unfold Narayanan51ShiftedRoot.normalizedLoad Narayanan52MixedProfiles.rawMass
        rw [Finset.sum_div]
        exact Finset.sum_le_sum fun i hi =>
          div_le_div_of_nonneg_left (hw i (hLQ hi)) hkpos (hWLong i hi)
      _ ≤ (x / (2 * (x - 1) * Phi x)) / actualLongK x :=
        div_le_div_of_nonneg_right hrawLong hkpos.le
      _ = x / (6 * (x - 11)) := by
        rw [hPhi]
        unfold actualLongK
        field_simp (disch := linarith)
        ring
  have haddsupport : Narayanan51ShiftedRoot.addedLoad Q δ =
      Narayanan51ShiftedRoot.addedLoad L δ := (Finset.sum_subset hLQ hδzero).symm
  have hadd : Narayanan51ShiftedRoot.addedLoad Q δ ≤
      ordinaryAlpha x * Narayanan51ShiftedRoot.normalizedLoad L w W := by
    rw [haddsupport]
    unfold Narayanan51ShiftedRoot.addedLoad Narayanan51ShiftedRoot.normalizedLoad
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum hδcap
  have hrawsplit : Narayanan52MixedProfiles.rawMass (Q \ L) w +
      Narayanan52MixedProfiles.rawMass L w = Narayanan52MixedProfiles.rawMass Q w :=
    Finset.sum_sdiff hLQ
  have hrawQ : Narayanan52MixedProfiles.rawMass Q w ≤ 1 := by
    have hbudget := raw_budget_identity x hx
    linarith
  have hnormsplit : Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W +
      Narayanan51ShiftedRoot.normalizedLoad L w W =
        Narayanan51ShiftedRoot.normalizedLoad Q w W := Finset.sum_sdiff hLQ
  have htotal : Narayanan51ShiftedRoot.normalizedLoad Q w W +
      Narayanan51ShiftedRoot.addedLoad Q δ ≤ completeColumnBound x := by
    calc
      Narayanan51ShiftedRoot.normalizedLoad Q w W +
          Narayanan51ShiftedRoot.addedLoad Q δ ≤
        Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W +
          (1 + ordinaryAlpha x) * Narayanan51ShiftedRoot.normalizedLoad L w W := by
            linarith
      _ ≤ 14 / 45 + (1 + ordinaryAlpha x) * (x / (6 * (x - 11))) :=
        add_le_add hshortbound (mul_le_mul_of_nonneg_left hlong (by linarith))
      _ = completeColumnBound x := by
        unfold ordinaryAlpha completeColumnBound
        field_simp (disch := linarith)
        ring
  exact ⟨hOrd, hCore, hshortload, hshortbound, hrawShort, hlong, hadd,
    hrawQ, htotal, htotal.trans hbound, htotal.trans_lt hfull⟩

end Narayanan53CoreC4
