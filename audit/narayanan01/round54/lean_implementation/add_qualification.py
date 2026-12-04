from pathlib import Path
import json
root=Path('.')
contracts=json.loads((root/'audit/narayanan01/round54/lean_implementation/public_contracts.json').read_text())
body='''  obtain ⟨_, _, hPhiUpper, hPhiPos⟩ := phi_twenty_eight x hx
  have hmR : (3 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
  have hda : (0 : ℝ) ≤ (da : ℝ) := Nat.cast_nonneg da
  have hdb : (0 : ℝ) ≤ (db : ℝ) := Nat.cast_nonneg db
  have hdc : (0 : ℝ) ≤ (dc : ℝ) := Nat.cast_nonneg dc
  have he : (0 : ℝ) ≤ (eta : ℝ) := Nat.cast_nonneg eta
  have htab : (0 : ℝ) ≤ (tab : ℝ) := Nat.cast_nonneg tab
  have htbc : (0 : ℝ) ≤ (tbc : ℝ) := Nat.cast_nonneg tbc
  have hg0 : 1 ≤ receiverOriginalK x m da db dc eta 0 := by
    norm_num [receiverOriginalK]
    apply (le_div_iff₀ (by positivity : 0 < 3 * Narayanan53CoreC4.Phi x)).mpr
    nlinarith
  have hg1 : 1 ≤ receiverOriginalK x m da db dc eta 1 := by
    norm_num [receiverOriginalK]
    apply (le_div_iff₀ (by positivity : 0 < 3 * Narayanan53CoreC4.Phi x)).mpr
    nlinarith
  have hg2 : (1 ≤ receiverOriginalK x m da db dc eta 2 ↔
      m + 1 ≤ da + db + eta) := by
    norm_num only [receiverOriginalK, Fin.reduceEq, ↓reduceIte]
    rw [mixed_original_gate_nat x m (da + eta + 1) (db + 2) hx hm]
    omega
  have hg3 : (1 ≤ receiverOriginalK x m da db dc eta 3 ↔
      m + 1 ≤ db + dc + eta) := by
    norm_num only [receiverOriginalK, Fin.reduceEq, ↓reduceIte]
    rw [mixed_original_gate_nat x m (db + 2) (dc + eta + 1) hx hm]
    omega
  have hqual : ∀ j : Fin 4,
      (1 ≤ receiverOriginalK x m da db dc eta j ↔
        j = 0 ∨ j = 1 ∨
        (j = 2 ∧ m + 1 ≤ da + db + eta) ∨
        (j = 3 ∧ m + 1 ≤ db + dc + eta)) := by
    intro j
    fin_cases j
    · simp [hg0]
    · simp [hg1]
    · simpa using hg2
    · simpa using hg3
  have hnormal : ∀ j : Fin 4,
      1 ≤ receiverOriginalK x m da db dc eta j →
        1 ≤ receiverNormalizer x m da db dc eta tab tbc j := by
    intro j hj
    fin_cases j
    · simpa [receiverNormalizer, receiverOriginalK] using hg0
    · simpa [receiverNormalizer, receiverOriginalK] using hg1
    · have hnat : 4 ≤ da + db + eta := by have := hg2.mp hj; omega
      have hreal : (4 : ℝ) ≤ (da : ℝ) + (db : ℝ) + (eta : ℝ) := by
        exact_mod_cast hnat
      norm_num [receiverNormalizer]
      apply (le_div_iff₀ (by positivity : 0 < 6 * Narayanan53CoreC4.Phi x)).mpr
      nlinarith
    · have hnat : 4 ≤ db + dc + eta := by have := hg3.mp hj; omega
      have hreal : (4 : ℝ) ≤ (db : ℝ) + (dc : ℝ) + (eta : ℝ) := by
        exact_mod_cast hnat
      norm_num [receiverNormalizer]
      apply (le_div_iff₀ (by positivity : 0 < 6 * Narayanan53CoreC4.Phi x)).mpr
      nlinarith
  refine ⟨hqual, hnormal, ?_⟩
  intro j
  fin_cases j
  · rw [if_pos hg0]
    norm_num [receiverNormalizer, receiverPairMass]
    field_simp (disch := linarith)
    ring
  · rw [if_pos hg1]
    norm_num [receiverNormalizer, receiverPairMass]
    field_simp (disch := linarith)
    ring
  · by_cases hg : m + 1 ≤ da + db + eta
    · rw [if_pos (hg2.mpr hg)]
      norm_num [receiverNormalizer, receiverPairMass, hg]
      field_simp (disch := linarith)
      ring
    · rw [if_neg (by simpa [hg2] using hg)]
      simp [receiverPairMass, hg]
  · by_cases hg : m + 1 ≤ db + dc + eta
    · rw [if_pos (hg3.mpr hg)]
      norm_num [receiverNormalizer, receiverPairMass, hg]
      field_simp (disch := linarith)
      ring
    · rw [if_neg (by simpa [hg3] using hg)]
      simp [receiverPairMass, hg]'''
p=root/'Narayanan54SharedCoreC4.lean'
s=p.read_text().replace('\nend Narayanan54SharedCoreC4\n','')
s+='\n'+contracts['receiver_original_qualification']+' := by\n'+body+'\n'
p.write_text(s+'\nend Narayanan54SharedCoreC4\n')
