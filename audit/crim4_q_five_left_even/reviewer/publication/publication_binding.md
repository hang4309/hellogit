# Independent publication-only binding review

## Verdict

**APPROVE the frozen publication core and its separately bound HANDOFF template.**

- **P0: 0.** No frozen mathematical body, source binding, retained history, or published theorem scope was found to be false or altered.
- **P1: 0.** No missing core member, unsafe path, unsealed role member, inaccurate source copy, undisclosed change, or unresolved core link was found.
- **P2: no new blocking issue.** The declared future publication-evidence links are append-only evidence items, not missing mathematical inputs. The mathematical limitations already recorded in the sealed review remain unchanged.

This is a publication-only decision. No old or new mathematical checker, author program, SG routine, DFA computation, operation enumeration, game-tree routine, test, certificate, or CI was executed. The earlier mathematical decision remains sealed in `../INDEPENDENT_REPORT.md`.

## 1. Input identity

The core manifest was hash-verified before reading:

```text
/workspace/scratch/261f044369bd/even5_publication_inputs.json
b4a6371b4e22c40993a13b9c2c1af6cbcaf06b659400e0298da48848c849b988
```

Its fixed source is commit `afe4b9966ab4cc5b2ae1cc478ef231bd405a7205`, tree `dde220f768b717173269001afb4a360e2593fb7d`. Both identifiers matched the actual local Git objects.

The candidate root is `/workspace/scratch/261f044369bd/even5_candidates/`. All **78 core files** matched their manifest SHA-256 and byte count. The root `HANDOFF.template.md` matched its separate binding and was identical to the archived template in the core. No additional candidate file was present at execution time. Path membership, canonical relative spelling, containment, duplicate paths, and absence of symlinks were checked.

## 2. Four proof bodies remain the accepted mathematical objects

The independent program compared each published proof with both its original author file and the frozen archive copy. The only permitted replacement was the exact initial status/review-navigation block; the title and every byte from the checkpoint marker onward were identical.

| Object | Frozen accepted SHA-256 | Published SHA-256 |
|---|---|---|
| M45 support | `eed24c7f2ce4812103af46b92f90937056da87d7edac00edbf09e996f4ff7fdb` | `efbb3d31c5ada176213d2c65f53b73344b2cbe34c61ea1f6f4e44db640a584e4` |
| Odd terminal zero | `f141326d85cb4af9cffe3cbee56d89050c46fc8f7248bed1fc393ffee136d7b3` | `6c67668167c390e86075a00db03baf96cb8e2870e65e71e51b4d558eaa7f70b3` |
| Even interface | `fc1f2a5282fc91439dd2714c42fc068c653ef1637fd01a61c35007a86333f06c` | `89f0e441bba2935dd9918ee396d9f893554895f968af07050fcbb0e32f3acc58` |
| Central application | `66d5e15d77e59de15301e439119119ac0eb523fe40c3d271f84b4b8c1e9ce278` | `d7c151e4c3b4609c8bd061206fbf10c6faf2cc4c450c0b754f3f1babcdbc44a4` |

`proof_bindings.json` agrees with these actual mappings. The stored `proof_publication.diff` is exactly the independently generated difference. No mathematical edit is hidden inside the status update.

## 3. Sealed evidence and author provenance

The original Reviewer mathematical manifest remains:

```text
36026b3d15c1a6d44579aeec18b19f7d0b862532e2d399f7d7932e6213f5ade0
```

Its **17 sealed members**, plus the manifest itself, were compared with the candidate archive and the original `/workspace/scratch/261f044369bd/even5_reviewer/` files. All were identical. The mathematical manifest was checked again at the end of the publication program and was unchanged.

The other role's original mathematical manifest at `/workspace/scratch/261f044369bd/even5_fresh_verifier/` matched its independently supplied handoff hash:

```text
cdd34d9028791c22b180589498886e30f8efe8aa1ae71978dddb032f6a2c4b7a
```

All **23 sealed members**, plus its manifest, were exact candidate copies. The other role's programs, reports, and observations were treated as opaque bytes; their mathematical content was not read to form a new mathematical judgment, and none was executed.

All **17 author-provenance members** matched their original source files and `author_evidence_manifest.json`. They remain provenance, not independent acceptance evidence.

The central application's pre-handoff original, revision note, and diff were preserved accurately. The only actual pre-handoff change was the recorded distinctness sentence, from “sixth coordinates … c and c+1” to “fifth coordinates … 1 and c+1.” The accepted input is still the corrected `66d5e15d…` object. This check verifies the disclosed revision's bytes and provenance; it does not reopen its mathematics.

## 4. Old text and history preservation

| Retained object | Exact retained length | SHA-256 | Result |
|---|---:|---|---|
| Q Sections 1–22 | 85,654 bytes | `b4d4e9510f6aa195898a585a2c7c656c88e8b301cdd7356462115bb368739b7b` | Identical to fixed commit |
| Proof-plan prefix before its current-checkpoint entry | 9,699 bytes | `65ac6bae527b00811be50a6f466c2baf0f2bfd2aa800557821974c5d4905e99c` | Identical to fixed commit |
| HANDOFF historical tail | 17,004 bytes | `a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45` | Identical to fixed commit |

Q's Research hygiene content is identical; only its heading number changes from 23 to 24. The current navigation and new Section 23 are separate from the preserved Sections 1–22. The stored `summary_publication.diff` equals the independently generated diff against the fixed commit for Q, the proof plan, and HANDOFF.

## 5. Published scope matches the sealed decision

The Q front matter, Q Section 23, current proof-plan entry, current HANDOFF prefix, and audit note were read for publication scope and independently checked against the already sealed Reviewer decision. They consistently state:

- `G(1^5,d,0)=1` for odd `d>=3`, and the resulting exclusion `G(I_d)!=1`.
- `G(X_c(5,1))=1`, `G(X_c(5,2))>=3`, and `G(X_c(6,2))=1` for even `c>=4`.
- Original parent D7 closes for odd `d>=5` only.
- `c=2` and original-parent `d=3` are not silently included.
- `X5(6,2)=2`, an exact value for `I_d`, and equality `X_c(5,2)=3` are not claimed.
- The exact nine remaining labels are `D3,D4,D5,D6,D8,M12,M23,M34,M45`; the first-merge residual remains unresolved.
- General Q, exact Q=3, and the staircase conclusion remain open.

These were statement and label comparisons, not re-execution of the mathematical proofs. The audit correctly distinguishes independent model verification from Lean formalization or human peer-review endorsement, and correctly distinguishes author provenance from independent review.

All **38 relative links** in the new/changed publication surfaces resolved to candidate files, fixed-commit files, or declared future publication evidence. No core link was unresolved. The two presently deferred link targets are:

```text
audit/crim4_q_five_left_even/publication_inputs.json
audit/crim4_q_five_left_even/publication_roles.json
```

The external-status JSON is bound as the coordinator's local provenance snapshot at the fixed head. This publication role did not independently refresh live external facts, access any mailbox, or send any message through an external service.

## 6. Permitted final additions and HANDOFF substitution

The core approval applies to the bound bytes. The declared later additions are the two sealed publication-review packages, `publication_roles.json`, an exact archive copy of the reviewed core manifest, and the derived `archive_manifest.json`. They add evidence; they do not authorize a change to any core mathematical object or summary.

The root and archived HANDOFF templates are byte-identical and contain exactly:

- `__EVEN5_SHA__`: **2 occurrences**.
- `__EVEN5_SHORT__`: **1 occurrence**.

No other substitution token exists. The eventual HANDOFF-only commit is limited to replacing these three occurrences with the actual mathematical/audit commit identity. The template itself is already bound here; final Git and remote readback remain the coordinator's publication steps.

## 7. Actual execution and seal

The newly written `publication_check_v1.py` was executed once. Its actual result was **exit code 0**, with empty stderr and **156 raw JSONL records**. No candidate or repository file was edited by this Reviewer. There was no failed execution or revised checker to conceal.

The evidence files are:

| File | Role |
|---|---|
| `INPUT_HASH_CHECK.txt` | Pre-read core and original mathematical-manifest handoff checks |
| `PRE_READ_HASH_BINDINGS.jsonl` | All 78 candidate file bindings and separate template verified before reading publication text |
| `publication_check_v1.py` | Independent publication-only source |
| `publication_v1.raw.jsonl` | Unmodified actual stdout |
| `publication_v1.stderr.txt` | Unmodified actual stderr |
| `publication_v1.exitcode.txt` | Actual process exit code |
| `publication_binding.md` | This report |

`SHA256SUMS.txt` seals these seven files. Its own digest is supplied in the handoff message, outside the manifest, to avoid self-reference. The original mathematical manifest is unchanged. No further mathematical or optional verification is required for this publication binding.
