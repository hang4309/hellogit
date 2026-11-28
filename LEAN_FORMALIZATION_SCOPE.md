# Current Lean formalization scope

The Lean project is pinned to Lean 4.36.0 and Mathlib v4.36.0, with exact dependency revisions recorded in `lake-manifest.json`. `Main` is configured as the default Lake target.

## Successfully compiled declarations

1. `normalized_divisibility`: from coprimality and the normalized primitive identities, derives (T \mid 2(k+2)).
2. `divisor_ten_odd`: positive odd divisors of 10 are 1 or 5.
3. `divisor_twelve_mod_eight_two`: the relevant residue class leaves only 2 among divisors of 12.
4. `divisor_twelve_mod_eight_three_or_seven`: the other relevant residue classes leave only 3 among divisors of 12.
5. `divisor_sixteen_mod_sixteen`: the relevant residue classes leave only 4 and 8 among divisors of 16.
6. `coprime_not_both_even`: coprime natural numbers cannot both be even.
7. `k3_normalized_T_odd`: the k=3 normalized equation forces T odd.
8. `k3_normalized_classification`: under the normalized identities and k=3, T is 1 or 5.

## CI evidence

- Core lemma build: https://github.com/hang4309/hellogit/actions/runs/46166279886 (success, run 14).
- k=3 extension build: https://github.com/hang4309/hellogit/actions/runs/46167179724 (success, run 17).
- Both used Lean 4.36.0, Mathlib v4.36.0, and explicit `lake build Main`.
- The core lemma's `#print axioms` output contains only `propext`, `Classical.choice`, and `Quot.sound`, with no `sorryAx` or custom axiom.
- Axiom print commands for the new k=3 declarations have been added; their output awaits the next build.

## Not yet implemented

- The exact original rational equation and its equivalence to the integer equation.
- The normalization from a,b,gcd(a,b) to x,y,g and identification of the exact source statistic.
- The Vieta descent proof of k ∈ {3,4,6}.
- Derivation of k=4 and k=6 parity/modular-residue hypotheses from x,y.
- The composed final theorem with all six attainment witnesses.

The current Lean result verifies the core divisibility lemma and the normalized k=3 case only. It is not a formal proof of the full conjecture.
