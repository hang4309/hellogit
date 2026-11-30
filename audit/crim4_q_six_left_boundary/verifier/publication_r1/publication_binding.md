# Fresh Verifier: publication-only binding

## Disposition

The pinned publication candidates preserve the accepted limited mathematical
scope. Their proof promotions contain status, provenance and navigation edits;
the Q summary, current proof-plan section and HANDOFF prefix accurately retain
the open parent, witness and conditional obligations. No new P0, P1 or P2
finding was identified in this publication-only review.

This binding is separate from the frozen mathematical report, SHA-256
`d46dbb2f30a0498985421987fea3962a57e04cf23ad9b58be3c68527becd0608`.
The mathematical checker was **not rerun**. No author checker/observations or
sibling raw evidence was read. Claims concerning the other role's execution
and external PR/mail/issue observations remain coordinator statements; this
Verifier independently binds its own evidence and the mathematical scope.

## Frozen candidate inputs

The input manifest was hashed before reading:

`publication_input_hashes.json`:
`a31a5807a866dedfee81347875603b57d1447ea00596ab332b3a20d14a570bc0`.

| Candidate | SHA-256 |
|---|---|
| Q summary | `5e418237d37a1f1d899cff9fe8df60951827fa96d5fac6da18dcab459793638f` |
| Positive-nimber proof plan | `3ce2a309085c63303ab32e5df1b833b45a2cbf478fb454a0c4ebcbe9cb3bfef4` |
| HANDOFF template | `f6771752a2c78ad11f621d56ca54be671886daaac1202b8c59a0e5b85d5c7a6f` |
| Proof binding manifest | `0ccd1dcfffd9fb32fe34adac6fa17a4e9fa6a6907a036adb5285b71149596e06` |
| Proof status/link diff | `ca9c269142f6dba7bbdc24f7f0930ce91f758029f83fade9274800739c3e9ea7` |
| Final audit front page | `c1c8e27e063f86f11734ddb176a8be15f2e227f036b34978d1a3e90ec7395cf9` |

The final audit-front version is the one linking to the unchanged basename
`verifier/INDEPENDENT_VERIFICATION_REPORT.md`. The earlier proposed front
hash was superseded before this Verifier read it.

All five archived originals match the mathematical report's frozen hashes.
Their published counterparts have these hashes:

| Published note | SHA-256 |
|---|---|
| Boundary ledger | `d5c28dd3c6d39ba680cad74fd7e11a1e3b47633c606b2cd237e2292a7d615e2b` |
| Central reduction | `92746a4f12545bc73e780761a5f2df007bc5e02aee47566c5e37f8c633b062ea` |
| Short endpoint | `73b8e3158a5dfcacd59f4ade77dc8bb23c1bde4949eb394d04b05107eab13f74` |
| D3 reduction | `cd355e94004ed266009b36e93ba4303263acb713ec879dc8c8ebbb84a7967251` |
| B6 supplement | `adbb79d1a85e9b8f75732b2770ff14184aadc0f066a7ad3a4b6121c57d387d55` |

## Byte and scope findings

The independently regenerated promotion diff is exactly 15,600 bytes and
byte-identical to the supplied status/link diff. Every displayed or inline
mathematical span remains identical in each proof. Manual review of the full
diff confirms that the surrounding changes promote reviewed status, replace
obsolete author-only provenance, and add current navigation; they change no
move list, parameter domain, mathematical conclusion or unresolved premise.

In Q, Sections 1 through 17 are byte-identical to fixed HEAD
`223f5a5a4ff4dbba708f4b3ad8f09a4ca261e899`. Section 18 differs only by its
completed-checkpoint status sentence, and the former research-hygiene section
is only renumbered from 19 to 20. The plan content before its current-checkpoint
section is unchanged. The new summaries preserve all of the following:

- The endpoint H=2 and its conjugate are proved; only d=1 is new.
- The terminal-target lower bounds reject a reply strategy and do not close
  any of D4,D5,D6,D7,M12,M23,M34's parent no-two obligations.
- An actual SG-1 child of X5(6,0) remains missing.
- Central X4=1 retains five no-one conditions; direct Y5=1 retains its six
  conditions, with the B6 condition equivalent to V=1.
- V!=1 instead forces B6=1 and Y5>=3, eliminating that one candidate.
  Neither V nor B6 is assigned an unconditional value.
- The old positive-even u=4 strip remains proved; general Q, exact Q=3 and
  the staircase conclusion remain open.

The audit's distinction between the old and current Q source blobs is also
accurate: their mathematical Sections 2, 4, 7.2 and 7.3 were bound in the
mathematical pass, and Section 17 differs only by the historical-status
sentence. This does not imply equality of the whole-file Q hashes.

The candidate archive's six fresh-Verifier mathematical files were each
independently rehashed and match the frozen originals, including the report,
checker, observations, actual execution log, source manifest and SHA256SUMS.
They were not executed again. No sibling archive file was opened.

## HANDOFF control

The protected suffix is exactly **17,004 bytes**, identical to the fixed-HEAD
suffix, with SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.

The template contains exactly two `__SIX_MATH_SHA__` placeholders and one
`__SIX_MATH_SHORT__` placeholder. This approval permits only replacing those
with the actual mathematical commit's full SHA and its seven-character
prefix. The concrete replacement had not yet been performed during this
run. The checker supports a later byte-only check via `--math-commit` and
`--handoff-file`; that checks the actual Git commit and exact replacement
bytes without rerunning mathematical verification.

## Actual execution evidence

`verify_publication_binding.py` executed from `/tmp` with explicit `--repo`,
`--candidate-root` and `--output-dir` arguments and exit status **0**. Its
output has 40 successful binding checks plus one explicitly pending concrete
HANDOFF substitution record. These are binding assertions, not new
mathematical results. The exact command and output are in
`publication_execution.txt`.

| Verification artifact | SHA-256 |
|---|---|
| `verify_publication_binding.py` | `353452a91a583c4d1762e896407448121536db33ab91276aa30ae8fffc33111c` |
| `publication_binding.json` | `8a063be373fe7203046d7e222b53e5f93d5463fa3a56e90b1c546790b4465d70` |
| `publication_execution.txt` | `cb13bac654b23ef8832a09edf4af5d7c2721aef280fecdbfc93f261d1a799b9d` |
| `publication_regenerated.diff` | `ca9c269142f6dba7bbdc24f7f0930ce91f758029f83fade9274800739c3e9ea7` |
| `publication_summary_changes.diff` | `e9a9ac8bccb0da4cb6259821f2b140580a857a87db1ecc7d058d2cdd381e8339` |

This Verifier made no repository or external-account changes. The separate
publication SHA256SUMS freezes these artifacts without modifying the earlier
six mathematical evidence files.
