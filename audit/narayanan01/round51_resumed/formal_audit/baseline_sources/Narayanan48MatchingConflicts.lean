import Narayanan47MatchingExclusivity

/-!
# R48: structural matching conflicts and the six actual T/U/V signatures

The generic results use explicit root/edge conflicts, an actual matching,
and roots outside its endpoint union. The concrete six-type certificates
are proved from the full deletion-pair table and injective core labels.
In particular U6/V6 versus T8 uses BORROWED 9-10 versus 7-9; a retained-
pair-only argument would not suffice. Receiving signatures have a common
actual root and their OWN matching hypothesis.

This formalizes only necessary matching signatures. It does not formalize
graph adjacency, induced supports, selectors, I-edge legality, all-pool
avoidance, K/W, row restoration, missing slots, capacity or common flow.
The arbitrary-n permanent inequality is not asserted here.
-/

namespace Narayanan48MatchingConflicts

abbrev Edge (V : Type*) := Finset V

variable {I : Type*} {V : Type*} [DecidableEq V]

def EdgeConflict (e f : Edge V) : Prop :=
  e ≠ f ∧ ∃ x : V, x ∈ e ∧ x ∈ f

def RowConflict (root : I → V) (D : I → Finset (Edge V))
    (i j : I) : Prop :=
  root j ∈ (D i).biUnion id ∨
  root i ∈ (D j).biUnion id ∨
  ∃ e ∈ D i, ∃ f ∈ D j, EdgeConflict e f

def GenericActive (root : I → V) (D : I → Finset (Edge V))
    (M : Finset (Edge V)) (Q : Finset V) (i : I) : Prop :=
  root i ∈ Q ∧ D i ⊆ M

def GenericRepair (root : I → V) (C : I → Edge V)
    (N : Finset (Edge V)) (v : V) (i : I) : Prop :=
  v = root i ∧ C i ∈ N

/-- Explicit root/edge obstructions imply uniqueness in one actual old
matching. The type index and vertex universe may both be arbitrary. -/
theorem generic_active_type_unique
    (root : I → V) (D : I → Finset (Edge V))
    (hconflict : ∀ i j, i ≠ j → RowConflict root D i j)
    (M : Finset (Edge V))
    (hM : (M : Set (Edge V)).Pairwise Disjoint)
    (Q : Finset V) (hQM : Disjoint Q (M.biUnion id))
    {i j : I}
    (hi : GenericActive root D M Q i)
    (hj : GenericActive root D M Q j) : i = j := by
  by_contra hne
  rcases hconflict i j hne with h | h | ⟨e, he, f, hf, hef, hx⟩
  · obtain ⟨e, he, hroot⟩ := Finset.mem_biUnion.mp h
    have hm : root j ∈ M.biUnion id :=
      Finset.mem_biUnion.mpr ⟨e, hi.2 he, hroot⟩
    exact Finset.disjoint_left.mp hQM hj.1 hm
  · obtain ⟨f, hf, hroot⟩ := Finset.mem_biUnion.mp h
    have hm : root i ∈ M.biUnion id :=
      Finset.mem_biUnion.mpr ⟨f, hj.2 hf, hroot⟩
    exact Finset.disjoint_left.mp hQM hi.1 hm
  · obtain ⟨x, hxe, hxf⟩ := hx
    exact hef (Narayanan47MatchingExclusivity.matching_edges_equal_of_shared
      M hM (hi.2 he) (hj.2 hf) hxe hxf)

/-- A same-root retained-edge obstruction implies uniqueness in the
receiving column's own actual matching. -/
theorem generic_repair_type_unique
    (root : I → V) (C : I → Edge V)
    (hconflict : ∀ i j, i ≠ j → root i = root j →
      EdgeConflict (C i) (C j))
    (N : Finset (Edge V))
    (hN : (N : Set (Edge V)).Pairwise Disjoint)
    (v : V) {i j : I}
    (hi : GenericRepair root C N v i)
    (hj : GenericRepair root C N v j) : i = j := by
  by_contra hne
  have hroot : root i = root j := hi.1.symm.trans hj.1
  obtain ⟨hedge, x, hxi, hxj⟩ := hconflict i j hne hroot
  exact hedge (Narayanan47MatchingExclusivity.matching_edges_equal_of_shared
    N hN hi.2 hj.2 hxi hxj)

inductive Kind where
  | U6 | U10 | V6 | V9 | T8 | T9
  deriving DecidableEq

def rootLabel : Kind → Fin 11
  | .U6 | .V6 => 6
  | .U10 => 10
  | .V9 | .T9 => 9
  | .T8 => 8

def rootVertex (c : Fin 11 → V) (k : Kind) : V := c (rootLabel k)

def borrowedPair (c : Fin 11 → V) : Kind → Edge V
  | .U6 | .V6 => {c 9, c 10}
  | .U10 => {c 5, c 6}
  | .V9 => {c 5, c 7}
  | .T8 => {c 7, c 9}
  | .T9 => {c 7, c 8}

def retainedPair (c : Fin 11 → V) : Kind → Edge V
  | .U6 => {c 4, c 5}
  | .U10 => {c 4, c 9}
  | .V6 => {c 5, c 7}
  | .V9 => {c 6, c 10}
  | .T8 | .T9 => {c 0, c 10}

def deletionMatching (c : Fin 11 → V) (k : Kind) : Finset (Edge V) :=
  {borrowedPair c k, retainedPair c k}

def Active (c : Fin 11 → V) (M : Finset (Edge V))
    (Q : Finset V) (k : Kind) : Prop :=
  GenericActive (rootVertex c) (deletionMatching c) M Q k

def Repair (c : Fin 11 → V) (N : Finset (Edge V))
    (v : V) (k : Kind) : Prop :=
  GenericRepair (rootVertex c) (retainedPair c) N v k

omit [DecidableEq V] in
private theorem edgeConflict_symm {e f : Edge V} (h : EdgeConflict e f) :
    EdgeConflict f e := by
  obtain ⟨hne, x, hxe, hxf⟩ := h
  exact ⟨Ne.symm hne, x, hxf, hxe⟩

private theorem image_edgeConflict
    (c : Fin 11 → V) (hc : Function.Injective c)
    {e f : Finset (Fin 11)} (h : EdgeConflict e f) :
    EdgeConflict (e.image c) (f.image c) := by
  obtain ⟨hne, x, hxe, hxf⟩ := h
  refine ⟨fun heq => hne (Finset.image_injective hc heq), c x, ?_, ?_⟩
  · exact Finset.mem_image.mpr ⟨x, hxe, rfl⟩
  · exact Finset.mem_image.mpr ⟨x, hxf, rfl⟩

private theorem pair_conflict
    (c : Fin 11 → V) (hc : Function.Injective c)
    (a b d e x : Fin 11)
    (hne : ({a, b} : Finset (Fin 11)) ≠ {d, e})
    (hxe : x ∈ ({a, b} : Finset (Fin 11)))
    (hxf : x ∈ ({d, e} : Finset (Fin 11))) :
    EdgeConflict ({c a, c b} : Edge V) {c d, c e} := by
  simpa only [Finset.image_insert, Finset.image_singleton] using
    image_edgeConflict c hc (e := {a, b}) (f := {d, e}) ⟨hne, x, hxe, hxf⟩

/-- The FULL concrete deletion-pair table supplies every root or shared-
endpoint obstruction; callers do not assume six-type incompatibility. -/
theorem six_row_conflict
    (c : Fin 11 → V) (hc : Function.Injective c)
    {i j : Kind} (hne : i ≠ j) :
    RowConflict (rootVertex c) (deletionMatching c) i j := by
  have hA := pair_conflict c hc 4 5 5 7 5 (by decide) (by decide) (by decide)
  have hB := pair_conflict c hc 9 10 7 9 9 (by decide) (by decide) (by decide)
  have hC := pair_conflict c hc 6 10 0 10 10 (by decide) (by decide) (by decide)
  have hA' := edgeConflict_symm hA
  have hB' := edgeConflict_symm hB
  have hC' := edgeConflict_symm hC
  cases i <;> cases j <;>
    simp_all [RowConflict, rootVertex, rootLabel, deletionMatching,
      borrowedPair, retainedPair]

/-- Equal actual roots force one of the two concrete retained-edge
conflicts at 6 or 9, using injectivity of the core labels. -/
theorem six_repair_conflict
    (c : Fin 11 → V) (hc : Function.Injective c)
    {i j : Kind} (hne : i ≠ j)
    (hroot : rootVertex c i = rootVertex c j) :
    EdgeConflict (retainedPair c i) (retainedPair c j) := by
  have hlabels : rootLabel i = rootLabel j := hc hroot
  have hA := pair_conflict c hc 4 5 5 7 5 (by decide) (by decide) (by decide)
  have hC := pair_conflict c hc 6 10 0 10 10 (by decide) (by decide) (by decide)
  have hA' := edgeConflict_symm hA
  have hC' := edgeConflict_symm hC
  cases i <;> cases j <;> simp_all [rootLabel, retainedPair]

/-- Six-type active uniqueness from the actual FULL deletion matching,
with no extra incompatibility assumption on the caller. -/
theorem six_active_type_unique
    (c : Fin 11 → V) (hc : Function.Injective c)
    (M : Finset (Edge V))
    (hM : (M : Set (Edge V)).Pairwise Disjoint)
    (Q : Finset V) (hQM : Disjoint Q (M.biUnion id))
    {i j : Kind} (hi : Active c M Q i) (hj : Active c M Q j) : i = j := by
  exact generic_active_type_unique (rootVertex c) (deletionMatching c)
    (fun _ _ hne => six_row_conflict c hc hne) M hM Q hQM hi hj

/-- A fixed physical root and its OWN actual matching admit at most one
selected receiving type. `Repair` is a necessary signature only. -/
theorem six_repair_type_unique
    (c : Fin 11 → V) (hc : Function.Injective c)
    (N : Finset (Edge V))
    (hN : (N : Set (Edge V)).Pairwise Disjoint)
    (v : V) {i j : Kind}
    (hi : Repair c N v i) (hj : Repair c N v j) : i = j := by
  exact generic_repair_type_unique (rootVertex c) (retainedPair c)
    (fun _ _ hne hroot => six_repair_conflict c hc hne hroot) N hN v hi hj

end Narayanan48MatchingConflicts
