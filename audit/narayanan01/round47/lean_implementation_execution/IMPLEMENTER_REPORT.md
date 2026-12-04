# R47 matching exclusivity: implementer handoff

This is an IMPLEMENTER record, not an independent review verdict. The new file implements the parent-supplied, independently reviewed matching-exclusivity specification. No repository file, Git object, issue, or remote was changed by this implementation work.

## Frozen source and exact scope

Source: `/workspace/scratch/b2c15bdc70ea/Narayanan47MatchingExclusivity.lean`.
SHA256: `968f19c61369cb4539f9f0f5b887f7c2c26aa22f1ae8ef9bde7df87e7a9b0752`.
Namespace: `Narayanan47MatchingExclusivity`.

The vertex type `V` is arbitrary and only carries `DecidableEq V`; no finite vertex universe is imposed. The map `c : Fin 11 → V` is injective. Edges are finite vertex sets and a matching is a finite family whose distinct members are disjoint.

| Kind | Root | Retained pair | Borrowed pair |
|---|---|---|---|
| T9 | 9 | {0,10} | {7,8} |
| T10 | 10 | {7,9} | {0,8} |
| U9 | 9 | {6,10} | {4,5} |
| U10 | 10 | {4,9} | {5,6} |

Every numeric vertex in this table is mapped through `c`. `Active c M Q k` requires its root in `Q`, its retained pair in `M`, and its borrowed pair in `M`. `Repair c N v k` requires the same physical vertex `v` to be the root and its retained pair to belong to `N`; this is explicitly only a necessary receiving signature.

The actual Lean 4.36/mathlib API expresses matching disjointness as `(M : Set (Edge V)).Pairwise Disjoint`. There is no `Finset.Pairwise` declaration in this cache. This coercion states the same pairwise condition on the members of the finite matching. The receiving theorem has its own independent `(N : Set (Edge V)).Pairwise Disjoint` hypothesis. The optional all-edge-cardinality-two interface is unnecessary and omitted; the named retained and borrowed pairs are distinct two-point sets under injectivity.

Public results:

1. `matching_edges_equal_of_shared`: two matching edges sharing a vertex are equal.
2. `repair_type_unique`: at a fixed actual root `v`, an actual matching `N` admits at most one of the four receiving signatures.
3. `active_type_unique`: one actual matching `M` and one `Q` disjoint from `M.biUnion id` admit at most one of the four active signatures.

The receiving proof derives equality of retained edges from their shared opposite root, and then uses injectivity of the core embedding. The active proof first excludes distinct roots because the other root already belongs to the first retained edge; it then uses receiving uniqueness. Borrowed-pair membership is part of the exact approved `Active` definition although the stronger retained-edge obstruction suffices for uniqueness. There is no private-column assumption.

This file does not formalize induced-cycle classification, the original selector, graph legality of I edges, normalization or degree formulas, K/W, row restoration, common flow, or the main permanent conjecture. No R46 row theorem was duplicated.

## Actual execution and retained failures

Lean version: `4.36.0`, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, x86_64 release.

- `attempt1/`: first scratch source and actual failed compilation, exit 1. The unused `deriving Fintype`, unavailable `Finset.Pairwise` name, and unused-instance warning were resolved in the final source. This earlier source and logs remain unchanged.
- `attempt2/`: final source snapshot, actual command `lake env lean /workspace/scratch/b2c15bdc70ea/Narayanan47MatchingExclusivity.lean`, repo working directory, exit 0, empty stdout and stderr.
- `attempt3/`: a subsequent direct invocation to produce the scratch `.olean` ran with the repo as implicit package root and failed with exit 1 because the scratch source lay outside that root. The source did not change. Its full stdout, stderr, and exact invocation remain retained.
- `execution.json` plus the adjacent output files: actual final run, explicit scratch `--root`, direct Lean using the repo's real `lake env` dependency search path. Version, `.olean` compilation, and importing `ImplementationCheck.lean` all exited 0. The source compilation has empty stdout and stderr; the checker has empty stderr.

The exact executable, argument arrays, working directories, LEAN_PATH, timestamps, and exit statuses are recorded in the JSON files. `ImplementationCheck.lean` imports the freshly generated scratch `.olean`, prints the definitions and public theorem types, then executes `#print axioms` for all three public theorems. The complete actual output is `check_axioms.stdout.txt`.

All three public theorems report only `[propext, Classical.choice, Quot.sound]`. No sorry, admit, custom axiom, unproved private-column hypothesis, or simulated compiler output is used. This implementer did not run the research-branch CI; that remains the parent's publication/validation responsibility.

## Handoff

`SHA256SUMS` freezes the final source and every file in this implementation evidence directory other than the manifest itself. It includes the generated scratch `.olean` so the locally imported object is identified; publishing that binary is unnecessary. A fresh verifier should inspect the exact frozen source against the mathematical specification and independently compile it. This report makes no independent-review claim.
