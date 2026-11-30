# Q v4 closure: independent documentation and scope review

Date: 30 November 2026.

## Verdict

**APPROVE for documentation scope on the exact artifacts bound below.** No P0 or P1 documentation-scope defect was found. Two P2 missing-link limitations are inherited from the required byte-preserved historical HANDOFF tail; neither is introduced by this closure update.

This is not a mathematical approval, a reproof, or a publication-completion verdict. The three proofs remain subject to their separate Reviewer and fresh Verifier decisions. Their `Status: proved` lines were treated as claims to compare with the authorized theorem domains, not as evidence of approval. The forthcoming closure audit is an explicitly permitted pending artifact, and the actual mathematical-commit substitutions are not yet due.

## Role and permitted operations

The reviewer did not draft or edit the proposed mathematical notes, status documents, audit indexes, or HANDOFF. Review used local byte hashes, fixed Git objects, exact text and diff comparison, relative-link/heading resolution, and documentation row-label counting only. No SG evaluator, game-tree expansion, parameter sweep, old tests, CI, GitHub, or mailbox access was used. The repository remained clean at `064d7b7d2f1e389a07e329b8e4357ba1e5895bed` throughout these checks.

The inspection surface was the overlay of `/workspace/scratch/261f044369bd/q_v4_final` on that fixed repository. Artifacts outside the overlay were read from the fixed Git objects when resolving links and source bindings. The stated mathematical conclusions supplied with the review assignment were the scope specification; this review did not independently derive them.

## Hash-before-read and exact inputs

The supplied HANDOFF prefix was hashed before content inspection and matched the assigned digest. The binding manifests, HANDOFF, and six status diffs were hashed before reading their contents. Each proof artifact was then verified against its manifest before scope inspection. During review, the coordinator notified a display-math delimiter update to the R and closure notes. Those replacement bytes and the new manifest were hashed before inspection; the final verdict binds the following current versions.

| Artifact | SHA-256 |
|---|---|
| `q_v4_final/note_bindings.json` | `2af1e39ad725358d73b55a02f109357b98343c4e9c58952a9bb4b74175cd883f` |
| `q_v4_final/status_bindings.json` | `98f6b0984134ac66f51e06e0c4f0b6ece7c509eeb8504ddbbb4f1dda1ebdfba3` |
| `research/CRIM4_Q_R_SHORT_REPLACEMENTS.md` | `0dfd7590f0311656dbbdbfd155fad7b82177a350ecc77bfb89e5489b4599de91` |
| `research/CRIM4_Q_R_FOUR_RIGHT_ONES.md` | `61a4b86341226b55961f5a11fa519b7424577c3a3bfcd22c3ea6f988b6b91e6d` |
| `research/CRIM4_Q_FOUR_LEFT_V4_CLOSURE.md` | `bf7aaba74a44c1c72601e6da75cb69e1a5e104e6b4bb405aee1f93d31ea922d6` |
| `research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md` | `deaa6f605f093593c383f3d08f6a93c89c39c9f52fe2adf7f97729146ef003f9` |
| `research/CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md` | `b8e1eeafc321ad8c99d158b5fc33573308f8cd47a7266aae63f859bcb82c7331` |
| `research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md` | `9e54f9760299488319664e3ecbddf1c1cebb68ad042644cfd1dc181d9dbf8ca2` |
| `research/CRIM4_Q_LEFT_ZERO_BOUNDARY.md` | `417344d8f75247e482a913956c3d56c17e33676c11dea08e7f4e96267041130c` |
| `audit/CRIM4_Q_V4_PROGRESS_REVIEW.md` | `50d27114e22ae30376d2d467bed17ae2add2697bb2195f9dc50f1ef1cd6641cc` |
| `audit/CRIM4_Q_M67_DIRECT_MERGE_REVIEW.md` | `8552cd03c4f4fbca9462d019e0da726d9ff2e3aa4768cab3691efd033c3d9404` |
| `q_v4_handoff_prefix.md` | `66971c59c5f4a7c48aa052d40fe25d40ad6edc199a890bf9f8c8fb2f8d18d27e` |
| `q_v4_final/HANDOFF.md` | `9dbc91d5b78fa6d991048dad5b16b20676fdb24a972ebc936a14f354e8ca0640` |

All three draft hashes and all three current final hashes in `note_bindings.json` matched the actual files. All six old status hashes matched their `064d7b7` Git objects, and all six new status hashes matched the overlay files. Each supplied `.status.diff` was reproduced exactly from those old and new bytes; no omitted status change was found.

## Domain and summary comparison

The new proof statements, Q Section 17, the updated eighteen-row ledger, proof-plan checkpoint, boundary pointer, and HANDOFF agree on these conclusions wherever they summarize them:

| Family | Exact domain | Claimed result retained |
|---|---|---|
| `H_d=(3,0,d,2,1)` | Odd `d>=3` | SG 2 |
| `K_c=(3,0,c,3)` | Even `c>=2` | SG 2 |
| `R meld(c,2,1)`, `R=(3,1)` | Even `c>=4` | SG 2 |
| `R meld(d,2,0,1)` | Odd `d>=5` | SG 2 |
| `R meld(d,1^4)` | Odd `d>=5` | SG 2 |
| `A meld(c,2,1)`, `A=(1^4)` | Even `c>=4` | SG 2 |
| `X_d(4,4)` | Odd `d>=5` | SG 2 |
| `X_c(5,4)` | Even `c>=4` | SG is not 2, including `Q(5,4)`; no exact SG value assigned |

The two left-merge exclusions are assigned the common short R target. The right M7,8 exclusion is assigned the new merge of `d` with its following 1, reaching `A meld(d+1,2,1)` with even `d+1>=6`. The earlier A-prefixed `E_(d-1)(1)` candidate is not silently promoted to a proved input. M6,7 remains an existing contribution and is not counted again as new progress.

The current ledger contains the documented eighteen row labels: D1-D9, M1,2-M8,9, and final deletion. This is a text-level count, not regeneration or verification of the old option classification. The current text consistently reports fifteen fixed exclusions plus three new exclusions, hence all eighteen closed. Q Sections 15 and 16 are explicitly historical, as are the old fourteen/four and fifteen/three audit checkpoints. The historical handoff tail is also explicitly introduced as an old snapshot whose current/latest wording is superseded by the new prefix.

The `d=3` endpoint remains attached to the old v=2 result and to the `c=4` A E(0) case. No current summary extends the v=4 theorem to `d=3`. The R result is restricted to four right ones and the A E result to `p=0`; the general-even-n R rows remain unproved in the ledger. `X5(4,6)` is the selected next parent and is not assigned a proved value. The full four-left-one strip, general even-even X5, general Q exclusion, exact Q=3, staircase conclusion, and even-u>=6,v=0 SG-1 witness gap remain open in the current summaries.

## Fixed sources and dependency presentation

The two source manifests containing explicit hash tables have eighteen rows in total. Every row matched the referenced object at `064d7b7`; this count is manifest rows, not eighteen different source files. The three new-proof input binding rows also match the current H/K and R files, including the replacement R hash. Neither superseded final R/closure hash remains in the current proof text.

The closure note identifies the fifteen-exclusion criterion as an input from the fixed `Current V4` object, whose old digest is `b3f15d725cbbe35bd3c2f9a1e04a28e5606a59d4f441735b301dfc106646000c`. It does not import the newly closed working-tree ledger as proof of its own theorem. The documented dependency order is lower fixed inputs, independent H/K, short R results, A E(0), and v=4 assembly. The current ledger is a downstream summary. No textual circular premise was found; whether each mathematical dependency is valid remains the separate proof reviewers' responsibility.

The old progress audit links its reduction hash to the exact `ced35bb71c8fa1f4bea18d555b0611d37235afc1` object, yielding `813a86f610cd37b8ef7ecb968beb4ba39832e982ebba06f8c17486bf4453d6fd`. The M6,7 correction audit links its reduction hash to the exact `064d7b7` object above. Thus neither historical hash is presented as the hash of the new mutable reduction. The archived reproduction command explicitly extracts the ced35bb reduction before passing it to the old checker. It was inspected as text and not executed.

All 33 hash-bearing rows in the two historical audit indexes matched their intended local Git objects. Referenced original raw reports, scripts, and observations have no overlay replacement and remain unchanged. The only historical audit edits are the two explicitly reviewed index/status files.

## Links and headings

Across the ten reviewed Markdown overlay files, 116 relative-link occurrences resolve to existing targets and, where present, valid headings. Six relative-link occurrences point to the permitted forthcoming `audit/CRIM4_Q_V4_CLOSURE_REVIEW.md`. They are recorded as pending, not as resolved or as evidence that this new audit already exists.

The new Q Section 17 and proof-plan anchors used by HANDOFF resolve. The unchanged repository's one incoming heading link into an overlaid Markdown file still resolves. No incoming link was found for the old `#17-research-hygiene` heading moved to Section 18. No newly introduced relative-link or heading defect was found.

### P2 inherited historical-tail limitations

Two relative-link targets are absent from both the fixed HEAD and the overlay:

| Historical HANDOFF location | Missing target |
|---|---|
| Current composed line 213 | `research/CRIM4_AUTOMATON_FAMILY_REDUCTION.md` |
| Current composed line 224 | `research/CRIM4_PROVED_SUBFAMILIES.md` |

Both references already occur in the fixed historical tail. They are P2 advisory limitations because they affect old-snapshot navigation, do not alter a current closure claim, and are not new changes in this publication. The assignment requires that tail's exact bytes be retained, so this review does not request an in-place tail edit. A publication summary must not claim that every link in the entire historical handoff resolves.

External GitHub, PR, issue, CI, and mailbox-status claims were not revalidated by this local scope review. Their provenance remains the coordinator's observations; this review did not perform those account checks.

## HANDOFF preservation and commit placeholders

The composed HANDOFF starts with the exact 6,540-byte reviewed prefix. Its remaining 17,004 bytes hash to `a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45` and equal the final 17,004 bytes of HANDOFF at fixed HEAD. Preservation is an exact byte equality, not a text-normalized comparison.

The prefix contains two `MATH_COMMIT_SHA` occurrences and one `MATH_COMMIT_SHORT` occurrence. They are valid pre-publication placeholders at this stage. They must be replaced only after the actual mathematical commit exists, using that commit's full and short SHA; the historical tail must remain unchanged. This report does not claim that either the mathematical publication or subsequent HANDOFF commit has occurred.

Before publication is reported complete, the coordinator still needs the independent mathematical decisions, the forthcoming audit artifact and its exact bindings, and final commit-specific substitutions/readback. Those are existing workflow steps, not additional permission requests created by this review.

## Reproducible scope evidence

The evidence below is local documentation verification only:

| Evidence | SHA-256 |
|---|---|
| `q_v4_scope_check.py` | `8652d3c66dd791225a7ad8431bf92b9a74fa3fc8b84f6c523adbc5ebeacd6902` |
| `q_v4_scope_check_results.json` | `abd45646cb208429c5e6faa1cd93b0b2232236c4d0f5995d97b9cb865ddf6cd9` |
| `q_v4_scope_extra_evidence_v2.json` | `2da0910d1ccc6c189f526bbe8675b072fd6c015eba714c1fea19c908dca0a9b8` |

The extra-evidence file transparently notes a corrected diagnostic selector: its initial version counted the table's `Move` header as a row; the corrected selector counts only the eighteen named operation rows. This was a review-script parsing issue, not a document defect or a mathematical test.

No supplied publication artifact or repository file was modified by this reviewer.
