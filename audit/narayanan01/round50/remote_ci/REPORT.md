# Independent audit of R50 proof-commit push CI

## Verdict and revision

**PASS.** All seven push workflows, their seven jobs, and every reported job step completed successfully for exact proof commit [`c2bbf8f0fb06501bce6965617708048f1c9e2136`](https://github.com/hang4309/open-math-research/commit/c2bbf8f0fb06501bce6965617708048f1c9e2136). The complete logs confirm the expected Lean declaration checks and the N=52 replay. No source-hash, run-identity, axiom, or replay mismatch was found.

- Repository: `hang4309/open-math-research`
- Proof tree: `c6d740213d9b725c9c06519f2faebbfbb5636dab`
- Sole parent: `75b792cf370599aab8a231ac56c29f1f6371277c`
- Branch recorded by GitHub: `narayanan-01-20261201`
- Trigger and attempt: `push`, attempt 1 for every run
- Audit completed: `2026-12-04T10:06:49.150551+00:00`

The commit, tree, and parent were fetched independently through GitHub's Git-data API. Initial in-progress responses and final successful responses are retained. This report covers this proof commit only; any later evidence-seal commit has a separate CI identity.

## Actual runs and jobs

| Workflow | Run ID | Job ID | Conclusion |
| --- | ---: | ---: | --- |
| R50 coupled row restoration | [47311956215](https://github.com/hang4309/open-math-research/actions/runs/47311956215) | 144969264684 | success |
| Research verification | [47311956120](https://github.com/hang4309/open-math-research/actions/runs/47311956120) | 144969265218 | success |
| R49 missing slot unions | [47311955982](https://github.com/hang4309/open-math-research/actions/runs/47311955982) | 144969264748 | success |
| R45 row restoration | [47311955981](https://github.com/hang4309/open-math-research/actions/runs/47311955981) | 144969265473 | success |
| R46 unequal row restoration | [47311955974](https://github.com/hang4309/open-math-research/actions/runs/47311955974) | 144969265340 | success |
| R47 matching exclusivity | [47311955999](https://github.com/hang4309/open-math-research/actions/runs/47311955999) | 144969264866 | success |
| R48 matching conflicts | [47311956001](https://github.com/hang4309/open-math-research/actions/runs/47311956001) | 144969264955 | success |

All seven logs record the same checkout commit and Lean **4.36.0**, executable commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. The R50 run completed at `2026-12-04T10:03:22Z`.

## R50 declarations and axioms

The R50 workflow built `Narayanan50CoupledRestoration`, then actually ran:

```text
lake env lean audit/narayanan01/round50/lean_axioms.lean
python3 audit/narayanan01/round50/check_lean_axioms.py narayanan50-axioms.log
```

The decoded log prints all four definitions and the complete types of `withdrawal_fraction_contract`, `finite_combined_row_restoration`, `two_pool_increment_bound`, and `four_exit_three_halves_bound`. It prints all eight definition/theorem axiom closures. Every R50 closure is exactly:

```text
[propext, Classical.choice, Quot.sound]
```

The checker successfully binds the actual compiler output to the approved source and public-specification SHA256 values. There is no `sorryAx` in the successful R50 job output. The full compiler output is preserved in `r50_job_144969264684.log`; its extracted gate result is `r50_remote_axiom_result.json`.

The workflow compiles the public module and declaration driver. The earlier independent local wrapper verification remains a separate record. The original failed wrapper and its passing proof-only repair are both published with their original frozen hashes; this CI audit does not reclassify the failed attempt as a successful build.

## Exact published bytes

Independently fetched file content at the exact commit matches every pinned digest below. Each downloaded content's Git blob SHA1 was also recomputed and matched GitHub's returned blob ID.

| Artifact | SHA256 |
| --- | --- |
| R50 Lean implementation | `33f9219e738025636eef088a2c17fbb5e99e22ce9401c6d1afef6b6bf7522c19` |
| Approved public specification | `01bbea0e14e08aaf8bcd3622b7b825fd7b726287c1ef4a99fd801f15a15208f6` |
| Original specification-first wrapper | `8e06c65c1f742a169bb0d3bb13dc8de08aa92a9d7b3e12e2ce18a4e8f5070239` |
| Passing wrapper after proof-only repair | `3f757987bec0ff954cc95b9586de8d4cdd93bc79df95cad3a8a8d86ee49ccc63` |
| N=52 control source | `c92aa680289c3971e81db0373be54647396ea5a774aea96cb0714f779097880e` |

`remote_source_hashes.json` additionally records exact hashes of the workflow, Lean declaration driver, axiom checker, replay driver, toolchain file, and frozen replay receipt. It identifies the corresponding complete connector response for every file.

The actual CI source-hash lines are:

| Source | SHA256 recorded by CI |
| --- | --- |
| `Main.lean` | `97c41d8e7796901625fdc3861a4ef481d466f51ad61a018db3839b51938bc6f7` |
| `Narayanan01.lean` | `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9` |
| `Narayanan44RootWord.lean` | `8add3c2e212541d4a206eacb403c00dee5d9bd16ee964d9f08f989fcc7df7de8` |
| `Narayanan45RowRestoration.lean` | `685751d564150a2a6ec107f55acacf58e20164bbbd8cc98a0fcf0a72dd65ec19` |
| `Narayanan46RowRestoration.lean` | `c7cd92dca7bde649a52d1c3bd70d0a4e3b9e62570eacc58d08726c7efbef6283` |
| `Narayanan47MatchingExclusivity.lean` | `968f19c61369cb4539f9f0f5b887f7c2c26aa22f1ae8ef9bde7df87e7a9b0752` |
| `Narayanan48MatchingConflicts.lean` | `694037dd45a4348a21d17cb039ad2ef00f03ff971da9d68db7e48fd461e1badc` |
| `Narayanan49MissingSlotUnion.lean` | `9561fe1f886b3f5ca69e4e0c2c6137904386c588770c87ace95e8d77255aa07e` |
| `Narayanan50CoupledRestoration.lean` | `33f9219e738025636eef088a2c17fbb5e99e22ce9401c6d1afef6b6bf7522c19` |

Every repeated filename agrees across all seven jobs that printed it. Independently fetched parent/proof tree entries show identical Git blob IDs, modes, and types for Main, Narayanan01, and R44–R49. `preserved_source_git_blobs.json` records all eight comparisons. This check reads Git object identities and does not rerun the old mathematics.

## Exact N=52 replay

The successful R50 job executed `reproduce_witness.py --output /tmp/round50-n52-replay`. The replay ran only the named N=52 control, from `2026-12-04T10:03:12.788142+00:00` to `2026-12-04T10:03:20.015136+00:00`, and returned exit code **0**. The replay driver verified the frozen control-source digest and original evidence hashes before running, then compared all six newly generated scientific files. Every actual digest equals the frozen receipt's digest:

| Replayed file | Actual and expected SHA256 | Byte-identical |
| --- | --- | --- |
| `columns.json` | `06f330b64c1698650664a22ae459bfb3deee7eb1904a48c5f5c8b1c28e657f61` | yes |
| `graph.json` | `439dc17ebe2bc896108c293df3d90207be7b97ba3b80c836f5b18f2296373e7d` | yes |
| `inverse_slots.jsonl.gz` | `3fb3f163486bfc39465b28276c5f88b865359521f53e6ad2b872692bbbfc6226` | yes |
| `source_rows.jsonl.gz` | `741cc14100dba61fec487ea1e97dc054028b19cd8df09e63dc3924bf7d05b117` | yes |
| `summary.json` | `1cf46509b48b8e29c95d2434f19b0b2f963e866cbe452ac83e7afc498788e55b` | yes |
| `witness.json` | `e65796c69a51a0577e54d510f7590dfdcd3a871171be679387fc4d2eec1e9d9e` | yes |

This includes the complete source-row and inverse-slot compressed ledgers. `r50_remote_replay_result.json` preserves the exact command, times, exit status, source hash, and six comparisons. The audit itself requested no replay or workflow rerun.

## Existing research and union checks

The research job actually ran the notation/frozen-evidence check and the Narayanan01 and R44 declaration drivers, printing 23 axiom closures. The R49 job ran its actual-slot and cluster-union declaration driver, including `zero_witness_subset`, `zero_witness_card`, `two_blocks_shared_zero_budget`, and `cluster_union_budget`.

R45–R48 also executed their exact-statement/axiom steps. The six existing jobs printed 38 closures in total, all using only the same three standard axioms or a subset. No collected existing-job log contains `sorryAx`. See `existing/REPORT.md` and `existing/existing_ci_verdict.json` for exact step names and declarations.

Several parallel jobs reported nonfatal shared-cache save contention. Their subsequent theorem checks and final job conclusions succeeded; these diagnostics remain in the full logs.

## Evidence and scope

`ci_verdict.json` is the concise machine-readable result. Numbered JSON files preserve complete native GitHub request/response records. The complete R50 decoded log is `r50_job_144969264684.log` (49,935 bytes; SHA256 `f8987befaef8a1ccf87c16f1aaf5166c7041f5458ae2a03fd037c9122de103f6`). The six complete existing-job logs and their byte-count/hash manifest are under `existing/`. Extracted outputs supplement those full records.

The audit performed read-only GitHub operations and wrote only under this `remote_ci` directory. It made no commits, branch writes, source changes, manuscript changes, local mathematics reruns, or workflow rerun requests. Successful CI verifies the published finite algebraic interface and the named replay; it supplies no new graph theorem or claim about later commits.
