module

public import Mathlib

public section

/-!
# Lean formalization: primitive divisibility and finite residue filters

This file develops a complete proof of the exact six-value statement.
Compilation and axiom-audit status are recorded separately in STATUS.md.
-/

/-- The normalized primitive variables force the key divisor bound.

The hypotheses are the exact normalized identities obtained after writing
a = g*x, b = g*y, gcd(x,y)=1:
  g*T = 2*(x+y)
  T + (x+y)^2 = (k+2)*x*y.
-/
theorem normalized_divisibility
    (x y g k T : ℕ)
    (hxy : Nat.Coprime x y)
    (hscale : g * T = 2 * (x + y))
    (hshape : T + (x + y)^2 = (k + 2) * (x * y)) :
    T ∣ 2 * (k + 2) := by
  let s := x + y
  have hsx : Nat.Coprime s x := by
    dsimp [s]
    simpa using hxy.symm
  have hsy : Nat.Coprime s y := by
    dsimp [s]
    simpa using hxy
  have hsxy : Nat.Coprime s (x * y) := by
    rw [Nat.coprime_comm, Nat.coprime_mul_iff_left]
    exact ⟨hsx.symm, hsy.symm⟩
  have hpow : Nat.Coprime (s ^ 2) (x * y) :=
    Nat.Coprime.pow_left 2 hsxy
  let d := Nat.gcd T (x * y)
  have hdT : d ∣ T := by
    dsimp [d]
    exact Nat.gcd_dvd_left _ _
  have hdxy : d ∣ x * y := by
    dsimp [d]
    exact Nat.gcd_dvd_right _ _
  have hdsum : d ∣ T + s ^ 2 := by
    rw [hshape]
    simpa [Nat.mul_comm] using dvd_mul_of_dvd_left hdxy (k + 2)
  have hdsq : d ∣ s ^ 2 :=
    (Nat.dvd_add_iff_right hdT).mpr hdsum
  have hd1 : d = 1 :=
    Nat.eq_one_of_dvd_coprimes hpow hdsq hdxy
  have hTcop : Nat.Coprime T (x * y) := by
    dsimp [d] at hd1
    rw [Nat.coprime_iff_gcd_eq_one]
    exact hd1
  have hdiv2s : T ∣ 2 * s := by
    refine ⟨g, ?_⟩
    dsimp [s] at hscale ⊢
    simpa [Nat.mul_comm] using hscale.symm
  have hdiv2s2 : T ∣ 2 * s ^ 2 := by
    convert dvd_mul_of_dvd_left hdiv2s s using 1; ring
  have hdiv2T : T ∣ 2 * T := by
    refine ⟨2, ?_⟩
    ring
  have hdivsum : T ∣ 2 * s ^ 2 + 2 * T :=
    dvd_add hdiv2s2 hdiv2T
  have heq : 2 * s ^ 2 + 2 * T = 2 * (k + 2) * (x * y) := by
    dsimp [s] at hshape ⊢
    nlinarith [hshape]
  have hdivprod : T ∣ (x * y) * (2 * (k + 2)) := by
    rw [heq] at hdivsum
    simpa [Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc] using hdivsum
  exact hTcop.dvd_of_dvd_mul_left hdivprod

/-- Oddness plus divisibility by 10 leaves only 1 and 5. -/
theorem divisor_ten_odd (T : ℕ) (hpos : 0 < T)
    (hdiv : T ∣ 10) (hodd : T % 2 = 1) :
    T = 1 ∨ T = 5 := by
  have hle : T ≤ 10 := Nat.le_of_dvd (by norm_num) hdiv
  interval_cases T <;> norm_num at *

/-- The k=4, same-parity residue class leaves only divisor 2 of 12. -/
theorem divisor_twelve_mod_eight_two (T : ℕ)
    (hpos : 0 < T) (hdiv : T ∣ 12) (hmod : T % 8 = 2) :
    T = 2 := by
  have hle : T ≤ 12 := Nat.le_of_dvd (by norm_num) hdiv
  interval_cases T <;> norm_num at *

/-- The k=4, opposite-parity residue classes leave only divisor 3 of 12. -/
theorem divisor_twelve_mod_eight_three_or_seven (T : ℕ)
    (hpos : 0 < T) (hdiv : T ∣ 12)
    (hmod : T % 8 = 3 ∨ T % 8 = 7) :
    T = 3 := by
  have hle : T ≤ 12 := Nat.le_of_dvd (by norm_num) hdiv
  interval_cases T <;> norm_num at *

/-- The k=6 residue classes leave only 4 and 8 among divisors of 16. -/
theorem divisor_sixteen_mod_sixteen (T : ℕ)
    (hpos : 0 < T) (hdiv : T ∣ 16)
    (hmod : T % 16 = 4 ∨ T % 16 = 8) :
    T = 4 ∨ T = 8 := by
  have hle : T ≤ 16 := Nat.le_of_dvd (by norm_num) hdiv
  interval_cases T <;> norm_num at *

#print axioms normalized_divisibility
#print axioms divisor_ten_odd
#print axioms divisor_twelve_mod_eight_two
#print axioms divisor_twelve_mod_eight_three_or_seven
#print axioms divisor_sixteen_mod_sixteen


/-- Coprime natural numbers cannot both be even. -/
theorem coprime_not_both_even (x y : ℕ) (hxy : Nat.Coprime x y) :
    ¬ (x % 2 = 0 ∧ y % 2 = 0) := by
  rintro ⟨hx, hy⟩
  have hx2 : 2 ∣ x := Nat.dvd_of_mod_eq_zero hx
  have hy2 : 2 ∣ y := Nat.dvd_of_mod_eq_zero hy
  have h21 : 2 = 1 := Nat.eq_one_of_dvd_coprimes hxy hx2 hy2
  omega

/-- The k=3 normalized equation forces T to be odd. -/
theorem k3_normalized_T_odd (x y T : ℕ)
    (hxy : Nat.Coprime x y)
    (hshape : T + (x + y) ^ 2 = 5 * (x * y)) :
    T % 2 = 1 := by
  have hnot := coprime_not_both_even x y hxy
  have hformula : T + x ^ 2 + y ^ 2 = 3 * (x * y) := by
    nlinarith [hshape]
  have hmod := congrArg (fun n : ℕ => n % 2) hformula
  rcases Nat.mod_two_eq_zero_or_one x with hx | hx
  · rcases Nat.mod_two_eq_zero_or_one y with hy | hy
    · exact (hnot ⟨hx, hy⟩).elim
    · simp [hx, hy, Nat.add_mod, Nat.mul_mod, Nat.pow_mod] at hmod
      omega
  · rcases Nat.mod_two_eq_zero_or_one y with hy | hy
    · simp [hx, hy, Nat.add_mod, Nat.mul_mod, Nat.pow_mod] at hmod
      omega
    · simp [hx, hy, Nat.add_mod, Nat.mul_mod, Nat.pow_mod] at hmod
      omega

/-- Combining the normalized divisor bound with the k=3 residue filter. -/
theorem k3_normalized_classification (x y g T : ℕ)
    (hxy : Nat.Coprime x y)
    (hscale : g * T = 2 * (x + y))
    (hshape : T + (x + y) ^ 2 = 5 * (x * y))
    (hpos : 0 < T) :
    T = 1 ∨ T = 5 := by
  have hdiv : T ∣ 10 :=
    normalized_divisibility x y g 3 T hxy hscale hshape
  exact divisor_ten_odd T hpos hdiv (k3_normalized_T_odd x y T hxy hshape)

#print axioms coprime_not_both_even
#print axioms k3_normalized_T_odd
#print axioms k3_normalized_classification


/-- The k=4 normalized equation forces one of the three relevant residues modulo 8. -/
theorem k4_normalized_residue (x y T : ℕ)
    (hxy : Nat.Coprime x y)
    (hshape : T + (x + y) ^ 2 = 6 * (x * y)) :
    T % 8 = 2 ∨ T % 8 = 3 ∨ T % 8 = 7 := by
  have hnot := coprime_not_both_even x y hxy
  have hformula : T + x ^ 2 + y ^ 2 = 4 * (x * y) := by
    nlinarith [hshape]
  have hmod := congrArg (fun n : ℕ => n % 8) hformula
  clear hformula hshape
  have hx2 : (x % 8) % 2 = x % 2 :=
    Nat.mod_mod_of_dvd _ (by norm_num : 2 ∣ 8)
  have hy2 : (y % 8) % 2 = y % 2 :=
    Nat.mod_mod_of_dvd _ (by norm_num : 2 ∣ 8)
  have hnot8 : ¬ ((x % 8) % 2 = 0 ∧ (y % 8) % 2 = 0) := by
    intro h
    apply hnot
    constructor
    · calc x % 2 = (x % 8) % 2 := hx2.symm
           _ = 0 := h.1
    · calc y % 2 = (y % 8) % 2 := hy2.symm
           _ = 0 := h.2
  clear hx2 hy2 hnot
  have hxlt : x % 8 < 8 := Nat.mod_lt _ (by norm_num)
  have hylt : y % 8 < 8 := Nat.mod_lt _ (by norm_num)
  interval_cases hx : x % 8 <;> interval_cases hy : y % 8 <;>
    simp_all [Nat.add_mod, Nat.mul_mod, Nat.pow_mod]
  all_goals omega

/-- Combining the normalized divisor bound with the k=4 residue filter. -/
theorem k4_normalized_classification (x y g T : ℕ)
    (hxy : Nat.Coprime x y)
    (hscale : g * T = 2 * (x + y))
    (hshape : T + (x + y) ^ 2 = 6 * (x * y))
    (hpos : 0 < T) :
    T = 2 ∨ T = 3 := by
  have hdiv : T ∣ 12 :=
    normalized_divisibility x y g 4 T hxy hscale hshape
  rcases k4_normalized_residue x y T hxy hshape with h2 | h3 | h7
  · exact Or.inl (divisor_twelve_mod_eight_two T hpos hdiv h2)
  · exact Or.inr (divisor_twelve_mod_eight_three_or_seven T hpos hdiv (Or.inl h3))
  · exact Or.inr (divisor_twelve_mod_eight_three_or_seven T hpos hdiv (Or.inr h7))

#print axioms k4_normalized_residue
#print axioms k4_normalized_classification


set_option maxRecDepth 4096 in
set_option maxHeartbeats 1000000 in
private theorem k6_residue_table :
    ∀ a b : ZMod 16,
      ¬ (a.val % 2 = 0 ∧ b.val % 2 = 0) →
      (6 * a * b - a ^ 2 - b ^ 2).val = 4 ∨
      (6 * a * b - a ^ 2 - b ^ 2).val = 7 ∨
      (6 * a * b - a ^ 2 - b ^ 2).val = 8 ∨
      (6 * a * b - a ^ 2 - b ^ 2).val = 15 := by
  decide

theorem k6_normalized_residue (x y T : ℕ)
    (hxy : Nat.Coprime x y)
    (hshape : T + (x + y) ^ 2 = 8 * (x * y)) :
    T % 16 = 4 ∨ T % 16 = 7 ∨ T % 16 = 8 ∨ T % 16 = 15 := by
  have hnot := coprime_not_both_even x y hxy
  have hformula : T + x ^ 2 + y ^ 2 = 6 * (x * y) := by
    nlinarith [hshape]
  have hcast := congrArg (fun n : ℕ => (n : ZMod 16)) hformula
  push_cast at hcast
  have heq : (T : ZMod 16) =
      6 * (x : ZMod 16) * (y : ZMod 16) - (x : ZMod 16) ^ 2 -
        (y : ZMod 16) ^ 2 := by
    linear_combination hcast
  have hnot16 :
      ¬ ((x : ZMod 16).val % 2 = 0 ∧ (y : ZMod 16).val % 2 = 0) := by
    intro h
    apply hnot
    constructor
    · have hx := h.1
      rw [ZMod.val_natCast,
        Nat.mod_mod_of_dvd _ (by norm_num : 2 ∣ 16)] at hx
      exact hx
    · have hy := h.2
      rw [ZMod.val_natCast,
        Nat.mod_mod_of_dvd _ (by norm_num : 2 ∣ 16)] at hy
      exact hy
  have hres := k6_residue_table (x : ZMod 16) (y : ZMod 16) hnot16
  rw [← heq, ZMod.val_natCast] at hres
  exact hres

theorem k6_normalized_classification (x y g T : ℕ)
    (hxy : Nat.Coprime x y)
    (hscale : g * T = 2 * (x + y))
    (hshape : T + (x + y) ^ 2 = 8 * (x * y))
    (hpos : 0 < T) :
    T = 4 ∨ T = 8 := by
  have hdiv : T ∣ 16 :=
    normalized_divisibility x y g 6 T hxy hscale hshape
  have hmod := k6_normalized_residue x y T hxy hshape
  have hle : T ≤ 16 := Nat.le_of_dvd (by norm_num) hdiv
  clear hxy hscale hshape x y g
  interval_cases T <;> norm_num at *

#print axioms k6_residue_table
#print axioms k6_normalized_residue
#print axioms k6_normalized_classification


/-- Clear the two nonzero denominators in the original rational equation. -/
theorem rational_equation_to_integer
    (a b k : ℕ) (ha : 0 < a) (hb : 0 < b)
    (heq : ((a : ℚ) + 2) / (b : ℚ) +
      ((b : ℚ) + 2) / (a : ℚ) = (k : ℚ)) :
    a ^ 2 + b ^ 2 + 2 * (a + b) = k * a * b := by
  have haQ : (a : ℚ) ≠ 0 := by
    exact_mod_cast (Nat.ne_of_gt ha)
  have hbQ : (b : ℚ) ≠ 0 := by
    exact_mod_cast (Nat.ne_of_gt hb)
  have heqQ : (a : ℚ) ^ 2 + (b : ℚ) ^ 2 +
      2 * ((a : ℚ) + (b : ℚ)) = (k : ℚ) * (a : ℚ) * (b : ℚ) := by
    field_simp [haQ, hbQ] at heq
    nlinarith [heq]
  exact_mod_cast heqQ

/-- Normalize a positive integral solution by its gcd and retain the exact
rational statistic from the source conjecture. No normalized identity is assumed.
-/
theorem original_integer_to_normalized
    (a b k : ℕ) (ha : 0 < a) (hb : 0 < b)
    (heq : a ^ 2 + b ^ 2 + 2 * (a + b) = k * a * b) :
    ∃ x y T : ℕ,
      Nat.Coprime x y ∧
      Nat.gcd a b * T = 2 * (x + y) ∧
      T + (x + y) ^ 2 = (k + 2) * (x * y) ∧
      0 < T ∧
      (T : ℚ) = 2 * ((a : ℚ) + (b : ℚ)) / (Nat.gcd a b : ℚ) ^ 2 := by
  let g := Nat.gcd a b
  let x := a / g
  let y := b / g
  have hg : 0 < g := Nat.gcd_pos_of_pos_left b ha
  have hx : 0 < x := Nat.div_gcd_pos_of_pos_left b ha
  have hax : g * x = a := Nat.mul_div_cancel' (Nat.gcd_dvd_left a b)
  have hby : g * y = b := Nat.mul_div_cancel' (Nat.gcd_dvd_right a b)
  have hcop : Nat.Coprime x y := by
    apply Nat.coprime_iff_gcd_eq_one.mpr
    exact Nat.gcd_div_gcd_div_gcd_of_pos_left ha
  have hfac :
      g * (g * (x ^ 2 + y ^ 2) + 2 * (x + y)) =
        g * (g * (k * x * y)) := by
    calc
      g * (g * (x ^ 2 + y ^ 2) + 2 * (x + y)) =
          (g * x) ^ 2 + (g * y) ^ 2 + 2 * (g * x + g * y) := by ring
      _ = a ^ 2 + b ^ 2 + 2 * (a + b) := by rw [hax, hby]
      _ = k * a * b := heq
      _ = k * (g * x) * (g * y) := by rw [hax, hby]
      _ = g * (g * (k * x * y)) := by ring
  have hred : g * (x ^ 2 + y ^ 2) + 2 * (x + y) = g * (k * x * y) :=
    Nat.eq_of_mul_eq_mul_left hg hfac
  have hle : x ^ 2 + y ^ 2 ≤ k * x * y := by
    apply Nat.le_of_mul_le_mul_left (c := g) _ hg
    omega
  let T := k * x * y - (x ^ 2 + y ^ 2)
  have hT : T + (x ^ 2 + y ^ 2) = k * x * y := Nat.sub_add_cancel hle
  have hgt : g * T + g * (x ^ 2 + y ^ 2) = g * (k * x * y) := by
    calc
      g * T + g * (x ^ 2 + y ^ 2) = g * (T + (x ^ 2 + y ^ 2)) := by ring
      _ = g * (k * x * y) := by rw [hT]
  have hscale : g * T = 2 * (x + y) := by omega
  have hshape : T + (x + y) ^ 2 = (k + 2) * (x * y) := by
    calc
      T + (x + y) ^ 2 = (T + (x ^ 2 + y ^ 2)) + 2 * (x * y) := by ring
      _ = (k * x * y) + 2 * (x * y) := by rw [hT]
      _ = (k + 2) * (x * y) := by ring
  have hpos : 0 < T := by
    have hsumpos : 0 < x + y := lt_of_lt_of_le hx (Nat.le_add_right x y)
    have hprodpos : 0 < g * T := by
      rw [hscale]
      exact Nat.mul_pos (by norm_num) hsumpos
    exact (Nat.mul_pos_iff.mp hprodpos).2
  have hstat : g ^ 2 * T = 2 * (a + b) := by
    calc
      g ^ 2 * T = g * (g * T) := by ring
      _ = g * (2 * (x + y)) := by rw [hscale]
      _ = 2 * (g * x + g * y) := by ring
      _ = 2 * (a + b) := by rw [hax, hby]
  have hstatQ : (g : ℚ) ^ 2 * (T : ℚ) =
      2 * ((a : ℚ) + (b : ℚ)) := by
    exact_mod_cast hstat
  have hgQ : (g : ℚ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hg)
  have hratio : (T : ℚ) =
      2 * ((a : ℚ) + (b : ℚ)) / (g : ℚ) ^ 2 := by
    apply (eq_div_iff (pow_ne_zero 2 hgQ)).mpr
    simpa only [mul_comm] using hstatQ
  exact ⟨x, y, T, hcop, hscale, hshape, hpos, hratio⟩

#print axioms rational_equation_to_integer
#print axioms original_integer_to_normalized


theorem vieta_diagonal_classification (a k : ℕ)
    (ha : 0 < a)
    (heq : a ^ 2 + a ^ 2 + 2 * (a + a) = k * a * a) :
    k = 3 ∨ k = 4 ∨ k = 6 := by
  have hk : 3 ≤ k := by
    by_contra h
    have hkle : k ≤ 2 := by omega
    have hmul : k * (a * a) ≤ 2 * (a * a) :=
      Nat.mul_le_mul_right (a * a) hkle
    nlinarith [hmul]
  have hthree : 3 * (a * a) ≤ k * (a * a) :=
    Nat.mul_le_mul_right (a * a) hk
  have hale : a ≤ 4 := by
    by_contra h
    have ha5 : 5 ≤ a := by omega
    have hmul : 5 * a ≤ a * a := Nat.mul_le_mul_right a ha5
    nlinarith [hthree, hmul]
  interval_cases a <;> norm_num at heq <;> omega

theorem vieta_strict_descent (a b k : ℕ)
    (ha : 0 < a) (hb : 0 < b) (hab : a < b)
    (heq : a ^ 2 + b ^ 2 + 2 * (a + b) = k * a * b) :
    ∃ c : ℕ, 0 < c ∧ c < b ∧
      a ^ 2 + c ^ 2 + 2 * (a + c) = k * a * c := by
  let m := k * a
  have heqm : a ^ 2 + b ^ 2 + 2 * (a + b) = m * b := by
    simpa [m] using heq
  have hbound : b + 2 ≤ m := by
    by_contra h
    have hmle : m ≤ b + 1 := by omega
    have hmul : m * b ≤ (b + 1) * b :=
      Nat.mul_le_mul_right b hmle
    nlinarith [hmul, heqm]
  let c := m - (b + 2)
  have hsum : c + (b + 2) = m := by
    dsimp [c]
    exact Nat.sub_add_cancel hbound
  have hprod : b * c = a * (a + 2) := by
    have hmul := congrArg (fun t : ℕ => b * t) hsum
    nlinarith [hmul, heqm]
  have hc : 0 < c := by
    by_contra h
    have hc0 : c = 0 := by omega
    have hpos : 0 < a * (a + 2) := Nat.mul_pos ha (by omega)
    simp only [hc0, Nat.mul_zero] at hprod
    omega
  have hcb : c < b := by
    by_contra h
    have hbc : b ≤ c := by omega
    have hab1 : a + 1 ≤ b := by omega
    have hsquare : (a + 1) * (a + 1) ≤ b * b :=
      Nat.mul_self_le_mul_self hab1
    have hmul : b * b ≤ b * c := Nat.mul_le_mul_left b hbc
    nlinarith [hprod, hsquare, hmul]
  have hnewm : a ^ 2 + c ^ 2 + 2 * (a + c) = m * c := by
    have hmul := congrArg (fun t : ℕ => t * c) hsum
    nlinarith [hmul, hprod]
  exact ⟨c, hc, hcb, by simpa [m] using hnewm⟩

theorem vieta_coefficient_classification (a b k : ℕ)
    (ha : 0 < a) (hb : 0 < b)
    (heq : a ^ 2 + b ^ 2 + 2 * (a + b) = k * a * b) :
    k = 3 ∨ k = 4 ∨ k = 6 := by
  have aux : ∀ n a b : ℕ, a + b = n → 0 < a → 0 < b →
      a ^ 2 + b ^ 2 + 2 * (a + b) = k * a * b →
      k = 3 ∨ k = 4 ∨ k = 6 := by
    intro n
    refine Nat.strong_induction_on n ?_
    intro m ih a b hsum ha hb heq
    rcases lt_trichotomy a b with hab | hab | hab
    · obtain ⟨c, hc, hcb, hnew⟩ := vieta_strict_descent a b k ha hb hab heq
      exact ih (a + c) (by omega) a c rfl ha hc hnew
    · subst b
      exact vieta_diagonal_classification a k ha heq
    · have hswap : b ^ 2 + a ^ 2 + 2 * (b + a) = k * b * a := by
        nlinarith [heq]
      obtain ⟨c, hc, hca, hnew⟩ := vieta_strict_descent b a k hb ha hab hswap
      exact ih (b + c) (by omega) b c rfl hb hc hnew
  exact aux (a + b) a b rfl ha hb heq

#print axioms vieta_diagonal_classification
#print axioms vieta_strict_descent
#print axioms vieta_coefficient_classification


/-- The exact squared-gcd statistic in Conjecture 4.2. -/
def miller_statistic (a b : ℕ) : ℚ :=
  2 * ((a : ℚ) + (b : ℚ)) / (Nat.gcd a b : ℚ) ^ 2

/-- Each of the six proposed values is attained by an explicit positive pair. -/
theorem miller_six_values_attained (t : ℚ)
    (ht : t ∈ ({1, 2, 3, 4, 5, 8} : Finset ℚ)) :
    ∃ a b : ℕ, ∃ k : ℤ,
      0 < a ∧ 0 < b ∧
      ((a : ℚ) + 2) / (b : ℚ) + ((b : ℚ) + 2) / (a : ℚ) = (k : ℚ) ∧
      miller_statistic a b = t := by
  simp only [Finset.mem_insert, Finset.mem_singleton] at ht
  rcases ht with rfl | rfl | rfl | rfl | rfl | rfl
  · refine ⟨4, 4, 3, ?_⟩
    norm_num [miller_statistic, Nat.gcd]
  · refine ⟨2, 2, 4, ?_⟩
    norm_num [miller_statistic, Nat.gcd]
  · refine ⟨2, 4, 4, ?_⟩
    norm_num [miller_statistic, Nat.gcd]
  · refine ⟨1, 1, 6, ?_⟩
    norm_num [miller_statistic, Nat.gcd]
  · refine ⟨4, 6, 3, ?_⟩
    norm_num [miller_statistic, Nat.gcd]
  · refine ⟨1, 3, 6, ?_⟩
    norm_num [miller_statistic, Nat.gcd]

#print axioms miller_six_values_attained


/-- The three normalized cases imply the six-value classification. -/
theorem normalized_six_values (x y g k T : ℕ)
    (hxy : Nat.Coprime x y)
    (hscale : g * T = 2 * (x + y))
    (hshape : T + (x + y) ^ 2 = (k + 2) * (x * y))
    (hpos : 0 < T) (hk : k = 3 ∨ k = 4 ∨ k = 6) :
    (T : ℚ) ∈ ({1, 2, 3, 4, 5, 8} : Finset ℚ) := by
  rcases hk with rfl | rfl | rfl
  · rcases k3_normalized_classification x y g T hxy hscale hshape hpos with rfl | rfl <;>
      norm_num
  · rcases k4_normalized_classification x y g T hxy hscale hshape hpos with rfl | rfl <;>
      norm_num
  · rcases k6_normalized_classification x y g T hxy hscale hshape hpos with rfl | rfl <;>
      norm_num

/-- Conjecture 4.2 of arXiv:2605.19083v2, with an arbitrary integer k,
positive natural a and b, rational division, and the squared gcd denominator.
All normalization and coefficient classification hypotheses are derived.
-/
theorem miller_conjecture_4_2 (a b : ℕ) (k : ℤ)
    (ha : 0 < a) (hb : 0 < b)
    (heq : ((a : ℚ) + 2) / (b : ℚ) +
      ((b : ℚ) + 2) / (a : ℚ) = (k : ℚ)) :
    miller_statistic a b ∈ ({1, 2, 3, 4, 5, 8} : Finset ℚ) := by
  have hkQ : (0 : ℚ) ≤ (k : ℚ) := by
    rw [← heq]
    positivity
  have hkZ : 0 ≤ k := by exact_mod_cast hkQ
  have hkN : (k.toNat : ℚ) = (k : ℚ) := by
    exact_mod_cast (Int.toNat_of_nonneg hkZ)
  have hnat : ((a : ℚ) + 2) / (b : ℚ) +
      ((b : ℚ) + 2) / (a : ℚ) = (k.toNat : ℚ) := heq.trans hkN.symm
  have hint := rational_equation_to_integer a b k.toNat ha hb hnat
  have hcoeff := vieta_coefficient_classification a b k.toNat ha hb hint
  obtain ⟨x, y, T, hxy, hscale, hshape, hpos, hstat⟩ :=
    original_integer_to_normalized a b k.toNat ha hb hint
  have hmem := normalized_six_values x y (Nat.gcd a b) k.toNat T
    hxy hscale hshape hpos hcoeff
  rw [hstat] at hmem
  exact hmem

/-- The six-value list is exact: necessity and all six attainment witnesses. -/
theorem miller_exact_range (t : ℚ) :
    (∃ a b : ℕ, ∃ k : ℤ,
      0 < a ∧ 0 < b ∧
      ((a : ℚ) + 2) / (b : ℚ) + ((b : ℚ) + 2) / (a : ℚ) = (k : ℚ) ∧
      miller_statistic a b = t) ↔
    t ∈ ({1, 2, 3, 4, 5, 8} : Finset ℚ) := by
  constructor
  · rintro ⟨a, b, k, ha, hb, heq, hstat⟩
    rw [← hstat]
    exact miller_conjecture_4_2 a b k ha hb heq
  · exact miller_six_values_attained t

#print axioms normalized_six_values
#print axioms miller_conjecture_4_2
#print axioms miller_exact_range


/-- The source's per-k clauses, stated for the original positive variables. -/
theorem miller_original_cases (a b : ℕ) (k : ℤ)
    (ha : 0 < a) (hb : 0 < b)
    (heq : ((a : ℚ) + 2) / (b : ℚ) +
      ((b : ℚ) + 2) / (a : ℚ) = (k : ℚ)) :
    (k = 3 ∧ miller_statistic a b ∈ ({1, 5} : Finset ℚ)) ∨
    (k = 4 ∧ miller_statistic a b ∈ ({2, 3} : Finset ℚ)) ∨
    (k = 6 ∧ miller_statistic a b ∈ ({4, 8} : Finset ℚ)) := by
  have hkQ : (0 : ℚ) ≤ (k : ℚ) := by
    rw [← heq]
    positivity
  have hkZ : 0 ≤ k := by exact_mod_cast hkQ
  have hkcast : (k.toNat : ℤ) = k := Int.toNat_of_nonneg hkZ
  have hkN : (k.toNat : ℚ) = (k : ℚ) := by exact_mod_cast hkcast
  have hnat : ((a : ℚ) + 2) / (b : ℚ) +
      ((b : ℚ) + 2) / (a : ℚ) = (k.toNat : ℚ) := heq.trans hkN.symm
  have hint := rational_equation_to_integer a b k.toNat ha hb hnat
  obtain ⟨x, y, T, hxy, hscale, hshape, hpos, hstat⟩ :=
    original_integer_to_normalized a b k.toNat ha hb hint
  have hratio : miller_statistic a b = (T : ℚ) := hstat.symm
  rcases vieta_coefficient_classification a b k.toNat ha hb hint with h3 | h4 | h6
  · refine Or.inl ⟨by omega, ?_⟩
    rw [hratio]
    have hs : T + (x + y) ^ 2 = 5 * (x * y) := by simpa [h3] using hshape
    rcases k3_normalized_classification x y (Nat.gcd a b) T hxy hscale hs hpos
      with rfl | rfl <;> norm_num
  · refine Or.inr (Or.inl ⟨by omega, ?_⟩)
    rw [hratio]
    have hs : T + (x + y) ^ 2 = 6 * (x * y) := by simpa [h4] using hshape
    rcases k4_normalized_classification x y (Nat.gcd a b) T hxy hscale hs hpos
      with rfl | rfl <;> norm_num
  · refine Or.inr (Or.inr ⟨by omega, ?_⟩)
    rw [hratio]
    have hs : T + (x + y) ^ 2 = 8 * (x * y) := by simpa [h6] using hshape
    rcases k6_normalized_classification x y (Nat.gcd a b) T hxy hscale hs hpos
      with rfl | rfl <;> norm_num

/-- All necessity clauses of Conjecture 4.2, including its 'Moreover' clauses. -/
theorem miller_conjecture_4_2_complete (a b : ℕ) (k : ℤ)
    (ha : 0 < a) (hb : 0 < b)
    (heq : ((a : ℚ) + 2) / (b : ℚ) +
      ((b : ℚ) + 2) / (a : ℚ) = (k : ℚ)) :
    miller_statistic a b ∈ ({1, 2, 3, 4, 5, 8} : Finset ℚ) ∧
    (k = 3 → miller_statistic a b ∈ ({1, 5} : Finset ℚ)) ∧
    (k = 4 → miller_statistic a b ∈ ({2, 3} : Finset ℚ)) ∧
    (k = 6 → miller_statistic a b ∈ ({4, 8} : Finset ℚ)) := by
  refine ⟨miller_conjecture_4_2 a b k ha hb heq, ?_⟩
  have hc := miller_original_cases a b k ha hb heq
  rcases hc with ⟨rfl, ht⟩ | ⟨rfl, ht⟩ | ⟨rfl, ht⟩ <;> norm_num at * <;> assumption

#print axioms miller_original_cases
#print axioms miller_conjecture_4_2_complete
