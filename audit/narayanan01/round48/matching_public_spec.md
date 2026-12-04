# R48 matching-conflict Lean public specification — pending independent approval

Role: DRAFTER of a NEW artifact. This document proposes the exact interface
for `Narayanan48MatchingConflicts.lean`; no implementation has been written
and no compilation or review success is claimed. Implementation must wait
for the independent reviewer's approval of this frozen specification.

The mathematical input is the reviewed six-type matching checkpoint
`/workspace/scratch/b2c15bdc70ea/r48_c5_matching_checkpoint.md`, SHA256
`e79b457b25a00aa8a53790294dc9813ef1acfe9578955ffa85fb7da6fe635b59`.
The old R47 module is read-only and will remain byte-for-byte unchanged.

## 1. Ambient interface and non-goals

Use an arbitrary vertex type `V` with `[DecidableEq V]`. An edge is
`Finset V`; an actual matching is `M : Finset (Edge V)` satisfying

```lean
(M : Set (Edge V)).Pairwise Disjoint
```

This is the real Lean 4.36/mathlib API. There is no `Finset.Pairwise`
name in the current cache. Each receiving matching `N` has its OWN
independent hypothesis `(N : Set (Edge V)).Pairwise Disjoint`.

For old rows, use `Q : Finset V` and

```lean
Disjoint Q (M.biUnion id)
```

In the graph application Q can be the union of all old odd-cycle
vertices, so the theorem excludes competing roots in different old
odd channels as well as in one operated Q. No `Fintype V`, graph-order
bound, private-column label, or exclusive-capacity hypothesis is used.

The generic type index `I` may be arbitrary: neither it nor V needs to
be finite. Each deletion-edge family is finite. The six-type instance
uses a six-constructor inductive type. Generic edge sets need not be
restricted to cardinality two; the concrete pairs are two-point sets
because their labelled endpoints are distinct and the core embedding
is injective. This is a stronger matching lemma with the same actual
graph application.

Not in scope: graph adjacency, induced support classification, original
selector, legality/counts of actual I exits, exclusion of all inactive
R25 pools, original K, complete W, normalization, row restoration,
missing-direction slots, column capacity, common flow, or the permanent
conjecture. No R44/R45/R46 restoration statement is duplicated.

## 2. Generic structural definitions

Proposed namespace: `Narayanan48MatchingConflicts`.
The new module may import `Narayanan47MatchingExclusivity` and reuse its
proved `matching_edges_equal_of_shared` theorem, without editing it.

```lean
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
```

`RowConflict` is an explicit witness involving roots and actual edge
endpoints: either the other root is matched, or two distinct required
edges intersect. It does not mention `GenericActive`, uniqueness, target
capacity, or flow. `GenericRepair` is only a NECESSARY receiving signature.

## 3. Two generic PUBLIC sufficient-condition theorems

The following are exact intended statements; these declarations in
Markdown are a specification, not compiled Lean source.

```lean
theorem generic_active_type_unique
    (root : I → V) (D : I → Finset (Edge V))
    (hconflict : ∀ i j, i ≠ j → RowConflict root D i j)
    (M : Finset (Edge V))
    (hM : (M : Set (Edge V)).Pairwise Disjoint)
    (Q : Finset V) (hQM : Disjoint Q (M.biUnion id))
    {i j : I}
    (hi : GenericActive root D M Q i)
    (hj : GenericActive root D M Q j) : i = j

theorem generic_repair_type_unique
    (root : I → V) (C : I → Edge V)
    (hconflict : ∀ i j, i ≠ j → root i = root j →
      EdgeConflict (C i) (C j))
    (N : Finset (Edge V))
    (hN : (N : Set (Edge V)).Pairwise Disjoint)
    (v : V) {i j : I}
    (hi : GenericRepair root C N v i)
    (hj : GenericRepair root C N v j) : i = j
```

Proof obligations are elementary but substantive. The first two
`RowConflict` alternatives move a witnessed deletion edge through
`D i ⊆ M` or `D j ⊆ M`, contradicting the ACTUAL root's membership in
Q and Q's disjointness from matching endpoints. In the third alternative,
the distinct intersecting edges are both in M, contradicting M's actual
pairwise disjointness. The receiving theorem first obtains root equality
from the common physical `v`, then contradicts N's OWN pairwise disjointness
using its retained-edge conflict witness.

These are explicit structural sufficient conditions, not assumptions
restating the active/receiving uniqueness conclusion. Most importantly,
the six-type statements below have NO assumed `hconflict`: they must
derive these witnesses from their concrete table and core injectivity.

## 4. Exact six-type definitions

```lean
inductive Kind where
  | U6 | U10 | V6 | V9 | T8 | T9
  deriving DecidableEq
```

Let `c : Fin 11 → V`. Define `rootLabel : Kind → Fin 11`,
`rootVertex c k := c (rootLabel k)`, and the concrete finite pairs
`borrowedPair c k`, `retainedPair c k` by EXACTLY this table:

| Kind | rootLabel | borrowedPair labels B | retainedPair labels C | deletionMatching labels D={B,C} |
| --- | ---: | --- | --- | --- |
| U6 | 6 | {9,10} | {4,5} | {{9,10},{4,5}} |
| U10 | 10 | {5,6} | {4,9} | {{5,6},{4,9}} |
| V6 | 6 | {9,10} | {5,7} | {{9,10},{5,7}} |
| V9 | 9 | {5,7} | {6,10} | {{5,7},{6,10}} |
| T8 | 8 | {7,9} | {0,10} | {{7,9},{0,10}} |
| T9 | 9 | {7,8} | {0,10} | {{7,8},{0,10}} |

Every labelled endpoint in a pair is mapped through c.

```lean
def deletionMatching (c : Fin 11 → V) (k : Kind) : Finset (Edge V) :=
  {borrowedPair c k, retainedPair c k}

def Active (c : Fin 11 → V) (M : Finset (Edge V))
    (Q : Finset V) (k : Kind) : Prop :=
  GenericActive (rootVertex c) (deletionMatching c) M Q k

def Repair (c : Fin 11 → V) (N : Finset (Edge V))
    (v : V) (k : Kind) : Prop :=
  GenericRepair (rootVertex c) (retainedPair c) N v k
```

`Active` demands the FULL two-edge deletion matching. This intentionally
differs from the retained-pair-only obstruction that happened to suffice
in R47. It does not add an unnecessary exact-cardinality assumption
`M=D∪{p}`; every actual m=3 ancestor meets the stronger applicable subset
interface. `Repair` demands only its actual root and retained edge.

## 5. Two PUBLIC concrete conflict certificates

```lean
theorem six_row_conflict
    (c : Fin 11 → V) (hc : Function.Injective c)
    {i j : Kind} (hne : i ≠ j) :
    RowConflict (rootVertex c) (deletionMatching c) i j

theorem six_repair_conflict
    (c : Fin 11 → V) (hc : Function.Injective c)
    {i j : Kind} (hne : i ≠ j)
    (hroot : rootVertex c i = rootVertex c j) :
    EdgeConflict (retainedPair c i) (retainedPair c j)
```

For `six_row_conflict`, the implementation must produce the explicit
structural witnesses covering these 15 unordered pairs, and obtain the
opposite ordering by symmetry or by the same actual endpoint argument:

| Distinct kinds | Concrete witness |
| --- | --- |
| U6,U10 | root 10 belongs to D_U6 |
| U6,V6 | retained 45 and 57 are distinct and meet at 5 |
| U6,V9 | root 9 belongs to D_U6 |
| U6,T8 | BORROWED 9-10 and 79 are distinct and meet at 9 |
| U6,T9 | root 9 belongs to D_U6 |
| U10,V6 | root 6 belongs to D_U10 |
| U10,V9 | root 9 belongs to D_U10 |
| U10,T8 | root 10 belongs to D_T8 |
| U10,T9 | root 9 belongs to D_U10 |
| V6,V9 | root 9 belongs to D_V6 |
| V6,T8 | BORROWED 9-10 and 79 are distinct and meet at 9 |
| V6,T9 | root 9 belongs to D_V6 |
| V9,T8 | root 9 belongs to D_T8 |
| V9,T9 | retained 6-10 and 0-10 are distinct and meet at 10 |
| T8,T9 | root 9 belongs to D_T8 |

All witness distinctness must use actual core embedding injectivity,
not an extra assumed incompatibility. Finite case analysis on these SIX
named types is a proof of this concrete table, not a graph-order search.

For `six_repair_conflict`, injectivity first forces equality of root
labels. At root 6 the only distinct selected kinds are U6,V6; their
retained pairs 45,57 meet at 5 and are distinct. At root 9 the only
distinct selected kinds are V9,T9; their retained pairs 6-10,0-10 meet
at 10 and are distinct. Roots 8 and 10 each have one selected kind.
The identical retained pairs of T8 and T9 create no ambiguity because
their root labels differ; the theorem is explicitly restricted to ONE
actual receiving root.

## 6. Two PUBLIC concrete uniqueness theorems

```lean
theorem six_active_type_unique
    (c : Fin 11 → V) (hc : Function.Injective c)
    (M : Finset (Edge V))
    (hM : (M : Set (Edge V)).Pairwise Disjoint)
    (Q : Finset V) (hQM : Disjoint Q (M.biUnion id))
    {i j : Kind} (hi : Active c M Q i) (hj : Active c M Q j) : i = j

theorem six_repair_type_unique
    (c : Fin 11 → V) (hc : Function.Injective c)
    (N : Finset (Edge V))
    (hN : (N : Set (Edge V)).Pairwise Disjoint)
    (v : V) {i j : Kind}
    (hi : Repair c N v i) (hj : Repair c N v j) : i = j
```

These instantiate the generic sufficient-condition theorems with the
PROVED six-type conflict certificates, without any capacity or conflict
assumption supplied by the caller. They formalize the old-row and
physical-receiving-column signature exclusions in the reviewed checkpoint.
They do not formalize support-wide pool safety or a sufficient test for
an actual I edge.

The proposal has exactly SIX public theorem declarations: two generic
uniqueness results, two concrete structural conflict certificates, and
two concrete uniqueness instances. Auxiliary proof lemmas may be private.
Public definitions above expose the exact source and target signatures.

## 7. Implementation and validation gate

Only after independent approval, create the NEW scratch source
`/workspace/scratch/b2c15bdc70ea/Narayanan48MatchingConflicts.lean`.
No repository edit or Git/remote action is authorized for this implementer.
Do not change R47 or any existing Lean module.

Use the actual Lean 4.36.0 and the repository's cached dependency search
path. Save each actual command array, cwd, dependency path, source hash,
start/end time, exit status, and full stdout/stderr. Preserve failed
attempts. Produce a fresh scratch object, then import it in a separate
checker that prints the generic/concrete definitions, all SIX public
theorem types, and `#print axioms` for all SIX declarations. No sorry,
admit, custom axiom, or simulated success output is permitted.

Freeze source and evidence-manifest hashes before handing to root and
a fresh verifier. Implementation success is not independent review;
local compilation is not research-branch CI. Root owns publication and
actual branch-CI execution. Scope remains the necessary matching
signature theorems, with all graph/flow obligations explicitly analytic.
