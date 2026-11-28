# Independent review of the first frozen formalization candidate

## Reviewed identity and conclusion

The requested source-statement translation is faithful at the level of its intended declarations. No mathematical counterexample or hidden final premise was found. **This particular frozen artifact is not a successfully compiled formal proof.** Its actual CI run failed, and the final axiom output contains Lean's error-recovery `sorryAx`.

This report is limited to the following immutable identity:

| Item | Identity |
|---|---|
| Local handoff | `/workspace/scratch/42cdc91a26a8/lean_work/Main.lean` |
| Frozen review copy | `remote_frozen/Main.lean` |
| Main SHA-256 | `ca10d889038dcf706f96684791765b38e1e7ce755cf7f55d827df2ea2d8420ed` |
| Main Git blob SHA-1 | `04bf64ac3e8e2221775b8cb600e8e9561269d3aa` |
| Remote commit | `27efac8b77788e2d11f97e90be6931459aa9d818` |
| Repository / branch | `hang4309/hellogit` / `lean-complete-proof-20261129` |
| CI run / job | `46169670974` / `141055000712` |
| Source | arXiv:2605.19083v2, Conjecture 4.2, HTML element `S4.Thmthm2` |
| Cached-source SHA-256 | `ea73af2c07a7910ac6c833619f9653bd69eb284f0beb2f73f894b222131d9525` |

The supplied Main hash was computed and matched before the file was read. The remote file was fetched at the exact commit, its Git blob identity was recomputed, and its SHA-256 was confirmed to equal the local handoff hash. The workflow, Audit.lean, dependency manifest, and status documents were similarly frozen and hashed before review; see `remote_manifest.json`. Subsequent revisions are outside this report and receive separate addenda.

## Independence and methods

The reviewer did not draft or change the proof, did not write a fix, and made no remote repository mutation. Methods were:

1. Read the actual conjecture in the supplied cached HTML, including its three “Moreover” clauses.
2. Read all 524 lines of frozen Main.lean and inspect the final declarations and their dependency chain.
3. Scan for authored axioms, placeholders, unsafe/native proof shortcuts, hidden section parameters, redefinitions, notation/instance changes, and custom elaboration.
4. Design and execute a separate exact-arithmetic search and six-witness check using Python integer arithmetic and `fractions.Fraction`.
5. Fetch the exact CI run and full job log directly, distinguish source errors from environment errors, and inspect the imported-statement audit and axiom gate.
6. Execute the frozen workflow's exact Python gate on the actual failed-build output; it rejected the `sorryAx` dependencies.

This is a statement/proof-structure review with bounded execution evidence. It is not an originality search, a certificate of novelty, or a review of all imported library/kernel source.

## Statement fidelity

The source equation is `(a+2)/b + (b+2)/a = k`, with positive integers a,b and integral k. Its statistic is `2(a+b)/gcd(a,b)^2`.

| Requirement | Frozen implementation | Finding |
|---|---|---|
| All positive integer a,b | `a b : ℕ`, with explicit `0 < a`, `0 < b` | Faithful representation of the positive integers |
| Arbitrary integer k | `k : ℤ` in final theorem | No assumption that k is already 3, 4, or 6 |
| Rational division | Both operands are explicitly cast into `ℚ` | No natural-number or integer division in the final equation |
| Exact statistic | `miller_statistic` at lines 440–441 | Numerator and squared gcd denominator match the source |
| Standard gcd | Fully qualified `Nat.gcd a b` | No replacement gcd definition or instance found |
| Six allowed values | `({1, 2, 3, 4, 5, 8} : Finset ℚ)` | Correct list and rational element type |
| Necessity | `miller_conjecture_4_2` at lines 487–507 | Only positivity and the original equation are final hypotheses |
| All six attainable | `miller_exact_range` at lines 510–520 | Correct iff between membership and existence of an admissible pair and integer k |

The natural-number coefficient used by helper lemmas does not narrow the final theorem's domain: the proof derives nonnegativity of integer k from the rational equation, obtains the exact `toNat` coercion identity, and only then invokes the helpers. Positive a,b exclude zero denominators. No final hypothesis assumes normalization, coprimeness of the original pair, integrality of the statistic, a finite bound, or the desired k classification.

The cached source additionally gives k=3 ⇒ statistic in {1,5}, k=4 ⇒ {2,3}, and k=6 ⇒ {4,8}. The first frozen file contains corresponding normalized classification lemmas, but its two final named theorems package only the combined range and global attainment. The narrow claim assigned for review is therefore faithful; identifying those two final theorem statements alone with every clause of the source would need this scope qualification.

## Mathematical proof structure

No algebraic defect was found in the intended dependency chain:

1. Clearing nonzero rational denominators gives `a²+b²+2(a+b)=kab`.
2. With g=gcd(a,b), x=a/g, y=b/g, the script proves gx=a, gy=b, and gcd(x,y)=1. It proves the inequality needed before defining the natural-number subtraction `T=kxy−(x²+y²)`, so truncation is not being treated as integer subtraction without justification.
3. Normalization yields `gT=2(x+y)`, `T+(x+y)²=(k+2)xy`, and the exact identity `g²T=2(a+b)`. The intended positivity argument for T is mathematically valid, although the first submitted tactic script failed to establish it.
4. For a<b, the Vieta companion c=ka−b−2 satisfies bc=a(a+2), c>0, and c<b. The strict inequality follows because b≥a+1 gives b²>a(a+2). Thus the pair sum decreases; strong induction reduces to a=b. The diagonal identity gives k=3,4,6.
5. Since gcd(x+y,xy)=1, the normalized equation makes T coprime to xy. The scale identity and shape equation give `T | 2(k+2)xy`, hence `T | 2(k+2)`.
6. Residues modulo 2,8,16 intersect those divisors to yield {1,5}, {2,3}, and {4,8}. The modulo-16 table uses ordinary Lean `decide`; no `native_decide`, custom oracle, or axiom declaration occurs in the source.

These observations explain why the strategy appears mathematically sound. They do not substitute for successful elaboration and kernel checking of the file.

## Actually executed exact-arithmetic checks

Command: `python independent_exact_checks.py`, exit status 0. The script first verifies the frozen artifact hash. It enumerates **every ordered positive pair 1≤a,b≤2500**, without selecting k from the desired list or generating pairs from favored seed orbits. Integer remainder finds every integral value of `(a²+b²+2(a+b))/(ab)` in that finite domain; direct `Fraction` evaluation then checks the original equation for each survivor.

| Measured quantity | Observed result |
|---|---:|
| Ordered pairs examined | 6,250,000 |
| Integral-equation solutions | 37 |
| Counterexamples in that finite domain | 0 |
| Direct Fraction/filter equivalence checks, including non-solutions | 22,500 |
| Non-diagonal descent checks | 34 |

| k | Statistic | Number of ordered solutions in the tested square |
|---:|---:|---:|
| 3 | 1 | 7 |
| 3 | 5 | 8 |
| 4 | 2 | 7 |
| 4 | 3 | 6 |
| 6 | 4 | 5 |
| 6 | 8 | 4 |

Every enumerated solution was also checked against the exact normalization identities, positivity of T, the divisor constraint, and the relevant per-k classification. Independent residue enumeration produced exactly {1} modulo 2 for k=3; {2,3,7} modulo 8 for k=4; and {4,7,8,15} modulo 16 for k=6. Their divisor intersections were respectively {1,5}, {2,3}, {4,8}.

The six claimed witnesses were independently evaluated:

| Statistic | a | b | k | gcd(a,b) |
|---:|---:|---:|---:|---:|
| 1 | 4 | 4 | 3 | 4 |
| 2 | 2 | 2 | 4 | 2 |
| 3 | 2 | 4 | 4 | 2 |
| 4 | 1 | 1 | 6 | 1 |
| 5 | 4 | 6 | 3 | 2 |
| 8 | 1 | 3 | 6 | 1 |

Negative controls demonstrate that the test distinguishes two relevant wrong translations. Replacing rational division with floor division admits a=1,b=2,k=5, although the true rational sum is 11/2 and the statistic is 6. Removing the square on gcd gives statistic 10 at the valid pair (4,6), where the correct statistic is 5. These are counterexamples to deliberate mutants, not to the submitted statement.

Complete machine-readable evidence is in `exact_check_results.json` and `enumerated_solutions.json`. Finite enumeration is not a proof of the unbounded theorem.

## Actual CI findings and severity

The review assignment explicitly said compilation was pending, and the frozen STATUS.md likewise makes no successful complete-formalization claim. The adversarial-review severity labels below therefore concern the claim actually made, not an invented claim of completion. A disclosed missing verification gate is P2 under that protocol's acknowledged-limitation category, but it remains an absolute blocker for calling this artifact a checked proof.

| Finding | Severity relative to disclosed candidate status | Impact |
|---|---|---|
| Main.lean line 333: `omega could not prove the goal` in positivity of T | P2, acknowledged verification limitation; **compiled-proof acceptance blocked** | Normalization proof not accepted |
| Lines 445,474,491,515: `Unknown identifier Finset`; compiler reports its declaration is imported privately | P2, acknowledged verification limitation; **compiled-proof acceptance blocked** | Public final statements do not elaborate in this module environment |
| Final axiom output includes `sorryAx` | Consequence of the above; **compiled-proof acceptance blocked** | Cannot advertise standard-axiom-only proof for this hash |
| Source's per-k clauses not packaged in original-variable final declarations | P2 scope note | Does not falsify the assigned narrow global-range claim |

There is no P0 mathematical statement mismatch or false completion claim established by this review, and no P1 bypass was found. The CI failure is not evidence of a false conjecture. It is evidence that this exact proof script is incomplete as an accepted Lean artifact.

The job log reports the source errors at 2026-11-28 17:19:13 UTC, then `error: build failed` and process exit code 1. The explicit target build and imported-statement/axiom-gate steps were skipped after the initial build failure. The source contains no authored `sorry`, but Lean's diagnostic recovery prints dependencies containing `sorryAx`; those diagnostic declarations are not a successful proof result.

Evidence: [CI run](https://github.com/hang4309/hellogit/actions/runs/46169670974), `ci_run_46169670974_jobs.json`, and `ci_run_46169670974_job_141055000712.log` (SHA-256 `d11a146defb211d446cc4bf6f9070f52ca0ca1f20bdc031b32df717220c05a47`).

## Bounded verdict

**Approve the intended translation of the assigned global-range/attainment statement, with the per-k packaging qualification. Withhold all successful-formal-proof approval for this frozen hash.** No hidden final assumptions or authored custom axioms/oracles were found. Mathematical structure and finite checks support the candidate, but the observed compilation failure is decisive for proof acceptance. Any repaired artifact requires a new identity, successful exact-commit compilation, an imported raw-statement check, and the final transitive axiom audit.

This review does not establish originality, publication priority, or human peer-review acceptance.
