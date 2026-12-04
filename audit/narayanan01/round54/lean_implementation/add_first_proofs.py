from pathlib import Path
import json
root=Path('.')
contracts=json.loads((root/'audit/narayanan01/round54/lean_implementation/public_contracts.json').read_text())
proofs={}
proofs['counted_missing_slot_repair']='''  have hc : (0 : ℝ) ≤ (c : ℝ) := Nat.cast_nonneg c
  have haddC : Narayanan51ShiftedRoot.addedLoad Q δ =
      Narayanan51ShiftedRoot.addedLoad C δ :=
    (Finset.sum_subset hCQ hδoutside).symm
  have hpoint : ∀ i ∈ C, δ i ≤ (c : ℝ) * b := by
    intro i hi
    have hiQ := hCQ hi
    have hiW := hW i hiQ
    have hiw := hw i (hLU (hQL hiQ))
    have hnorm : w i / W i ≤ w i := by
      apply (div_le_iff₀ (by linarith : 0 < W i)).mpr
      nlinarith [mul_nonneg hiw (sub_nonneg.mpr hiW)]
    calc
      δ i ≤ (c : ℝ) * (w i / W i) := hδcap i hi
      _ ≤ (c : ℝ) * w i := mul_le_mul_of_nonneg_left hnorm hc
      _ = (c : ℝ) * b := by rw [hconst i (Finset.mem_union_left Z hi)]
  have hCcardR : (C.card : ℝ) ≤ 2 := by exact_mod_cast hCcard
  have hadd : Narayanan51ShiftedRoot.addedLoad Q δ ≤ 2 * (c : ℝ) * b := by
    calc
      Narayanan51ShiftedRoot.addedLoad Q δ =
          Narayanan51ShiftedRoot.addedLoad C δ := haddC
      _ ≤ ∑ i ∈ C, (c : ℝ) * b := Finset.sum_le_sum hpoint
      _ = (C.card : ℝ) * ((c : ℝ) * b) := by simp
      _ ≤ 2 * ((c : ℝ) * b) :=
        mul_le_mul_of_nonneg_right hCcardR (mul_nonneg hc hb)
      _ = 2 * (c : ℝ) * b := by ring
  have hZcardR : 2 * (c : ℝ) ≤ (Z.card : ℝ) := by exact_mod_cast hZcard
  have hmissing : 2 * (c : ℝ) * b ≤
      Narayanan52MixedProfiles.missingSlack U L w := by
    calc
      2 * (c : ℝ) * b ≤ (Z.card : ℝ) * b :=
        mul_le_mul_of_nonneg_right hZcardR hb
      _ = Narayanan52MixedProfiles.rawMass Z w := by
        unfold Narayanan52MixedProfiles.rawMass
        rw [Finset.sum_congr rfl (fun i hi => hconst i (Finset.mem_union_right C hi))]
        simp
      _ ≤ Narayanan52MixedProfiles.missingSlack U L w :=
        Finset.sum_le_sum_of_subset_of_nonneg hZ
          (fun i hi _ => hw i (Finset.mem_sdiff.mp hi).1)
  obtain ⟨hledger, _, hgate0, hnormal0, _, _⟩ :=
    Narayanan52MixedProfiles.exact_slot_ledger U L Q w W hLU hQL hmass hw hW
  exact ⟨hadd, hmissing, hadd.trans hmissing, hledger, by linarith⟩'''
proofs['mixed_original_gate_nat']='''  obtain ⟨_, hPhiLower, hPhiUpper, hPhiPos⟩ := phi_twenty_eight x hx
  constructor
  · intro hgate
    unfold mixedOriginalK at hgate
    have hmax : Narayanan53CoreC4.Phi x ≤
        max 0 ((m : ℝ) - (4 * (m : ℝ) - (a : ℝ) - (b : ℝ)) / 3) := by
      simpa using (le_div_iff₀ hPhiPos).mp hgate
    have hnum : Narayanan53CoreC4.Phi x ≤
        (m : ℝ) - (4 * (m : ℝ) - (a : ℝ) - (b : ℝ)) / 3 := by
      rcases le_max_iff.mp hmax with hzero | hnum
      · linarith
      · exact hnum
    have hreal : (m : ℝ) + 3 < (a : ℝ) + (b : ℝ) := by linarith
    have hnat : m + 3 < a + b := by exact_mod_cast hreal
    omega
  · intro hgate
    have hreal : (m : ℝ) + 4 ≤ (a : ℝ) + (b : ℝ) := by exact_mod_cast hgate
    unfold mixedOriginalK
    apply (le_div_iff₀ hPhiPos).mpr
    have hmax := le_max_right (0 : ℝ)
      ((m : ℝ) - (4 * (m : ℝ) - (a : ℝ) - (b : ℝ)) / 3)
    nlinarith'''
for n in [25,20]:
    proofs['long_original_gate_'+str(n)]=f'''  obtain ⟨hPhi, _, _, hPhiPos⟩ := phi_twenty_eight x hx
  have hx1 : 0 < x - 1 := by linarith
  have hellpos : 0 < ell := lt_of_lt_of_le hx1 hell
  have hratio : r / ell ≤ {n} / (x - 1) := by
    calc
      r / ell ≤ {n} / ell := div_le_div_of_nonneg_right hr{n} hellpos.le
      _ ≤ {n} / (x - 1) :=
        div_le_div_of_nonneg_left (by norm_num) hx1 hell
  have hnum : 3 - {n} / (x - 1) ≤ max 0 (m - r / ell) := by
    have : 3 - {n} / (x - 1) ≤ m - r / ell := by linarith
    exact this.trans (le_max_right _ _)
  calc
    longK{n} x = (3 - {n} / (x - 1)) / Narayanan53CoreC4.Phi x := by
      rw [hPhi]
      unfold longK{n}
      field_simp (disch := linarith)
      ring
    _ ≤ max 0 (m - r / ell) / Narayanan53CoreC4.Phi x :=
      div_le_div_of_nonneg_right hnum hPhiPos.le'''
proofs['shared_core_parameter_certificate']='''  obtain ⟨hPhi, hPhiLower, hPhiUpper, hPhiPos⟩ := phi_twenty_eight x hx
  have hx1 : 0 < x - 1 := by linarith
  have hx19 : 0 < x - 19 := by linarith
  have hx16 : 0 < x - 16 := by linarith
  have hx23 : 0 < 3 * x - 23 := by linarith
  have hden : 0 < 7 * x - 4 := by linarith
  have hbudget : 2 / (3 * Narayanan53CoreC4.Phi x) +
      x / (2 * (x - 1) * Narayanan53CoreC4.Phi x) = 1 := by
    rw [hPhi]
    field_simp (disch := linarith)
    ring
  have ha5 : 0 ≤ longAlpha5 x := div_nonneg (by norm_num) hx16.le
  have haa : longAlpha5 x ≤ longAlpha6 x := by
    unfold longAlpha5 longAlpha6
    apply (div_le_div_iff₀ hx16 hx19).mpr
    nlinarith
  have hk25 : 1 < longK25 x := by
    exact (lt_div_iff₀ hden).mpr (by nlinarith)
  have hkk : longK25 x ≤ longK20 x := by
    exact div_le_div_of_nonneg_right (by nlinarith) hden.le
  have hdiff : longK25 x - (1 + longAlpha6 x) =
      ((x - 28) * (11 * x - 107) + 144) /
        ((7 * x - 4) * (x - 19)) := by
    unfold longK25 longAlpha6
    field_simp (disch := linarith)
    ring
  have hfit6 : 1 + longAlpha6 x ≤ longK25 x := by
    have hnonneg : 0 ≤ ((x - 28) * (11 * x - 107) + 144) /
        ((7 * x - 4) * (x - 19)) := by
      apply div_nonneg
      · have := mul_nonneg (sub_nonneg.mpr hx) (by linarith : 0 ≤ 11 * x - 107)
        linarith
      · positivity
    linarith
  have hfit5 : 1 + longAlpha5 x ≤ longK20 x := by linarith
  have hlong : (x / (2 * (x - 1) * Narayanan53CoreC4.Phi x)) / longK20 x =
      x / (2 * (3 * x - 23)) := by
    rw [hPhi]
    unfold longK20
    field_simp (disch := linarith)
    ring
  have hincrement : (1 + longAlpha5 x) * (x / (2 * (3 * x - 23))) =
      x * (x - 11) / (2 * (x - 16) * (3 * x - 23)) := by
    unfold longAlpha5
    field_simp (disch := linarith)
    ring
  have hmargin : 1 - commonColumnBound x = commonColumnMargin x := by
    unfold commonColumnBound commonColumnMargin
    field_simp (disch := linarith)
    ring
  have hcomparison : (121 / 122 : ℝ) - commonColumnBound x =
      (x - 28) * (87 * x - 782) /
        (183 * (x - 16) * (3 * x - 23)) := by
    unfold commonColumnBound
    field_simp (disch := linarith)
    ring
  have hbound : commonColumnBound x ≤ (121 / 122 : ℝ) := by
    have hnonneg : 0 ≤ (x - 28) * (87 * x - 782) /
        (183 * (x - 16) * (3 * x - 23)) := by
      apply div_nonneg
      · exact mul_nonneg (sub_nonneg.mpr hx) (by linarith)
      · positivity
    linarith
  exact ⟨hPhi, hPhiLower, hPhiUpper, hbudget, hx19, hx16, hx23,
    ha5, haa, hk25, hkk, hdiff, hfit6, hfit5, hlong, hincrement,
    hmargin, hcomparison, by linarith, hbound, by linarith⟩'''
p=root/'Narayanan54SharedCoreC4.lean'
s=p.read_text().replace('\nend Narayanan54SharedCoreC4\n','')
for name,body in proofs.items():
    s+='\n'+contracts[name]+' := by\n'+body+'\n'
p.write_text(s+'\nend Narayanan54SharedCoreC4\n')
