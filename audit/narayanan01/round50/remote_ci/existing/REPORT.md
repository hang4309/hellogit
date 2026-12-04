# Existing push CI audit for R50 publication

## Verdict

**PASS.** All six delegated existing workflows completed successfully for exact commit `c2bbf8f0fb06501bce6965617708048f1c9e2136` in `hang4309/open-math-research`. Each run is a `push` event, attempt 1. Each run has one job; every reported job step completed with conclusion `success`.

This audit reads remote metadata and completed job logs. It does not rerun mathematics, request workflow reruns, alter repository files, or write a branch.

## Exact runs and jobs

| Workflow | Run ID | Job ID | Job | Conclusion |
| --- | ---: | ---: | --- | --- |
| Narayanan research verification | [47311956120](https://github.com/hang4309/open-math-research/actions/runs/47311956120) | 144969265218 | narayanan | success |
| R49 missing slot unions | [47311955982](https://github.com/hang4309/open-math-research/actions/runs/47311955982) | 144969264748 | missing-slot-unions | success |
| R45 row restoration | [47311955981](https://github.com/hang4309/open-math-research/actions/runs/47311955981) | 144969265473 | row-restoration | success |
| R46 unequal row restoration | [47311955974](https://github.com/hang4309/open-math-research/actions/runs/47311955974) | 144969265340 | row-restoration | success |
| R47 matching exclusivity | [47311955999](https://github.com/hang4309/open-math-research/actions/runs/47311955999) | 144969264866 | matching-exclusivity | success |
| R48 matching conflicts | [47311956001](https://github.com/hang4309/open-math-research/actions/runs/47311956001) | 144969264955 | matching-conflicts | success |

The final run metadata confirms the exact head SHA, `push` event, and attempt 1 independently of the job names. Every job log records checkout of that same commit. All six logs report Lean 4.36.0, toolchain commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`.

## Checks actually executed

The research job successfully executed “Check mathematical notation and frozen evidence exceptions” and “Check original statement and exact root-word axioms.” Its log records:

```text
lake env lean audit/narayanan01/lean_axioms.lean
lake env lean audit/narayanan01/round44/lean_axioms.lean
```

It printed 23 theorem axiom closures for the Narayanan01 and R44 modules.

The R49 union job successfully executed “Check exact actual-slot and cluster-union contracts and axioms.” Its log records:

```text
lake env lean audit/narayanan01/round49/lean_axioms.lean
```

It printed the declarations and axiom closures of `zero_witness_subset`, `zero_witness_card`, `two_blocks_shared_zero_budget`, and `cluster_union_budget`.

The R45, R46, R47, and R48 jobs also executed their exact-statement/axiom steps successfully. Their logs printed 1, 1, 3, and 6 theorem axiom closures, respectively. All 38 printed closures across these six logs use only `propext`, `Classical.choice`, and `Quot.sound`; one R44 theorem uses the subset `[propext, Quot.sound]`. No collected log contains `sorryAx`.

## Source SHA256 values recorded by CI

These are the actual source hashes printed by the completed jobs. Repeated filenames have identical hashes across every job that prints them; no cross-run mismatch was found.

| Source | SHA256 |
| --- | --- |
| `Main.lean` | `97c41d8e7796901625fdc3861a4ef481d466f51ad61a018db3839b51938bc6f7` |
| `Narayanan01.lean` | `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9` |
| `Narayanan44RootWord.lean` | `8add3c2e212541d4a206eacb403c00dee5d9bd16ee964d9f08f989fcc7df7de8` |
| `Narayanan45RowRestoration.lean` | `685751d564150a2a6ec107f55acacf58e20164bbbd8cc98a0fcf0a72dd65ec19` |
| `Narayanan46RowRestoration.lean` | `c7cd92dca7bde649a52d1c3bd70d0a4e3b9e62570eacc58d08726c7efbef6283` |
| `Narayanan47MatchingExclusivity.lean` | `968f19c61369cb4539f9f0f5b887f7c2c26aa22f1ae8ef9bde7df87e7a9b0752` |
| `Narayanan48MatchingConflicts.lean` | `694037dd45a4348a21d17cb039ad2ef00f03ff971da9d68db7e48fd461e1badc` |
| `Narayanan49MissingSlotUnion.lean` | `9561fe1f886b3f5ca69e4e0c2c6137904386c588770c87ace95e8d77255aa07e` |

The parent audit independently checks repository source bytes against the target commit; this delegated audit supplies the CI-observed values.

## Log completeness and nonfatal diagnostics

The six decoded job logs are saved in full as `*_logs.log`, alongside the complete native connector JSON responses. `decoded_logs_manifest.json` records each log's byte count and SHA256. `existing_ci_verdict.json` includes final run/job metadata, all step statuses, per-job source hashes, all printed axiom closures, and the cross-run comparison.

Five logs contain a nonfatal cache-save contention message because another parallel job reserved the same cache key. The R48 log records successful cache saving. All subsequent theorem-check steps and all jobs succeeded. These messages are preserved and are not classified as theorem or CI failures.

Initial in-progress metadata and later completed metadata are both retained. No failures were replaced or silently retried. All files written by this delegated audit are confined to `audit/narayanan01/round50/remote_ci/existing/`.

