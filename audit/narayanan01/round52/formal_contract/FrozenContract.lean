import Narayanan52MixedProfiles
import IndependentDefinitions

/-!
Independent exact-definition checks and complete theorem-type wrappers.
Prepared only from public specification SHA256
4bd8c7f1f1496bde432d8db43a9b3bcfaba60f415a91a4688b85ee5f55b718cc,
before reading any implementation. Preserve this original file after freeze.
-/

namespace Narayanan52IndependentAudit

open scoped BigOperators

theorem rawMass_rfl {I : Type*} [DecidableEq I]
    (U : Finset I) (w : I → ℝ) :
    Narayanan52MixedProfiles.rawMass U w =
      Narayanan52IndependentSpec.rawMass U w := rfl

theorem missingSlack_rfl {I : Type*} [DecidableEq I]
    (U L : Finset I) (w : I → ℝ) :
    Narayanan52MixedProfiles.missingSlack U L w =
      Narayanan52IndependentSpec.missingSlack U L w := rfl

theorem gateSlack_rfl {I : Type*} [DecidableEq I]
    (L Q : Finset I) (w : I → ℝ) :
    Narayanan52MixedProfiles.gateSlack L Q w =
      Narayanan52IndependentSpec.gateSlack L Q w := rfl

theorem normalSlack_rfl {I : Type*} [DecidableEq I]
    (Q : Finset I) (w W : I → ℝ) :
    Narayanan52MixedProfiles.normalSlack Q w W =
      Narayanan52IndependentSpec.normalSlack Q w W := rfl

theorem mixedK_rfl (x : ℝ) :
    Narayanan52MixedProfiles.mixedK x =
      Narayanan52IndependentSpec.mixedK x := rfl

theorem ordinaryAlpha_rfl (x : ℝ) :
    Narayanan52MixedProfiles.ordinaryAlpha x =
      Narayanan52IndependentSpec.ordinaryAlpha x := rfl

theorem mixedMargin_rfl (x : ℝ) :
    Narayanan52MixedProfiles.mixedMargin x =
      Narayanan52IndependentSpec.mixedMargin x := rfl

theorem twoCircleK_rfl (x : ℝ) :
    Narayanan52MixedProfiles.twoCircleK x =
      Narayanan52IndependentSpec.twoCircleK x := rfl

theorem twoCircleMargin_rfl (x : ℝ) :
    Narayanan52MixedProfiles.twoCircleMargin x =
      Narayanan52IndependentSpec.twoCircleMargin x := rfl

theorem twoCircleFullBound_rfl (x : ℝ) :
    Narayanan52MixedProfiles.twoCircleFullBound x =
      Narayanan52IndependentSpec.twoCircleFullBound x := rfl

theorem twoCircleFullMargin_rfl (x : ℝ) :
    Narayanan52MixedProfiles.twoCircleFullMargin x =
      Narayanan52IndependentSpec.twoCircleFullMargin x := rfl

theorem exact_slot_ledger_contract {I : Type*} [DecidableEq I]
    (U L Q : Finset I) (w W : I → ℝ)
    (hLU : L ⊆ U) (hQL : Q ⊆ L)
    (hmass : Narayanan52IndependentSpec.rawMass U w = 1)
    (hw : ∀ i ∈ U, 0 ≤ w i)
    (hW : ∀ i ∈ Q, 1 ≤ W i) :
    1 - Narayanan51ShiftedRoot.normalizedLoad Q w W =
      Narayanan52IndependentSpec.missingSlack U L w +
        Narayanan52IndependentSpec.gateSlack L Q w +
        Narayanan52IndependentSpec.normalSlack Q w W ∧
    0 ≤ Narayanan52IndependentSpec.missingSlack U L w ∧
    0 ≤ Narayanan52IndependentSpec.gateSlack L Q w ∧
    0 ≤ Narayanan52IndependentSpec.normalSlack Q w W ∧
    0 ≤ Narayanan51ShiftedRoot.normalizedLoad Q w W ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W ≤ 1 :=
  Narayanan52MixedProfiles.exact_slot_ledger U L Q w W hLU hQL hmass hw hW

theorem selective_normalization_repair_contract {I : Type*} [DecidableEq I]
    (U L Q C : Finset I) (w W d : I → ℝ) (a k : ℝ)
    (hLU : L ⊆ U) (hQL : Q ⊆ L) (hCQ : C ⊆ Q)
    (hmass : Narayanan52IndependentSpec.rawMass U w = 1)
    (hw : ∀ i ∈ U, 0 ≤ w i)
    (hW : ∀ i ∈ Q, 1 ≤ W i)
    (ha : 0 ≤ a) (hak : 1 + a ≤ k)
    (hWC : ∀ i ∈ C, k ≤ W i)
    (hd : ∀ i ∈ Q, 0 ≤ d i)
    (houtside : ∀ i ∈ Q, i ∉ C → d i = 0)
    (hbound : ∀ i ∈ C, d i ≤ a * (w i / W i)) :
    (∀ i ∈ Q, w i / W i + d i ≤ w i) ∧
    Narayanan51ShiftedRoot.addedLoad Q d ≤
      Narayanan52IndependentSpec.normalSlack Q w W ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q d ≤
      1 - (1 - (1 + a) / k) * Narayanan52IndependentSpec.rawMass C w ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
      Narayanan51ShiftedRoot.addedLoad Q d ≤ 1 :=
  Narayanan52MixedProfiles.selective_normalization_repair U L Q C w W d a k
    hLU hQL hCQ hmass hw hW ha hak hWC hd houtside hbound

theorem shared_missing_slot_repair_contract {I : Type*} [DecidableEq I]
    (U L Q C Z : Finset I) (w W d : I → ℝ) (c : ℝ)
    (hLU : L ⊆ U) (hQL : Q ⊆ L) (hCQ : C ⊆ Q)
    (hZ : Z ⊆ U \ L)
    (hmass : Narayanan52IndependentSpec.rawMass U w = 1)
    (hw : ∀ i ∈ U, 0 ≤ w i)
    (hW : ∀ i ∈ Q, 1 ≤ W i)
    (hc : 0 ≤ c) (hCcard : C.card ≤ 2) (hZcard : 4 ≤ Z.card)
    (hweights : ∀ i ∈ C ∪ Z, w i = c)
    (hd : ∀ i ∈ Q, 0 ≤ d i)
    (houtside : ∀ i ∈ Q, i ∉ C → d i = 0)
    (hbound : ∀ i ∈ C, d i ≤ w i / W i) :
    Narayanan51ShiftedRoot.addedLoad Q d ≤ 2 * c ∧
    4 * c ≤ Narayanan52IndependentSpec.missingSlack U L w ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
      Narayanan51ShiftedRoot.addedLoad Q d ≤ 1 - 2 * c :=
  Narayanan52MixedProfiles.shared_missing_slot_repair U L Q C Z w W d c
    hLU hQL hCQ hZ hmass hw hW hc hCcard hZcard hweights hd houtside hbound

theorem short_gate_exclusion_contract (A r : ℝ)
    (hA : 8 / 3 < A) (hr : 2 ≤ r) :
    max 0 (3 - r / 3) / A < 7 / 8 :=
  Narayanan52MixedProfiles.short_gate_exclusion A r hA hr

theorem mixed_original_gate_contract (x ell m r A : ℝ)
    (hx : 190 ≤ x) (hell : x - 1 ≤ ell) (hm : 3 ≤ m)
    (hr0 : 0 ≤ r) (hr36 : r ≤ 36) (hA0 : 0 < A)
    (hA : A ≤ (8 * x - 2) / (3 * (x - 1))) :
    Narayanan52IndependentSpec.mixedK x ≤ max 0 (m - r / ell) / A :=
  Narayanan52MixedProfiles.mixed_original_gate x ell m r A
    hx hell hm hr0 hr36 hA0 hA

theorem mixed_parameter_certificate_contract (x : ℝ) (hx : 190 ≤ x) :
    0 < x - 25 ∧
    1 < Narayanan52IndependentSpec.mixedK x ∧
    0 ≤ Narayanan52IndependentSpec.ordinaryAlpha x ∧
    0 < Narayanan52IndependentSpec.mixedMargin x ∧
    1 - (1 + Narayanan52IndependentSpec.ordinaryAlpha x) /
        Narayanan52IndependentSpec.mixedK x =
      Narayanan52IndependentSpec.mixedMargin x ∧
    1 + Narayanan52IndependentSpec.ordinaryAlpha x <
      Narayanan52IndependentSpec.mixedK x :=
  Narayanan52MixedProfiles.mixed_parameter_certificate x hx

theorem two_circle_original_gate_contract (x ell m r A : ℝ)
    (hx : 30 ≤ x) (hell : x - 1 ≤ ell) (hm : 3 ≤ m)
    (hr0 : 0 ≤ r) (hr36 : r ≤ 36) (hA0 : 0 < A)
    (hA : A ≤ (7 * x - 4) / (6 * (x - 1))) :
    Narayanan52IndependentSpec.twoCircleK x ≤ max 0 (m - r / ell) / A :=
  Narayanan52MixedProfiles.two_circle_original_gate x ell m r A
    hx hell hm hr0 hr36 hA0 hA

theorem two_circle_parameter_certificate_contract (x : ℝ) (hx : 38 ≤ x) :
    0 < x - 25 ∧
    1 < Narayanan52IndependentSpec.twoCircleK x ∧
    0 ≤ Narayanan52IndependentSpec.ordinaryAlpha x ∧
    0 < Narayanan52IndependentSpec.twoCircleMargin x ∧
    1 - (1 + Narayanan52IndependentSpec.ordinaryAlpha x) /
        Narayanan52IndependentSpec.twoCircleK x =
      Narayanan52IndependentSpec.twoCircleMargin x ∧
    1 + Narayanan52IndependentSpec.ordinaryAlpha x <
      Narayanan52IndependentSpec.twoCircleK x :=
  Narayanan52MixedProfiles.two_circle_parameter_certificate x hx

theorem threshold_values_contract :
    Narayanan52IndependentSpec.mixedK 190 = (531 / 506 : ℝ) ∧
    Narayanan52IndependentSpec.ordinaryAlpha 190 = (8 / 165 : ℝ) ∧
    Narayanan52IndependentSpec.mixedMargin 190 = (77 / 87615 : ℝ) ∧
    Narayanan52IndependentSpec.twoCircleK 38 = (225 / 131 : ℝ) ∧
    Narayanan52IndependentSpec.ordinaryAlpha 38 = (8 / 13 : ℝ) ∧
    Narayanan52IndependentSpec.twoCircleMargin 38 = (58 / 975 : ℝ) ∧
    Narayanan52IndependentSpec.twoCircleFullBound 30 = (151 / 153 : ℝ) ∧
    Narayanan52IndependentSpec.twoCircleFullMargin 30 = (2 / 153 : ℝ) :=
  Narayanan52MixedProfiles.threshold_values

theorem pure_ordinary_short_baseline_contract {I : Type*} [DecidableEq I]
    (S : Finset I) (w W : I → ℝ) (A m : ℝ)
    (hcard : S.card = 8) (hA : 0 < A) (hm : 0 < m)
    (hw : ∀ i ∈ S, w i = 1 / (12 * A))
    (hW : ∀ i ∈ S, W i = m / A) :
    Narayanan51ShiftedRoot.normalizedLoad S w W = 2 / (3 * m) :=
  Narayanan52MixedProfiles.pure_ordinary_short_baseline S w W A m hcard hA hm hw hW

theorem two_circle_complete_repair_contract {I : Type*} [DecidableEq I]
    (Q C : Finset I) (w W d : I → ℝ) (x m : ℝ)
    (hCQ : C ⊆ Q) (hx : 30 ≤ x) (hm : 3 ≤ m)
    (hw : ∀ i ∈ Q, 0 ≤ w i)
    (hW : ∀ i ∈ Q, 1 ≤ W i)
    (hcard : (Q \ C).card = 8)
    (hwshort : ∀ i ∈ Q \ C,
      w i = 1 / (12 * ((7 * x - 4) / (6 * (x - 1)))))
    (hWshort : ∀ i ∈ Q \ C,
      W i = m / ((7 * x - 4) / (6 * (x - 1))))
    (hraw : Narayanan52IndependentSpec.rawMass C w ≤
      x / (2 * (x - 1) * ((7 * x - 4) / (6 * (x - 1)))))
    (hWlong : ∀ i ∈ C, Narayanan52IndependentSpec.twoCircleK x ≤ W i)
    (hd : ∀ i ∈ Q, 0 ≤ d i)
    (houtside : ∀ i ∈ Q, i ∉ C → d i = 0)
    (hbound : ∀ i ∈ C,
      d i ≤ Narayanan52IndependentSpec.ordinaryAlpha x * (w i / W i)) :
    Narayanan51ShiftedRoot.normalizedLoad (Q \ C) w W = 2 / (3 * m) ∧
    Narayanan51ShiftedRoot.normalizedLoad C w W ≤ x / (6 * (x - 13)) ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
        Narayanan51ShiftedRoot.addedLoad Q d ≤
      Narayanan52IndependentSpec.twoCircleFullBound x ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
      Narayanan51ShiftedRoot.addedLoad Q d < 1 :=
  Narayanan52MixedProfiles.two_circle_complete_repair Q C w W d x m
    hCQ hx hm hw hW hcard hwshort hWshort hraw hWlong hd houtside hbound

theorem two_circle_full_parameter_certificate_contract (x : ℝ) (hx : 30 ≤ x) :
    0 < x - 25 ∧
    0 < x - 13 ∧
    1 < Narayanan52IndependentSpec.twoCircleK x ∧
    0 < Narayanan52IndependentSpec.twoCircleFullMargin x ∧
    1 - Narayanan52IndependentSpec.twoCircleFullBound x =
      Narayanan52IndependentSpec.twoCircleFullMargin x ∧
    Narayanan52IndependentSpec.twoCircleFullBound x < 1 :=
  Narayanan52MixedProfiles.two_circle_full_parameter_certificate x hx

end Narayanan52IndependentAudit

-- Every public and independent definition body is visible in the compiled log.
#print Narayanan52MixedProfiles.rawMass
#print Narayanan52MixedProfiles.missingSlack
#print Narayanan52MixedProfiles.gateSlack
#print Narayanan52MixedProfiles.normalSlack
#print Narayanan52MixedProfiles.mixedK
#print Narayanan52MixedProfiles.ordinaryAlpha
#print Narayanan52MixedProfiles.mixedMargin
#print Narayanan52MixedProfiles.twoCircleK
#print Narayanan52MixedProfiles.twoCircleMargin
#print Narayanan52MixedProfiles.twoCircleFullBound
#print Narayanan52MixedProfiles.twoCircleFullMargin
#print Narayanan52IndependentSpec.rawMass
#print Narayanan52IndependentSpec.missingSlack
#print Narayanan52IndependentSpec.gateSlack
#print Narayanan52IndependentSpec.normalSlack
#print Narayanan52IndependentSpec.mixedK
#print Narayanan52IndependentSpec.ordinaryAlpha
#print Narayanan52IndependentSpec.mixedMargin
#print Narayanan52IndependentSpec.twoCircleK
#print Narayanan52IndependentSpec.twoCircleMargin
#print Narayanan52IndependentSpec.twoCircleFullBound
#print Narayanan52IndependentSpec.twoCircleFullMargin

-- Every public and audit declaration type is visible in the compiled log.
#check Narayanan52MixedProfiles.rawMass
#check Narayanan52MixedProfiles.missingSlack
#check Narayanan52MixedProfiles.gateSlack
#check Narayanan52MixedProfiles.normalSlack
#check Narayanan52MixedProfiles.mixedK
#check Narayanan52MixedProfiles.ordinaryAlpha
#check Narayanan52MixedProfiles.mixedMargin
#check Narayanan52MixedProfiles.twoCircleK
#check Narayanan52MixedProfiles.twoCircleMargin
#check Narayanan52MixedProfiles.twoCircleFullBound
#check Narayanan52MixedProfiles.twoCircleFullMargin
#check Narayanan52MixedProfiles.exact_slot_ledger
#check Narayanan52MixedProfiles.selective_normalization_repair
#check Narayanan52MixedProfiles.shared_missing_slot_repair
#check Narayanan52MixedProfiles.short_gate_exclusion
#check Narayanan52MixedProfiles.mixed_original_gate
#check Narayanan52MixedProfiles.mixed_parameter_certificate
#check Narayanan52MixedProfiles.two_circle_original_gate
#check Narayanan52MixedProfiles.two_circle_parameter_certificate
#check Narayanan52MixedProfiles.threshold_values
#check Narayanan52MixedProfiles.pure_ordinary_short_baseline
#check Narayanan52MixedProfiles.two_circle_complete_repair
#check Narayanan52MixedProfiles.two_circle_full_parameter_certificate
#check Narayanan52IndependentSpec.rawMass
#check Narayanan52IndependentSpec.missingSlack
#check Narayanan52IndependentSpec.gateSlack
#check Narayanan52IndependentSpec.normalSlack
#check Narayanan52IndependentSpec.mixedK
#check Narayanan52IndependentSpec.ordinaryAlpha
#check Narayanan52IndependentSpec.mixedMargin
#check Narayanan52IndependentSpec.twoCircleK
#check Narayanan52IndependentSpec.twoCircleMargin
#check Narayanan52IndependentSpec.twoCircleFullBound
#check Narayanan52IndependentSpec.twoCircleFullMargin
#check Narayanan52IndependentAudit.rawMass_rfl
#check Narayanan52IndependentAudit.missingSlack_rfl
#check Narayanan52IndependentAudit.gateSlack_rfl
#check Narayanan52IndependentAudit.normalSlack_rfl
#check Narayanan52IndependentAudit.mixedK_rfl
#check Narayanan52IndependentAudit.ordinaryAlpha_rfl
#check Narayanan52IndependentAudit.mixedMargin_rfl
#check Narayanan52IndependentAudit.twoCircleK_rfl
#check Narayanan52IndependentAudit.twoCircleMargin_rfl
#check Narayanan52IndependentAudit.twoCircleFullBound_rfl
#check Narayanan52IndependentAudit.twoCircleFullMargin_rfl
#check Narayanan52IndependentAudit.exact_slot_ledger_contract
#check Narayanan52IndependentAudit.selective_normalization_repair_contract
#check Narayanan52IndependentAudit.shared_missing_slot_repair_contract
#check Narayanan52IndependentAudit.short_gate_exclusion_contract
#check Narayanan52IndependentAudit.mixed_original_gate_contract
#check Narayanan52IndependentAudit.mixed_parameter_certificate_contract
#check Narayanan52IndependentAudit.two_circle_original_gate_contract
#check Narayanan52IndependentAudit.two_circle_parameter_certificate_contract
#check Narayanan52IndependentAudit.threshold_values_contract
#check Narayanan52IndependentAudit.pure_ordinary_short_baseline_contract
#check Narayanan52IndependentAudit.two_circle_complete_repair_contract
#check Narayanan52IndependentAudit.two_circle_full_parameter_certificate_contract

-- The complete, explicit closure inventory is checked by check_axioms.py.
#print axioms Narayanan52MixedProfiles.rawMass
#print axioms Narayanan52MixedProfiles.missingSlack
#print axioms Narayanan52MixedProfiles.gateSlack
#print axioms Narayanan52MixedProfiles.normalSlack
#print axioms Narayanan52MixedProfiles.mixedK
#print axioms Narayanan52MixedProfiles.ordinaryAlpha
#print axioms Narayanan52MixedProfiles.mixedMargin
#print axioms Narayanan52MixedProfiles.twoCircleK
#print axioms Narayanan52MixedProfiles.twoCircleMargin
#print axioms Narayanan52MixedProfiles.twoCircleFullBound
#print axioms Narayanan52MixedProfiles.twoCircleFullMargin
#print axioms Narayanan52MixedProfiles.exact_slot_ledger
#print axioms Narayanan52MixedProfiles.selective_normalization_repair
#print axioms Narayanan52MixedProfiles.shared_missing_slot_repair
#print axioms Narayanan52MixedProfiles.short_gate_exclusion
#print axioms Narayanan52MixedProfiles.mixed_original_gate
#print axioms Narayanan52MixedProfiles.mixed_parameter_certificate
#print axioms Narayanan52MixedProfiles.two_circle_original_gate
#print axioms Narayanan52MixedProfiles.two_circle_parameter_certificate
#print axioms Narayanan52MixedProfiles.threshold_values
#print axioms Narayanan52MixedProfiles.pure_ordinary_short_baseline
#print axioms Narayanan52MixedProfiles.two_circle_complete_repair
#print axioms Narayanan52MixedProfiles.two_circle_full_parameter_certificate
#print axioms Narayanan52IndependentSpec.rawMass
#print axioms Narayanan52IndependentSpec.missingSlack
#print axioms Narayanan52IndependentSpec.gateSlack
#print axioms Narayanan52IndependentSpec.normalSlack
#print axioms Narayanan52IndependentSpec.mixedK
#print axioms Narayanan52IndependentSpec.ordinaryAlpha
#print axioms Narayanan52IndependentSpec.mixedMargin
#print axioms Narayanan52IndependentSpec.twoCircleK
#print axioms Narayanan52IndependentSpec.twoCircleMargin
#print axioms Narayanan52IndependentSpec.twoCircleFullBound
#print axioms Narayanan52IndependentSpec.twoCircleFullMargin
#print axioms Narayanan52IndependentAudit.rawMass_rfl
#print axioms Narayanan52IndependentAudit.missingSlack_rfl
#print axioms Narayanan52IndependentAudit.gateSlack_rfl
#print axioms Narayanan52IndependentAudit.normalSlack_rfl
#print axioms Narayanan52IndependentAudit.mixedK_rfl
#print axioms Narayanan52IndependentAudit.ordinaryAlpha_rfl
#print axioms Narayanan52IndependentAudit.mixedMargin_rfl
#print axioms Narayanan52IndependentAudit.twoCircleK_rfl
#print axioms Narayanan52IndependentAudit.twoCircleMargin_rfl
#print axioms Narayanan52IndependentAudit.twoCircleFullBound_rfl
#print axioms Narayanan52IndependentAudit.twoCircleFullMargin_rfl
#print axioms Narayanan52IndependentAudit.exact_slot_ledger_contract
#print axioms Narayanan52IndependentAudit.selective_normalization_repair_contract
#print axioms Narayanan52IndependentAudit.shared_missing_slot_repair_contract
#print axioms Narayanan52IndependentAudit.short_gate_exclusion_contract
#print axioms Narayanan52IndependentAudit.mixed_original_gate_contract
#print axioms Narayanan52IndependentAudit.mixed_parameter_certificate_contract
#print axioms Narayanan52IndependentAudit.two_circle_original_gate_contract
#print axioms Narayanan52IndependentAudit.two_circle_parameter_certificate_contract
#print axioms Narayanan52IndependentAudit.threshold_values_contract
#print axioms Narayanan52IndependentAudit.pure_ordinary_short_baseline_contract
#print axioms Narayanan52IndependentAudit.two_circle_complete_repair_contract
#print axioms Narayanan52IndependentAudit.two_circle_full_parameter_certificate_contract
