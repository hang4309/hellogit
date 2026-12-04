import Mathlib.Combinatorics.SimpleGraph.AdjMatrix
import Mathlib.LinearAlgebra.Matrix.Permanent

/-!
# Narayanan's graph inequality: exact 0/1 statement

`Conjecture` below is a definition of the still-open proof obligation, not a
theorem or an axiom. All graphs in this file are simple undirected graphs.
The matrix is `I + Adj(G)`, including diagonal entries equal to one. A
Hamilton ordering is a vertex permutation with all consecutive pairs adjacent;
its reversal is counted separately. The one-vertex count is one.

The theorems in this file only establish the statement's counting interpretation
and the one-vertex boundary case. They do not prove the arbitrary-size inequality.
-/

namespace Narayanan01

open scoped BigOperators Classical

/-- Position before an edge of a list of length `n`. -/
def leftPosition {n : ℕ} (i : Fin (n - 1)) : Fin n :=
  ⟨i.val, by omega⟩

/-- Position after the same edge. There is no wrap-around edge. -/
def rightPosition {n : ℕ} (i : Fin (n - 1)) : Fin n :=
  ⟨i.val + 1, by omega⟩

/-- The permutation is interpreted as an ordering, not as a cycle. -/
def IsHamiltonOrdering {n : ℕ} (G : SimpleGraph (Fin n))
    (σ : Equiv.Perm (Fin n)) : Prop :=
  ∀ i : Fin (n - 1), G.Adj (σ (leftPosition i)) (σ (rightPosition i))

/-- Fixed points and transpositions across graph edges are both allowed. -/
def IsLegalPermutation {n : ℕ} (G : SimpleGraph (Fin n))
    (π : Equiv.Perm (Fin n)) : Prop :=
  ∀ v, v = π v ∨ G.Adj v (π v)

noncomputable def hamiltonOrderings {n : ℕ} (G : SimpleGraph (Fin n)) :
    Finset (Equiv.Perm (Fin n)) := by
  classical
  exact Finset.univ.filter (IsHamiltonOrdering G)

noncomputable def legalPermutations {n : ℕ} (G : SimpleGraph (Fin n)) :
    Finset (Equiv.Perm (Fin n)) := by
  classical
  exact Finset.univ.filter (IsLegalPermutation G)

noncomputable def hamiltonCount {n : ℕ} (G : SimpleGraph (Fin n)) : ℕ :=
  (hamiltonOrderings G).card

noncomputable def legalCount {n : ℕ} (G : SimpleGraph (Fin n)) : ℕ :=
  (legalPermutations G).card

/-- The natural-number 0/1 matrix with graph edges and all diagonal entries. -/
noncomputable def loopedAdjacency {n : ℕ} (G : SimpleGraph (Fin n)) :
    Matrix (Fin n) (Fin n) ℕ := by
  classical
  exact fun i j => if i = j ∨ G.Adj i j then 1 else 0

theorem loopedAdjacency_diagonal {n : ℕ} (G : SimpleGraph (Fin n)) (i : Fin n) :
    loopedAdjacency G i i = 1 := by
  classical
  simp [loopedAdjacency]

theorem loopedAdjacency_symmetric {n : ℕ} (G : SimpleGraph (Fin n))
    (i j : Fin n) : loopedAdjacency G i j = loopedAdjacency G j i := by
  classical
  simp only [loopedAdjacency, eq_comm, G.adj_comm]

/-- This verifies explicitly that the matrix is `I + Adj(G)`. -/
theorem loopedAdjacency_eq_one_add_adjMatrix {n : ℕ}
    (G : SimpleGraph (Fin n)) [DecidableRel G.Adj] :
    loopedAdjacency G = 1 + G.adjMatrix ℕ := by
  classical
  ext i j
  by_cases h : i = j
  · subst j
    simp [loopedAdjacency, Matrix.add_apply]
  · simp [loopedAdjacency, Matrix.add_apply, h,
      SimpleGraph.adjMatrix_apply]

noncomputable def cycleWeight {n : ℕ} (G : SimpleGraph (Fin n))
    (π : Equiv.Perm (Fin n)) : ℕ :=
  ∏ v, loopedAdjacency G v (π v)

noncomputable def orderWeight {n : ℕ} (G : SimpleGraph (Fin n))
    (σ : Equiv.Perm (Fin n)) : ℕ := by
  classical
  exact ∏ i : Fin (n - 1),
    if G.Adj (σ (leftPosition i)) (σ (rightPosition i)) then 1 else 0

theorem cycleWeight_eq_indicator {n : ℕ} (G : SimpleGraph (Fin n))
    (π : Equiv.Perm (Fin n)) :
    cycleWeight G π = if IsLegalPermutation G π then 1 else 0 := by
  classical
  by_cases h : IsLegalPermutation G π
  · rw [ite_eq_left h]
    unfold cycleWeight
    apply Finset.prod_eq_one
    intro v _
    exact ite_eq_left (h v)
  · rw [ite_eq_right h]
    have hn : ¬ ∀ v : Fin n, v = π v ∨ G.Adj v (π v) := h
    obtain ⟨v, hv⟩ := not_forall.mp hn
    unfold cycleWeight
    exact Finset.prod_eq_zero (Finset.mem_univ v) (ite_eq_right hv)

theorem orderWeight_eq_indicator {n : ℕ} (G : SimpleGraph (Fin n))
    (σ : Equiv.Perm (Fin n)) :
    orderWeight G σ = if IsHamiltonOrdering G σ then 1 else 0 := by
  classical
  by_cases h : IsHamiltonOrdering G σ
  · rw [ite_eq_left h]
    unfold orderWeight
    apply Finset.prod_eq_one
    intro i _
    exact ite_eq_left (h i)
  · rw [ite_eq_right h]
    have hn : ¬ ∀ i : Fin (n - 1),
        G.Adj (σ (leftPosition i)) (σ (rightPosition i)) := h
    obtain ⟨i, hi⟩ := not_forall.mp hn
    unfold orderWeight
    exact Finset.prod_eq_zero (Finset.mem_univ i) (ite_eq_right hi)

theorem sum_cycleWeight_eq_legalCount {n : ℕ} (G : SimpleGraph (Fin n)) :
    (∑ π : Equiv.Perm (Fin n), cycleWeight G π) = legalCount G := by
  classical
  simp [cycleWeight_eq_indicator, legalCount, legalPermutations]

theorem sum_orderWeight_eq_hamiltonCount {n : ℕ} (G : SimpleGraph (Fin n)) :
    (∑ σ : Equiv.Perm (Fin n), orderWeight G σ) = hamiltonCount G := by
  classical
  simp [orderWeight_eq_indicator, hamiltonCount, hamiltonOrderings]

/-- Mathlib writes permanent products as `M (π i) i`; symmetry converts this
to the conventional row-indexed product, with no change of target. -/
theorem permanent_eq_legalCount {n : ℕ} (G : SimpleGraph (Fin n)) :
    (loopedAdjacency G).permanent = legalCount G := by
  classical
  rw [← sum_cycleWeight_eq_legalCount]
  unfold Matrix.permanent cycleWeight
  apply Finset.sum_congr rfl
  intro π _
  apply Finset.prod_congr rfl
  intro v _
  exact loopedAdjacency_symmetric G (π v) v

/-- FIXED TARGET, UNPROVED: every size and every simple undirected graph. -/
def Conjecture : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∀ G : SimpleGraph (Fin n),
    hamiltonCount G ≤ (loopedAdjacency G).permanent

/-- The same obligation expressed entirely as cardinalities of finite sets. -/
def CountingConjecture : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∀ G : SimpleGraph (Fin n),
    hamiltonCount G ≤ legalCount G

/-- The equivalent order-weight/cycle-weight formulation for exactly these 0/1 weights. -/
def WeightConjecture : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∀ G : SimpleGraph (Fin n),
    (∑ σ : Equiv.Perm (Fin n), orderWeight G σ) ≤
      ∑ π : Equiv.Perm (Fin n), cycleWeight G π

theorem conjecture_iff_counting : Conjecture ↔ CountingConjecture := by
  simp only [Conjecture, CountingConjecture, permanent_eq_legalCount]

theorem conjecture_iff_weights : Conjecture ↔ WeightConjecture := by
  simp only [Conjecture, WeightConjecture, permanent_eq_legalCount,
    sum_cycleWeight_eq_legalCount, sum_orderWeight_eq_hamiltonCount]

theorem hamiltonCount_one (G : SimpleGraph (Fin 1)) : hamiltonCount G = 1 := by
  classical
  unfold hamiltonCount hamiltonOrderings
  rw [Finset.filter_true_of_mem (fun σ _ i => Fin.elim0 i)]
  exact Fintype.card_unique

theorem permanent_one_vertex (G : SimpleGraph (Fin 1)) :
    (loopedAdjacency G).permanent = 1 := by
  classical
  rw [Matrix.permanent_eq_elem_of_subsingleton (loopedAdjacency G) (0 : Fin 1)]
  exact loopedAdjacency_diagonal G 0

theorem target_one_vertex (G : SimpleGraph (Fin 1)) :
    hamiltonCount G ≤ (loopedAdjacency G).permanent := by
  rw [hamiltonCount_one, permanent_one_vertex]

end Narayanan01
