# Final independent addendum: successful third frozen revision

## Verdict

**Approve the bounded formalization claim for the exact artifact identified below.** The final declarations faithfully express the source conjecture's global necessity and per-k clauses, and the exact-range theorem includes global attainment of all six values. The exact-commit CI log shows successful compilation, successful import-time checks of the raw original formulas, and only the standard axioms `propext`, `Classical.choice`, and `Quot.sound` in the dependencies of all four audited final theorems.

No unresolved P0 or P1 statement/integrity finding was detected. The compilation blockers in the first two frozen candidates are resolved in this revision. The review does not certify originality, priority, human peer-review acceptance, or the correctness of the entire Lean/compiler/library/CI trusted base.

## Frozen identity

| Item | Identity |
|---|---|
| Main SHA-256 | `97c41d8e7796901625fdc3861a4ef481d466f51ad61a018db3839b51938bc6f7` |
| Remote commit | `45d4267cf037dbed18a3b62f72c5bdcc9b6f708f` |
| Repository / branch | `hang4309/hellogit` / `lean-complete-proof-20261129` |
| CI run / job | `46170355328` / `141057133228` |
| Frozen files | `revision3_frozen/` |
| File identity manifest | `revision3_manifest.json` |
| Source | arXiv:2605.19083v2, Conjecture 4.2, cached HTML `S4.Thmthm2` |
| Cached-source SHA-256 | `ea73af2c07a7910ac6c833619f9653bd69eb284f0beb2f73f894b222131d9525` |
| Observed compiler | Lean 4.36.0, compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9` |
| Locked Mathlib revision | `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` |

The reviewer recomputed and matched the supplied SHA-256 before reading this revision. The remote Main.lean was independently fetched at the stated commit, its Git blob identity recomputed against the returned tree, and its bytes confirmed identical to the local frozen copy. The tree identities for Audit.lean, the workflow, lakefile.lean, lean-toolchain, and lake-manifest.json were checked against the previously frozen bytes before copies were included in the final snapshot. This ties the reviewed statements and audit commands to the exact successful commit, rather than to a moving branch name.

The two historical reports remain unchanged: `review_initial_ca10d8.md` and `review_revision2_a2dae8.md`. Their failed CI results are not being relabeled as successful.

## Exact statement correspondence

`miller_statistic a b` is definitionally the rational number

`2 * ((a : ℚ) + (b : ℚ)) / (Nat.gcd a b : ℚ) ^ 2`.

`miller_conjecture_4_2_complete` has exactly the relevant data and premises: arbitrary natural a,b, arbitrary integer k, a>0, b>0, and the source equation with both divisions in `ℚ`. Its conclusion is the conjunction of:

1. The statistic belongs to {1,2,3,4,5,8}.
2. If k=3, the statistic belongs to {1,5}.
3. If k=4, the statistic belongs to {2,3}.
4. If k=6, the statistic belongs to {4,8}.

`miller_original_cases` additionally expresses the disjunction of those three k/statistic cases. `miller_exact_range` states, for arbitrary rational t, that t belongs to the six-element set if and only if there exist positive natural a,b and an integer k satisfying the original rational equation with statistic t. That is the requested global exact-range assertion.

Positive naturals represent every positive integer in the source. No final premise assumes a bound, coprimeness of the original pair, a preselected k, integrality of the statistic, a normalized equation, or the desired classification. The proof derives the nonnegativity needed to convert arbitrary integer k to a natural helper coefficient. The statistic uses fully qualified standard `Nat.gcd`, with a genuinely squared denominator. No custom arithmetic/gcd definition, local notation/instance change, hidden section hypothesis, authored custom axiom, `sorry`, `admit`, `native_decide`, unsafe proof shortcut, or external proof oracle was found in the inspected source.

The fresh context-free statement check performed on revision two found the same correspondence and no hidden hypotheses. Direct comparison shows that every final declaration statement and the statistic definition is unchanged in revision three.

## Changes from the second revision

The entire diff consists of two proof-script adjustments:

- The already-established fact `0 < g*T` now proves `0 < T` by contradiction: nonpositivity of the natural T yields T=0, contradicting the positive product. This inference is mathematically valid without extra assumptions.
- The six witness calls no longer request direct unfolding of the opaque `Nat.gcd` definition; they retain the same witnesses and target formulas.

Audit.lean and the workflow are byte-identical to revision two. The revised code does not remove a premise from an intermediate obligation, weaken a conclusion, change a witness, or alter the meaning of the final problem.

## Successful CI evidence, independently inspected

The reviewer fetched the GitHub Actions job status and complete job log directly. It did not rely solely on the implementer's success report or a green badge.

| Check | Observed evidence |
|---|---|
| Exact checkout | The log's `git log -1 --format=%H` output is `45d4267cf037dbed18a3b62f72c5bdcc9b6f708f` |
| Compiler version | The log identifies Lean 4.36.0 and the compiler commit above |
| Initial build | `Build completed successfully (18252 jobs).` at 17:26:52 UTC |
| Explicit target build | `lake build Main` succeeds, with the same successful build message at 17:27:17 UTC |
| Imported original statements | `lake env lean Audit.lean` succeeds; Audit.lean directly restates the raw rational statistic, global exact range, and all source per-k necessity clauses |
| Axiom gate | The exact-name, allowlist-based Python gate succeeds for all four final theorem names |
| Workflow statuses | Initial build, explicit target build, and exact-statement/axiom-check steps all report `success` |

The actual raw Audit.lean output, distinct from earlier build-message replays, reports:

| Final theorem | Complete reported axiom set |
|---|---|
| `miller_conjecture_4_2` | `propext`, `Classical.choice`, `Quot.sound` |
| `miller_exact_range` | `propext`, `Classical.choice`, `Quot.sound` |
| `miller_original_cases` | `propext`, `Classical.choice`, `Quot.sound` |
| `miller_conjecture_4_2_complete` | `propext`, `Classical.choice`, `Quot.sound` |

No `sorryAx` or custom axiom occurs in these four dependency sets. The successful job contains no compiler-error diagnostic. The reviewer also ran `verify_successful_ci_evidence.py`, which independently checks the frozen file manifests, exact checkout/version evidence, both build-success messages, step statuses, and exactly one raw axiom line per audited theorem. It exited 0 and saved `revision3_ci_verification.json`. This script checks fetched evidence; it does not claim to be a separate local Lean compilation.

Evidence: [exact successful CI run](https://github.com/hang4309/hellogit/actions/runs/46170355328), `ci_run_46170355328_jobs.json`, and `ci_run_46170355328_job_141057133228.log`. The full log SHA-256 is `ee9db29e5190284f048b42906e1e0a967e05da351b6232e1295b351a8df3cfdf`.

## Independent arithmetic and adversarial checks retained

The mathematical statement and witnesses did not change, so the first review's exact search is still applicable: all 6,250,000 ordered positive pairs with a,b≤2500 were inspected, yielding 37 integral-equation solutions, all in the stated global and per-k sets. All six explicit witnesses were checked with exact fractions, 22,500 pairs independently cross-checked the integral-filter equivalence, 34 non-diagonal solutions satisfied the descent checks, and the three residue tables were independently enumerated. No counterexample was found in that bounded domain.

The tests also distinguished wrong integer-division and unsquared-gcd mutants. Separately, eight executed workflow-parser probes behaved as expected, including rejection of the first failed-build log, injected `sorryAx`, a custom axiom, missing or duplicate theorem lines, and a longer-name/prefix collision. These tests are supporting evidence, not a substitute for the successful Lean proof and not an assertion of exhaustive security testing.

## Final severity and scope

- **P0:** none found for the reviewed mathematical/source-fidelity and exact-commit verification claims.
- **P1:** no hidden-premise, custom-axiom, arithmetic-redefinition, or tested axiom-gate bypass found.
- **Resolved historical limitations:** both earlier candidate compilation failures; the first candidate's missing original-variable packaging of the per-k clauses.
- **P2 residual scope:** this is a same-environment source/evidence review with a separately fresh statement reader and independent arithmetic tests. The reviewer inspected actual remote CI output but did not run a second Lean build on a distinct machine. Originality and publication priority were not assessed.

The defensible conclusion is: **this exact hash and commit successfully formalize and prove the stated Conjecture 4.2 necessities and the global six-value exact range in the recorded Lean/Mathlib environment, with the reported standard axiom dependencies.** That conclusion is tied to these frozen bytes and this observed successful run.
