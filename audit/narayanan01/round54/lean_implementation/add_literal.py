from pathlib import Path
import json
root=Path('.')
contracts=json.loads((root/'audit/narayanan01/round54/lean_implementation/public_contracts.json').read_text())
body='''  classical
  obtain ⟨hPhi, hPhiLower, hPhiUpper, hPhiPos⟩ := phi_six x hx
  have hx1 : 0 < x - 1 := by linarith
  have hden : 0 < 7 * x - 4 := by linarith
  have hK0 : zeroLossOriginalK x 0 = (4 / 3 : ℝ) / Narayanan53CoreC4.Phi x := by
    norm_num [zeroLossOriginalK]
  have hK1 : zeroLossOriginalK x 1 = 1 / Narayanan53CoreC4.Phi x := by
    norm_num [zeroLossOriginalK]
  have hK2 : zeroLossOriginalK x 2 = 0 := by norm_num [zeroLossOriginalK]
  have hK3 : zeroLossOriginalK x 3 = 0 := by norm_num [zeroLossOriginalK]
  have hk0 : 1 < zeroLossOriginalK x 0 := by
    rw [hK0]
    apply (lt_div_iff₀ hPhiPos).mpr
    nlinarith
  have hk0W : zeroLossOriginalK x 0 < zeroLossNormalizer x 0 := by
    rw [hK0]
    calc
      (4 / 3 : ℝ) / Narayanan53CoreC4.Phi x <
          (3 / 2 : ℝ) / Narayanan53CoreC4.Phi x :=
        div_lt_div_of_pos_right (by norm_num) hPhiPos
      _ = zeroLossNormalizer x 0 := by norm_num [zeroLossNormalizer]; ring
  have hk1 : zeroLossOriginalK x 1 < 1 := by
    rw [hK1]
    apply (div_lt_iff₀ hPhiPos).mpr
    linarith
  have hW1 : 1 < zeroLossNormalizer x 1 := by
    norm_num [zeroLossNormalizer]
    apply (lt_div_iff₀ (by positivity : 0 < 3 * Narayanan53CoreC4.Phi x)).mpr
    nlinarith
  have hqual : ∀ j : Fin 4, (1 ≤ zeroLossOriginalK x j ↔ j = 0) := by
    intro j
    fin_cases j
    · simp [hk0.le]
    · simp [not_le.mpr hk1]
    · simp [hK2]
    · simp [hK3]
  have hslots : qualifiedShortSlots (zeroLossOriginalK x) B = B 0 := by
    ext i
    rw [qualified_mem]
    constructor
    · rintro ⟨j, hj, hij⟩
      have : j = 0 := (hqual j).mp hj
      simpa [this] using hij
    · intro hi
      exact ⟨0, hk0.le, hi⟩
  have hQminus : Q \\ L = B 0 := hshort.trans hslots
  have hshortload : Narayanan51ShiftedRoot.normalizedLoad (Q \\ L) w W = (1 / 9 : ℝ) := by
    rw [hQminus]
    calc
      Narayanan51ShiftedRoot.normalizedLoad (B 0) w W = ∑ i ∈ B 0, (1 / 18 : ℝ) := by
        apply Finset.sum_congr rfl
        intro i hi
        rw [hwshort 0 i hi, hWshort 0 i hi]
        norm_num [zeroLossNormalizer]
        field_simp (disch := linarith)
      _ = (1 / 9 : ℝ) := by simp [hcard]
  have hraw0 : Narayanan52MixedProfiles.rawMass (B 0) w =
      1 / (6 * Narayanan53CoreC4.Phi x) := by
    unfold Narayanan52MixedProfiles.rawMass
    rw [Finset.sum_congr rfl (fun i hi => hwshort 0 i hi)]
    simp only [Finset.sum_const, hcard, nsmul_eq_mul, Nat.cast_ofNat]
    ring
  have hraw : Narayanan52MixedProfiles.rawMass (Narayanan53CoreC4.typeBSlots B) w =
      2 / (3 * Narayanan53CoreC4.Phi x) := raw_short_mass B w x hdisjoint hcard hwshort
  have hB0T : B 0 ⊆ Narayanan53CoreC4.typeBSlots B := by
    intro i hi
    exact Finset.mem_biUnion.mpr ⟨0, Finset.mem_univ _, hi⟩
  have hinQ : ∀ i ∈ Narayanan53CoreC4.typeBSlots B, (i ∈ Q ↔ i ∈ B 0) := by
    intro i hi
    have hiNotL : i ∉ L := fun hiL => Finset.disjoint_left.mp hshortLong hi hiL
    constructor
    · intro hiQ
      rw [← hQminus]
      exact Finset.mem_sdiff.mpr ⟨hiQ, hiNotL⟩
    · intro hi0
      rw [← hQminus] at hi0
      exact (Finset.mem_sdiff.mp hi0).1
  have hrejectSet : Narayanan53CoreC4.typeBSlots B \\ Q =
      Narayanan53CoreC4.typeBSlots B \\ B 0 := by
    ext i
    simp only [Finset.mem_sdiff]
    constructor
    · rintro ⟨hi, hnot⟩
      exact ⟨hi, fun hi0 => hnot ((hinQ i hi).mpr hi0)⟩
    · rintro ⟨hi, hnot⟩
      exact ⟨hi, fun hiQ => hnot ((hinQ i hi).mp hiQ)⟩
  have hreject : Narayanan52MixedProfiles.rawMass
      (Narayanan53CoreC4.typeBSlots B \\ Q) w =
        1 / (2 * Narayanan53CoreC4.Phi x) := by
    have hsplit : Narayanan52MixedProfiles.rawMass
        (Narayanan53CoreC4.typeBSlots B \\ B 0) w +
        Narayanan52MixedProfiles.rawMass (B 0) w =
          Narayanan52MixedProfiles.rawMass (Narayanan53CoreC4.typeBSlots B) w :=
      Finset.sum_sdiff hB0T
    rw [hrejectSet]
    rw [hraw0, hraw] at hsplit
    calc
      Narayanan52MixedProfiles.rawMass (Narayanan53CoreC4.typeBSlots B \\ B 0) w =
          2 / (3 * Narayanan53CoreC4.Phi x) - 1 / (6 * Narayanan53CoreC4.Phi x) := by
        linarith
      _ = 1 / (2 * Narayanan53CoreC4.Phi x) := by ring
  have hnormal : Narayanan52MixedProfiles.normalSlack (Q \\ L) w W =
      1 / (6 * Narayanan53CoreC4.Phi x) - (1 / 9 : ℝ) := by
    rw [normal_slack_eq, hshortload, hQminus, hraw0]
  have hWlong1 : ∀ i ∈ L, 1 ≤ W i := fun i hi => (hKlong i hi).trans (hWlong i hi)
  have hlong0 : 0 ≤ Narayanan51ShiftedRoot.normalizedLoad L w W := by
    apply Finset.sum_nonneg
    intro i hi
    exact div_nonneg (hw i (Finset.mem_union_left _ (hLQ hi)))
      (le_trans (by norm_num) (hWlong1 i hi))
  have hlongRaw : Narayanan51ShiftedRoot.normalizedLoad L w W ≤
      Narayanan52MixedProfiles.rawMass L w := by
    apply Finset.sum_le_sum
    intro i hi
    have hiw := hw i (Finset.mem_union_left _ (hLQ hi))
    have hiW := hWlong1 i hi
    apply (div_le_iff₀ (by linarith : 0 < W i)).mpr
    nlinarith [mul_nonneg hiw (sub_nonneg.mpr hiW)]
  have hlong : Narayanan51ShiftedRoot.normalizedLoad L w W ≤ 3 * x / (7 * x - 4) := by
    calc
      Narayanan51ShiftedRoot.normalizedLoad L w W ≤
          Narayanan52MixedProfiles.rawMass L w := hlongRaw
      _ ≤ x / (2 * (x - 1) * Narayanan53CoreC4.Phi x) := hrawLong
      _ = 3 * x / (7 * x - 4) := by
        rw [hPhi]
        field_simp (disch := linarith)
        ring
  have hnormsplit : Narayanan51ShiftedRoot.normalizedLoad (Q \\ L) w W +
      Narayanan51ShiftedRoot.normalizedLoad L w W =
        Narayanan51ShiftedRoot.normalizedLoad Q w W := Finset.sum_sdiff hLQ
  have hlower : (1 / 9 : ℝ) ≤ Narayanan51ShiftedRoot.normalizedLoad Q w W := by
    linarith
  have hupper : Narayanan51ShiftedRoot.normalizedLoad Q w W ≤
      (1 / 9 : ℝ) + 3 * x / (7 * x - 4) := by linarith
  have hid : (1 / 9 : ℝ) + 3 * x / (7 * x - 4) + (2 / 5 : ℝ) =
      1 - (19 * x - 88) / (45 * (7 * x - 4)) := by
    field_simp (disch := linarith)
    ring
  have hmargin : Narayanan51ShiftedRoot.normalizedLoad Q w W + (2 / 5 : ℝ) ≤
      1 - (19 * x - 88) / (45 * (7 * x - 4)) := by linarith
  have hreserve : (13 / 855 : ℝ) ≤ (19 * x - 88) / (45 * (7 * x - 4)) := by
    apply (le_div_iff₀ (by positivity : 0 < 45 * (7 * x - 4))).mpr
    nlinarith
  have huniform : Narayanan51ShiftedRoot.normalizedLoad Q w W + (2 / 5 : ℝ) ≤
      1 - (13 / 855 : ℝ) := by linarith
  have hwithdraw : Narayanan50CoupledRestoration.withdrawalFraction
      (Narayanan51ShiftedRoot.normalizedLoad Q w W) (2 / 5 : ℝ) = 0 := by
    unfold Narayanan50CoupledRestoration.withdrawalFraction
    have hmax : max 0
        (Narayanan51ShiftedRoot.normalizedLoad Q w W + (2 / 5 : ℝ) - 1) = 0 :=
      max_eq_left (by linarith)
    split_ifs <;> simp [hmax]
  exact ⟨hqual, hk0, hk0W, hk1, hW1, hslots, hQminus, hshortload,
    hraw, hreject, hnormal, hlower, hupper, hmargin, huniform, hwithdraw⟩'''
p=root/'Narayanan54SharedCoreC4.lean'
s=p.read_text().replace('\nend Narayanan54SharedCoreC4\n','')
s+='\n'+contracts['literal312_pool_no_withdrawal']+' := by\n'+body+'\n'
p.write_text(s+'\nend Narayanan54SharedCoreC4\n')
