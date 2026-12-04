import Narayanan50CoupledRestoration
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Field

/-!
# R51: finite counts and weighted-column arithmetic

This module implements the independently reviewed public algebraic interface.
Its statements concern actual finite sets, real weights, and real inequalities.
The graph interpretation, legal operations, and physical row/column identities
remain analytical obligations outside this module.
-/

namespace Narayanan51ShiftedRoot

open scoped BigOperators

/-- Positions whose center and both cyclic neighbors avoid the finite bad set. -/
def ordinaryTriples {n : ℕ} [NeZero n] (C : Finset (ZMod n)) : Finset (ZMod n) :=
  Finset.univ.filter (fun i => i ∉ C ∧ i - 1 ∉ C ∧ i + 1 ∉ C)

/-- The complete normalized old load of a finite column. -/
noncomputable def normalizedLoad {I : Type*} [DecidableEq I]
    (S : Finset I) (w W : I → ℝ) : ℝ :=
  ∑ i ∈ S, w i / W i

/-- The complete added load of a finite column. -/
noncomputable def addedLoad {I : Type*} [DecidableEq I]
    (S : Finset I) (d : I → ℝ) : ℝ :=
  ∑ i ∈ S, d i

/-- Unused old mass together with all normalization savings. -/
noncomputable def completeSlack {I : Type*} [DecidableEq I]
    (S : Finset I) (w W : I → ℝ) : ℝ :=
  (1 - ∑ i ∈ S, w i) + ∑ i ∈ S, w i * (1 - 1 / W i)

noncomputable def kappa (L : ℝ) : ℝ := (6 * L - 78) / (5 * L)

noncomputable def alpha (L : ℝ) : ℝ := 8 / (L - 25)

noncomputable def margin (L : ℝ) : ℝ :=
  (L ^ 2 - 143 * L + 1950) / ((6 * L - 78) * (L - 25))

/-- Two two-element pools share their actual combined loss among two exits. -/
theorem two_exit_three_halves_bound {T : Type*} [DecidableEq T]
    (P1 P2 A : Finset T) (f rho : T → ℝ) (c : ℝ)
    (hdisjoint : Disjoint P1 P2) (hdisjoint1A : Disjoint P1 A)
    (hdisjoint2A : Disjoint P2 A)
    (hcard1 : P1.card = 2) (hcard2 : P2.card = 2) (hcardA : A.card = 2)
    (hc : 0 ≤ c) (hfpool : ∀ t ∈ P1 ∪ P2, f t = c)
    (hrho1 : ∀ t ∈ P1, 0 ≤ rho t ∧ rho t ≤ 1)
    (hrho2 : ∀ t ∈ P2, 0 ≤ rho t ∧ rho t ≤ (1 / 2 : ℝ)) :
    0 ≤ Narayanan50CoupledRestoration.uniformIncrement (P1 ∪ P2) A f rho ∧
    Narayanan50CoupledRestoration.uniformIncrement (P1 ∪ P2) A f rho ≤
      3 * c / 2 := by
  have hrepairDisjoint : Disjoint (P1 ∪ P2) A := by
    apply Finset.disjoint_left.mpr
    intro t ht htA
    rcases Finset.mem_union.mp ht with ht1 | ht2
    · exact Finset.disjoint_left.mp hdisjoint1A ht1 htA
    · exact Finset.disjoint_left.mp hdisjoint2A ht2 htA
  have hpositive : 0 < A.card := by omega
  obtain ⟨hzero, hbound⟩ :=
    Narayanan50CoupledRestoration.two_pool_increment_bound P1 P2 A f rho c 1 (1 / 2)
      hdisjoint hrepairDisjoint (hcard1.trans hcardA.symm) (hcard2.trans hcardA.symm)
      hpositive hc (by norm_num) (by norm_num) hfpool hrho1 hrho2
  refine ⟨hzero, hbound.trans_eq ?_⟩
  ring

/-- At most three cyclic positions are excluded by each member of the bad set. -/
theorem ordinary_triples_count (n : ℕ) [NeZero n] (C : Finset (ZMod n)) :
    n ≤ (ordinaryTriples C).card + 3 * C.card := by
  classical
  let Cplus : Finset (ZMod n) := C.image (fun i => i + 1)
  let Cminus : Finset (ZMod n) := C.image (fun i => i - 1)
  have hcover : (Finset.univ : Finset (ZMod n)) ⊆
      ordinaryTriples C ∪ (C ∪ (Cplus ∪ Cminus)) := by
    intro i _
    by_cases hi : i ∈ C
    · exact Finset.mem_union_right _ (Finset.mem_union_left _ hi)
    · by_cases hprev : i - 1 ∈ C
      · apply Finset.mem_union_right
        apply Finset.mem_union_right
        apply Finset.mem_union_left
        exact Finset.mem_image.mpr ⟨i - 1, hprev, by simp⟩
      · by_cases hnext : i + 1 ∈ C
        · apply Finset.mem_union_right
          apply Finset.mem_union_right
          apply Finset.mem_union_right
          exact Finset.mem_image.mpr ⟨i + 1, hnext, by simp⟩
        · apply Finset.mem_union_left
          simp only [ordinaryTriples, Finset.mem_filter, Finset.mem_univ, true_and]
          exact ⟨hi, hprev, hnext⟩
  have hplus : Cplus.card ≤ C.card := Finset.card_image_le
  have hminus : Cminus.card ≤ C.card := Finset.card_image_le
  have hcount := Finset.card_le_card hcover
  have huniv : (Finset.univ : Finset (ZMod n)).card = n := by
    simp [ZMod.card]
  rw [huniv] at hcount
  have hfirst := Finset.card_union_le (ordinaryTriples C) (C ∪ (Cplus ∪ Cminus))
  have hsecond := Finset.card_union_le C (Cplus ∪ Cminus)
  have hthird := Finset.card_union_le Cplus Cminus
  omega

/-- A pointwise bounded finite loss divided by the actual number of exits. -/
theorem counted_uniform_increment {T : Type*} [DecidableEq T]
    (P A : Finset T) (f rho : T → ℝ) (m b g : ℕ) (c : ℝ)
    (hm : 0 < m) (hg : 0 < g) (hc : 0 ≤ c)
    (hP : P.card ≤ 4 * m * b) (hA : 4 * m * g ≤ A.card)
    (hfpool : ∀ t ∈ P, f t = c)
    (hrho : ∀ t ∈ P, 0 ≤ rho t ∧ rho t ≤ 1) :
    0 ≤ Narayanan50CoupledRestoration.uniformIncrement P A f rho ∧
    Narayanan50CoupledRestoration.uniformIncrement P A f rho ≤
      ((b : ℝ) / (g : ℝ)) * c := by
  have hmR : 0 < (m : ℝ) := by exact_mod_cast hm
  have hgR : 0 < (g : ℝ) := by exact_mod_cast hg
  have hPR : (P.card : ℝ) ≤ 4 * (m : ℝ) * (b : ℝ) := by exact_mod_cast hP
  have hAR : 4 * (m : ℝ) * (g : ℝ) ≤ (A.card : ℝ) := by exact_mod_cast hA
  have hApos : 0 < (A.card : ℝ) :=
    lt_of_lt_of_le (by positivity : 0 < 4 * (m : ℝ) * (g : ℝ)) hAR
  have hloss0 : 0 ≤ Narayanan50CoupledRestoration.totalLoss P f rho := by
    unfold Narayanan50CoupledRestoration.totalLoss
    apply Finset.sum_nonneg
    intro t ht
    rw [hfpool t ht]
    exact mul_nonneg (hrho t ht).1 hc
  have hloss : Narayanan50CoupledRestoration.totalLoss P f rho ≤
      (P.card : ℝ) * c := by
    calc
      Narayanan50CoupledRestoration.totalLoss P f rho ≤ ∑ t ∈ P, c := by
        unfold Narayanan50CoupledRestoration.totalLoss
        apply Finset.sum_le_sum
        intro t ht
        rw [hfpool t ht]
        simpa using mul_le_mul_of_nonneg_right (hrho t ht).2 hc
      _ = (P.card : ℝ) * c := by simp
  have hfactor : 0 ≤ ((b : ℝ) / (g : ℝ)) * c := by positivity
  have hbound : Narayanan50CoupledRestoration.totalLoss P f rho ≤
      (((b : ℝ) / (g : ℝ)) * c) * (A.card : ℝ) := by
    calc
      Narayanan50CoupledRestoration.totalLoss P f rho ≤ (P.card : ℝ) * c := hloss
      _ ≤ (4 * (m : ℝ) * (b : ℝ)) * c := mul_le_mul_of_nonneg_right hPR hc
      _ = (((b : ℝ) / (g : ℝ)) * c) * (4 * (m : ℝ) * (g : ℝ)) := by
        field_simp
      _ ≤ (((b : ℝ) / (g : ℝ)) * c) * (A.card : ℝ) :=
        mul_le_mul_of_nonneg_left hAR hfactor
  exact ⟨div_nonneg hloss0 hApos.le, (div_le_iff₀ hApos).mpr hbound⟩

/-- A complete finite column has its exact slack and the claimed added-load bound. -/
theorem complete_weighted_column {I : Type*} [DecidableEq I]
    (S : Finset I) (w W d : I → ℝ) (a k : ℝ)
    (hk : 1 ≤ k) (ha : 0 ≤ a)
    (hw : ∀ i ∈ S, 0 ≤ w i) (hW : ∀ i ∈ S, k ≤ W i)
    (hsum : ∑ i ∈ S, w i ≤ 1)
    (hd : ∀ i ∈ S, 0 ≤ d i ∧ d i ≤ a * (w i / W i)) :
    0 ≤ normalizedLoad S w W ∧
    normalizedLoad S w W ≤ 1 / k ∧
    0 ≤ addedLoad S d ∧
    addedLoad S d ≤ a * normalizedLoad S w W ∧
    normalizedLoad S w W + addedLoad S d ≤ (1 + a) / k ∧
    completeSlack S w W = 1 - normalizedLoad S w W ∧
    0 ≤ completeSlack S w W ∧
    (1 + a ≤ k → addedLoad S d ≤ completeSlack S w W) := by
  have hkpos : 0 < k := by linarith
  have hWpos : ∀ i ∈ S, 0 < W i := fun i hi => lt_of_lt_of_le hkpos (hW i hi)
  have hnorm0 : 0 ≤ normalizedLoad S w W := by
    unfold normalizedLoad
    exact Finset.sum_nonneg fun i hi => div_nonneg (hw i hi) (hWpos i hi).le
  have hnorm : normalizedLoad S w W ≤ 1 / k := by
    calc
      normalizedLoad S w W ≤ ∑ i ∈ S, w i / k := by
        unfold normalizedLoad
        exact Finset.sum_le_sum fun i hi =>
          div_le_div_of_nonneg_left (hw i hi) hkpos (hW i hi)
      _ = (∑ i ∈ S, w i) / k := (Finset.sum_div S w k).symm
      _ ≤ 1 / k := div_le_div_of_nonneg_right hsum hkpos.le
  have hadd0 : 0 ≤ addedLoad S d := by
    unfold addedLoad
    exact Finset.sum_nonneg fun i hi => (hd i hi).1
  have hadd : addedLoad S d ≤ a * normalizedLoad S w W := by
    calc
      addedLoad S d ≤ ∑ i ∈ S, a * (w i / W i) := by
        unfold addedLoad
        exact Finset.sum_le_sum fun i hi => (hd i hi).2
      _ = a * normalizedLoad S w W := by rw [normalizedLoad, Finset.mul_sum]
  have htotal : normalizedLoad S w W + addedLoad S d ≤ (1 + a) / k := by
    calc
      normalizedLoad S w W + addedLoad S d ≤
          normalizedLoad S w W + a * normalizedLoad S w W := add_le_add le_rfl hadd
      _ = (1 + a) * normalizedLoad S w W := by ring
      _ ≤ (1 + a) * (1 / k) := mul_le_mul_of_nonneg_left hnorm (by linarith)
      _ = (1 + a) / k := by ring
  have hslack : completeSlack S w W = 1 - normalizedLoad S w W := by
    have hterm : ∀ i ∈ S, w i * (1 - 1 / W i) = w i - w i / W i := by
      intro i _
      ring
    unfold completeSlack normalizedLoad
    rw [Finset.sum_congr rfl hterm, Finset.sum_sub_distrib]
    ring
  have hnorm1 : normalizedLoad S w W ≤ 1 :=
    hnorm.trans ((div_le_iff₀ hkpos).mpr (by simpa using hk))
  have hslack0 : 0 ≤ completeSlack S w W := by rw [hslack]; linarith
  refine ⟨hnorm0, hnorm, hadd0, hadd, htotal, hslack, hslack0, ?_⟩
  intro hfit
  have htotal1 : normalizedLoad S w W + addedLoad S d ≤ 1 :=
    htotal.trans ((div_le_iff₀ hkpos).mpr (by simpa using hfit))
  rw [hslack]
  linarith

/-- The original qualification lower bound follows from the stated numerical data. -/
theorem original_gate_arithmetic (L ell m r A : ℝ)
    (hL : 128 ≤ L) (hell : L - 1 ≤ ell) (hm : 3 ≤ m)
    (_hr0 : 0 ≤ r) (hr : r ≤ 36) (hA : 0 < A)
    (hAbound : A ≤ 5 * L / (2 * (L - 1))) :
    kappa L ≤ max 0 (m - r / ell) / A := by
  have hLpos : 0 < L := by linarith
  have hLm1 : 0 < L - 1 := by linarith
  have hellpos : 0 < ell := lt_of_lt_of_le hLm1 hell
  have hratio : r / ell ≤ 36 / (L - 1) := by
    calc
      r / ell ≤ 36 / ell := div_le_div_of_nonneg_right hr hellpos.le
      _ ≤ 36 / (L - 1) := div_le_div_of_nonneg_left (by norm_num) hLm1 hell
  have hbase0 : 0 ≤ 3 - 36 / (L - 1) := by
    have hsmall : 36 / (L - 1) ≤ 3 := (div_le_iff₀ hLm1).mpr (by nlinarith)
    linarith
  have hnum : 3 - 36 / (L - 1) ≤ max 0 (m - r / ell) := by
    have : 3 - 36 / (L - 1) ≤ m - r / ell := by linarith
    exact this.trans (le_max_right _ _)
  calc
    kappa L = (3 - 36 / (L - 1)) / (5 * L / (2 * (L - 1))) := by
      unfold kappa
      field_simp
      ring
    _ ≤ (3 - 36 / (L - 1)) / A :=
      div_le_div_of_nonneg_left hbase0 hA hAbound
    _ ≤ max 0 (m - r / ell) / A := div_le_div_of_nonneg_right hnum hA.le

/-- The strict parameter certificate holds on the entire unbounded interval. -/
theorem long_circle_parameter_certificate (L : ℝ) (hL : 128 ≤ L) :
    0 < L - 25 ∧
    1 < kappa L ∧
    0 ≤ alpha L ∧
    0 < margin L ∧
    (1 + alpha L) / kappa L = 1 - margin L ∧
    (1 + alpha L) / kappa L < 1 := by
  have hLpos : 0 < L := by linarith
  have hL25 : 0 < L - 25 := by linarith
  have h6L78 : 0 < 6 * L - 78 := by linarith
  have hk : 1 < kappa L := by
    unfold kappa
    apply (lt_div_iff₀ (by positivity : 0 < 5 * L)).mpr
    nlinarith
  have ha : 0 ≤ alpha L := by
    exact div_nonneg (by norm_num) hL25.le
  have hpoly : 0 < L ^ 2 - 143 * L + 1950 := by
    have hprod : 0 ≤ (L - 128) * (L - 15) :=
      mul_nonneg (by linarith) (by linarith)
    nlinarith
  have hm : 0 < margin L := div_pos hpoly (mul_pos h6L78 hL25)
  have hidentity : (1 + alpha L) / kappa L = 1 - margin L := by
    unfold alpha kappa margin
    field_simp [ne_of_gt hLpos, ne_of_gt hL25, ne_of_gt h6L78]
    ring
  refine ⟨hL25, hk, ha, hm, hidentity, ?_⟩
  rw [hidentity]
  linarith

/-- Exact values at the first certified integer threshold. -/
theorem threshold_values :
    kappa 128 = 69 / 64 ∧
    alpha 128 = 8 / 103 ∧
    margin 128 = 1 / 2369 ∧
    (1 + alpha 128) / kappa 128 = 2368 / 2369 := by
  norm_num [kappa, alpha, margin]

end Narayanan51ShiftedRoot
