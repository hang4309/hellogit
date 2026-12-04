import Narayanan51ShiftedRoot

/-!
# R52: selective complete-column accounting

This module proves the approved finite real-weight ledger and parameter
identities. The graph interpretation, original qualification classification,
physical-column completeness, and the main conjecture remain outside its scope.
-/

namespace Narayanan52MixedProfiles

open scoped BigOperators

noncomputable def rawMass {I : Type*} [DecidableEq I]
    (U : Finset I) (w : I → ℝ) : ℝ :=
  ∑ i ∈ U, w i

noncomputable def missingSlack {I : Type*} [DecidableEq I]
    (U L : Finset I) (w : I → ℝ) : ℝ :=
  rawMass (U \ L) w

noncomputable def gateSlack {I : Type*} [DecidableEq I]
    (L Q : Finset I) (w : I → ℝ) : ℝ :=
  rawMass (L \ Q) w

noncomputable def normalSlack {I : Type*} [DecidableEq I]
    (Q : Finset I) (w W : I → ℝ) : ℝ :=
  ∑ i ∈ Q, w i * (1 - 1 / W i)

noncomputable def mixedK (x : ℝ) : ℝ := (9 * x - 117) / (8 * x - 2)

noncomputable def ordinaryAlpha (x : ℝ) : ℝ := 8 / (x - 25)

noncomputable def mixedMargin (x : ℝ) : ℝ :=
  (x ^ 2 - 204 * x + 2891) / ((9 * x - 117) * (x - 25))

noncomputable def twoCircleK (x : ℝ) : ℝ := (18 * x - 234) / (7 * x - 4)

noncomputable def twoCircleMargin (x : ℝ) : ℝ :=
  (11 * x ^ 2 - 561 * x + 5782) / ((18 * x - 234) * (x - 25))

noncomputable def twoCircleFullBound (x : ℝ) : ℝ :=
  2 / 9 + x * (x - 17) / (6 * (x - 25) * (x - 13))

noncomputable def twoCircleFullMargin (x : ℝ) : ℝ :=
  (11 * x ^ 2 - 481 * x + 4550) / (18 * (x - 25) * (x - 13))

/-- Every formal slot is accounted for by missing, gate, or normalization slack. -/
theorem exact_slot_ledger {I : Type*} [DecidableEq I]
    (U L Q : Finset I) (w W : I → ℝ)
    (hLU : L ⊆ U) (hQL : Q ⊆ L) (hmass : rawMass U w = 1)
    (hw : ∀ i ∈ U, 0 ≤ w i) (hW : ∀ i ∈ Q, 1 ≤ W i) :
    1 - Narayanan51ShiftedRoot.normalizedLoad Q w W =
      missingSlack U L w + gateSlack L Q w + normalSlack Q w W ∧
    0 ≤ missingSlack U L w ∧
    0 ≤ gateSlack L Q w ∧
    0 ≤ normalSlack Q w W ∧
    0 ≤ Narayanan51ShiftedRoot.normalizedLoad Q w W ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W ≤ 1 := by
  have hsplitUL : missingSlack U L w + rawMass L w = rawMass U w := by
    exact Finset.sum_sdiff hLU
  have hsplitLQ : gateSlack L Q w + rawMass Q w = rawMass L w := by
    exact Finset.sum_sdiff hQL
  have hnormal : normalSlack Q w W =
      rawMass Q w - Narayanan51ShiftedRoot.normalizedLoad Q w W := by
    unfold normalSlack rawMass Narayanan51ShiftedRoot.normalizedLoad
    rw [← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro i _
    ring
  have hmissing0 : 0 ≤ missingSlack U L w := by
    exact Finset.sum_nonneg fun i hi => hw i (Finset.mem_sdiff.mp hi).1
  have hgate0 : 0 ≤ gateSlack L Q w := by
    exact Finset.sum_nonneg fun i hi => hw i (hLU (Finset.mem_sdiff.mp hi).1)
  have hpoint : ∀ i ∈ Q, w i / W i ≤ w i := by
    intro i hi
    have hiw := hw i (hLU (hQL hi))
    have hiW := hW i hi
    apply (div_le_iff₀ (by linarith : 0 < W i)).mpr
    nlinarith [mul_nonneg hiw (sub_nonneg.mpr hiW)]
  have hnormal0 : 0 ≤ normalSlack Q w W := by
    unfold normalSlack
    apply Finset.sum_nonneg
    intro i hi
    have heq : w i * (1 - 1 / W i) = w i - w i / W i := by ring
    rw [heq]
    exact sub_nonneg.mpr (hpoint i hi)
  have hnorm0 : 0 ≤ Narayanan51ShiftedRoot.normalizedLoad Q w W := by
    exact Finset.sum_nonneg fun i hi =>
      div_nonneg (hw i (hLU (hQL hi))) (le_trans (by norm_num) (hW i hi))
  have hledger : 1 - Narayanan51ShiftedRoot.normalizedLoad Q w W =
      missingSlack U L w + gateSlack L Q w + normalSlack Q w W := by
    linarith
  exact ⟨hledger, hmissing0, hgate0, hnormal0, hnorm0, by linarith⟩

/-- Selected directions spend only their own normalization slack, with an exact
mass-dependent surplus and no common normalizer bound on unselected directions. -/
theorem selective_normalization_repair {I : Type*} [DecidableEq I]
    (U L Q C : Finset I) (w W d : I → ℝ) (a k : ℝ)
    (hLU : L ⊆ U) (hQL : Q ⊆ L) (hCQ : C ⊆ Q)
    (hmass : rawMass U w = 1) (hw : ∀ i ∈ U, 0 ≤ w i)
    (hW : ∀ i ∈ Q, 1 ≤ W i) (ha : 0 ≤ a) (hk : 1 + a ≤ k)
    (hWC : ∀ i ∈ C, k ≤ W i) (_hd0 : ∀ i ∈ Q, 0 ≤ d i)
    (hdoutside : ∀ i ∈ Q, i ∉ C → d i = 0)
    (hd : ∀ i ∈ C, d i ≤ a * (w i / W i)) :
    (∀ i ∈ Q, w i / W i + d i ≤ w i) ∧
    Narayanan51ShiftedRoot.addedLoad Q d ≤ normalSlack Q w W ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q d ≤
      1 - (1 - (1 + a) / k) * rawMass C w ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q d ≤ 1 := by
  have hkpos : 0 < k := by linarith
  have hcoef : (1 + a) / k ≤ 1 :=
    (div_le_iff₀ hkpos).mpr (by simpa using hk)
  have hselected : ∀ i ∈ C,
      w i / W i + d i ≤ ((1 + a) / k) * w i := by
    intro i hi
    have hiw := hw i (hLU (hQL (hCQ hi)))
    calc
      w i / W i + d i ≤ w i / W i + a * (w i / W i) :=
        add_le_add_left (hd i hi) _
      _ = (1 + a) * (w i / W i) := by ring
      _ ≤ (1 + a) * (w i / k) := mul_le_mul_of_nonneg_left
        (div_le_div_of_nonneg_left hiw hkpos (hWC i hi)) (by linarith)
      _ = ((1 + a) / k) * w i := by ring
  have hpoint : ∀ i ∈ Q, w i / W i + d i ≤ w i := by
    intro i hi
    have hiw := hw i (hLU (hQL hi))
    by_cases hiC : i ∈ C
    · exact (hselected i hiC).trans (by
        simpa using mul_le_mul_of_nonneg_right hcoef hiw)
    · rw [hdoutside i hi hiC, add_zero]
      have hiW := hW i hi
      apply (div_le_iff₀ (by linarith : 0 < W i)).mpr
      nlinarith [mul_nonneg hiw (sub_nonneg.mpr hiW)]
  have haddSlack : Narayanan51ShiftedRoot.addedLoad Q d ≤ normalSlack Q w W := by
    unfold Narayanan51ShiftedRoot.addedLoad normalSlack
    apply Finset.sum_le_sum
    intro i hi
    have heq : w i * (1 - 1 / W i) = w i - w i / W i := by ring
    rw [heq]
    linarith [hpoint i hi]
  have hCbound : Narayanan51ShiftedRoot.normalizedLoad C w W +
      Narayanan51ShiftedRoot.addedLoad C d ≤ ((1 + a) / k) * rawMass C w := by
    unfold Narayanan51ShiftedRoot.normalizedLoad Narayanan51ShiftedRoot.addedLoad rawMass
    rw [← Finset.sum_add_distrib, Finset.mul_sum]
    exact Finset.sum_le_sum hselected
  have hrest : Narayanan51ShiftedRoot.normalizedLoad (Q \ C) w W +
      Narayanan51ShiftedRoot.addedLoad (Q \ C) d ≤ rawMass (Q \ C) w := by
    unfold Narayanan51ShiftedRoot.normalizedLoad Narayanan51ShiftedRoot.addedLoad rawMass
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_le_sum fun i hi => hpoint i (Finset.mem_sdiff.mp hi).1
  have hNsplit : Narayanan51ShiftedRoot.normalizedLoad (Q \ C) w W +
      Narayanan51ShiftedRoot.normalizedLoad C w W =
      Narayanan51ShiftedRoot.normalizedLoad Q w W := Finset.sum_sdiff hCQ
  have hDsplit : Narayanan51ShiftedRoot.addedLoad (Q \ C) d +
      Narayanan51ShiftedRoot.addedLoad C d =
      Narayanan51ShiftedRoot.addedLoad Q d := Finset.sum_sdiff hCQ
  have hRsplit : rawMass (Q \ C) w + rawMass C w = rawMass Q w :=
    Finset.sum_sdiff hCQ
  have hrawQ : rawMass Q w ≤ 1 := by
    rw [← hmass]
    exact Finset.sum_le_sum_of_subset_of_nonneg
      (fun i hi => hLU (hQL hi)) (fun i hi _ => hw i hi)
  have htotal : Narayanan51ShiftedRoot.normalizedLoad Q w W +
      Narayanan51ShiftedRoot.addedLoad Q d ≤
      1 - (1 - (1 + a) / k) * rawMass C w := by
    nlinarith
  have hrawC0 : 0 ≤ rawMass C w :=
    Finset.sum_nonneg fun i hi => hw i (hLU (hQL (hCQ hi)))
  have hsurplus0 : 0 ≤ (1 - (1 + a) / k) * rawMass C w :=
    mul_nonneg (sub_nonneg.mpr hcoef) hrawC0
  exact ⟨hpoint, haddSlack, htotal, by linarith⟩

/-- One shared missing-slot set pays for the whole selected repair. -/
theorem shared_missing_slot_repair {I : Type*} [DecidableEq I]
    (U L Q C Z : Finset I) (w W d : I → ℝ) (c : ℝ)
    (hLU : L ⊆ U) (hQL : Q ⊆ L) (hCQ : C ⊆ Q) (hZ : Z ⊆ U \ L)
    (hmass : rawMass U w = 1) (hw : ∀ i ∈ U, 0 ≤ w i)
    (hW : ∀ i ∈ Q, 1 ≤ W i) (hc : 0 ≤ c)
    (hCcard : C.card ≤ 2) (hZcard : 4 ≤ Z.card)
    (hconst : ∀ i ∈ C ∪ Z, w i = c) (_hd0 : ∀ i ∈ Q, 0 ≤ d i)
    (hdoutside : ∀ i ∈ Q, i ∉ C → d i = 0)
    (hd : ∀ i ∈ C, d i ≤ w i / W i) :
    Narayanan51ShiftedRoot.addedLoad Q d ≤ 2 * c ∧
    4 * c ≤ missingSlack U L w ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
      Narayanan51ShiftedRoot.addedLoad Q d ≤ 1 - 2 * c := by
  have haddC : Narayanan51ShiftedRoot.addedLoad Q d =
      Narayanan51ShiftedRoot.addedLoad C d := (Finset.sum_subset hCQ hdoutside).symm
  have hdC : ∀ i ∈ C, d i ≤ c := by
    intro i hi
    have hiQ := hCQ hi
    have hiW := hW i hiQ
    have hiw := hw i (hLU (hQL hiQ))
    have hnorm : w i / W i ≤ w i := by
      apply (div_le_iff₀ (by linarith : 0 < W i)).mpr
      nlinarith [mul_nonneg hiw (sub_nonneg.mpr hiW)]
    exact (hd i hi).trans (hnorm.trans_eq (hconst i (Finset.mem_union_left Z hi)))
  have hCcardR : (C.card : ℝ) ≤ 2 := by exact_mod_cast hCcard
  have hadd : Narayanan51ShiftedRoot.addedLoad Q d ≤ 2 * c := by
    calc
      Narayanan51ShiftedRoot.addedLoad Q d = Narayanan51ShiftedRoot.addedLoad C d := haddC
      _ ≤ ∑ i ∈ C, c := Finset.sum_le_sum hdC
      _ = (C.card : ℝ) * c := by simp
      _ ≤ 2 * c := mul_le_mul_of_nonneg_right hCcardR hc
  have hZcardR : (4 : ℝ) ≤ (Z.card : ℝ) := by exact_mod_cast hZcard
  have hmissing : 4 * c ≤ missingSlack U L w := by
    calc
      4 * c ≤ (Z.card : ℝ) * c := mul_le_mul_of_nonneg_right hZcardR hc
      _ = rawMass Z w := by
        unfold rawMass
        rw [Finset.sum_congr rfl (fun i hi => hconst i (Finset.mem_union_right C hi))]
        simp
      _ ≤ missingSlack U L w := Finset.sum_le_sum_of_subset_of_nonneg hZ
        (fun i hi _ => hw i (Finset.mem_sdiff.mp hi).1)
  obtain ⟨hledger, _, hgate0, hnormal0, _, _⟩ := exact_slot_ledger U L Q w W
    hLU hQL hmass hw hW
  exact ⟨hadd, hmissing, by linarith⟩

/-- The unchanged short-direction gate is strictly below the original threshold. -/
theorem short_gate_exclusion (A r : ℝ) (hA : 8 / 3 < A) (hr : 2 ≤ r) :
    max 0 (3 - r / 3) / A < 7 / 8 := by
  have hApos : 0 < A := by linarith
  have hnum : max 0 (3 - r / 3) ≤ (7 / 3 : ℝ) :=
    max_le (by norm_num) (by linarith)
  calc
    max 0 (3 - r / 3) / A ≤ (7 / 3) / A :=
      div_le_div_of_nonneg_right hnum hApos.le
    _ < 7 / 8 := (div_lt_iff₀ hApos).mpr (by nlinarith)

/-- The mixed-profile bound uses the original qualification gate. -/
theorem mixed_original_gate (x ell m r A : ℝ)
    (hx : 190 ≤ x) (hell : x - 1 ≤ ell) (hm : 3 ≤ m)
    (_hr0 : 0 ≤ r) (hr : r ≤ 36) (hA : 0 < A)
    (hAbound : A ≤ (8 * x - 2) / (3 * (x - 1))) :
    mixedK x ≤ max 0 (m - r / ell) / A := by
  have hxm1 : 0 < x - 1 := by linarith
  have hellpos : 0 < ell := lt_of_lt_of_le hxm1 hell
  have hratio : r / ell ≤ 36 / (x - 1) := by
    calc
      r / ell ≤ 36 / ell := div_le_div_of_nonneg_right hr hellpos.le
      _ ≤ 36 / (x - 1) := div_le_div_of_nonneg_left (by norm_num) hxm1 hell
  have hbase0 : 0 ≤ 3 - 36 / (x - 1) := by
    have hsmall : 36 / (x - 1) ≤ 3 := (div_le_iff₀ hxm1).mpr (by nlinarith)
    linarith
  have hnum : 3 - 36 / (x - 1) ≤ max 0 (m - r / ell) := by
    have : 3 - 36 / (x - 1) ≤ m - r / ell := by linarith
    exact this.trans (le_max_right _ _)
  calc
    mixedK x = (3 - 36 / (x - 1)) / ((8 * x - 2) / (3 * (x - 1))) := by
      unfold mixedK
      field_simp (disch := linarith)
      ring
    _ ≤ (3 - 36 / (x - 1)) / A :=
      div_le_div_of_nonneg_left hbase0 hA hAbound
    _ ≤ max 0 (m - r / ell) / A := div_le_div_of_nonneg_right hnum hA.le

/-- The mixed-profile margin is positive throughout the unbounded interval. -/
theorem mixed_parameter_certificate (x : ℝ) (hx : 190 ≤ x) :
    0 < x - 25 ∧
    1 < mixedK x ∧
    0 ≤ ordinaryAlpha x ∧
    0 < mixedMargin x ∧
    1 - (1 + ordinaryAlpha x) / mixedK x = mixedMargin x ∧
    1 + ordinaryAlpha x < mixedK x := by
  have hx25 : 0 < x - 25 := by linarith
  have hnum : 0 < 9 * x - 117 := by linarith
  have hden : 0 < 8 * x - 2 := by linarith
  have hk : 1 < mixedK x := by
    exact (lt_div_iff₀ hden).mpr (by nlinarith)
  have ha : 0 ≤ ordinaryAlpha x := div_nonneg (by norm_num) hx25.le
  have hpoly : 0 < x ^ 2 - 204 * x + 2891 := by
    have hprod : 0 ≤ (x - 190) * (x - 14) := mul_nonneg (by linarith) (by linarith)
    nlinarith
  have hmargin : 0 < mixedMargin x := div_pos hpoly (mul_pos hnum hx25)
  have hidentity : 1 - (1 + ordinaryAlpha x) / mixedK x = mixedMargin x := by
    unfold ordinaryAlpha mixedK mixedMargin
    field_simp (disch := linarith)
    ring
  have hratio : (1 + ordinaryAlpha x) / mixedK x < 1 := by linarith
  have hstrict : 1 + ordinaryAlpha x < mixedK x := by
    simpa using (div_lt_iff₀ (by linarith : 0 < mixedK x)).mp hratio
  exact ⟨hx25, hk, ha, hmargin, hidentity, hstrict⟩

/-- The two-circle bound also uses the full original gate. -/
theorem two_circle_original_gate (x ell m r A : ℝ)
    (hx : 30 ≤ x) (hell : x - 1 ≤ ell) (hm : 3 ≤ m)
    (_hr0 : 0 ≤ r) (hr : r ≤ 36) (hA : 0 < A)
    (hAbound : A ≤ (7 * x - 4) / (6 * (x - 1))) :
    twoCircleK x ≤ max 0 (m - r / ell) / A := by
  have hxm1 : 0 < x - 1 := by linarith
  have hellpos : 0 < ell := lt_of_lt_of_le hxm1 hell
  have hratio : r / ell ≤ 36 / (x - 1) := by
    calc
      r / ell ≤ 36 / ell := div_le_div_of_nonneg_right hr hellpos.le
      _ ≤ 36 / (x - 1) := div_le_div_of_nonneg_left (by norm_num) hxm1 hell
  have hbase0 : 0 ≤ 3 - 36 / (x - 1) := by
    have hsmall : 36 / (x - 1) ≤ 3 := (div_le_iff₀ hxm1).mpr (by nlinarith)
    linarith
  have hnum : 3 - 36 / (x - 1) ≤ max 0 (m - r / ell) := by
    have : 3 - 36 / (x - 1) ≤ m - r / ell := by linarith
    exact this.trans (le_max_right _ _)
  calc
    twoCircleK x = (3 - 36 / (x - 1)) / ((7 * x - 4) / (6 * (x - 1))) := by
      unfold twoCircleK
      field_simp (disch := linarith)
      ring
    _ ≤ (3 - 36 / (x - 1)) / A :=
      div_le_div_of_nonneg_left hbase0 hA hAbound
    _ ≤ max 0 (m - r / ell) / A := div_le_div_of_nonneg_right hnum hA.le

/-- The per-long-direction two-circle margin starts at the stated threshold. -/
theorem two_circle_parameter_certificate (x : ℝ) (hx : 38 ≤ x) :
    0 < x - 25 ∧
    1 < twoCircleK x ∧
    0 ≤ ordinaryAlpha x ∧
    0 < twoCircleMargin x ∧
    1 - (1 + ordinaryAlpha x) / twoCircleK x = twoCircleMargin x ∧
    1 + ordinaryAlpha x < twoCircleK x := by
  have hx25 : 0 < x - 25 := by linarith
  have hnum : 0 < 18 * x - 234 := by linarith
  have hden : 0 < 7 * x - 4 := by linarith
  have hk : 1 < twoCircleK x := by
    exact (lt_div_iff₀ hden).mpr (by nlinarith)
  have ha : 0 ≤ ordinaryAlpha x := div_nonneg (by norm_num) hx25.le
  have hpoly : 0 < 11 * x ^ 2 - 561 * x + 5782 := by
    have hprod : 0 ≤ (x - 38) * (11 * x - 143) :=
      mul_nonneg (by linarith) (by linarith)
    nlinarith
  have hmargin : 0 < twoCircleMargin x := div_pos hpoly (mul_pos hnum hx25)
  have hidentity : 1 - (1 + ordinaryAlpha x) / twoCircleK x = twoCircleMargin x := by
    unfold ordinaryAlpha twoCircleK twoCircleMargin
    field_simp (disch := linarith)
    ring
  have hratio : (1 + ordinaryAlpha x) / twoCircleK x < 1 := by linarith
  have hstrict : 1 + ordinaryAlpha x < twoCircleK x := by
    simpa using (div_lt_iff₀ (by linarith : 0 < twoCircleK x)).mp hratio
  exact ⟨hx25, hk, ha, hmargin, hidentity, hstrict⟩

/-- Exact values are separate from the universally quantified certificates. -/
theorem threshold_values :
    mixedK 190 = 531 / 506 ∧
    ordinaryAlpha 190 = 8 / 165 ∧
    mixedMargin 190 = 77 / 87615 ∧
    twoCircleK 38 = 225 / 131 ∧
    ordinaryAlpha 38 = 8 / 13 ∧
    twoCircleMargin 38 = 58 / 975 ∧
    twoCircleFullBound 30 = 151 / 153 ∧
    twoCircleFullMargin 30 = 2 / 153 := by
  norm_num [mixedK, ordinaryAlpha, mixedMargin, twoCircleK, twoCircleMargin,
    twoCircleFullBound, twoCircleFullMargin]

/-- The unchanged eight short directions have their exact normalized load. -/
theorem pure_ordinary_short_baseline {I : Type*} [DecidableEq I]
    (S : Finset I) (w W : I → ℝ) (A m : ℝ)
    (hcard : S.card = 8) (hA : 0 < A) (hm : 0 < m)
    (hw : ∀ i ∈ S, w i = 1 / (12 * A))
    (hW : ∀ i ∈ S, W i = m / A) :
    Narayanan51ShiftedRoot.normalizedLoad S w W = 2 / (3 * m) := by
  calc
    Narayanan51ShiftedRoot.normalizedLoad S w W = ∑ i ∈ S, 1 / (12 * m) := by
      apply Finset.sum_congr rfl
      intro i hi
      rw [hw i hi, hW i hi]
      field_simp
    _ = 2 / (3 * m) := by
      simp only [Finset.sum_const, hcard, nsmul_eq_mul, Nat.cast_ofNat]
      ring

/-- The full-column two-circle margin is positive already at thirty. -/
theorem two_circle_full_parameter_certificate (x : ℝ) (hx : 30 ≤ x) :
    0 < x - 25 ∧
    0 < x - 13 ∧
    1 < twoCircleK x ∧
    0 < twoCircleFullMargin x ∧
    1 - twoCircleFullBound x = twoCircleFullMargin x ∧
    twoCircleFullBound x < 1 := by
  have hx25 : 0 < x - 25 := by linarith
  have hx13 : 0 < x - 13 := by linarith
  have hden : 0 < 7 * x - 4 := by linarith
  have hk : 1 < twoCircleK x := by
    exact (lt_div_iff₀ hden).mpr (by nlinarith)
  have hpoly : 0 < 11 * x ^ 2 - 481 * x + 4550 := by
    have hprod : 0 ≤ (x - 30) * (11 * x - 151) :=
      mul_nonneg (by linarith) (by linarith)
    nlinarith
  have hmargin : 0 < twoCircleFullMargin x :=
    div_pos hpoly (mul_pos (mul_pos (by norm_num) hx25) hx13)
  have hidentity : 1 - twoCircleFullBound x = twoCircleFullMargin x := by
    unfold twoCircleFullBound twoCircleFullMargin
    field_simp (disch := linarith)
    ring
  exact ⟨hx25, hx13, hk, hmargin, hidentity, by linarith⟩

/-- Long and unchanged short directions are summed in the same complete column. -/
theorem two_circle_complete_repair {I : Type*} [DecidableEq I]
    (Q C : Finset I) (w W d : I → ℝ) (x m : ℝ)
    (hCQ : C ⊆ Q) (hx : 30 ≤ x) (hm : 3 ≤ m)
    (hw : ∀ i ∈ Q, 0 ≤ w i) (_hW : ∀ i ∈ Q, 1 ≤ W i)
    (hshortcard : (Q \ C).card = 8)
    (hshortw : ∀ i ∈ Q \ C, w i = 1 / (12 * ((7 * x - 4) / (6 * (x - 1)))))
    (hshortW : ∀ i ∈ Q \ C, W i = m / ((7 * x - 4) / (6 * (x - 1))))
    (hlongraw : rawMass C w ≤ x / (2 * (x - 1) * ((7 * x - 4) / (6 * (x - 1)))))
    (hlongW : ∀ i ∈ C, twoCircleK x ≤ W i) (_hd0 : ∀ i ∈ Q, 0 ≤ d i)
    (hdoutside : ∀ i ∈ Q, i ∉ C → d i = 0)
    (hd : ∀ i ∈ C, d i ≤ ordinaryAlpha x * (w i / W i)) :
    Narayanan51ShiftedRoot.normalizedLoad (Q \ C) w W = 2 / (3 * m) ∧
    Narayanan51ShiftedRoot.normalizedLoad C w W ≤ x / (6 * (x - 13)) ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
      Narayanan51ShiftedRoot.addedLoad Q d ≤ twoCircleFullBound x ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
      Narayanan51ShiftedRoot.addedLoad Q d < 1 := by
  have hxm1 : 0 < x - 1 := by linarith
  have hA : 0 < (7 * x - 4) / (6 * (x - 1)) :=
    div_pos (by linarith) (mul_pos (by norm_num) hxm1)
  have hmpos : 0 < m := by linarith
  obtain ⟨hx25, hx13, hk, _, _, hfull⟩ := two_circle_full_parameter_certificate x hx
  have hkpos : 0 < twoCircleK x := by linarith
  have ha : 0 ≤ ordinaryAlpha x := div_nonneg (by norm_num) hx25.le
  have hshort : Narayanan51ShiftedRoot.normalizedLoad (Q \ C) w W = 2 / (3 * m) :=
    pure_ordinary_short_baseline (Q \ C) w W ((7 * x - 4) / (6 * (x - 1))) m
      hshortcard hA hmpos hshortw hshortW
  have hlong : Narayanan51ShiftedRoot.normalizedLoad C w W ≤ x / (6 * (x - 13)) := by
    calc
      Narayanan51ShiftedRoot.normalizedLoad C w W ≤ rawMass C w / twoCircleK x := by
        unfold Narayanan51ShiftedRoot.normalizedLoad rawMass
        rw [← Finset.sum_div]
        exact Finset.sum_le_sum fun i hi =>
          div_le_div_of_nonneg_left (hw i (hCQ hi)) hkpos (hlongW i hi)
      _ ≤ (x / (2 * (x - 1) * ((7 * x - 4) / (6 * (x - 1))))) / twoCircleK x :=
        div_le_div_of_nonneg_right hlongraw hkpos.le
      _ = x / (6 * (x - 13)) := by
        unfold twoCircleK
        field_simp (disch := linarith)
        ring
  have haddC : Narayanan51ShiftedRoot.addedLoad Q d =
      Narayanan51ShiftedRoot.addedLoad C d := (Finset.sum_subset hCQ hdoutside).symm
  have hadd : Narayanan51ShiftedRoot.addedLoad Q d ≤
      ordinaryAlpha x * Narayanan51ShiftedRoot.normalizedLoad C w W := by
    rw [haddC]
    unfold Narayanan51ShiftedRoot.addedLoad Narayanan51ShiftedRoot.normalizedLoad
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum hd
  have hsplit : Narayanan51ShiftedRoot.normalizedLoad (Q \ C) w W +
      Narayanan51ShiftedRoot.normalizedLoad C w W =
      Narayanan51ShiftedRoot.normalizedLoad Q w W := Finset.sum_sdiff hCQ
  have hshortbound : 2 / (3 * m) ≤ (2 / 9 : ℝ) :=
    div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
  have htotal : Narayanan51ShiftedRoot.normalizedLoad Q w W +
      Narayanan51ShiftedRoot.addedLoad Q d ≤ twoCircleFullBound x := by
    calc
      Narayanan51ShiftedRoot.normalizedLoad Q w W + Narayanan51ShiftedRoot.addedLoad Q d ≤
          2 / (3 * m) + (1 + ordinaryAlpha x) *
            Narayanan51ShiftedRoot.normalizedLoad C w W := by linarith
      _ ≤ 2 / 9 + (1 + ordinaryAlpha x) * (x / (6 * (x - 13))) :=
        add_le_add hshortbound (mul_le_mul_of_nonneg_left hlong (by linarith))
      _ = twoCircleFullBound x := by
        unfold ordinaryAlpha twoCircleFullBound
        field_simp (disch := linarith)
        ring
  exact ⟨hshort, hlong, htotal, htotal.trans_lt hfull⟩

end Narayanan52MixedProfiles
