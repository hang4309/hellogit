# ROUND45 independent final Lean semantic and compiler check

## Result and exact source

**PASS for the stated finite, equal-cardinality row-restoration contract.**

The source was hashed before inspection and again after the actual compiler invocation:

- Source: `Narayanan45RowRestoration.lean`
- SHA-256: `685751d564150a2a6ec107f55acacf58e20164bbbd8cc98a0fcf0a72dd65ec19`
- Hash unchanged across the check: **true**.
- Audit source: `audit/narayanan01/round45/lean_axioms.lean`
- Audit SHA-256: `7ef3f21e35e93e3f02cebe22acee8ddd1841dcd5fcbcc6a312719cc5c4b198c8`.

I inspected these final sources only for this check. I did not read other reviewers or implementation-attempt outputs, and made no repository edits.

## Semantic contract

The theorem is `Narayanan45RowRestoration.finite_row_restoration`. Its hypotheses are finite T; finite disjoint P and A; `P.card = A.card`; `0 < A.card`; nonnegative c and old f; `0 <= h <= 1`; `0 <= lambda t <= h` on P; and `f t = c` on P. None assumes the increment bound, balance equation, nonnegativity of the updated row, or complete-row conservation.

| Required property | How the final source establishes it |
|---|---|
| Actual aggregate loss | `withdrawnMass` sums `lambda t * c` on P. The proof `hmass` derives equality with the actual sum `sum_(t in P) lambda t * f t` using the initial constant-pool hypothesis. |
| Equal restoration increment | `repairIncrement` is `withdrawnMass / A.card`; positive cardinality supplies a strictly positive denominator. |
| Nonnegative bounded increment | The proof derives `0 <= withdrawnMass <= (h*c)*A.card` from the individual withdrawal bounds and equal cardinalities, then derives `0 <= repairIncrement <= h*c`. |
| Actual loss equals actual addition | `hbalance` proves actual summed loss equals `A.card * repairIncrement`. This right side is precisely the sum of the constant additions on A, as also expanded in the whole-row proof. |
| Pool-edge update | Disjointness gives updated value `(1-lambda t)*f t` on P. |
| Repair-edge update | Disjointness gives `f t + repairIncrement` on A. |
| All other edges | The updated value is exactly f outside both sets. |
| Whole-row nonnegativity | On P, `lambda <= h <= 1` and old f is nonnegative; on A, old f and the increment are nonnegative; elsewhere f is unchanged. |
| Complete-row conservation | The proof sums the defined update over every element of finite T, converts the actual pool/exits sums, and cancels the proved balance. Its conclusion is `sum_t restoredRow t = sum_t f t`. Unit-row preservation is an immediate specialization. |

The formal parameter c is an arbitrary nonnegative constant. The application substitution `c = beta/W` and the fact that W is the complete normalization belong to the mathematical application, rather than being facts derived by this generic accounting theorem.

The theorem does **not** formalize graph legality, selector recovery, completeness of the chosen pool/exit sets for a graph row, or common-column capacity. It requires equal positive cardinalities and does **not** prove an `a>d` twin lemma. The source header accurately states these limits.

## Actual compiler invocation and observed output

Exactly one requested audit command was run for this separate check:

```text
lake env lean audit/narayanan01/round45/lean_axioms.lean
```

Working directory: `/workspace/scratch/b2c15bdc70ea/open-math-research`.

PATH was prefixed by `/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin`; the resolved lake executable was that directory's `lake`.

| Observed field | Value |
|---|---|
| Exit code | **0** |
| Started UTC | `2026-12-04T05:43:06.107340+00:00` |
| Finished UTC | `2026-12-04T05:43:08.701195+00:00` |
| Elapsed seconds | `2.593841601999884` |
| Stdout bytes | `1338` |
| Stderr bytes | `0` |

The actual `#check` output prints the expected hypothesis list and every required conclusion above. The actual axiom output is:

```text
'Narayanan45RowRestoration.finite_row_restoration' depends on axioms: [propext, Classical.choice, Quot.sound]
```

No `sorryAx` appears. This records the successful requested import/check/axiom audit, not a claim that the graph-level proof has been formalized. No CI was run.

Directly captured files are `r45_fresh_lean.stdout.txt`, `r45_fresh_lean.stderr.txt`, and `r45_fresh_lean.status.json`, all outside the repository. The status file includes the full command, real timestamps, exit code, exact hashes, and captured-output paths.
