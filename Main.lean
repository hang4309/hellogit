module

import Mathlib

/-!
# Lean formalization: primitive divisibility and finite residue filters

This file formalizes the key divisibility reduction and the finite divisor
classifications used in the informal proof of the six-value gcd statement.
It does not yet formalize the Vieta descent or derive all residue hypotheses
from the original Diophantine equation; see STATUS.md.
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


set_option maxHeartbeats 1000000

/-- The k=6 normalized equation forces T into the opposite-parity or odd-pair residue classes. -/
theorem k6_normalized_residue (x y T : ℕ)
    (hxy : Nat.Coprime x y)
    (hshape : T + (x + y) ^ 2 = 8 * (x * y)) :
    T % 4 = 3 ∨ T % 16 = 4 ∨ T % 16 = 8 := by
  have hnot := coprime_not_both_even x y hxy
  have hformula : T + x ^ 2 + y ^ 2 = 6 * (x * y) := by
    nlinarith [hshape]
  have hmod := congrArg (fun n : ℕ => n % 16) hformula
  have hx2 : (x % 16) % 2 = x % 2 :=
    Nat.mod_mod_of_dvd _ (by norm_num : 2 ∣ 16)
  have hy2 : (y % 16) % 2 = y % 2 :=
    Nat.mod_mod_of_dvd _ (by norm_num : 2 ∣ 16)
  have hnot16 : ¬ ((x % 16) % 2 = 0 ∧ (y % 16) % 2 = 0) := by
    intro h
    apply hnot
    constructor
    · calc x % 2 = (x % 16) % 2 := hx2.symm
           _ = 0 := h.1
    · calc y % 2 = (y % 16) % 2 := hy2.symm
           _ = 0 := h.2
  clear hx2 hy2 hnot hformula hshape
  have hTmod : (T % 16) % 4 = T % 4 :=
    Nat.mod_mod_of_dvd _ (by norm_num : 4 ∣ 16)
  have hxlt : x % 16 < 16 := Nat.mod_lt _ (by norm_num)
  have hylt : y % 16 < 16 := Nat.mod_lt _ (by norm_num)
  interval_cases hx : x % 16 <;> interval_cases hy : y % 16 <;>
    simp_all [Nat.add_mod, Nat.mul_mod, Nat.pow_mod]
  all_goals omega

/-- Combining the normalized divisor bound with the k=6 residue filter. -/
theorem k6_normalized_classification (x y g T : ℕ)
    (hxy : Nat.Coprime x y)
    (hscale : g * T = 2 * (x + y))
    (hshape : T + (x + y) ^ 2 = 8 * (x * y))
    (hpos : 0 < T) :
    T = 4 ∨ T = 8 := by
  have hdiv : T ∣ 16 :=
    normalized_divisibility x y g 6 T hxy hscale hshape
  have hres := k6_normalized_residue x y T hxy hshape
  have hle : T ≤ 16 := Nat.le_of_dvd (by norm_num) hdiv
  interval_cases T <;> norm_num at *

#print axioms k6_normalized_residue
#print axioms k6_normalized_classification


/-- Normalize a positive natural solution of the cleared-denominator equation.

The resulting variables satisfy the exact primitive identities used by the
three formally verified k-cases, and T is the natural quotient
2*(a+b)/gcd(a,b)^2.
-/
theorem normalize_nat_solution (a b k : ℕ)
    (ha : 0 < a) (hb : 0 < b)
    (hEq : a ^ 2 + b ^ 2 + 2 * (a + b) = k * a * b) :
    ∃ g x y T : ℕ,
      a = g * x ∧
      b = g * y ∧
      Nat.Coprime x y ∧
      0 < g ∧
      g * T = 2 * (x + y) ∧
      T + (x + y) ^ 2 = (k + 2) * (x * y) ∧
      g * g * T = 2 * (a + b) := by
  let g := Nat.gcd a b
  let x := a / g
  let y := b / g
  have hgpos : 0 < g := by
    dsimp [g]
    exact Nat.gcd_pos_of_pos_left b ha
  have hax : a = g * x := by
    dsimp [x]
    exact (Nat.mul_div_cancel' (Nat.gcd_dvd_left a b)).symm
  have hby : b = g * y := by
    dsimp [y]
    exact (Nat.mul_div_cancel' (Nat.gcd_dvd_right a b)).symm
  have hxy : Nat.Coprime x y := by
    dsimp [x, y, g]
    exact Nat.coprime_div_gcd_div_gcd (Nat.gcd_pos_of_pos_left b ha)
  have hEq' : (g * x) ^ 2 + (g * y) ^ 2 + 2 * (g * x + g * y) =
      k * (g * x) * (g * y) := by
    simpa [hax, hby] using hEq
  have hEq'' : g * g * (x ^ 2 + y ^ 2) + 2 * g * (x + y) =
      g * g * (k * x * y) := by
    nlinarith [hEq']
  have hle : x ^ 2 + y ^ 2 ≤ k * x * y := by
    nlinarith [hEq'']
  have hfactor : g * g * (k * x * y - (x ^ 2 + y ^ 2)) =
      2 * g * (x + y) := by
    rw [Nat.mul_sub_left_distrib]
    omega
  have hdiv : g * g ∣ 2 * (a + b) := by
    refine ⟨k * x * y - (x ^ 2 + y ^ 2), ?_⟩
    calc
      2 * (a + b) = 2 * (g * x + g * y) := by rw [hax, hby]
      _ = 2 * g * (x + y) := by ring
      _ = g * g * (k * x * y - (x ^ 2 + y ^ 2)) := hfactor.symm
  let T := 2 * (a + b) / (g * g)
  have hquot : g * g * T = 2 * (a + b) := by
    dsimp [T]
    exact Nat.mul_div_cancel' hdiv
  have hscaleMul : g * g * T = 2 * g * (x + y) := by
    calc
      g * g * T = 2 * (a + b) := hquot
      _ = 2 * (g * x + g * y) := by rw [hax, hby]
      _ = 2 * g * (x + y) := by ring
  have hscale : g * T = 2 * (x + y) :=
    (Nat.mul_left_cancel_iff hgpos).mp (by simpa [Nat.mul_assoc] using hscaleMul)
  have hscaled : g * g * (T + x ^ 2 + y ^ 2) =
      g * g * (k * x * y) := by
    nlinarith [hEq'', hscaleMul]
  have hg2pos : 0 < g * g := Nat.mul_pos hgpos hgpos
  have hprimitive : T + x ^ 2 + y ^ 2 = k * x * y :=
    (Nat.mul_left_cancel_iff hg2pos).mp hscaled
  have hshape : T + (x + y) ^ 2 = (k + 2) * (x * y) := by
    nlinarith [hprimitive]
  exact ⟨g, x, y, T, hax, hby, hxy, hgpos, hscale, hshape, hquot⟩

#print axioms normalize_nat_solution
