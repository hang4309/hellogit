# R55 public exact Lean specification

Status: drafter proposal, for independent mathematical approval and then
pre-implementation freezing. Module/namespace: `Narayanan55TwoShort`.
No production R55 Lean source exists when this proposal is written.
Import unchanged `Narayanan54SharedCoreC4` and its pinned dependencies.

This specification formalizes finite weighted ledgers, original gates,
the shared allocation loss bound, two physical missing-slot accounts,
three unbounded long-parameter regimes and the double-positive witness
inequality. It does NOT encode the graph, induced supports, actual I
operations, source classification, canonical choices or the arbitrary-G
conjecture. Those are analytic obligations in the reviewed R55 proofs.

The full definitions and theorem signatures below are mandatory. Names
and finite sets identify actual inverse directions, never support-label
copies. All subtractions in original K take place in Real. No final
column bound, shared loss bound or original exclusion is a hypothesis.

Reuse unchanged full-name definitions from R50--R52:
`Narayanan50CoupledRestoration.withdrawalFraction`,
`Narayanan51ShiftedRoot.normalizedLoad`, `addedLoad`, and
`Narayanan52MixedProfiles.rawMass`, `missingSlack`, `gateSlack`,
`normalSlack`. Their original bodies must also be checked by the fresh
verifier. The generic exact_slot_ledger theorem may be reused.

The graph supplies counts, incidence bounds, full complete normalizers,
and in theorem 8 the literal two-short baseline expression (or its raw
upper bound for k>=2). The theorem derives the final uniform bounds and
one shared residual identity from those inputs; it does not assume them.

## 1. Twelve exact public definitions

```lean
import Narayanan54SharedCoreC4

namespace Narayanan55TwoShort
open scoped BigOperators

noncomputable def Phi (x : ℝ) : ℝ :=
  (4 / 3 : ℝ) + x / (2 * (x - 1))

noncomputable def oneCoreOriginalK (x : ℝ) (m d : ℕ) : ℝ :=
  max 0 ((m : ℝ) - (2 * (m : ℝ) - (d : ℝ)) / 3) / Phi x

noncomputable def oneCoreW (x : ℝ) (m d : ℕ) : ℝ :=
  ((m : ℝ) + (d : ℝ)) / (3 * Phi x)

noncomputable def twoCoreOriginalK (x : ℝ) (m a b : ℕ) : ℝ :=
  max 0 ((m : ℝ) -
    (4 * (m : ℝ) - (a : ℝ) - (b : ℝ)) / 3) / Phi x

noncomputable def longOriginalK (x m r : ℝ) : ℝ :=
  max 0 (m - r / (x - 1)) / Phi x

noncomputable def longK (x : ℝ) (j : Fin 3) : ℝ :=
  if j = 0 then 18 * (x - 13) / (11 * x - 8)
  else if j = 1 then 18 * (x - 11) / (11 * x - 8)
  else 6 * (3 * x - 28) / (11 * x - 8)

noncomputable def longAlpha (x : ℝ) (j : Fin 3) : ℝ :=
  if j = 0 then 1 / (x - 25)
  else if j = 1 then 1 / (x - 22)
  else 1 / (x - 19)

noncomputable def longRawMass (x : ℝ) : ℝ :=
  x / (2 * (x - 1) * Phi x)

noncomputable def shortMassBound (x : ℝ) (j : Fin 3) (m d : ℕ) : ℝ :=
  if j = 0 then 4 / (3 * (m : ℝ))
  else if j = 1 then 1 / (m : ℝ) +
    (if 6 ≤ d then 1 / (d : ℝ) else 0)
  else 4 / (3 * Phi x)

noncomputable def completeBound (x : ℝ) (j : Fin 3) : ℝ :=
  if j = 0 then (4 / 9 : ℝ) +
    x * (x - 24) / (6 * (x - 25) * (x - 13))
  else if j = 1 then (1 / 2 : ℝ) +
    x * (x - 21) / (6 * (x - 22) * (x - 11))
  else 8 * (x - 1) / (11 * x - 8) +
    x * (x - 18) / (2 * (x - 19) * (3 * x - 28))

noncomputable def completeCeiling (j : Fin 3) : ℝ :=
  if j = 0 then (116 / 135 : ℝ)
  else if j = 1 then (251 / 306 : ℝ)
  else (449 / 450 : ℝ)

noncomputable def qualified {I : Type*} [DecidableEq I]
    (U : Finset I) (K : I → ℝ) : Finset I := by
  classical
  exact U.filter (fun i => 1 ≤ K i)
```

The index j=0 means total retained C4 core count k=0, j=1 means k=1,
and j=2 means k>=2. It is not a count of physical short circles.
There are always TWO physical C4s. The d parameter in shortMassBound's
j=1 branch is the integer 3m-r_c of the one-core inverse. It is distinct
from d_M(v) used in oneCoreOriginalK; theorem signatures make the use
explicit. No two-count subtraction is allowed to truncate in Nat.

## 2. Nine complete theorem contracts

### 2.1 Parameters and all three strict unbounded column bounds

```lean
theorem parameter_certificate (x : ℝ) (hx : 28 ≤ x) :
    Phi x = (11 * x - 8) / (6 * (x - 1)) ∧
    (11 / 6 : ℝ) < Phi x ∧ Phi x ≤ (50 / 27 : ℝ) ∧
    0 < Phi x ∧
    16 / (12 * Phi x) + longRawMass x = 1 ∧
    (∀ j : Fin 3, 0 < longK x j ∧ 0 ≤ longAlpha x j ∧
      completeBound x j ≤ completeCeiling j ∧ completeCeiling j < 1) ∧
    1 < longK x 1 ∧ 1 + longAlpha x 2 < longK x 2
```

The proof must derive each uniform ceiling, not merely positivity of
one different margin. At x=28, longK x 0=9/10, so the contract expressly
does not claim universal original long qualification in that branch.

### 2.2 Exact one-core original gate and complete normalization

```lean
theorem one_core_gate_and_normalization
    (x : ℝ) (m d : ℕ) (hx : 28 ≤ x) (hm : 3 ≤ m) :
    oneCoreOriginalK x m d = oneCoreW x m d ∧
    (1 ≤ oneCoreOriginalK x m d ↔ 6 ≤ m + d) ∧
    (1 / (12 * Phi x)) / oneCoreW x m d =
      1 / (4 * ((m : ℝ) + (d : ℝ)))
```

This retains the gate for every count, including rejected m+d<=5.
For ordinary short rows d=4 and for mixed-borrow rows d is 3 or 4.
All-core matching rows are admitted only by their same literal gate.

### 2.3 Original exclusion of all two-core Q pool inverses

```lean
theorem two_core_original_exclusion
    (x : ℝ) (m a b : ℕ) (hx : 28 ≤ x) (hm : 3 ≤ m)
    (ha : a ≤ 4) (hb : b ≤ 4) :
    twoCoreOriginalK x m a b < 1
```

The geometric inequalities a,b<=4 apply at actual pools, not arbitrary
receiving columns. No unchanged receiver direction is excluded by this
contract without establishing those hypotheses.

### 2.4 One actual loss from all matchings and roots

```lean
theorem shared_pool_loss
    {P V I : Type*} [DecidableEq P] [DecidableEq V] [DecidableEq I]
    (pairs : Finset P) (roots : Finset V) (S : Finset I)
    (B : P → V → Finset I) (h : P → V → ℝ) (rho : I → ℝ) (f : ℝ)
    (hf : 0 ≤ f)
    (hpartition : S = (pairs.product roots).biUnion (fun z => B z.1 z.2))
    (hdisjoint : ∀ z ∈ pairs.product roots, ∀ z' ∈ pairs.product roots,
      z ≠ z' → Disjoint (B z.1 z.2) (B z'.1 z'.2))
    (hcard : ∀ p ∈ pairs, ∀ v ∈ roots, (B p v).card ≤ 4)
    (hh : ∀ p ∈ pairs, ∀ v ∈ roots, 0 ≤ h p v)
    (hsum : ∀ p ∈ pairs, (∑ v ∈ roots, h p v) ≤ 1)
    (hrho : ∀ p ∈ pairs, ∀ v ∈ roots, ∀ t ∈ B p v,
      0 ≤ rho t ∧ rho t ≤ h p v) :
    0 ≤ (∑ t ∈ S, rho t * f) ∧
    (∑ t ∈ S, rho t * f) ≤ 4 * (pairs.card : ℝ) * f
```

S is the actual deduplicated pool set. The partition and disjointness
are mandatory: distinct support labels cannot multiply the loss.

### 2.5 Two physical short-circle repairs share the actual missing slots

```lean
theorem two_circle_counted_missing_repair
    {I : Type*} [DecidableEq I]
    (U L Q : Finset I) (B N : Fin 2 → Finset I)
    (w W delta : I → ℝ) (c : Fin 2 → ℕ) (w0 : ℝ)
    (hL : L ⊆ U) (hQ : Q ⊆ L)
    (hw : ∀ i ∈ U, 0 ≤ w i) (hw0 : 0 ≤ w0)
    (hW : ∀ i ∈ Q, 1 ≤ W i)
    (hraw : Narayanan52MixedProfiles.rawMass U w = 1)
    (hB : ∀ j : Fin 2, B j ⊆ Q)
    (hBd : ∀ j k : Fin 2, j ≠ k → Disjoint (B j) (B k))
    (hN : ∀ j : Fin 2, N j ⊆ U \ L)
    (hNd : ∀ j k : Fin 2, j ≠ k → Disjoint (N j) (N k))
    (hBc : ∀ j : Fin 2, (B j).card ≤ 2)
    (hNc : ∀ j : Fin 2, 2 * c j ≤ (N j).card)
    (hwN : ∀ j : Fin 2, ∀ i ∈ N j, w i = w0)
    (hd : ∀ i ∈ Q, 0 ≤ delta i)
    (hdzero : ∀ i ∈ Q, (∀ j : Fin 2, i ∉ B j) → delta i = 0)
    (hdcap : ∀ j : Fin 2, ∀ i ∈ B j,
      delta i ≤ (c j : ℝ) * w0) :
    1 - Narayanan51ShiftedRoot.normalizedLoad Q w W =
      Narayanan52MixedProfiles.missingSlack U L w +
      Narayanan52MixedProfiles.gateSlack L Q w +
      Narayanan52MixedProfiles.normalSlack Q w W ∧
    Narayanan51ShiftedRoot.addedLoad Q delta ≤
      Narayanan52MixedProfiles.missingSlack U L w ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
      Narayanan51ShiftedRoot.addedLoad Q delta ≤ 1
```

Here U includes both short circles AND the long circle. N j is the actual
missing subset on physical C4 j. The two sets must be disjoint. The
coefficients c are 1 for ordinary/mixed-borrow repairs, 2 or 3 for the
all-core matching policy. Geometry gives at least 4,4,4 or 6 missing
directions respectively, so the count requirement is not vacuous.
If no repair uses a circle, take B empty, N empty and c=0 there.

### 2.6 Lower bound from each actual original long gate

```lean
theorem actual_long_gate_lower
    (x m r : ℝ) (j : Fin 3) (hx : 28 ≤ x) (hm : 3 ≤ m)
    (hr : 0 ≤ r)
    (hrcap : r ≤ if j = 0 then 36 else if j = 1 then 30 else 25) :
    longK x j ≤ longOriginalK x m r ∧
    (j ≠ 0 → 1 < longK x j)
```

### 2.7 Actual one-core short baseline with its literal original rejection

```lean
theorem one_core_short_baseline
    (x : ℝ) (m d : ℕ) (hx : 28 ≤ x) (hm : 3 ≤ m)
    (hd : m + 2 ≤ d) :
    (1 ≤ (d : ℝ) / (3 * Phi x) ↔ 6 ≤ d) ∧
    0 ≤ shortMassBound x 1 m d ∧
    shortMassBound x 1 m d ≤ (1 / 2 : ℝ)
```

The four rejected one-core directions contribute zero to the baseline,
not 1/d. The other twelve actual short directions remain present.

### 2.8 Complete long receiving column and one residual ledger

```lean
theorem complete_long_column
    {I : Type*} [DecidableEq I]
    (U : Finset I) (K W w delta r : I → ℝ)
    (x C : ℝ) (j : Fin 3) (m d : ℕ)
    (hx : 28 ≤ x) (hm : 3 ≤ m) (hd : m + 2 ≤ d)
    (hC0 : 0 ≤ C) (hC : C ≤ shortMassBound x j m d)
    (hw : ∀ i ∈ U, 0 ≤ w i)
    (hraw : Narayanan52MixedProfiles.rawMass U w = longRawMass x)
    (hr : ∀ i ∈ U, 0 ≤ r i ∧
      r i ≤ if j = 0 then 36 else if j = 1 then 30 else 25)
    (hK : ∀ i ∈ U, K i = longOriginalK x (m : ℝ) (r i))
    (hW : ∀ i ∈ qualified U K, K i ≤ W i)
    (hd0 : ∀ i ∈ qualified U K, 0 ≤ delta i)
    (hdelta : ∀ i ∈ qualified U K,
      delta i ≤ longAlpha x j * (w i / W i)) :
    1 - (C + Narayanan51ShiftedRoot.normalizedLoad (qualified U K) w W) =
      (4 / (3 * Phi x) - C) +
      Narayanan52MixedProfiles.gateSlack U (qualified U K) w +
      Narayanan52MixedProfiles.normalSlack (qualified U K) w W ∧
    0 ≤ 4 / (3 * Phi x) - C ∧
    Narayanan51ShiftedRoot.addedLoad (qualified U K) delta ≤
      1 - (C + Narayanan51ShiftedRoot.normalizedLoad (qualified U K) w W) ∧
    C + Narayanan51ShiftedRoot.normalizedLoad (qualified U K) w W +
      Narayanan51ShiftedRoot.addedLoad (qualified U K) delta ≤ completeBound x j ∧
    C + Narayanan51ShiftedRoot.normalizedLoad (qualified U K) w W +
      Narayanan51ShiftedRoot.addedLoad (qualified U K) delta ≤ completeCeiling j ∧
    completeCeiling j < 1
```

U contains all actual long slots, and qualified uses their original K.
The geometry supplies S0=0 at the ordinary singleton. C is the COMPLETE
original sum over BOTH actual short circles, whose raw combined mass is
4/(3Phi). Thus the first parenthesis is their combined SK+SW. Separate
individual short SK and SW remain in the mathematical and computational
ledgers; no short circle gets a private copy of this whole expression.
The harmless d>=m+2 is needed only for the j=1 baseline; choose any such
integer in the other two branches. No unchanged inverse is omitted.

### 2.9 A genuine second positive loss in the shared T/V receiver

```lean
theorem double_channel_positive
    (x H : ℝ) (hx : 28 ≤ x) (hH : H ≤ 1)
    (hlower : (31 / 84 : ℝ) + (x - 8) / (6 * (x - 4)) ≤ H) :
    (1 / 2 : ℝ) < H ∧
    0 < Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2) ∧
    Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2) ≤ (1 / 2 : ℝ) ∧
    0 < Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2) / 7 ∧
    (1 / 14 : ℝ) <
      (1 + Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2)) / 14 ∧
    (1 + Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2)) / 14 ≤
      (3 / 28 : ℝ)
```

The actual graph proof derives hlower from complete original pool
traffic, including all qualifying long slots; it is not a fabricated
occupation number. The theorem converts that independently checked
geometric bound into a strict actual withdrawal. T contributes 1/14
to the receiving column from its two directions; V contributes the
additional rho/14 from its two directions. Actual missing-slot payment
is the separate two-circle theorem above.

```lean
end Narayanan55TwoShort
```

## 3. Verification requirements and limits

An independent verifier must freeze independent definition bodies,
rfl body checks, nine FULL typed wrappers and actual type/axiom prints
before the production source is shown or created. It must verify all
twelve public definition bodies, all reused eight finite-weight and
withdrawal definitions, and the complete statements. Only standard
Lean axioms are permitted; no sorry, custom axiom or native_decide may
enter these production theorem dependencies. A definition proof stub
or only an easy conjunct does not satisfy any contract.

The graph and source-union theorem remain analytic. Named finite controls
must preserve complete original K/W and all formal/legal/qualified
slots with all arrivals, and must be reported separately from these
unbounded real-parameter and finite-set formal contracts. Exact published
SHA and actual CI evidence are required after implementation, never
attributed to the earlier short checkpoint.
