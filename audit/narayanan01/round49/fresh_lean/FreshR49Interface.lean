import Narayanan49MissingSlotUnion

/-!
Independent interface wrapper written from the approved public specification,
before reading the new implementation. It checks both definitions by rfl and
states all four required public interfaces with their full hypotheses.
-/

open scoped BigOperators

namespace FreshR49Interface

example {n : ℕ} [NeZero n] (z : ZMod n) :
    Narayanan49MissingSlotUnion.zeroWitnessDirections z =
      ({z + 1, z - 2} : Finset (ZMod n)) ×ˢ (Finset.univ : Finset (Fin 2)) := by
  rfl

example {B C S : Type*} [DecidableEq B] [DecidableEq C] [DecidableEq S]
    (blocks : C → Finset B) (witnesses : B → Finset S) (c : C) :
    Narayanan49MissingSlotUnion.clusterSlots blocks witnesses c =
      (blocks c).biUnion witnesses := by
  rfl

theorem required_zero_witness_subset {n : ℕ} [NeZero n]
    (epsilon : ZMod n → Bool) (z : ZMod n) (hzero : epsilon z = false) :
    Narayanan49MissingSlotUnion.zeroWitnessDirections z ⊆
      Narayanan44RootWord.unavailableDirections epsilon := by
  exact Narayanan49MissingSlotUnion.zero_witness_subset
    (n := n) (epsilon := epsilon) (z := z) hzero

theorem required_zero_witness_card {n : ℕ} [NeZero n]
    (z : ZMod n) (hn : 4 ≤ n) :
    (Narayanan49MissingSlotUnion.zeroWitnessDirections z).card = 4 := by
  exact Narayanan49MissingSlotUnion.zero_witness_card (n := n) (z := z) hn

theorem required_two_blocks_shared_zero_budget {n : ℕ} [NeZero n]
    (epsilon : ZMod n → Bool) (z : ZMod n)
    (claims : Finset (ZMod n × Fin 2)) (delta : (ZMod n × Fin 2) → ℝ) (w : ℝ)
    (hn : 4 ≤ n) (hzero : epsilon z = false) (hw : 0 ≤ w)
    (hincident : ∀ alpha ∈ claims, alpha.1 = z - 1 ∨ alpha.1 = z)
    (hdelta : ∀ alpha ∈ claims, 0 ≤ delta alpha ∧ delta alpha ≤ w) :
    claims.card ≤ 4 ∧
    0 ≤ ∑ alpha ∈ claims, delta alpha ∧
    (∑ alpha ∈ claims, delta alpha) ≤
      ((Narayanan49MissingSlotUnion.zeroWitnessDirections z).card : ℝ) * w ∧
    ((Narayanan49MissingSlotUnion.zeroWitnessDirections z).card : ℝ) * w ≤
      ((Narayanan44RootWord.unavailableDirections epsilon).card : ℝ) * w := by
  exact Narayanan49MissingSlotUnion.two_blocks_shared_zero_budget
    (n := n) (epsilon := epsilon) (z := z) (claims := claims)
    (delta := delta) (w := w) hn hzero hw hincident hdelta

theorem required_cluster_union_budget
    {B C S : Type*} [DecidableEq B] [DecidableEq C] [DecidableEq S]
    (clusters : Finset C) (blocks : C → Finset B) (witnesses : B → Finset S)
    (missing : Finset S) (mass cap : B → ℝ) (w : ℝ)
    (hw : 0 ≤ w)
    (hblocks : ∀ c ∈ clusters, ∀ d ∈ clusters, c ≠ d →
      Disjoint (blocks c) (blocks d))
    (hslots : ∀ c ∈ clusters, ∀ d ∈ clusters, c ≠ d →
      Disjoint (Narayanan49MissingSlotUnion.clusterSlots blocks witnesses c)
        (Narayanan49MissingSlotUnion.clusterSlots blocks witnesses d))
    (hsubset : ∀ c ∈ clusters, ∀ b ∈ blocks c, witnesses b ⊆ missing)
    (hcap : ∀ b ∈ clusters.biUnion blocks, 0 ≤ cap b)
    (hmass : ∀ b ∈ clusters.biUnion blocks, 0 ≤ mass b ∧ mass b ≤ cap b * w)
    (hlocal : ∀ c ∈ clusters, (∑ b ∈ blocks c, cap b) ≤
      ((Narayanan49MissingSlotUnion.clusterSlots blocks witnesses c).card : ℝ)) :
    0 ≤ ∑ b ∈ clusters.biUnion blocks, mass b ∧
    (∑ b ∈ clusters.biUnion blocks, mass b) ≤
      ((clusters.biUnion (Narayanan49MissingSlotUnion.clusterSlots blocks witnesses)).card : ℝ) * w ∧
    ((clusters.biUnion (Narayanan49MissingSlotUnion.clusterSlots blocks witnesses)).card : ℝ) * w ≤
      (missing.card : ℝ) * w := by
  exact Narayanan49MissingSlotUnion.cluster_union_budget
    (clusters := clusters) (blocks := blocks) (witnesses := witnesses)
    (missing := missing) (mass := mass) (cap := cap) (w := w)
    hw hblocks hslots hsubset hcap hmass hlocal

end FreshR49Interface

#print Narayanan49MissingSlotUnion.zeroWitnessDirections
#print Narayanan49MissingSlotUnion.clusterSlots
#check @Narayanan49MissingSlotUnion.zero_witness_subset
#check @Narayanan49MissingSlotUnion.zero_witness_card
#check @Narayanan49MissingSlotUnion.two_blocks_shared_zero_budget
#check @Narayanan49MissingSlotUnion.cluster_union_budget
#print axioms Narayanan49MissingSlotUnion.zero_witness_subset
#print axioms Narayanan49MissingSlotUnion.zero_witness_card
#print axioms Narayanan49MissingSlotUnion.two_blocks_shared_zero_budget
#print axioms Narayanan49MissingSlotUnion.cluster_union_budget
#print axioms FreshR49Interface.required_zero_witness_subset
#print axioms FreshR49Interface.required_zero_witness_card
#print axioms FreshR49Interface.required_two_blocks_shared_zero_budget
#print axioms FreshR49Interface.required_cluster_union_budget
