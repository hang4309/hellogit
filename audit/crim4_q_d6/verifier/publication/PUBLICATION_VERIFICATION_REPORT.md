# Independent D6 publication verification

## Verdict and fixed scope

**ACCEPTED for the final frozen publication core**, SHA-256
`82125ec17cc6a268c732569aa83eea06ddd54b42511c7386057fea3252323c44`.
All 136 bound files match their declared sizes and hashes. There are
no blocking publication findings and no unapproved mathematical edits.

This judgment covers publication bytes, preserved evidence and
documentary scope only. It does not rerun or amend mathematics, verify
a new commit or remote push, or refresh external service facts. The
separate `publication_acceptance.json` is intentionally deferred until
the publication reports are sealed; it is outside the frozen core and
is the expected final binding to these reports.

## Frozen proofs and exact allowed changes

The archived frozen manuscripts are byte-identical to the texts used
for this verifier's already sealed mathematical judgment. Their
publication copies are bound as follows:

| Manuscript | Frozen SHA-256 | Publication SHA-256 |
|---|---|---|
| Main | `3a7f326d3cedd8170b53ccaa446e6c7d57d04e6d6d439e574d577e3e9f2db3a4` | `1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973` |
| Auxiliary | `45b163fbb4c7951a0822659eb09737f31e5b6044fcd5147b267747a67b3e21de` | `0b17e2660d89c2273a60a7b4dcda1410dc9707442ef96568c3658e851c992583` |

I checked the publication files by applying only six expressly listed
literal substitutions to the independently retained frozen bytes:
five in the main manuscript and one in the auxiliary. The substitutions
change status/navigation and clarify the main manuscript's local
common-child label. All remaining bytes match exactly. In particular,
every tuple, domain, option table, prescribed reply, formula and DFA
profile is unchanged.

The main provenance clarification removes an unsupported historical
candidate attribution. It retains the exact displayed tuple and its
existing reply/exclusion. It does not introduce a new mathematical
claim or reopen the sealed mathematical judgment.

The independently regenerated combined proof diff agrees with
`proof_publication.diff`, and `proof_bindings.json` agrees with the
core manifest's two bindings.

## Evidence preservation and revision record

This verifier's 34 files listed in its mathematical seal, the seal
itself and its hash inventory remain unchanged locally and match
their repository archive. The auxiliary seal remains unchanged.
The Reviewer's 41 manifest entries and its manifest/seal match both
the archived bytes and the original review directory. All 12 report
bindings in `accepted_reports.json` match the actual archived files.
No author, reviewer or verifier mathematical program was run.

The preserved verifier mathematical seal is
`89df589d7783180fa982c253a3930e31cf59a24e033c7f92f53f6a57cd77614f`.
Its auxiliary seal is
`39fdfe955cfe5641b63d06dfee4b5dc367b6fe294aa4b0ecf2b89205d91c964a`.
The preserved Reviewer mathematical seal is
`4d89f78d0adc474a9cd8005f1f43828c95b1dcf9641b1d14665e60d6d7561447`.

The initial 134-file core, hash
`591127147cf9ac3640266c68068225d920b5d5bedc4b4bc7a42bca0bfa4217d0`,
was hash-checked and retained before publication sealing was paused.
The final revision changes only the audit's exposure paragraph among
those 134 files. It also adds the exact initial core and an explicit
paragraph diff, producing the final 136-file core. The independently
regenerated paragraph diff matches the archived revision diff.

That paragraph now distinguishes the Reviewer's exposure to the
auxiliary manuscript's embedded author assertions, its narrower main
read, and the Verifier's exposure to assertions embedded in both
frozen proofs. It retains the statement that these assertions were
not verification evidence. The change concerns audit provenance;
the proofs, root HANDOFF and mathematical seals did not change.

The initial hash-intake results and snapshots remain in this directory.
No full publication-checker run or publication verdict had occurred
before that revision. The only full publication-checker execution is
the retained successful `PUB_01` run below.

## Current documentation, historical bytes and navigation

Q section 26, the proof-plan checkpoint, original-parent current
header, root HANDOFF and audit summary consistently state the new
result as original D6 only, for every odd d >= 3. They retain the
parent equality, general Q exclusion, exact Q=3 and staircase
conclusions as unproved.

For odd d >= 5, the documentary closure list is exactly 12 rows:
D1, D2, D6, D7, D8, D9, M12, M56, M67, M78, M89 and final deletion.
The six remaining rows are D3, D4, D5, M23, M34 and M45.
At d = 3, original D7 remains open, giving 11 closed and 7 open.
The summaries distinguish its tuple (1^6,2,1,1) from the supports
used inside the already established D6 and D8 arguments.

The text accurately preserves the domain distinction: the new
three even supports cover c >= 2 by their own proof, whereas the
old five-left even interface is used at c = d+1 >= 4. No common
D5/D6 child is assigned an exact positive value in the summaries.

The original-parent document changes only its current navigation
header; the original mathematical body is byte-identical. Q's
earlier section bodies are unchanged. The new section 26 is added
and Research Hygiene is renumbered to 27 with its body unchanged.
The proof plan's earlier sections are unchanged.

The current root HANDOFF hash remains
`d4e621d2ce99ae962f5827e560b74c97a27d4f3fbff10684f03849461c57706d`.
Its historical tail is exactly 17,004 bytes, byte-identical to the
accepted baseline, with SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.
Existing historical navigation exceptions are outside the updated
navigation contract and were not edited.

I checked 46 local Markdown link occurrences in the current/new
documentation and both publication proofs. Forty-five targets
exist, including every checked heading fragment. The sole absent
target is the explicitly deferred final acceptance JSON described
above. No unexpected current navigation target is missing.
A separate delegated publication-only reading also checked the
documentation scope and current link set; it performed no
mathematical execution and made no file edits.

## Actual publication-only execution

The independent `verify_publication.py` was frozen and actually
executed as `runs/PUB_01/verify_publication.py`. It exited 0 with
empty stderr. Its SHA-256 is
`26de1a357a429de28820fb4c372a4d957ef5e4dcd33d6e9022366aa28941b60e`.
The actual stdout hash is
`9f6df09012369f9949c85fffe6b870c1605f4fcf4ce399c40c7747b8a6dabb39`.

The frozen executed script, command/timestamp receipt, raw stdout,
stderr and exit code are retained in `runs/PUB_01`. There were no
failed full publication-checker runs or checker revisions. Detailed
observations are in `publication_observations.json`; independent
proof and documentation diffs are in `independent_diffs`.

All new artifacts are confined to this `publication` directory.
No repository file or prior sealed file was modified. No external
service was accessed, and zero mathematical programs were executed.
The mathematical judgment remains exactly as previously sealed.
The final core and this report are ready for the coordinator's
deferred acceptance binding; optional checks stop here.
