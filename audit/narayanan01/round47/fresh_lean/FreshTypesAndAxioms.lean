import Narayanan47MatchingExclusivity

open Narayanan47MatchingExclusivity

universe u

namespace FreshIndependentR47Check

-- Spell out the public root / retained / borrowed table independently.
def publicRoot (c : Fin 11 → V) : Kind → V
  | .T9 => c 9
  | .T10 => c 10
  | .U9 => c 9
  | .U10 => c 10

def publicRetain [DecidableEq V] (c : Fin 11 → V) : Kind → Finset V
  | .T9 => {c 0, c 10}
  | .T10 => {c 7, c 9}
  | .U9 => {c 6, c 10}
  | .U10 => {c 4, c 9}

def publicBorrow [DecidableEq V] (c : Fin 11 → V) : Kind → Finset V
  | .T9 => {c 7, c 8}
  | .T10 => {c 0, c 8}
  | .U9 => {c 4, c 5}
  | .U10 => {c 5, c 6}

def publicActive [DecidableEq V] (c : Fin 11 → V)
    (M : Finset (Finset V)) (Q : Finset V) (k : Kind) : Prop :=
  publicRoot c k ∈ Q ∧ publicRetain c k ∈ M ∧ publicBorrow c k ∈ M

def publicRepair [DecidableEq V] (c : Fin 11 → V)
    (N : Finset (Finset V)) (v : V) (k : Kind) : Prop :=
  v = publicRoot c k ∧ publicRetain c k ∈ N

theorem active_predicate_matches_public_table
    {V : Type u} [DecidableEq V] (c : Fin 11 → V)
    (M : Finset (Finset V)) (Q : Finset V) (k : Kind) :
    Active c M Q k ↔ publicActive c M Q k := by
  cases k <;> rfl

theorem repair_predicate_matches_public_table
    {V : Type u} [DecidableEq V] (c : Fin 11 → V)
    (N : Finset (Finset V)) (v : V) (k : Kind) :
    Repair c N v k ↔ publicRepair c N v k := by
  cases k <;> rfl

theorem uniqueActive_under_exact_public_assumptions
    {V : Type u} [DecidableEq V]
    (c : Fin 11 → V) (hc : Function.Injective c)
    (M : Finset (Finset V))
    (hM : (M : Set (Finset V)).Pairwise Disjoint)
    (Q : Finset V) (hQM : Disjoint Q (M.biUnion id))
    {k l : Kind} (hk : publicActive c M Q k) (hl : publicActive c M Q l) :
    k = l := by
  apply active_type_unique c hc M hM Q hQM
  · exact (active_predicate_matches_public_table c M Q k).mpr hk
  · exact (active_predicate_matches_public_table c M Q l).mpr hl

theorem uniqueRepair_under_exact_public_assumptions
    {V : Type u} [DecidableEq V]
    (c : Fin 11 → V) (hc : Function.Injective c)
    (N : Finset (Finset V))
    (hN : (N : Set (Finset V)).Pairwise Disjoint)
    (v : V) {k l : Kind}
    (hk : publicRepair c N v k) (hl : publicRepair c N v l) : k = l := by
  apply repair_type_unique c hc N hN v
  · exact (repair_predicate_matches_public_table c N v k).mpr hk
  · exact (repair_predicate_matches_public_table c N v l).mpr hl

end FreshIndependentR47Check

#print Narayanan47MatchingExclusivity.Active
#print Narayanan47MatchingExclusivity.Repair
#check @Narayanan47MatchingExclusivity.matching_edges_equal_of_shared
#check @Narayanan47MatchingExclusivity.active_type_unique
#check @Narayanan47MatchingExclusivity.repair_type_unique
#check @FreshIndependentR47Check.uniqueActive_under_exact_public_assumptions
#check @FreshIndependentR47Check.uniqueRepair_under_exact_public_assumptions
#print axioms Narayanan47MatchingExclusivity.matching_edges_equal_of_shared
#print axioms Narayanan47MatchingExclusivity.active_type_unique
#print axioms Narayanan47MatchingExclusivity.repair_type_unique
#print axioms FreshIndependentR47Check.uniqueActive_under_exact_public_assumptions
#print axioms FreshIndependentR47Check.uniqueRepair_under_exact_public_assumptions
