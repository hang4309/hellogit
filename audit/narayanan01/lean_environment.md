# Lean statement verification

Status: **compiled locally**, 2026-12-01. This certifies only the exact statement,
its counting/weight interpretations, and the one-vertex boundary case.
`Narayanan01.Conjecture` is a `def ... : Prop`, with no asserted proof.
The arbitrary-size inequality and all newly proposed structural results remain
outside the proven scope of this Lean file.

## Pinned environment

- Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`.
- Mathlib v4.36.0, commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
- Lean was downloaded from its official GitHub release; Mathlib was cloned at
  its official tag. Standard `lake exe cache get` retrieved 1,385 dependency
  artifacts for the two imported modules.
- No repository toolchain, manifest, Lake file, existing Lean file, or existing
  CI workflow was changed.

The local source and audit were each executed with exit code 0; the source
compile had empty stdout and stderr, and the audit had empty stderr.
`lean_compile.log` records the actual commands, source SHA256 values, exits,
and captured output. Every audited lemma depends only on `propext`,
`Classical.choice`, and `Quot.sound`; there is no `sorryAx` or target axiom.
This was a compiler/axiom check, not a separate mathematical peer review.

## Reproduce in the repository

After the pinned Lean toolchain is installed, run from the repository root:

```sh
lake exe cache get Mathlib/Combinatorics/SimpleGraph/AdjMatrix.lean Mathlib/LinearAlgebra/Matrix/Permanent.lean
bash audit/narayanan01/lean_check.sh
```

The check script places generated output under `.lake/build/lib/lean`, then
compiles `lean_axioms.lean`. It does not build the existing `Main` target.
No GitHub Actions run was started by this subtask.

## Statement correspondence

- `SimpleGraph (Fin n)` supplies undirected adjacency and forbids graph loops.
- `loopedAdjacency_eq_one_add_adjMatrix` proves that the encoded matrix is
  exactly `1 + G.adjMatrix ℕ`, including diagonal ones.
- `IsHamiltonOrdering` ranges over all vertex permutations and tests the
  `n-1` consecutive positions only. It imposes no last-to-first edge and
  takes no quotient by reversal.
- `IsLegalPermutation` permits every fixed point and every graph-adjacent image,
  including edge transpositions.
- The product indicator lemmas prove that the two 0/1 weight sums are the
  stated finite counts. `permanent_eq_legalCount` verifies the permanent
  convention used by Mathlib via matrix symmetry.
- `hamiltonCount_one`, `permanent_one_vertex`, and `target_one_vertex` prove
  the `n=1` case directly.
- The quantifier `1 ≤ n` in `Conjecture` fixes the requested domain; no
  nonempty-graph or Hamiltonicity hypothesis is added.
