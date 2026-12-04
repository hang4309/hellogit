# R53 public Lean specification: one-core C4 complete columns

Status: public specification for independent review and pre-implementation
freezing. Approval is recorded separately and bound to this exact file hash.
This is not an implementation or an execution report.

Proposed module: `Narayanan53CoreC4.lean`.
Proposed namespace: `Narayanan53CoreC4`.
Import unchanged `Narayanan52MixedProfiles`, hence the unchanged R51/R50
dependencies. Pinned toolchain: `leanprover/lean4:v4.36.0`, with the current
repository manifest unchanged.

Mathematical source: `DRAFT_ONE_CORE_C4_V1.md`, SHA256
`f845586be56d291ad2cac23621e23b099a8f7876f6261348676747dfd98f78ca`.
The intended source domain is the exact R50+x graph, an actual C4 containing
exactly one core vertex, and one actual even circle e>=28. The theorem
contracts below quantify over real x>=28, so no finite substitution for
the unbounded length parameter is permitted.

## 0. Scope, existing names, and statement conventions

This module encodes only the NEW finite-weight and scalar arithmetic of
the one-core argument. It does not encode the graph, legal I operations,
the graph-theoretic values of r or J, pool reconstruction, selectors,
source/target deduplication, receiver completeness, graph-level source
unions, or `Narayanan01.Conjecture`. Those remain analytical obligations.
The arbitrary-n conjecture remains OPEN.

The Type A four-missing-direction argument must reuse the already proved
`Narayanan52MixedProfiles.shared_missing_slot_repair` with c=1/(12*Phi x).
It is NOT a new theorem in this module. The original exact formal/legal/
qualified slot ledger is likewise inherited from R52. The ordinary-root
count and uniform row-distribution arithmetic are inherited from R51.

The following unchanged definitions are referred to by their FULL names:

```lean
Narayanan51ShiftedRoot.normalizedLoad
  {I : Type*} [DecidableEq I]
  (S : Finset I) (w W : I → ℝ) : ℝ
-- body: ∑ i ∈ S, w i / W i

Narayanan51ShiftedRoot.addedLoad
  {I : Type*} [DecidableEq I]
  (S : Finset I) (δ : I → ℝ) : ℝ
-- body: ∑ i ∈ S, δ i

Narayanan52MixedProfiles.rawMass
  {I : Type*} [DecidableEq I]
  (S : Finset I) (w : I → ℝ) : ℝ
-- body: ∑ i ∈ S, w i

Narayanan52MixedProfiles.normalSlack
  {I : Type*} [DecidableEq I]
  (S : Finset I) (w W : I → ℝ) : ℝ
-- body: ∑ i ∈ S, w i * (1 - 1 / W i)
```

The code blocks below give exact definition bodies and COMPLETE theorem
signatures. The theorem bodies are intentionally absent: these are public
contract declarations, not an executable Lean file and not new axioms.
There are NINE new definitions and FIVE new theorem contracts. All are in
the namespace below. Public theorem binders, hypotheses, conclusions,
coercions, and group assignments are part of the contract.

```lean
import Narayanan52MixedProfiles

namespace Narayanan53CoreC4

open scoped BigOperators
```

## 1. Exact new definitions

`Phi` is the actual two-circle normalization. `typeBOriginalK` uses the
LITERAL R21 positive-part gate with r=4m-6-d and odd length three. Every
subtraction in its body is in Real; no natural truncated subtraction may
replace the cross-count expression. The only Nat subtraction below is
the intended discrete admission threshold m-2 in the gate theorem.

```lean
noncomputable def Phi (x : ℝ) : ℝ :=
  (2 / 3 : ℝ) + x / (2 * (x - 1))

noncomputable def typeBOriginalK (x : ℝ) (m d : ℕ) : ℝ :=
  max 0 ((m : ℝ) - (4 * (m : ℝ) - 6 - (d : ℝ)) / 3) / Phi x

noncomputable def typeBNormalizer
    (x : ℝ) (m d t : ℕ) (j : Fin 4) : ℝ :=
  if j = 0 then
    ((d : ℝ) + (t : ℝ) + 8) / (6 * Phi x)
  else if j = 1 then
    (m : ℝ) / Phi x
  else if j = 2 then
    ((m : ℝ) + 2 + (d : ℝ)) / (3 * Phi x)
  else
    ((m : ℝ) + 4) / (3 * Phi x)

def typeBSlots {I : Type*} [DecidableEq I]
    (B : Fin 4 → Finset I) : Finset I :=
  (Finset.univ : Finset (Fin 4)).biUnion B

noncomputable def typeBShortBaseline (m d t : ℕ) : ℝ :=
  1 / ((d : ℝ) + (t : ℝ) + 8) +
  1 / (6 * (m : ℝ)) +
  1 / (2 * ((m : ℝ) + 2 + (d : ℝ))) +
  1 / (2 * ((m : ℝ) + 4))

noncomputable def actualLongK (x : ℝ) : ℝ :=
  18 * (x - 11) / (7 * x - 4)

noncomputable def ordinaryAlpha (x : ℝ) : ℝ :=
  7 / (x - 22)

noncomputable def completeColumnBound (x : ℝ) : ℝ :=
  (14 / 45 : ℝ) + x * (x - 15) / (6 * (x - 22) * (x - 11))

noncomputable def completeColumnMargin (x : ℝ) : ℝ :=
  (47 * x ^ 2 - 1821 * x + 15004) /
    (90 * (x - 22) * (x - 11))
```

### The four Type B groups are fixed as follows

Each group is a set of TWO actual directed inverse identities at ONE
physical receiving column. An old source direction is one element of I;
an anchor/root description does not introduce a second copy of an element.

| Index j | Actual removed C4 block | Reconstructed short Q | COMPLETE original W |
| --- | --- | --- | --- |
| 0 | ordinary pair | two core vertices and one ordinary vertex | (d+t+8)/(6*Phi x) |
| 1 | core pair | three ordinary vertices | m/(Phi x) |
| 2 | mixed pair, leaving core c | one core and two ordinary vertices | (m+2+d)/(3*Phi x) |
| 3 | mixed pair, leaving core v | one core and two ordinary vertices | (m+4)/(3*Phi x) |

The parameter t is a Nat because it counts actual cross patterns. Its
graph-theoretic upper bound t<=2 is not required for the algebra below;
the finite statements validly quantify over every Nat t. Likewise the
graph's upper bound m<=6 is unnecessary for these stronger algebraic
statements. No geometric classification is inferred from those broader
formal parameter ranges.

## 2. Discrete ORIGINAL Type B qualification

Mapping: DRAFT §§2–3, especially the distinction between ORIGINAL K and
the larger COMPLETE W when J>0.

```lean
theorem typeB_original_gate_nat
    (x : ℝ) (m d : ℕ)
    (hx : 28 ≤ x)
    (hm : 3 ≤ m) :
    (1 ≤ typeBOriginalK x m d ↔ m - 2 ≤ d)
```

The right side uses Nat subtraction and order. It must not be weakened to
a real relaxation, a sufficient implication only, a finite list of m, or
a gate based on `typeBNormalizer ... 0`. In particular the genuine named
B example has K=9/8 and W=81/64 at x=28, so K and W are not interchangeable.

## 3. Type B: derive all eight short weights and repair ONE complete column

Mapping: DRAFT §5. Q is the COMPLETE original-qualified inverse index set
of one physical receiver. The disjoint union `typeBSlots B` is its eight
short inverse directions; `Q \ typeBSlots B` retains every other qualified
inverse with its actual, possibly heterogeneous, COMPLETE W.

The only nonzero increments are allowed on B 0. Each of its two directions
has increment at most twice its actual normalized old edge. No hypothesis
assumes either the final short bound or the final complete-column bound.
The exact baseline is derived from card=2 in EACH disjoint group and the
literal raw weight and normalizer at EACH actual slot.

```lean
theorem typeB_complete_column
    {I : Type*} [DecidableEq I]
    (Q : Finset I) (B : Fin 4 → Finset I)
    (w W δ : I → ℝ) (x : ℝ) (m d t : ℕ)
    (hx : 28 ≤ x)
    (hm : 3 ≤ m)
    (hgate : 1 ≤ typeBOriginalK x m d)
    (hsub : ∀ j : Fin 4, B j ⊆ Q)
    (hdisjoint : ∀ j k : Fin 4, j ≠ k → Disjoint (B j) (B k))
    (hcard : ∀ j : Fin 4, (B j).card = 2)
    (hw : ∀ i ∈ Q, 0 ≤ w i)
    (hwshort : ∀ j : Fin 4, ∀ i ∈ B j,
      w i = 1 / (12 * Phi x))
    (hWshort : ∀ j : Fin 4, ∀ i ∈ B j,
      W i = typeBNormalizer x m d t j)
    (hWrest : ∀ i ∈ Q \ typeBSlots B, 1 ≤ W i)
    (hrawrest :
      Narayanan52MixedProfiles.rawMass (Q \ typeBSlots B) w ≤
        x / (2 * (x - 1) * Phi x))
    (hδ : ∀ i ∈ Q, 0 ≤ δ i)
    (hδzero : ∀ i ∈ Q, i ∉ B 0 → δ i = 0)
    (hδcap : ∀ i ∈ B 0, δ i ≤ 2 * (w i / W i)) :
    Narayanan51ShiftedRoot.normalizedLoad (typeBSlots B) w W =
      typeBShortBaseline m d t ∧
    Narayanan52MixedProfiles.rawMass (typeBSlots B) w =
      2 / (3 * Phi x) ∧
    Narayanan51ShiftedRoot.normalizedLoad (typeBSlots B) w W ≤
      (9 / 28 : ℝ) ∧
    Narayanan51ShiftedRoot.addedLoad Q δ ≤
      2 / ((d : ℝ) + (t : ℝ) + 8) ∧
    Narayanan51ShiftedRoot.normalizedLoad (typeBSlots B) w W +
        Narayanan51ShiftedRoot.addedLoad Q δ ≤
      (137 / 252 : ℝ) ∧
    Narayanan51ShiftedRoot.normalizedLoad (typeBSlots B) w W +
        Narayanan51ShiftedRoot.addedLoad Q δ ≤
      Narayanan52MixedProfiles.rawMass (typeBSlots B) w -
        (19 / 1008 : ℝ) ∧
    Narayanan51ShiftedRoot.addedLoad Q δ ≤
      Narayanan52MixedProfiles.normalSlack (typeBSlots B) w W -
        (19 / 1008 : ℝ) ∧
    Narayanan52MixedProfiles.rawMass Q w ≤ 1 ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q δ ≤
      1 - (19 / 1008 : ℝ)
```

The short raw mass equality is a CONCLUSION from actual per-slot weights
and disjoint cardinalities. The `hrawrest` premise is the raw long-circle
mass bound, not a normalized old load and not a final-load assumption.
Together with Phi it yields ONE total physical raw budget. Arbitrary
heterogeneous long w and COMPLETE W are retained; no common long W is
substituted into the definition of the actual old load.

The `normalSlack` conclusion spends the four short groups' combined
normalization saving once. The same added load occurs throughout; no
second copy of the B-group loss or of the remaining column is available.
There is no long increment in this receiver class, by separate geometry.

Useful scalar identities for the eventual proof, not added hypotheses:

    1/9+1/18+1/12+1/14 = 9/28,
    9/28+2/9 = 137/252,
    9/16-137/252 = 19/1008,
    2/(3*Phi x) + x/[2*(x-1)*Phi x] = 1.

## 4. One-core retained circle: ORIGINAL long gate arithmetic

Mapping: DRAFT §6. The actual graph gives r<=30 because the retained C4
contains one of the twelve core vertices. That geometric cross-count
bound is not proved by this scalar theorem. The positive-part expression
is the original R21 main-channel gate; all satellite terms are zero by
the separate graph analysis.

```lean
theorem one_core_long_original_gate
    (x ell m r : ℝ)
    (hx : 28 ≤ x)
    (hell : x - 1 ≤ ell)
    (hm : 3 ≤ m)
    (hr0 : 0 ≤ r)
    (hr30 : r ≤ 30) :
    actualLongK x ≤ max 0 (m - r / ell) / Phi x
```

The exact application has ell=x-1. The stated lower-bound form permits
larger ell without changing the original gate or using an empirical
normalizer. Complete W>=original K is supplied by the original row theorem.

## 5. Uniform real-parameter certificate

Mapping: DRAFT §6, with the additional explicit uniform comparison to the
threshold value. This is a real theorem for every x>=28, not a test of
finitely many even lengths.

```lean
theorem one_core_parameter_certificate
    (x : ℝ) (hx : 28 ≤ x) :
    Phi x = (7 * x - 4) / (6 * (x - 1)) ∧
    (7 / 6 : ℝ) < Phi x ∧
    Phi x ≤ (32 / 27 : ℝ) ∧
    0 < x - 22 ∧
    0 < x - 11 ∧
    1 < actualLongK x ∧
    0 ≤ ordinaryAlpha x ∧
    1 - completeColumnBound x = completeColumnMargin x ∧
    (77 / 85 : ℝ) - completeColumnBound x =
      (x - 28) * (131 * x - 1573) /
        (306 * (x - 22) * (x - 11)) ∧
    (8 / 85 : ℝ) ≤ completeColumnMargin x ∧
    completeColumnBound x ≤ (77 / 85 : ℝ) ∧
    completeColumnBound x < 1
```

Useful exact factorizations, not assumptions:

    47*x^2-1821*x+15004 = (x-28)*(47*x-505)+864,
    131*x^2-5241*x+44044 = (x-28)*(131*x-1573).

At x=28, Phi=32/27, actualLongK=51/32, ordinaryAlpha=7/6,
completeColumnBound=77/85 and completeColumnMargin=8/85. No separate
constant-only public theorem is requested merely to increase the theorem
count; these values follow from the definitions.

## 6. Long repair: derive BOTH short groups and the COMPLETE column bound

Mapping: DRAFT §6. Q is one COMPLETE originally qualified physical column;
L is its long-inverse subset. Its actual short complement Q\L is the
disjoint union of SOrd and SCore, four directions each. SOrd reconstructs
all-ordinary triangles, and SCore reconstructs one-core triangles. Their
normalizers are the literal COMPLETE original W values.

The parameter r is the number of missing F edges from the actual retained
C4 core vertex to the current matching endpoints. Its scalar range is
0<=r<=2m-2. The finite theorem permits real m>=3; the graph application uses
its integer matching size. No actual slot may be omitted or relabeled to
improve these values.

```lean
theorem one_core_complete_column
    {I : Type*} [DecidableEq I]
    (Q L SOrd SCore : Finset I)
    (w W δ : I → ℝ) (x m r : ℝ)
    (hx : 28 ≤ x)
    (hm : 3 ≤ m)
    (hr0 : 0 ≤ r)
    (hrmax : r ≤ 2 * m - 2)
    (hLQ : L ⊆ Q)
    (hshort : Q \ L = SOrd ∪ SCore)
    (hshortdisjoint : Disjoint SOrd SCore)
    (hcardOrd : SOrd.card = 4)
    (hcardCore : SCore.card = 4)
    (hw : ∀ i ∈ Q, 0 ≤ w i)
    (hwshort : ∀ i ∈ Q \ L, w i = 1 / (12 * Phi x))
    (hWOrd : ∀ i ∈ SOrd, W i = m / Phi x)
    (hWCore : ∀ i ∈ SCore, W i = (3 * m - r) / (3 * Phi x))
    (hWLong : ∀ i ∈ L, actualLongK x ≤ W i)
    (hrawLong : Narayanan52MixedProfiles.rawMass L w ≤
      x / (2 * (x - 1) * Phi x))
    (hδ : ∀ i ∈ Q, 0 ≤ δ i)
    (hδzero : ∀ i ∈ Q, i ∉ L → δ i = 0)
    (hδcap : ∀ i ∈ L,
      δ i ≤ ordinaryAlpha x * (w i / W i)) :
    Narayanan51ShiftedRoot.normalizedLoad SOrd w W =
      1 / (3 * m) ∧
    Narayanan51ShiftedRoot.normalizedLoad SCore w W =
      1 / (3 * m - r) ∧
    Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W =
      1 / (3 * m) + 1 / (3 * m - r) ∧
    Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W ≤
      (14 / 45 : ℝ) ∧
    Narayanan52MixedProfiles.rawMass (Q \ L) w =
      2 / (3 * Phi x) ∧
    Narayanan51ShiftedRoot.normalizedLoad L w W ≤
      x / (6 * (x - 11)) ∧
    Narayanan51ShiftedRoot.addedLoad Q δ ≤
      ordinaryAlpha x *
        Narayanan51ShiftedRoot.normalizedLoad L w W ∧
    Narayanan52MixedProfiles.rawMass Q w ≤ 1 ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q δ ≤
      completeColumnBound x ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q δ ≤
      (77 / 85 : ℝ) ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q δ < 1
```

This signature assumes neither the short normalized baseline nor the
complete normalized/final load. The exact complement partition, four-slot
cardinalities, raw short weights, and two complete short normalizers are
explicit premises from which the short loads must be derived. The long
weights and normalizers remain arbitrary functions; only their raw mass
and pointwise original-derived W lower bound are used. Zero weights and
an empty L are permitted. Increments are nonnegative, possibly unequal,
and only supported on L.

The actual graph application has all formal inverse directions legal and
originally qualified, so the inherited R52 ledger specializes to
S0=SK=0 and 1-H=SW_short+SW_long. The contract allows a raw-long inequality,
which is stronger in generality than requiring equality; it still derives
ONE complete physical-column budget. It does not claim per-long-edge
repair fits a separate raw edge cap at x=28.

```lean
end Narayanan53CoreC4
```

## 7. Required review and formalization boundary

Review must check the exact NINE definition bodies and FIVE complete
theorem signatures, including the Nat/Real distinction in the original
gate, the fixed four-group normalizer assignment, the disjoint group
cardinalities, the complete Q/complement partitions, and the exact support
of every increment. A shortened or changed final column statement is not
the same contract.

After mathematical and public-spec approval, an independent verifier may
freeze independent definitions and full typed wrappers before seeing the
implementation. This drafter must not read that later frozen verifier
package or design its hidden checks. No implementation or proof has been
written for this proposal. No new axiom, sorry/admit, native-decide shortcut,
finite-length substitution, or assumed desired final-load bound is
authorized. Existing R51/R52 proofs are reused, not counted as newly proved
R53 results.

The graph-to-contract map remains explicit: triangle formulas and complete
W are analytic inputs from DRAFT §§2–3; actual B receiver completeness and
its sole shared short budget are from §5; actual long receiver completeness,
the eleven-core split, the two exact short groups and the combined ordinary
root repair cap are from §6. Type A uses the unchanged R52 theorem through
the geometry in §4. This contract cannot certify the graph union or the
arbitrary-n conjecture by itself.
