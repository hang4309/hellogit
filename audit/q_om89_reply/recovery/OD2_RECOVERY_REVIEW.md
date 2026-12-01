# O-D2 interrupted-publication recovery review

Reviewer: `/root/recover_od2_review`. Scope: read-only recovery review of the existing O-D2 frozen package. Accepted input: `ad41ccec394051a4014da064dd8f3180041d728f`. No old manuscript, repository file, index, or remote was changed by this reviewer. No filesystem `AGENTS.md` was found in the current/old workspace ancestry or repository; the supplied 数学攻克 project context and the parent's Q-only instructions apply.

## Verdict

**The final 474-path frozen publication package can be reused without redrafting mathematics, resealing, or re-uploading its contents.** No new mathematical P0 or P1 was found. The appropriate final tree is `4fb33817dba5ad3b875dbd32697b5e368378a561`, not the older 473-path bootstrap tree `832a767e5aabd6d8bb190859d498d88e4dba0800` named by `od2_work_checkpoint.json`.

The remaining publication gap is an observed-state gap: `od2_commit_creation_attempt.json` records only `creation_attempt_recorded_before_request`; no `od2_created_commit_checkpoint.json` or `od2_postpublication_confirmation.json` existed at this inspection. The parent independently supplied current remote research/PR HEAD `ad41…`, so publication completion cannot yet be claimed. This is a **P1 recovery/completion gate**, not a mathematical defect or reason to reject the frozen tree. Commit creation/receipt, expected-head research-ref update, and actual remote readback remain the publisher's responsibility. This reviewer made no remote requests and gives no independent assertion about an orphan remote commit.

## Exact reusable mathematics

The following hashes match `od2_frozen_math/`, canonical `research/`, the fresh Verifier proofs, and the Reviewer's `frozen_proofs_final/`. They also match the acceptance gate and final payload.

| Manuscript suffix (all begin `CRIM4_Q_O_D2_`) | SHA-256 |
|---|---|
| `SHORT_SUPPORT.md` | `010a6b0f083f142b83b39054c09d0133a617c84b51c1d75964efdbf08ade5255` |
| `D3_REPLY_OBSTRUCTION.md` | `559f9a6d2c9c91f379cb48b38581c58a8b1b7b63e0e8e6128012b3601ffe0391` |
| `EVEN_CENTRAL_SUPPORT.md` | `4524fce4387efacec804437093eaf8b45012af2f8389ed60ebb807b3ed27c9be` |
| `EVEN_ZERO_REPLY.md` | `9372f88dfb1516cec7349852c307e02362d61035a25fa73fbd771ee4819d8622` |
| `C_TERMINAL_SUPPORTS.md` | `ed8c80556cfb3ccb4a1163ad4457cb6c964fc349ec29ea0469248e17d1b96d15` |
| `REPLY_TWO.md` | `1a9a1a23a74ad23bdc236e14f5f195ec6804eb0b337b092e7caa54ddd72d3d16` |

The Reviewer's older `frozen_proofs/` intentionally retains main hash `4fa23877…`. Its exact difference from the accepted main is solely replacing `its J4 ending in 2` with `its J_d=(1,0,0,0,0,1,d,2)` in a non-premise cross-reference. That retained historical input is not the canonical final manuscript. The final Reviewer report and replay bind `1a9a1a23…`; this is not a mismatched acceptance.

Acceptance gate SHA-256: `0a9a295e60d04d243a1fd3caf7bab98b8871f90c997fd8d6fb01abecd3b1fa92`. Both independent report hashes and their original manifest hashes agree. All seven role-package manifests were checked; their source/destination member bindings match (24, 24, 32, 27, 218, 54, 58 respectively).

## Mathematical reading and actual narrow replay

The full legal-successor partition and replies establish only

`G(C_d)=2`, where `C_d=(1,0,1,0,0,1,d,0,1)`, for odd `d>=3`.

Its 14 raw moves collapse to 10 full-tuple rows. Drop is a real value-zero option; D9 is a real value-one option; the other eight children each have a single legal reply to an independently proved value-two support. No two-edge path is treated as a direct option. Thus `A_d=(1,0,1,0,0,1,d,1,1)` has the actual D8 reply to `C_d`, proving `A_d!=2` and closing exactly O-local D2.

The sensitive endpoints are sound within the pinned old contracts. The short L theorem starts at actual `L1=(1,0,0,0,0,1,1)=1`. Central T starts at the actual complete `T2` case, using Z2, separately proved fixed E2, old CF2/R3(2), and the exact conjugate targets `(2,0,6)=2` and `(2,4,2)=2`. Its `c-2` induction starts only at `c>=4`; there is no T0 use. Main C at `d=3` calls that real T2. CF/P calls use `d+1>=4`, preserving their domains. The separate D3 obstruction is not a dependency of the main C proof.

After reviewing and verifying the already sealed narrow verifier and recorder bytes, I ran that unchanged verifier once, writing only under this review directory. This is a recovery replay of the existing independent verifier, not an additional fresh-context mathematical verification claim.

Actual command:

```bash
python /workspace/scratch/41e6a1a96562/open-math-research/audit/q_od2_reply/verifier/record_run.py /workspace/scratch/bd9537b63cd9/recovery_review/replay_001 -- /workspace/scratch/41e6a1a96562/open-math-research/audit/q_od2_reply/verifier/verify_od2.py --repo /workspace/scratch/41e6a1a96562/open-math-research --proof-dir /workspace/scratch/41e6a1a96562/open-math-research/research --output-dir /workspace/scratch/bd9537b63cd9/recovery_review/replay_001/results
```

Observed UTC: `2026-11-30T23:43:32.604016+00:00` to `2026-11-30T23:43:32.758494+00:00`; exit **0**, empty stderr, unchanged script `554b2f4e903690ea00d36774c89787564129066c43a33e3a7d3cc6b88975ea20`. Result SHA-256 is `ce1af98a34d89941591858e6025defc7106dd39808f291c0bb569a3f1905d38e`, identical to the original accepted/final-path result. Raw stdout is likewise identical (`edab03a206e7a69319a32ab444ff98c3a99f35689ed47d7510d5d99e030b8da7`). This covers 14 complete named tables, 158 raw operations, 102 within-table rows, 320 affine and 15 fixed comparisons, 93 EE profiles, 9 fixed words, 52 per-manuscript edges, and 13 complete mex proofs. No SG evaluator, game-tree recursion, parameter sweep, old executable checker, or CI was run.

## Navigation and quantifiers

The five current navigation files match the reviewed hashes and retain exactly M89 as the sole universal **noncentral** residual. They preserve the old central child

`B_d=(1,1,1,0,0,1,d-1,1,1)`

separately from the new C. With `V_d=(1,1,1,0,0,1,d,2)`, the pointwise criterion is

`G(O_d)=2 iff [G(B_d)!=2 and G(V_d)!=2]`.

At d=3, actual `B3 --D7--> O1=2` leaves V3 alone; larger d requires the previously established smaller O equality before that reply removes the central condition. The all-odd O/M89 equivalence is explicitly conditional and proves neither side. Original-parent counts stay 13/18 for odd d>=5 and 12/18 at d=3. No O3, original D4, original-parent equality, general Q=3, or staircase result has been added.

Postassembly navigation report hash `bf5163f19a1c165951d69b23501dcdadb1f10a8c510855c4bf5b82c8d4e3c488` matches its binding and installed copy. It intentionally reviews the 473-path bootstrap and authorizes its own addition plus administrative indexes to make the final 474-path set; it does not claim to have inspected its own future bytes.

## Final seal, payload, and exit 2

The actual index has 474 changed paths, no unstaged changes or untracked files, and equals the recorded final tree (`git diff --cached --quiet 4fb33817dba5ad3b875dbd32697b5e368378a561 --` returned 0).

All 473 global manifest member hashes and all 472 evidence-map hash/byte records match actual files. The evidence-map set plus its two index files is exactly the staged set. Final index hashes:

- Global `SHA256SUMS`: `a6244a0df128b71771a4ed7262930a1c2cacdb69c47aee04d75933896c7bd77e`.
- `EVIDENCE_MAP.json`: `82b6cd5ae960c148ebcd872ffdc61c5fb6729da50ebd5b1fc7560b72935cf315`.
- JSON tree payload: `ac62b4854e70c970c41d97116d326af602bd252a850dfe0f6d5594685449cfe3` (8,122,489 ASCII bytes).

All 68 cached parts reproduce the payload exactly and match their individual hashes. Its 474 entries have no duplicate paths and match actual file bytes, lengths, SHA-256, Git blob SHA-1, mode and type. The base tree is the actual ad41 tree `8afa81cd789f07a100f3eb48ed823cbf20cf67b8`.

`od2_staging_final_receipt.json.exit_code=2` is the actual child `git diff --cached --check` status, **not** the exit status of the full sealing script. The script explicitly permits 0 or 2 while requiring empty stderr and no conflict-marker report. My read-only replay reproduced exit 2, empty stderr, exactly 82 whitespace warnings all under `audit/q_od2_reply/`, and stdout SHA-256 `6c9bcb727b5e3b799174783292900b5c839b28aae16d6d0460cd3e0c21d24125`. Bootstrap and final receipts preserve the same output. This is a disclosed **P2 formatting limitation**, not a failed mathematical gate or falsified successful exit. Frozen evidence should not be rewritten to remove it.

The two inherited missing historical HANDOFF links are already disclosed by the hash-bound navigation review as P2 and do not introduce proof premises. The old `od2_work_checkpoint.json` is a dated bootstrap checkpoint, superseded by the final receipt/config/payload; treating it as the final tree would be an operational error, but its historical record itself is not false.

## Recovery boundary

Reuse the six final hashes, acceptance gate, original independent role packages, final navigation, and final tree unchanged. Complete the remaining actual publication actions once, retain their durable receipts, then continue only Q at O-M89 with the central condition intact. No further optional mathematical or navigation rerun is requested by this recovery review.
