# R54 independent local formal verification

## Verdict

**PASS for the exact approved mathematical contracts, using the independently approved diagnostic-only correction.** Attempt 02 compiled all seven project modules from source in a newly created empty object directory. The 14 definition-body equalities and all 9 complete typed wrappers passed. All 60 required declaration types, all 28 required definition bodies, and all 60 axiom closures were present exactly once. Their axioms are only `propext`, `Classical.choice`, and `Quot.sound`.

This verdict applies to production source SHA-256 `e2c9741e073f33cdcb0d6084d1f0d28bb717a87e82de5335f653944707a10790`. The actual local Git HEAD throughout execution was `04dfdcdc6283b5ccee2616df3ed40877045807b5`. The new R54 source was verified by its exact working-tree and immutable-snapshot hashes; this report does **not** attribute it to that older checkpoint's CI. Exact publication-commit CI/run/job/artifact verification is still pending.

## Independence and frozen mathematical contract

The verifier received only the approved public specification, after checking its SHA-256 `04079432c7b69931775d8b09b208ee100428120128a0d3e09cbea59ba134dd84`. At the original freeze time `2026-12-04T16:05:00.527796+00:00`, the production R54 source and object did not exist. The independent definitions, 14 `rfl` checks, and 9 complete theorem wrappers were fixed before implementation exposure. The original freeze receipt remains `896244ff31cc4294160d2b6b44da3e275b8e582afa0905ff8e9b11596d23be57`.

Every binder and every conclusion of each production theorem was compared with the approved signature. All 9 signatures match exactly, including their original text hashes. The public inventory is exactly 14 definitions and 9 theorems. No public definition, theorem signature, expected declaration, theorem wrapper, `rfl` proof, or axiom requirement was adapted to the implementation. The implementer's own execution receipt was not used as verification evidence.

## Preserved failure and diagnostic-only correction

Attempt 01 remains **FAIL**. Lean 4.36.0 rejected the verifier's frozen line `set_option pp.width 120` as an unknown option. That line occurs after `end Narayanan54IndependentAudit`; the run reported no mathematical declaration error. The original compiler exit was 1, only 6 of 7 object compilations succeeded, and the first run was never promoted to a passing run. Its receipt remains `56f1099c61690b355d2062c6eab2fb12fb26077c0459bdf1392df8aaee9e16ac`.

The root prepared a separate versioned correction after implementation. An independent auditor approved the exact one-line deletion before this verifier reran it; approval SHA-256 is `ccb31ce18a46e1d14fbe78f2187fad471e5422b8d6446613449f7a3edc98f9b9`. The original frozen file remains `9b49796ed37577ff064b8e66aa47c4aaca7e4388e93176429fd5d2497df0be20`. The separately compiled corrected file is `67156f8956d7df69a5eff738f6ec85f91ccca487ca1a7770ef24c0631c694457`. The mathematical prefix is byte-identical with SHA-256 `84c707017ccd56ff640e9b1d12bbba9bd4ba539f5779464e9a064141b310ec94`; all 148 printing commands are also byte-identical. The corrected diagnostic file is explicitly **post-implementation**, not newly described as pre-frozen.

All original frozen files, the original driver, first-attempt snapshots, command receipts, stdout and stderr remain intact. The current seven-module runner is `run_ci_diagnostic_v2.py`, SHA-256 `7aebd48df1cb0134023e54e0e6bcf46209db9aa88b3714ae3d94d11a70502771`.

## Fresh execution and dependency isolation

The successful attempt ran from `2026-12-04T16:21:35.422344+00:00` to `2026-12-04T16:22:14.840056+00:00`. The actual compiler was `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`. The initially empty object directory received exactly these seven newly built objects: R50, R51, R52, R53, R54, IndependentDefinitions, and FrozenContract. Each command ran in the immutable source snapshot directory. Inherited `LEAN_PATH` and `LEAN_SRC_PATH` were discarded.

All nine manifest package revisions were checked against actual dependency repository HEADs. Existing external package caches and the actual compiler library were retained; external dependencies were not claimed to be freshly recompiled. Old project build directories were excluded from `LEAN_PATH`, and the retained external cache/library locations were checked for conflicting project objects. All production, inherited source, public specification, original frozen input, and corrected diagnostic hashes remained stable during execution.

The verifier re-read and recomputed every successful command/stdout/stderr digest, every immutable source-snapshot digest, and all seven generated object digests after the runner finished. The implementation imports only `Narayanan53CoreC4`; source checks found no forbidden proof placeholders, added axiom, native-decision shortcut, or sensitive metaprogramming construct.

## Exact source hashes

| Compiled source | SHA-256 |
|---|---|
| `Narayanan50CoupledRestoration.lean` | `33f9219e738025636eef088a2c17fbb5e99e22ce9401c6d1afef6b6bf7522c19` |
| `Narayanan51ShiftedRoot.lean` | `c32e7e37bcfebb070dbbabbf6624df4e3a65a483f7d0805fc54e64da397be28d` |
| `Narayanan52MixedProfiles.lean` | `d0a373550abae8ba446235d80c060743d1608089fe520e28d826d4efda21450c` |
| `Narayanan53CoreC4.lean` | `03c60aba943dd8363663c4d1bef77eb97d3403c439e801127b83d650e93dfd18` |
| `Narayanan54SharedCoreC4.lean` | `e2c9741e073f33cdcb0d6084d1f0d28bb717a87e82de5335f653944707a10790` |
| `audit/narayanan01/round54/formal_contract/IndependentDefinitions.lean` | `26af533684bfefac844b7fcbbe090296fcdc422e18a01ac5c97cfdd4c38ddfed` |
| `audit/narayanan01/round54/formal_contract/diagnostic_v2/FrozenContract.lean` | `67156f8956d7df69a5eff738f6ec85f91ccca487ca1a7770ef24c0631c694457` |

The unchanged `Narayanan01.lean`, toolchain, dependency manifest and prior R50–R53 sources are separately pinned in the original freeze receipt and successful execution receipt. The registered R54 lakefile was pinned before the original freeze.

## Execution evidence

- Successful attempt receipt: `verification_runs/attempt02/receipt.json`, SHA-256 `350adcef94beb942fb6ba0d3dc06bbef469ec9861b5cfb400ea9ec92671e23f3`.
- Successful axiom/type/body gate: `verification_runs/attempt02/axioms.json`, SHA-256 `89ba3fed661bc886e37be93d5393b47d64ef4ff0f06e942c1051ed76f3a08aa9`.
- Complete Lean contract output: `verification_runs/attempt02/07_contract.stdout.txt`, SHA-256 `e4fcd2a80517ce8ca0e44ee383dee29b2d988188529f2af620853b5c746a3b99`.
- Machine-readable summary: `verification_summary.json`.
- Source-interface comparison: `implementation_structure_review.json`.
- Original failure and observed output inventory: `harness_failure/diagnostic_failure_receipt.json` and `harness_failure/attempt01_inventory/`.
- Hash-before-read handoffs and exact diagnostic comparison: `implementation_handoff_receipt.json`, `diagnostic_v2_handoff_receipt.json`, and `diagnostic_v2_contract_comparison.json`.

## Scope

The result certifies the exact finite-weight and real-arithmetic interfaces in the approved specification, including the original qualification gates, counted missing-slot repair, literal zero-withdrawal pool, both long original gates, the real parameter certificate, four-group qualification, shared short scalar bound, and complete-column bound. It does not identify graph sources, classify graph support, establish original selector completeness, or prove the graph-to-contract assumptions. It does not prove `Narayanan01.Conjecture`; the main conjecture remains **OPEN**.
