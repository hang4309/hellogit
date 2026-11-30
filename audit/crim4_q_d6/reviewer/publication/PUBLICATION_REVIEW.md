# D6 — sealed independent publication-only review

## Verdict and bound version

**APPROVE the publication core** bound by `audit/crim4_q_d6/publication_core_manifest.json`, SHA-256 `82125ec17cc6a268c732569aa83eea06ddd54b42511c7386057fea3252323c44`, containing 136 files.

The core's bytes, permitted proof changes, copied sealed evidence, current progress, preserved history and current navigation are consistent with the already sealed mathematical acceptance. The mathematical P2 common-child provenance-label issue is resolved in the publication copy. The audit exposure statement is now accurate for each role.

The deliberately deferred `audit/crim4_q_d6/publication_acceptance.json` must be assembled with the sealed role publication reports. It is the sole unresolved current local link, explicitly anticipated by this handoff; this approval binds the existing core and does not claim that deferred final assembly already exists. No mathematics needs rerunning for that assembly.

The repository was read-only in this review. Every new reviewer file is under `d6_review/publication/`; earlier mathematical reports, seals and evidence were not modified.

## 1. Core hash and revision accounting

The initial core hash `591127147cf9ac3640266c68068225d920b5d5bedc4b4bc7a42bca0bfa4217d0` was matched before its manifest was read. During publication review, the audit's generic wording about exposure to embedded author-output assertions was clarified by role. The final core hash was then matched, and all 136 bound file lengths and SHA-256 values were checked.

Relative to the initial 134-file core, exactly one common file changes: `audit/CRIM4_Q_D6_REVIEW.md`, and its change is only the role-specific exposure paragraph. The two added bound files preserve the previous core and exact paragraph diff under `integration/revisions/`. The reviewer reconstructed the prior audit bytes and matched their original digest; the independently generated paragraph diff matches the archived diff exactly. Both proof bindings and historical-tail metadata remain unchanged.

The corrected paragraph records that the Reviewer saw auxiliary embedded assertions but withheld main author-run material while reading mathematical text and source hashes. The Verifier encountered embedded assertions in the frozen texts. Neither role used those assertions as evidence. This accurately preserves the prior sealed disclosures.

## 2. Frozen-to-published proof identity

| Manuscript | Frozen SHA-256 | Publication SHA-256 |
|---|---|---|
| Main | `3a7f326d3cedd8170b53ccaa446e6c7d57d04e6d6d439e574d577e3e9f2db3a4` | `1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973` |
| Auxiliary | `45b163fbb4c7951a0822659eb09737f31e5b6044fcd5147b267747a67b3e21de` | `0b17e2660d89c2273a60a7b4dcda1410dc9707442ef96568c3658e851c992583` |

The checker reconstructs each publication file from frozen bytes using only an explicit allowlist of replacements. For both manuscripts, the status paragraph adds independent-review and current-Q navigation. For the main manuscript, the additional allowed replacements identify the displayed shared tuple as a local literal common child and expressly avoid historical candidate attribution. The formula, legal reply and exclusion are unchanged. The public audit records the two literal original-D5/local-D6 and original-D6/local-D5 moves, already covered by the sealed main review.

The reconstructed strings equal the publication bytes exactly. An independently generated complete unified diff equals `proof_publication.diff` byte for byte. Therefore no tuple, mathematical claim, table, domain, prescribed reply or DFA profile changed outside the explicitly reviewed nonmathematical wording.

The prior P2 is resolved by this exact publication clarification. Frozen originals and the original P2 finding remain intact as historical evidence.

## 3. Sealed archive copies

These are byte checks against original sealed artifacts, not reruns or new mathematical judgments.

| Binding category | Checked entries |
|---|---:|
| Reviewer mathematical manifest | 41 |
| Reviewer manifest and seal themselves | 2 |
| Verifier mathematical seal | 34 |
| Main-author frozen manifest | 9 |
| Terminal-author frozen manifest | 15 |
| Explicit accepted-report original/copy bindings | 12 |

Every listed original and archived copy matched the sealed digest, and lengths were checked wherever provided. The accepted report bindings match the actual source reports under `d6_review/` and `d6_verify/`. Both frozen manuscripts also match the top-level archive. The categories overlap; they are not a count of globally distinct proof statements.

The author archives are bound as provenance only. Their programs and saved output were hashed as files; none was executed or used to regrade the mathematics. No independent mathematical report or seal was rewritten for publication.

## 4. History and current scope

The actual root HANDOFF has SHA-256 `d4e621d2ce99ae962f5827e560b74c97a27d4f3fbff10684f03849461c57706d`. Its historical 17,004-byte suffix matches both the fixed-input suffix and SHA-256 `a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.

Q Sections 1--25 are unchanged byte for byte. The research-hygiene text changes only its section number from 26 to 27. The original eighteen-child ledger body, beginning at its preserved Status block, is unchanged. The proof plan's text before the current-checkpoint section is unchanged.

Current HANDOFF, Q Section 26, proof-plan checkpoint, original-parent navigation and the new audit consistently state:

- The new theorem is only original D6, G(1^5,0,d,1,1)=1 for all odd d>=3.
- At odd d>=5, twelve original-parent exclusions are closed; the six open rows are D3,D4,D5,M23,M34,M45.
- At d=3, eleven are closed and seven open, adding original D7 to those six rows.
- The parent SG=2, general Q exclusion, exact Q=3 and staircase conclusion remain unproved.
- New even supports cover their own c>=2 domain; the old five-left even interface is used only at c=d+1>=4.
- No exact positive value is assigned to the literal common D5/D6 child.

The development detours are presented as retained provenance and are not additional accepted parent closures. This publication review does not independently re-prove those exploratory claims.

The local branch is `crim4-staircase-sg-20261129`, with pre-publication HEAD still `6eacee8f915d56d170e84354bb65e81f395f6e90`. The only tracked changes are HANDOFF, the current proof-plan checkpoint, Q navigation/new Section 26, and the original-parent header; the new D6 proofs and audit archive are separately bound by the core. Live GitHub/mail checks were performed by the coordinator, not repeated by this publication reviewer.

## 5. Navigation

The current scopes contain 46 local Markdown links. Forty-five resolve, including all checked heading fragments. The sole intentionally deferred link is `audit/crim4_q_d6/publication_acceptance.json`, whose role is to bind the forthcoming sealed publication reports.

The unchanged historical HANDOFF suffix retains exactly two missing local navigation targets:

- `research/CRIM4_AUTOMATON_FAMILY_REDUCTION.md`;
- `research/CRIM4_PROVED_SUBFAMILIES.md`.

They are inherited historical navigation defects and are not current dependencies. Frozen archival manuscripts retain their original relative-link context; this check covers the current root navigation, current Q/plan/parent scopes, published proofs and current audit.

## 6. Actual publication execution and the retained failed diagnostic

The first actual publication-checker run, `publication_v1`, exited **1**. It had already verified core hashes, proof differences, sealed copies and preserved historical bytes, then stopped at a reviewer-script prose assertion looking for contiguous `original D7` across a line wrap in the proof plan. This was a whitespace-matching bug in the publication checker, not a publication-content or mathematical defect.

Only the checker was changed: the relevant prose matching now normalizes whitespace. The v1 source, complete stdout, complete stderr and exit metadata remain unchanged. `checker_revision.diff` records the exact correction.

The second actual run, `publication_v2`, exited **0** with empty stderr and completed the remaining scope/link obligations. Both runs were publication-only. They imported no mathematical checker, evaluated no DFA/game operation, ran no SG code or parameter checks, and made only read-only Git calls. The mathematical first-run-success statements in the audit remain accurate; this separate publication diagnostic is not concealed or reclassified as a mathematical run.

## 7. Execution binding

### publication_v1

- Exit code: 1.
- Executed script SHA-256: `66dce34d2d9145adc6d6d22ef4ec4530b9a77c58490528b0b125466916c07b19`.
- Raw stdout SHA-256: `6db16764ce9e166495edb3a69358155236c14e2e2a23f221629623a44e180a17`.
- Raw stderr SHA-256: `a8a73b1cd739d4584a24f6ff1d956464b51935d7c0ff20f8b5d673091741b804`.
- Execution metadata SHA-256: `60a241c647cd6f2378d5ea8579bf441b5a407ecbf2ec7c63f666d7b2979d1c19`.

### publication_v2

- Exit code: 0.
- Executed script SHA-256: `73552ebdf921d5f6875a10eeae87b2bc5a84172f8b2088e45d2589d194e9305e`.
- Raw stdout SHA-256: `1dbb7514c93e11150211e95162cea8d397f9bbe1eea5ea0ec4cfc6e9188224ab`.
- Raw stderr SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- Execution metadata SHA-256: `79ce4bf5d57460e4bcbdb75780490bb5168b21cc1596cbc7eebe5ad636b8be73`.

Completed observation JSON SHA-256: `4266b0cca3d76719e561796021abb95ea18a1e3883b2d41009817db8ccc84dec`.

This report seals approval of the stated 136-file publication core. The only pending assembly item is the explicitly deferred final acceptance metadata and its role-publication links. No mathematical rerun is authorized or needed.
