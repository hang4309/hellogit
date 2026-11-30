# O-D8 postassembly navigation review

## Decision and review boundary

**Navigation decision: no actual P0, P1 or P2 defect found in the inspected assembly.**

| Severity | Actual findings |
|---|---:|
| P0 | 0 |
| P1 | 0 |
| P2 | 0 |

This is an independent, read-only navigation and publication-assembly review. It is not another mathematical Reviewer or Verifier verdict. The accepted mathematical scope below is checked for faithful representation against the frozen manuscripts and the hash-bound independent acceptance records. No author, Reviewer, Verifier, SG, old checker, certificate, CI, or publication-generator program was executed in this review. Small self-written read-only queries performed hashing, byte comparison, path/anchor resolution and evidence-inventory checks. No repository or preview file was changed. The old sealed O-M12 evidence package was neither opened nor altered.

Repository inspected: `/workspace/scratch/41e6a1a96562/open-math-research`.
Actual inspection interval: **2026-11-30 22:13:40–22:15:42 UTC**.
Report sealed at: **2026-11-30T22:17:19.648547+00:00**.
Fixed accepted input and observed local HEAD: `e223fab2ac62853f5fba48fcc040e4f5ea14294a`.
HEAD tree: `b1ceb57b3eff7cbb459dce288dce5fc89cdf35d2`.

The observed local assembly contained 388 staged paths, with no unstaged tracked changes or untracked files. These are observations before addition of this report. They do not assert a resulting publication commit, successful remote ref update, or that a current staged tree survives the subsequent metadata regeneration.

## 1. Hash-first inputs and authoritative assembled files

Before decoding or inspecting the handoff inputs, their SHA-256 digests were checked against the supplied identities:

| Scratch input | SHA-256 |
|---|---|
| `od8_navigation_preview_manifest.json` | `33f132f10ba14b27fd989ad7e22ac3664b52ea482b69d236fe5a098bf83ee8a2` |
| `prepare_od8_navigation.py` | `2a62099082b1a2b0f2b5162e707b04c1f056c8d98d8c415c3a2ae6ed32e9b47e` |

The generator was inspected only as text and AST literal data, never executed. Its preview manifest is historical preview evidence, not an assertion that the current repository remains unassembled.

All five actual navigation files, four authoritative research manuscripts and two audit-entry files below match the supplied hashes and their reviewed preview bytes. Each research manuscript also matches its copy in `/workspace/scratch/41e6a1a96562/od8_frozen_inputs/` byte for byte.

| Actual repository path | Bytes | SHA-256 |
|---|---:|---|
| `HANDOFF.md` | 23650 | `28b74b1a8bd8c9d7dd9727d155aa0266a952c2b483ccefc663f23915faaa4545` |
| `research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md` | 159082 | `2db86ea053bc54048948511baf8a24b08c41e0a856fe58185e09147032bb58d0` |
| `research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md` | 12909 | `488c32b097b574076b061f33e7f1d475109736156e113bed56827909bacf0ff6` |
| `research/CRIM4_Q_D4_O_TWO_REDUCTION.md` | 22979 | `0ce8f97fe5323fb878505c2af6c4003e5564085a0224ab976818241a150edc87` |
| `research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md` | 7213 | `dc9b7050a17783d48e0124fdb9ebe2b8d0d8e9ba2460f8eac09e0bdbc829ab05` |
| `research/CRIM4_Q_O_D8_ODD_MIDDLE_SUPPORT.md` | 8130 | `c814b13cd399d19d1f3e060ef6b2e1f550eac75857be837801fab0d0b1e06405` |
| `research/CRIM4_Q_O_D8_EVEN_LEFT_REPLY.md` | 7725 | `a9c49488915c42e3d66319e1fc3bff1be0420aa71d73347bc853daf48eb0cbb4` |
| `research/CRIM4_Q_O_D8_THREE_ZERO_REPLY.md` | 11260 | `742657471d4409ef2ef7f6284030e8d9b20270d0cbbb51de87df48aa74e825bd` |
| `research/CRIM4_Q_O_D8_REPLY_TWO.md` | 10912 | `07d662aa4e973596554fe9011ad242e8074813f9da1aab58115c99d7d719b5db` |
| `audit/CRIM4_Q_O_D8_REVIEW.md` | 9516 | `883fa74dcda7a9d58324aee14c5171399644260c6cc15977b30dae3ba4453c86` |
| `audit/q_od8_reply/README.md` | 4950 | `3a213f2af05035a0e0ee3400d27ef4b4e0c6af6a7b423fadb81134ce59bb50cb` |

Author-stage pending headings remain part of the frozen mathematical bytes. The audit and acceptance gate explicitly supply the later hash-bound independent decisions; there is no need to rewrite those headings or treat input snapshots as additional accepted manuscripts.

## 2. Scope and source boundaries represented consistently

The new accepted main statement is `G(E_d)=2` for every odd `d>=3`, where `E_d=(2,1,0,0,1,d,0,1)`. The actual application is

`O_d=(1,1,1,0,0,1,d,1,1) --D8--> S_d=(1,1,1,0,0,1,d,0,1) --M12--> E_d`.

The reply from S excludes two from S. **Only O-local D8 is newly closed.** This is distinguished from the original parent's already closed operation also named D8. The two-step O-to-S-to-E path is not described as a value-two option of O, and no exact value of S is inferred.

The E table is consistently stated as 13 raw operations and 10 distinct children: drop has value zero, the D8 child is old `U_d=(2,1,0,0,1,d,0,0)=1`, and the other eight children each have a value-two reply. Those eight replies begin at E's children, not at E. Complete mex obligations are retained rather than promoting the older E-not-one statement directly to equality.

The support domains and the actual endpoint proofs remain separate:

| Exact support | Represented conclusion/domain |
|---|---|
| `T_d=(2,1,0,0,d,0,0)` | Value one, odd `d>=3` |
| `F_d=(2,1,0,0,d,0,1)` | Value two, odd `d>=3`; F3 uses the distinct old actual CF2 proof |
| `R_c=(2,0,0,0,c,0,1)` | Value two, even `c>=4` |
| `R2=(2,0,0,0,2,0,1)` | Separately proved fixed value-two boundary |
| `V_d=(3,0,0,0,d,0,1)` | Value two, odd `d>=3`; V3 uses R2, larger odd d uses even R at d−1 |

The three actual R2 conjugate targets remain `(2,4,0)=2`, `(1,0,4,0)=2`, and `(3,0,4,0)=1`, each at parameter 4 within its precise old contract. No even `c>=4` theorem is extended to 2. Old and new R/S labels are disambiguated by full tuples. Prior A/Y/K results retain even `c>=4`, and the alternative Y proof does not add an extra O-row closure. No E/O induction or smaller-E premise is introduced; the unused five-table L=1 exploration remains outside the accepted dependency graph and counts.

The residual is consistently reduced from three to **two noncentral O rows**:

| O row | Still-unresolved full child |
|---|---|
| D2 | `(1,0,1,0,0,1,d,1,1)` |
| M89 | `(1,1,1,0,0,1,d,2)` |

The genuine central condition `G(C_d)!=2`, `C_d=(1,1,1,0,0,1,d-1,1,1)`, remains separate. There are **three pointwise conditions generally**, and **two at d=3** after the actual `C3 --D7--> O1=2` reply. For larger d, the smaller equality `O_(d-2)=2` must be established before deleting the central condition. The all-odd two-row condition remains equivalent to all-odd O=2; neither side is claimed proved.

The original-parent ledger remains **13/18 for odd d>=5**, with D3/D4/D5/M23/M45 open, and **12/18 at d=3**, where original D7 also remains open. O=2, original D4, original-parent equality, general Q=3 and the staircase formula remain open. The next entry consistently prioritizes the complete O-D2 one-step table and retains M89 as the other residual.

The audit and README retain honest proof-object denominators: six new tables, 64 raw operations, 42 distinct rows summed within tables, 118 affine plus 15 fixed comparisons, 36 EE profiles plus six fixed child words, three fixed conjugacies and six mex arguments. Accepted-parent context is separate. These counts are not numerical SG samples or globally unique positions. This navigation review does not independently re-prove those mathematical objects.

## 3. Actual links and section anchors

The link check used the actual repository, not a preview overlay. It covered all newly authored navigation regions, both complete new audit entries, and Markdown links in the four frozen new manuscripts. Preserved historical regions were not swept for unrelated link defects.

| Inspected source region | Local Markdown link occurrences |
|---|---:|
| New HANDOFF prefix | 8 |
| Q current checkpoint and Section 35 | 6 |
| PLAN current checkpoint | 6 |
| New O superseding header | 3 |
| New original-parent current header | 2 |
| Main O-D8 audit and evidence README | 15 |
| Four frozen new manuscripts | 4 |
| **Total** | **44** |

All **44** occurrences resolve: **42 file targets and two directory targets**, covering **17 distinct local targets**. There are no missing targets. The two directories are the actual Reviewer and Verifier packages. All eight outputs previously identified as planned in preview now exist: acceptance gate, the two role directories, publication checks, both remote records, evidence map and global manifest.

All **six fragment occurrences** resolve against actual Markdown headings:

- Five point to `35-a-value-two-reply-closes-the-local-o-d8-row-1-december-2026` in Q.
- One frozen-main reference points to preserved `34-the-local-o-m12-child-has-value-one-1-december-2026` in Q.

The new top-level Section 35 and Research hygiene Section 36 each occur exactly once. Anchored top-level heading matches were used for byte boundaries, avoiding accidental matches inside subsection headings. The two already-known broken links inside the protected historical HANDOFF snapshot were deliberately excluded: `research/CRIM4_AUTOMATON_FAMILY_REDUCTION.md` and `research/CRIM4_PROVED_SUBFAMILIES.md`. They were not repaired or counted as newly introduced defects.

## 4. Protected bytes independently compared with the fixed commit

The checks below used the actual assembled files and `git show` of the fixed accepted input. They do not merely repeat the generator's own preservation claims.

| Protected region | Bytes | SHA-256 | Result |
|---|---:|---|---|
| HANDOFF historical marker through EOF | 17004 | `a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45` | Exact equality |
| Q top-level Sections 1–34 | 151307 | `e84eab75b365730efe9078a7e606b192621c593f65882ec91c7cb0951cee31ac` | Exact equality |
| PLAN prefix before current checkpoint | 9699 | `65ac6bae527b00811be50a6f466c2baf0f2bfd2aa800557821974c5d4905e99c` | Exact equality |
| Entire prior O file after removing only new header | 21681 | `22529a8fb9a068e00abbfc627f1a94ecb937ccc71ad8cf4b076b770ac32c9836` | Exact equality |
| Original-parent Status through EOF | 6239 | `ebd65970fa43f16937a0878857ceb96028f2c4ccdec18cfb0457ba93ac60d02d` | Exact equality |

The original-parent title is also identical. Q's Research hygiene body is unchanged; only its top-level number moves from 35 to 36. The Q Target/Status introduction is identical apart from the explicit historical range changing from Sections 1–33 to Sections 1–34. Every reviewed newly authored literal region occurs exactly once in its actual destination. Historical O headers and their older residual counts are retained and explicitly superseded by the new header.

## 5. Evidence files, independent decisions and exact inventory

The following actual records were hash-checked before their relevant contents or bindings were inspected. Paths in this table are under `audit/q_od8_reply/` unless stated otherwise.

| Record | SHA-256 observed |
|---|---|
| `acceptance_gate.json` | `3aebeff89b6733b234b43d8f4befb6942315eef9f167865eec4ab1023c4a4975` |
| `reviewer/REVIEW_SUMMARY.md` | `7328d1c8ed316266f82de83909d0c7eba044a8a9bcfc83a85386e719422ae226` |
| `reviewer/SHA256SUMS.txt` | `c9aa05f5cfa515a4fcf54873e325f8814a99d316e8bf4f0414540fd592aad73a` |
| `verifier/VERIFIER_REPORT.md` | `3f855ead5334e79da5004e30a78b601e026203a12365c8bb46a33fc67e7e97e4` |
| `verifier/SHA256SUMS` | `d4aa07ea16aa098dfc666b1b2d5381480b6b3f4f8125894721b7ac565e53e2fb` |
| `publication_checks.json` | `43ca3a020e0c26aa6f35d428179232b6a80ebe139bb4c49cdfd2f72d54c1a2cb` |
| `publication_replay/execution.json` | `3184a33451079a6d00e4b617f6cce23db7d2e1476a00b46dc9bb3cd5f936e10f` |
| `publication_replay/result/observations.json` | `04de19fbbbac3a48459c9b74fa28849fe33a191a0d34a8676fedf752b25a63a8` |
| `remote_incremental.json` | `340f251bc645e1dc21fe62694e30322bee23d072eacdd052b3654f6b6114d884` |
| `remote_prepublication.json` | `a6d71ef30e3e19181d7d255e9e78b4f74b5f37e2ef9e172956532fa3f8ab39ad` |
| `EVIDENCE_MAP.json` | `20146bb795f1449f6b3ae9dcecb1f9b8c14305aeaf9d7d19c9fd0059d3aa8a2e` |
| `SHA256SUMS` | `18f1e9ec1650678135f2ec1d269701f480021798a612d9633d414997ae0b7b15` |
| `staging_checks.json` | `a64c99504cea66b874eb70108bf63fc6cfcd442305a8b6ff4765421b9dbac9fd` |

Both independent reports are present, readable, and match their acceptance-gate report digests. They state acceptance of all four frozen manuscripts in the stated domains. The Reviewer notes informational scope guards rather than an unresolved defect; the fresh Verifier reports P0/P1/P2 all zero. The Reviewer manifest has 253 entries, the Verifier manifest 45 entries; all their listed actual files match their recorded hashes.

The final-path replay record reports actual repository and research paths, start `2026-11-30T22:11:03.904747+00:00`, finish `2026-11-30T22:11:04.158363+00:00`, exit 0 and empty stderr. Its script identity is `4c22c5153e300c18d0ec0a125ea784dee74181d375e5136007c9490efe4cd05b`, bound in the gate and preserved packages. Its observations were directly compared byte for byte with `verifier/runs/run_001/result/observations.json` and are identical. This review inspected the existing run and its bindings; it did not execute a replay.

The current package file inventory is:

| Actual area | Files |
|---|---:|
| `author/` | 43 |
| `reviewer/` | 254 |
| `verifier/` | 46 |
| `publication_replay/` | 27 |
| Package top-level files | 8 |
| **`audit/q_od8_reply/` total** | **378** |
| Five navigation files, four authoritative research files and main audit outside that directory | 10 |
| **Observed publication paths / staged paths** | **388** |

The bootstrap evidence map contains **386 file records**, excluding itself and the global manifest. Its membership, sizes and hashes agree with actual files and the global manifest. The global manifest has **387 distinct entries**, excluding only itself; all 387 actual file digests match. Its entry set plus the manifest itself equals the observed set of 388 staged paths. Hashing an evidence script is a byte-identity check, not execution or mathematical review of that script.

The actual final remote record is timestamped **2026-11-30 22:07:59 UTC** and records all requested prepublication preconditions as observed. This review verifies that record's presence and supplied digest; it made no new remote requests and does not claim publication has occurred.

The preserved bootstrap staging receipt records `git diff --cached --check` **exit 2**, with **37 whitespace-warning lines** and no reported conflict marker. Its earlier snapshot contains 385 paths, before the receipt and bootstrap indexes were added. This is not a formatting pass. Retained whitespace in immutable source/report/raw-output evidence is not rewritten or counted as a new navigation defect.

## 6. Seal and subsequent publication boundary

At inspection time the sole explicitly planned review artifact was this report, destined for `audit/q_od8_reply/navigation_postassembly.md`. Its absence before delivery is not a missing navigational target: the README identifies its artifact role, and root is responsible for copying the sealed report and regenerating the evidence map, global manifest and staging metadata afterward. Those later metadata bytes and any resulting staged tree or publication commit are outside this observed snapshot. No claim is made that the bootstrap index or staging hashes above will remain the final ones.

The five navigation files, four accepted mathematical files, primary audit, README and independent role artifacts require no change arising from this review. The report is sealed once at `/workspace/scratch/41e6a1a96562/od8_navigation_postassembly.md`; its SHA-256 is delivered separately to avoid a self-referential digest. The authorized navigation review stops here.
