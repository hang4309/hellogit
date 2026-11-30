# Independent Reviewer: odd six-left publication binding

**Verdict: PASS for the exact frozen publication candidates identified below.**
This is a byte, provenance and summary-scope binding of completed mathematical
reviews. It is not another mathematical execution. No content finding remains
against these candidates. The coordinator's later archive assembly and the
permitted HANDOFF commit substitutions are described separately below.

## 1. Exact input and execution boundary

I first checked the bytes of `publication_inputs.json`, before decoding its
contents. Its full SHA-256 is

`82c6cee6b3b20c1cb2e9e1aea36ea06793c78fc6d7d76a7a5cd2f27d083b0a25`.

The candidate root is `/workspace/scratch/261f044369bd/odd6_candidates`.
The fixed old-source commit is
`f03275461ca53370cce7fc7686566c8dbeb6a59d` in
`/workspace/scratch/261f044369bd/open-math-research`.
All **110 listed files, totaling 1,344,457 bytes**, match both their expected
hashes and byte counts. The same inputs were checked unchanged at the end of
the static execution.

The newly written `publication_check.py` ran once, with observed exit code 0.
Its exact command and output are in `publication_execution.txt`; detailed
bindings are in `publication_result.json`, SHA-256
`96fea95dee35c83e42aea332b561b7c2cbb67b6d62c6d6337442482b8fa4fdd7`.
Its only subprocess calls are read-only `git show` calls for the four fixed
summary sources. It imports or executes no archived mathematical checker.
No proof checker, SG evaluator, recursion, game-tree search, parameter sweep,
old test/certificate or CI was executed during this publication review.

## 2. Originals, evidence packages and proof-body identity

All ten accepted author objects and the rejected K R1 object were compared
directly with their original scratch files: **11 exact byte copies**. Each
accepted object's published copy differs in precisely one location: its first
`Status` text. Eight originals have one status line; G and the parent have two.
Those lines are replaced with the common seven-line status, review-navigation
and frozen-input provenance text. All other bytes are identical. The new
status explicitly states that the review requirements retained in the old
author wording have been met for the note's scope.

**Mathematical proof-body changes in publication: 0.** In particular, the
accepted R2 repair paragraph, every mathematical table, source locator,
dependency, endpoint, historical scope statement and historical review request
in the ten author bodies are preserved. Frozen hashes in their text continue
to identify the archived author objects rather than the edited publication
copies; the new status explains that distinction.

| Object | Frozen author SHA-256 | Publication SHA-256 |
|---|---|---|
| B | `754350906ad96d9d38f176ac2b0eaaabe920c1acf3d8937c4abfee8508ef43f8` | `98a3c8575939f8069d7ac4598a66d7e975a36c25e658864164ff520173f0e57f` |
| L | `7f23122e5a63bbf1912bac215626574de2936a380dbaa0f7e4533b6a5c53f7c4` | `220a1035590dbbceccd2982e535a727a2b5aeed763586dece1ed5cddc0e27d73` |
| Odd U | `9df81e1ade317b1b4428f3e91189b14a7f9f887243619ee793cf7937a7734f83` | `d560d9f77b4d1a0c531d742d1ad8296e1cff56b77a4e5b2bfbd213d2ae73701f` |
| G | `d1a63c8ed7dfa4d14be64466cb91fb266de4bde6e67f6f1f55dd0ef36e02653b` | `682f2cbb7454956a2b92b4fff56297f7535d0f51586f5c87ba4fa8797e54d6de` |
| W | `b91e5478e0583b89f35130f97661ff28d184fdb1f688988eb6a7b307c96da9d2` | `3c63d9276a74f053d163947fcc8d65c0947c6c1414685396b6ac4750c5995048` |
| K R2 | `f55a00b1796099e14fa909e9a14e240146f5648e5e3d71927ee5d4166be8041f` | `b260dbeba414c2dd1d52743660bf0e341fc2a1ffbbc40b2a0a691146d8e78766` |
| Y support | `50cfd950a6e7c9491c13efa510f5c162d7b537a5a72c55ce809645190f9161a1` | `78b71ee220b1d25ed030a037b73f5781382ca632e3ece026574ea12bacbfc37c` |
| H-star | `88c68a5e0067319803df11c7e869a901278e9b2f394170ffb35cc65a9ab6d99b` | `f16ff35393e9b45719c3f173d6332124d04d2bbdf6d7962ef32b5ca13188455c` |
| Z | `dae5ba5426645fa28ece99ac21e97fd1a6094dc5d97cfd0202d505e0c4d0e9e4` | `22179389d93c8fb50088607f0aa2565ac865207e848ffc48815f5af29ba3684d` |
| Odd parent | `eedf9e9b717d1a9d04884d037ece8662b549df4827a1933c98a4951ae22a4fcb` | `07d23121378c6dac456ad181a66bd15fbc1a739d7587339c7ab33fbdaa9544b1` |

The rejected K R1 remains archived at SHA-256
`709b9a4a2b361413ee918c92fffc6199d3080127bf1721f5f3eda922557f088e`.
Its R1-to-R2 mathematical repair preceded the completed K reviews. It is
explicitly separate from the zero-mathematical-change publication diff and
is not an accepted premise of Z or the parent.

All ten role-package checksum lists and all their listed member hashes match.
My five original packages (`b`, `continuation`, `k`, `y_h`, `z_parent`) were
also compared directly to the archived copies: **33 files including the five
checksum lists, all byte-identical**. No frozen package was edited.

After mathematical reviews were sealed, I read the fresh Verifier's archived
reports and execution metadata only to bind the publication's provenance
statements. They support the stated separate-role conclusions, the retained
K R1 failure, and the successful R2 reviews. The Verifier's distinct final
checker accounting correction from 445 to 345 and its failure/pass sequence
are also retained. None of these records was regenerated. The audit accurately
describes model-role separation, and explicitly disclaims human peer review
or a formal proof-assistant certificate.

## 3. Independently regenerated diffs and historical preservation

Each of the following was regenerated from the actual bound bytes, with the
recorded headers and order, and matched the supplied diff byte for byte:

| Diff | SHA-256 |
|---|---|
| `proof_publication.diff` | `61389e5db4a75baf422aeaecd755391b1dbb635a1b8930d2bc4ed95df6e09857` |
| `k_r1_to_r2.diff` | `6d584223d8932106a52914a5a930fb1e9fe7a6ef6199354b932936b4e541494d` |
| `summary_publication.diff` | `bb514cea33330e968e0d09bcc5d028776420eb01283495517e5e685189f26c1d` |

The four old summary inputs were read from the fixed commit and matched their
recorded hashes before comparison. Q Sections 1–18 are unchanged; Sections
19 and 20 retain their original proof bodies with updated historical notices;
the old research-hygiene section only changes its heading number from 21 to 22.
The older boundary ledger is byte-identical from its original `Status` onward.
Its new notice correctly scopes the older open statements to that checkpoint.

| Current summary object | Publication SHA-256 |
|---|---|
| Q family, including new Section 21 | `5f07337f8de6ee9fe506807accc1f3afa61cb9390e76517aceaf81418788e9be` |
| Positive-nimber proof plan | `b64550ad0bcc7a64aeccfabc10c878e379993fd479469563a9d24bb8c67ae039` |
| Historical six-left boundary ledger | `1ba2931c39e4b56eecaa3af4dd1ab4da3e248cbd3eba7a8a07a6de1a65435ada` |
| Current audit entry | `5fe91eaf2e25939b2d9b1e1f74891d95e0c28271501b0ecd4d3eeafef8bd4138` |
| HANDOFF template | `05b9c9c9a4d4f199480728113f4acf3deebb529a6f1d6bac198cf8f567e3fb7c` |

## 4. Manual binding of the current mathematical scope

I compared Q Section 21, the proof plan, the boundary notice, the current
HANDOFF prefix and the audit against the already accepted final parent and
support reports. This compares statements and evidence scope; it does not
re-prove their mathematics.

The summaries correctly state the unbounded boundary result

\[
G(X_d(6,0))=G(1,1,1,1,1,1,d)=2\qquad(d\ge3\text{ odd}).
\]

The six former exclusions are all accounted for: D4 reaches B; D5 and M23
reach W; D6 and M12 reach G; M34 reaches Z. The other eight parent rows and
the accepted even-row one-witness are retained in the full fourteen-child
assembly. Its least endpoint is d=3, not just the earlier selected d=5.

The B summary preserves eleven operations, ten distinct children, the sole
duplicate M23=M34, and all four proposed SG-2 replies in their proper domains.
It treats the exact even-Lambda value as the newly proved short lemma, rather
than upgrading the older exclusion of value 1 without proof. The Z summary
uses Y as its actual value-1 witness, odd parameter descent by two, the old Z1
base, and corrected K R2. It assumes no exact even-Z value. The real K R1
false P assertion and its valid repair remain visible, with no conversion of
DFA rejection into an exact positive SG value.

The two new Q consequences are precisely `G(Q(7,0)) != 2` and
`G(Q(6,1)) != 2`, supplied by their actual adjacent merges to X5(6,0).
Neither is presented as an exact value 3. General Q exclusion, exact Q=3,
the remaining even-even X5 domain and the staircase conclusion remain open.
There is no axis interchange or expansion of the accepted u=4 strip.

The next task is exactly the full no-two condition for X5(6,2). The summaries
reuse its proved zero witness X5(6,1) and its proved one witness
(1^6,5,1,0), with Old Corollary 3.1 at u=6 and positive even right length 2.
They assign no exact value to X5(6,2), do not redo those witnesses, and do not
make the obsolete direct-D3 route a prerequisite.

## 5. HANDOFF and external-state boundary

The HANDOFF template contains exactly **two `__ODD6_SHA__` tokens and one
`__ODD6_SHORT__` token**. Once the mathematical commit exists, the only
authorized template change under this binding is replacing those tokens
with that actual full commit identifier and its corresponding short form.
The current template does not purport to bind an already existing final
mathematical commit.

The suffix beginning `## 以下完整保留原有总交接（历史快照）` is byte-identical
to the same suffix at the fixed commit: **17,004 bytes**, SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.
This suffix remains unchanged after the permitted substitutions.

The sanitized external-state record has SHA-256
`3acccb90a498c25578055492a3050f3e7cc8e47f179a56666045565cf8ab4fb4`.
The current audit and HANDOFF agree with it: PR #5 was Open, Draft and
unmerged at the stated prepublication fixed head; issue #11 had the new
05:27:46Z comment, issue #15 was unchanged, and the refreshed personal-mail
query returned the old run notification and the matching public-comment
notification. The new comment is recorded as Miller Lean statement-comparison
evidence advice, with no Q proof defect attributed to it and no CI change or
execution. Work mail was not accessed. These are explicitly the coordinator's
external observations, not independent external access by this Reviewer.
The record contains no personal account identifier, private mail body or
mail-tracking URL.

## 6. Final archive handoff

The candidate audit intentionally links the two publication-binding reports
and the final `archive_manifest.json` that the coordinator will append. This
report accepts the 110 objects in the identified input manifest; it does not
claim to have inspected future unlisted files or the future Git commit.
Appending the exact two reports and an archive checksum manifest, plus the
specified later HANDOFF substitutions, is the remaining archive assembly.
No mathematical rerun or further content change is required by this review.

This report and the new `publication_*` record files are separate from all
frozen mathematical packages. I changed no candidate file, repository file,
branch, PR, main ref, external message or CI configuration.
