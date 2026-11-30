# Independent Reviewer — publication byte/diff binding

## Verdict and exact input

**PASS for the publication candidates bound below.** The two published proof
copies preserve their respective reviewed mathematical arguments. The new
summaries, current plan and HANDOFF template accurately retain the remaining
six parent no-two obligations. This check does not execute or reopen the
mathematical checker.

The publication input was hashed before its contents were read:

- Path: `audit/crim4_q_six_left_even_row/publication_inputs.json`
- SHA-256: `139729b69c37e2807f790ddba791dfe006c13b4cc216fd948f8211a1d7608df5`
- Fixed old-source commit: `9061df7a0679e423c644145caa33c061f113dff5`
- Candidate root: `/workspace/scratch/261f044369bd/even6_candidates`

All 29 listed files match their declared byte lengths and SHA-256 values.
The sibling Verifier files were hashed only; their mathematical contents,
checker and results were not read. The two archived original drafts have
exactly the hashes used by this role's completed mathematical review.

## Proof-copy binding

| Object | Frozen original SHA-256 | Published SHA-256 |
|---|---|---|
| Base | `37ebf4e32869455f82d638b4f23b77bcfad1f6b6da03e464f503fce7e89b6725` | `ca28a7450f505eb3c8a013ab9dde8aee1384f908b1cfe5c778a541712fed6a26` |
| Even row | `0f549e2229910f22a00287298286cddcde1d0e46dd41ff108fd0f2aa2f6505ba` | `6308267004d537603b81069b3118a760d622118e11293bfaf4f9217935ca401e` |

I regenerated the complete unified diff directly from those actual byte
objects. It is byte-identical to `proof_publication.diff`, SHA-256
`0f98b46bffc2feb71b86ebf5e1b902d55a62a437fae3b96733b7a53a4f1e2ad0`.
The proof-binding metadata has SHA-256
`ee2c9a251cf86146d2dd9613a5226119803304dc362943c991f9684ca8c319ab`.

Every diff hunk was read. Changes are confined to review status,
source-locator precision, audit navigation, and the explanation that the
Base hash denotes the archived original. **Mathematical argument changes
relative to the frozen proofs: 0.** No displayed move, parameter domain,
SG value, child classification, recurrence, base case or dependency has
been changed.

The two requested locator corrections are present and accurate:

1. Both main-note references to “Old Theorem 3.3” now identify
   “Old Section 3.3, Theorem 3”.
2. The Base input table retains Composition §§1–2 for the move rules
   and separately locates conjugation in Old §3.2 and Endpoint §1.

These are exactly the nonblocking citation matters recorded in the
mathematical review, not new proof amendments.

## Summaries and scope

The summary diff was regenerated against the six exact old source blobs
at the fixed commit. Each old and new hash agrees with
`summary_bindings.json`. The regenerated diff is byte-identical to
`summary_publication.diff`, SHA-256
`47f72cb19d126c3e630a005467fb5dba6286d1ca6a4bc4b1bd798d4375ce050e`.

Key publication hashes are:

| Publication | SHA-256 |
|---|---|
| Q summary, with new Section 20 | `262aca0b10dd9f98d0c13ede41ebd13c4a9ae2ba1e50c91d48007b6afb754fbb` |
| Current positive-nimber plan | `b53a04d994fc08581a1394125296c1d99093fc5894bf76fd914e4dc0466a4211` |
| Audit entry | `a6fb1def6835d5a1874e91e9a59d53a7ccae774688a3b0479515fe18293b6e87` |
| External-state record | `3d60297b86f10c0b6c82bb26165683aa28b021295aed4275f1cda7f247397701` |

The four historical conditional notes—Boundary, Central Obstruction,
Direct-D3 and B6—each contain exactly one new insertion immediately
after the title. Their remaining old bytes are unchanged. The notices
correctly distinguish the now-proved central witness from the still-open
parent exclusions and from the other five direct-D3 conditions.

Q Section 20, the plan, the audit entry and HANDOFF all correctly state:

- `G(X_c(6,0))=1` for every even `c>=2`, with the separate c=2 K reply.
- At c=4 this gives the actual one-witness for X5(6,0), and D7 itself
  also avoids 2.
- The remaining parent no-two set is exactly
  **D4,D5,D6,M12,M23,M34**.
- Their explicit positions are `(1,1,1,0,1,1,5)`,
  `(1,1,1,1,0,1,5)`, `(1,1,1,1,1,0,5)`, `(2,1,1,1,1,5)`,
  `(1,2,1,1,1,5)` and `(1,1,2,1,1,5)`.
- No one of these six exclusions is supplied by the new one-witness;
  the next task begins with D4, while X5(6,0)=2 remains unproved.
- For odd d>=3 the consequence is only the lower bound
  `G(X_d(6,0))>=2`.
- V6=1 and the fixed B6 conditional theorem give B6>=3, settling only
  that older route's U6 condition. The other five conditions remain open.
- General Q exclusion, exact Q=3 and the staircase conclusion remain open.

The audit entry explicitly describes model role separation, not human
peer review or formal proof-assistant certification. It distinguishes
this role's global E²=E⁴ transformation check from the other role's
stated orbit method. Its external-service paragraph expressly attributes
PR/issue/personal-mail checks to the coordinator. I checked that scope
attribution and consistency with the supplied record; I did not perform
an independent external-service check during this publication task.

## HANDOFF template and retained history

The bound template is
`audit/crim4_q_six_left_even_row/HANDOFF.template.md`, SHA-256
`bfcdae8fa0f4e016b579a4dc95b01a8450e4ecd2da4a3beab05cef56295ab3a2`.

The only authorized later substitutions are exactly:

- Two occurrences of `__EVEN6_SHA__`, replaced with the actual full
  mathematical-commit identifier.
- One occurrence of `__EVEN6_SHORT__`, replaced with its actual short
  identifier.

The historical block starts at
`## 以下完整保留原有总交接（历史快照）`. It is exactly **17,004 bytes**,
SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`,
and is byte-identical to the corresponding block of HANDOFF at the
fixed source commit. No substitution token occurs inside that block.

This is a binding of the exact template and allowed substitution rule.
It is not an advance validation of a future commit identifier. Any
other edit to the eventual root HANDOFF would fall outside this binding.

## Mathematical evidence remains frozen

The original own mathematical bundle is unchanged, including the
previously requested Human-to-Manual wording correction. Its existing
`SHA256SUMS.txt` still has SHA-256
`0561240b6ab150dc88cf51265a407e5cc7248de0deaa9f5d50b795d04bca4121`.
Every file listed there was rehashed and matched against its archived
candidate copy. This is a byte check, not execution of those files.

**Mathematical checker runs during publication binding: 0.** No SG
calculation, game-tree search, parameter sweep, old program, certificate
or CI job was run. `REVIEW.md`, `check_even6.py`, `observations.json`,
`source_manifest.json`, `execution.txt` and their mathematical hash list
were not edited during this publication check.

The compact machine record for this check is `publication_record.json`,
SHA-256
`265ba78a5d092a7cc494267b2ea0b7a75cc214b2d49b885ee47c34026d196a2f`.
It records regenerated-diff equality, source bindings, historical-block
identity, placeholder counts and the unchanged own mathematical bundle.

## Archive completion boundary

The audit entry reserves links for this binding, the fresh Verifier's
separate publication binding, and `archive_manifest.json`. These are
intentional final archive additions. Before submission the coordinator
must copy the exact completed binding files and generate the archive
manifest; those additions do not authorize changing any bound candidate
proof, summary, audit-entry or HANDOFF-template bytes.
