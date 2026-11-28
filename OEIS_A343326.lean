import Mathlib

/-!
# Counterexamples to the strict cube-floor representation claim

Let F3(a,b)=floor((a^3+b^3)/3) and F5(c,d)=floor((c^3+d^3)/5).
The claim that every n is F3(a,b)+F5(c,d) with a>b>=0 and c>=d>=0
fails at n=101 and n=108.

The earlier candidate database used the identifier A343368. Public search for
the exact formula points to OEIS A343326; the catalogue identifier remains
flagged for confirmation. The theorems below concern the literal formula.
-/

namespace OEISCubeFloor

def F3 (a b : ℕ) : ℕ := (a ^ 3 + b ^ 3) / 3
def F5 (c d : ℕ) : ℕ := (c ^ 3 + d ^ 3) / 5

def FirstVals : Finset ℕ :=
  {0, 2, 3, 9, 11, 21, 24, 30, 41, 42, 44, 50, 63, 72, 74, 81, 93}

def SecondVals101 : Finset ℕ :=
  {0, 1, 3, 5, 7, 10, 12, 13, 14, 18, 25, 26, 30, 37, 43, 44, 48, 50, 56, 68, 70, 74, 81, 86, 93}

def SecondVals108 : Finset ℕ :=
  {0, 1, 3, 5, 7, 10, 12, 13, 14, 18, 25, 26, 30, 37, 43, 44, 48, 50, 56, 68, 70, 74, 81, 86, 93, 102, 104, 107}

lemma first_mem (a b : ℕ) (ha : a ≤ 6) (hb : b ≤ 5) (hba : b < a) :
    F3 a b ∈ FirstVals := by
  interval_cases a <;> interval_cases b <;> norm_num [F3, FirstVals] at *

lemma second_mem_101 (c d : ℕ) (hc : c ≤ 7) (hd : d ≤ 7) (hdc : d ≤ c) :
    F5 c d ∈ SecondVals101 := by
  interval_cases c <;> interval_cases d <;> norm_num [F5, SecondVals101] at *

lemma second_mem_108 (c d : ℕ) (hc : c ≤ 8) (hd : d ≤ 8) (hdc : d ≤ c) :
    F5 c d ∈ SecondVals108 := by
  interval_cases c <;> interval_cases d <;> norm_num [F5, SecondVals108] at *

theorem no_sum_101 :
    ∀ x, x ∈ FirstVals → ∀ y, y ∈ SecondVals101 → x + y ≠ 101 := by
  decide

theorem no_sum_108 :
    ∀ x, x ∈ FirstVals → ∀ y, y ∈ SecondVals108 → x + y ≠ 108 := by
  decide

theorem no_representation_101 :
    ¬ ∃ a b c d : ℕ, b < a ∧ d ≤ c ∧ F3 a b + F5 c d = 101 := by
  rintro ⟨a, b, c, d, hba, hdc, hsum⟩
  have hsumEq : F3 a b + F5 c d = 101 := hsum
  dsimp [F3, F5] at hsum
  have hfirstBound : a ^ 3 + b ^ 3 < 306 := by omega
  have hsecondBound : c ^ 3 + d ^ 3 < 510 := by omega
  have ha : a ≤ 6 := by
    by_contra h
    have h7 : 7 ≤ a := by omega
    have hp : 7 ^ 3 ≤ a ^ 3 := by gcongr
    omega
  have hb : b ≤ 5 := by omega
  have hc : c ≤ 7 := by
    by_contra h
    have h8 : 8 ≤ c := by omega
    have hp : 8 ^ 3 ≤ c ^ 3 := by gcongr
    omega
  have hd : d ≤ 7 := by omega
  have haMem : F3 a b ∈ FirstVals := first_mem a b ha hb hba
  have hcMem : F5 c d ∈ SecondVals101 := second_mem_101 c d hc hd hdc
  exact (no_sum_101 (F3 a b) haMem (F5 c d) hcMem) hsumEq

theorem no_representation_108 :
    ¬ ∃ a b c d : ℕ, b < a ∧ d ≤ c ∧ F3 a b + F5 c d = 108 := by
  rintro ⟨a, b, c, d, hba, hdc, hsum⟩
  have hsumEq : F3 a b + F5 c d = 108 := hsum
  dsimp [F3, F5] at hsum
  have hfirstBound : a ^ 3 + b ^ 3 < 327 := by omega
  have hsecondBound : c ^ 3 + d ^ 3 < 545 := by omega
  have ha : a ≤ 6 := by
    by_contra h
    have h7 : 7 ≤ a := by omega
    have hp : 7 ^ 3 ≤ a ^ 3 := by gcongr
    omega
  have hb : b ≤ 5 := by omega
  have hc : c ≤ 8 := by
    by_contra h
    have h9 : 9 ≤ c := by omega
    have hp : 9 ^ 3 ≤ c ^ 3 := by gcongr
    omega
  have hd : d ≤ 8 := by omega
  have haMem : F3 a b ∈ FirstVals := first_mem a b ha hb hba
  have hcMem : F5 c d ∈ SecondVals108 := second_mem_108 c d hc hd hdc
  exact (no_sum_108 (F3 a b) haMem (F5 c d) hcMem) hsumEq

/-- If a>b is relaxed to a>=b, 101 has a representation. -/
theorem representation_101_with_equal_first_pair :
    F3 5 5 + F5 4 3 = 101 := by
  norm_num [F3, F5]

/-- If a>b is relaxed to a>=b, 108 has a representation. -/
theorem representation_108_with_equal_first_pair :
    F3 5 5 + F5 5 0 = 108 := by
  norm_num [F3, F5]

#print axioms no_representation_101
#print axioms no_representation_108
#print axioms representation_101_with_equal_first_pair
#print axioms representation_108_with_equal_first_pair

end OEISCubeFloor
