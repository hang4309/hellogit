# R49 slot-union implementation handoff

This is an implementer record, not an independent review or CI verdict.
The independent reviewer approved public specification SHA256
`a72b06172bb62d487d2d32d476d7ea5b36e07a41c6f2b7a46f181f7de4d56ece`
before implementation. No specification was changed.

## Exact source and interface

- Repository source: `Narayanan49MissingSlotUnion.lean`.
- Frozen source SHA256:
  `9561fe1f886b3f5ca69e4e0c2c6137904386c588770c87ace95e8d77255aa07e`.
- Only existing repository file edited by this implementer: `lakefile.lean`,
  appending exactly `lean_lib Narayanan49MissingSlotUnion`.
- Lakefile SHA256:
  `bb90fa8d58fe0bb4033cf0e17d3a00e66764123564f1341784ded8edf5fce957`.
- Actual printed definitions plus all four public types: `public_types.txt`,
  SHA256 `fed01088954613ebf5470e2eecab277c4f08df9aa0471170f7b45ef99cbadcc1`.

The four public theorems are `zero_witness_subset`, `zero_witness_card`,
`two_blocks_shared_zero_budget`, and `cluster_union_budget`, in namespace
`Narayanan49MissingSlotUnion`. The first definition and three cyclic
theorems explicitly preserve the approved `NeZero n` parameter. The subset
theorem has no n>=4 premise; the cardinality and two-block theorem do.
The latter derives the claims-cardinality bound from the actual two starts
and Fin2 direction slots.

`clusterSlots` is the actual finite biUnion. The cluster theorem has all
three decidable-equality instances, no ambient Fintype, both specified
disjointness hypotheses, witness inclusion, cap nonnegativity, nonnegative
pointwise mass bounds and the explicit local UNION-cardinality bound.
Individual witnesses within one cluster may overlap. The cap-nonnegative
hypothesis is retained as `_hcap` even though the displayed proof does not
need to use this logically redundant input; it was not removed or weakened.

The public proof uses the unchanged R44 actual modular-arithmetic lemmas.
Graph geometry, actual I-edge legality, selectors, original K, complete W,
row restoration, full flow and the main conjecture are outside its scope.

## Actual compilation and checks

`run_implementation.py` stores each attempted source and Lakefile, exact
command arrays/cwd, source/spec/check hashes, dependency search path,
timestamps, return codes, and full stdout/stderr. It invokes the actual
pinned Lean 4.36.0 and Lake, builds the NEW target, then imports the built
module in `ImplementationCheck.lean`. That checker prints both definitions,
checks all four public types, prints all four theorem declarations/proofs,
and prints all four axiom closures.

- Attempt1: version, dependency-path command, target build and all public
  prints exited 0. Its actual definition print exposed Lean's automatic
  omission of the unused section `NeZero` argument from the definition.
  The original source and logs are retained. It also reported an unused
  section-instance warning and an unreferenced cap-hypothesis name.
- Attempt2: the definition and cyclic theorem binders were made explicit
  to match the approved contract exactly, and the unchanged cap premise
  was named `_hcap`. All four commands again exited 0. The unused-interface
  warnings are gone. The existing R44/new-file legacy-module import
  advisories remain preserved verbatim; no old source was edited or warning
  evidence suppressed.

All four actual public axiom closures contain only
`[propext, Classical.choice, Quot.sound]`. There is no sorry, admit, custom
axiom or simulated output. No command in this implementation sequence failed.

The complete final output is `attempt2/public_prints_axioms.stdout.txt`,
SHA256 `e0ce364cf131cbf1f1cad508998e758d06c276601ae21aa077473b51baa4d115`.
`public_types.txt` is its exact prefix before the first full theorem proof
print; it is an extraction of actual output, not a hand-reconstructed type.

This implementer did not modify the manuscript, HANDOFF, status, workflow,
any old Lean module, or Git staging/history, and did not commit or contact a
remote. Research-branch CI and fresh independent compilation remain the
parent's/fresh verifier's responsibilities. The source has been handed to
the independent semantic reviewer without a self-review claim.

## Evidence manifest

`SHA256SUMS` binds the final repository source, its one-line Lake target
change, the approved specification and every scratch evidence file other
than the manifest itself. Historical attempt snapshots and output are kept.
