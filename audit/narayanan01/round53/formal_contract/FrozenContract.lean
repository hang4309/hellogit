import Narayanan53CoreC4
import IndependentDefinitions

/-!
Independent exact-definition checks and COMPLETE public theorem-type wrappers.
Prepared from approved public specification SHA256
7bdbb7b6457d5943c68984f9e855c16f2b53b36c2606e0e19ba08c8ec58a205d
before the production module existed and before implementation exposure.
Preserve this original file after the freeze, including any genuine failure.
-/

namespace Narayanan53IndependentAudit

open scoped BigOperators

theorem Phi_rfl (x : ℝ) :
    Narayanan53CoreC4.Phi x = Narayanan53IndependentSpec.Phi x := rfl

theorem typeBOriginalK_rfl (x : ℝ) (m d : ℕ) :
    Narayanan53CoreC4.typeBOriginalK x m d =
      Narayanan53IndependentSpec.typeBOriginalK x m d := rfl

theorem typeBNormalizer_rfl (x : ℝ) (m d t : ℕ) (j : Fin 4) :
    Narayanan53CoreC4.typeBNormalizer x m d t j =
      Narayanan53IndependentSpec.typeBNormalizer x m d t j := rfl

theorem typeBSlots_rfl {I : Type*} [DecidableEq I]
    (B : Fin 4 → Finset I) :
    Narayanan53CoreC4.typeBSlots B =
      Narayanan53IndependentSpec.typeBSlots B := rfl

theorem typeBShortBaseline_rfl (m d t : ℕ) :
    Narayanan53CoreC4.typeBShortBaseline m d t =
      Narayanan53IndependentSpec.typeBShortBaseline m d t := rfl

theorem actualLongK_rfl (x : ℝ) :
    Narayanan53CoreC4.actualLongK x = Narayanan53IndependentSpec.actualLongK x := rfl

theorem ordinaryAlpha_rfl (x : ℝ) :
    Narayanan53CoreC4.ordinaryAlpha x =
      Narayanan53IndependentSpec.ordinaryAlpha x := rfl

theorem completeColumnBound_rfl (x : ℝ) :
    Narayanan53CoreC4.completeColumnBound x =
      Narayanan53IndependentSpec.completeColumnBound x := rfl

theorem completeColumnMargin_rfl (x : ℝ) :
    Narayanan53CoreC4.completeColumnMargin x =
      Narayanan53IndependentSpec.completeColumnMargin x := rfl

theorem typeB_original_gate_nat_contract
    (x : ℝ) (m d : ℕ)
    (hx : 28 ≤ x)
    (hm : 3 ≤ m) :
    (1 ≤ Narayanan53IndependentSpec.typeBOriginalK x m d ↔ m - 2 ≤ d) :=
  Narayanan53CoreC4.typeB_original_gate_nat x m d hx hm

theorem typeB_complete_column_contract
    {I : Type*} [DecidableEq I]
    (Q : Finset I) (B : Fin 4 → Finset I)
    (w W δ : I → ℝ) (x : ℝ) (m d t : ℕ)
    (hx : 28 ≤ x)
    (hm : 3 ≤ m)
    (hgate : 1 ≤ Narayanan53IndependentSpec.typeBOriginalK x m d)
    (hsub : ∀ j : Fin 4, B j ⊆ Q)
    (hdisjoint : ∀ j k : Fin 4, j ≠ k → Disjoint (B j) (B k))
    (hcard : ∀ j : Fin 4, (B j).card = 2)
    (hw : ∀ i ∈ Q, 0 ≤ w i)
    (hwshort : ∀ j : Fin 4, ∀ i ∈ B j,
      w i = 1 / (12 * Narayanan53IndependentSpec.Phi x))
    (hWshort : ∀ j : Fin 4, ∀ i ∈ B j,
      W i = Narayanan53IndependentSpec.typeBNormalizer x m d t j)
    (hWrest : ∀ i ∈ Q \ Narayanan53IndependentSpec.typeBSlots B, 1 ≤ W i)
    (hrawrest :
      Narayanan52MixedProfiles.rawMass (Q \ Narayanan53IndependentSpec.typeBSlots B) w ≤
        x / (2 * (x - 1) * Narayanan53IndependentSpec.Phi x))
    (hδ : ∀ i ∈ Q, 0 ≤ δ i)
    (hδzero : ∀ i ∈ Q, i ∉ B 0 → δ i = 0)
    (hδcap : ∀ i ∈ B 0, δ i ≤ 2 * (w i / W i)) :
    Narayanan51ShiftedRoot.normalizedLoad (Narayanan53IndependentSpec.typeBSlots B) w W =
      Narayanan53IndependentSpec.typeBShortBaseline m d t ∧
    Narayanan52MixedProfiles.rawMass (Narayanan53IndependentSpec.typeBSlots B) w =
      2 / (3 * Narayanan53IndependentSpec.Phi x) ∧
    Narayanan51ShiftedRoot.normalizedLoad (Narayanan53IndependentSpec.typeBSlots B) w W ≤
      (9 / 28 : ℝ) ∧
    Narayanan51ShiftedRoot.addedLoad Q δ ≤
      2 / ((d : ℝ) + (t : ℝ) + 8) ∧
    Narayanan51ShiftedRoot.normalizedLoad (Narayanan53IndependentSpec.typeBSlots B) w W +
        Narayanan51ShiftedRoot.addedLoad Q δ ≤
      (137 / 252 : ℝ) ∧
    Narayanan51ShiftedRoot.normalizedLoad (Narayanan53IndependentSpec.typeBSlots B) w W +
        Narayanan51ShiftedRoot.addedLoad Q δ ≤
      Narayanan52MixedProfiles.rawMass (Narayanan53IndependentSpec.typeBSlots B) w -
        (19 / 1008 : ℝ) ∧
    Narayanan51ShiftedRoot.addedLoad Q δ ≤
      Narayanan52MixedProfiles.normalSlack (Narayanan53IndependentSpec.typeBSlots B) w W -
        (19 / 1008 : ℝ) ∧
    Narayanan52MixedProfiles.rawMass Q w ≤ 1 ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q δ ≤
      1 - (19 / 1008 : ℝ) :=
  Narayanan53CoreC4.typeB_complete_column Q B w W δ x m d t
    hx hm hgate hsub hdisjoint hcard hw hwshort hWshort hWrest hrawrest hδ hδzero hδcap

theorem one_core_long_original_gate_contract
    (x ell m r : ℝ)
    (hx : 28 ≤ x)
    (hell : x - 1 ≤ ell)
    (hm : 3 ≤ m)
    (hr0 : 0 ≤ r)
    (hr30 : r ≤ 30) :
    Narayanan53IndependentSpec.actualLongK x ≤
      max 0 (m - r / ell) / Narayanan53IndependentSpec.Phi x :=
  Narayanan53CoreC4.one_core_long_original_gate x ell m r hx hell hm hr0 hr30

theorem one_core_parameter_certificate_contract
    (x : ℝ) (hx : 28 ≤ x) :
    Narayanan53IndependentSpec.Phi x = (7 * x - 4) / (6 * (x - 1)) ∧
    (7 / 6 : ℝ) < Narayanan53IndependentSpec.Phi x ∧
    Narayanan53IndependentSpec.Phi x ≤ (32 / 27 : ℝ) ∧
    0 < x - 22 ∧
    0 < x - 11 ∧
    1 < Narayanan53IndependentSpec.actualLongK x ∧
    0 ≤ Narayanan53IndependentSpec.ordinaryAlpha x ∧
    1 - Narayanan53IndependentSpec.completeColumnBound x =
      Narayanan53IndependentSpec.completeColumnMargin x ∧
    (77 / 85 : ℝ) - Narayanan53IndependentSpec.completeColumnBound x =
      (x - 28) * (131 * x - 1573) /
        (306 * (x - 22) * (x - 11)) ∧
    (8 / 85 : ℝ) ≤ Narayanan53IndependentSpec.completeColumnMargin x ∧
    Narayanan53IndependentSpec.completeColumnBound x ≤ (77 / 85 : ℝ) ∧
    Narayanan53IndependentSpec.completeColumnBound x < 1 :=
  Narayanan53CoreC4.one_core_parameter_certificate x hx

theorem one_core_complete_column_contract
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
    (hwshort : ∀ i ∈ Q \ L,
      w i = 1 / (12 * Narayanan53IndependentSpec.Phi x))
    (hWOrd : ∀ i ∈ SOrd, W i = m / Narayanan53IndependentSpec.Phi x)
    (hWCore : ∀ i ∈ SCore, W i = (3 * m - r) / (3 * Narayanan53IndependentSpec.Phi x))
    (hWLong : ∀ i ∈ L, Narayanan53IndependentSpec.actualLongK x ≤ W i)
    (hrawLong : Narayanan52MixedProfiles.rawMass L w ≤
      x / (2 * (x - 1) * Narayanan53IndependentSpec.Phi x))
    (hδ : ∀ i ∈ Q, 0 ≤ δ i)
    (hδzero : ∀ i ∈ Q, i ∉ L → δ i = 0)
    (hδcap : ∀ i ∈ L,
      δ i ≤ Narayanan53IndependentSpec.ordinaryAlpha x * (w i / W i)) :
    Narayanan51ShiftedRoot.normalizedLoad SOrd w W =
      1 / (3 * m) ∧
    Narayanan51ShiftedRoot.normalizedLoad SCore w W =
      1 / (3 * m - r) ∧
    Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W =
      1 / (3 * m) + 1 / (3 * m - r) ∧
    Narayanan51ShiftedRoot.normalizedLoad (Q \ L) w W ≤
      (14 / 45 : ℝ) ∧
    Narayanan52MixedProfiles.rawMass (Q \ L) w =
      2 / (3 * Narayanan53IndependentSpec.Phi x) ∧
    Narayanan51ShiftedRoot.normalizedLoad L w W ≤
      x / (6 * (x - 11)) ∧
    Narayanan51ShiftedRoot.addedLoad Q δ ≤
      Narayanan53IndependentSpec.ordinaryAlpha x *
        Narayanan51ShiftedRoot.normalizedLoad L w W ∧
    Narayanan52MixedProfiles.rawMass Q w ≤ 1 ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q δ ≤
      Narayanan53IndependentSpec.completeColumnBound x ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q δ ≤
      (77 / 85 : ℝ) ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q δ < 1 :=
  Narayanan53CoreC4.one_core_complete_column Q L SOrd SCore w W δ x m r
    hx hm hr0 hrmax hLQ hshort hshortdisjoint hcardOrd hcardCore hw hwshort
    hWOrd hWCore hWLong hrawLong hδ hδzero hδcap

end Narayanan53IndependentAudit

-- Exact implementation/independent definition bodies, every declaration type,
-- and every closure are appended from the explicit pre-implementation manifest.

#print Narayanan53CoreC4.Phi
#print Narayanan53CoreC4.typeBOriginalK
#print Narayanan53CoreC4.typeBNormalizer
#print Narayanan53CoreC4.typeBSlots
#print Narayanan53CoreC4.typeBShortBaseline
#print Narayanan53CoreC4.actualLongK
#print Narayanan53CoreC4.ordinaryAlpha
#print Narayanan53CoreC4.completeColumnBound
#print Narayanan53CoreC4.completeColumnMargin
#print Narayanan53IndependentSpec.Phi
#print Narayanan53IndependentSpec.typeBOriginalK
#print Narayanan53IndependentSpec.typeBNormalizer
#print Narayanan53IndependentSpec.typeBSlots
#print Narayanan53IndependentSpec.typeBShortBaseline
#print Narayanan53IndependentSpec.actualLongK
#print Narayanan53IndependentSpec.ordinaryAlpha
#print Narayanan53IndependentSpec.completeColumnBound
#print Narayanan53IndependentSpec.completeColumnMargin

#check Narayanan53CoreC4.Phi
#check Narayanan53CoreC4.typeBOriginalK
#check Narayanan53CoreC4.typeBNormalizer
#check Narayanan53CoreC4.typeBSlots
#check Narayanan53CoreC4.typeBShortBaseline
#check Narayanan53CoreC4.actualLongK
#check Narayanan53CoreC4.ordinaryAlpha
#check Narayanan53CoreC4.completeColumnBound
#check Narayanan53CoreC4.completeColumnMargin
#check Narayanan53CoreC4.typeB_original_gate_nat
#check Narayanan53CoreC4.typeB_complete_column
#check Narayanan53CoreC4.one_core_long_original_gate
#check Narayanan53CoreC4.one_core_parameter_certificate
#check Narayanan53CoreC4.one_core_complete_column
#check Narayanan53IndependentSpec.Phi
#check Narayanan53IndependentSpec.typeBOriginalK
#check Narayanan53IndependentSpec.typeBNormalizer
#check Narayanan53IndependentSpec.typeBSlots
#check Narayanan53IndependentSpec.typeBShortBaseline
#check Narayanan53IndependentSpec.actualLongK
#check Narayanan53IndependentSpec.ordinaryAlpha
#check Narayanan53IndependentSpec.completeColumnBound
#check Narayanan53IndependentSpec.completeColumnMargin
#check Narayanan53IndependentAudit.Phi_rfl
#check Narayanan53IndependentAudit.typeBOriginalK_rfl
#check Narayanan53IndependentAudit.typeBNormalizer_rfl
#check Narayanan53IndependentAudit.typeBSlots_rfl
#check Narayanan53IndependentAudit.typeBShortBaseline_rfl
#check Narayanan53IndependentAudit.actualLongK_rfl
#check Narayanan53IndependentAudit.ordinaryAlpha_rfl
#check Narayanan53IndependentAudit.completeColumnBound_rfl
#check Narayanan53IndependentAudit.completeColumnMargin_rfl
#check Narayanan53IndependentAudit.typeB_original_gate_nat_contract
#check Narayanan53IndependentAudit.typeB_complete_column_contract
#check Narayanan53IndependentAudit.one_core_long_original_gate_contract
#check Narayanan53IndependentAudit.one_core_parameter_certificate_contract
#check Narayanan53IndependentAudit.one_core_complete_column_contract

#print axioms Narayanan53CoreC4.Phi
#print axioms Narayanan53CoreC4.typeBOriginalK
#print axioms Narayanan53CoreC4.typeBNormalizer
#print axioms Narayanan53CoreC4.typeBSlots
#print axioms Narayanan53CoreC4.typeBShortBaseline
#print axioms Narayanan53CoreC4.actualLongK
#print axioms Narayanan53CoreC4.ordinaryAlpha
#print axioms Narayanan53CoreC4.completeColumnBound
#print axioms Narayanan53CoreC4.completeColumnMargin
#print axioms Narayanan53CoreC4.typeB_original_gate_nat
#print axioms Narayanan53CoreC4.typeB_complete_column
#print axioms Narayanan53CoreC4.one_core_long_original_gate
#print axioms Narayanan53CoreC4.one_core_parameter_certificate
#print axioms Narayanan53CoreC4.one_core_complete_column
#print axioms Narayanan53IndependentSpec.Phi
#print axioms Narayanan53IndependentSpec.typeBOriginalK
#print axioms Narayanan53IndependentSpec.typeBNormalizer
#print axioms Narayanan53IndependentSpec.typeBSlots
#print axioms Narayanan53IndependentSpec.typeBShortBaseline
#print axioms Narayanan53IndependentSpec.actualLongK
#print axioms Narayanan53IndependentSpec.ordinaryAlpha
#print axioms Narayanan53IndependentSpec.completeColumnBound
#print axioms Narayanan53IndependentSpec.completeColumnMargin
#print axioms Narayanan53IndependentAudit.Phi_rfl
#print axioms Narayanan53IndependentAudit.typeBOriginalK_rfl
#print axioms Narayanan53IndependentAudit.typeBNormalizer_rfl
#print axioms Narayanan53IndependentAudit.typeBSlots_rfl
#print axioms Narayanan53IndependentAudit.typeBShortBaseline_rfl
#print axioms Narayanan53IndependentAudit.actualLongK_rfl
#print axioms Narayanan53IndependentAudit.ordinaryAlpha_rfl
#print axioms Narayanan53IndependentAudit.completeColumnBound_rfl
#print axioms Narayanan53IndependentAudit.completeColumnMargin_rfl
#print axioms Narayanan53IndependentAudit.typeB_original_gate_nat_contract
#print axioms Narayanan53IndependentAudit.typeB_complete_column_contract
#print axioms Narayanan53IndependentAudit.one_core_long_original_gate_contract
#print axioms Narayanan53IndependentAudit.one_core_parameter_certificate_contract
#print axioms Narayanan53IndependentAudit.one_core_complete_column_contract
