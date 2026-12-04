# R55 Lean implementation report

This is an implementation self-test report. Independent verification uses the separately frozen contract and a fresh dependency build.

## Production deliverable

- File: `Narayanan55TwoShort.lean`
- SHA256: `7efc67d22f82310f6c034a7470dd64293f5bb16a31abc6bc7e153a8c0568bbbe`
- Public specification SHA256: `7b29a95ede01584c9a367887f8e2c53aa1aa46abb2f1f8c33e8078b2dd597fb0`
- Exactly 12 public definitions and 9 public theorems.
- The public definition block matches PUBLIC_SPEC verbatim; every full theorem signature matches after whitespace normalization.
- The source contains no `sorry`, custom `axiom`, or `native_decide`.
- Imports unchanged `Narayanan54SharedCoreC4`; no pre-existing Lean source, public spec, workflow, independent test, or HANDOFF was modified.

## Proof structure

The parameter certificate establishes all three complete ceilings for every real x >= 28 using nonnegative factorizations. The original one-core gate uses real subtraction and integer threshold rounding; the two-core exclusion bounds the original max numerator. The shared pool bound sums a disjoint partition of the actual set once. The two-circle repair compares each actual B sum to its corresponding actual N sum, then sums over the disjoint physical circles. The complete long column derives the normalized upper bound from actual original K, the literal qualified filter, and the original raw mass, and combines it with the two-short baseline. Its residual identity follows from the raw-mass budget and the exact gate/normalization sum split. The double-positive theorem uses the original R50 withdrawal definition and contract.

## Actual self-test results

- Final production compile exit: `0`.
- Final production attempt: `audit/narayanan01/round55/lean_implementation/attempt_20261204T180432_245439Z_Narayanan55TwoShort`.
- Nine full type prints and nine axiom prints exit: `0`.
- Type/axiom attempt: `audit/narayanan01/round55/lean_implementation/attempt_20261204T180502_968401Z_ImplementationAxiomSelfCheck`.
- Each of the nine axiom closures is exactly `[propext, Classical.choice, Quot.sound]`.
- Lean binary: `/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean`.
- The recorded command uses the existing R54 implementation object cache and pinned package build paths solely for implementation self-testing.

Reproduce the implementation self-test with:

```bash
python audit/narayanan01/round55/lean_implementation/compile.py
python audit/narayanan01/round55/lean_implementation/compile.py audit/narayanan01/round55/lean_implementation/ImplementationAxiomSelfCheck.lean
```

Every attempt directory preserves its exact source, command/environment, stdout, stderr and return code. Compilation failures were retained, not replaced by later successes. The 5 failed production attempts were elaboration/tactic issues: product notation rewriting, reduction of Fin case conditionals, and normalization of the one-core scalar bound. No public signature was changed to resolve a failure. Remaining successful-build messages are only lint warnings about redundant tactic syntax and deliberately retained unused public hypotheses.

## Attempt log

| Attempt | Exit | Error sites |
|---|---:|---|
| `attempt_20261204T175845_892220Z_Narayanan55TwoShort` | 0 | none |
| `attempt_20261204T175908_328133Z_Narayanan55TwoShort` | 0 | none |
| `attempt_20261204T180016_923472Z_Narayanan55TwoShort` | 1 | Tactic `rewrite` failed: Did not find an occurrence of the pattern |
| `attempt_20261204T180123_754613Z_Narayanan55TwoShort` | 1 | unsolved goals |
| `attempt_20261204T180214_071747Z_Narayanan55TwoShort` | 0 | none |
| `attempt_20261204T180241_395978Z_Narayanan55TwoShort` | 1 | linarith failed to find a contradiction |
| `attempt_20261204T180333_956040Z_Narayanan55TwoShort` | 1 | Type mismatch |
| `attempt_20261204T180408_189091Z_Narayanan55TwoShort` | 1 | Type mismatch |
| `attempt_20261204T180432_245439Z_Narayanan55TwoShort` | 0 | none |
| `attempt_20261204T180502_968401Z_ImplementationAxiomSelfCheck` | 0 | none |

## Isolation

The implementer and scalar implementation helper read the sanitized public specification, permitted existing production sources and mathematical environment dependencies. Neither read R55 independent frozen contract/check code, reviewer reports, test outcomes, or scores. The scalar helper worked in its own implementation subdirectory; its successful compile record is retained there. No commit or push was performed.
