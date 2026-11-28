# Current Lean formalization scope

The Lean project is pinned to Lean 4.36.0 and Mathlib v4.36.0, with exact dependency revisions recorded in `lake-manifest.json`. `Main` is the default Lake target.

## Successfully compiled declarations

1. `normalized_divisibility`: from coprimality and the normalized primitive identities, derives (T \mid 2(k+2)).
2. `divisor_ten_odd`: positive odd divisors of 10 are 1 or 5.
3. `divisor_twelve_mod_eight_two`: the relevant residue class leaves only 2 among divisors of 12.
4. `divisor_twelve_mod_eight_three_or_seven`: the other relevant residue classes leave only 3 among divisors of 12.
5. `divisor_sixteen_mod_sixteen`: the relevant residue classes leave only 4 and 8 among divisors of 16.
6. `coprime_not_both_even`: coprime natural numbers cannot both be even.
7. `k3_normalized_T_odd` and `k3_normalized_classification`: the k=3 normalized branch.
8. `k4_normalized_residue` and `k4_normalized_classification`: the k=4 normalized branch.
9. `k6_normalized_residue` and `k6_normalized_classification`: the k=6 normalized branch.

## CI evidence

- Core lemma: https://github.com/hang4309/hellogit/actions/runs/46166279886 (run 14, success).
- k=3/k=4: https://github.com/hang4309/hellogit/actions/runs/46168967062 (run 28, success).
- k=6: https://github.com/hang4309/hellogit/actions/runs/46169459506 (run 30, success).
- All builds used Lean 4.36.0, Mathlib v4.36.0, and explicit `lake build Main`.
- `#print axioms` reports only `propext`, `Classical.choice`, and `Quot.sound` for the formalized classification lemmas; no `sorryAx` or custom axiom.
- The workflow enforces `axiom-audit: true`; run 31 audited 40 declarations and passed the allowlist [propext, Classical.choice, Quot.sound].

## Theorem actually formalized

Under normalized hypotheses:
- gcd(x,y)=1;
- g*T=2(x+y);
- T+(x+y)^2=(k+2)*x*y;

the three cases are formally proved:
- k=3: T∈{1,5};
- k=4: T∈{2,3};
- k=6: T∈{4,8}.

## Not yet implemented

- The exact original rational equation and its equivalence to the integer equation.
- The normalization from a,b,gcd(a,b) to x,y,g and identification of the exact source statistic.
- The Vieta descent proof of k ∈ {3,4,6}, or an explicit source-citation boundary for the previously proved Remark 4.1.
- The composed final theorem with all six attainment witnesses.

The current Lean result proves the normalized classification branches, not yet the complete original conjecture.
