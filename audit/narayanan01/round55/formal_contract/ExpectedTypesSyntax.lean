import IndependentDefinitions
namespace Narayanan55ExpectedTypes
open scoped BigOperators
open Narayanan55IndependentSpec

noncomputable def parameter_certificate_expected_type : Prop :=
    ∀ (x : ℝ) (hx : 28 ≤ x),
    Phi x = (11 * x - 8) / (6 * (x - 1)) ∧
    (11 / 6 : ℝ) < Phi x ∧ Phi x ≤ (50 / 27 : ℝ) ∧
    0 < Phi x ∧
    16 / (12 * Phi x) + longRawMass x = 1 ∧
    (∀ j : Fin 3, 0 < longK x j ∧ 0 ≤ longAlpha x j ∧
      completeBound x j ≤ completeCeiling j ∧ completeCeiling j < 1) ∧
    1 < longK x 1 ∧ 1 + longAlpha x 2 < longK x 2

noncomputable def one_core_gate_and_normalization_expected_type : Prop :=
    ∀ (x : ℝ) (m d : ℕ) (hx : 28 ≤ x) (hm : 3 ≤ m),
    oneCoreOriginalK x m d = oneCoreW x m d ∧
    (1 ≤ oneCoreOriginalK x m d ↔ 6 ≤ m + d) ∧
    (1 / (12 * Phi x)) / oneCoreW x m d =
      1 / (4 * ((m : ℝ) + (d : ℝ)))

noncomputable def two_core_original_exclusion_expected_type : Prop :=
    ∀ (x : ℝ) (m a b : ℕ) (hx : 28 ≤ x) (hm : 3 ≤ m)
    (ha : a ≤ 4) (hb : b ≤ 4),
    twoCoreOriginalK x m a b < 1

noncomputable def shared_pool_loss_expected_type : Prop :=
    ∀ {P V I : Type*} [DecidableEq P] [DecidableEq V] [DecidableEq I]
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
      0 ≤ rho t ∧ rho t ≤ h p v),
    0 ≤ (∑ t ∈ S, rho t * f) ∧
    (∑ t ∈ S, rho t * f) ≤ 4 * (pairs.card : ℝ) * f

noncomputable def two_circle_counted_missing_repair_expected_type : Prop :=
    ∀ {I : Type*} [DecidableEq I]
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
      delta i ≤ (c j : ℝ) * w0),
    1 - Narayanan51ShiftedRoot.normalizedLoad Q w W =
      Narayanan52MixedProfiles.missingSlack U L w +
      Narayanan52MixedProfiles.gateSlack L Q w +
      Narayanan52MixedProfiles.normalSlack Q w W ∧
    Narayanan51ShiftedRoot.addedLoad Q delta ≤
      Narayanan52MixedProfiles.missingSlack U L w ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
      Narayanan51ShiftedRoot.addedLoad Q delta ≤ 1

noncomputable def actual_long_gate_lower_expected_type : Prop :=
    ∀ (x m r : ℝ) (j : Fin 3) (hx : 28 ≤ x) (hm : 3 ≤ m)
    (hr : 0 ≤ r)
    (hrcap : r ≤ if j = 0 then 36 else if j = 1 then 30 else 25),
    longK x j ≤ longOriginalK x m r ∧
    (j ≠ 0 → 1 < longK x j)

noncomputable def one_core_short_baseline_expected_type : Prop :=
    ∀ (x : ℝ) (m d : ℕ) (hx : 28 ≤ x) (hm : 3 ≤ m)
    (hd : m + 2 ≤ d),
    (1 ≤ (d : ℝ) / (3 * Phi x) ↔ 6 ≤ d) ∧
    0 ≤ shortMassBound x 1 m d ∧
    shortMassBound x 1 m d ≤ (1 / 2 : ℝ)

noncomputable def complete_long_column_expected_type : Prop :=
    ∀ {I : Type*} [DecidableEq I]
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
      delta i ≤ longAlpha x j * (w i / W i)),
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

noncomputable def double_channel_positive_expected_type : Prop :=
    ∀ (x H : ℝ) (hx : 28 ≤ x) (hH : H ≤ 1)
    (hlower : (31 / 84 : ℝ) + (x - 8) / (6 * (x - 4)) ≤ H),
    (1 / 2 : ℝ) < H ∧
    0 < Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2) ∧
    Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2) ≤ (1 / 2 : ℝ) ∧
    0 < Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2) / 7 ∧
    (1 / 14 : ℝ) <
      (1 + Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2)) / 14 ∧
    (1 + Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2)) / 14 ≤
      (3 / 28 : ℝ)

end Narayanan55ExpectedTypes

