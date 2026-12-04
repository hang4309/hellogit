# ROUND48 independent Lean verification

## Result and exact scope

The delivered new source compiled independently with Lean 4.36.0. An independently written public-interface wrapper also compiled, checking the generic definitions, exact six-type table, full deletion-matching requirement, the six public theorem signatures, and separate actual matching premises for old rows and receiving columns.

All six actual `#print axioms` outputs contain exactly `[propext, Classical.choice, Quot.sound]`. No `sorryAx` or custom axiom occurs in those closures. No P0 or P1 discrepancy with the approved public matching specification was found.

This verifies necessary matching signatures only. It does not formalize graph adjacency, induced-support classification, the original selector, legal I-edge counts, all-pool avoidance, original K, complete W, normalization, restoration, structural slack, column capacity, common flow, or the arbitrary-n permanent inequality. This is local independent compilation, not branch CI.

This stage was separately authorized after the finite-control delivery froze. The frozen finite report describes the earlier finite-only stage; the actual later Lean execution is recorded here.

## Hash-first inputs and role separation

Both handed-off files were hashed and matched their announced values before either content was read:

| Input | SHA256 |
| --- | --- |
| public specification, copied as `source/PUBLIC_SPEC.md` | `f3be3774ef637fea91bd63d6747cb99ad81a67cd7b56f5c6fd5bd165e16cdc46` |
| `source/Narayanan48MatchingConflicts.lean` | `694037dd45a4348a21d17cb039ad2ef00f03ff971da9d68db7e48fd461e1badc` |
| unchanged public R47 dependency, copied as `source/Narayanan47MatchingExclusivity.lean` | `968f19c61369cb4539f9f0f5b887f7c2c26aa22f1ae8ef9bde7df87e7a9b0752` |

The verifier did not read the implementer's compilation results, another review, or another agent's auxiliary-proof output. The actual table was checked against the supplied allocation and the consecutive deletion matchings of the independently reconstructed T/U/V cycles.

The self-written wrapper and runner were frozen and their hashes communicated before execution:

| Verifier artifact | SHA256 |
| --- | --- |
| `source/R48FreshPublicWrapper.lean` | `ef645cfa6c9ed6361376539b9441d1efab5f103704a239d5f55d12ffc0009e73` |
| `run_fresh_lean.py` | `3ec5f62a0735898baaab3b5999c0eb76db7ad2c2f1d106412692d955cba2a53a` |

Neither the handed-off source nor the frozen wrapper was edited after compilation. All evidence files are in this scratch directory. No repository source, Git history, issue, or remote was modified by this verifier.

## Independent table and definition checks

The wrapper defines its expected roots, borrowed pairs, retained pairs, and complete deletion matchings independently, then checks equality for every constructor by case reduction. It also checks that actual `Active` uses both deletion edges and that actual `Repair` uses the physical root and the receiving matching's own retained pair.

| Kind | Actual root | Borrowed pair B | Retained pair C | Required full D |
| --- | ---: | --- | --- | --- |
| U6 | 6 | `{9,10}` | `{4,5}` | `{{9,10},{4,5}}` |
| U10 | 10 | `{5,6}` | `{4,9}` | `{{5,6},{4,9}}` |
| V6 | 6 | `{9,10}` | `{5,7}` | `{{9,10},{5,7}}` |
| V9 | 9 | `{5,7}` | `{6,10}` | `{{5,7},{6,10}}` |
| T8 | 8 | `{7,9}` | `{0,10}` | `{{7,9},{0,10}}` |
| T9 | 9 | `{7,8}` | `{0,10}` | `{{7,8},{0,10}}` |

Every labelled endpoint is mapped through the arbitrary `c : Fin 11 → V`. The generic definitions are checked by definitional equivalence against explicit root-membership, subset, endpoint-union, and intersecting-distinct-edge formulas. In particular, `RowConflict` is a structural witness and contains no active-uniqueness or capacity assumption.

The fifteen unordered kind pairs have the following actual root/edge conflicts:

| Pair | Witness |
| --- | --- |
| U6,U10 | root 10 is an endpoint in D(U6) |
| U6,V6 | edges 45 and 57 are distinct and meet at 5 |
| U6,V9 | root 9 is an endpoint in D(U6) |
| U6,T8 | borrowed edges 9-10 and 79 are distinct and meet at 9 |
| U6,T9 | root 9 is an endpoint in D(U6) |
| U10,V6 | root 6 is an endpoint in D(U10) |
| U10,V9 | root 9 is an endpoint in D(U10) |
| U10,T8 | root 10 is an endpoint in D(T8) |
| U10,T9 | root 9 is an endpoint in D(U10) |
| V6,V9 | root 9 is an endpoint in D(V6) |
| V6,T8 | borrowed edges 9-10 and 79 are distinct and meet at 9 |
| V6,T9 | root 9 is an endpoint in D(V6) |
| V9,T8 | root 9 is an endpoint in D(T8) |
| V9,T9 | retained edges 6-10 and 0-10 are distinct and meet at 10 |
| T8,T9 | root 9 is an endpoint in D(T8) |

The two T8 conflicts involving U6 or V6 need the borrowed edges. A retained-edge-only active definition would not supply those witnesses. The wrapper checks the full D definition directly, and the concrete public certificate derives the conflicts from the table and injectivity of c.

For receiving signatures, equal actual roots and injectivity leave only the distinct U6/V6 pair at root 6 or V9/T9 at root 9. The retained edges intersect at 5 or 10 respectively. T8 and T9 have the same retained pair but different roots; a single physical receiving root does not make them competing signatures.

## Exact theorem interfaces checked by compilation

The wrapper independently states and applies each of the following six public interfaces:

1. `generic_active_type_unique`, with arbitrary type indices I and vertices V, structural `hconflict`, an actual pairwise-disjoint matching M, and `Disjoint Q (M.biUnion id)`.
2. `generic_repair_type_unique`, with arbitrary I and V, a same-root structural edge-conflict hypothesis, and the receiving matching N's own pairwise-disjointness hypothesis.
3. `six_row_conflict`, with only the concrete table, injective c, and distinct kinds; no caller-supplied conflict assumption.
4. `six_repair_conflict`, with injective c, distinct kinds, and equality of their actual roots; no caller-supplied conflict assumption.
5. `six_active_type_unique`, with injective c, actual matching M, Q disjoint from all M endpoints, and the two full-deletion `Active` signatures.
6. `six_repair_type_unique`, with injective c, an actual matching N, one actual root, and the two `Repair` signatures.

No `Fintype I`, `Fintype V`, `DecidableEq I`, graph-order restriction, capacity assumption, or `M=N` equation is available to the wrapper. A further wrapper theorem uses unrelated M and N in one context and proves both uniqueness conclusions from their separate matching premises. Q can be any finite union of old odd-channel vertices; no fixed operated-channel restriction is hidden in the Lean signature.

## Actual clean-object compilation

The executable was:

`/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean`

The independently observed version was Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`.

The dependency path was obtained by an actual `lake env printenv LEAN_PATH` command, with all stdout, stderr, arguments, exit codes, and timestamps retained under `probe/`. Before compilation, the verifier removed the repository project object directory `.lake/build/lib/lean` from that path and prepended its own initially empty `objects/` directory. Mathlib/package/toolchain caches remained available. No implementer object directory was used.

The execution order and observed results were:

| Actual command stage | Exit code | stdout | stderr |
| --- | ---: | --- | --- |
| fresh compilation of public R47 source | 0 | empty | empty |
| fresh compilation of handed-off R48 source | 0 | empty | empty |
| compilation of independent wrapper | 0 | definitions, six theorem types, six axiom closures, four advisory linter warnings | empty |
| actual `lean --deps` on R48 source | 0 | own fresh R47 object path | empty |
| actual `lean --deps` on wrapper | 0 | own fresh R48 object path | empty |

`EXECUTION_RECEIPT.json` preserves the complete command arrays, cwd, actual dependency path, source hashes, UTC start/end times, exit codes, and SHA256/byte counts of full stdout/stderr files. The source compile occurred at 08:08:06–08:08:12 UTC on 2026-12-04. The wrapper was compiled next, followed by the two dependency checks.

The actual dependency output identifies:

`/workspace/scratch/b2c15bdc70ea/r48_fresh/lean_verification/objects/Narayanan47MatchingExclusivity.olean`

and

`/workspace/scratch/b2c15bdc70ea/r48_fresh/lean_verification/objects/Narayanan48MatchingConflicts.olean`.

Thus the new source was really compiled and the wrapper imported that new object, rather than merely importing a pre-existing R48 object.

The fresh R48 object SHA256 is `677b3b90c0c6e605cf55f8ce952229f190812700f66ed17a3bc926d34e8d23d5`. The wrapper object SHA256 is `f79317036647de6fac86aff276fb0fe8e67a28d3f1361792798b0f732ffcafc0`.

The four wrapper-only warnings report unused section `DecidableEq V` variables in definitional/table checks. They are advisory P2 diagnostics and remain verbatim in the evidence. No warning was suppressed, no failed attempt was overwritten, and no recompile was used to remove these harmless diagnostics. There were no failed compiler stages in this verification.

## Actual axiom closures and retained evidence

The full `logs/compile_R48FreshPublicWrapper.stdout` has SHA256 `01a9968292cc9b15f368c59d26e173ffa1579ff46739792fa9eaafc9328e5c83` and includes these six actual compiler outputs:

```text
'Narayanan48MatchingConflicts.generic_active_type_unique' depends on axioms: [propext, Classical.choice, Quot.sound]
'Narayanan48MatchingConflicts.generic_repair_type_unique' depends on axioms: [propext, Classical.choice, Quot.sound]
'Narayanan48MatchingConflicts.six_row_conflict' depends on axioms: [propext, Classical.choice, Quot.sound]
'Narayanan48MatchingConflicts.six_repair_conflict' depends on axioms: [propext, Classical.choice, Quot.sound]
'Narayanan48MatchingConflicts.six_active_type_unique' depends on axioms: [propext, Classical.choice, Quot.sound]
'Narayanan48MatchingConflicts.six_repair_type_unique' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The directory's `SHA256SUMS.txt` covers this report, source snapshots, the frozen runner and wrapper, environment probes, command receipts, full logs, and generated fresh objects. The actual source bytes remain the announced `694037dd...` handoff. This verification does not modify or enlarge the theorem's stated matching-only scope.
