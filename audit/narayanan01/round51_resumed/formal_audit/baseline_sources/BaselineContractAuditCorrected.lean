import Narayanan01
import Narayanan44RootWord
import Narayanan45RowRestoration
import Narayanan46RowRestoration
import Narayanan47MatchingExclusivity
import Narayanan48MatchingConflicts
import Narayanan49MissingSlotUnion
import Narayanan50CoupledRestoration

open scoped BigOperators

-- Independently written checks of the fixed target and R50 public contract.
example : Narayanan01.Conjecture =
    (∀ n : ℕ, 1 ≤ n → ∀ G : SimpleGraph (Fin n),
      Narayanan01.hamiltonCount G ≤ (Narayanan01.loopedAdjacency G).permanent) := rfl

example (H h : ℝ) : Narayanan50CoupledRestoration.withdrawalFraction H h =
    (if H = 0 then 0 else max 0 (H + h - 1) / H) := rfl

example {T : Type*} [DecidableEq T] (P : Finset T) (f rho : T → ℝ) :
    Narayanan50CoupledRestoration.totalLoss P f rho = ∑ t ∈ P, rho t * f t := rfl

example {T : Type*} [DecidableEq T] (P A : Finset T) (f rho : T → ℝ) :
    Narayanan50CoupledRestoration.uniformIncrement P A f rho =
      (∑ t ∈ P, rho t * f t) / (A.card : ℝ) := rfl

example {T : Type*} [DecidableEq T] (P A : Finset T) (f rho : T → ℝ) (t : T) :
    Narayanan50CoupledRestoration.updatedRow P A f rho t =
      f t - (if t ∈ P then rho t * f t else 0) +
        (if t ∈ A then (∑ s ∈ P, rho s * f s) / (A.card : ℝ) else 0) := rfl

example (H h : ℝ) (hH0 : 0 ≤ H) (hH1 : H ≤ 1) (hh0 : 0 ≤ h) (hh1 : h ≤ 1) :
    0 ≤ Narayanan50CoupledRestoration.withdrawalFraction H h ∧
    Narayanan50CoupledRestoration.withdrawalFraction H h ≤ h ∧
    H * Narayanan50CoupledRestoration.withdrawalFraction H h = max 0 (H + h - 1) ∧
    0 ≤ H * (1 - Narayanan50CoupledRestoration.withdrawalFraction H h) + h ∧
    H * (1 - Narayanan50CoupledRestoration.withdrawalFraction H h) + h ≤ 1 :=
  Narayanan50CoupledRestoration.withdrawal_fraction_contract H h hH0 hH1 hh0 hh1

example {T : Type*} [DecidableEq T] [Fintype T]
    (P A : Finset T) (f rho : T → ℝ)
    (hdisjoint : Disjoint P A) (hpositive : 0 < A.card)
    (hfnonnegative : ∀ t, 0 ≤ f t)
    (hrho : ∀ t ∈ P, 0 ≤ rho t ∧ rho t ≤ 1) :
    0 ≤ Narayanan50CoupledRestoration.uniformIncrement P A f rho ∧
    Narayanan50CoupledRestoration.totalLoss P f rho =
      (A.card : ℝ) * Narayanan50CoupledRestoration.uniformIncrement P A f rho ∧
    (∀ t ∈ P, Narayanan50CoupledRestoration.updatedRow P A f rho t = (1 - rho t) * f t) ∧
    (∀ t ∈ A, Narayanan50CoupledRestoration.updatedRow P A f rho t =
      f t + Narayanan50CoupledRestoration.uniformIncrement P A f rho) ∧
    (∀ t, t ∉ P → t ∉ A → Narayanan50CoupledRestoration.updatedRow P A f rho t = f t) ∧
    (∀ t, 0 ≤ Narayanan50CoupledRestoration.updatedRow P A f rho t) ∧
    (∑ t, Narayanan50CoupledRestoration.updatedRow P A f rho t) = ∑ t, f t :=
  Narayanan50CoupledRestoration.finite_combined_row_restoration P A f rho
    hdisjoint hpositive hfnonnegative hrho

example {T : Type*} [DecidableEq T]
    (P1 P2 A : Finset T) (f rho : T → ℝ) (c a b : ℝ)
    (hdisjoint : Disjoint P1 P2) (hrepairDisjoint : Disjoint (P1 ∪ P2) A)
    (hcard1 : P1.card = A.card) (hcard2 : P2.card = A.card)
    (hpositive : 0 < A.card) (hc : 0 ≤ c)
    (ha : 0 ≤ a ∧ a ≤ 1) (hb : 0 ≤ b ∧ b ≤ 1)
    (hfpool : ∀ t ∈ P1 ∪ P2, f t = c)
    (hrho1 : ∀ t ∈ P1, 0 ≤ rho t ∧ rho t ≤ a)
    (hrho2 : ∀ t ∈ P2, 0 ≤ rho t ∧ rho t ≤ b) :
    0 ≤ Narayanan50CoupledRestoration.uniformIncrement (P1 ∪ P2) A f rho ∧
    Narayanan50CoupledRestoration.uniformIncrement (P1 ∪ P2) A f rho ≤ (a + b) * c :=
  Narayanan50CoupledRestoration.two_pool_increment_bound P1 P2 A f rho c a b
    hdisjoint hrepairDisjoint hcard1 hcard2 hpositive hc ha hb hfpool hrho1 hrho2

example {T : Type*} [DecidableEq T]
    (P1 P2 A : Finset T) (f rho : T → ℝ) (c : ℝ)
    (hdisjoint : Disjoint P1 P2) (hdisjoint1A : Disjoint P1 A) (hdisjoint2A : Disjoint P2 A)
    (hcard1 : P1.card = 4) (hcard2 : P2.card = 4) (hcardA : A.card = 4)
    (hc : 0 ≤ c) (hfpool : ∀ t ∈ P1 ∪ P2, f t = c)
    (hrho1 : ∀ t ∈ P1, 0 ≤ rho t ∧ rho t ≤ 1)
    (hrho2 : ∀ t ∈ P2, 0 ≤ rho t ∧ rho t ≤ (1 / 2 : ℝ)) :
    0 ≤ Narayanan50CoupledRestoration.uniformIncrement (P1 ∪ P2) A f rho ∧
    Narayanan50CoupledRestoration.uniformIncrement (P1 ∪ P2) A f rho ≤ 3 * c / 2 :=
  Narayanan50CoupledRestoration.four_exit_three_halves_bound P1 P2 A f rho c
    hdisjoint hdisjoint1A hdisjoint2A hcard1 hcard2 hcardA hc hfpool hrho1 hrho2

#print Narayanan01.Conjecture
#print Narayanan01.CountingConjecture
#print Narayanan01.WeightConjecture
#print Narayanan50CoupledRestoration.withdrawalFraction
#print Narayanan50CoupledRestoration.totalLoss
#print Narayanan50CoupledRestoration.uniformIncrement
#print Narayanan50CoupledRestoration.updatedRow

#check Narayanan01.loopedAdjacency_diagonal
#print axioms Narayanan01.loopedAdjacency_diagonal
#check Narayanan01.loopedAdjacency_symmetric
#print axioms Narayanan01.loopedAdjacency_symmetric
#check Narayanan01.loopedAdjacency_eq_one_add_adjMatrix
#print axioms Narayanan01.loopedAdjacency_eq_one_add_adjMatrix
#check Narayanan01.cycleWeight_eq_indicator
#print axioms Narayanan01.cycleWeight_eq_indicator
#check Narayanan01.orderWeight_eq_indicator
#print axioms Narayanan01.orderWeight_eq_indicator
#check Narayanan01.sum_cycleWeight_eq_legalCount
#print axioms Narayanan01.sum_cycleWeight_eq_legalCount
#check Narayanan01.sum_orderWeight_eq_hamiltonCount
#print axioms Narayanan01.sum_orderWeight_eq_hamiltonCount
#check Narayanan01.permanent_eq_legalCount
#print axioms Narayanan01.permanent_eq_legalCount
#check Narayanan01.conjecture_iff_counting
#print axioms Narayanan01.conjecture_iff_counting
#check Narayanan01.conjecture_iff_weights
#print axioms Narayanan01.conjecture_iff_weights
#check Narayanan01.hamiltonCount_one
#print axioms Narayanan01.hamiltonCount_one
#check Narayanan01.permanent_one_vertex
#print axioms Narayanan01.permanent_one_vertex
#check Narayanan01.target_one_vertex
#print axioms Narayanan01.target_one_vertex
#check Narayanan44RootWord.usable_card_eq_indicator_sum
#print axioms Narayanan44RootWord.usable_card_eq_indicator_sum
#check Narayanan44RootWord.unavailable_eq_compl
#print axioms Narayanan44RootWord.unavailable_eq_compl
#check Narayanan44RootWord.unavailable_card_eq
#print axioms Narayanan44RootWord.unavailable_card_eq
#check Narayanan44RootWord.unavailable_direction_count_eq
#print axioms Narayanan44RootWord.unavailable_direction_count_eq
#check Narayanan44RootWord.shift_mem_unavailable
#print axioms Narayanan44RootWord.shift_mem_unavailable
#check Narayanan44RootWord.shift_injective
#print axioms Narayanan44RootWord.shift_injective
#check Narayanan44RootWord.selected_double_zero_card_le
#print axioms Narayanan44RootWord.selected_double_zero_card_le
#check Narayanan44RootWord.selected_two_directions_le
#print axioms Narayanan44RootWord.selected_two_directions_le
#check Narayanan44RootWord.back_two_mem_unavailable
#print axioms Narayanan44RootWord.back_two_mem_unavailable
#check Narayanan44RootWord.two_invalid_starts_distinct
#print axioms Narayanan44RootWord.two_invalid_starts_distinct
#check Narayanan44RootWord.one_zero_two_unavailable
#print axioms Narayanan44RootWord.one_zero_two_unavailable
#check Narayanan44RootWord.one_zero_four_directions
#print axioms Narayanan44RootWord.one_zero_four_directions
#check Narayanan45RowRestoration.finite_row_restoration
#print axioms Narayanan45RowRestoration.finite_row_restoration
#check Narayanan46RowRestoration.finite_row_restoration_at_most_twice
#print axioms Narayanan46RowRestoration.finite_row_restoration_at_most_twice
#check Narayanan47MatchingExclusivity.matching_edges_equal_of_shared
#print axioms Narayanan47MatchingExclusivity.matching_edges_equal_of_shared
#check Narayanan47MatchingExclusivity.repair_type_unique
#print axioms Narayanan47MatchingExclusivity.repair_type_unique
#check Narayanan47MatchingExclusivity.active_type_unique
#print axioms Narayanan47MatchingExclusivity.active_type_unique
#check Narayanan48MatchingConflicts.generic_active_type_unique
#print axioms Narayanan48MatchingConflicts.generic_active_type_unique
#check Narayanan48MatchingConflicts.generic_repair_type_unique
#print axioms Narayanan48MatchingConflicts.generic_repair_type_unique
#check Narayanan48MatchingConflicts.six_row_conflict
#print axioms Narayanan48MatchingConflicts.six_row_conflict
#check Narayanan48MatchingConflicts.six_repair_conflict
#print axioms Narayanan48MatchingConflicts.six_repair_conflict
#check Narayanan48MatchingConflicts.six_active_type_unique
#print axioms Narayanan48MatchingConflicts.six_active_type_unique
#check Narayanan48MatchingConflicts.six_repair_type_unique
#print axioms Narayanan48MatchingConflicts.six_repair_type_unique
#check Narayanan49MissingSlotUnion.zero_witness_subset
#print axioms Narayanan49MissingSlotUnion.zero_witness_subset
#check Narayanan49MissingSlotUnion.zero_witness_card
#print axioms Narayanan49MissingSlotUnion.zero_witness_card
#check Narayanan49MissingSlotUnion.two_blocks_shared_zero_budget
#print axioms Narayanan49MissingSlotUnion.two_blocks_shared_zero_budget
#check Narayanan49MissingSlotUnion.cluster_union_budget
#print axioms Narayanan49MissingSlotUnion.cluster_union_budget
#check Narayanan50CoupledRestoration.withdrawal_fraction_contract
#print axioms Narayanan50CoupledRestoration.withdrawal_fraction_contract
#check Narayanan50CoupledRestoration.finite_combined_row_restoration
#print axioms Narayanan50CoupledRestoration.finite_combined_row_restoration
#check Narayanan50CoupledRestoration.two_pool_increment_bound
#print axioms Narayanan50CoupledRestoration.two_pool_increment_bound
#check Narayanan50CoupledRestoration.four_exit_three_halves_bound
#print axioms Narayanan50CoupledRestoration.four_exit_three_halves_bound

#print Narayanan49MissingSlotUnion.zeroWitnessDirections
#print Narayanan49MissingSlotUnion.clusterSlots
#print axioms Narayanan01.Conjecture
#print axioms Narayanan01.CountingConjecture
#print axioms Narayanan01.WeightConjecture
#print axioms Narayanan49MissingSlotUnion.zeroWitnessDirections
#print axioms Narayanan49MissingSlotUnion.clusterSlots
#print axioms Narayanan50CoupledRestoration.withdrawalFraction
#print axioms Narayanan50CoupledRestoration.totalLoss
#print axioms Narayanan50CoupledRestoration.uniformIncrement
#print axioms Narayanan50CoupledRestoration.updatedRow
