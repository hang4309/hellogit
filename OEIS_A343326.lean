import Mathlib

/-!
# Counterexamples to the strict-inequality cube-floor representation claim

For F3(a,b) = floor((a^3+b^3)/3) and F5(c,d) = floor((c^3+d^3)/5),
the claim that every n is F3(a,b)+F5(c,d) with a>b>=0 and c>=d>=0
fails at n=101 and n=108.

The sequence identifier in the earlier candidate database needs correction:
public search results associate this exact formula with OEIS A343326, not
A343368. The theorems below are about the literal mathematical statement,
independent of the catalogue identifier.
-/

namespace OEISCubeFloor

def F3 (a b : ℕ) : ℕ := (a ^ 3 + b ^ 3) / 3
def F5 (c d : ℕ) : ℕ := (c ^ 3 + d ^ 3) / 5

theorem no_representation_101 :
    ¬ ∃ a b c d : ℕ, b < a ∧ d ≤ c ∧ F3 a b + F5 c d = 101 := by
  rintro ⟨a, b, c, d, hba, hdc, hsum⟩
  have hfirst : (a ^ 3 + b ^ 3) / 3 ≤ 101 := by
    dsimp [F3] at hsum
    omega
  have hsecond : (c ^ 3 + d ^ 3) / 5 ≤ 101 := by
    dsimp [F5] at hsum
    omega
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
  interval_cases a <;> interval_cases b <;>
    interval_cases c <;> interval_cases d <;>
    norm_num [F3, F5] at *

theorem no_representation_108 :
    ¬ ∃ a b c d : ℕ, b < a ∧ d ≤ c ∧ F3 a b + F5 c d = 108 := by
  rintro ⟨a, b, c, d, hba, hdc, hsum⟩
  have hfirst : (a ^ 3 + b ^ 3) / 3 ≤ 108 := by
    dsimp [F3] at hsum
    omega
  have hsecond : (c ^ 3 + d ^ 3) / 5 ≤ 108 := by
    dsimp [F5] at hsum
    omega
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
  interval_cases a <;> interval_cases b <;>
    interval_cases c <;> interval_cases d <;>
    norm_num [F3, F5] at *

/-- If the strict condition a>b is relaxed to a>=b, 101 has a representation. -/
theorem representation_101_with_equal_first_pair :
    F3 5 5 + F5 4 3 = 101 := by
  norm_num [F3, F5]

/-- If the strict condition a>b is relaxed to a>=b, 108 has a representation. -/
theorem representation_108_with_equal_first_pair :
    F3 5 5 + F5 5 0 = 108 := by
  norm_num [F3, F5]

#print axioms no_representation_101
#print axioms no_representation_108
#print axioms representation_101_with_equal_first_pair
#print axioms representation_108_with_equal_first_pair

end OEISCubeFloor
