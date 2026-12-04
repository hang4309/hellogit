# Independent ROUND46 Lean semantic and execution audit

## Result

The delivered `Narayanan46RowRestoration.finite_row_restoration_at_most_twice` has the supplied finite-row specification and compiled successfully with Lean 4.36.0. The actual imported R45 definitions were inspected, copied without alteration into an independent scratch build, and compiled there before compiling the delivered R46 source. The test did not consume the root agent's R45/R46 compiled modules.

All four actual commands (version, R45 compilation, R46 compilation, and independent signature/axiom check) exited 0. Each command, start/end timestamp, exact source hash, and the explicitly constructed `LEAN_PATH` is recorded in `r46_fresh_lean_execution.json`; each command has separate stdout and stderr. The raw axiom result is `[propext, Classical.choice, Quot.sound]` for R45, R46, and the independently written public-spec wrapper. No `sorryAx` occurs. A source scan found no `sorry`, `admit`, or custom `axiom` declaration in either delivered module.

## Actual definitions

The imported R45 definitions are unchanged:

- `withdrawnMass P lambda c = sum over P of lambda(t)*c`.
- `repairIncrement P A lambda c = withdrawnMass P lambda c / |A|`.
- `restoredRow(t) = f(t) - [t in P] lambda(t) f(t) + [t in A] repairIncrement`.

Their actual Lean printout is in `r46_fresh_lean_public_spec_and_axioms_stdout.txt`.

## Hypotheses and exact conclusions

The theorem requires a finite full target type, a decidable equality, finite pool and exit sets P and A, disjointness, `P.card <= 2*A.card`, `0 < A.card`, an explicit `0 <= c`, an explicit `0 <= h <= 1`, `0 <= lambda(t) <= h` on P, global `f(t) >= 0`, and `f(t)=c` on P. The explicit sign assumptions remain when P is empty; no vacuous pool equality is used to infer the sign of c.

It concludes all of the following together:

1. The equal repair increment is nonnegative and at most `2*h*c`.
2. The actual finite withdrawal sum `sum_{t in P} lambda(t)*f(t)` equals `|A|*repairIncrement`.
3. Each pool coordinate is `(1-lambda(t))*f(t)`.
4. Each exit coordinate is `f(t)+repairIncrement`.
5. Every other coordinate is unchanged.
6. Every final coordinate is nonnegative.
7. The sum over the complete finite target type is preserved.

The source proof derives the loss bound by summing `lambda(t)*c <= h*c` and then applying `|P| <= 2|A|`. It does not assume the finite withdrawal bound, a final receiving-column capacity, the desired final row conservation, or the original row sum being one. The final full sum equality is proved from the actual finite withdrawal/addition balance.

The separately authored `r46_fresh_LeanCheck.lean` states the public specification independently and applies the delivered theorem with exactly those inputs. Its successful compilation checks that no extra hidden capacity or conservation premise is needed.

## Relation to the named numerical control

For each of the two selected old directed rows of the named control, the literal enumeration yields four actual pool edges and two actual exits. Here the old normalized edge is c=1/32, withdrawal is complete (lambda=h=1), the combined loss is 1/8, and the equal increment is 1/16. Thus the factor-two bound is attained on that row: `1/16 = 2*1*(1/32)`.

These graph-specific cardinalities, legal I edges, full-W normalization, selectors, and receiving-column inverse inventory are established only by the separate named literal enumeration. They are not formalized by this Lean module. The Lean result is a finite-row accounting theorem, not an all-graph common-flow theorem, a column-capacity theorem, or a proof of the Narayanan conjecture.

## Source identity

- R45 source SHA256: `685751d564150a2a6ec107f55acacf58e20164bbbd8cc98a0fcf0a72dd65ec19`.
- Delivered R46 source SHA256: `c7cd92dca7bde649a52d1c3bd70d0a4e3b9e62570eacc58d08726c7efbef6283`.
- The scratch and repository R46 sources were separately hashed before reading and were byte-identical.
