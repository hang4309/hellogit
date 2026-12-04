import Narayanan44RootWord
import Mathlib.Tactic

/-!
# R49: one physical union of missing direction slots

The cyclic lemmas count actual ZMod starts and their two Fin 2 directions.
The cluster theorem uses unions of witness sets: witnesses may overlap
inside a cluster, while different cluster unions and block families must
be disjoint. Its local union-cardinality condition is an explicit sufficient
condition, not a statement that arbitrary graph traffic satisfies it.

This module does not formalize graph geometry, I-edge legality, selectors,
original K, complete W, row restoration, a common flow or the permanent
conjecture. Those obligations are not replaced by labelled capacity copies.
-/

namespace Narayanan49MissingSlotUnion

open scoped BigOperators

variable {n : ℕ}

/-- The two starts invalidated by one zero, with their actual two direction
slots. This is a finite set, with no support label or epsilon parameter. -/
noncomputable def zeroWitnessDirections [NeZero n] (z : ZMod n) : Finset (ZMod n × Fin 2) :=
  ({z + 1, z - 2} : Finset (ZMod n)) ×ˢ Finset.univ

/-- Both witness starts are unavailable whenever the stated actual word
position is zero. No lower bound on the circle length is needed here. -/
theorem zero_witness_subset [NeZero n] (epsilon : ZMod n → Bool) (z : ZMod n)
    (hzero : epsilon z = false) :
    zeroWitnessDirections z ⊆ Narayanan44RootWord.unavailableDirections epsilon := by
  classical
  intro alpha halpha
  have hstart : alpha.1 = z + 1 ∨ alpha.1 = z - 2 := by
    simpa only [zeroWitnessDirections, Finset.mem_product, Finset.mem_insert,
      Finset.mem_singleton, Finset.mem_univ, and_true] using halpha
  apply Finset.mem_product.mpr
  refine ⟨?_, Finset.mem_univ _⟩
  rcases hstart with h | h
  · rw [h]
    exact Narayanan44RootWord.shift_mem_unavailable epsilon z hzero
  · rw [h]
    exact Narayanan44RootWord.back_two_mem_unavailable epsilon z hzero

/-- The cardinality four follows from actual modular arithmetic in R44,
not from a caller-supplied distinct-start assumption. -/
theorem zero_witness_card [NeZero n] (hn : 4 ≤ n) (z : ZMod n) :
    (zeroWitnessDirections z).card = 4 := by
  classical
  have hne := Narayanan44RootWord.two_invalid_starts_distinct hn z
  simp [zeroWitnessDirections, Finset.card_product, hne]

/-- At most the two directions of the two blocks incident to one actual
zero are charged, jointly against one four-slot witness set. -/
theorem two_blocks_shared_zero_budget [NeZero n]
    (hn : 4 ≤ n) (epsilon : ZMod n → Bool) (z : ZMod n)
    (claims : Finset (ZMod n × Fin 2))
    (delta : (ZMod n × Fin 2) → ℝ) (w : ℝ)
    (hzero : epsilon z = false) (hw : 0 ≤ w)
    (hstarts : ∀ alpha ∈ claims, alpha.1 = z - 1 ∨ alpha.1 = z)
    (hdelta : ∀ alpha ∈ claims, 0 ≤ delta alpha ∧ delta alpha ≤ w) :
    claims.card ≤ 4 ∧
    0 ≤ ∑ alpha ∈ claims, delta alpha ∧
    (∑ alpha ∈ claims, delta alpha) ≤ ((zeroWitnessDirections z).card : ℝ) * w ∧
    ((zeroWitnessDirections z).card : ℝ) * w ≤
      ((Narayanan44RootWord.unavailableDirections epsilon).card : ℝ) * w := by
  classical
  have hsubset : claims ⊆
      ({z - 1, z} : Finset (ZMod n)) ×ˢ (Finset.univ : Finset (Fin 2)) := by
    intro alpha halpha
    apply Finset.mem_product.mpr
    refine ⟨?_, Finset.mem_univ _⟩
    simpa only [Finset.mem_insert, Finset.mem_singleton] using hstarts alpha halpha
  have hcard : claims.card ≤ 4 := by
    have hc := Finset.card_le_card hsubset
    simp only [Finset.card_product, Finset.card_univ, Fintype.card_fin] at hc
    rcases Finset.card_pair_eq_one_or_two (a := z - 1) (b := z) with h | h <;> omega
  have hnonnegative : 0 ≤ ∑ alpha ∈ claims, delta alpha :=
    Finset.sum_nonneg fun alpha halpha => (hdelta alpha halpha).1
  have hsum : (∑ alpha ∈ claims, delta alpha) ≤ ((zeroWitnessDirections z).card : ℝ) * w := by
    calc
      (∑ alpha ∈ claims, delta alpha) ≤ ∑ _alpha ∈ claims, w :=
        Finset.sum_le_sum fun alpha halpha => (hdelta alpha halpha).2
      _ = (claims.card : ℝ) * w := by simp
      _ ≤ (4 : ℝ) * w :=
        mul_le_mul_of_nonneg_right (by exact_mod_cast hcard) hw
      _ = ((zeroWitnessDirections z).card : ℝ) * w := by
        rw [zero_witness_card hn z]
        norm_num
  have hreserve : ((zeroWitnessDirections z).card : ℝ) * w ≤
      ((Narayanan44RootWord.unavailableDirections epsilon).card : ℝ) * w := by
    apply mul_le_mul_of_nonneg_right _ hw
    exact_mod_cast Finset.card_le_card (zero_witness_subset epsilon z hzero)
  exact ⟨hcard, hnonnegative, hsum, hreserve⟩

/-- Physical witness slots of one cluster, with overlap counted only once. -/
def clusterSlots {B C S : Type*} [DecidableEq B] [DecidableEq C] [DecidableEq S]
    (blocks : C → Finset B) (witnesses : B → Finset S) (c : C) : Finset S :=
  (blocks c).biUnion witnesses

/-- Summation across an actual block partition and disjoint CLUSTER slot
unions. Individual witnesses inside one cluster may overlap arbitrarily. -/
theorem cluster_union_budget
    {B C S : Type*} [DecidableEq B] [DecidableEq C] [DecidableEq S]
    (clusters : Finset C) (blocks : C → Finset B) (witnesses : B → Finset S)
    (missing : Finset S) (mass cap : B → ℝ) (w : ℝ)
    (hw : 0 ≤ w)
    (hblocks : ∀ c ∈ clusters, ∀ d ∈ clusters, c ≠ d → Disjoint (blocks c) (blocks d))
    (hslots : ∀ c ∈ clusters, ∀ d ∈ clusters, c ≠ d →
      Disjoint (clusterSlots blocks witnesses c) (clusterSlots blocks witnesses d))
    (hwitnesses : ∀ c ∈ clusters, ∀ b ∈ blocks c, witnesses b ⊆ missing)
    (_hcap : ∀ b ∈ clusters.biUnion blocks, 0 ≤ cap b)
    (hmass : ∀ b ∈ clusters.biUnion blocks, 0 ≤ mass b ∧ mass b ≤ cap b * w)
    (hlocal : ∀ c ∈ clusters,
      (∑ b ∈ blocks c, cap b) ≤ ((clusterSlots blocks witnesses c).card : ℝ)) :
    0 ≤ ∑ b ∈ clusters.biUnion blocks, mass b ∧
    (∑ b ∈ clusters.biUnion blocks, mass b) ≤
      ((clusters.biUnion (clusterSlots blocks witnesses)).card : ℝ) * w ∧
    ((clusters.biUnion (clusterSlots blocks witnesses)).card : ℝ) * w ≤
      (missing.card : ℝ) * w := by
  have hblocks' : (clusters : Set C).PairwiseDisjoint blocks := by
    intro c hc d hd hne
    exact hblocks c hc d hd hne
  have hslots' : (clusters : Set C).PairwiseDisjoint (clusterSlots blocks witnesses) := by
    intro c hc d hd hne
    exact hslots c hc d hd hne
  have hnonnegative : 0 ≤ ∑ b ∈ clusters.biUnion blocks, mass b :=
    Finset.sum_nonneg fun b hb => (hmass b hb).1
  have hcluster : ∀ c ∈ clusters,
      (∑ b ∈ blocks c, mass b) ≤ ((clusterSlots blocks witnesses c).card : ℝ) * w := by
    intro c hc
    calc
      (∑ b ∈ blocks c, mass b) ≤ ∑ b ∈ blocks c, cap b * w := by
        apply Finset.sum_le_sum
        intro b hb
        exact (hmass b (Finset.mem_biUnion.mpr ⟨c, hc, hb⟩)).2
      _ = (∑ b ∈ blocks c, cap b) * w := (Finset.sum_mul _ _ _).symm
      _ ≤ ((clusterSlots blocks witnesses c).card : ℝ) * w :=
        mul_le_mul_of_nonneg_right (hlocal c hc) hw
  have htotal : (∑ b ∈ clusters.biUnion blocks, mass b) ≤
      ((clusters.biUnion (clusterSlots blocks witnesses)).card : ℝ) * w := by
    calc
      (∑ b ∈ clusters.biUnion blocks, mass b) = ∑ c ∈ clusters, ∑ b ∈ blocks c, mass b :=
        Finset.sum_biUnion hblocks'
      _ ≤ ∑ c ∈ clusters, ((clusterSlots blocks witnesses c).card : ℝ) * w :=
        Finset.sum_le_sum fun c hc => hcluster c hc
      _ = (∑ c ∈ clusters, ((clusterSlots blocks witnesses c).card : ℝ)) * w :=
        (Finset.sum_mul _ _ _).symm
      _ = ((clusters.biUnion (clusterSlots blocks witnesses)).card : ℝ) * w := by
        simp only [Finset.card_biUnion hslots', Nat.cast_sum]
  have hsubset : clusters.biUnion (clusterSlots blocks witnesses) ⊆ missing := by
    intro slot hslot
    obtain ⟨c, hc, hslot⟩ := Finset.mem_biUnion.mp hslot
    obtain ⟨b, hb, hslot⟩ := Finset.mem_biUnion.mp hslot
    exact hwitnesses c hc b hb hslot
  have hreserve : ((clusters.biUnion (clusterSlots blocks witnesses)).card : ℝ) * w ≤
      (missing.card : ℝ) * w := by
    apply mul_le_mul_of_nonneg_right _ hw
    exact_mod_cast Finset.card_le_card hsubset
  exact ⟨hnonnegative, htotal, hreserve⟩

end Narayanan49MissingSlotUnion
