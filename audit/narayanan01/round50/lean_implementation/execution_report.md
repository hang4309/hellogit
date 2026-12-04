# R50 implementation execution report

## Final result

`Narayanan50CoupledRestoration.lean` implements exactly the four public definitions
and four named finite algebraic theorems in the approved public specification.
The final source compiles with pinned Lean 4.36.0 with exit code 0, empty stdout,
and empty stderr. The declaration/axiom printing driver also finishes with exit
code 0 and empty stderr.

Approved specification SHA256 (verified before reading):
`01bbea0e14e08aaf8bcd3622b7b825fd7b726287c1ef4a99fd801f15a15208f6`

Final source SHA256:
`33f9219e738025636eef088a2c17fbb5e99e22ce9401c6d1afef6b6bf7522c19`

Compiler executable:
`/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean`

Compiler version: Lean 4.36.0, commit
`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, Release.

## All compiler attempts

| Attempt | Started (UTC) | Elapsed seconds | Exit code |
| --- | --- | ---: | ---: |
| `005_implementation_attempt_01` | 2026-12-04T09:43:56.991202+00:00 | 12.981178 | 0 |
| `007_implementation_attempt_02` | 2026-12-04T09:44:22.245435+00:00 | 2.137290 | 0 |
| `008_declarations_and_axioms` | 2026-12-04T09:44:33.331735+00:00 | 1.676334 | 1 |
| `010_declarations_and_axioms_attempt_02` | 2026-12-04T09:44:45.488869+00:00 | 1.610720 | 0 |

1. The first implementation build succeeded with three deprecated `if_neg`
   alias warnings and one unused simp argument warning. Its source snapshot and
   complete output are preserved.
2. The final implementation build succeeded without warnings after replacing the
   aliases and removing the unused simp argument.
3. The first declaration-printing audit failed because `pp.width` is not a
   supported option in this pinned compiler. Its exit code 1 and full stdout are
   preserved; it is not described as a successful audit.
4. The final declaration-printing audit succeeded after removing that option and
   retaining standard notation. It prints all four definitions, all four public
   theorem types, and all eight axiom closures.

Each compilation has a `.json` record with the exact argument vector, working
directory, LEAN_PATH, source SHA256, actual UTC start/end times, elapsed duration,
exit code, stdout, and stderr. Each also retains separate `.stdout`, `.stderr`,
and `.source.lean` files. No failed compiler attempt was deleted or overwritten.

## Axiom and source audit

All four definitions and all four public theorems have exactly the standard
closure `[propext, Classical.choice, Quot.sound]`. No closure contains `sorryAx`
or any newly declared axiom. The successful output is
`010_declarations_and_axioms_attempt_02.stdout`.

The corrected whole-word source guard (`013_source_guard_corrected.json`) finds
no `sorry`, `admit`, `axiom`, or `opaque` tokens. Its nested `rg` exit code 1 means
no matches, and the enclosing assertion exits 0. The earlier guard
`012_source_guard.json` over-escaped its word-boundary expression and is retained
as superseded evidence; it is not used to establish the source-audit result.

## Specification coverage

- `withdrawal_fraction_contract`: proves all five conclusions from the four
  interval bounds. Its proof handles H = 0 explicitly and proves the positive-H
  cap from `(1-H)*(1-h) >= 0`.
- `finite_combined_row_restoration`: uses arbitrary nonnegative old weights and
  one actual finite pool set. It proves nonnegative increment, exact loss/addition
  balance, the three entrywise cases, entrywise nonnegativity, and conservation
  over the complete finite ambient type. No equal-cardinality or uniform-weight
  hypothesis is present.
- `two_pool_increment_bound`: has no ambient Fintype requirement. The proof
  splits the actual disjoint union once, bounds each pool sum from the stated
  coefficient bounds, combines them, and divides by the one actual A.card.
- `four_exit_three_halves_bound`: includes the three pairwise disjointness
  hypotheses, all three exact cardinalities 4, and coefficient ranges 0..1 and
  0..1/2. It invokes the two-pool result and derives the exact bound 3*c/2.

## Execution and scope boundaries

The project object directory is fresh and confined to
`audit/narayanan01/round50/lean_implementation/build/lib/lean`. LEAN_PATH contains
that directory and only dependency object directories below the provided pinned
package tree. No existing project object directory is used. The module imports
mathlib directly; no earlier project module object is needed.

Read access was limited to the hash-approved public specification, the public
R45/R46 source files, and compiler/dependency APIs. No reviewer files, probes,
root manuscript, witness analysis, rejected drafts, or other agent conversations
were read. Write operations were confined to the new module and this evidence
directory. No lakefile, workflow, or earlier module was edited; no commit or push
was attempted.

This is an implementation build and declaration audit, not independent
verification and not remote CI. The module proves no graph theorem and supplies
no graph-geometry, inverse-count, legal-exit, complete-W, selector, or main
permanent-inequality result.
