# Independent addendum: second frozen revision

This addendum does not replace or edit `review_initial_ca10d8.md`.

## Identity

| Item | Identity |
|---|---|
| Main SHA-256 | `a2dae84c0632e6ea9fdf3a144d64c5e91d94eae63cdda8de6a380a0cf5dfad4d` |
| Main Git blob SHA-1 | `e836579c1d1ee892a07006cdcd2151f51ea9de4a` |
| Commit | `ece2f0fb33f2a6cfd7ab2216ac119888d44c0b74` |
| Frozen files | `revision2_frozen/` |
| Manifest | `revision2_manifest.json` |
| CI run / job | `46170045554` / `141056173718` |

The new local hash was verified before reading the revision. The remote file at the stated commit was independently fetched, its Git blob identity verified, and its bytes found identical to the frozen local file. Audit.lean and the workflow were also frozen and hash checked.

## Reviewed changes and statement finding

The revision makes Mathlib a public import; removes one simp argument from the existing modulo-8 proof; replaces the failing positivity tactic with an explicit positive-product argument; and adds original-variable theorems for the three source cases and a conjunction containing every necessity clause of Conjecture 4.2.

`miller_original_cases` now states the disjunction `(k=3 and statistic∈{1,5}) or (k=4 and statistic∈{2,3}) or (k=6 and statistic∈{4,8})`, with only a,b positivity and the original rational equation as premises. `miller_conjecture_4_2_complete` states the global range and each of the three per-k implications. The existing exact-range theorem still asserts global attainment of all six values.

**No statement weakening, new hidden premise, custom axiom, or algebraic error was found in these changes.** The positive-product reasoning is mathematically valid: x>0 implies x+y>0, hence gT=2(x+y)>0, which forces T>0. Whether the cited Lean name implements that inference is a separate compilation question.

A fresh subagent with no inherited conversation was given only the two frozen artifacts and the statement-check task. It independently verified the hash before reading and reported that the final complete theorem, statistic definition, and exact-range statement match the source and requested scope. It found no visible custom axioms/placeholders, hidden section parameters, or redefined arithmetic/gcd. That fresh check performed no compilation and is not represented as kernel validation.

The first review's 6.25-million-pair exact search need not be repeated: the input domains, equation, statistic, allowed values, and witnesses are unchanged. The added per-k clauses were already included in that independently executed check.

## Audit-gate execution

The revised Audit.lean restates the raw rational statistic and all source necessity clauses when importing Main. The revised workflow checks four final theorems and matches each quoted full theorem name, avoiding a collision between `miller_conjecture_4_2` and `miller_conjecture_4_2_complete`.

The reviewer extracted and executed the workflow's exact Python code using synthetic log files, without rewriting the gate. It accepted the ordinary-axiom case with all four theorem names, and rejected each tested `sorryAx`, custom axiom, missing base theorem with its longer-name sibling present, missing other theorem, duplicate axiom line, and malformed axiom line. The original gate also rejected the actual first failed-build log. Eight measured cases behaved as expected; see `probe_axiom_gates.py` and `axiom_gate_probe_results.json`. This bounded parser test does not certify every possible log or the external CI runner.

## Actual second CI outcome

**The second revision also failed compilation.** The run completed with failure at 2026-11-28 17:23:31 UTC. Its compiler diagnostics identify:

| Location | Observed error | Effect |
|---|---|---|
| Main.lean line 334 | Unknown constant `Nat.mul_pos_iff.mp` | Positivity proof remains unaccepted |
| Witness lines 454,456,458,460,462,464 | Invalid simp theorem `Nat.gcd`: expected a definition with an exposed body | Additional build errors in witness tactic arguments |

All four final theorem axiom lines include `sorryAx` through the normalization error recovery. The intended imported-statement and axiom-gate workflow steps were skipped after the initial build failed. A standard-axiom-only diagnostic for the standalone witness theorem does not override the nonzero overall build outcome.

Severity remains **P2 under the disclosed-candidate/acknowledged-limitation grading**, with **compiled-proof acceptance blocked**. No success had been claimed, so the review does not invent a P0 false-completion finding. No new mathematical/source-fidelity defect was detected. The original P2 source-packaging note is resolved at the statement level by the new complete theorem.

Evidence: [CI run](https://github.com/hang4309/hellogit/actions/runs/46170045554), `ci_run_46170045554_jobs.json`, and `ci_run_46170045554_job_141056173718.log`.

## Bounded verdict

The second revision correctly states the full source necessity and per-k clauses, and its exact-range theorem states global attainment. **It is still a failed proof candidate, not a compiled proof.** Another repaired hash and successful exact-commit build plus imported-statement/transitive-axiom checks are required before that status can change. No original code was modified by the reviewer; this remains an independent statement/verification review, not an originality certificate.
