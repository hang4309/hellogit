# Fresh Verifier publication binding — six-left even row

## Verdict and exact scope

**PASS for the frozen publication candidates.** This is a byte/diff and
summary-scope binding of the already verified mathematics. No mathematical
checker was rerun, no new mathematical result was asserted, and no candidate
or repository file was modified by this Verifier.

The entry was hashed before its contents or listed publication files were
read:

- Entry: `audit/crim4_q_six_left_even_row/publication_inputs.json`
- SHA-256: `139729b69c37e2807f790ddba791dfe006c13b4cc216fd948f8211a1d7608df5`
- Candidate root: `/workspace/scratch/261f044369bd/even6_candidates`
- Fixed comparison commit: `9061df7a0679e423c644145caa33c061f113dff5`

All **29** listed candidate files matched both their declared byte lengths
and SHA-256 hashes before content assessment. My six copied mathematical
evidence files are byte-identical to my original frozen scratch evidence.
The sibling Reviewer's mathematical records were hashed only; their report,
checker, observations and execution output were not decoded or consulted.

The byte-binding program `bind_publication.py` actually ran with exit code 0.
`publication_execution.txt` preserves its explicit-path command and output;
`publication_binding.json` records the exact file hashes and checks. This
program imports or executes no mathematical checker.

## Frozen proofs to publication copies

| Object | Original frozen SHA-256 | Publication SHA-256 |
|---|---|---|
| Base | `37ebf4e32869455f82d638b4f23b77bcfad1f6b6da03e464f503fce7e89b6725` | `ca28a7450f505eb3c8a013ab9dde8aee1384f908b1cfe5c778a541712fed6a26` |
| Main row | `0f549e2229910f22a00287298286cddcde1d0e46dd41ff108fd0f2aa2f6505ba` | `6308267004d537603b81069b3118a760d622118e11293bfaf4f9217935ca401e` |

The preserved originals retain the same hashes as the independently verified
mathematical inputs. I regenerated the unified diff directly from those
originals and the publication copies, using the paths in `proof_bindings.json`.
The result is **byte-identical** to `proof_publication.diff`: 6,840 bytes,
SHA-256 `0f98b46bffc2feb71b86ebf5e1b902d55a62a437fae3b96733b7a53a4f1e2ad0`.

In addition to reading the full diff, the new byte-binding script applies
an explicit whitelist of the exact permitted text replacements to the
original drafts and obtains the publication copies byte-for-byte. The
changes are confined to status, audit navigation, original-hash provenance,
verification-status wording and these two source-locator corrections:

1. The Base separates Composition §§1–2's move rules from conjugation,
   correctly locating the latter in Old §3.2 and Endpoint §1.
2. Both main-draft occurrences of “Theorem 3.3” are corrected to
   “Section 3.3, Theorem 3”.

These resolve the two P2 locator observations in my mathematical report.
No equation, position, move table, reply, parameter domain, induction step,
dependency or mathematical consequence was changed. The original Base hash
quoted in the main proof remains the original hash, now explicitly described
as frozen provenance rather than the hash of its publication copy.

## Summary and historical-note binding

For every `summary_bindings.json` entry, I independently read the old Git
blob at the fixed commit, verified its declared old hash, verified the new
file hash, and regenerated the unified diff in the declared order. The
result is **byte-identical** to `summary_publication.diff`: 14,352 bytes,
SHA-256 `47f72cb19d126c3e630a005467fb5dba6286d1ca6a4bc4b1bd798d4375ce050e`.

The preserved-content checks are stronger than a hash of the supplied diff:

- Q Sections 1–18 are byte-identical to the fixed checkpoint, including the
  accepted u=4 strip. Section 19 differs only by its new historical notice.
  The research-hygiene text is unchanged after renumbering its heading from
  20 to 21. The new mathematics summary occupies Section 20.
- The proof plan's text preceding its current-checkpoint section is
  byte-identical. Only the current continuation summary is replaced.
- Each of the four historical notes—Boundary, Central Obstruction,
  Direct-D3 Reduction and B6 Reduction—has one notice inserted immediately
  after its unchanged title. Every original byte remains in order after
  removal of that insertion. Their earlier statements are clearly framed
  as historical/conditional checkpoints rather than overwritten proofs.

I read the new Q Section 20, current plan, four notices, audit entry and
current HANDOFF prefix. Their conclusion scope agrees with the frozen
verified proof:

| Item | Correctly retained scope |
|---|---|
| New even-row theorem | SG 1 for every even c>=2 |
| Selected parent X5(6,0) | D7=X4(6,0)=1 supplies the one-witness and closes D7's no-two obligation |
| Remaining parent work | Exactly D4,D5,D6,M12,M23,M34; none of those six exclusions is proved here |
| Parent value | At least 2; exact SG 2 remains unproved |
| General odd d>=3 consequence | Only G(X_d(6,0))>=2 |
| Earlier direct-D3 route | V6=1 and B6>=3 close U6 only; its other five conditions remain open |
| Larger conclusions | General Q exclusion, exact Q=3 and the staircase conclusion remain open |

The seven-row reply display in the summary correctly splits D7 into its
two parameter branches while calling the collection six child types. It
retains the c=2 DFA state 3 versus later state 8, and uses actual SG-1
replies to exclude 1. The main induction is not extended to c=0.

The central historical notice correctly records that its five c=4 no-one
conditions have now been closed. The D3/B6 notices only close the single
U6 condition and do not claim the other five conditions. The next requested
breakpoint D4=(1,1,1,0,1,1,5) is a remaining obligation, not a new theorem.

The audit entry distinguishes model review from human peer review and
formal proof-assistant certification. Its external PR/issue/mail statements
are expressly attributed to the coordinator and are not presented as my
independent mathematical findings. I bind those stated bytes; I did not
fetch external state during this publication pass.

## HANDOFF preservation and permitted final substitutions

The bound `HANDOFF.template.md` is 23,288 bytes, SHA-256
`bfcdae8fa0f4e016b579a4dc95b01a8450e4ecd2da4a3beab05cef56295ab3a2`.

From the marker `## 以下完整保留原有总交接（历史快照）` through EOF, its
historical block is **exactly 17,004 bytes**, SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.
It is byte-identical to the same block in `HANDOFF.md` at the fixed input
commit. The historical block contains no current-round placeholder.

Only the following later substitutions are permitted by this binding:

- Two occurrences of `__EVEN6_SHA__` replaced with the actual full
  mathematical/publication commit identifier.
- One occurrence of `__EVEN6_SHORT__` replaced with its actual short form.

The exact counts were checked across the entire template. No additional
HANDOFF alteration is covered; the historical block must remain unchanged.
The current prefix explicitly retains the six open parent no-two rows and
says that an SG-1 witness does not establish the parent's value 2.

## Final archive boundary

The frozen audit entry already contains the intended links to the two
publication bindings and `archive_manifest.json`. As specified in the
handoff for this publication pass, these final files are to be added before
submission. They are not falsely counted among the entry manifest's 29
already checked files. The archive manifest should bind the copied original
evidence and final binding files without hashing itself.

This report approves the precise frozen candidates and the described
placeholder substitutions. It does not silently approve later changes to
the bound proof, summary, audit or HANDOFF text. No P0/P1 publication-scope
defect was found. The two mathematical-report P2 locator items are resolved
by the exact publication edits above, with **no mathematical rerun**.
