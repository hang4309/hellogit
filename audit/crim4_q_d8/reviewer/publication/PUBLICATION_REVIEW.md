# Independent publication binding review: Q D8

## Verdict

**ACCEPT the frozen publication core.** The sealed mathematical
judgment was used as an input and was not rerun. No current P0/P1
publication defect was found.

The core manifest was hash-verified before reading:

- Path: `audit/crim4_q_d8/publication_core_manifest.json`.
- SHA-256: `2b6aa64444effaa048628e8a4088402258647e22313b969a3e65f89f497fbbc0`.
- Fixed input: `b0d32b10887aee19d98c3dde1443591f208e63d5`.
- Bound content: 68 files, 1,003,504 bytes.

All 68 path/length/hash bindings match the publication candidate.
The final successful publication-only execution has exit code 0
and empty stderr. Its raw observations and exact command are
preserved. Two earlier failed publication diagnostics, all three
checker versions, and the reasons for the revisions are also
preserved below; no manuscript was edited to satisfy a checker.

## Frozen proofs and allowed publication differences

Both exact frozen manuscripts remain archived. The published main
proof differs only by its reviewed-status/navigation paragraph and
the removal of the two previously reported appendix table gaps.
The endpoint proof differs only by its reviewed-status/navigation
paragraph. The checker reconstructed the expected complete output
bytes using exactly these edits and matched both published files.
It also regenerated and matched the archived unified diff exactly.

All mathematical text, complete tables, replies, domains, appendix
profile values and source statements are otherwise unchanged from
the independently accepted frozen objects. The main frozen P2
formatting finding is therefore resolved in the publication copy,
with no hidden mathematical correction.

## Evidence retention and source binding

The archived independent acceptance reports match all hashes in
`accepted_reports.json`. The complete 22-artifact Reviewer seal
and the complete fresh-Verifier seal are satisfied within the
publication archive, including frozen copies, programs, raw
execution outputs and row-level observations. No mathematical
program in either package was imported or executed during this
publication check.

Author evidence remains provenance only. Every author manifest
digest resolves to an archived object. Where an original author
manifest uses a manuscript basename, its identity resolves to the
central `audit/crim4_q_d8/frozen/` copy; the other basenames resolve
in the corresponding author directory. This resolution preserves
the original manifests without implying that authors independently
accepted their own work.

The accepted source versions remain fixed at b0d32b. Current
navigation changes in older notes do not alter which accepted git
objects supplied the mathematical inputs. The candidate was on
`crim4-staircase-sg-20261129` with local HEAD at b0d32b during this
review. No branch mutation was performed by this reviewer.

## Root handoff and retained historical mathematics

The actual root HANDOFF is included in the same frozen core as the
new proof and audit files. Its historical tail is identical to the
b0d32b bytes:

- Length: 17,004 bytes.
- SHA-256: `a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.

The original eighteen-child note and Central R2 retain their
complete old bodies from the existing Status marker onward; only
current navigation is updated. Q Sections 1--24 are byte-identical
to the fixed input. The research-hygiene body is unchanged under
its new Section 26 heading. The proof-plan text before its current
checkpoint is unchanged. These assertions are byte comparisons,
not new reviews or executions of the old proofs.

## Current scope and navigation

The new root handoff, Q Section 25, proof-plan checkpoint and audit
record consistently state the combined conclusion
`G(1^6,d,0,1)=1` for all odd d>=3. They distinguish the odd d>=5
protected-even reply from the independent d=3 support, and they
retain the old general protected-suffix theorem's even c>=4 domain.

The original-parent ledger is consistent in every current summary:

| Domain | Closed exclusions | Open exclusions |
|---|---:|---:|
| Odd d>=5 | 11 | 7 |
| d=3 | 10 | 8 |

The seven common open rows are D3, D4, D5, D6, M23, M34 and M45.
Original-parent D7 is additionally open at d=3. Its tuple
`(1^6,2,1,1)` is explicitly distinguished from the new fixed
double-zero reply `(1^6,2,0,0)`. No current summary promotes the
result to the original parent equality, general Q or staircase.

All current relative Markdown links checked in the new proofs,
audit, current handoff, Q entry, current proof plan and updated
historical-note navigation resolve. The current Q Section 25
anchors match their target heading. Historical snapshots are
classified separately, so preservation of old text is not confused
with current proof dependency navigation.

## Diagnostic history and additional historical P2

### Publication run 01

The first publication diagnostic returned exit code 1 after the
core bytes, proof diff, seals, retained bodies and historical tail
had passed. Its scope matcher required the literal string `c>=4`.
The audit correctly states the same actual bound as `c=d-1>=4`.
This was a diagnostic spelling mismatch, not a document defect.

The exact v1 program and run output remain in
`check_publication_v1.py` and `RUN_01.*`. The only v1-to-v2 edit
allowed that already displayed bound spelling in the summary
check. Core bytes remained unchanged.

### Publication run 02

The second diagnostic returned exit code 1 after all current
relative-link checks passed. It assumed the unchanged historical
HANDOFF tail had only one missing relative target. Reading the
whole retained tail exposed two:

- `research/CRIM4_AUTOMATON_FAMILY_REDUCTION.md`.
- `research/CRIM4_PROVED_SUBFAMILIES.md`.

The second is an additional nonblocking inherited historical
navigation P2. Both paths were verified absent already at b0d32b;
neither is a current proof dependency. The tail is byte-identical
to b0d32b and no current file deletion caused this condition.

The v2 program and raw failure remain in `check_publication_v2.py`
and `RUN_02.*`. The v3 diagnostic replaces the erroneous singleton
assumption with an exact comparison of historical missing targets
against their actual b0d32b baseline. It does not ignore a new
missing target or alter any handoff/proof bytes.

### Publication run 03

The final diagnostic passed with exit code 0 and empty stderr.
It verifies the complete unchanged frozen core, allowed diffs,
sealed evidence, retained bodies, domain-sensitive summaries,
current links and no new historical-link regression. The exact
program is `check_publication.py`, SHA-256
`4d4ba83b0f7809852a46a8740a7482b22263373f56d8b583221a05b87a0f1f53`.

The successful output and its detailed `observations.json` are
publication evidence only. There was no mathematical rerun at
any diagnostic revision.

## Boundary of this acceptance

This review accepts the exact frozen 68-file core. The publication
reports and final binding manifest are intentionally appended
outside that frozen core and must retain the core's hash identity.
It does not itself push a commit, query GitHub or Gmail, or certify
a future remote ref. External facts remain the parent's separately
recorded provenance; the parent is responsible for final remote
readback, the same research branch, Draft PR #5 and no main change.
