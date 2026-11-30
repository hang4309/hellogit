# Independent publication-only verification: Q D8

## Decision

**APPROVE the supplied publication core** bound by

`publication_core_manifest.json`, SHA-256
`2b6aa64444effaa048628e8a4088402258647e22313b969a3e65f89f497fbbc0`.

The actual 68 core files, totaling 1,003,504 bytes, match that manifest exactly. No new publication defect was found. The frozen-to-published proof changes are limited to the stated status/navigation updates and exactly two blank-line removals in the main proof's appendix tables. The endpoint mathematical body is unchanged.

This is a separate publication judgment. The mathematical report, its seal, and every sealed mathematical artifact remain unchanged. No mathematical checker was rerun or imported, and no new SG, game-tree, DFA, or parameter calculation was performed.

The previously sealed mathematical approval remains:

\[
G(1^6,d,0,1)=1\qquad\text{for all odd }d\ge3,
\]

assembled from the main odd `d>=5` theorem and a separate fixed `d=3` proof. The original parent's `d=3` D7 obligation, parent equality, and full Q remain open.

## 1. Identity and review order

The core-manifest hash was verified before reading the candidate publication contents. All 68 listed file sizes and hashes were then verified before substantive publication inspection. The fixed mathematical input remains

`b0d32b10887aee19d98c3dde1443591f208e63d5`.

The original independent mathematical seal remains SHA-256
`ef515955a29bd5ca6d091e03c6107971fd259cd8526b779fba4e98cc7194a06a`.
Its 19 bound artifacts match both their original verifier copies and their repository archive copies. The separate checksum inventory and the seal itself are also unchanged.

The original mathematical report remains SHA-256
`f28e28ed1fd23ffaa36185dc3c8006454a28109f94a2af20a1f426073eee80d0`.
The author's and other reviewer's code or outputs were not used to reconsider that already sealed mathematical verdict. Their publication copies were inspected only for evidence completeness and byte provenance.

## 2. Frozen proofs and permitted publication differences

| Proof | Frozen SHA-256 | Published SHA-256 |
|---|---|---|
| Odd D8 support | `222c8d15b0ed5e384326cbeaab5f3dbd5561242b6830fd778c5e561f5864b2a1` | `48f1076cc5b0039f7f43799be9ffd748e30967f5743ca05295f28f015301f5ea` |
| Separate d=3 endpoint | `5533bd729bd95ab99fbf0ab51463e54c0d11ab828ae9c7eef45157040ae0c4a4` | `67a5cae13f44c7e22dca98ea923fd7f499f3e0c0c60a922e775b56de0b63df93` |

For each proof the checker applied an exact allowed status-block substitution to the frozen bytes and compared the result with the published bytes. It did not use broad whitespace normalization.

For the main proof, it additionally removed exactly these two otherwise empty lines:

1. The blank line between the Appendix A DFA-profile table delimiter and its first data row.
2. The blank line between the Appendix B accepted-source table delimiter and its first data row.

No mathematical statement, operation, reply, source condition, profile, or source hash changed. The main theorem still states odd `d>=5`; the combined all-odd conclusion is supplied through current navigation and the separate endpoint. The endpoint itself differs only in its status/navigation block.

The independently generated unified diff is byte-identical to the archived `proof_publication.diff`, SHA-256
`580ec83dbcf3a734277ab525f2fd06839b1c5b10bb9d4c837fb454e52541ad2a`.

All 20 published main-proof table delimiters and all six endpoint table delimiters have contiguous header and data rows. The reviewer's reported P2 appendix gaps are therefore repaired in the publication copy, while the frozen review inputs remain untouched.

## 3. Historical body preservation

The check compared the changed historical documents directly with local `git show` bytes from the fixed accepted commit. The only modified pre-existing tracked files are the five approved documentation files listed below.

| Document | Exact preserved region | Region bytes | SHA-256 |
|---|---|---:|---|
| Q family reduction | Sections 1–24 | 94,222 | `0483f00f75d4daa941afe3584b3c3460be0647fbeb9d9042cc6e808c76372b96` |
| Positive nimber plan | All content before its current Q checkpoint | 9,699 | `65ac6bae527b00811be50a6f466c2baf0f2bfd2aa800557821974c5d4905e99c` |
| Original-parent two-right reduction | Entire body beginning at the historical Status block | 6,239 | `ebd65970fa43f16937a0878857ceb96028f2c4ccdec18cfb0457ba93ac60d02d` |
| Central reduction R2 | Entire body beginning at the historical Status block | 12,926 | `a7f143fffa2c490580f46d66b685897979dfe246fd0871ab19d3dcea1d79706b` |
| Root HANDOFF | Final historical tail | 17,004 | `a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45` |

The Q research-hygiene body is also byte-identical; its heading is renumbered from Section 25 to Section 26 to accommodate the new Section 25. The Q title and target are unchanged. The new ledger frontmatter points to the current result without rewriting the older proofs.

In particular the CentralR2 protected-suffix theorem's historical mathematical body still requires even `c>=4`. The publication does not replace that condition by `c>=2`.

The preserved HANDOFF tail's known historical missing relative link remains an explicitly recorded legacy P2 documentation item. It is not a newly introduced link or a current proof dependency and was not reclassified as one.

## 4. Current mathematical scope and parent bookkeeping

Current root HANDOFF, Q Section 25, the proof-plan checkpoint, the audit record, and both historical-ledger navigation blocks consistently distinguish:

- The main proof for odd `d>=5`.
- The independently proved fixed reply `J=(1^6,2,0,0)` used at `d=3`.
- The assembled conclusion for every odd `d>=3`.
- The unchanged `c>=4` range of the older even protected-suffix theorem.
- The still-open original-parent D7 child `(1^6,2,1,1)` at `d=3`, which is different from the double-zero reply used inside D8.

The exact parent-label bookkeeping is correct:

| Original-parent domain | Closed exclusions | Open exclusions |
|---|---|---|
| Odd `d>=5` | 11: D1, D2, D7, D8, D9, M12, M56, M67, M78, M89, final deletion | 7: D3, D4, D5, D6, M23, M34, M45 |
| `d=3` | 10: the preceding closed set with D7 removed | 8: the preceding open set with D7 added |

These are disjoint partitions of the accepted original parent's 18 operation labels. The publication adds only D8 to the previously closed set. It does not convert the remaining local exclusions into a proof of the parent value, general Q, exact Q=3, or the staircase statement.

The eight accepted-source hashes were also rebound to their exact fixed-commit bytes. Current source-navigation changes do not replace those immutable source identities.

## 5. Evidence completeness and current navigation

Every artifact named in the sealed reviewer evidence manifest and the declared main/endpoint author manifests is available at its archive destination and byte-identical to its original handoff artifact. Frozen manuscripts relocated to the shared `frozen/` directory are explicitly bound there. This covers 22 reviewer artifact bindings and 12 author-manifest binding records; the latter include repeated references from the endpoint's two manifests. The 19 sealed verifier artifacts were separately checked as described above. All four acceptance report/seal references match their original and archived bytes.

The endpoint author's transcript is accurately labeled as later preservation of an observed combined tool-output field. It explicitly leaves the original timestamp and separate stdout/stderr streams unknown. The publication does not invent an empty stderr, a new execution timestamp, or a checker rerun. Author execution material remains provenance, not independent acceptance evidence.

The checker verified **37 current local Markdown links**, including every current Section 25 fragment, proof navigation, audit navigation, and linked acceptance/evidence artifact. Historical links inside the preserved older bodies and HANDOFF tail were kept outside the set of new dependencies.

The two external Markdown URLs encountered in current navigation were not fetched. Public issue, PR, workflow, and mail facts in the root's `external_status.json` and summaries are treated as **root provenance**, with internal scope consistency checked. This verifier performed no independent external refresh and makes no independent claim about those remote states.

## 6. Actual execution

The newly written publication checker was executed once at
`2026-11-30T10:30:50.794782+00:00`.
It exited with code **0**, with empty stderr. There were no failed publication-checker executions. The actual command, source digest, raw stdout/stderr, exit code, and observations are retained beside this report.

The checker performs byte comparisons, manifest binding, exact permitted text transformations, parent-label bookkeeping, and local-link checks only. It neither imports nor executes any mathematical checker, old test, certificate, or CI workflow. It performs no external calls and makes no repository edits.

## 7. Publication evidence hashes and scope limit

| Artifact | SHA-256 |
|---|---|
| `check_publication_v1.py` | `0dcccdf887e5db790960722fd63f5d4fb39d0829660006ba21604b99ae9b23d3` |
| `publication_observations_v1.json` | `54e6afae489d041b5bc1a86b1dd2b799aaa8d409a22c674906d0d1dcf0f790b0` |
| `RUN_01.stdout.txt` | `a88f97c22b5cf17146420e854a2b93f7075ac0d07b7d4d1552b4a9739b28f4f7` |
| `RUN_01.stderr.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `RUN_01.exit_code.txt` | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` |
| `RUN_01.receipt.json` | `22a17810899c54d02fff0d5be738448aedcc7026508b0ecac4bf4f61c66b4dd2` |
| `independent_proof_publication.diff` | `580ec83dbcf3a734277ab525f2fd06839b1c5b10bb9d4c837fb454e52541ad2a` |
| `frozen_core_manifest.json` | `2b6aa64444effaa048628e8a4088402258647e22313b969a3e65f89f497fbbc0` |
| `pre_read_hash_check.json` | `db6f9645254df64aceae368a888642a0de9ed0c84b9e95e8e9a6e869f5b6a57f` |

This approval binds the supplied 68-file core, not hypothetical later changes to those files. The core manifest expressly excludes subsequent publication reports and final binding records; those may be appended and separately bound without changing this verdict. The original mathematical seal and report stay untouched.
