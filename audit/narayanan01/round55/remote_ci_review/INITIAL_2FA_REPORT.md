# Initial published-commit CI review: 2fa296ab

## Verdict

**R55's exact published-source CI evidence passes independent artifact review.**
**The initial published commit has 11 successful push workflows and one failed
R54 workflow; it is not an all-green 12-workflow revision.**

The target commit is
`2fa296ab8ae478be688e4c6cc256fca1aebe87d0`, with parent
`4fe7f12de664dc15ae1422a310712b347c5bb684` and tree
`4576b924f133e4eb070f20defb4870a937a3817e`. These values were independently
read from GitHub's commit API and cross-checked against the run metadata.
The reviewed configuration and source comparisons use `git show COMMIT:PATH`;
subsequent working-tree configuration edits cannot change this attribution.

This report preserves the initial result. Any compatibility correction and
new revision require separate CI evidence; they cannot retroactively turn
this recorded R54 failure into a success.

## Complete push-run and job inventory

The exact-head push-run API returned `total_count: 12`. Every corresponding
jobs query used `filter=all&per_page=100&page=1`, returned `total_count: 1`, and
contained that one complete job. Thus neither the run list nor any job list
was accepted from a truncated first page. Every run and job has the exact
target `head_sha`. Full raw responses are retained in `poll02/` and
`final_2fa296ab/`.

| Workflow | Run ID | Job ID | Final result |
| --- | ---: | ---: | --- |
| Narayanan research verification | 47395558587 | 145260037219 | success |
| R45 row restoration | 47395558356 | 145260036683 | success |
| R46 unequal row restoration | 47395558382 | 145260036699 | success |
| R47 matching exclusivity | 47395558431 | 145260036771 | success |
| R48 matching conflicts | 47395558477 | 145260036524 | success |
| R49 missing slot unions | 47395558743 | 145260036701 | success |
| R50 coupled row restoration | 47395558375 | 145260037336 | success |
| R51 shifted root and full column slack | 47395558519 | 145260037555 | success |
| R52 actual short and mixed budgets | 47395558318 | 145260036945 | success |
| R53 core C4 short losses | 47395558465 | 145260037291 | success |
| R54 shared core C4 columns | 47395558385 | 145260037080 | **failure** |
| R55 two actual short circles | 47395558694 | 145260037141 | **success** |

The R55 job's complete 14-step record shows success for every step, including
fresh compilation, four controls, both lint checks, public regression tests,
artifact upload, and post-job cleanup. Complete R55 and R54 logs are retained
as their original tool responses and decoded UTF-8 text in `remote_evidence/`.

## R55 artifact verification

The actual R55 ZIP was downloaded through GitHub's artifact tool, followed by
the tool-provided download reference. The download host was permitted and no
access workaround was needed. The transient signed URL itself is retained
outside the repository; the published receipt records its file ID, size,
host, artifact ID, and cryptographic digest without the temporary access query.

| Artifact fact | Observed value |
| --- | --- |
| Artifact ID | `15873666016` |
| Artifact name | `narayanan-r55-2fa296ab8ae478be688e4c6cc256fca1aebe87d0` |
| ZIP size | **163,316 bytes** |
| API digest and independently computed ZIP SHA256 | `db116078c17b841659a6bc4718d555de94032950c517b32f1770b4b4b282e55e` |
| ZIP members | **140** |
| Independent artifact-recheck assertions | **109 passed** |

The ZIP digest was checked before extraction. Extraction rejected absolute
paths, parent traversal, backslash paths, and symlink entries. The archive,
member inventory, download receipt, and extracted files are preserved.

`recheck_artifact.py` read the actual downloaded receipts and raw outputs,
recomputed every recorded source-snapshot and command-output hash, and compared
all eight compiled source files with their exact blobs at the target commit.
It did not execute downloaded Python code. It reran only the original frozen
local axiom checker against the downloaded compiler stdout and command receipt.

The resulting observations are:

- All **eight** source snapshots match the exact published commit, including
  R55 and both independent contract modules. All eight
  `source_head_attribution.matches_HEAD` entries are true.
- The receipt's before/after HEAD is exactly the target SHA and
  `git_head_stable_during_run` is true.
- The source snapshots contain exactly the required fresh **eight** compiler
  invocations, each with return code zero and matching raw stdout/stderr hashes.
  The object directory was created empty by the frozen runner; its receipt
  records exactly the eight newly generated object hashes.
- All **nine** actual dependency revisions equal the pinned manifest. The
  recorded search path excludes existing project build caches and includes
  only fresh project objects, pinned package caches, and the actual Lean core.
- All **19** entire-definition `rfl` checks, **nine** complete function-type
  wrappers, **75** actual types and transitive axiom closures, and **38**
  definition bodies are present. Independent reparsing of the raw output
  passes with no missing, duplicate, or nonstandard axiom. Permitted axioms
  remain `propext`, `Classical.choice`, and `Quot.sound` only.
- All compiled sources and frozen inputs remained unchanged during the run.
  The production source SHA256 is still
  `7efc67d22f82310f6c034a7470dd64293f5bb16a31abc6bc7e153a8c0568bbbe`.
- The four independently authored controls each actually exited zero. Their
  complete produced JSON and stdout equal the canonical results at the target
  commit; their script snapshots and result bytes also match the pinned hashes.
  The controls used SymPy 1.14.0 and report the exact target HEAD.
- The complete job log records the old notation checker with zero unresolved
  entries and zero stale exceptions; the issue gate detects all **53 + 3**
  baseline occurrences with zero unresolved/stale items; all **13** public
  regression tests print their individual `ok` outcomes and final `OK`.
  The six explicitly selected prose files have zero unresolved prose, zero
  unclassified/code review candidates, and zero broken frozen exceptions.

Full independent results are in `artifact_recheck_2fa296ab_attempt01/`,
including the independently regenerated axiom-audit JSON. These observations
establish actual artifact contents, not merely the platform's green status.

## R54 initial failure and its exact boundary

**P1 release-compatibility defect:** the R55 target-registration change altered
a configuration file that R54's frozen runner requires byte-for-byte. This
blocks an all-green claim for the initial revision. It is not an observed
failure of any Lean theorem or a justification to weaken the old seal.

The R54 ordinary `lean-action` build succeeded. Its later independent fresh
verification step failed immediately with:

`ValueError: Frozen specification, contract, checker, or inherited source has changed.`

The separately downloaded R54 failure artifact is ID `15872684012`, exactly
**3,312 bytes**, with SHA256
`59ffeaf8cc2bf56c74491c1feeb39d2cd9150370027da8d25941ff0caed41fff`, matching
GitHub's API digest. Its `frozen_input_hashes.json` identifies exactly one
mismatch:

| File | Frozen expected SHA256 | Actual SHA256 at 2fa296ab |
| --- | --- | --- |
| `lakefile.lean` | `1c0fcb9e55a75661c6e4c51c7e1a884fbece7cf0a5f58848b8b2d9aa85ffd527` | `4c7858a7bcdfe23f7e1f82a75cd1751776ea5084e68a35ab0b3069b997196f68` |

The failure receipt has `records: []` and the exact target HEAD: the R54 fresh
runner exited during its integrity gate, before any of its seven fresh compiler
invocations. Its following controls and notation steps were skipped. A cache
reservation warning elsewhere in the log is not the terminating cause.
The full failure ZIP, receipt, hash comparison, job steps, and log are preserved
under `r54_failure_artifact/`, `artifact_archive/`, and `remote_evidence/`.

## Scope

This verifier changed no production source, frozen check, old seal, git ref,
or workflow, and performed no commit, push, or workflow rerun. The later
compatibility fix is a separate reviewed handoff. The Lean proof scope remains
the approved finite-set and real-parameter contracts; the graph construction,
source union, and arbitrary-graph conjecture are not thereby encoded in Lean.
