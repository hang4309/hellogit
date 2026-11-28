import Main

/-- Import-time check against the unnormalized source statement. -/
example (a b : ℕ) (k : ℤ) (ha : 0 < a) (hb : 0 < b)
    (heq : ((a : ℚ) + 2) / (b : ℚ) +
      ((b : ℚ) + 2) / (a : ℚ) = (k : ℚ)) :
    2 * ((a : ℚ) + (b : ℚ)) / (Nat.gcd a b : ℚ) ^ 2 ∈
      ({1, 2, 3, 4, 5, 8} : Finset ℚ) := by
  exact miller_conjecture_4_2 a b k ha hb heq

/-- Import-time exact-range check, with all six witnesses. -/
example (t : ℚ) :
    (∃ a b : ℕ, ∃ k : ℤ,
      0 < a ∧ 0 < b ∧
      ((a : ℚ) + 2) / (b : ℚ) + ((b : ℚ) + 2) / (a : ℚ) = (k : ℚ) ∧
      2 * ((a : ℚ) + (b : ℚ)) / (Nat.gcd a b : ℚ) ^ 2 = t) ↔
    t ∈ ({1, 2, 3, 4, 5, 8} : Finset ℚ) := by
  exact miller_exact_range t

#print axioms miller_conjecture_4_2
#print axioms miller_exact_range
#print miller_statistic

/-- Import-time check of the source's three additional per-k clauses. -/
example (a b : ℕ) (k : ℤ) (ha : 0 < a) (hb : 0 < b)
    (heq : ((a : ℚ) + 2) / (b : ℚ) +
      ((b : ℚ) + 2) / (a : ℚ) = (k : ℚ)) :
    (2 * ((a : ℚ) + (b : ℚ)) / (Nat.gcd a b : ℚ) ^ 2 ∈
      ({1, 2, 3, 4, 5, 8} : Finset ℚ)) ∧
    (k = 3 → 2 * ((a : ℚ) + (b : ℚ)) / (Nat.gcd a b : ℚ) ^ 2 ∈
      ({1, 5} : Finset ℚ)) ∧
    (k = 4 → 2 * ((a : ℚ) + (b : ℚ)) / (Nat.gcd a b : ℚ) ^ 2 ∈
      ({2, 3} : Finset ℚ)) ∧
    (k = 6 → 2 * ((a : ℚ) + (b : ℚ)) / (Nat.gcd a b : ℚ) ^ 2 ∈
      ({4, 8} : Finset ℚ)) := by
  exact miller_conjecture_4_2_complete a b k ha hb heq

#print axioms miller_original_cases
#print axioms miller_conjecture_4_2_complete
