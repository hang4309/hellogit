# R54 public Lean specification proposal: shared core-intersecting C4 columns

Status: DRAFTER proposal for mathematical review and subsequent independent
pre-implementation freezing. This file is neither an implementation nor
an execution report. Its approval and any later execution must be recorded
separately against the exact approved bytes.

Proposed module and namespace: `Narayanan54SharedCoreC4`.
Import the unchanged `Narayanan53CoreC4`, retaining its R52/R51/R50
dependencies. Use the existing pinned Lean 4.36.0 toolchain and repository
dependency manifest. No production R54 module exists at proposal time.

Mathematical inputs:

* `DRAFT_202_CORE_ROOT_V1.md`, SHA256
  `a539c4ba879bb014d2a7c0c091bb9d874bcaaf05cf35937045104048f5c8840c`;
* `../mixed_geometry/DRAFT_MIXED_SHORT_COLUMN_V2.md`, SHA256
  `051613a1f1c161d5ab55b56270e08badef3e8032dbcbbdd71b15c24a9b99ee7f`;
* `../mixed_geometry/DRAFT_ALLCORE_MATCHING_ZERO_LOSS_V1.md`;
* the actual r<=25/r<=20 channel arguments in
  `../LONG_CHANNEL_DRAFT_V1.md`, with its former conditional 49/72
  example replaced here by the unconditional complete short bound 2/3.

These are public mathematical inputs. The drafter has not inspected any
future verifier's independent definitions, wrappers, or checks. There are
FOURTEEN proposed public definitions and NINE complete theorem contracts.
The definition bodies and theorem signatures below are exact; theorem
proof bodies are intentionally absent. They are not new axiom declarations.

## 0. Scope and unchanged definitions

The contracts formalize finite-weight algebra, the literal original
qualification gates, and inequalities for every REAL x>=28 (or x>=6 in
the literal zero-loss pool). They do not formalize the exact graph,
induced-support classification, legal I operations, original selector,
source identity, receiver completeness, row-to-column geometry, the
eleven-support table, or the arbitrary-n conjecture. Those obligations
remain analytic. The main conjecture remains OPEN.

In particular, the graph supplies the two transparent inputs used in the
short scalar bound: one shared h_a+h_b+h_c<=1 for the actual deletion
matching, and the specified degree implications whenever one h is positive.
Neither the final 2/3 short bound nor the final 121/122 column bound is an
allowed hypothesis.

Reuse these UNCHANGED definitions by their full names:

```lean
Narayanan53CoreC4.Phi (x : ℝ) : ℝ
-- body: (2 / 3 : ℝ) + x / (2 * (x - 1))

Narayanan53CoreC4.typeBSlots
  {I : Type*} [DecidableEq I] (B : Fin 4 → Finset I) : Finset I
-- body: (Finset.univ : Finset (Fin 4)).biUnion B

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

Narayanan52MixedProfiles.missingSlack
  {I : Type*} [DecidableEq I]
  (U L : Finset I) (w : I → ℝ) : ℝ
-- body: rawMass (U \ L) w

Narayanan52MixedProfiles.gateSlack
  {I : Type*} [DecidableEq I]
  (L Q : Finset I) (w : I → ℝ) : ℝ
-- body: rawMass (L \ Q) w

Narayanan52MixedProfiles.normalSlack
  {I : Type*} [DecidableEq I]
  (Q : Finset I) (w W : I → ℝ) : ℝ
-- body: ∑ i ∈ Q, w i * (1 - 1 / W i)

Narayanan50CoupledRestoration.withdrawalFraction (H h : ℝ) : ℝ
-- body: if H = 0 then 0 else max 0 (H + h - 1) / H
```

`typeBSlots` is reused only as a generic union of four finite sets. Its
old R53 group interpretation or old normalizer is NOT imported into the
new receiver. No duplicate alias for Phi, finite sums, or withdrawal is
requested. Reuse `Narayanan52MixedProfiles.exact_slot_ledger` for the
full formal/legal/qualified accounting, and the existing R50 combined-row
restoration theorem for one source's finite loss sum.

The specific unchanged R52 `shared_missing_slot_repair` assumes a
per-direction coefficient ONE. It cannot directly encode the coefficients
two and three in the new (2,0,2) policy. Contract 2 below is the explicit
counted generalization; no claim of direct reuse of the narrower theorem
is made.

```lean
import Narayanan53CoreC4

namespace Narayanan54SharedCoreC4

open scoped BigOperators
```

## 1. Exact public definitions

All original missing-incidence subtractions below occur in Real. They
must not be replaced by truncated Nat subtraction. Nat parameters count
actual matching pairs, incidences, cross patterns, or the chord indicator.

### 1.1 Original gates and the literal (3,1,2) pool

```lean
noncomputable def mixedOriginalK (x : ℝ) (m a b : ℕ) : ℝ :=
  max 0 ((m : ℝ) -
    (4 * (m : ℝ) - (a : ℝ) - (b : ℝ)) / 3) /
      Narayanan53CoreC4.Phi x

noncomputable def zeroLossOriginalK (x : ℝ) (j : Fin 4) : ℝ :=
  if j = 0 then
    max 0 ((3 : ℝ) - 5 / 3) / Narayanan53CoreC4.Phi x
  else if j = 1 then
    max 0 ((3 : ℝ) - 6 / 3) / Narayanan53CoreC4.Phi x
  else if j = 2 then
    max 0 ((3 : ℝ) - 10 / 3) / Narayanan53CoreC4.Phi x
  else
    max 0 ((3 : ℝ) - 9 / 3) / Narayanan53CoreC4.Phi x

noncomputable def zeroLossNormalizer (x : ℝ) (j : Fin 4) : ℝ :=
  if j = 0 then
    3 / (2 * Narayanan53CoreC4.Phi x)
  else if j = 1 then
    4 / (3 * Narayanan53CoreC4.Phi x)
  else
    5 / (6 * Narayanan53CoreC4.Phi x)
```

The literal zero-loss groups are, respectively, removed blocks 68,78,7z,z6
in the actual pool with root 5, matching {49,10x_*}, and C4=(7,z,6,8).
Every group has two formal, structurally legal directions. Only group 0
passes its ORIGINAL gate. In particular group 1 has W>1 but K<1; the
contract must keep those two directions rejected.

### 1.2 Complete ordinary-root three-core C4 receiver

Write the actual C4 as (a,b,c,o), where a,b,c are core and o is ordinary;
the singleton is a different ordinary vertex. Let D be the all-core
remaining matching, of size m-1. The parameters da,db,dc are the degrees
into V(D), eta is the indicator of ac, and tab,tbc count cross patterns
on D. The four groups are fixed, in this order:

| j | Removed block | Reconstructed main triangle | Original qualification |
|---|---|---|---|
| 0 | ab | one core c, two ordinary vertices | always qualified |
| 1 | bc | one core a, two ordinary vertices | always qualified |
| 2 | co | two core a,b, one ordinary vertex | da+db+eta>=m+1 |
| 3 | oa | two core b,c, one ordinary vertex | db+dc+eta>=m+1 |

The complete W values are literal functions of these same parameters:

```lean
noncomputable def receiverOriginalK
    (x : ℝ) (m da db dc eta : ℕ) (j : Fin 4) : ℝ :=
  if j = 0 then
    ((m : ℝ) + (dc : ℝ) + 1 + (eta : ℝ)) /
      (3 * Narayanan53CoreC4.Phi x)
  else if j = 1 then
    ((m : ℝ) + (da : ℝ) + 1 + (eta : ℝ)) /
      (3 * Narayanan53CoreC4.Phi x)
  else if j = 2 then
    mixedOriginalK x m (da + eta + 1) (db + 2)
  else
    mixedOriginalK x m (db + 2) (dc + eta + 1)

noncomputable def receiverNormalizer
    (x : ℝ) (m da db dc eta tab tbc : ℕ) (j : Fin 4) : ℝ :=
  if j = 0 then
    ((m : ℝ) + (dc : ℝ) + 1 + (eta : ℝ)) /
      (3 * Narayanan53CoreC4.Phi x)
  else if j = 1 then
    ((m : ℝ) + (da : ℝ) + 1 + (eta : ℝ)) /
      (3 * Narayanan53CoreC4.Phi x)
  else if j = 2 then
    ((da : ℝ) + (db : ℝ) + (tab : ℝ) + 4 + 2 * (eta : ℝ)) /
      (6 * Narayanan53CoreC4.Phi x)
  else
    ((db : ℝ) + (dc : ℝ) + (tbc : ℝ) + 4 + 2 * (eta : ℝ)) /
      (6 * Narayanan53CoreC4.Phi x)

noncomputable def qualifiedShortSlots
    {I : Type*} [DecidableEq I]
    (K : Fin 4 → ℝ) (B : Fin 4 → Finset I) : Finset I := by
  classical
  exact ((Finset.univ : Finset (Fin 4)).filter
    (fun j => 1 ≤ K j)).biUnion B

noncomputable def receiverPairMass
    (m da db dc eta tab tbc : ℕ) (j : Fin 4) : ℝ :=
  if j = 0 then
    1 / (2 * ((m : ℝ) + (dc : ℝ) + 1 + (eta : ℝ)))
  else if j = 1 then
    1 / (2 * ((m : ℝ) + (da : ℝ) + 1 + (eta : ℝ)))
  else if j = 2 then
    if m + 1 ≤ da + db + eta then
      1 / ((da : ℝ) + (db : ℝ) + (tab : ℝ) + 4 + 2 * (eta : ℝ))
    else 0
  else
    if m + 1 ≤ db + dc + eta then
      1 / ((db : ℝ) + (dc : ℝ) + (tbc : ℝ) + 4 + 2 * (eta : ℝ))
    else 0

noncomputable def receiverIncrementFactor
    (eta : ℕ) (ha hb hc : ℝ) (j : Fin 4) : ℝ :=
  if j = 0 then 0
  else if j = 1 then 0
  else if j = 2 then hb + 2 * ha / (1 + (eta : ℝ))
  else hb + 2 * hc / (1 + (eta : ℝ))
```

`qualifiedShortSlots` uses the literal ORIGINAL K, rather than the
normalizer, in its filter. The subsequent theorem must prove that this
filter agrees with the integer gates in `receiverPairMass`. Formal group
cardinalities are not changed when a group is rejected. The pair masses
already sum BOTH original directions; no second factor of two may be
introduced in an increment or baseline.

### 1.3 Long-channel and common-column parameters

```lean
noncomputable def longK25 (x : ℝ) : ℝ :=
  6 * (3 * x - 28) / (7 * x - 4)

noncomputable def longAlpha6 (x : ℝ) : ℝ :=
  6 / (x - 19)

noncomputable def longK20 (x : ℝ) : ℝ :=
  6 * (3 * x - 23) / (7 * x - 4)

noncomputable def longAlpha5 (x : ℝ) : ℝ :=
  5 / (x - 16)

noncomputable def commonColumnBound (x : ℝ) : ℝ :=
  (2 / 3 : ℝ) +
    x * (x - 11) / (2 * (x - 16) * (3 * x - 23))

noncomputable def commonColumnMargin (x : ℝ) : ℝ :=
  (3 * x ^ 2 - 109 * x + 736) /
    (6 * (x - 16) * (3 * x - 23))
```

## 2. Counted missing slots: the complete (2,0,2) arithmetic

U is the complete formal direction set, L the legal subset, Q the
ORIGINAL-qualified subset, C all changed arrivals, and Z ONE shared set
of actual missing directions. All unchanged qualified directions remain
in Q with their own complete W. The coefficient c is any Nat, including
zero. The graph application uses c=2 with four missing directions or
c=3 with six; its unique wholly-core inverse block gives C.card<=2.

```lean
theorem counted_missing_slot_repair
    {I : Type*} [DecidableEq I]
    (U L Q C Z : Finset I) (w W δ : I → ℝ) (b : ℝ) (c : ℕ)
    (hLU : L ⊆ U) (hQL : Q ⊆ L) (hCQ : C ⊆ Q)
    (hZ : Z ⊆ U \ L)
    (hmass : Narayanan52MixedProfiles.rawMass U w = 1)
    (hw : ∀ i ∈ U, 0 ≤ w i)
    (hW : ∀ i ∈ Q, 1 ≤ W i)
    (hb : 0 ≤ b)
    (hCcard : C.card ≤ 2)
    (hZcard : 2 * c ≤ Z.card)
    (hconst : ∀ i ∈ C ∪ Z, w i = b)
    (hδ : ∀ i ∈ Q, 0 ≤ δ i)
    (hδoutside : ∀ i ∈ Q, i ∉ C → δ i = 0)
    (hδcap : ∀ i ∈ C, δ i ≤ (c : ℝ) * (w i / W i)) :
    Narayanan51ShiftedRoot.addedLoad Q δ ≤ 2 * (c : ℝ) * b ∧
    2 * (c : ℝ) * b ≤
      Narayanan52MixedProfiles.missingSlack U L w ∧
    Narayanan51ShiftedRoot.addedLoad Q δ ≤
      Narayanan52MixedProfiles.missingSlack U L w ∧
    1 - Narayanan51ShiftedRoot.normalizedLoad Q w W =
      Narayanan52MixedProfiles.missingSlack U L w +
      Narayanan52MixedProfiles.gateSlack L Q w +
      Narayanan52MixedProfiles.normalSlack Q w W ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q δ ≤ 1
```

Neither a final column bound nor an already summed increment bound is
assumed. Cardinality, per-direction caps and one actual Z must produce
the result. The last two conclusions reuse the full R52 ledger; there is
no additional W-1 account after normalization.

## 3. Literal original mixed-triangle admission

For a two-core/one-ordinary Q, a and b are the actual matching degrees.
This theorem concerns the ORIGINAL positive-part gate, not actual W.

```lean
theorem mixed_original_gate_nat
    (x : ℝ) (m a b : ℕ)
    (hx : 28 ≤ x) (hm : 3 ≤ m) :
    (1 ≤ mixedOriginalK x m a b ↔ m + 4 ≤ a + b)
```

The equivalence, Nat types and full positive-part definition are fixed.
A real relaxation or sufficient implication is not the same contract.

## 4. The literal (3,1,2) pool: complete K/W, long baseline and zero loss

Q is the complete original-qualified inverse set of one physical pool;
L is its complete qualified long subset. The four B groups are all eight
FORMAL short directions, including the six original-gate rejections.
The exact Q\L set is obtained from the literal original-K filter.

The hrawLong premise bounds raw mass of the COMPLETE qualified long
subset by its one formal long-circle budget. Each included long direction
has its own original K and complete W; its original admission is explicit.
The graph supplies the absence of other same-spectrum old traffic and
the exact four short formulas, not an assumed value of H.

```lean
theorem literal312_pool_no_withdrawal
    {I : Type*} [DecidableEq I]
    (Q L : Finset I) (B : Fin 4 → Finset I)
    (w K W : I → ℝ) (x : ℝ)
    (hx : 6 ≤ x)
    (hLQ : L ⊆ Q)
    (hshort : Q \ L = qualifiedShortSlots (zeroLossOriginalK x) B)
    (hdisjoint : ∀ j k : Fin 4, j ≠ k → Disjoint (B j) (B k))
    (hshortLong : Disjoint (Narayanan53CoreC4.typeBSlots B) L)
    (hcard : ∀ j : Fin 4, (B j).card = 2)
    (hw : ∀ i ∈ Q ∪ Narayanan53CoreC4.typeBSlots B, 0 ≤ w i)
    (hwshort : ∀ j : Fin 4, ∀ i ∈ B j,
      w i = 1 / (12 * Narayanan53CoreC4.Phi x))
    (hKshort : ∀ j : Fin 4, ∀ i ∈ B j, K i = zeroLossOriginalK x j)
    (hWshort : ∀ j : Fin 4, ∀ i ∈ B j, W i = zeroLossNormalizer x j)
    (hKlong : ∀ i ∈ L, 1 ≤ K i)
    (hWlong : ∀ i ∈ L, K i ≤ W i)
    (hrawLong : Narayanan52MixedProfiles.rawMass L w ≤
      x / (2 * (x - 1) * Narayanan53CoreC4.Phi x)) :
    (∀ j : Fin 4, (1 ≤ zeroLossOriginalK x j ↔ j = 0)) ∧
    1 < zeroLossOriginalK x 0 ∧
    zeroLossOriginalK x 0 < zeroLossNormalizer x 0 ∧
    zeroLossOriginalK x 1 < 1 ∧
    1 < zeroLossNormalizer x 1 ∧
    qualifiedShortSlots (zeroLossOriginalK x) B = B 0 ∧
    Q \ L = B 0 ∧
    Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W = (1 / 9 : ℝ) ∧
    Narayanan52MixedProfiles.rawMass (Narayanan53CoreC4.typeBSlots B) w =
      2 / (3 * Narayanan53CoreC4.Phi x) ∧
    Narayanan52MixedProfiles.rawMass
        (Narayanan53CoreC4.typeBSlots B \ Q) w =
      1 / (2 * Narayanan53CoreC4.Phi x) ∧
    Narayanan52MixedProfiles.normalSlack (Q \ L) w W =
      1 / (6 * Narayanan53CoreC4.Phi x) - (1 / 9 : ℝ) ∧
    (1 / 9 : ℝ) ≤ Narayanan51ShiftedRoot.normalizedLoad Q w W ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W ≤
      (1 / 9 : ℝ) + 3 * x / (7 * x - 4) ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W + (2 / 5 : ℝ) ≤
      1 - (19 * x - 88) / (45 * (7 * x - 4)) ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W + (2 / 5 : ℝ) ≤
      1 - (13 / 855 : ℝ) ∧
    Narayanan50CoupledRestoration.withdrawalFraction
      (Narayanan51ShiftedRoot.normalizedLoad Q w W) (2 / 5 : ℝ) = 0
```

Thus the exact two qualified short directions and six rejected directions
are derived, not a hypothesis `C_short=1/9`. The positive old occupation
and zero ACTUAL withdrawal are both conclusions. The uniform margin is
the real x=6 threshold value. The finite theorem allows arbitrary
heterogeneous qualified long normalizers and preserves all of them.

## 5. Original long gates and the real parameter certificate

The graph gives r<=25 when the retained C4 has at least two core vertices;
for a three-core C4 it gives r<=20. The exact application has ell=x-1.
The statements permit larger ell, but keep the literal original gate.
The complete original row theorem supplies W>=K separately.

```lean
theorem long_original_gate_25
    (x ell m r : ℝ)
    (hx : 28 ≤ x) (hell : x - 1 ≤ ell) (hm : 3 ≤ m)
    (hr0 : 0 ≤ r) (hr25 : r ≤ 25) :
    longK25 x ≤ max 0 (m - r / ell) / Narayanan53CoreC4.Phi x

theorem long_original_gate_20
    (x ell m r : ℝ)
    (hx : 28 ≤ x) (hell : x - 1 ≤ ell) (hm : 3 ≤ m)
    (hr0 : 0 ≤ r) (hr20 : r ≤ 20) :
    longK20 x ≤ max 0 (m - r / ell) / Narayanan53CoreC4.Phi x

theorem shared_core_parameter_certificate
    (x : ℝ) (hx : 28 ≤ x) :
    Narayanan53CoreC4.Phi x = (7 * x - 4) / (6 * (x - 1)) ∧
    (7 / 6 : ℝ) < Narayanan53CoreC4.Phi x ∧
    Narayanan53CoreC4.Phi x ≤ (32 / 27 : ℝ) ∧
    2 / (3 * Narayanan53CoreC4.Phi x) +
      x / (2 * (x - 1) * Narayanan53CoreC4.Phi x) = 1 ∧
    0 < x - 19 ∧
    0 < x - 16 ∧
    0 < 3 * x - 23 ∧
    0 ≤ longAlpha5 x ∧
    longAlpha5 x ≤ longAlpha6 x ∧
    1 < longK25 x ∧
    longK25 x ≤ longK20 x ∧
    longK25 x - (1 + longAlpha6 x) =
      ((x - 28) * (11 * x - 107) + 144) /
        ((7 * x - 4) * (x - 19)) ∧
    1 + longAlpha6 x ≤ longK25 x ∧
    1 + longAlpha5 x ≤ longK20 x ∧
    (x / (2 * (x - 1) * Narayanan53CoreC4.Phi x)) / longK20 x =
      x / (2 * (3 * x - 23)) ∧
    (1 + longAlpha5 x) * (x / (2 * (3 * x - 23))) =
      x * (x - 11) / (2 * (x - 16) * (3 * x - 23)) ∧
    1 - commonColumnBound x = commonColumnMargin x ∧
    (121 / 122 : ℝ) - commonColumnBound x =
      (x - 28) * (87 * x - 782) /
        (183 * (x - 16) * (3 * x - 23)) ∧
    (1 / 122 : ℝ) ≤ commonColumnMargin x ∧
    commonColumnBound x ≤ (121 / 122 : ℝ) ∧
    commonColumnBound x < 1
```

For k>=2, the graph's actual alpha_k is at most `longAlpha6`; the complete
W bound is at least `longK25`. The unchanged R52
`selective_normalization_repair` can therefore be instantiated on the
actual long subset to derive the per-direction raw cap, keeping all
unchanged directions. That is a genuine reuse of its existing hypotheses.
The stronger common-column estimate uses the three-core parameters and
does not assign a second independent account to the same long saving.

## 6. Exact four-group qualification and the 2/3 scalar theorem

The first contract binds the literal original gate to the discrete
qualification tests and the complete W values. The two one-core groups
are always admitted. A rejected two-core group contributes zero pair
mass even if its normalizer exceeds one.

```lean
theorem receiver_original_qualification
    (x : ℝ) (m da db dc eta tab tbc : ℕ)
    (hx : 28 ≤ x) (hm : 3 ≤ m) (heta : eta ≤ 1) :
    (∀ j : Fin 4,
      (1 ≤ receiverOriginalK x m da db dc eta j ↔
        j = 0 ∨ j = 1 ∨
        (j = 2 ∧ m + 1 ≤ da + db + eta) ∨
        (j = 3 ∧ m + 1 ≤ db + dc + eta))) ∧
    (∀ j : Fin 4,
      1 ≤ receiverOriginalK x m da db dc eta j →
        1 ≤ receiverNormalizer x m da db dc eta tab tbc j) ∧
    (∀ j : Fin 4,
      (if 1 ≤ receiverOriginalK x m da db dc eta j then
        2 * ((1 / (12 * Narayanan53CoreC4.Phi x)) /
          receiverNormalizer x m da db dc eta tab tbc j)
       else 0) = receiverPairMass m da db dc eta tab tbc j)

theorem receiver_short_scalar_bound
    (m da db dc eta tab tbc : ℕ) (ha hb hc : ℝ)
    (hm : 3 ≤ m) (heta : eta ≤ 1)
    (hha : 0 ≤ ha) (hhb : 0 ≤ hb) (hhc : 0 ≤ hc)
    (hshared : ha + hb + hc ≤ 1)
    (hgeomA : 0 < ha → da = 2 ∧ db ≤ 2)
    (hgeomB : 0 < hb → db = 2 ∧ da ≤ 2 ∧ dc ≤ 2)
    (hgeomC : 0 < hc → dc = 2 ∧ db ≤ 2) :
    (∀ j : Fin 4, 0 ≤ receiverPairMass m da db dc eta tab tbc j) ∧
    (∀ j : Fin 4, 0 ≤ receiverIncrementFactor eta ha hb hc j) ∧
    (∑ j : Fin 4,
      (1 + receiverIncrementFactor eta ha hb hc j) *
        receiverPairMass m da db dc eta tab tbc j) ≤ (2 / 3 : ℝ)
```

No positive-arrival existence premise is needed. The proof cases are
public mathematical content:

* If no qualified mixed pair has a positive h at either endpoint, its
  increment coefficient is zero. Each one-core pair mass is at most 1/8,
  and each qualified mixed pair mass is at most 1/8, so the entire sum is
  at most 1/2.
* If eta=0 and a qualified pair has a positive endpoint h, the degree
  implications and its literal gate force m=3 and both endpoint degrees
  to equal two. With both gates present the one-core terms sum to at most
  1/6 and the two mixed terms to at most 1/2, using the ONE hshared bound.
  With just one gate the bound is 7/12.
* If eta=1, the one-core sum is at most 1/5, and the qualified mixed
  terms sum to at most 4/9, giving 29/45.

The graph proves `hshared` and the three degree implications from its
fixed support/incidence tables. These assumptions are transparent local
data, not the desired final normalized-load inequality. No finite
enumeration of x, m, or numerical receiving-column maxima is a substitute
for the universally quantified scalar theorem.

## 7. One COMPLETE physical column with every short and long arrival

U is the full FORMAL inverse set. At this ordinary-root receiver all
formal directions are legal. L is the full actual long set; its original
gates all pass by the actual kappa bound. The eight short formal directions
are the pairwise-disjoint B groups. Their original-qualified subset is
selected by the literal `receiverOriginalK` filter, and Q is EXACTLY
the union of that subset and L.

K and W remain functions on actual directions. The four exact short
values are supplied even at rejected formal slots. The long K and W
may differ at every direction; W is only bounded below through that
direction's own original K. Their raw mass is the actual one-circle
budget, not a supplied normalized or final bound.

All actual arriving mixed increments are on groups 2 and 3 and satisfy
their full combined-row factors. Groups 0 and 1 have zero factors and
hence zero increment. Every arriving long direction is included in L
with its own alpha5 cap. The rejected formal directions get no increment.

```lean
theorem shared_core_complete_column
    {I : Type*} [DecidableEq I]
    (U Q L : Finset I) (B : Fin 4 → Finset I)
    (w K W δ : I → ℝ) (x : ℝ)
    (m da db dc eta tab tbc : ℕ) (ha hb hc : ℝ)
    (hx : 28 ≤ x) (hm : 3 ≤ m) (heta : eta ≤ 1)
    (hha : 0 ≤ ha) (hhb : 0 ≤ hb) (hhc : 0 ≤ hc)
    (hshared : ha + hb + hc ≤ 1)
    (hgeomA : 0 < ha → da = 2 ∧ db ≤ 2)
    (hgeomB : 0 < hb → db = 2 ∧ da ≤ 2 ∧ dc ≤ 2)
    (hgeomC : 0 < hc → dc = 2 ∧ db ≤ 2)
    (hformal : U = Narayanan53CoreC4.typeBSlots B ∪ L)
    (hqualified : Q =
      qualifiedShortSlots (receiverOriginalK x m da db dc eta) B ∪ L)
    (hshortLong : Disjoint (Narayanan53CoreC4.typeBSlots B) L)
    (hdisjoint : ∀ j k : Fin 4, j ≠ k → Disjoint (B j) (B k))
    (hcard : ∀ j : Fin 4, (B j).card = 2)
    (hw : ∀ i ∈ U, 0 ≤ w i)
    (hwshort : ∀ j : Fin 4, ∀ i ∈ B j,
      w i = 1 / (12 * Narayanan53CoreC4.Phi x))
    (hKshort : ∀ j : Fin 4, ∀ i ∈ B j,
      K i = receiverOriginalK x m da db dc eta j)
    (hWshort : ∀ j : Fin 4, ∀ i ∈ B j,
      W i = receiverNormalizer x m da db dc eta tab tbc j)
    (hKlong : ∀ i ∈ L, longK20 x ≤ K i)
    (hWlong : ∀ i ∈ L, K i ≤ W i)
    (hrawLong : Narayanan52MixedProfiles.rawMass L w =
      x / (2 * (x - 1) * Narayanan53CoreC4.Phi x))
    (hδ : ∀ i ∈ U, 0 ≤ δ i)
    (hδoutside : ∀ i ∈ U, i ∉ Q → δ i = 0)
    (hδshort : ∀ j : Fin 4, ∀ i ∈ B j, i ∈ Q →
      δ i ≤ receiverIncrementFactor eta ha hb hc j * (w i / W i))
    (hδlong : ∀ i ∈ L, δ i ≤ longAlpha5 x * (w i / W i)) :
    Q ⊆ U ∧
    (∀ i ∈ U, (i ∈ Q ↔ 1 ≤ K i)) ∧
    (∀ i ∈ Q, 1 ≤ W i) ∧
    Narayanan52MixedProfiles.rawMass (Narayanan53CoreC4.typeBSlots B) w =
      2 / (3 * Narayanan53CoreC4.Phi x) ∧
    Narayanan52MixedProfiles.rawMass U w = 1 ∧
    Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W =
      (∑ j : Fin 4, receiverPairMass m da db dc eta tab tbc j) ∧
    Narayanan51ShiftedRoot.addedLoad (Q \ L) δ ≤
      (∑ j : Fin 4,
        receiverIncrementFactor eta ha hb hc j *
          receiverPairMass m da db dc eta tab tbc j) ∧
    Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W +
        Narayanan51ShiftedRoot.addedLoad (Q \ L) δ ≤ (2 / 3 : ℝ) ∧
    Narayanan51ShiftedRoot.normalizedLoad L w W ≤
      x / (2 * (3 * x - 23)) ∧
    Narayanan51ShiftedRoot.addedLoad L δ ≤
      longAlpha5 x * Narayanan51ShiftedRoot.normalizedLoad L w W ∧
    Narayanan51ShiftedRoot.normalizedLoad L w W +
        Narayanan51ShiftedRoot.addedLoad L δ ≤
      x * (x - 11) / (2 * (x - 16) * (3 * x - 23)) ∧
    1 - Narayanan51ShiftedRoot.normalizedLoad Q w W =
      Narayanan52MixedProfiles.gateSlack U Q w +
      Narayanan52MixedProfiles.normalSlack (Q \ L) w W +
      Narayanan52MixedProfiles.normalSlack L w W ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q δ ≤ commonColumnBound x ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q δ ≤ (121 / 122 : ℝ) ∧
    Narayanan51ShiftedRoot.addedLoad Q δ + (1 / 122 : ℝ) ≤
      Narayanan52MixedProfiles.gateSlack U Q w +
      Narayanan52MixedProfiles.normalSlack (Q \ L) w W +
      Narayanan52MixedProfiles.normalSlack L w W ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q δ < 1
```

The raw short mass and complete formal raw mass ONE are CONCLUSIONS,
derived from the four card-two groups, literal weights, actual long raw
mass, and Phi. The original-qualified equivalence is likewise a conclusion
for every formal slot. Q is not an arbitrarily chosen favorable subset.

The full ledger has S0=0 because every formal direction here is legal.
All rejected short groups contribute to `gateSlack U Q w`; all unchanged
qualified short directions contribute to their own `normalSlack`; and
ALL long directions retain heterogeneous actual W. The final reserve is
one bound on that single sum. No separate short or long capacity is issued
to a pool, source label, or alternative description of the same direction.

The raw-long equality is appropriate here: an ordinary singleton makes
all actual long inverse blocks legal, the original kappa bound makes all
their directions qualified, and the actual R21 count gives their full
raw circle mass. Unlike the zero-loss pool in section 4, this column has
no omitted or structurally missing long directions. The algebra still
permits arbitrary nonnegative weights with this exact total, which is
more general than requiring every actual long weight to equal we.

```lean
end Narayanan54SharedCoreC4
```

## 8. Required scope of review and later verification

Review should approve or correct the exact FOURTEEN definition bodies and
NINE complete signatures above before an independent verifier freezes
their own typed wrappers. Any changed binder, gate, cardinality, group
index, literal denominator, subset condition, or conclusion requires a
new approval tied to the new bytes. Omitting the unchanged short groups,
filtering by W instead of K, replacing heterogeneous W by a chosen common
value, or assuming either final capacity inequality is not this contract.

No implementation, proof tactics, verifier package, or hidden check is
part of this proposal. An implementer must not weaken the contract to
obtain compilation. No sorry/admit, additional axiom, native-decide
shortcut, graph-order sweep, or finite-length substitution is authorized.
Actual local and CI execution must later be reported against their real
source bytes and commit, without upgrading a mathematical or syntax-only
review to an execution claim.

The graph-to-contract obligations remain explicit:

* For (2,0,2), one globally chosen actual q supplies four legal nonpool
  exits, at most two actual arriving directions, and four or six missing
  slots. These facts and the coefficients c<=2/c<=3 are analytic inputs
  to the counted-missing theorem.
* For (3,1,2), the fixed-core classification identifies the single
  qualified pool geometry. Its literal eight-slot formulas and the actual
  aggregate h=2/5 are analytic inputs to the zero-loss theorem.
* For (2,1,1), the legal ordinary-root exit set, combined loss over both
  actual core roots, exact C4 block inventory, shared root-allocation
  bound and external-degree facts are analytic inputs to the four-group
  scalar and complete-column theorems.
* For long rows, the actual core partition bounds r<=25/r<=20 and the
  actual ordinary-good-root exit counts are analytic inputs to the
  original-gate and alpha comparisons. All same-column arrivals remain
  in one finite sum.

These are finite scalar/weight certificates for a separately proved
graph construction. They do not certify `Narayanan01.Conjecture`, all
negative sources, or any larger graph domain on their own.
