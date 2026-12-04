import Narayanan54SharedCoreC4
import IndependentDefinitions

/-! Full immutable contract, independently fixed from approved public bytes before
the production module exists. Each wrapper retains every binder and conclusion.
No adapters, weakened corollaries, or implementation-directed changes are allowed. -/

namespace Narayanan54IndependentAudit

open scoped BigOperators
open Narayanan54IndependentSpec

theorem mixedOriginalK_rfl (x : ℝ) (m a b : ℕ) :
    Narayanan54SharedCoreC4.mixedOriginalK x m a b =
      Narayanan54IndependentSpec.mixedOriginalK x m a b := rfl

theorem zeroLossOriginalK_rfl (x : ℝ) (j : Fin 4) :
    Narayanan54SharedCoreC4.zeroLossOriginalK x j =
      Narayanan54IndependentSpec.zeroLossOriginalK x j := rfl

theorem zeroLossNormalizer_rfl (x : ℝ) (j : Fin 4) :
    Narayanan54SharedCoreC4.zeroLossNormalizer x j =
      Narayanan54IndependentSpec.zeroLossNormalizer x j := rfl

theorem receiverOriginalK_rfl
    (x : ℝ) (m da db dc eta : ℕ) (j : Fin 4) :
    Narayanan54SharedCoreC4.receiverOriginalK x m da db dc eta j =
      Narayanan54IndependentSpec.receiverOriginalK x m da db dc eta j := rfl

theorem receiverNormalizer_rfl
    (x : ℝ) (m da db dc eta tab tbc : ℕ) (j : Fin 4) :
    Narayanan54SharedCoreC4.receiverNormalizer x m da db dc eta tab tbc j =
      Narayanan54IndependentSpec.receiverNormalizer x m da db dc eta tab tbc j := rfl

theorem qualifiedShortSlots_rfl
    {I : Type*} [DecidableEq I]
    (K : Fin 4 → ℝ) (B : Fin 4 → Finset I) :
    Narayanan54SharedCoreC4.qualifiedShortSlots K B =
      Narayanan54IndependentSpec.qualifiedShortSlots K B := rfl

theorem receiverPairMass_rfl
    (m da db dc eta tab tbc : ℕ) (j : Fin 4) :
    Narayanan54SharedCoreC4.receiverPairMass m da db dc eta tab tbc j =
      Narayanan54IndependentSpec.receiverPairMass m da db dc eta tab tbc j := rfl

theorem receiverIncrementFactor_rfl
    (eta : ℕ) (ha hb hc : ℝ) (j : Fin 4) :
    Narayanan54SharedCoreC4.receiverIncrementFactor eta ha hb hc j =
      Narayanan54IndependentSpec.receiverIncrementFactor eta ha hb hc j := rfl

theorem longK25_rfl (x : ℝ) :
    Narayanan54SharedCoreC4.longK25 x =
      Narayanan54IndependentSpec.longK25 x := rfl

theorem longAlpha6_rfl (x : ℝ) :
    Narayanan54SharedCoreC4.longAlpha6 x =
      Narayanan54IndependentSpec.longAlpha6 x := rfl

theorem longK20_rfl (x : ℝ) :
    Narayanan54SharedCoreC4.longK20 x =
      Narayanan54IndependentSpec.longK20 x := rfl

theorem longAlpha5_rfl (x : ℝ) :
    Narayanan54SharedCoreC4.longAlpha5 x =
      Narayanan54IndependentSpec.longAlpha5 x := rfl

theorem commonColumnBound_rfl (x : ℝ) :
    Narayanan54SharedCoreC4.commonColumnBound x =
      Narayanan54IndependentSpec.commonColumnBound x := rfl

theorem commonColumnMargin_rfl (x : ℝ) :
    Narayanan54SharedCoreC4.commonColumnMargin x =
      Narayanan54IndependentSpec.commonColumnMargin x := rfl

theorem counted_missing_slot_repair_contract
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
        Narayanan51ShiftedRoot.addedLoad Q δ ≤ 1 := by
  exact Narayanan54SharedCoreC4.counted_missing_slot_repair U L Q C Z w W δ b c hLU hQL hCQ hZ hmass hw hW hb hCcard hZcard hconst hδ hδoutside hδcap

theorem mixed_original_gate_nat_contract
    (x : ℝ) (m a b : ℕ)
    (hx : 28 ≤ x) (hm : 3 ≤ m) :
    (1 ≤ mixedOriginalK x m a b ↔ m + 4 ≤ a + b) := by
  exact Narayanan54SharedCoreC4.mixed_original_gate_nat x m a b hx hm

theorem literal312_pool_no_withdrawal_contract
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
      (Narayanan51ShiftedRoot.normalizedLoad Q w W) (2 / 5 : ℝ) = 0 := by
  exact Narayanan54SharedCoreC4.literal312_pool_no_withdrawal Q L B w K W x hx hLQ hshort hdisjoint hshortLong hcard hw hwshort hKshort hWshort hKlong hWlong hrawLong

theorem long_original_gate_25_contract
    (x ell m r : ℝ)
    (hx : 28 ≤ x) (hell : x - 1 ≤ ell) (hm : 3 ≤ m)
    (hr0 : 0 ≤ r) (hr25 : r ≤ 25) :
    longK25 x ≤ max 0 (m - r / ell) / Narayanan53CoreC4.Phi x := by
  exact Narayanan54SharedCoreC4.long_original_gate_25 x ell m r hx hell hm hr0 hr25

theorem long_original_gate_20_contract
    (x ell m r : ℝ)
    (hx : 28 ≤ x) (hell : x - 1 ≤ ell) (hm : 3 ≤ m)
    (hr0 : 0 ≤ r) (hr20 : r ≤ 20) :
    longK20 x ≤ max 0 (m - r / ell) / Narayanan53CoreC4.Phi x := by
  exact Narayanan54SharedCoreC4.long_original_gate_20 x ell m r hx hell hm hr0 hr20

theorem shared_core_parameter_certificate_contract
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
    commonColumnBound x < 1 := by
  exact Narayanan54SharedCoreC4.shared_core_parameter_certificate x hx

theorem receiver_original_qualification_contract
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
       else 0) = receiverPairMass m da db dc eta tab tbc j) := by
  exact Narayanan54SharedCoreC4.receiver_original_qualification x m da db dc eta tab tbc hx hm heta

theorem receiver_short_scalar_bound_contract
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
        receiverPairMass m da db dc eta tab tbc j) ≤ (2 / 3 : ℝ) := by
  exact Narayanan54SharedCoreC4.receiver_short_scalar_bound m da db dc eta tab tbc ha hb hc hm heta hha hhb hhc hshared hgeomA hgeomB hgeomC

theorem shared_core_complete_column_contract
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
        Narayanan51ShiftedRoot.addedLoad Q δ < 1 := by
  exact Narayanan54SharedCoreC4.shared_core_complete_column U Q L B w K W δ x m da db dc eta tab tbc ha hb hc hx hm heta hha hhb hhc hshared hgeomA hgeomB hgeomC hformal hqualified hshortLong hdisjoint hcard hw hwshort hKshort hWshort hKlong hWlong hrawLong hδ hδoutside hδshort hδlong

end Narayanan54IndependentAudit

set_option pp.fullNames true
set_option pp.universes true
set_option pp.width 120

#check Narayanan54SharedCoreC4.mixedOriginalK
#check Narayanan54SharedCoreC4.zeroLossOriginalK
#check Narayanan54SharedCoreC4.zeroLossNormalizer
#check Narayanan54SharedCoreC4.receiverOriginalK
#check Narayanan54SharedCoreC4.receiverNormalizer
#check Narayanan54SharedCoreC4.qualifiedShortSlots
#check Narayanan54SharedCoreC4.receiverPairMass
#check Narayanan54SharedCoreC4.receiverIncrementFactor
#check Narayanan54SharedCoreC4.longK25
#check Narayanan54SharedCoreC4.longAlpha6
#check Narayanan54SharedCoreC4.longK20
#check Narayanan54SharedCoreC4.longAlpha5
#check Narayanan54SharedCoreC4.commonColumnBound
#check Narayanan54SharedCoreC4.commonColumnMargin
#check Narayanan54SharedCoreC4.counted_missing_slot_repair
#check Narayanan54SharedCoreC4.mixed_original_gate_nat
#check Narayanan54SharedCoreC4.literal312_pool_no_withdrawal
#check Narayanan54SharedCoreC4.long_original_gate_25
#check Narayanan54SharedCoreC4.long_original_gate_20
#check Narayanan54SharedCoreC4.shared_core_parameter_certificate
#check Narayanan54SharedCoreC4.receiver_original_qualification
#check Narayanan54SharedCoreC4.receiver_short_scalar_bound
#check Narayanan54SharedCoreC4.shared_core_complete_column
#check Narayanan54IndependentSpec.mixedOriginalK
#check Narayanan54IndependentSpec.zeroLossOriginalK
#check Narayanan54IndependentSpec.zeroLossNormalizer
#check Narayanan54IndependentSpec.receiverOriginalK
#check Narayanan54IndependentSpec.receiverNormalizer
#check Narayanan54IndependentSpec.qualifiedShortSlots
#check Narayanan54IndependentSpec.receiverPairMass
#check Narayanan54IndependentSpec.receiverIncrementFactor
#check Narayanan54IndependentSpec.longK25
#check Narayanan54IndependentSpec.longAlpha6
#check Narayanan54IndependentSpec.longK20
#check Narayanan54IndependentSpec.longAlpha5
#check Narayanan54IndependentSpec.commonColumnBound
#check Narayanan54IndependentSpec.commonColumnMargin
#check Narayanan54IndependentAudit.mixedOriginalK_rfl
#check Narayanan54IndependentAudit.zeroLossOriginalK_rfl
#check Narayanan54IndependentAudit.zeroLossNormalizer_rfl
#check Narayanan54IndependentAudit.receiverOriginalK_rfl
#check Narayanan54IndependentAudit.receiverNormalizer_rfl
#check Narayanan54IndependentAudit.qualifiedShortSlots_rfl
#check Narayanan54IndependentAudit.receiverPairMass_rfl
#check Narayanan54IndependentAudit.receiverIncrementFactor_rfl
#check Narayanan54IndependentAudit.longK25_rfl
#check Narayanan54IndependentAudit.longAlpha6_rfl
#check Narayanan54IndependentAudit.longK20_rfl
#check Narayanan54IndependentAudit.longAlpha5_rfl
#check Narayanan54IndependentAudit.commonColumnBound_rfl
#check Narayanan54IndependentAudit.commonColumnMargin_rfl
#check Narayanan54IndependentAudit.counted_missing_slot_repair_contract
#check Narayanan54IndependentAudit.mixed_original_gate_nat_contract
#check Narayanan54IndependentAudit.literal312_pool_no_withdrawal_contract
#check Narayanan54IndependentAudit.long_original_gate_25_contract
#check Narayanan54IndependentAudit.long_original_gate_20_contract
#check Narayanan54IndependentAudit.shared_core_parameter_certificate_contract
#check Narayanan54IndependentAudit.receiver_original_qualification_contract
#check Narayanan54IndependentAudit.receiver_short_scalar_bound_contract
#check Narayanan54IndependentAudit.shared_core_complete_column_contract

#print Narayanan54SharedCoreC4.mixedOriginalK
#print Narayanan54SharedCoreC4.zeroLossOriginalK
#print Narayanan54SharedCoreC4.zeroLossNormalizer
#print Narayanan54SharedCoreC4.receiverOriginalK
#print Narayanan54SharedCoreC4.receiverNormalizer
#print Narayanan54SharedCoreC4.qualifiedShortSlots
#print Narayanan54SharedCoreC4.receiverPairMass
#print Narayanan54SharedCoreC4.receiverIncrementFactor
#print Narayanan54SharedCoreC4.longK25
#print Narayanan54SharedCoreC4.longAlpha6
#print Narayanan54SharedCoreC4.longK20
#print Narayanan54SharedCoreC4.longAlpha5
#print Narayanan54SharedCoreC4.commonColumnBound
#print Narayanan54SharedCoreC4.commonColumnMargin
#print Narayanan54IndependentSpec.mixedOriginalK
#print Narayanan54IndependentSpec.zeroLossOriginalK
#print Narayanan54IndependentSpec.zeroLossNormalizer
#print Narayanan54IndependentSpec.receiverOriginalK
#print Narayanan54IndependentSpec.receiverNormalizer
#print Narayanan54IndependentSpec.qualifiedShortSlots
#print Narayanan54IndependentSpec.receiverPairMass
#print Narayanan54IndependentSpec.receiverIncrementFactor
#print Narayanan54IndependentSpec.longK25
#print Narayanan54IndependentSpec.longAlpha6
#print Narayanan54IndependentSpec.longK20
#print Narayanan54IndependentSpec.longAlpha5
#print Narayanan54IndependentSpec.commonColumnBound
#print Narayanan54IndependentSpec.commonColumnMargin

#print axioms Narayanan54SharedCoreC4.mixedOriginalK
#print axioms Narayanan54SharedCoreC4.zeroLossOriginalK
#print axioms Narayanan54SharedCoreC4.zeroLossNormalizer
#print axioms Narayanan54SharedCoreC4.receiverOriginalK
#print axioms Narayanan54SharedCoreC4.receiverNormalizer
#print axioms Narayanan54SharedCoreC4.qualifiedShortSlots
#print axioms Narayanan54SharedCoreC4.receiverPairMass
#print axioms Narayanan54SharedCoreC4.receiverIncrementFactor
#print axioms Narayanan54SharedCoreC4.longK25
#print axioms Narayanan54SharedCoreC4.longAlpha6
#print axioms Narayanan54SharedCoreC4.longK20
#print axioms Narayanan54SharedCoreC4.longAlpha5
#print axioms Narayanan54SharedCoreC4.commonColumnBound
#print axioms Narayanan54SharedCoreC4.commonColumnMargin
#print axioms Narayanan54SharedCoreC4.counted_missing_slot_repair
#print axioms Narayanan54SharedCoreC4.mixed_original_gate_nat
#print axioms Narayanan54SharedCoreC4.literal312_pool_no_withdrawal
#print axioms Narayanan54SharedCoreC4.long_original_gate_25
#print axioms Narayanan54SharedCoreC4.long_original_gate_20
#print axioms Narayanan54SharedCoreC4.shared_core_parameter_certificate
#print axioms Narayanan54SharedCoreC4.receiver_original_qualification
#print axioms Narayanan54SharedCoreC4.receiver_short_scalar_bound
#print axioms Narayanan54SharedCoreC4.shared_core_complete_column
#print axioms Narayanan54IndependentSpec.mixedOriginalK
#print axioms Narayanan54IndependentSpec.zeroLossOriginalK
#print axioms Narayanan54IndependentSpec.zeroLossNormalizer
#print axioms Narayanan54IndependentSpec.receiverOriginalK
#print axioms Narayanan54IndependentSpec.receiverNormalizer
#print axioms Narayanan54IndependentSpec.qualifiedShortSlots
#print axioms Narayanan54IndependentSpec.receiverPairMass
#print axioms Narayanan54IndependentSpec.receiverIncrementFactor
#print axioms Narayanan54IndependentSpec.longK25
#print axioms Narayanan54IndependentSpec.longAlpha6
#print axioms Narayanan54IndependentSpec.longK20
#print axioms Narayanan54IndependentSpec.longAlpha5
#print axioms Narayanan54IndependentSpec.commonColumnBound
#print axioms Narayanan54IndependentSpec.commonColumnMargin
#print axioms Narayanan54IndependentAudit.mixedOriginalK_rfl
#print axioms Narayanan54IndependentAudit.zeroLossOriginalK_rfl
#print axioms Narayanan54IndependentAudit.zeroLossNormalizer_rfl
#print axioms Narayanan54IndependentAudit.receiverOriginalK_rfl
#print axioms Narayanan54IndependentAudit.receiverNormalizer_rfl
#print axioms Narayanan54IndependentAudit.qualifiedShortSlots_rfl
#print axioms Narayanan54IndependentAudit.receiverPairMass_rfl
#print axioms Narayanan54IndependentAudit.receiverIncrementFactor_rfl
#print axioms Narayanan54IndependentAudit.longK25_rfl
#print axioms Narayanan54IndependentAudit.longAlpha6_rfl
#print axioms Narayanan54IndependentAudit.longK20_rfl
#print axioms Narayanan54IndependentAudit.longAlpha5_rfl
#print axioms Narayanan54IndependentAudit.commonColumnBound_rfl
#print axioms Narayanan54IndependentAudit.commonColumnMargin_rfl
#print axioms Narayanan54IndependentAudit.counted_missing_slot_repair_contract
#print axioms Narayanan54IndependentAudit.mixed_original_gate_nat_contract
#print axioms Narayanan54IndependentAudit.literal312_pool_no_withdrawal_contract
#print axioms Narayanan54IndependentAudit.long_original_gate_25_contract
#print axioms Narayanan54IndependentAudit.long_original_gate_20_contract
#print axioms Narayanan54IndependentAudit.shared_core_parameter_certificate_contract
#print axioms Narayanan54IndependentAudit.receiver_original_qualification_contract
#print axioms Narayanan54IndependentAudit.receiver_short_scalar_bound_contract
#print axioms Narayanan54IndependentAudit.shared_core_complete_column_contract
