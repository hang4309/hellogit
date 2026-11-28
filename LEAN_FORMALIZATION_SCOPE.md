# Current Lean formalization scope

The Lean project is pinned to Lean 4.36.0 and Mathlib v4.36.0.

## Implemented in Main.lean

1. `normalized_divisibility`: under the normalized primitive identities and coprimality, derives T | 2(k+2).
2. `divisor_ten_odd`: positive odd divisors of 10 are 1 or 5.
3. `divisor_twelve_mod_eight_two`: the relevant residue class leaves only 2 among divisors of 12.
4. `divisor_twelve_mod_eight_three_or_seven`: the other relevant residue classes leave only 3 among divisors of 12.
5. `divisor_sixteen_mod_sixteen`: the relevant residue classes leave only 4 and 8 among divisors of 16.

Each theorem is followed by `#print axioms`.

## Not yet implemented

- The exact original rational equation and its equivalence to the integer equation.
- The normalization from a,b,gcd(a,b) to x,y,g.
- The Vieta descent proof of k ∈ {3,4,6}.
- Derivation of all parity and modular-residue hypotheses from x,y.
- The composed final theorem with all six attainment witnesses.

## Build status

The workflow is configured to build the project on GitHub Actions. No run or compiler log has yet been observed for the current commit. The Lean code must not be described as compiled until the workflow reports success and the log is inspected.
