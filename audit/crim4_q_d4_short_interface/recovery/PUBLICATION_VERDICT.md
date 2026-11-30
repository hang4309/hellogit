# D4 publication-only independent verification

## Judgment

**ACCEPT the previous-window package for publication within its declared scope. No blocking P0 or P1 finding was found.**

This decision applies to the exact package inventoried in `INITIAL_FILE_INVENTORY.json`, on branch `crim4-staircase-sg-20261129` with local HEAD `b7084d4cd0c3bdc12126109f3278a7b51a7d896c`. The reviewed changes remained uncommitted during this verification. This report does not claim that a commit, push, remote readback, PR update, merge, or CI execution has happened.

I held the publication Verifier role. I did not draft or alter the mathematical manuscripts, modify the source repository, run an existing mathematical program, evaluate SG values, expand a recursive game tree, scan parameter values, or run CI. The only executable checker I wrote for this pass performs file hashes, byte slices, manifest membership, fixed Git object reads, link/anchor checks, source parsing, and content-pattern inspection.

## Exact package and hash binding

The changed set has four modified tracked files and 645 untracked files: 649 files, 10,225,150 bytes. There are no symlinks. The largest file is 809,944 bytes. The exact changed-file set equals:

- the 466 files named by `audit/crim4_q_d4_reduction/publication_core_manifest.json`;
- the 181 later files enumerated by `publication_acceptance.json`;
- the core manifest itself and `publication_acceptance.json` itself.

Those two self-excluded metadata files are expected and declared; they are not unexplained omissions. The core manifest hash is `cd5debae91965ee486f6aef571bb33fc978e60192731b48f262246f7701a979b`, covering exactly 5,707,813 bytes. All listed core and supplement hashes and lengths agree with recomputed bytes. All 768 parsed entries in the checksum files agree with their archived targets, including the intermediate Reviewer seals, the final mathematical role seals, and the later publication seals. These are byte-accounting checks, not counts of mathematical tests or independent theorems.

The four frozen mathematical objects are:

| Manuscript | Frozen SHA-256 |
|---|---|
| CRIM4_Q_ORIGINAL_D4_REDUCTION.md | c0890f4f98208aaee82b2afd04bd9435401bd747928b0ea0aa153c17d5e7ed75 |
| CRIM4_Q_D4_TERMINAL_SUPPORTS.md | 77f95920555b5e28e3b6d96ff79df5062a8610664595d820c680720df5aca7df |
| CRIM4_Q_D4_GAP_S_SUPPORT.md | d07d2a06fa4c053b164677d5bb51c3ca5d9579a18d6ac504b446891f5f8b063c |
| CRIM4_Q_D4_ODD_GAP_REPLIES.md | c59dc979f2eacfa1289d9c85786c37f0844f07bf2729b9bf4cb72930f754f51b |

For every manuscript, the published file's hash, frozen file's hash, body length, and body hash agree with `publication_body_binding.json`. Every byte starting with `**Fixed accepted input:**` is identical between the published manuscript and the frozen manuscript. All four frozen copies in the fresh Verifier archive and all four Reviewer input snapshots agree with the same objects. The differences in whole-file published hashes are therefore the declared initial status/navigation paragraphs, not changes to the accepted mathematical body.

The accepted report gate's four Reviewer report hashes and the independent mathematical Verifier report hash agree with actual archived files. The latter remains `2a10bc331c5e712703bc01b83f0e202501bd8d3deebfdf389a9cc651ea8fdd54`, with mathematical seal `36968f351040c15a33526564519744046a3154b0a395b14fe3151df3ece74665`. I also compared the 20 accepted-source bindings in the Verifier record directly with the fixed Git objects at b7084d4, and compared the matching archived Reviewer source copies. They agree.

## Independent-role records and allowed inference

I read the accepted report gate, mathematical Verifier judgment and input bindings, all four Reviewer judgments at least for their binding and stated approval scope, the execution inventories, and representative preserved intake/executed source. These records do more than repeat an author's PASS:

- The preserved intake source hashes frozen bytes before decoding the manuscript.
- The Reviewer and Verifier have separate input snapshots, executed source, output, status, and sealed judgments.
- Their preserved checker sources reconstruct named one-step data and explicitly bind accepted source hashes; the mathematical reports condition approval on the stated supports and conditional equivalences.
- The mathematical Verifier explicitly excludes the author checkers/provenance and Reviewer artifacts from its mathematical input policy. Later publication access to those archives is separately identified.
- The earlier five-condition and three-condition Bgap stages remain distinct frozen artifacts; the later odd-gap judgment supplies the two-condition refinement. No earlier report is represented as having originally judged the later text.
- Failed author/tool/parser attempts are retained and separately described; the publication judgments do not silently convert them into successful mathematical evidence.

This pass independently confirms the artifact identities and the internal record bindings. Filesystem records alone cannot independently prove an earlier agent's private conversational isolation or recreate its historical runtime. I therefore do not elevate the archived fresh-context declaration into a new cryptographic identity assertion. I found no contradictory record or evidence that author PASS was substituted for the two independent role judgments. This is a limitation of historical provenance, not a detected publication defect.

## Scope, residuals, and navigation

The current HANDOFF, Q header and Section 28, proof plan, parent-ledger header, audit summary, and proof status paragraphs agree on the accepted scope:

- Ten narrow SG-1 support families are promoted with their stated domains.
- Original D4 remains open. H, A, Bgap and R are not assigned an unconditional exact value by this package.
- H's SG-1 route retains its local D1, D5 and drop no-one conditions.
- A retains Bgap and Cgap conditions.
- The latest Bgap test is the conjunction that the two named children `(1,0,0,1,0,d,1)` and `(1,0,0,1,1,d-1,1)` avoid one. The direction needed by A is correctly stated as at least one of those two children having value one.
- The alternative R=2 route retains four no-two obligations and a separate one-witness. A and the drop child are not wrongly excluded from the one-witness set merely because they have value-two replies.
- L remains restricted to even c>=4; E includes its actual c=2 boundary, and S includes the actual S0 base.
- The original parent stays at 13 closed / 5 open for odd d>=5, with D3,D4,D5,M23,M45 open; d=3 stays at 12 closed / 6 open, additionally D7.
- No parent equality, general Q exclusion, exact Q=3, or staircase conclusion is promoted. Draft/no-merge/no-main-change instructions remain explicit.

All 56 relative links and fragment anchors in the current entrypoint blocks and new published mathematical/audit files resolve. Q's current entry is Section 28. The earlier stage wording is expressly marked historical.

Byte comparisons with b7084d4 confirm preservation of old Q Sections 1-27, the hygiene body (with only the section heading number changed), the proof-plan prefix, and the original-parent proof body starting at `**Status:**`. The historical HANDOFF tail including its marker remains exactly 17,004 bytes and SHA-256 `a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.

## Public-file content and bulk

The untracked set contains manuscript/source/metadata/text records, not generated bytecode or unexplained executable binaries. Four `.bin` files are archived Git command outputs. Every path belongs to the declared package scope. All 117 new `.py` files parse as Python; none was imported or executed by this pass.

The byte-pattern scan found no private-key, GitHub token, OpenAI token, AWS access key, or Authorization bearer credential match. Its only email-address match is the public GitHub notification sender in the scoped Gmail query at `external_status.json`, not a personal mailbox address or mail body. Inspection of the relevant external-scope fields is consistent with the public audit's statement that personal profile fields and private mail contents were excluded. Pattern scanning is not a universal proof that arbitrary prose can never be sensitive; no concrete privacy leak was found.

There are 59 groups of exactly identical bytes, accounting for 2,398,908 extra bytes. The prominent duplicates are frozen input copies, executed source snapshots, and final evidence copied from their retained runs. Several large but nonidentical evidence records belong to failed or superseded publication-check attempts. These have an audit purpose and are already covered by the seals. They are not an unexplained large unrelated payload. I do not recommend deleting or deduplicating the previous-window archive during the pending publication, because doing so would invalidate accepted seals and destroy failure provenance.

## Findings and limitations

**P0: none found. P1: none found.**

The two already disclosed broken links inside the untouched historical HANDOFF tail remain a P2 documentation limitation. They are outside the current entrypoint and are not mathematical inputs. The package's size and deliberate duplicate audit bytes are an advisory maintenance issue, not a publication blocker. Historical role isolation is supported by the preserved declared input policy and separate artifacts, but cannot be independently reconstructed from file bytes alone.

No mathematical gap was discovered in this publication pass. This is not a fresh proof review and does not replace the sealed mathematical judgments or claim to have reproduced them.

## This verifier's own corrections

The first invocation of my new byte checker stopped because I guessed `scripts/` for the fixed automaton file; the actual path is `research/crim4_family_automaton_check.py`. No project program ran. The failed source and a failure record are retained.

The second invocation used a parent-ledger slice that omitted the documented `**Status:**` marker, producing a single local checker mismatch. The bytes including the marker match the advertised hash exactly. I corrected that slice boundary in my own checker, preserving the previous source and output. No package file or claimed hash was changed. The final byte-check invocation completed with no mismatch. `BYTE_CHECKS.json` records the observations; its bookkeeping count has no mathematical significance.

## Publication recommendation

Proceed with a single commit of the exact previous-window package, under the already authorized research-branch workflow, preserving Draft state, main, and the no-merge boundary. Do not describe it as remotely committed until the real push/readback completes. This new verification report is a recovery-session artifact and was deliberately written outside the repository; it is not an undeclared alteration of the sealed previous-window core.
