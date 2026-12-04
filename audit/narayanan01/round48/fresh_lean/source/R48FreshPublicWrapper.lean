import Narayanan48MatchingConflicts

/-!
Independent public-interface wrapper, written by the fresh verifier.
No implementation execution output or other reviewer evidence was read.
The following expected table is derived from the public allocation and
the actual consecutive deletion matching of T, U and V.
-/

namespace R48FreshPublicWrapper

open Narayanan48MatchingConflicts

universe u v
variable {I : Type u} {V : Type v} [DecidableEq V]

theorem edge_conflict_definition (e f : Edge V) :
    EdgeConflict e f ↔ e ≠ f ∧ ∃ x : V, x ∈ e ∧ x ∈ f := Iff.rfl

theorem row_conflict_definition
    (root : I → V) (D : I → Finset (Edge V)) (i j : I) :
    RowConflict root D i j ↔
      root j ∈ (D i).biUnion id ∨
      root i ∈ (D j).biUnion id ∨
      ∃ e ∈ D i, ∃ f ∈ D j, e ≠ f ∧ ∃ x : V, x ∈ e ∧ x ∈ f := Iff.rfl

theorem generic_active_definition
    (root : I → V) (D : I → Finset (Edge V))
    (M : Finset (Edge V)) (Q : Finset V) (i : I) :
    GenericActive root D M Q i ↔ root i ∈ Q ∧ D i ⊆ M := Iff.rfl

theorem generic_repair_definition
    (root : I → V) (C : I → Edge V)
    (N : Finset (Edge V)) (z : V) (i : I) :
    GenericRepair root C N z i ↔ z = root i ∧ C i ∈ N := Iff.rfl

def expectedRoot : Kind → Fin 11
  | .U6 => 6
  | .U10 => 10
  | .V6 => 6
  | .V9 => 9
  | .T8 => 8
  | .T9 => 9

def expectedBorrowed (c : Fin 11 → V) : Kind → Edge V
  | .U6 => {c 9, c 10}
  | .U10 => {c 5, c 6}
  | .V6 => {c 9, c 10}
  | .V9 => {c 5, c 7}
  | .T8 => {c 7, c 9}
  | .T9 => {c 7, c 8}

def expectedRetained (c : Fin 11 → V) : Kind → Edge V
  | .U6 => {c 4, c 5}
  | .U10 => {c 4, c 9}
  | .V6 => {c 5, c 7}
  | .V9 => {c 6, c 10}
  | .T8 => {c 0, c 10}
  | .T9 => {c 0, c 10}

def expectedFullDeletion (c : Fin 11 → V) : Kind → Finset (Edge V)
  | .U6 => {{c 9, c 10}, {c 4, c 5}}
  | .U10 => {{c 5, c 6}, {c 4, c 9}}
  | .V6 => {{c 9, c 10}, {c 5, c 7}}
  | .V9 => {{c 5, c 7}, {c 6, c 10}}
  | .T8 => {{c 7, c 9}, {c 0, c 10}}
  | .T9 => {{c 7, c 8}, {c 0, c 10}}

theorem actual_root_table (c : Fin 11 → V) (k : Kind) :
    rootVertex c k = c (expectedRoot k) := by cases k <;> rfl

theorem actual_borrowed_table (c : Fin 11 → V) (k : Kind) :
    borrowedPair c k = expectedBorrowed c k := by cases k <;> rfl

theorem actual_retained_table (c : Fin 11 → V) (k : Kind) :
    retainedPair c k = expectedRetained c k := by cases k <;> rfl

theorem full_deletion_table (c : Fin 11 → V) (k : Kind) :
    deletionMatching c k = expectedFullDeletion c k := by cases k <;> rfl

theorem active_requires_both_edges
    (c : Fin 11 → V) (M : Finset (Edge V)) (Q : Finset V) (k : Kind) :
    Active c M Q k ↔
      c (expectedRoot k) ∈ Q ∧ expectedFullDeletion c k ⊆ M := by
  cases k <;> rfl

theorem repair_uses_its_actual_root_and_matching
    (c : Fin 11 → V) (N : Finset (Edge V)) (z : V) (k : Kind) :
    Repair c N z k ↔ z = c (expectedRoot k) ∧ expectedRetained c k ∈ N := by
  cases k <;> rfl

-- No Fintype I, Fintype V or DecidableEq I hypothesis is available here.
theorem exact_generic_active_signature
    (root : I → V) (D : I → Finset (Edge V))
    (hconflict : ∀ i j, i ≠ j → RowConflict root D i j)
    (M : Finset (Edge V))
    (hM : (M : Set (Edge V)).Pairwise Disjoint)
    (Q : Finset V) (hQM : Disjoint Q (M.biUnion id))
    {i j : I}
    (hi : GenericActive root D M Q i)
    (hj : GenericActive root D M Q j) : i = j :=
  generic_active_type_unique root D hconflict M hM Q hQM hi hj

theorem exact_generic_repair_signature
    (root : I → V) (C : I → Edge V)
    (hconflict : ∀ i j, i ≠ j → root i = root j → EdgeConflict (C i) (C j))
    (N : Finset (Edge V))
    (hN : (N : Set (Edge V)).Pairwise Disjoint)
    (z : V) {i j : I}
    (hi : GenericRepair root C N z i)
    (hj : GenericRepair root C N z j) : i = j :=
  generic_repair_type_unique root C hconflict N hN z hi hj

-- The concrete certificates have no caller-provided conflict assumption.
theorem exact_six_row_certificate
    (c : Fin 11 → V) (hc : Function.Injective c)
    {i j : Kind} (hne : i ≠ j) :
    RowConflict (rootVertex c) (deletionMatching c) i j :=
  six_row_conflict c hc hne

theorem exact_six_repair_certificate
    (c : Fin 11 → V) (hc : Function.Injective c)
    {i j : Kind} (hne : i ≠ j)
    (hroot : rootVertex c i = rootVertex c j) :
    EdgeConflict (retainedPair c i) (retainedPair c j) :=
  six_repair_conflict c hc hne hroot

theorem exact_six_active_signature
    (c : Fin 11 → V) (hc : Function.Injective c)
    (M : Finset (Edge V))
    (hM : (M : Set (Edge V)).Pairwise Disjoint)
    (Q : Finset V) (hQM : Disjoint Q (M.biUnion id))
    {i j : Kind} (hi : Active c M Q i) (hj : Active c M Q j) : i = j :=
  six_active_type_unique c hc M hM Q hQM hi hj

theorem exact_six_repair_signature
    (c : Fin 11 → V) (hc : Function.Injective c)
    (N : Finset (Edge V))
    (hN : (N : Set (Edge V)).Pairwise Disjoint)
    (z : V) {i j : Kind}
    (hi : Repair c N z i) (hj : Repair c N z j) : i = j :=
  six_repair_type_unique c hc N hN z hi hj

-- M and N have separate matching premises and no equality or relation.
theorem two_actual_matchings_are_independent
    (c : Fin 11 → V) (hc : Function.Injective c)
    (M N : Finset (Edge V))
    (hM : (M : Set (Edge V)).Pairwise Disjoint)
    (hN : (N : Set (Edge V)).Pairwise Disjoint)
    (Q : Finset V) (hQM : Disjoint Q (M.biUnion id))
    (z : V) {i j k l : Kind}
    (hi : Active c M Q i) (hj : Active c M Q j)
    (hk : Repair c N z k) (hl : Repair c N z l) : i = j ∧ k = l :=
  ⟨six_active_type_unique c hc M hM Q hQM hi hj,
   six_repair_type_unique c hc N hN z hk hl⟩

end R48FreshPublicWrapper

#print Narayanan48MatchingConflicts.EdgeConflict
#print Narayanan48MatchingConflicts.RowConflict
#print Narayanan48MatchingConflicts.GenericActive
#print Narayanan48MatchingConflicts.GenericRepair
#print Narayanan48MatchingConflicts.Kind
#print Narayanan48MatchingConflicts.rootLabel
#print Narayanan48MatchingConflicts.rootVertex
#print Narayanan48MatchingConflicts.borrowedPair
#print Narayanan48MatchingConflicts.retainedPair
#print Narayanan48MatchingConflicts.deletionMatching
#print Narayanan48MatchingConflicts.Active
#print Narayanan48MatchingConflicts.Repair

#check @Narayanan48MatchingConflicts.generic_active_type_unique
#check @Narayanan48MatchingConflicts.generic_repair_type_unique
#check @Narayanan48MatchingConflicts.six_row_conflict
#check @Narayanan48MatchingConflicts.six_repair_conflict
#check @Narayanan48MatchingConflicts.six_active_type_unique
#check @Narayanan48MatchingConflicts.six_repair_type_unique

#print axioms Narayanan48MatchingConflicts.generic_active_type_unique
#print axioms Narayanan48MatchingConflicts.generic_repair_type_unique
#print axioms Narayanan48MatchingConflicts.six_row_conflict
#print axioms Narayanan48MatchingConflicts.six_repair_conflict
#print axioms Narayanan48MatchingConflicts.six_active_type_unique
#print axioms Narayanan48MatchingConflicts.six_repair_type_unique
