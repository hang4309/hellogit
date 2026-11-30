# Independent publication binding: Q M12

## Decision

**Accept the exact 50-file publication core bound by manifest SHA256 `3a06c6f57846041440f21a492625922d78f0e7e401600a0726258704688bc368`.** No P0, P1, or P2 byte-binding or current-scope defect was detected.

This is a publication-only judgment. The earlier mathematical judgment was already sealed as report SHA256 `fac021789c1dbc429cdede6e17fbf89482c561ea60dd1c873eeb1090ec5a6ad3` and was not reopened. No mathematical checker was executed in this pass. No candidate publication file was edited by this verifier.

The inspected worktree HEAD was the specified base `bbcba53eadbdbf393d2c3e1cd2e00e1507aeb28d`. The mathematical input remains `e3bf7bd655826ed87601ad3cf81e2b456bc33f2b`. This report binds the local concrete publication core; it is not a claim that a future commit or remote upload has already been read back.

## Manifest identity and archived evidence

The supplied manifest hash was verified **before reading the manifest**, and again by the executed publication checker before decoding it. All **50** unique file paths matched their recorded byte lengths and SHA256 values. The raw output records each path, byte count, and observed matching hash.

All **10** entries under `audit/crim4_q_m12/verifier/` were compared byte for byte with my original local evidence. The archived mathematical report, checker, exact execution command, stdout, stderr, exit code, receipt, structured evidence, convenience source manifest, and original SHA256 manifest are unchanged. The entries in my archived mathematical `SHA256SUMS.txt` also verify against the archived files.

Other role files were treated as opaque bytes for hashing. Only the other role's verdict header and execution/binding metadata were inspected to confirm publication claims of acceptance, process exit 0, empty stderr, and matching recorded script/output hashes. Its checker logic was not read or executed. The original blind mathematical verification therefore remains separate.

## Frozen-to-published proof binding

| Proof | Frozen SHA256 | Published SHA256 |
|---|---|---|
| Odd support/M12 | `888f2966b824ba75629cf66b0891e5b708a7f8407c1066cfff0d95af8ab8c6d7` | `f646ca70b441c756050698328ea9dfc56c61cf28c99d20eef0697a71c385d35f` |
| Even terminal support | `6047b19b2715336034040bc99fff6516266c0dcef9e43e03f6d9119320d025c3` | `a959f55d6e4e4b5355af893b06d44e403f63146a9974eaec216462356c8bd6e4` |

Each frozen archive is identical to the original manuscript whose hash was checked before mathematical review. For each published proof, the sole difference is the replacement of the single candidate-status line by the exact four-line reviewed-status and audit-navigation paragraph. The mathematical body is unchanged, including its fixed accepted-input checkpoint and source-domain statements.

An independently generated unified diff exactly matches `proof_publication.diff`. The stored `proof_bindings.json` names and hashes also match the actual frozen and published bytes.

## Historical material and summary boundaries

The current root `HANDOFF.md` historical tail is exactly **17,004 bytes**, with SHA256:

`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.

It is identical to both the base commit's tail and the frozen handoff-correction snapshot's tail. The tail begins at the original historical-snapshot heading, so this is the claimed historical block rather than a same-length unrelated slice.

The frozen handoff-correction file is identical to root HANDOFF at `bbcba53`. The git difference between accepted mathematical input `e3bf7bd` and `bbcba53` contains only `HANDOFF.md`, confirming the published description of that intervening commit as a handoff-only correction.

The publication checker also established these exact preservation boundaries:

- Q Sections 1–23 are unchanged. The old research-hygiene body is unchanged apart from its heading number moving from 24 to 25.
- The positive-nimber plan before its current-checkpoint section is unchanged.
- The old original-parent ledger and first-merge proof bodies are unchanged. Only current-update navigation paragraphs were inserted before their preserved status/body sections.
- The independently read git diff of the five tracked summary files exactly matches `summary_publication.diff`.

This prevents the new current header from silently rewriting earlier mathematical checkpoints while explaining which historical residual statements are superseded.

## Current scope consistency

I compared the actual current root HANDOFF, Q current header and Section 24, positive-nimber current plan, both old-ledger navigation paragraphs, and new audit record with the already sealed mathematical verdict. Their domains and remaining-obligation sets agree:

| Statement | Accurately published domain/scope |
|---|---|
| New A, M, C even helpers have SG 1 | All even `c >= 0`, with actual retained-zero bases |
| W has SG 1; T avoids 1; original M12 = L has SG 1 | All odd `d >= 3` |
| Previously accepted D7 has SG 1 | Odd `d >= 5`; central even parameter at least 4 |
| Original parent, odd `d >= 5` | Ten closed no-two rows and eight open |
| Original parent at `d = 3` | Nine closed rows and nine open, including D7 |
| T's exact value; full parent equality; general Q; staircase | Still unproved or unassigned by this publication |

The eight remaining labels are exactly:

`D3, D4, D5, D6, D8, M23, M34, M45`.

At `d = 3`, D7 is additionally open. The current summaries do not transfer the old `c >= 4` central result to `c = 2`. They correctly identify M12 as closed and do not reintroduce the refuted `I_d = 1` premise. D8 is described as a proposed next obligation with an existing seventeen-operation/sixteen-child ledger; no value for D8 is promoted.

The descriptions of the independent review process distinguish author provenance from independent evidence, retain the accepted-source boundary, and do not claim Lean formalization or human peer-review certification.

## Navigation and external-snapshot scope

All **32 current relative links** checked in the updated root header, Q current material, plan, audit record, old-proof current-navigation paragraphs, and two published proofs resolve to existing files. The Section 24 fragment links resolve to the actual heading-derived anchor. Historical frozen snapshots were not reinterpreted as live relative-navigation roots.

External-status descriptions were checked for consistency with `external_status.json`, dated `2026-11-30 09:29:02 UTC`. That snapshot records PR #5 as open, Draft, and unmerged; the named main ref; the historical workflow id and commit; an empty PR-comment count; and the limited personal-mail notification scope. The publication correctly distinguishes the historical finite workflow from certification of the new unbounded proof.

No live external service was queried in this publication-only pass. The dated snapshot is the evidence for those descriptions; this report does not independently attest later PR/ref/mail changes.

## Actual execution and seal

The new publication checker is `check_publication.py`; it accepts repository, original manuscript, original own-evidence, and output paths through CLI arguments. It performs byte comparison, hash checks, metadata checks, summary-fragment checks, and relative-link/anchor checks. It contains no DFA calculation, SG calculation, new move-table expansion, or invocation of a mathematical checker.

The actual run began at `2026-11-30T09:46:24.688449+00:00` and finished at `2026-11-30T09:46:24.773759+00:00`.

- Actual exit code: **0**.
- Standard error: empty.
- Checker SHA256: `55d501838e615aaeeb38085dbeeed2e08b5307e0e9b4fdf5c40744c61a837d70`.
- Raw stdout SHA256: `c10c8f9d4ac7da99b082b587ac29c7d9470a7b1986c327c22271a4c338cde813`.
- Empty stderr SHA256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The exact executed command, complete stdout/stderr, exit code, execution receipt, and structured observations are preserved alongside this report as `run_01.*` and `publication_evidence.json`. There was one execution and no failed run. `SHA256SUMS.txt` seals this publication report and its evidence.

This report and its execution artifacts may now be archived unchanged under the designated verifier publication directory. Such archival and final commit/remote byte readback are separate from the already completed mathematical judgment.
