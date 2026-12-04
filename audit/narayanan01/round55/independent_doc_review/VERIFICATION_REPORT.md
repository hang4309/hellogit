# Independent issue 28 document verification

## Verdict and role

**PASS for the explicitly scoped repair and its published regression claims.**
No P0 or P1 finding was observed within that scope. The known detector limits
below remain P2 restrictions; this verdict does not certify that all repository
prose is clean or that all of issue 28's possible generic detection wishes have
become a complete natural-language classifier.

This verifier started in a fresh task context, read the
`adversarial-spec-verification` skill, and did not draft or implement the repair.
It did not edit the repair directory, the three checked documents, any frozen
historical file, production Lean, a git ref, or a remote issue. No commit or push
was performed. All probe mutations were made to in-memory bytes or disposable
copies outside the source tree.

## Integrity and exact patch

The received manifest SHA256 is
`e8057c21886a63bf8d9f0701cd20c8bff6f93754108ef19c59356a2c57feeff2`.
It matches the independently computed value. All **34** listed artifact hashes
verified before reading the repair sources and again after the tests.

The first manifest command used the artifact directory as its working directory,
but the manifest stores repository-relative paths. Its file-not-found output is
retained in `seal.stdout.txt`, `seal.stderr.txt`, and `seal_receipt.json`. The
correct repository-root command is retained in `seal_attempt02_receipt.json` and
its corresponding output files. This invocation mistake did not change any
artifact and is not represented as a successful verification attempt.

The independent harness transcribed the issue body's complete location list
without importing the repair builder's list, fetched the three baseline blobs
using `git show 805145cf9ff3cce775c50da097c60a4ea063ccda:PATH`, and compared the
full expected byte sequences to the current files.

| Document | Exact issue locations | Additional confirmed locations | Actual byte change |
| --- | ---: | ---: | --- |
| R49 research document | 24 | 1 | Exactly 25 inserted ASCII spaces |
| R50 research document | 26 | 2 | Exactly 28 inserted ASCII spaces |
| Frozen R48 implementation report | 3 | 0 | No change |

All **53** issue locations exist at their stated one-based baseline lines.
Every recorded original column, token, replacement, and original full line
matches the independently retrieved blob. The three baseline copies are exact.
The complete current R49 and R50 files equal the independent reconstruction,
which inserts only the 53 specified spaces. Consequently no non-space byte is
changed by this patch. The unchanged R48 SHA256 remains
`a27350d4100e6ee9b63c1251cb37e216b23819ed4e3835d618cf664667bf3d49`.

The additional joins were also checked in their original sentence contexts:
R49 line 332 names core root 9 (`Root9`), R50 line 488 names the bound 3c/2
(`The3c/2`), and R50 line 500 names the 18-edge core (`correct18-edge`). Their
spaces preserve those referents. No mathematical argument was changed or newly
certified by these checks.

## Executed tests and observed values

`execution01/receipt.json` contains **93 independently evaluated assertions**,
including the per-location comparisons. Every assertion passed and records an
observed value. Real command arguments, working directories, return codes, raw
stdout/stderr, source snapshots, and their output hashes are retained under
`execution01/`. The top-level `run_review.stdout.txt` prints every assertion.

The repair author's **13 public tests were actually executed**. The captured
stderr lists all 13 names, `Ran 13 tests`, and `OK`; unittest writes its normal
progress to stderr, so its stdout is empty. The independently rerun exact gate
reported 53 listed baseline detections, three additional detections, zero
unresolved scoped entries, and zero stale exceptions. The selected-three-file
gate reported zero unresolved prose, zero review candidates, zero broken frozen
bindings, and exactly three valid frozen exceptions.

The verifier additionally executed **14 direct independent controls** and
**three selected-file gate controls**. These are ordinary review controls, not a
sealed blind holdout or an unknown-attack success-rate estimate.

| Independent control family | Observed behavior |
| --- | --- |
| Novel generic numeric join `backtracking271` | Visible as an unclassified candidate |
| Reviewed joins `degree14` and `weightw` | Recognized prose candidates |
| Valid identifiers, graph notation, indices, and ordinary English | No false prose verdict |
| Inline/fenced code and adjacent ordinary prose | Code candidate remains visible; actual prose join still detected |
| A file path followed by ordinary prose | Path classification does not mask the separate prose join |
| Unreviewed variable suffix `valuationq` | Not detected, demonstrating the documented stem restriction |
| Frozen original bytes | Accepted by the exact frozen binding |
| Unrelated changed frozen byte, a repaired frozen join, or a removed final byte | Each rejected by the binding |
| Selected file with novel generic numeric join | Review candidate only; zero automatic prose errors |
| Selected file with reviewed numeric join | One unresolved prose error |
| Copy of frozen report with one join repaired | All three frozen bindings marked broken |

## Scope honesty and residual limitations

**P2: variable-suffix detection is deliberately incomplete.** The detector
requires a reviewed prose stem for a single-letter suffix. The independent
`valuationq` control confirms this limit. This is consistent with the README;
the tool must not be advertised as catching every possible English word joined
to every single-letter variable.

**P2: generic candidates do not all cause a failing exit status.** A novel
word-number join is retained as an unclassified review candidate, while a
recognized prose stem is treated as an automatic selected-file error. Both
behaviors were exercised. This distinction is explicit in the published scope.

The compact inventory preserves **4,789 candidate positions across 505 file
entries**: 3,898 recognized identifiers, 308 unclassified candidates, 359 prose
candidates, 171 code-context candidates, and 53 identifier contexts. Independent
counting of the stored cluster positions reproduces these totals, and the three
selected files' stored hashes match their actual bytes. The inventory explicitly
sets `claims_no_other_defects` to false. Historical/quoted/code candidates have
not all been adjudicated, and this verification did not rescan or clear the
whole repository. See `inventory_consistency.json`.

The report correctly leaves the original historical cause of the missing spaces
unverified. Its old-checker explanation is a pattern/scope explanation, not a
proven reconstruction of how the corruption was produced. This light pass does
not independently refresh GitHub, re-certify the old issue dispositions, rerun
historical mathematics, or claim a new CI result. R55's mathematical contract
and compilation are separate work.
