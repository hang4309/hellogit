# Fresh independent ROUND47 Lean semantic, type, and axiom check

## Verdict and checked boundary

PASS for the supplied matching-exclusivity artifact and its explicitly narrow public specification. The independently compiled predicates exactly match the public four-type table. The compiler accepts uniqueness from actual pairwise-disjoint matching edges and the source-support disjointness premise. The artifact does not formalize the graph F, induced-cycle classification, ROUND25 selector, legal I operations, complete W, column capacity, a common flow, or the arbitrary-n conjecture.

The source hash was checked before inspection and matched the supplied value. Only this new source was inspected; no implementer/reviewer execution report, older verifier, or R47 report was used.

- Supplied source SHA256: `968f19c61369cb4539f9f0f5b887f7c2c26aa22f1ae8ef9bde7df87e7a9b0752`.
- Independent public-spec wrapper SHA256: `6d0b55d51d6f31a2d5bbed4ecbeb9378af247a296792a73025e9bde32e9e54e8`.
- Compiler: Lean 4.36.0, x86_64-unknown-linux-gnu, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, Release.

## Predicate semantics independently checked

| Kind | Actual root | Retained pair | Borrowed pair |
| --- | ---: | --- | --- |
| T9 | c 9 | {c 0,c 10} | {c 7,c 8} |
| T10 | c 10 | {c 7,c 9} | {c 0,c 8} |
| U9 | c 9 | {c 6,c 10} | {c 4,c 5} |
| U10 | c 10 | {c 4,c 9} | {c 5,c 6} |

`Active c M Q k` means that the actual root belongs to Q and that both actual retained and borrowed pairs belong to M. `Repair c N v k` means that the same physical target root v equals the type root and the retained pair belongs to N. Repair is a necessary signature, not a sufficient legality test for an I output.

The arbitrary universe-polymorphic type V and `[DecidableEq V]` are visible in the printed compiler types. The core embedding `c : Fin 11 → V` is required to be injective. M and N have separate `(· : Set (Finset V)).Pairwise Disjoint` premises. No equality between M and N, support-private target axiom, or capacity premise appears.

The independent wrapper spells out the table again in its own `publicRoot`, `publicRetain`, and `publicBorrow`; it proves equivalence to both imported predicates by four constructor cases. It then instantiates each imported uniqueness theorem under exactly the public quantified assumptions. Thus the check is not limited to successful compilation of an uninspected statement.

## Why the actual proof addresses the public specification

The generic public lemma `matching_edges_equal_of_shared` states that two edges belonging to a pairwise vertex-disjoint matching are equal if they share a vertex. Its proof applies the actual disjointness premise to distinct candidate edges, then contradicts their shared member.

For receiving targets, both candidate types must have the same physical root. They therefore have the same mate label (9 or 10), so their retained pairs share that actual embedded vertex. The target matching's own disjointness forces the retained pairs to agree. Injectivity of c and the four distinct side labels force the types to agree.

For active source rows, two different physical roots would be the 9/10 pair. Each type's retained pair contains the other root. One active root would consequently belong both to Q and to `M.biUnion id`, contrary to `Disjoint Q (M.biUnion id)`. Hence the roots agree, and the receiving-type argument applied to M proves equality of types. Q may represent all old odd-cycle vertices because this reasoning uses only its actual disjointness from matching endpoints.

The borrowed pair is present in Active exactly as specified, although retained-pair geometry alone suffices for this uniqueness proof. The generic edge type is `Finset V`; no assumption that every arbitrary matching member has cardinality two is necessary for the shared-edge lemma. The four specified pairs do contain distinct labels because c is injective.

## Actual compiler execution

The first environment probe `lake env lean --help` returned exit 127 because lake was absent from the fresh shell PATH. This is preserved in `actual_executions.json`; it is not described as a source compile failure. The supplied toolchain directory was then prepended explicitly.

The copied new source was compiled to a fresh `.olean` entirely under this verifier's scratch directory:

```text
/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lake env lean --root=/workspace/scratch/b2c15bdc70ea/r47_fresh/lean -o /workspace/scratch/b2c15bdc70ea/r47_fresh/lean/Narayanan47MatchingExclusivity.olean /workspace/scratch/b2c15bdc70ea/r47_fresh/lean/Narayanan47MatchingExclusivity.lean
```

Exit 0, stdout empty, stderr empty. The wrapper was then compiled with the freshly built module directory prepended to the LEAN_PATH obtained from `lake env printenv LEAN_PATH`:

```text
/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean --root=/workspace/scratch/b2c15bdc70ea/r47_fresh/lean -o /workspace/scratch/b2c15bdc70ea/r47_fresh/lean/FreshTypesAndAxioms.olean /workspace/scratch/b2c15bdc70ea/r47_fresh/lean/FreshTypesAndAxioms.lean
```

Exit 0, stderr empty. The full exact environment override, argv arrays, current directory, exits, stdout, and stderr are preserved in `actual_executions.json`. The full printed definitions and theorem types are preserved in `check_public_types_and_axioms.stdout.txt`.

This compiled only the new module and the independent verification wrapper, using existing imported Mathlib artifacts. No whole-project build or CI run is claimed. The scratch copy, fresh compiled artifacts, wrapper, and run script are hashed in `manifest.sha256.json`.

## Actual axiom inventory

The compiler reported exactly `[propext, Classical.choice, Quot.sound]` for each of:

- `Narayanan47MatchingExclusivity.matching_edges_equal_of_shared`;
- `Narayanan47MatchingExclusivity.active_type_unique`;
- `Narayanan47MatchingExclusivity.repair_type_unique`;
- `FreshIndependentR47Check.uniqueActive_under_exact_public_assumptions`;
- `FreshIndependentR47Check.uniqueRepair_under_exact_public_assumptions`.

No `sorryAx`, bespoke graph axiom, matching-exclusivity assumption, or column-privacy assumption appears in these actual transitive axiom reports. These are Lean's standard logical axioms as printed by this run.

The result supports matching-type uniqueness under the explicit hypotheses. It does not establish that all true graph repair outputs satisfy Repair, that a given repair is legal, that there is only one contributing old row of a given type, or that a simultaneous final column budget fits. Those remain separate mathematical obligations.
