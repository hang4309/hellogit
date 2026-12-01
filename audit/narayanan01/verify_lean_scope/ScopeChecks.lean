import Narayanan01

/-! Independent mechanical checks of encoding and small boundary cases.
This file asserts no proof of Narayanan01.Conjecture. -/

open scoped BigOperators Classical
open Narayanan01

namespace IndependentScopeChecks

theorem expanded_target : Conjecture ↔
    (∀ n : ℕ, 1 ≤ n → ∀ G : SimpleGraph (Fin n),
      (Finset.univ.filter (fun σ : Equiv.Perm (Fin n) =>
        ∀ k : Fin (n - 1),
          G.Adj (σ ⟨k.val, by omega⟩) (σ ⟨k.val + 1, by omega⟩))).card ≤
      (1 + G.adjMatrix ℕ).permanent) := by
  have expandCount (n : ℕ) (G : SimpleGraph (Fin n)) : hamiltonCount G =
      (Finset.univ.filter (fun σ : Equiv.Perm (Fin n) =>
        ∀ k : Fin (n - 1),
          G.Adj (σ ⟨k.val, by omega⟩) (σ ⟨k.val + 1, by omega⟩))).card := by
    unfold hamiltonCount hamiltonOrderings
    congr 1
    ext σ
    simp only [Finset.mem_filter, Finset.mem_univ, true_and,
      IsHamiltonOrdering, leftPosition, rightPosition]
  simp only [Conjecture, expandCount, loopedAdjacency_eq_one_add_adjMatrix]

theorem hamilton_zero (G : SimpleGraph (Fin 0)) : hamiltonCount G = 1 := by
  unfold hamiltonCount hamiltonOrderings
  rw [Finset.filter_true_of_mem (fun σ _ i => Fin.elim0 i)]
  exact Fintype.card_unique

theorem permanent_zero_vertices (G : SimpleGraph (Fin 0)) :
    (loopedAdjacency G).permanent = 1 :=
  Matrix.permanent_isEmpty

theorem complete_two_hamilton : hamiltonCount (⊤ : SimpleGraph (Fin 2)) = 2 := by
  have allOrders : ∀ σ : Equiv.Perm (Fin 2),
      IsHamiltonOrdering (⊤ : SimpleGraph (Fin 2)) σ := by
    intro σ i
    change σ (leftPosition i) ≠ σ (rightPosition i)
    intro h
    have hval := congrArg Fin.val (σ.injective h)
    simp [leftPosition, rightPosition] at hval
  unfold hamiltonCount hamiltonOrderings
  rw [Finset.filter_true_of_mem (fun σ _ => allOrders σ)]
  change Fintype.card (Equiv.Perm (Fin 2)) = 2
  rw [Fintype.card_perm, Fintype.card_fin]
  rfl

theorem complete_two_permanent :
    (loopedAdjacency (⊤ : SimpleGraph (Fin 2))).permanent = 2 := by
  have allPerms : ∀ π : Equiv.Perm (Fin 2),
      IsLegalPermutation (⊤ : SimpleGraph (Fin 2)) π := by
    intro π v
    change v = π v ∨ v ≠ π v
    exact em _
  rw [permanent_eq_legalCount]
  unfold legalCount legalPermutations
  rw [Finset.filter_true_of_mem (fun π _ => allPerms π)]
  change Fintype.card (Equiv.Perm (Fin 2)) = 2
  rw [Fintype.card_perm, Fintype.card_fin]
  rfl

theorem empty_two_hamilton : hamiltonCount (⊥ : SimpleGraph (Fin 2)) = 0 := by
  have noOrders : ∀ σ : Equiv.Perm (Fin 2),
      ¬ IsHamiltonOrdering (⊥ : SimpleGraph (Fin 2)) σ := by
    intro σ h
    exact h (0 : Fin 1)
  simp [hamiltonCount, hamiltonOrderings, noOrders]

theorem empty_two_permanent :
    (loopedAdjacency (⊥ : SimpleGraph (Fin 2))).permanent = 1 := by
  simp [loopedAdjacency_eq_one_add_adjMatrix]

theorem every_identity_legal {n : ℕ} (G : SimpleGraph (Fin n)) :
    IsLegalPermutation G (Equiv.refl _) := by
  intro v
  exact Or.inl rfl

theorem edge_swap_legal {n : ℕ} (G : SimpleGraph (Fin n))
    (u v : Fin n) (h : G.Adj u v) : IsLegalPermutation G (Equiv.swap u v) := by
  intro x
  by_cases hx : x = u
  · subst x
    right
    simpa using h
  · by_cases hv : x = v
    · subst x
      right
      simpa using h.symm
    · left
      simp [Equiv.swap_apply_def, hx, hv]

def pathThree : SimpleGraph (Fin 3) where
  Adj u v := u.val + 1 = v.val ∨ v.val + 1 = u.val
  symm := ⟨fun _ _ h => h.symm⟩
  loopless := ⟨by intro u h; omega⟩

theorem path_identity_order : IsHamiltonOrdering pathThree (Equiv.refl _) := by
  intro i
  exact Or.inl rfl

theorem path_no_wrap_edge : ¬ pathThree.Adj (0 : Fin 3) (2 : Fin 3) := by
  norm_num [pathThree]

theorem path_reverse_order :
    IsHamiltonOrdering pathThree (Equiv.swap (0 : Fin 3) 2) := by
  intro i
  have hi : i.val = 0 ∨ i.val = 1 := by omega
  rcases hi with hi | hi
  · have heq : i = (0 : Fin 2) := Fin.ext hi
    subst i
    norm_num [pathThree, leftPosition, rightPosition, Equiv.swap_apply_def]
  · have heq : i = (1 : Fin 2) := Fin.ext hi
    subst i
    norm_num [pathThree, leftPosition, rightPosition, Equiv.swap_apply_def]

theorem reversal_is_distinct :
    (Equiv.refl (Fin 3)) ≠ Equiv.swap (0 : Fin 3) 2 := by
  intro h
  have hzero := congrArg (fun σ : Equiv.Perm (Fin 3) => σ 0) h
  norm_num at hzero

theorem path_forward_weight_one : orderWeight pathThree (Equiv.refl _) = 1 := by
  rw [orderWeight_eq_indicator, ite_eq_left path_identity_order]

theorem path_reverse_weight_one :
    orderWeight pathThree (Equiv.swap (0 : Fin 3) 2) = 1 := by
  rw [orderWeight_eq_indicator, ite_eq_left path_reverse_order]

#print axioms expanded_target
#print axioms hamilton_zero
#print axioms permanent_zero_vertices
#print axioms complete_two_hamilton
#print axioms complete_two_permanent
#print axioms empty_two_hamilton
#print axioms empty_two_permanent
#print axioms every_identity_legal
#print axioms edge_swap_legal
#print axioms path_identity_order
#print axioms path_no_wrap_edge
#print axioms path_reverse_order
#print axioms reversal_is_distinct
#print axioms path_forward_weight_one
#print axioms path_reverse_weight_one

end IndependentScopeChecks
