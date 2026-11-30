# Final publication verdict: Q / D4 short interfaces

**Decision: ACCEPT the frozen publication input for its stated byte, binding, navigation and scope claims. No P0 or P1 publication defect was found.**

This is a pre-publication verdict on the exact local input described below. It is not a new mathematical verdict and does not attest a future commit, branch update, remote tree, PR state or main ref. The root publisher remains responsible for the expected-head update and the actual remote readback.

## 1. Role and fixed input

The repository inspected was `/workspace/scratch/ed9e1de5dec9/open-math-research`. Its HEAD was still `e4f01b60ba7d5db1d141c203be992667b8ca277f`, on `crim4-staircase-sg-20261129`.

The first intake operation verified the supplied publication manifest SHA-256 before using its records:

`d453937f68df25cb5612d10045a16b175a4fe7f675d0b1436770f608ea47a95e`

That manifest, `audit/crim4_q_d4_short_interface/PUBLICATION_INPUT_SHA256SUMS.txt`, has **347 distinct paths and 4,173,630 bytes of listed content**. Every listed digest matched the actual repository bytes. The final changed-path set was exactly those 347 paths plus the manifest itself and the separately declared `PUBLICATION_EXTERNAL_REFRESH.json`: **349 files, 4,226,171 bytes total**. No additional changed or untracked path was silently included. The initial intake preceded the explicit refresh supplement and consequently observed 348 paths; the final captured check verifies the declared 349-path set.

The refresh supplement was independently pinned to:

`539b61a7e8a475a7c04b5b24e020678b614f2cf7e34ae9519ecba17ee1183941`

It is 895 bytes. The input manifest was unchanged when the supplement was added.

All mathematical role verdicts had already been sealed before this publication pass. I read the relevant sealed reports and public claims, checked their byte bindings and scope, and wrote a new publication-only checker. I did not execute any author, Reviewer, fresh Verifier, recovery, repository mathematics, SG, game-tree, parameter-sweep, old-test or CI program. No repository file was modified. Old executable sources were treated as archived bytes only.

## 2. Published mathematical bodies are the accepted frozen bodies

For each new research manuscript, the complete byte suffix beginning with its accepted-input marker equals the corresponding frozen author manuscript. This comparison includes the marker, every mathematical paragraph, tables, appendices and the historical intermediate-stage wording. The first title line was also preserved. Changes preceding the marker are status/navigation headers; those headers explicitly leave original D4 and the original parent open and point to the current combined result.

| Manuscript | Frozen whole-file SHA-256 | Unchanged body bytes | Unchanged body SHA-256 |
|---|---|---:|---|
| U1 | `a59686b57120a01968bc0b19ed0917c084d9488f071e2cd8a79e4e9bfe347a02` | 10,486 | `088c662039c940700fb5e1870351a62deae71a39bd50c942864044c85928c582` |
| U2 | `38e3397e8e8b4b283e7c588f7218680ccd9862cb3725b5191381f8b26f235a3f` | 11,011 | `e8167fe68b4e5ccb7b17a8ddccb374c0b5571bd7da7a6391f14ef0e15c6b7002` |
| Cgap | `f7ee7c65095195ca590778a2ed261a905d88962b12e76773b95aeecfca0b99b2` | 16,291 | `160c6986a2b65bb14d1c55427ecf49fd70f76da628d3c86ce7f5457ce559c872` |

The U1/U2 marker is `**Fixed accepted input:**`; the Cgap marker is `**Old accepted input:**`. The independently observed published whole-file hashes also match `PUBLICATION_BINDING.json`. That JSON was checked against actual files rather than accepted as evidence by itself.

The frozen U1 body's intermediate status has not been silently rewritten to pretend it originally settled U2. The current header and Section 29 give the later combined status, and the audit explicitly explains this separation.

## 3. Navigation insertion and historical preservation

The three exact drafts approved by the integration review were found unchanged both in their archived navigation copies and in the intended live locations. Their copies in the Reviewer and fresh Verifier integration input archives also match.

| Draft | SHA-256 | Actual placement |
|---|---|---|
| `HANDOFF_PREFIX.md` | `fd2b90ad2a2148346dfba1bd5dd16147a305963d4ebf632da800debd8af63c55` | Complete root HANDOFF prefix before the historical-snapshot marker |
| `Q_SECTION_29.md` | `a27b8a42343ac27f2b648634bad0a639296b4011407b7491dfc57def08482530` | Complete new Q Section 29, ending immediately before Section 30 |
| `PLAN_CURRENT.md` | `a959be3dc1d8cabedfa3cb2026a8cedbabfdaaf7b0f73a4d4e69c1d70bbbaebd` | Complete current Q checkpoint block in the plan |

Direct comparison with `git show e4f01b60ba7d5db1d141c203be992667b8ca277f:<path>` confirmed these preservation claims:

| Preserved region | Bytes | SHA-256 |
|---|---:|---|
| Q Sections 1–28 | 116,702 | `5a50902bc2a326d6f84facadaaabc6188e6a34990f744702468aa39786d71c56` |
| Original-parent ledger, including `**Status:**` and everything after it | 6,239 | `ebd65970fa43f16937a0878857ceb96028f2c4ccdec18cfb0457ba93ac60d02d` |
| Plan prefix before the current Q checkpoint | 9,699 | `65ac6bae527b00811be50a6f466c2baf0f2bfd2aa800557821974c5d4905e99c` |
| HANDOFF historical tail, including its snapshot marker | 17,004 | `a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45` |

The Q research-hygiene section is unchanged apart from its heading number moving from 29 to 30. All four old D4 research manuscripts are byte-identical to e4f01b6: the original reduction, terminal supports, gap-S support and odd-gap replies. Their observed full hashes are recorded in the detailed evidence.

All **43 current relative links and anchors** found in the new proof texts, audit, current HANDOFF prefix, Q header/Section 29, plan current block and parent-ledger header resolve to existing destinations. This current-entry check intentionally excludes the unchanged historical HANDOFF tail. Its two previously disclosed broken historical navigation links remain a nonblocking historical-document limitation; they are not new proof inputs.

## 4. Independent role records and scope are represented accurately

Ten archived source directories were compared against their actual original sealed or retained working locations, excluding interpreter caches. Every archived file matched and the file sets, counts and bytes agreed. These are the two author archives, four Reviewer archives, three fresh Verifier archives and the earlier publication-recovery archive. The **206 entries across 13 archived seal files** all match. These numbers describe publication bookkeeping, not theorem or parameter-test counts.

The actual hashes of the three mathematical Reviewer reports, the two mathematical fresh Verifier reports and the two integration reports match the hashes printed by the audit. The separate recovery verdict also matches its independently supplied hash. The author archives are retained evidence; no author PASS was used as the acceptance criterion.

Read-only inspection confirmed the three recorded Reviewer mathematical runs have exit 0, empty stderr and correctly bound executed-source/stdout/stderr hashes. The archived fresh Verifier initial literal-reader failure remains present with exit 1 and a 1,420-byte stderr. Its final U1/U2 and Cgap mathematical records have exit 0 and empty stderr. The integration capture also has exit 0 and empty stderr. No recorded command was rerun.

The audit properly distinguishes these limits:

- The Reviewer separately judged U1, U2 and Cgap mathematics and later read all three current-entry drafts for logic and scope.
- The fresh Verifier's later logical addendum covers **Q Section 29.4 and HANDOFF Section 4 only**. **PLAN_CURRENT was hash-bound, not content-reviewed by that Verifier.** The audit states that limitation explicitly.
- Reviewer P2 wording excludes certification of the author's execution history. The fresh Verifier's P2-zero statement applies to its own declared mathematical scope. These are not contradictory assertions or certification of unrelated author explorations.
- The original false U2 exploratory EE extrapolation, the fresh Verifier parsing failure, and the earlier recovery checker's own mistakes remain in their respective archives. They are not promoted into accepted mathematical premises.

The supplied role records and frozen-input bindings support the audit's account of separate mathematical review. Hash equality authenticates the retained artifacts, not an external attestation of model identity or every historical execution event. This publication pass does not expand the sealed mathematical verdicts.

## 5. Current claims and public-data scope

The new current entries agree with the sealed mathematical and logical verdicts: for every odd d>=3, Bgap=Cgap=1 and G(A)>=3. They do not claim an exact A value. They leave original D4, R, the parent equality, general Q exclusion, exact Q=3 and the staircase formula unproved.

The complete R=2 condition retains its four separate no-two obligations and the remaining one-witness candidates C^R, M^R, E^R and T. A is removed by its accepted lower bound; I was already outside that witness set; T remains. The parent ledger still has thirteen closed/five open obligations for odd d>=5, and twelve closed/six open at d=3. No parent obligation is presented as newly closed.

The exact changed-path set is confined to the three new Q proofs, the four permitted current-entry documents, the new Q audit and its evidence directory. Historical non-Q prose inside preserved documents was not changed. The package continues to state Draft, no merge, no base synchronization and no main modification. It distinguishes the already recovered e4f01b6 package from the yet-to-be-published current update.

All 349 bound inputs are UTF-8 text. No symlink or cache path is included. A static scan found no email address and no high-confidence private-key, GitHub-token, OpenAI-token, AWS-access-key or bearer-credential match. Direct reading of `EXTERNAL_STATUS.json` and the appended refresh record found public issue/commit URLs and scoped counts/booleans, without a personal profile or private mail body. This is a content inspection and specified-pattern check, not a universal secret-detection guarantee.

The refresh record's 23:07:38 UTC+8 timestamp, unchanged issue/PR/main fields and no-mail/no-write declarations are within the explicitly supplied refresh scope. I checked its hash and published content, not the authenticity or freshness of external queries. This pass made no external mail, GitHub or browser query.

## 6. Captured execution and remaining boundary

The new publication checker ran once and completed **53 checks, zero failures, exit 0, empty stderr**. The separate initial manifest intake also exited 0. Both runs retain the exact executed source, command, output, error stream, times, exit code and hashes. No failed final-publication run was omitted.

Principal evidence: [FINAL_BYTE_AND_SCOPE_CHECKS.json](FINAL_BYTE_AND_SCOPE_CHECKS.json), SHA-256:

`0315563086349725aa35102603d3bed73f6ea0d2a4c87899cc74e365979e6a51`

Final checker source SHA-256:

`821370edae783e3ee7843b4bdca0c73a36e7bb6fd313ae13f5aa609053d0d5f8`

Final stdout SHA-256:

`4f69cb32573618a226ef31eeb19f9f14d1352e98f48a487a09032d1da951b888`

Final stderr SHA-256:

`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

**P0: none. P1: none. P2: disclosed scope limits only**—the unchanged historical navigation defects, author-history certification outside the mathematical verdict, the fresh Verifier's limited integration scope, and external-query/remote-publication attestation outside this byte review.

The decision covers the frozen 349-file input. Copying this report directory, constructing the total publication manifest, creating the final commit and checking the remote branch/tree/HANDOFF/PR/main are subsequent publisher actions; they are not pre-certified here. No mathematical or publication defect requiring another proof revision was found, and this audit stops at that completed scope.
