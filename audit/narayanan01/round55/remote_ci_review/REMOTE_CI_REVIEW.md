# R55 independent remote CI and artifact review

## Final verdict and exact revision

**PASS on commit `91ca0f4862ae32de2b759689fcfb43e82996e61e`: all twelve
push workflows and their twelve complete jobs succeeded.** The actual R54 and
R55 artifacts also pass independent content verification. The initial P1
configuration-compatibility failure is resolved on this revision without
changing an old freeze, weakening a contract, or changing a mathematical
source.

The verified commit's parent is
`2fa296ab8ae478be688e4c6cc256fca1aebe87d0`; its tree is
`3857cf871c7790be432fcf0ce3cb427c39e7e4e4`. GitHub's commit API, full run
metadata, complete job records, downloaded receipts, and exact-commit source
comparisons agree on this identity. This report is scoped to that tested
commit. A later documentation/seal commit is a different revision and does
not inherit an unobserved claim about its own CI runs.

The verifier did not commit, push, rerun a workflow, modify production code,
change a workflow, or alter an existing seal. All new review evidence is in
this directory. The complete initial failure evidence remains separately
sealed and was rechecked unchanged.

## The initial failure remains recorded

The first published proof commit,
`2fa296ab8ae478be688e4c6cc256fca1aebe87d0`, finished with **11 of 12** push
workflows successful. R55 run `47395558694` succeeded and its actual artifact
passed 109 independent assertions. R54 run `47395558385` failed its integrity
gate before any fresh compiler invocation. Its downloaded failure artifact
identified exactly one mismatch: `lakefile.lean` had changed from the old
frozen hash.

This is preserved in `INITIAL_2FA_REPORT.md`, the original full logs, both
initial ZIPs, the extracted receipts, and `INITIAL_2FA_SHA256SUMS.txt`. That
manifest's SHA256 is
`c2ffc0fa310e30d9058ef0fb8180c1cf12fdaf6c8482b4e9b4b62279d4144b1a`.
Its 192 original artifacts still match. Later success does not overwrite the
earlier failure.

The compatibility revision restores the old lakefile bytes by removing the
new R55 Lake registration. The R55 workflow's preparatory `lean-action` target
changes from R55 to R54. Its following frozen independent runner is unchanged
and still compiles all eight sources, including R55, directly from snapshots.
The exact configuration diff and all changed paths are retained under
`corrected_91ca0f48/configuration_review/`. Other changes in the compatibility
commit are review/publication metadata; no mathematical or frozen verification
source changed.

The restored lakefile SHA256 is
`1c0fcb9e55a75661c6e4c51c7e1a884fbece7cf0a5f58848b8b2d9aa85ffd527`,
exactly R54's original frozen value. The corrected R55 workflow SHA256 is
`a33992c8b1878eb0054421b0d5987665d18ab883457b273e59bb2ebb82209328`.

## Complete final platform inventory

The exact-head API query returned `total_count: 12`. Every jobs query requested
all attempts with a page size of 100, returned `total_count: 1`, and contained
that one complete job. All twelve runs and jobs have the exact checked HEAD,
status `completed`, and conclusion `success`. Full raw responses are retained
under `corrected_91ca0f48/poll03/` and `corrected_91ca0f48/final_jobs/`.

| Workflow | Run ID | Job ID | Result |
| --- | ---: | ---: | --- |
| Narayanan research verification | 47397304847 | 145266146106 | success |
| R45 row restoration | 47397305272 | 145266147505 | success |
| R46 unequal row restoration | 47397304921 | 145266147296 | success |
| R47 matching exclusivity | 47397304844 | 145266145420 | success |
| R48 matching conflicts | 47397305149 | 145266147480 | success |
| R49 missing slot unions | 47397304787 | 145266144894 | success |
| R50 coupled row restoration | 47397304894 | 145266145928 | success |
| R51 shifted root and full column slack | 47397305002 | 145266146578 | success |
| R52 actual short and mixed budgets | 47397304918 | 145266145773 | success |
| R53 core C4 short losses | 47397304890 | 145266147793 | success |
| R54 shared core C4 columns | 47397304892 | 145266146232 | success |
| R55 two actual short circles | 47397304941 | 145266146143 | success |

Canonical platform pages:

- [R54 successful run](https://github.com/hang4309/open-math-research/actions/runs/47397304892)
- [R55 successful run](https://github.com/hang4309/open-math-research/actions/runs/47397304941)
- [Exact tested commit](https://github.com/hang4309/open-math-research/commit/91ca0f4862ae32de2b759689fcfb43e82996e61e)

For all twelve workflows this review verifies platform status and complete job
records. For R54 and R55 it additionally reads complete logs and independently
checks actual downloaded artifact contents. It does not claim a new manual
content audit of the other ten workflows' internal proof outputs.

## Downloaded artifacts and independent checks

Both ZIPs were downloaded through the GitHub artifact tool and the resulting
permitted file reference. Their complete byte lengths and SHA256 digests match
GitHub's artifact metadata before extraction.

| Artifact | ID | ZIP bytes | Actual and API SHA256 |
| --- | ---: | ---: | --- |
| R54 corrected run | 15876116675 | 208,538 | `c9b3cd8a2526111539f23ea7b8394cdaa15cc49ad73b00e3691b6ff14c2c7320` |
| R55 corrected run | 15874127064 | 163,283 | `356b606e4022ef95ccc3aa9d2ca59e87d8ae93f03caa6f859768fe36158e51d0` |

The retained ZIPs contain 77 and 140 members respectively. Extraction checked
for absolute paths, parent traversal, backslash paths, symlinks, and collisions.
The ZIPs, member inventories, safe download receipts, and every extracted text
or source file are retained in `corrected_91ca0f48/`.

Temporary signed download URLs are not published. Their original responses
remain outside the repository; published receipts retain artifact identity,
returned file ID, host, exact size, and archive digest. A final scan found no
signed access-query fields in the repository review artifacts.

The independent artifact readers compare source/configuration bytes to
`git show 91ca0f4862ae32de2b759689fcfb43e82996e61e:PATH`. They do not use
possibly edited working-tree configuration as the canonical comparison.
They recompute all recorded source and command-output hashes, inspect every
compiler exit code, compare dependency revisions with the pinned manifest,
and rerun the original frozen axiom checkers against downloaded raw compiler
stdout. No downloaded code is executed.

| Independently observed item | R54 | R55 |
| --- | ---: | ---: |
| Fresh source-module compiler invocations, all exit zero | 7 | 8 |
| Complete public theorem contracts | 9 | 9 |
| Definition `rfl` checks | 14 | 19 |
| Actual type prints and transitive axiom closures | 60 | 75 |
| Definition-body prints | 28 | 38 |
| Checked package revisions | 9 | 9 |
| Complete control executions, all exit zero | 4 | 4 |
| Independent artifact-reader assertions | 81 passed | 109 passed |

All checked axiom closures contain only permitted standard Lean axioms:
`propext`, `Classical.choice`, and `Quot.sound`. There are no missing,
duplicate, or nonstandard axiom entries. Both original axiom checkers pass
when rerun on the downloaded raw outputs.

Both receipts identify the exact checked commit before and after execution,
with stable HEAD and unchanged source/frozen input hashes. All seven R54 and
all eight R55 compiled source snapshots independently equal their canonical
blobs at that commit. The R55 receipt also explicitly records all eight
`source_head_attribution.matches_HEAD` values as true. This supplies the
published-commit attribution that the earlier local working-tree compilation
could not provide.

Both runners created empty project-object directories. Their recorded import
paths exclude earlier project build objects, retaining only fresh project
objects, pinned external package caches, and the actual Lean core library.
Both compare all nine dependency source revisions with the manifest. This
review does not claim to have rebuilt every mathlib cache object.

The production R55 source remains exactly
`7efc67d22f82310f6c034a7470dd64293f5bb16a31abc6bc7e153a8c0568bbbe`.
The preimplementation R55 freeze, full wrappers, public specification, and
all inherited mathematical source hashes remain unchanged. The R54 artifact
now contains actual successful compile commands and a fully matching frozen
input table, including the restored lakefile. Its initial empty-command failure
therefore has a concrete successful successor on the corrected revision.

## Controls, lint, and regression evidence

R54's four retained independent controls actually execute and emit byte-for-byte
canonical complete outputs. Their five shared/script fixture sources also match
the original pinned source hashes, and all stderr outputs are empty. Its
notation step actually runs and reports zero unresolved/stale entries.

R55's four controls actually execute with SymPy 1.14.0. Each complete produced
JSON and stdout equals the canonical result at the checked commit, and each
script snapshot and result digest matches its pinned value. These are named
finite controls and exact symbolic checks, not an unknown-attack holdout or
a graph proof by finite sampling.

The complete R55 job log also confirms:

- The old notation checker runs with zero unresolved entries and stale
  exceptions.
- The exact issue-28 gate detects all 53 listed and three additional baseline
  occurrences, with zero unresolved/stale items.
- All thirteen public regression tests print their individual `ok` results,
  `Ran 13 tests`, and final `OK`.
- The six explicitly selected prose files have zero unresolved prose,
  zero unclassified/code candidates, and zero broken frozen exceptions.

The artifact readers' detailed receipts and independently regenerated axiom
audits are in `corrected_91ca0f48/r54_recheck_attempt01/` and
`corrected_91ca0f48/r55_recheck_attempt01/`.

## Finding disposition and limits

The initial **P1 release-compatibility defect is resolved on the checked
revision**: the exact originally failing frozen bytes are restored, the
unchanged R54 contracts now actually execute and pass, and the unchanged full
R55 verification still executes and passes. No original failure is hidden,
relabelled, or replaced in its evidence directory.

The formal scope remains the approved finite-set and unbounded real-parameter
contracts. The graph construction, induced supports, actual graph operations,
source-union classification, canonical choices, and arbitrary-graph conjecture
remain separate analytic obligations. Neither this CI pass nor the controls
claim that the main conjecture has been solved or encoded fully in Lean.
