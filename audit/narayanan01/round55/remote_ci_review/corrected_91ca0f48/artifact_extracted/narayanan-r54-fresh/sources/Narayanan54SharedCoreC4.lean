import Narayanan53CoreC4

namespace Narayanan54SharedCoreC4

open scoped BigOperators

noncomputable def mixedOriginalK (x : ℝ) (m a b : ℕ) : ℝ :=
  max 0 ((m : ℝ) -
    (4 * (m : ℝ) - (a : ℝ) - (b : ℝ)) / 3) /
      Narayanan53CoreC4.Phi x

noncomputable def zeroLossOriginalK (x : ℝ) (j : Fin 4) : ℝ :=
  if j = 0 then
    max 0 ((3 : ℝ) - 5 / 3) / Narayanan53CoreC4.Phi x
  else if j = 1 then
    max 0 ((3 : ℝ) - 6 / 3) / Narayanan53CoreC4.Phi x
  else if j = 2 then
    max 0 ((3 : ℝ) - 10 / 3) / Narayanan53CoreC4.Phi x
  else
    max 0 ((3 : ℝ) - 9 / 3) / Narayanan53CoreC4.Phi x

noncomputable def zeroLossNormalizer (x : ℝ) (j : Fin 4) : ℝ :=
  if j = 0 then
    3 / (2 * Narayanan53CoreC4.Phi x)
  else if j = 1 then
    4 / (3 * Narayanan53CoreC4.Phi x)
  else
    5 / (6 * Narayanan53CoreC4.Phi x)

noncomputable def receiverOriginalK
    (x : ℝ) (m da db dc eta : ℕ) (j : Fin 4) : ℝ :=
  if j = 0 then
    ((m : ℝ) + (dc : ℝ) + 1 + (eta : ℝ)) /
      (3 * Narayanan53CoreC4.Phi x)
  else if j = 1 then
    ((m : ℝ) + (da : ℝ) + 1 + (eta : ℝ)) /
      (3 * Narayanan53CoreC4.Phi x)
  else if j = 2 then
    mixedOriginalK x m (da + eta + 1) (db + 2)
  else
    mixedOriginalK x m (db + 2) (dc + eta + 1)

noncomputable def receiverNormalizer
    (x : ℝ) (m da db dc eta tab tbc : ℕ) (j : Fin 4) : ℝ :=
  if j = 0 then
    ((m : ℝ) + (dc : ℝ) + 1 + (eta : ℝ)) /
      (3 * Narayanan53CoreC4.Phi x)
  else if j = 1 then
    ((m : ℝ) + (da : ℝ) + 1 + (eta : ℝ)) /
      (3 * Narayanan53CoreC4.Phi x)
  else if j = 2 then
    ((da : ℝ) + (db : ℝ) + (tab : ℝ) + 4 + 2 * (eta : ℝ)) /
      (6 * Narayanan53CoreC4.Phi x)
  else
    ((db : ℝ) + (dc : ℝ) + (tbc : ℝ) + 4 + 2 * (eta : ℝ)) /
      (6 * Narayanan53CoreC4.Phi x)

noncomputable def qualifiedShortSlots
    {I : Type*} [DecidableEq I]
    (K : Fin 4 → ℝ) (B : Fin 4 → Finset I) : Finset I := by
  classical
  exact ((Finset.univ : Finset (Fin 4)).filter
    (fun j => 1 ≤ K j)).biUnion B

noncomputable def receiverPairMass
    (m da db dc eta tab tbc : ℕ) (j : Fin 4) : ℝ :=
  if j = 0 then
    1 / (2 * ((m : ℝ) + (dc : ℝ) + 1 + (eta : ℝ)))
  else if j = 1 then
    1 / (2 * ((m : ℝ) + (da : ℝ) + 1 + (eta : ℝ)))
  else if j = 2 then
    if m + 1 ≤ da + db + eta then
      1 / ((da : ℝ) + (db : ℝ) + (tab : ℝ) + 4 + 2 * (eta : ℝ))
    else 0
  else
    if m + 1 ≤ db + dc + eta then
      1 / ((db : ℝ) + (dc : ℝ) + (tbc : ℝ) + 4 + 2 * (eta : ℝ))
    else 0

noncomputable def receiverIncrementFactor
    (eta : ℕ) (ha hb hc : ℝ) (j : Fin 4) : ℝ :=
  if j = 0 then 0
  else if j = 1 then 0
  else if j = 2 then hb + 2 * ha / (1 + (eta : ℝ))
  else hb + 2 * hc / (1 + (eta : ℝ))

noncomputable def longK25 (x : ℝ) : ℝ :=
  6 * (3 * x - 28) / (7 * x - 4)

noncomputable def longAlpha6 (x : ℝ) : ℝ :=
  6 / (x - 19)

noncomputable def longK20 (x : ℝ) : ℝ :=
  6 * (3 * x - 23) / (7 * x - 4)

noncomputable def longAlpha5 (x : ℝ) : ℝ :=
  5 / (x - 16)

noncomputable def commonColumnBound (x : ℝ) : ℝ :=
  (2 / 3 : ℝ) +
    x * (x - 11) / (2 * (x - 16) * (3 * x - 23))

noncomputable def commonColumnMargin (x : ℝ) : ℝ :=
  (3 * x ^ 2 - 109 * x + 736) /
    (6 * (x - 16) * (3 * x - 23))

private theorem phi_six (x : ℝ) (hx : 6 ≤ x) :
    Narayanan53CoreC4.Phi x = (7 * x - 4) / (6 * (x - 1)) ∧
    (7 / 6 : ℝ) < Narayanan53CoreC4.Phi x ∧
    Narayanan53CoreC4.Phi x ≤ (19 / 15 : ℝ) ∧
    0 < Narayanan53CoreC4.Phi x := by
  have hx1 : 0 < x - 1 := by linarith
  have hid : Narayanan53CoreC4.Phi x = (7 * x - 4) / (6 * (x - 1)) := by
    unfold Narayanan53CoreC4.Phi
    field_simp (disch := linarith)
    ring
  have hsplit : Narayanan53CoreC4.Phi x = (7 / 6 : ℝ) + 1 / (2 * (x - 1)) := by
    unfold Narayanan53CoreC4.Phi
    field_simp (disch := linarith)
    ring
  have hlower : (7 / 6 : ℝ) < Narayanan53CoreC4.Phi x := by
    rw [hsplit]
    have : 0 < 1 / (2 * (x - 1)) := div_pos (by norm_num) (by positivity)
    linarith
  have hupper : Narayanan53CoreC4.Phi x ≤ (19 / 15 : ℝ) := by
    have hfrac : x / (2 * (x - 1)) ≤ (3 / 5 : ℝ) := by
      apply (div_le_iff₀ (by positivity : 0 < 2 * (x - 1))).mpr
      nlinarith
    unfold Narayanan53CoreC4.Phi
    linarith
  exact ⟨hid, hlower, hupper, by linarith⟩

private theorem phi_twenty_eight (x : ℝ) (hx : 28 ≤ x) :
    Narayanan53CoreC4.Phi x = (7 * x - 4) / (6 * (x - 1)) ∧
    (7 / 6 : ℝ) < Narayanan53CoreC4.Phi x ∧
    Narayanan53CoreC4.Phi x ≤ (32 / 27 : ℝ) ∧
    0 < Narayanan53CoreC4.Phi x := by
  have h := Narayanan53CoreC4.one_core_parameter_certificate x hx
  exact ⟨h.1, h.2.1, h.2.2.1, by linarith [h.2.1]⟩

private theorem qualified_sum {I : Type*} [DecidableEq I]
    (K : Fin 4 → ℝ) (B : Fin 4 → Finset I) (f : I → ℝ)
    (hdisjoint : ∀ j k : Fin 4, j ≠ k → Disjoint (B j) (B k)) :
    (∑ i ∈ qualifiedShortSlots K B, f i) =
      ∑ j : Fin 4, if 1 ≤ K j then ∑ i ∈ B j, f i else 0 := by
  classical
  unfold qualifiedShortSlots
  rw [Finset.sum_biUnion (fun j _ k _ hjk => hdisjoint j k hjk)]
  rw [Finset.sum_filter]

private theorem qualified_mem {I : Type*} [DecidableEq I]
    (K : Fin 4 → ℝ) (B : Fin 4 → Finset I) (i : I) :
    i ∈ qualifiedShortSlots K B ↔ ∃ j : Fin 4, 1 ≤ K j ∧ i ∈ B j := by
  classical
  simp [qualifiedShortSlots]

private theorem qualified_group_mem {I : Type*} [DecidableEq I]
    (K : Fin 4 → ℝ) (B : Fin 4 → Finset I)
    (hdisjoint : ∀ j k : Fin 4, j ≠ k → Disjoint (B j) (B k))
    (j : Fin 4) (i : I) (hi : i ∈ B j) :
    (i ∈ qualifiedShortSlots K B ↔ 1 ≤ K j) := by
  rw [qualified_mem]
  constructor
  · rintro ⟨k, hk, hik⟩
    by_cases hkj : k = j
    · simpa [hkj] using hk
    · exact False.elim (Finset.disjoint_left.mp (hdisjoint k j hkj) hik hi)
  · intro hj
    exact ⟨j, hj, hi⟩

private theorem raw_short_mass {I : Type*} [DecidableEq I]
    (B : Fin 4 → Finset I) (w : I → ℝ) (x : ℝ)
    (hdisjoint : ∀ j k : Fin 4, j ≠ k → Disjoint (B j) (B k))
    (hcard : ∀ j : Fin 4, (B j).card = 2)
    (hwshort : ∀ j : Fin 4, ∀ i ∈ B j,
      w i = 1 / (12 * Narayanan53CoreC4.Phi x)) :
    Narayanan52MixedProfiles.rawMass (Narayanan53CoreC4.typeBSlots B) w =
      2 / (3 * Narayanan53CoreC4.Phi x) := by
  unfold Narayanan52MixedProfiles.rawMass Narayanan53CoreC4.typeBSlots
  rw [Finset.sum_biUnion (fun j _ k _ hjk => hdisjoint j k hjk)]
  have hgroup : ∀ j : Fin 4, (∑ i ∈ B j, w i) =
      2 * (1 / (12 * Narayanan53CoreC4.Phi x)) := by
    intro j
    rw [Finset.sum_congr rfl (fun i hi => hwshort j i hi)]
    simp [hcard j]
  simp_rw [hgroup]
  norm_num
  ring

private theorem normal_slack_eq {I : Type*} [DecidableEq I]
    (S : Finset I) (w W : I → ℝ) :
    Narayanan52MixedProfiles.normalSlack S w W =
      Narayanan52MixedProfiles.rawMass S w -
        Narayanan51ShiftedRoot.normalizedLoad S w W := by
  unfold Narayanan52MixedProfiles.normalSlack Narayanan52MixedProfiles.rawMass
    Narayanan51ShiftedRoot.normalizedLoad
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem counted_missing_slot_repair
    {I : Type*} [DecidableEq I]
    (U L Q C Z : Finset I) (w W δ : I → ℝ) (b : ℝ) (c : ℕ)
    (hLU : L ⊆ U) (hQL : Q ⊆ L) (hCQ : C ⊆ Q)
    (hZ : Z ⊆ U \ L)
    (hmass : Narayanan52MixedProfiles.rawMass U w = 1)
    (hw : ∀ i ∈ U, 0 ≤ w i)
    (hW : ∀ i ∈ Q, 1 ≤ W i)
    (hb : 0 ≤ b)
    (hCcard : C.card ≤ 2)
    (hZcard : 2 * c ≤ Z.card)
    (hconst : ∀ i ∈ C ∪ Z, w i = b)
    (hδ : ∀ i ∈ Q, 0 ≤ δ i)
    (hδoutside : ∀ i ∈ Q, i ∉ C → δ i = 0)
    (hδcap : ∀ i ∈ C, δ i ≤ (c : ℝ) * (w i / W i)) :
    Narayanan51ShiftedRoot.addedLoad Q δ ≤ 2 * (c : ℝ) * b ∧
    2 * (c : ℝ) * b ≤
      Narayanan52MixedProfiles.missingSlack U L w ∧
    Narayanan51ShiftedRoot.addedLoad Q δ ≤
      Narayanan52MixedProfiles.missingSlack U L w ∧
    1 - Narayanan51ShiftedRoot.normalizedLoad Q w W =
      Narayanan52MixedProfiles.missingSlack U L w +
      Narayanan52MixedProfiles.gateSlack L Q w +
      Narayanan52MixedProfiles.normalSlack Q w W ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q δ ≤ 1 := by
  have hc : (0 : ℝ) ≤ (c : ℝ) := Nat.cast_nonneg c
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
  exact ⟨hadd, hmissing, hadd.trans hmissing, hledger, by linarith⟩

theorem mixed_original_gate_nat
    (x : ℝ) (m a b : ℕ)
    (hx : 28 ≤ x) (hm : 3 ≤ m) :
    (1 ≤ mixedOriginalK x m a b ↔ m + 4 ≤ a + b) := by
  obtain ⟨_, hPhiLower, hPhiUpper, hPhiPos⟩ := phi_twenty_eight x hx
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
    nlinarith

theorem long_original_gate_25
    (x ell m r : ℝ)
    (hx : 28 ≤ x) (hell : x - 1 ≤ ell) (hm : 3 ≤ m)
    (hr0 : 0 ≤ r) (hr25 : r ≤ 25) :
    longK25 x ≤ max 0 (m - r / ell) / Narayanan53CoreC4.Phi x := by
  obtain ⟨hPhi, _, _, hPhiPos⟩ := phi_twenty_eight x hx
  have hx1 : 0 < x - 1 := by linarith
  have hellpos : 0 < ell := lt_of_lt_of_le hx1 hell
  have hratio : r / ell ≤ 25 / (x - 1) := by
    calc
      r / ell ≤ 25 / ell := div_le_div_of_nonneg_right hr25 hellpos.le
      _ ≤ 25 / (x - 1) :=
        div_le_div_of_nonneg_left (by norm_num) hx1 hell
  have hnum : 3 - 25 / (x - 1) ≤ max 0 (m - r / ell) := by
    have : 3 - 25 / (x - 1) ≤ m - r / ell := by linarith
    exact this.trans (le_max_right _ _)
  calc
    longK25 x = (3 - 25 / (x - 1)) / Narayanan53CoreC4.Phi x := by
      rw [hPhi]
      unfold longK25
      field_simp (disch := linarith)
      ring
    _ ≤ max 0 (m - r / ell) / Narayanan53CoreC4.Phi x :=
      div_le_div_of_nonneg_right hnum hPhiPos.le

theorem long_original_gate_20
    (x ell m r : ℝ)
    (hx : 28 ≤ x) (hell : x - 1 ≤ ell) (hm : 3 ≤ m)
    (hr0 : 0 ≤ r) (hr20 : r ≤ 20) :
    longK20 x ≤ max 0 (m - r / ell) / Narayanan53CoreC4.Phi x := by
  obtain ⟨hPhi, _, _, hPhiPos⟩ := phi_twenty_eight x hx
  have hx1 : 0 < x - 1 := by linarith
  have hellpos : 0 < ell := lt_of_lt_of_le hx1 hell
  have hratio : r / ell ≤ 20 / (x - 1) := by
    calc
      r / ell ≤ 20 / ell := div_le_div_of_nonneg_right hr20 hellpos.le
      _ ≤ 20 / (x - 1) :=
        div_le_div_of_nonneg_left (by norm_num) hx1 hell
  have hnum : 3 - 20 / (x - 1) ≤ max 0 (m - r / ell) := by
    have : 3 - 20 / (x - 1) ≤ m - r / ell := by linarith
    exact this.trans (le_max_right _ _)
  calc
    longK20 x = (3 - 20 / (x - 1)) / Narayanan53CoreC4.Phi x := by
      rw [hPhi]
      unfold longK20
      field_simp (disch := linarith)
      ring
    _ ≤ max 0 (m - r / ell) / Narayanan53CoreC4.Phi x :=
      div_le_div_of_nonneg_right hnum hPhiPos.le

theorem shared_core_parameter_certificate
    (x : ℝ) (hx : 28 ≤ x) :
    Narayanan53CoreC4.Phi x = (7 * x - 4) / (6 * (x - 1)) ∧
    (7 / 6 : ℝ) < Narayanan53CoreC4.Phi x ∧
    Narayanan53CoreC4.Phi x ≤ (32 / 27 : ℝ) ∧
    2 / (3 * Narayanan53CoreC4.Phi x) +
      x / (2 * (x - 1) * Narayanan53CoreC4.Phi x) = 1 ∧
    0 < x - 19 ∧
    0 < x - 16 ∧
    0 < 3 * x - 23 ∧
    0 ≤ longAlpha5 x ∧
    longAlpha5 x ≤ longAlpha6 x ∧
    1 < longK25 x ∧
    longK25 x ≤ longK20 x ∧
    longK25 x - (1 + longAlpha6 x) =
      ((x - 28) * (11 * x - 107) + 144) /
        ((7 * x - 4) * (x - 19)) ∧
    1 + longAlpha6 x ≤ longK25 x ∧
    1 + longAlpha5 x ≤ longK20 x ∧
    (x / (2 * (x - 1) * Narayanan53CoreC4.Phi x)) / longK20 x =
      x / (2 * (3 * x - 23)) ∧
    (1 + longAlpha5 x) * (x / (2 * (3 * x - 23))) =
      x * (x - 11) / (2 * (x - 16) * (3 * x - 23)) ∧
    1 - commonColumnBound x = commonColumnMargin x ∧
    (121 / 122 : ℝ) - commonColumnBound x =
      (x - 28) * (87 * x - 782) /
        (183 * (x - 16) * (3 * x - 23)) ∧
    (1 / 122 : ℝ) ≤ commonColumnMargin x ∧
    commonColumnBound x ≤ (121 / 122 : ℝ) ∧
    commonColumnBound x < 1 := by
  obtain ⟨hPhi, hPhiLower, hPhiUpper, hPhiPos⟩ := phi_twenty_eight x hx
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
    hmargin, hcomparison, by linarith, hbound, by linarith⟩

theorem receiver_original_qualification
    (x : ℝ) (m da db dc eta tab tbc : ℕ)
    (hx : 28 ≤ x) (hm : 3 ≤ m) (heta : eta ≤ 1) :
    (∀ j : Fin 4,
      (1 ≤ receiverOriginalK x m da db dc eta j ↔
        j = 0 ∨ j = 1 ∨
        (j = 2 ∧ m + 1 ≤ da + db + eta) ∨
        (j = 3 ∧ m + 1 ≤ db + dc + eta))) ∧
    (∀ j : Fin 4,
      1 ≤ receiverOriginalK x m da db dc eta j →
        1 ≤ receiverNormalizer x m da db dc eta tab tbc j) ∧
    (∀ j : Fin 4,
      (if 1 ≤ receiverOriginalK x m da db dc eta j then
        2 * ((1 / (12 * Narayanan53CoreC4.Phi x)) /
          receiverNormalizer x m da db dc eta tab tbc j)
       else 0) = receiverPairMass m da db dc eta tab tbc j) := by
  obtain ⟨_, _, hPhiUpper, hPhiPos⟩ := phi_twenty_eight x hx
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
  · change (if 1 ≤ receiverOriginalK x m da db dc eta 0 then
        2 * ((1 / (12 * Narayanan53CoreC4.Phi x)) /
          receiverNormalizer x m da db dc eta tab tbc 0) else 0) =
        receiverPairMass m da db dc eta tab tbc 0
    rw [if_pos hg0]
    norm_num [receiverNormalizer, receiverPairMass]
    field_simp (disch := linarith)
    ring
  · change (if 1 ≤ receiverOriginalK x m da db dc eta 1 then
        2 * ((1 / (12 * Narayanan53CoreC4.Phi x)) /
          receiverNormalizer x m da db dc eta tab tbc 1) else 0) =
        receiverPairMass m da db dc eta tab tbc 1
    rw [if_pos hg1]
    norm_num [receiverNormalizer, receiverPairMass]
    field_simp (disch := linarith)
    ring
  · change (if 1 ≤ receiverOriginalK x m da db dc eta 2 then
        2 * ((1 / (12 * Narayanan53CoreC4.Phi x)) /
          receiverNormalizer x m da db dc eta tab tbc 2) else 0) =
        receiverPairMass m da db dc eta tab tbc 2
    by_cases hg : m + 1 ≤ da + db + eta
    · rw [if_pos (hg2.mpr hg)]
      norm_num [receiverNormalizer, receiverPairMass, hg]
      field_simp (disch := linarith)
      ring
    · rw [if_neg (by simpa [hg2] using hg)]
      simp [receiverPairMass, hg]
  · change (if 1 ≤ receiverOriginalK x m da db dc eta 3 then
        2 * ((1 / (12 * Narayanan53CoreC4.Phi x)) /
          receiverNormalizer x m da db dc eta tab tbc 3) else 0) =
        receiverPairMass m da db dc eta tab tbc 3
    by_cases hg : m + 1 ≤ db + dc + eta
    · rw [if_pos (hg3.mpr hg)]
      norm_num [receiverNormalizer, receiverPairMass, hg]
      field_simp (disch := linarith)
      ring
    · rw [if_neg (by simpa [hg3] using hg)]
      simp [receiverPairMass, hg]

theorem literal312_pool_no_withdrawal
    {I : Type*} [DecidableEq I]
    (Q L : Finset I) (B : Fin 4 → Finset I)
    (w K W : I → ℝ) (x : ℝ)
    (hx : 6 ≤ x)
    (hLQ : L ⊆ Q)
    (hshort : Q \ L = qualifiedShortSlots (zeroLossOriginalK x) B)
    (hdisjoint : ∀ j k : Fin 4, j ≠ k → Disjoint (B j) (B k))
    (hshortLong : Disjoint (Narayanan53CoreC4.typeBSlots B) L)
    (hcard : ∀ j : Fin 4, (B j).card = 2)
    (hw : ∀ i ∈ Q ∪ Narayanan53CoreC4.typeBSlots B, 0 ≤ w i)
    (hwshort : ∀ j : Fin 4, ∀ i ∈ B j,
      w i = 1 / (12 * Narayanan53CoreC4.Phi x))
    (hKshort : ∀ j : Fin 4, ∀ i ∈ B j, K i = zeroLossOriginalK x j)
    (hWshort : ∀ j : Fin 4, ∀ i ∈ B j, W i = zeroLossNormalizer x j)
    (hKlong : ∀ i ∈ L, 1 ≤ K i)
    (hWlong : ∀ i ∈ L, K i ≤ W i)
    (hrawLong : Narayanan52MixedProfiles.rawMass L w ≤
      x / (2 * (x - 1) * Narayanan53CoreC4.Phi x)) :
    (∀ j : Fin 4, (1 ≤ zeroLossOriginalK x j ↔ j = 0)) ∧
    1 < zeroLossOriginalK x 0 ∧
    zeroLossOriginalK x 0 < zeroLossNormalizer x 0 ∧
    zeroLossOriginalK x 1 < 1 ∧
    1 < zeroLossNormalizer x 1 ∧
    qualifiedShortSlots (zeroLossOriginalK x) B = B 0 ∧
    Q \ L = B 0 ∧
    Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W = (1 / 9 : ℝ) ∧
    Narayanan52MixedProfiles.rawMass (Narayanan53CoreC4.typeBSlots B) w =
      2 / (3 * Narayanan53CoreC4.Phi x) ∧
    Narayanan52MixedProfiles.rawMass
        (Narayanan53CoreC4.typeBSlots B \ Q) w =
      1 / (2 * Narayanan53CoreC4.Phi x) ∧
    Narayanan52MixedProfiles.normalSlack (Q \ L) w W =
      1 / (6 * Narayanan53CoreC4.Phi x) - (1 / 9 : ℝ) ∧
    (1 / 9 : ℝ) ≤ Narayanan51ShiftedRoot.normalizedLoad Q w W ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W ≤
      (1 / 9 : ℝ) + 3 * x / (7 * x - 4) ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W + (2 / 5 : ℝ) ≤
      1 - (19 * x - 88) / (45 * (7 * x - 4)) ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W + (2 / 5 : ℝ) ≤
      1 - (13 / 855 : ℝ) ∧
    Narayanan50CoupledRestoration.withdrawalFraction
      (Narayanan51ShiftedRoot.normalizedLoad Q w W) (2 / 5 : ℝ) = 0 := by
  classical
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
  have hQminus : Q \ L = B 0 := hshort.trans hslots
  have hshortload : Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W = (1 / 9 : ℝ) := by
    rw [hQminus]
    calc
      Narayanan51ShiftedRoot.normalizedLoad (B 0) w W = ∑ i ∈ B 0, (1 / 18 : ℝ) := by
        apply Finset.sum_congr rfl
        intro i hi
        rw [hwshort 0 i hi, hWshort 0 i hi]
        norm_num [zeroLossNormalizer]
        field_simp (disch := linarith)
        norm_num
      _ = (1 / 9 : ℝ) := by norm_num [hcard]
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
  have hrejectSet : Narayanan53CoreC4.typeBSlots B \ Q =
      Narayanan53CoreC4.typeBSlots B \ B 0 := by
    ext i
    simp only [Finset.mem_sdiff]
    constructor
    · rintro ⟨hi, hnot⟩
      exact ⟨hi, fun hi0 => hnot ((hinQ i hi).mpr hi0)⟩
    · rintro ⟨hi, hnot⟩
      exact ⟨hi, fun hiQ => hnot ((hinQ i hi).mp hiQ)⟩
  have hreject : Narayanan52MixedProfiles.rawMass
      (Narayanan53CoreC4.typeBSlots B \ Q) w =
        1 / (2 * Narayanan53CoreC4.Phi x) := by
    have hsplit : Narayanan52MixedProfiles.rawMass
        (Narayanan53CoreC4.typeBSlots B \ B 0) w +
        Narayanan52MixedProfiles.rawMass (B 0) w =
          Narayanan52MixedProfiles.rawMass (Narayanan53CoreC4.typeBSlots B) w :=
      Finset.sum_sdiff hB0T
    rw [hrejectSet]
    rw [hraw0, hraw] at hsplit
    calc
      Narayanan52MixedProfiles.rawMass (Narayanan53CoreC4.typeBSlots B \ B 0) w =
          2 / (3 * Narayanan53CoreC4.Phi x) - 1 / (6 * Narayanan53CoreC4.Phi x) := by
        linarith
      _ = 1 / (2 * Narayanan53CoreC4.Phi x) := by ring
  have hnormal : Narayanan52MixedProfiles.normalSlack (Q \ L) w W =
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
  have hnormsplit : Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W +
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
    hraw, hreject, hnormal, hlower, hupper, hmargin, huniform, hwithdraw⟩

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


theorem shared_core_complete_column
    {I : Type*} [DecidableEq I]
    (U Q L : Finset I) (B : Fin 4 → Finset I)
    (w K W δ : I → ℝ) (x : ℝ)
    (m da db dc eta tab tbc : ℕ) (ha hb hc : ℝ)
    (hx : 28 ≤ x) (hm : 3 ≤ m) (heta : eta ≤ 1)
    (hha : 0 ≤ ha) (hhb : 0 ≤ hb) (hhc : 0 ≤ hc)
    (hshared : ha + hb + hc ≤ 1)
    (hgeomA : 0 < ha → da = 2 ∧ db ≤ 2)
    (hgeomB : 0 < hb → db = 2 ∧ da ≤ 2 ∧ dc ≤ 2)
    (hgeomC : 0 < hc → dc = 2 ∧ db ≤ 2)
    (hformal : U = Narayanan53CoreC4.typeBSlots B ∪ L)
    (hqualified : Q =
      qualifiedShortSlots (receiverOriginalK x m da db dc eta) B ∪ L)
    (hshortLong : Disjoint (Narayanan53CoreC4.typeBSlots B) L)
    (hdisjoint : ∀ j k : Fin 4, j ≠ k → Disjoint (B j) (B k))
    (hcard : ∀ j : Fin 4, (B j).card = 2)
    (hw : ∀ i ∈ U, 0 ≤ w i)
    (hwshort : ∀ j : Fin 4, ∀ i ∈ B j,
      w i = 1 / (12 * Narayanan53CoreC4.Phi x))
    (hKshort : ∀ j : Fin 4, ∀ i ∈ B j,
      K i = receiverOriginalK x m da db dc eta j)
    (hWshort : ∀ j : Fin 4, ∀ i ∈ B j,
      W i = receiverNormalizer x m da db dc eta tab tbc j)
    (hKlong : ∀ i ∈ L, longK20 x ≤ K i)
    (hWlong : ∀ i ∈ L, K i ≤ W i)
    (hrawLong : Narayanan52MixedProfiles.rawMass L w =
      x / (2 * (x - 1) * Narayanan53CoreC4.Phi x))
    (hδ : ∀ i ∈ U, 0 ≤ δ i)
    (hδoutside : ∀ i ∈ U, i ∉ Q → δ i = 0)
    (hδshort : ∀ j : Fin 4, ∀ i ∈ B j, i ∈ Q →
      δ i ≤ receiverIncrementFactor eta ha hb hc j * (w i / W i))
    (hδlong : ∀ i ∈ L, δ i ≤ longAlpha5 x * (w i / W i)) :
    Q ⊆ U ∧
    (∀ i ∈ U, (i ∈ Q ↔ 1 ≤ K i)) ∧
    (∀ i ∈ Q, 1 ≤ W i) ∧
    Narayanan52MixedProfiles.rawMass (Narayanan53CoreC4.typeBSlots B) w =
      2 / (3 * Narayanan53CoreC4.Phi x) ∧
    Narayanan52MixedProfiles.rawMass U w = 1 ∧
    Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W =
      (∑ j : Fin 4, receiverPairMass m da db dc eta tab tbc j) ∧
    Narayanan51ShiftedRoot.addedLoad (Q \ L) δ ≤
      (∑ j : Fin 4,
        receiverIncrementFactor eta ha hb hc j *
          receiverPairMass m da db dc eta tab tbc j) ∧
    Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W +
        Narayanan51ShiftedRoot.addedLoad (Q \ L) δ ≤ (2 / 3 : ℝ) ∧
    Narayanan51ShiftedRoot.normalizedLoad L w W ≤
      x / (2 * (3 * x - 23)) ∧
    Narayanan51ShiftedRoot.addedLoad L δ ≤
      longAlpha5 x * Narayanan51ShiftedRoot.normalizedLoad L w W ∧
    Narayanan51ShiftedRoot.normalizedLoad L w W +
        Narayanan51ShiftedRoot.addedLoad L δ ≤
      x * (x - 11) / (2 * (x - 16) * (3 * x - 23)) ∧
    1 - Narayanan51ShiftedRoot.normalizedLoad Q w W =
      Narayanan52MixedProfiles.gateSlack U Q w +
      Narayanan52MixedProfiles.normalSlack (Q \ L) w W +
      Narayanan52MixedProfiles.normalSlack L w W ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q δ ≤ commonColumnBound x ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q δ ≤ (121 / 122 : ℝ) ∧
    Narayanan51ShiftedRoot.addedLoad Q δ + (1 / 122 : ℝ) ≤
      Narayanan52MixedProfiles.gateSlack U Q w +
      Narayanan52MixedProfiles.normalSlack (Q \ L) w W +
      Narayanan52MixedProfiles.normalSlack L w W ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q δ < 1 := by
  classical
  obtain ⟨hPhi, hPhiLower, hPhiUpper, hbudget, hx19, hx16, hx23,
    ha5, haa, hk25, hkk, hdiff, hfit6, hfit5, hlongID, hincrement,
    hmargin, hcomparison, hmarginBound, hbound, hstrict⟩ :=
      shared_core_parameter_certificate x hx
  obtain ⟨hqualification, hnormalizer, hpair⟩ :=
    receiver_original_qualification x m da db dc eta tab tbc hx hm heta
  obtain ⟨hpair0, hfactor0, hscalar⟩ :=
    receiver_short_scalar_bound m da db dc eta tab tbc ha hb hc
      hm heta hha hhb hhc hshared hgeomA hgeomB hgeomC
  have hk20 : 1 < longK20 x := hk25.trans_le hkk
  have hk20pos : 0 < longK20 x := by linarith
  have hTsub : ∀ j : Fin 4, B j ⊆ Narayanan53CoreC4.typeBSlots B := by
    intro j i hi
    exact Finset.mem_biUnion.mpr ⟨j, Finset.mem_univ _, hi⟩
  have hSsub : qualifiedShortSlots (receiverOriginalK x m da db dc eta) B ⊆
      Narayanan53CoreC4.typeBSlots B := by
    intro i hi
    obtain ⟨j, _, hij⟩ := (qualified_mem _ B i).mp hi
    exact hTsub j hij
  have hLQ : L ⊆ Q := by
    intro i hi
    rw [hqualified]
    exact Finset.mem_union_right _ hi
  have hQU : Q ⊆ U := by
    intro i hi
    rw [hformal]
    rw [hqualified] at hi
    rcases Finset.mem_union.mp hi with hiS | hiL
    · exact Finset.mem_union_left _ (hSsub hiS)
    · exact Finset.mem_union_right _ hiL
  have hQminus : Q \ L =
      qualifiedShortSlots (receiverOriginalK x m da db dc eta) B := by
    ext i
    constructor
    · intro hi
      obtain ⟨hiQ, hiNotL⟩ := Finset.mem_sdiff.mp hi
      rw [hqualified] at hiQ
      exact (Finset.mem_union.mp hiQ).resolve_right hiNotL
    · intro hi
      apply Finset.mem_sdiff.mpr
      constructor
      · rw [hqualified]
        exact Finset.mem_union_left _ hi
      · exact fun hiL => Finset.disjoint_left.mp hshortLong (hSsub hi) hiL
  have hshortQ : ∀ j : Fin 4, 1 ≤ receiverOriginalK x m da db dc eta j → B j ⊆ Q := by
    intro j hj i hi
    rw [hqualified]
    exact Finset.mem_union_left _ ((qualified_mem _ B i).mpr ⟨j, hj, hi⟩)
  have hgate : ∀ i ∈ U, (i ∈ Q ↔ 1 ≤ K i) := by
    intro i hi
    by_cases hiL : i ∈ L
    · have hiQ := hLQ hiL
      have hiK : 1 ≤ K i := hk20.le.trans (hKlong i hiL)
      exact iff_of_true hiQ hiK
    · have hiT : i ∈ Narayanan53CoreC4.typeBSlots B := by
        rw [hformal] at hi
        exact (Finset.mem_union.mp hi).resolve_right hiL
      obtain ⟨j, _, hij⟩ := Finset.mem_biUnion.mp hiT
      rw [hKshort j i hij, hqualified]
      simp only [Finset.mem_union, hiL, or_false]
      exact qualified_group_mem _ B hdisjoint j i hij
  have hWQ : ∀ i ∈ Q, 1 ≤ W i := by
    intro i hi
    rw [hqualified] at hi
    rcases Finset.mem_union.mp hi with hiS | hiL
    · obtain ⟨j, hj, hij⟩ := (qualified_mem _ B i).mp hiS
      rw [hWshort j i hij]
      exact hnormalizer j hj
    · exact hk20.le.trans ((hKlong i hiL).trans (hWlong i hiL))
  have hrawShort : Narayanan52MixedProfiles.rawMass
      (Narayanan53CoreC4.typeBSlots B) w =
        2 / (3 * Narayanan53CoreC4.Phi x) :=
    raw_short_mass B w x hdisjoint hcard hwshort
  have hrawU : Narayanan52MixedProfiles.rawMass U w = 1 := by
    have hsplit : Narayanan52MixedProfiles.rawMass U w =
        Narayanan52MixedProfiles.rawMass (Narayanan53CoreC4.typeBSlots B) w +
          Narayanan52MixedProfiles.rawMass L w := by
      unfold Narayanan52MixedProfiles.rawMass
      rw [hformal, Finset.sum_union hshortLong]
    rw [hsplit, hrawShort, hrawLong]
    exact hbudget
  have hgroup : ∀ j : Fin 4,
      Narayanan51ShiftedRoot.normalizedLoad (B j) w W =
        2 * ((1 / (12 * Narayanan53CoreC4.Phi x)) /
          receiverNormalizer x m da db dc eta tab tbc j) := by
    intro j
    unfold Narayanan51ShiftedRoot.normalizedLoad
    rw [Finset.sum_congr rfl (fun i hi => by rw [hwshort j i hi, hWshort j i hi])]
    simp [hcard j]
  have hshortload : Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W =
      (∑ j : Fin 4, receiverPairMass m da db dc eta tab tbc j) := by
    rw [hQminus]
    unfold Narayanan51ShiftedRoot.normalizedLoad
    rw [qualified_sum _ B (fun i => w i / W i) hdisjoint]
    apply Finset.sum_congr rfl
    intro j _
    change (if 1 ≤ receiverOriginalK x m da db dc eta j then
      Narayanan51ShiftedRoot.normalizedLoad (B j) w W else 0) = _
    rw [hgroup j]
    exact hpair j
  have haddgroup : ∀ j : Fin 4,
      (if 1 ≤ receiverOriginalK x m da db dc eta j then
        Narayanan51ShiftedRoot.addedLoad (B j) δ else 0) ≤
      receiverIncrementFactor eta ha hb hc j * receiverPairMass m da db dc eta tab tbc j := by
    intro j
    by_cases hj : 1 ≤ receiverOriginalK x m da db dc eta j
    · rw [if_pos hj]
      have hpairj : 2 * ((1 / (12 * Narayanan53CoreC4.Phi x)) /
          receiverNormalizer x m da db dc eta tab tbc j) =
          receiverPairMass m da db dc eta tab tbc j := by
        simpa only [hj, ↓reduceIte] using hpair j
      calc
        Narayanan51ShiftedRoot.addedLoad (B j) δ ≤
            receiverIncrementFactor eta ha hb hc j *
              Narayanan51ShiftedRoot.normalizedLoad (B j) w W := by
          unfold Narayanan51ShiftedRoot.addedLoad Narayanan51ShiftedRoot.normalizedLoad
          rw [Finset.mul_sum]
          exact Finset.sum_le_sum (fun i hi => hδshort j i hi (hshortQ j hj hi))
        _ = receiverIncrementFactor eta ha hb hc j *
            receiverPairMass m da db dc eta tab tbc j := by rw [hgroup j, hpairj]
    · have hpairj : receiverPairMass m da db dc eta tab tbc j = 0 := by
        simpa only [hj, ↓reduceIte] using (hpair j).symm
      simp [hj, hpairj]
  have hshortadded : Narayanan51ShiftedRoot.addedLoad (Q \ L) δ ≤
      (∑ j : Fin 4, receiverIncrementFactor eta ha hb hc j *
        receiverPairMass m da db dc eta tab tbc j) := by
    rw [hQminus]
    unfold Narayanan51ShiftedRoot.addedLoad
    rw [qualified_sum _ B δ hdisjoint]
    exact Finset.sum_le_sum (fun j _ => haddgroup j)
  have hshortupdated : Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W +
      Narayanan51ShiftedRoot.addedLoad (Q \ L) δ ≤ (2 / 3 : ℝ) := by
    calc
      Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W +
          Narayanan51ShiftedRoot.addedLoad (Q \ L) δ ≤
          (∑ j : Fin 4, receiverPairMass m da db dc eta tab tbc j) +
          (∑ j : Fin 4, receiverIncrementFactor eta ha hb hc j *
            receiverPairMass m da db dc eta tab tbc j) :=
        add_le_add (le_of_eq hshortload) hshortadded
      _ = ∑ j : Fin 4, (1 + receiverIncrementFactor eta ha hb hc j) *
          receiverPairMass m da db dc eta tab tbc j := by
        rw [← Finset.sum_add_distrib]
        apply Finset.sum_congr rfl
        intro j _
        ring
      _ ≤ (2 / 3 : ℝ) := hscalar
  have hlong : Narayanan51ShiftedRoot.normalizedLoad L w W ≤
      x / (2 * (3 * x - 23)) := by
    calc
      Narayanan51ShiftedRoot.normalizedLoad L w W ≤
          Narayanan52MixedProfiles.rawMass L w / longK20 x := by
        unfold Narayanan51ShiftedRoot.normalizedLoad Narayanan52MixedProfiles.rawMass
        rw [Finset.sum_div]
        exact Finset.sum_le_sum fun i hi =>
          div_le_div_of_nonneg_left (hw i (hQU (hLQ hi))) hk20pos
            ((hKlong i hi).trans (hWlong i hi))
      _ = x / (2 * (3 * x - 23)) := by rw [hrawLong]; exact hlongID
  have hlongadded : Narayanan51ShiftedRoot.addedLoad L δ ≤
      longAlpha5 x * Narayanan51ShiftedRoot.normalizedLoad L w W := by
    unfold Narayanan51ShiftedRoot.addedLoad Narayanan51ShiftedRoot.normalizedLoad
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum hδlong
  have hlongupdated : Narayanan51ShiftedRoot.normalizedLoad L w W +
      Narayanan51ShiftedRoot.addedLoad L δ ≤
        x * (x - 11) / (2 * (x - 16) * (3 * x - 23)) := by
    calc
      Narayanan51ShiftedRoot.normalizedLoad L w W +
          Narayanan51ShiftedRoot.addedLoad L δ ≤
          (1 + longAlpha5 x) * Narayanan51ShiftedRoot.normalizedLoad L w W := by
        linarith
      _ ≤ (1 + longAlpha5 x) * (x / (2 * (3 * x - 23))) :=
        mul_le_mul_of_nonneg_left hlong (by linarith)
      _ = x * (x - 11) / (2 * (x - 16) * (3 * x - 23)) := hincrement
  have hnormsplit : Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W +
      Narayanan51ShiftedRoot.normalizedLoad L w W =
        Narayanan51ShiftedRoot.normalizedLoad Q w W := Finset.sum_sdiff hLQ
  have haddsplit : Narayanan51ShiftedRoot.addedLoad (Q \ L) δ +
      Narayanan51ShiftedRoot.addedLoad L δ =
        Narayanan51ShiftedRoot.addedLoad Q δ := Finset.sum_sdiff hLQ
  have hnormalsplit : Narayanan52MixedProfiles.normalSlack (Q \ L) w W +
      Narayanan52MixedProfiles.normalSlack L w W =
        Narayanan52MixedProfiles.normalSlack Q w W := Finset.sum_sdiff hLQ
  have hledger : 1 - Narayanan51ShiftedRoot.normalizedLoad Q w W =
      Narayanan52MixedProfiles.gateSlack U Q w +
      Narayanan52MixedProfiles.normalSlack (Q \ L) w W +
      Narayanan52MixedProfiles.normalSlack L w W := by
    have hfullledger := (Narayanan52MixedProfiles.exact_slot_ledger
      U U Q w W (by rfl) hQU hrawU hw hWQ).1
    have hmissing : Narayanan52MixedProfiles.missingSlack U U w = 0 := by
      simp [Narayanan52MixedProfiles.missingSlack, Narayanan52MixedProfiles.rawMass]
    rw [hmissing] at hfullledger
    linarith
  have htotal : Narayanan51ShiftedRoot.normalizedLoad Q w W +
      Narayanan51ShiftedRoot.addedLoad Q δ ≤ commonColumnBound x := by
    unfold commonColumnBound
    linarith
  have hfull : Narayanan51ShiftedRoot.normalizedLoad Q w W +
      Narayanan51ShiftedRoot.addedLoad Q δ ≤ (121 / 122 : ℝ) := htotal.trans hbound
  have hreserve : Narayanan51ShiftedRoot.addedLoad Q δ + (1 / 122 : ℝ) ≤
      Narayanan52MixedProfiles.gateSlack U Q w +
      Narayanan52MixedProfiles.normalSlack (Q \ L) w W +
      Narayanan52MixedProfiles.normalSlack L w W := by linarith
  exact ⟨hQU, hgate, hWQ, hrawShort, hrawU, hshortload, hshortadded,
    hshortupdated, hlong, hlongadded, hlongupdated, hledger,
    htotal, hfull, hreserve, htotal.trans_lt hstrict⟩

end Narayanan54SharedCoreC4
