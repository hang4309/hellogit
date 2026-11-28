# Formalization scope

The complete proof is at tested commit `45d4267cf037dbed18a3b62f72c5bdcc9b6f708f`;
[run 46170355328](https://github.com/hang4309/hellogit/actions/runs/46170355328)
succeeded. [FORMALIZATION.md](FORMALIZATION.md) is the full reproduction and
trust-boundary report.

| Obligation | Checked declaration(s) |
| --- | --- |
| Rational denominator clearing | `rational_equation_to_integer` |
| Gcd factorization, coprimality, positive T, exact squared-gcd ratio | `original_integer_to_normalized` |
| Primitive divisor bound | `normalized_divisibility` |
| k=3 parity and classification | `k3_normalized_T_odd`, `k3_normalized_classification` |
| k=4 residue and classification | `k4_normalized_residue`, `k4_normalized_classification` |
| k=6 finite ring certificate and classification | `k6_residue_table`, `k6_normalized_residue`, `k6_normalized_classification` |
| Strict Vieta descent and coefficient classification | `vieta_strict_descent`, `vieta_coefficient_classification` |
| Global conclusion with original hypotheses | `miller_conjecture_4_2` |
| All source per-k clauses with original hypotheses | `miller_original_cases`, `miller_conjecture_4_2_complete` |
| Six witnesses and exact value set | `miller_six_values_attained`, `miller_exact_range` |
| Independent imported raw statement | Three examples in Audit.lean |
| Final axiom dependencies | Four printed final declarations plus workflow allowlist gate |

Every mathematical bridge needed for this particular source conjecture is now
implemented and compiled. Remaining research questions are originality,
attribution review, and external human assessment; they are not additional
assumptions in the Lean theorem.
