import IndependentDefinitions

open scoped BigOperators
open Narayanan54IndependentSpec

#check (∀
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
    (hδcap : ∀ i ∈ C, δ i ≤ (c : ℝ) * (w i / W i)),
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
        Narayanan51ShiftedRoot.addedLoad Q δ ≤ 1)

#check (∀
    (x : ℝ) (m a b : ℕ)
    (hx : 28 ≤ x) (hm : 3 ≤ m),
(1 ≤ mixedOriginalK x m a b ↔ m + 4 ≤ a + b))

#check (∀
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
      x / (2 * (x - 1) * Narayanan53CoreC4.Phi x)),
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
      (Narayanan51ShiftedRoot.normalizedLoad Q w W) (2 / 5 : ℝ) = 0)

#check (∀
    (x ell m r : ℝ)
    (hx : 28 ≤ x) (hell : x - 1 ≤ ell) (hm : 3 ≤ m)
    (hr0 : 0 ≤ r) (hr25 : r ≤ 25),
longK25 x ≤ max 0 (m - r / ell) / Narayanan53CoreC4.Phi x)

#check (∀
    (x ell m r : ℝ)
    (hx : 28 ≤ x) (hell : x - 1 ≤ ell) (hm : 3 ≤ m)
    (hr0 : 0 ≤ r) (hr20 : r ≤ 20),
longK20 x ≤ max 0 (m - r / ell) / Narayanan53CoreC4.Phi x)

#check (∀
    (x : ℝ) (hx : 28 ≤ x),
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
    commonColumnBound x < 1)

#check (∀
    (x : ℝ) (m da db dc eta tab tbc : ℕ)
    (hx : 28 ≤ x) (hm : 3 ≤ m) (heta : eta ≤ 1),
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
       else 0) = receiverPairMass m da db dc eta tab tbc j))

#check (∀
    (m da db dc eta tab tbc : ℕ) (ha hb hc : ℝ)
    (hm : 3 ≤ m) (heta : eta ≤ 1)
    (hha : 0 ≤ ha) (hhb : 0 ≤ hb) (hhc : 0 ≤ hc)
    (hshared : ha + hb + hc ≤ 1)
    (hgeomA : 0 < ha → da = 2 ∧ db ≤ 2)
    (hgeomB : 0 < hb → db = 2 ∧ da ≤ 2 ∧ dc ≤ 2)
    (hgeomC : 0 < hc → dc = 2 ∧ db ≤ 2),
(∀ j : Fin 4, 0 ≤ receiverPairMass m da db dc eta tab tbc j) ∧
    (∀ j : Fin 4, 0 ≤ receiverIncrementFactor eta ha hb hc j) ∧
    (∑ j : Fin 4,
      (1 + receiverIncrementFactor eta ha hb hc j) *
        receiverPairMass m da db dc eta tab tbc j) ≤ (2 / 3 : ℝ))

#check (∀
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
    (hδlong : ∀ i ∈ L, δ i ≤ longAlpha5 x * (w i / W i)),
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
        Narayanan51ShiftedRoot.addedLoad Q δ < 1)
