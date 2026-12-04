import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Ring

/-!
# R44: actual cyclic root-word slots

This file formalizes only the cyclic-word and direction-slot lemmas. It does
not formalize the graph carrier, I relation, selector, A/B/C recipes or the
full common-flow theorem. `n` is an actual even-circle length in the application;
the proofs below work for every `n ≥ 4`. Rotation arithmetic is in `ZMod n`.
-/
namespace Narayanan44RootWord

open scoped BigOperators

variable {n : ℕ} [NeZero n]

/-- A borrowed block starts at k and uses the vertices k,k+1. Its outside
endpoints are k-1,k+2, which must both be adjacent to the released root. -/
noncomputable def usableStarts (epsilon : ZMod n → Bool) : Finset (ZMod n) :=
  Finset.univ.filter fun k => epsilon (k - 1) = true ∧ epsilon (k + 2) = true

/-- Structurally unavailable starts; these are absent before qualification
or complete-row normalization is applied. -/
noncomputable def unavailableStarts (epsilon : ZMod n → Bool) : Finset (ZMod n) :=
  Finset.univ.filter fun k => epsilon (k - 1) = false ∨ epsilon (k + 2) = false

/-- Each actual inverse block has two old directed-cycle slots. -/
noncomputable def unavailableDirections (epsilon : ZMod n → Bool) :
    Finset (ZMod n × Fin 2) :=
  unavailableStarts epsilon ×ˢ Finset.univ

/-- The original b_R count is the sum of the two outside endpoint indicators. -/
theorem usable_card_eq_indicator_sum (epsilon : ZMod n → Bool) :
    (usableStarts epsilon).card =
      ∑ k : ZMod n, (epsilon (k - 1)).toNat * (epsilon (k + 2)).toNat := by
  classical
  rw [usableStarts, Finset.card_eq_sum_ones, Finset.sum_filter]
  apply Finset.sum_congr rfl
  intro k _
  cases hleft : epsilon (k - 1) <;>
    cases hright : epsilon (k + 2) <;> simp

/-- Structural failures are exactly the complement of the usable block starts. -/
theorem unavailable_eq_compl (epsilon : ZMod n → Bool) :
    unavailableStarts epsilon = (usableStarts epsilon)ᶜ := by
  classical
  ext k
  cases hleft : epsilon (k - 1) <;>
    cases hright : epsilon (k + 2) <;>
      simp [unavailableStarts, usableStarts, hleft, hright]

/-- This identifies the exact structural slack count n-b_R, not only a lower bound. -/
theorem unavailable_card_eq (epsilon : ZMod n → Bool) :
    (unavailableStarts epsilon).card = n - (usableStarts epsilon).card := by
  classical
  rw [unavailable_eq_compl, Finset.card_compl]
  simp

/-- The unweighted direction-slot reserve is exactly 2(n-b_R). Multiplication
by the common positive channel weight gives the original S_0 contribution. -/
theorem unavailable_direction_count_eq (epsilon : ZMod n → Bool) :
    (unavailableDirections epsilon).card =
      2 * (n - ∑ k : ZMod n, (epsilon (k - 1)).toNat * (epsilon (k + 2)).toNat) := by
  classical
  simp only [unavailableDirections, Finset.card_product, Finset.card_univ,
    Fintype.card_fin]
  rw [unavailable_card_eq, usable_card_eq_indicator_sum]
  omega

/-- A zero at the selected block's LEFT endpoint j makes j+1 unavailable. -/
theorem shift_mem_unavailable (epsilon : ZMod n → Bool) (j : ZMod n)
    (hzero : epsilon j = false) :
    j + 1 ∈ unavailableStarts epsilon := by
  classical
  apply Finset.mem_filter.mpr
  refine ⟨Finset.mem_univ _, Or.inl ?_⟩
  simpa using hzero

omit [NeZero n] in
/-- Translation by one is injective; no unavailable start is spent twice. -/
theorem shift_injective : Function.Injective (fun j : ZMod n => j + 1) := by
  intro j k h
  exact add_right_cancel h

/-- Any chosen collection of actual adjacent double-zero blocks injects into
unavailable starts. The left zero is sufficient for the displayed injection. -/
theorem selected_double_zero_card_le (epsilon : ZMod n → Bool)
    (selected : Finset (ZMod n))
    (hselected : ∀ j ∈ selected, epsilon j = false ∧ epsilon (j + 1) = false) :
    selected.card ≤ (unavailableStarts epsilon).card := by
  classical
  have hsubset : selected.image (fun j => j + 1) ⊆ unavailableStarts epsilon := by
    intro k hk
    obtain ⟨j, hj, rfl⟩ := Finset.mem_image.mp hk
    exact shift_mem_unavailable epsilon j (hselected j hj).1
  calc
    selected.card = (selected.image (fun j => j + 1)).card :=
      (Finset.card_image_of_injective selected shift_injective).symm
    _ ≤ (unavailableStarts epsilon).card := Finset.card_le_card hsubset

/-- Both absent direction slots remain available for each injected block. -/
theorem selected_two_directions_le (epsilon : ZMod n → Bool)
    (selected : Finset (ZMod n))
    (hselected : ∀ j ∈ selected, epsilon j = false ∧ epsilon (j + 1) = false) :
    2 * selected.card ≤ (unavailableDirections epsilon).card := by
  classical
  have h := selected_double_zero_card_le epsilon selected hselected
  simp only [unavailableDirections, Finset.card_product, Finset.card_univ,
    Fintype.card_fin]
  omega

/-- A root-word zero also invalidates the start two positions before it. -/
theorem back_two_mem_unavailable (epsilon : ZMod n → Bool) (j : ZMod n)
    (hzero : epsilon j = false) :
    j - 2 ∈ unavailableStarts epsilon := by
  classical
  apply Finset.mem_filter.mpr
  refine ⟨Finset.mem_univ _, Or.inr ?_⟩
  simpa using hzero

omit [NeZero n] in
/-- The two starts invalidated by one zero are distinct, including n=4. -/
theorem two_invalid_starts_distinct (hn : 4 ≤ n) (j : ZMod n) :
    j + 1 ≠ j - 2 := by
  intro h
  have hz : (3 : ZMod n) = 0 := by
    calc
      (3 : ZMod n) = (j + 1) - (j - 2) := by ring
      _ = 0 := sub_eq_zero.mpr h
  have hdiv : n ∣ 3 := (ZMod.natCast_eq_zero_iff 3 n).mp hz
  have hle : n ≤ 3 := Nat.le_of_dvd (by decide : 0 < 3) hdiv
  omega

/-- At least two unavailable block starts occur in the SAME actual circle. -/
theorem one_zero_two_unavailable (hn : 4 ≤ n)
    (epsilon : ZMod n → Bool) (j : ZMod n) (hzero : epsilon j = false) :
    2 ≤ (unavailableStarts epsilon).card := by
  classical
  have hne := two_invalid_starts_distinct hn j
  have hsubset : ({j + 1, j - 2} : Finset (ZMod n)) ⊆ unavailableStarts epsilon := by
    intro k hk
    simp only [Finset.mem_insert, Finset.mem_singleton] at hk
    rcases hk with h | h
    · subst k
      exact shift_mem_unavailable epsilon j hzero
    · subst k
      exact back_two_mem_unavailable epsilon j hzero
  have hc := Finset.card_le_card hsubset
  simpa [hne] using hc

/-- A single zero pays four absent actual old-direction slots in that circle. -/
theorem one_zero_four_directions (hn : 4 ≤ n)
    (epsilon : ZMod n → Bool) (j : ZMod n) (hzero : epsilon j = false) :
    4 ≤ (unavailableDirections epsilon).card := by
  classical
  have h := one_zero_two_unavailable hn epsilon j hzero
  simp only [unavailableDirections, Finset.card_product, Finset.card_univ,
    Fintype.card_fin]
  omega

end Narayanan44RootWord
