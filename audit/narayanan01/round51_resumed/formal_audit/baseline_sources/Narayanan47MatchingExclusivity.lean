import Mathlib.Data.Finset.Pairwise
import Mathlib.Data.Finset.Union
import Mathlib.Tactic

/-!
# R47: actual matching signatures determine one active/receiving C5 type

The vertex type is arbitrary. The eleven core labels are embedded injectively.
Matchings are finite families of pairwise vertex-disjoint finite edge sets.
No private support label, graph-wide flow conclusion, or column-capacity
assumption is introduced. `Active` includes the root on the old odd support
and both actual matching pairs. `Repair` is only a NECESSARY signature for a
selected receiving column, and its matching has its own disjointness premise.

The theorem does not formalize the induced-cycle classification, the I
operation, selector, degree/K/W formulas, or the common-flow theorem.
-/

namespace Narayanan47MatchingExclusivity

abbrev Edge (V : Type*) := Finset V

inductive Kind where
  | T9 | T10 | U9 | U10
  deriving DecidableEq

def rootLabel : Kind → Fin 11
  | .T9 | .U9 => 9
  | .T10 | .U10 => 10

def mateLabel : Kind → Fin 11
  | .T9 | .U9 => 10
  | .T10 | .U10 => 9

def sideLabel : Kind → Fin 11
  | .T9 => 0
  | .T10 => 7
  | .U9 => 6
  | .U10 => 4

variable {V : Type*} [DecidableEq V]

def rootVertex (c : Fin 11 → V) (k : Kind) : V := c (rootLabel k)

def retainedPair (c : Fin 11 → V) (k : Kind) : Edge V :=
  {c (sideLabel k), c (mateLabel k)}

def borrowedPair (c : Fin 11 → V) : Kind → Edge V
  | .T9 => {c 7, c 8}
  | .T10 => {c 0, c 8}
  | .U9 => {c 4, c 5}
  | .U10 => {c 5, c 6}

def Active (c : Fin 11 → V) (M : Finset (Edge V)) (Q : Finset V)
    (k : Kind) : Prop :=
  rootVertex c k ∈ Q ∧ retainedPair c k ∈ M ∧ borrowedPair c k ∈ M

def Repair (c : Fin 11 → V) (N : Finset (Edge V)) (v : V)
    (k : Kind) : Prop :=
  v = rootVertex c k ∧ retainedPair c k ∈ N

/-- Two edges in an actual vertex-disjoint matching cannot share a vertex
unless they are the same edge. -/
theorem matching_edges_equal_of_shared
    (M : Finset (Edge V)) (hM : (M : Set (Edge V)).Pairwise Disjoint)
    {e f : Edge V} (he : e ∈ M) (hf : f ∈ M)
    {x : V} (hxe : x ∈ e) (hxf : x ∈ f) : e = f := by
  by_contra hne
  exact Finset.disjoint_left.mp (hM he hf hne) hxe hxf

private theorem retainedPair_injective
    (c : Fin 11 → V) (hc : Function.Injective c) :
    Function.Injective (retainedPair c) := by
  intro k l h
  have hmem : c (sideLabel k) ∈ retainedPair c l := by
    rw [← h]
    simp [retainedPair]
  have hside : sideLabel k = sideLabel l ∨ sideLabel k = mateLabel l := by
    simp only [retainedPair, Finset.mem_insert, Finset.mem_singleton] at hmem
    exact hmem.elim (fun h => Or.inl (hc h)) (fun h => Or.inr (hc h))
  cases k <;> cases l <;> simp_all [sideLabel, mateLabel]

omit [DecidableEq V] in
private theorem mate_eq_of_root_eq
    (c : Fin 11 → V) (hc : Function.Injective c) {k l : Kind}
    (h : rootVertex c k = rootVertex c l) : mateLabel k = mateLabel l := by
  have hlabels : rootLabel k = rootLabel l := hc h
  cases k <;> cases l <;> simp_all [rootLabel, mateLabel]

private theorem other_root_mem_retained
    (c : Fin 11 → V) {k l : Kind}
    (h : rootVertex c k ≠ rootVertex c l) :
    rootVertex c l ∈ retainedPair c k := by
  cases k <;> cases l <;>
    simp_all [rootVertex, rootLabel, retainedPair, sideLabel, mateLabel]

/-- A single physical target root and its OWN actual matching admit at
most one selected receiving type. This is derived from shared endpoints,
not assumed as support-private capacity. -/
theorem repair_type_unique
    (c : Fin 11 → V) (hc : Function.Injective c)
    (N : Finset (Edge V)) (hN : (N : Set (Edge V)).Pairwise Disjoint)
    (v : V) {k l : Kind}
    (hk : Repair c N v k) (hl : Repair c N v l) : k = l := by
  have hroot : rootVertex c k = rootVertex c l := hk.1.symm.trans hl.1
  have hmate : mateLabel k = mateLabel l := mate_eq_of_root_eq c hc hroot
  have hkmem : c (mateLabel k) ∈ retainedPair c k := by simp [retainedPair]
  have hlmem : c (mateLabel k) ∈ retainedPair c l := by simp [retainedPair, hmate]
  have heq : retainedPair c k = retainedPair c l :=
    matching_edges_equal_of_shared N hN hk.2 hl.2 hkmem hlmem
  exact retainedPair_injective c hc heq

/-- One actual old matching and a vertex-disjoint old odd support admit
at most one of the four selected T/U root types. The borrowed pair is
included in `Active`; the retained-pair obstruction alone already suffices
for uniqueness once roots and matching endpoints are disjoint. -/
theorem active_type_unique
    (c : Fin 11 → V) (hc : Function.Injective c)
    (M : Finset (Edge V)) (hM : (M : Set (Edge V)).Pairwise Disjoint)
    (Q : Finset V) (hQM : Disjoint Q (M.biUnion id))
    {k l : Kind} (hk : Active c M Q k) (hl : Active c M Q l) : k = l := by
  have hroot : rootVertex c k = rootVertex c l := by
    by_contra hne
    have hmem : rootVertex c l ∈ M.biUnion id := by
      exact Finset.mem_biUnion.mpr
        ⟨retainedPair c k, hk.2.1, other_root_mem_retained c hne⟩
    exact Finset.disjoint_left.mp hQM hl.1 hmem
  exact repair_type_unique c hc M hM (rootVertex c k)
    ⟨rfl, hk.2.1⟩ ⟨hroot, hl.2.1⟩

end Narayanan47MatchingExclusivity
