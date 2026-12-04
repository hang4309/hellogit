import Narayanan54SharedCoreC4

namespace Narayanan54SharedCoreC4

open scoped BigOperators

private theorem ss_pair_nonneg
    (m da db dc eta tab tbc : ℕ) (j : Fin 4) :
    0 ≤ receiverPairMass m da db dc eta tab tbc j := by
  unfold receiverPairMass
  split_ifs <;> positivity

private theorem ss_factor_nonneg
    (eta : ℕ) (ha hb hc : ℝ)
    (hha : 0 ≤ ha) (hhb : 0 ≤ hb) (hhc : 0 ≤ hc) (j : Fin 4) :
    0 ≤ receiverIncrementFactor eta ha hb hc j := by
  unfold receiverIncrementFactor
  split_ifs <;> positivity

private theorem ss_pair_eighth
    (m da db dc eta tab tbc : ℕ) (hm : 3 ≤ m) (j : Fin 4) :
    receiverPairMass m da db dc eta tab tbc j ≤ (1 / 8 : ℝ) := by
  have hmR : (3 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
  have hda : (0 : ℝ) ≤ (da : ℝ) := Nat.cast_nonneg da
  have hdb : (0 : ℝ) ≤ (db : ℝ) := Nat.cast_nonneg db
  have hdc : (0 : ℝ) ≤ (dc : ℝ) := Nat.cast_nonneg dc
  have he : (0 : ℝ) ≤ (eta : ℝ) := Nat.cast_nonneg eta
  have htab : (0 : ℝ) ≤ (tab : ℝ) := Nat.cast_nonneg tab
  have htbc : (0 : ℝ) ≤ (tbc : ℝ) := Nat.cast_nonneg tbc
  fin_cases j
  · norm_num only [receiverPairMass, Fin.reduceEq, ↓reduceIte]
    exact div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
  · norm_num only [receiverPairMass, Fin.reduceEq, ↓reduceIte]
    exact div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
  · by_cases hg : m + 1 ≤ da + db + eta
    · have hgR : (m : ℝ) + 1 ≤ (da : ℝ) + (db : ℝ) + (eta : ℝ) := by
        exact_mod_cast hg
      norm_num only [receiverPairMass, Fin.reduceEq, ↓reduceIte, hg]
      exact div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
    · norm_num [receiverPairMass, hg]
  · by_cases hg : m + 1 ≤ db + dc + eta
    · have hgR : (m : ℝ) + 1 ≤ (db : ℝ) + (dc : ℝ) + (eta : ℝ) := by
        exact_mod_cast hg
      norm_num only [receiverPairMass, Fin.reduceEq, ↓reduceIte, hg]
      exact div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
    · norm_num [receiverPairMass, hg]

private theorem ss_eta_zero_bound
    (m da db dc tab tbc : ℕ) (ha hb hc : ℝ)
    (hm : 3 ≤ m)
    (hha : 0 ≤ ha) (hhb : 0 ≤ hb) (hhc : 0 ≤ hc)
    (hshared : ha + hb + hc ≤ 1)
    (hgeomA : 0 < ha → da = 2 ∧ db ≤ 2)
    (hgeomB : 0 < hb → db = 2 ∧ da ≤ 2 ∧ dc ≤ 2)
    (hgeomC : 0 < hc → dc = 2 ∧ db ≤ 2) :
    (∑ j : Fin 4, (1 + receiverIncrementFactor 0 ha hb hc j) *
      receiverPairMass m da db dc 0 tab tbc j) ≤ (2 / 3 : ℝ) := by
  let p : Fin 4 → ℝ := receiverPairMass m da db dc 0 tab tbc
  have hp : ∀ j : Fin 4, p j ≤ (1 / 8 : ℝ) :=
    ss_pair_eighth m da db dc 0 tab tbc hm
  have hp0 := hp 0
  have hp1 := hp 1
  have hp2 := hp 2
  have hp3 := hp 3
  have hfa : 0 ≤ 1 + (hb + 2 * ha) := by positivity
  have hfc : 0 ≤ 1 + (hb + 2 * hc) := by positivity
  have hwa := mul_le_mul_of_nonneg_left hp2 hfa
  have hwc := mul_le_mul_of_nonneg_left hp3 hfc
  change (∑ j : Fin 4, (1 + receiverIncrementFactor 0 ha hb hc j) * p j) ≤ _
  rw [Fin.sum_univ_four]
  norm_num only [receiverIncrementFactor, Fin.reduceEq, ↓reduceIte,
    Nat.cast_zero, add_zero, zero_add, div_one, one_mul]
  by_cases hab : m + 1 ≤ da + db
  · by_cases hbc : m + 1 ≤ db + dc
    · by_cases hzero : ha = 0 ∧ hb = 0 ∧ hc = 0
      · rcases hzero with ⟨ha0, hb0, hc0⟩
        rw [ha0, hb0, hc0]
        norm_num
        linarith
      · have hdegrees : 2 ≤ da ∧ 2 ≤ dc := by
          by_cases haPos : 0 < ha
          · obtain ⟨hda2, hdb2⟩ := hgeomA haPos
            omega
          by_cases hbPos : 0 < hb
          · obtain ⟨hdb2, hda2, hdc2⟩ := hgeomB hbPos
            omega
          have hcPos : 0 < hc := by
            by_contra hnot
            apply hzero
            exact ⟨by linarith, by linarith, by linarith⟩
          obtain ⟨hdc2, hdb2⟩ := hgeomC hcPos
          omega
        have hmR : (3 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
        have hdaR : (2 : ℝ) ≤ (da : ℝ) := by exact_mod_cast hdegrees.1
        have hdcR : (2 : ℝ) ≤ (dc : ℝ) := by exact_mod_cast hdegrees.2
        have hp0strong : p 0 ≤ (1 / 12 : ℝ) := by
          dsimp [p]
          norm_num only [receiverPairMass, Fin.reduceEq, ↓reduceIte, Nat.cast_zero, add_zero]
          exact div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
        have hp1strong : p 1 ≤ (1 / 12 : ℝ) := by
          dsimp [p]
          norm_num only [receiverPairMass, Fin.reduceEq, ↓reduceIte, Nat.cast_zero, add_zero]
          exact div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
        nlinarith only [hp0strong, hp1strong, hwa, hwc, hshared]
    · have hp3zero : p 3 = 0 := by simp [p, receiverPairMass, hbc]
      rw [hp3zero, mul_zero, add_zero]
      nlinarith only [hp0, hp1, hwa, hshared, hha, hhb, hhc]
  · have hp2zero : p 2 = 0 := by simp [p, receiverPairMass, hab]
    rw [hp2zero, mul_zero, add_zero]
    by_cases hbc : m + 1 ≤ db + dc
    · nlinarith only [hp0, hp1, hwc, hshared, hha, hhb, hhc]
    · have hp3zero : p 3 = 0 := by simp [p, receiverPairMass, hbc]
      rw [hp3zero, mul_zero, add_zero]
      linarith

private theorem ss_eta_one_bound
    (m da db dc tab tbc : ℕ) (ha hb hc : ℝ)
    (hm : 3 ≤ m)
    (hha : 0 ≤ ha) (hhb : 0 ≤ hb) (hhc : 0 ≤ hc)
    (hshared : ha + hb + hc ≤ 1) :
    (∑ j : Fin 4, (1 + receiverIncrementFactor 1 ha hb hc j) *
      receiverPairMass m da db dc 1 tab tbc j) ≤ (2 / 3 : ℝ) := by
  let p : Fin 4 → ℝ := receiverPairMass m da db dc 1 tab tbc
  have hmR : (3 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
  have hda : (0 : ℝ) ≤ (da : ℝ) := Nat.cast_nonneg da
  have hdb : (0 : ℝ) ≤ (db : ℝ) := Nat.cast_nonneg db
  have hdc : (0 : ℝ) ≤ (dc : ℝ) := Nat.cast_nonneg dc
  have htab : (0 : ℝ) ≤ (tab : ℝ) := Nat.cast_nonneg tab
  have htbc : (0 : ℝ) ≤ (tbc : ℝ) := Nat.cast_nonneg tbc
  have hp0 : p 0 ≤ (1 / 10 : ℝ) := by
    dsimp [p]
    norm_num only [receiverPairMass, Fin.reduceEq, ↓reduceIte, Nat.cast_one]
    exact div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
  have hp1 : p 1 ≤ (1 / 10 : ℝ) := by
    dsimp [p]
    norm_num only [receiverPairMass, Fin.reduceEq, ↓reduceIte, Nat.cast_one]
    exact div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
  have hp2 : p 2 ≤ (1 / 9 : ℝ) := by
    by_cases hg : m + 1 ≤ da + db + 1
    · have hgR : (m : ℝ) + 1 ≤ (da : ℝ) + (db : ℝ) + 1 := by exact_mod_cast hg
      dsimp [p]
      norm_num only [receiverPairMass, Fin.reduceEq, ↓reduceIte, hg, Nat.cast_one]
      exact div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
    · norm_num [p, receiverPairMass, hg]
  have hp3 : p 3 ≤ (1 / 9 : ℝ) := by
    by_cases hg : m + 1 ≤ db + dc + 1
    · have hgR : (m : ℝ) + 1 ≤ (db : ℝ) + (dc : ℝ) + 1 := by exact_mod_cast hg
      dsimp [p]
      norm_num only [receiverPairMass, Fin.reduceEq, ↓reduceIte, hg, Nat.cast_one]
      exact div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
    · norm_num [p, receiverPairMass, hg]
  have hfa : 0 ≤ 1 + (hb + ha) := by positivity
  have hfc : 0 ≤ 1 + (hb + hc) := by positivity
  have hwa := mul_le_mul_of_nonneg_left hp2 hfa
  have hwc := mul_le_mul_of_nonneg_left hp3 hfc
  have hsum : (∑ j : Fin 4, (1 + receiverIncrementFactor 1 ha hb hc j) * p j) =
      p 0 + p 1 + (1 + (hb + ha)) * p 2 + (1 + (hb + hc)) * p 3 := by
    norm_num [Fin.sum_univ_four, receiverIncrementFactor]
    ring
  change (∑ j : Fin 4, (1 + receiverIncrementFactor 1 ha hb hc j) * p j) ≤ _
  rw [hsum]
  nlinarith only [hp0, hp1, hwa, hwc, hshared, hha, hhb, hhc]

theorem receiver_short_scalar_bound
    (m da db dc eta tab tbc : ℕ) (ha hb hc : ℝ)
    (hm : 3 ≤ m) (heta : eta ≤ 1)
    (hha : 0 ≤ ha) (hhb : 0 ≤ hb) (hhc : 0 ≤ hc)
    (hshared : ha + hb + hc ≤ 1)
    (hgeomA : 0 < ha → da = 2 ∧ db ≤ 2)
    (hgeomB : 0 < hb → db = 2 ∧ da ≤ 2 ∧ dc ≤ 2)
    (hgeomC : 0 < hc → dc = 2 ∧ db ≤ 2) :
    (∀ j : Fin 4, 0 ≤ receiverPairMass m da db dc eta tab tbc j) ∧
    (∀ j : Fin 4, 0 ≤ receiverIncrementFactor eta ha hb hc j) ∧
    (∑ j : Fin 4,
      (1 + receiverIncrementFactor eta ha hb hc j) *
        receiverPairMass m da db dc eta tab tbc j) ≤ (2 / 3 : ℝ) := by
  refine ⟨ss_pair_nonneg m da db dc eta tab tbc,
    ss_factor_nonneg eta ha hb hc hha hhb hhc, ?_⟩
  interval_cases eta
  · exact ss_eta_zero_bound m da db dc tab tbc ha hb hc hm hha hhb hhc
      hshared hgeomA hgeomB hgeomC
  · exact ss_eta_one_bound m da db dc tab tbc ha hb hc hm hha hhb hhc hshared

end Narayanan54SharedCoreC4
