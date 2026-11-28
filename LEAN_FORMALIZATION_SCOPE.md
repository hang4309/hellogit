# Current Lean formalization scope

The Lean project is pinned to Lean 4.36.0 and Mathlib v4.36.0, with exact dependency revisions recorded in `lake-manifest.json`.

## Compiled declarations

1. `normalized_divisibility`: from coprimality and the normalized primitive identities, derives (T \mid 2(k+2)).
2. `divisor_ten_odd`: positive odd divisors of 10 are 1 or 5.
3. `divisor_twelve_mod_eight_two`: the relevant residue class leaves only 2 among divisors of 12.
4. `divisor_twelve_mod_eight_three_or_seven`: the other relevant residue classes leave only 3 among divisors of 12.
5. `divisor_sixteen_mod_sixteen`: the relevant residue classes leave only 4 and 8 among divisors of 16.

All five declarations have `#print axioms` commands. The successful clean build reported only standard dependencies `propext`, `Classical.choice`, and `Quot.sound`; no `sorryAx` or custom axiom.

## Successful CI evidence

- Workflow: https://github.com/hang4309/hellogit/actions/runs/46166279886
- Commit: `0b787cac289d3bb8171bd41a6110c1fd8e0dcdc2`
- Command: `lake build Main`
- Result: success; 18,252 Lake jobs.

## Not yet implemented

- The exact original rational equation and its equivalence to the integer equation.
- The normalization from a,b,gcd(a,b) to x,y,g and identification of the exact source statistic.
- The Vieta descent proof of k ∈ {3,4,6}.
- Derivation of all parity and modular-residue hypotheses from x,y.
- The composed final theorem with all six attainment witnesses.

Thus the current Lean result verifies the key divisibility lemma and finite filters only. It is not a formal proof of the full conjecture.
