import Mathlib

namespace Narayanan57OrdinaryC4

/-- The improved ordinary-C4/one-long-circle complete-column scalar bound. -/
noncomputable def completeColumnBound (e : ℝ) : ℝ :=
  (2 : ℝ) / 9 + e * (e - 24) / (6 * (e - 25) * (e - 13))

/-- The retained long-circle baseline bound from R52, after the
    twelve-core cross-count and the original K gate. -/
noncomputable def longBaselineBound (e : ℝ) : ℝ :=
  e / (6 * (e - 13))

/-- One shared R55 row-loss budget, spread over 4*m*g legal exits,
    gives the multiplicative long-edge factor 1+1/g. -/
noncomputable def longRestorationFactor (e : ℝ) : ℝ :=
  1 + 1 / (e - 25)

theorem complete_column_bound_decomposition (e : ℝ) (he : 26 ≤ e) :
    (2 : ℝ) / 9 +
        longRestorationFactor e * longBaselineBound e =
      completeColumnBound e := by
  have h25 : e - 25 ≠ 0 := ne_of_gt (by linarith)
  have h13 : e - 13 ≠ 0 := ne_of_gt (by linarith)
  unfold longRestorationFactor longBaselineBound completeColumnBound
  field_simp [h25, h13]
  ring

theorem complete_column_bound_margin (e : ℝ) (he : 26 ≤ e) :
    1 - completeColumnBound e =
      (11 * e ^ 2 - 460 * e + 4550) /
        (18 * (e - 25) * (e - 13)) := by
  have h25 : e - 25 ≠ 0 := ne_of_gt (by linarith)
  have h13 : e - 13 ≠ 0 := ne_of_gt (by linarith)
  unfold completeColumnBound
  field_simp [h25, h13]
  ring

theorem complete_column_bound_lt_one (e : ℝ) (he : 26 ≤ e) :
    completeColumnBound e < 1 := by
  have h25 : 0 < e - 25 := by linarith
  have h13 : 0 < e - 13 := by linarith
  have hden : 0 < 18 * (e - 25) * (e - 13) := by positivity
  have hlin : 0 < 11 * e - 174 := by nlinarith
  have hpoly : 0 < 11 * e ^ 2 - 460 * e + 4550 := by
    have hfactor : 0 < (e - 26) * (11 * e - 174) + 26 := by
      have hnonneg : 0 ≤ e - 26 := by linarith
      have hpositive : 0 < 11 * e - 174 := hlin
      positivity
    nlinarith
  have hdiff : 0 < 1 - completeColumnBound e := by
    rw [complete_column_bound_margin e he]
    exact div_pos hpoly hden
  linarith

theorem endpoint_e26 :
    completeColumnBound 26 = (8 : ℝ) / 9 := by
  norm_num [completeColumnBound]

theorem endpoint_e28 :
    completeColumnBound 28 = (86 : ℝ) / 135 := by
  norm_num [completeColumnBound]

/-- Exact ordinary-column scalar for the e=24 safe-root dichotomy:
    all long repairs are bounded by one complete copy of the long baseline. -/
theorem endpoint_e24_safe_root :
    (2 : ℝ) / 9 + 2 * (24 / (6 * (24 - 13))) = (94 : ℝ) / 99 := by
  norm_num

theorem endpoint_e24_safe_root_lt_one :
    (2 : ℝ) / 9 + 2 * (24 / (6 * (24 - 13))) < 1 := by
  norm_num

theorem margin_e26 :
    1 - completeColumnBound 26 = (1 : ℝ) / 9 := by
  norm_num [completeColumnBound]

theorem short_baseline_le_two_ninths (m : ℕ) (hm : 3 ≤ m) :
    (2 : ℝ) / (3 * (m : ℝ)) ≤ 2 / 9 := by
  have hmR : (3 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
  apply (div_le_iff₀ (by positivity : 0 < 3 * (m : ℝ))).2
  nlinarith

/-- Abstract form of the R55 shared-allocation argument.
    For each borrowed pair p, the original allocation over all roots
    sums to at most one. Each root/pair has at most four distinct
    actual outcomes. Every actual pool loss fraction is bounded by
    that root's original allocation. -/
theorem shared_pool_loss_bound
    {P V I : Type*} [DecidableEq P] [DecidableEq V] [DecidableEq I]
    (pairs : Finset P) (roots : Finset V) (S : Finset I)
    (B : P → V → Finset I) (h : P → V → ℝ)
    (rho : I → ℝ) (f : ℝ)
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
  have hpair : ∀ p ∈ pairs,
      (∑ v ∈ roots, ∑ t ∈ B p v, rho t) ≤ 4 := by
    intro p hp
    calc
      (∑ v ∈ roots, ∑ t ∈ B p v, rho t) ≤
          ∑ v ∈ roots, 4 * h p v :=
        Finset.sum_le_sum (fun v hv => hgroup p hp v hv)
      _ = 4 * (∑ v ∈ roots, h p v) := by rw [Finset.mul_sum]
      _ ≤ 4 := by linarith [hsum p hp]
  have htotal : (∑ t ∈ S, rho t) ≤ 4 * (pairs.card : ℝ) := by
    rw [hsplit]
    calc
      (∑ p ∈ pairs, ∑ v ∈ roots, ∑ t ∈ B p v, rho t) ≤
          ∑ p ∈ pairs, (4 : ℝ) :=
        Finset.sum_le_sum hpair
      _ = 4 * (pairs.card : ℝ) := by simp; ring
  have hnonneg : 0 ≤ ∑ t ∈ S, rho t := by
    rw [hsplit]
    exact Finset.sum_nonneg fun p hp =>
      Finset.sum_nonneg fun v hv =>
        Finset.sum_nonneg fun t ht => (hrho p hp v hv t ht).1
  rw [← Finset.sum_mul]
  exact ⟨mul_nonneg hnonneg hf,
    mul_le_mul_of_nonneg_right htotal hf⟩

end Narayanan57OrdinaryC4
