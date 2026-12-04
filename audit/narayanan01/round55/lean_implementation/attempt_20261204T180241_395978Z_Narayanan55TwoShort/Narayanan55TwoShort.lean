import Narayanan54SharedCoreC4

namespace Narayanan55TwoShort
open scoped BigOperators

noncomputable def Phi (x : ℝ) : ℝ :=
  (4 / 3 : ℝ) + x / (2 * (x - 1))

noncomputable def oneCoreOriginalK (x : ℝ) (m d : ℕ) : ℝ :=
  max 0 ((m : ℝ) - (2 * (m : ℝ) - (d : ℝ)) / 3) / Phi x

noncomputable def oneCoreW (x : ℝ) (m d : ℕ) : ℝ :=
  ((m : ℝ) + (d : ℝ)) / (3 * Phi x)

noncomputable def twoCoreOriginalK (x : ℝ) (m a b : ℕ) : ℝ :=
  max 0 ((m : ℝ) -
    (4 * (m : ℝ) - (a : ℝ) - (b : ℝ)) / 3) / Phi x

noncomputable def longOriginalK (x m r : ℝ) : ℝ :=
  max 0 (m - r / (x - 1)) / Phi x

noncomputable def longK (x : ℝ) (j : Fin 3) : ℝ :=
  if j = 0 then 18 * (x - 13) / (11 * x - 8)
  else if j = 1 then 18 * (x - 11) / (11 * x - 8)
  else 6 * (3 * x - 28) / (11 * x - 8)

noncomputable def longAlpha (x : ℝ) (j : Fin 3) : ℝ :=
  if j = 0 then 1 / (x - 25)
  else if j = 1 then 1 / (x - 22)
  else 1 / (x - 19)

noncomputable def longRawMass (x : ℝ) : ℝ :=
  x / (2 * (x - 1) * Phi x)

noncomputable def shortMassBound (x : ℝ) (j : Fin 3) (m d : ℕ) : ℝ :=
  if j = 0 then 4 / (3 * (m : ℝ))
  else if j = 1 then 1 / (m : ℝ) +
    (if 6 ≤ d then 1 / (d : ℝ) else 0)
  else 4 / (3 * Phi x)

noncomputable def completeBound (x : ℝ) (j : Fin 3) : ℝ :=
  if j = 0 then (4 / 9 : ℝ) +
    x * (x - 24) / (6 * (x - 25) * (x - 13))
  else if j = 1 then (1 / 2 : ℝ) +
    x * (x - 21) / (6 * (x - 22) * (x - 11))
  else 8 * (x - 1) / (11 * x - 8) +
    x * (x - 18) / (2 * (x - 19) * (3 * x - 28))

noncomputable def completeCeiling (j : Fin 3) : ℝ :=
  if j = 0 then (116 / 135 : ℝ)
  else if j = 1 then (251 / 306 : ℝ)
  else (449 / 450 : ℝ)

noncomputable def qualified {I : Type*} [DecidableEq I]
    (U : Finset I) (K : I → ℝ) : Finset I := by
  classical
  exact U.filter (fun i => 1 ≤ K i)

private theorem phi_facts (x : ℝ) (hx : 28 ≤ x) :
    Phi x = (11 * x - 8) / (6 * (x - 1)) ∧
    (11 / 6 : ℝ) < Phi x ∧ Phi x ≤ (50 / 27 : ℝ) ∧ 0 < Phi x := by
  have hx1 : 0 < x - 1 := by linarith
  have hid : Phi x = (11 * x - 8) / (6 * (x - 1)) := by
    unfold Phi
    field_simp (disch := linarith)
    ring
  have hsplit : Phi x = (11 / 6 : ℝ) + 1 / (2 * (x - 1)) := by
    unfold Phi
    field_simp (disch := linarith)
    ring
  have hlo : (11 / 6 : ℝ) < Phi x := by
    rw [hsplit]
    have : 0 < 1 / (2 * (x - 1)) := div_pos (by norm_num) (by positivity)
    linarith
  have hhi : Phi x ≤ (50 / 27 : ℝ) := by
    have hfrac : x / (2 * (x - 1)) ≤ (14 / 27 : ℝ) := by
      apply (div_le_iff₀ (by positivity : 0 < 2 * (x - 1))).mpr
      nlinarith
    unfold Phi
    linarith
  exact ⟨hid, hlo, hhi, by linarith⟩

theorem one_core_gate_and_normalization
    (x : ℝ) (m d : ℕ) (hx : 28 ≤ x) (hm : 3 ≤ m) :
    oneCoreOriginalK x m d = oneCoreW x m d ∧
    (1 ≤ oneCoreOriginalK x m d ↔ 6 ≤ m + d) ∧
    (1 / (12 * Phi x)) / oneCoreW x m d =
      1 / (4 * ((m : ℝ) + (d : ℝ))) := by
  obtain ⟨_, hPhiLower, hPhiUpper, hPhiPos⟩ := phi_facts x hx
  have hmR : (3 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
  have hdR : (0 : ℝ) ≤ (d : ℝ) := Nat.cast_nonneg d
  have hsum : 0 < (m : ℝ) + (d : ℝ) := by linarith
  have heq : oneCoreOriginalK x m d = oneCoreW x m d := by
    unfold oneCoreOriginalK oneCoreW
    rw [max_eq_right (by linarith : 0 ≤ (m : ℝ) - (2 * (m : ℝ) - (d : ℝ)) / 3)]
    ring
  have hgate : (1 ≤ oneCoreOriginalK x m d ↔ 6 ≤ m + d) := by
    rw [heq]
    unfold oneCoreW
    constructor
    · intro hg
      have hreal := (le_div_iff₀ (by positivity : 0 < 3 * Phi x)).mp hg
      have hgt : (5 : ℝ) < (m : ℝ) + (d : ℝ) := by linarith
      have hnat : 5 < m + d := by exact_mod_cast hgt
      omega
    · intro hg
      have hreal : (6 : ℝ) ≤ (m : ℝ) + (d : ℝ) := by exact_mod_cast hg
      apply (le_div_iff₀ (by positivity : 0 < 3 * Phi x)).mpr
      nlinarith
  refine ⟨heq, hgate, ?_⟩
  unfold oneCoreW
  field_simp
  ring

theorem two_core_original_exclusion
    (x : ℝ) (m a b : ℕ) (hx : 28 ≤ x) (hm : 3 ≤ m)
    (ha : a ≤ 4) (hb : b ≤ 4) :
    twoCoreOriginalK x m a b < 1 := by
  obtain ⟨_, hPhiLower, _, hPhiPos⟩ := phi_facts x hx
  have hmR : (3 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
  have haR : (a : ℝ) ≤ 4 := by exact_mod_cast ha
  have hbR : (b : ℝ) ≤ 4 := by exact_mod_cast hb
  have hnum : max 0 ((m : ℝ) -
      (4 * (m : ℝ) - (a : ℝ) - (b : ℝ)) / 3) ≤ (5 / 3 : ℝ) := by
    apply max_le <;> linarith
  unfold twoCoreOriginalK
  apply (div_lt_iff₀ hPhiPos).mpr
  linarith

theorem shared_pool_loss
    {P V I : Type*} [DecidableEq P] [DecidableEq V] [DecidableEq I]
    (pairs : Finset P) (roots : Finset V) (S : Finset I)
    (B : P → V → Finset I) (h : P → V → ℝ) (rho : I → ℝ) (f : ℝ)
    (hf : 0 ≤ f)
    (hpartition : S = (pairs.product roots).biUnion (fun z => B z.1 z.2))
    (hdisjoint : ∀ z ∈ pairs.product roots, ∀ z' ∈ pairs.product roots,
      z ≠ z' → Disjoint (B z.1 z.2) (B z'.1 z'.2))
    (hcard : ∀ p ∈ pairs, ∀ v ∈ roots, (B p v).card ≤ 4)
    (hh : ∀ p ∈ pairs, ∀ v ∈ roots, 0 ≤ h p v)
    (hsum : ∀ p ∈ pairs, (∑ v ∈ roots, h p v) ≤ 1)
    (hrho : ∀ p ∈ pairs, ∀ v ∈ roots, ∀ t ∈ B p v,
      0 ≤ rho t ∧ rho t ≤ h p v) :
    0 ≤ (∑ t ∈ S, rho t * f) ∧
    (∑ t ∈ S, rho t * f) ≤ 4 * (pairs.card : ℝ) * f := by
  classical
  have hsplit : (∑ t ∈ S, rho t) =
      ∑ p ∈ pairs, ∑ v ∈ roots, ∑ t ∈ B p v, rho t := by
    rw [hpartition, Finset.sum_biUnion hdisjoint,
      Finset.product_eq_sprod, Finset.sum_product]
  have hgroup : ∀ p ∈ pairs, ∀ v ∈ roots,
      (∑ t ∈ B p v, rho t) ≤ 4 * h p v := by
    intro p hp v hv
    have hc : ((B p v).card : ℝ) ≤ 4 := by exact_mod_cast hcard p hp v hv
    calc
      (∑ t ∈ B p v, rho t) ≤ ∑ t ∈ B p v, h p v :=
        Finset.sum_le_sum (fun t ht => (hrho p hp v hv t ht).2)
      _ = ((B p v).card : ℝ) * h p v := by simp
      _ ≤ 4 * h p v := mul_le_mul_of_nonneg_right hc (hh p hp v hv)
  have hpair : ∀ p ∈ pairs, (∑ v ∈ roots, ∑ t ∈ B p v, rho t) ≤ 4 := by
    intro p hp
    calc
      (∑ v ∈ roots, ∑ t ∈ B p v, rho t) ≤ ∑ v ∈ roots, 4 * h p v :=
        Finset.sum_le_sum (fun v hv => hgroup p hp v hv)
      _ = 4 * (∑ v ∈ roots, h p v) := by rw [Finset.mul_sum]
      _ ≤ 4 := by linarith [hsum p hp]
  have htotal : (∑ t ∈ S, rho t) ≤ 4 * (pairs.card : ℝ) := by
    rw [hsplit]
    calc
      (∑ p ∈ pairs, ∑ v ∈ roots, ∑ t ∈ B p v, rho t) ≤ ∑ p ∈ pairs, (4 : ℝ) :=
        Finset.sum_le_sum hpair
      _ = 4 * (pairs.card : ℝ) := by simp; ring
  have hnonneg : 0 ≤ ∑ t ∈ S, rho t := by
    rw [hsplit]
    exact Finset.sum_nonneg fun p hp => Finset.sum_nonneg fun v hv =>
      Finset.sum_nonneg fun t ht => (hrho p hp v hv t ht).1
  rw [← Finset.sum_mul]
  exact ⟨mul_nonneg hnonneg hf, mul_le_mul_of_nonneg_right htotal hf⟩

theorem two_circle_counted_missing_repair
    {I : Type*} [DecidableEq I]
    (U L Q : Finset I) (B N : Fin 2 → Finset I)
    (w W delta : I → ℝ) (c : Fin 2 → ℕ) (w0 : ℝ)
    (hL : L ⊆ U) (hQ : Q ⊆ L)
    (hw : ∀ i ∈ U, 0 ≤ w i) (hw0 : 0 ≤ w0)
    (hW : ∀ i ∈ Q, 1 ≤ W i)
    (hraw : Narayanan52MixedProfiles.rawMass U w = 1)
    (hB : ∀ j : Fin 2, B j ⊆ Q)
    (hBd : ∀ j k : Fin 2, j ≠ k → Disjoint (B j) (B k))
    (hN : ∀ j : Fin 2, N j ⊆ U \ L)
    (hNd : ∀ j k : Fin 2, j ≠ k → Disjoint (N j) (N k))
    (hBc : ∀ j : Fin 2, (B j).card ≤ 2)
    (hNc : ∀ j : Fin 2, 2 * c j ≤ (N j).card)
    (hwN : ∀ j : Fin 2, ∀ i ∈ N j, w i = w0)
    (hd : ∀ i ∈ Q, 0 ≤ delta i)
    (hdzero : ∀ i ∈ Q, (∀ j : Fin 2, i ∉ B j) → delta i = 0)
    (hdcap : ∀ j : Fin 2, ∀ i ∈ B j,
      delta i ≤ (c j : ℝ) * w0) :
    1 - Narayanan51ShiftedRoot.normalizedLoad Q w W =
      Narayanan52MixedProfiles.missingSlack U L w +
      Narayanan52MixedProfiles.gateSlack L Q w +
      Narayanan52MixedProfiles.normalSlack Q w W ∧
    Narayanan51ShiftedRoot.addedLoad Q delta ≤
      Narayanan52MixedProfiles.missingSlack U L w ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
      Narayanan51ShiftedRoot.addedLoad Q delta ≤ 1 := by
  classical
  have hBunion : (Finset.univ.biUnion B) ⊆ Q := by
    intro i hi
    obtain ⟨j, _, hij⟩ := Finset.mem_biUnion.mp hi
    exact hB j hij
  have hNunion : (Finset.univ.biUnion N) ⊆ U \ L := by
    intro i hi
    obtain ⟨j, _, hij⟩ := Finset.mem_biUnion.mp hi
    exact hN j hij
  have haddsplit : Narayanan51ShiftedRoot.addedLoad Q delta =
      ∑ j : Fin 2, ∑ i ∈ B j, delta i := by
    unfold Narayanan51ShiftedRoot.addedLoad
    calc
      (∑ i ∈ Q, delta i) = ∑ i ∈ Finset.univ.biUnion B, delta i := by
        symm
        apply Finset.sum_subset hBunion
        intro i hi hin
        apply hdzero i hi
        intro j hij
        exact hin (Finset.mem_biUnion.mpr ⟨j, Finset.mem_univ _, hij⟩)
      _ = ∑ j : Fin 2, ∑ i ∈ B j, delta i :=
        Finset.sum_biUnion (fun j _ k _ hjk => hBd j k hjk)
  have hNsplit : Narayanan52MixedProfiles.rawMass (Finset.univ.biUnion N) w =
      ∑ j : Fin 2, ∑ i ∈ N j, w i :=
    Finset.sum_biUnion (fun j _ k _ hjk => hNd j k hjk)
  have hcircle : ∀ j : Fin 2, (∑ i ∈ B j, delta i) ≤ ∑ i ∈ N j, w i := by
    intro j
    have hBcR : ((B j).card : ℝ) ≤ 2 := by exact_mod_cast hBc j
    have hNcR : 2 * (c j : ℝ) ≤ ((N j).card : ℝ) := by exact_mod_cast hNc j
    have hcR : (0 : ℝ) ≤ (c j : ℝ) := Nat.cast_nonneg _
    calc
      (∑ i ∈ B j, delta i) ≤ ∑ i ∈ B j, (c j : ℝ) * w0 :=
        Finset.sum_le_sum (hdcap j)
      _ = ((B j).card : ℝ) * ((c j : ℝ) * w0) := by simp
      _ ≤ 2 * ((c j : ℝ) * w0) :=
        mul_le_mul_of_nonneg_right hBcR (mul_nonneg hcR hw0)
      _ = (2 * (c j : ℝ)) * w0 := by ring
      _ ≤ ((N j).card : ℝ) * w0 := mul_le_mul_of_nonneg_right hNcR hw0
      _ = ∑ i ∈ N j, w i := by
        rw [Finset.sum_congr rfl (fun i hi => hwN j i hi)]
        simp
  have hadd : Narayanan51ShiftedRoot.addedLoad Q delta ≤
      Narayanan52MixedProfiles.missingSlack U L w := by
    calc
      Narayanan51ShiftedRoot.addedLoad Q delta =
          ∑ j : Fin 2, ∑ i ∈ B j, delta i := haddsplit
      _ ≤ ∑ j : Fin 2, ∑ i ∈ N j, w i := Finset.sum_le_sum (fun j _ => hcircle j)
      _ = Narayanan52MixedProfiles.rawMass (Finset.univ.biUnion N) w := hNsplit.symm
      _ ≤ Narayanan52MixedProfiles.missingSlack U L w :=
        Finset.sum_le_sum_of_subset_of_nonneg hNunion
          (fun i hi _ => hw i (Finset.mem_sdiff.mp hi).1)
  obtain ⟨hledger, _, hgate0, hnormal0, _, _⟩ :=
    Narayanan52MixedProfiles.exact_slot_ledger U L Q w W hL hQ hraw hw hW
  exact ⟨hledger, hadd, by linarith⟩

theorem actual_long_gate_lower
    (x m r : ℝ) (j : Fin 3) (hx : 28 ≤ x) (hm : 3 ≤ m)
    (hr : 0 ≤ r)
    (hrcap : r ≤ if j = 0 then 36 else if j = 1 then 30 else 25) :
    longK x j ≤ longOriginalK x m r ∧
    (j ≠ 0 → 1 < longK x j) := by
  obtain ⟨hPhi, _, _, hPhiPos⟩ := phi_facts x hx
  have hx1 : 0 < x - 1 := by linarith
  have hden : 0 < 11 * x - 8 := by linarith
  have hid : longK x j =
      (3 - (if j = 0 then 36 else if j = 1 then 30 else 25) / (x - 1)) /
        Phi x := by
    fin_cases j <;> norm_num [longK]
    all_goals rw [hPhi]
    all_goals field_simp (disch := linarith) <;> ring
  have hratio : r / (x - 1) ≤
      (if j = 0 then 36 else if j = 1 then 30 else 25) / (x - 1) :=
    div_le_div_of_nonneg_right hrcap hx1.le
  have hnum : 3 - (if j = 0 then 36 else if j = 1 then 30 else 25) / (x - 1) ≤
      max 0 (m - r / (x - 1)) := by
    have : 3 - (if j = 0 then 36 else if j = 1 then 30 else 25) / (x - 1) ≤
        m - r / (x - 1) := by linarith
    exact this.trans (le_max_right _ _)
  refine ⟨?_, ?_⟩
  · rw [hid]
    exact div_le_div_of_nonneg_right hnum hPhiPos.le
  · intro hj
    fin_cases j
    · exact False.elim (hj rfl)
    · norm_num only [longK, Fin.reduceEq, ↓reduceIte]
      exact (lt_div_iff₀ hden).mpr (by nlinarith)
    · norm_num only [longK, Fin.reduceEq, ↓reduceIte]
      exact (lt_div_iff₀ hden).mpr (by nlinarith)

theorem one_core_short_baseline
    (x : ℝ) (m d : ℕ) (hx : 28 ≤ x) (hm : 3 ≤ m)
    (hd : m + 2 ≤ d) :
    (1 ≤ (d : ℝ) / (3 * Phi x) ↔ 6 ≤ d) ∧
    0 ≤ shortMassBound x 1 m d ∧
    shortMassBound x 1 m d ≤ (1 / 2 : ℝ) := by
  obtain ⟨_, hPhiLower, hPhiUpper, hPhiPos⟩ := phi_facts x hx
  have hmR : (3 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
  have hmPos : (0 : ℝ) < (m : ℝ) := by linarith
  have hgate : (1 ≤ (d : ℝ) / (3 * Phi x) ↔ 6 ≤ d) := by
    constructor
    · intro hg
      have hreal := (le_div_iff₀ (by positivity : 0 < 3 * Phi x)).mp hg
      have hgt : (5 : ℝ) < (d : ℝ) := by linarith
      have hnat : 5 < d := by exact_mod_cast hgt
      omega
    · intro hg
      have hreal : (6 : ℝ) ≤ (d : ℝ) := by exact_mod_cast hg
      apply (le_div_iff₀ (by positivity : 0 < 3 * Phi x)).mpr
      nlinarith
  have hmfrac : 1 / (m : ℝ) ≤ (1 / 3 : ℝ) := by
    apply (div_le_iff₀ hmPos).mpr
    nlinarith
  refine ⟨hgate, ?_, ?_⟩
  · norm_num only [shortMassBound, Fin.reduceEq, ↓reduceIte]
    positivity
  · norm_num only [shortMassBound, Fin.reduceEq, ↓reduceIte]
    by_cases hd6 : 6 ≤ d
    · rw [ite_eq_left hd6]
      have hdR : (6 : ℝ) ≤ (d : ℝ) := by exact_mod_cast hd6
      have hdPos : (0 : ℝ) < (d : ℝ) := by linarith
      have hdfrac : 1 / (d : ℝ) ≤ (1 / 6 : ℝ) := by
        apply (div_le_iff₀ hdPos).mpr
        nlinarith
      linarith
    · rw [ite_eq_right hd6]
      linarith

private theorem short_mass_envelope
    (x : ℝ) (j : Fin 3) (m d : ℕ) (hx : 28 ≤ x)
    (hm : 3 ≤ m) (hd : m + 2 ≤ d) :
    shortMassBound x j m d ≤
      (if j = 0 then (4 / 9 : ℝ) else if j = 1 then (1 / 2 : ℝ)
       else 4 / (3 * Phi x)) ∧
    (if j = 0 then (4 / 9 : ℝ) else if j = 1 then (1 / 2 : ℝ)
       else 4 / (3 * Phi x)) ≤ 4 / (3 * Phi x) := by
  obtain ⟨_, _, hPhiUpper, hPhiPos⟩ := phi_facts x hx
  have hmR : (3 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
  fin_cases j
  · norm_num [shortMassBound]
    constructor
    · apply (div_le_iff₀ (by positivity : 0 < 3 * (m : ℝ))).mpr
      nlinarith
    · apply (le_div_iff₀ (by positivity : 0 < 3 * Phi x)).mpr
      nlinarith
  · norm_num only [Fin.reduceEq, ↓reduceIte]
    constructor
    · exact (one_core_short_baseline x m d hx hm hd).2.2
    · apply (le_div_iff₀ (by positivity : 0 < 3 * Phi x)).mpr
      nlinarith
  · norm_num [shortMassBound]

private theorem long_column_scalar_identity
    (x : ℝ) (j : Fin 3) (hx : 28 ≤ x) :
    (if j = 0 then (4 / 9 : ℝ) else if j = 1 then (1 / 2 : ℝ)
       else 4 / (3 * Phi x)) +
      (1 + longAlpha x j) * (longRawMass x / longK x j) = completeBound x j := by
  have hPhi := (phi_facts x hx).1
  fin_cases j <;> norm_num [longAlpha, longK, longRawMass, completeBound]
  all_goals rw [hPhi]
  all_goals field_simp (disch := linarith) <;> ring

private theorem long_raw_budget (x : ℝ) (hx : 28 ≤ x) :
    4 / (3 * Phi x) + longRawMass x = 1 := by
  have hPhi := (phi_facts x hx).1
  unfold longRawMass
  rw [hPhi]
  field_simp (disch := linarith)
  ring

end Narayanan55TwoShort
