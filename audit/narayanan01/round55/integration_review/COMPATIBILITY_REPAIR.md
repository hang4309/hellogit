# R55 configuration compatibility correction

The full research proof was published as
`2fa296ab8ae478be688e4c6cc256fca1aebe87d0`. Its new R55 workflow
`47395558694` actually succeeded. At that same SHA the inherited R54
workflow `47395558385`, job `145260037080`, failed at its frozen-input
check before any of its fresh source compilation. The other eleven
workflows succeeded; this revision is not described as twelve successful
workflows.

## Cause established from the actual job and frozen runner

R54's unchanged `run_ci_diagnostic_v2.py` explicitly binds the complete
current `lakefile.lean` bytes to `lakefile_sha256_at_freeze`. The newly
added `lean_lib Narayanan55TwoShort` line changed those bytes. The R54
job reported `Frozen specification, contract, checker, or inherited
source has changed.` This was a configuration-integrity failure, not a
failed mathematical theorem. The complete failed run and its artifact
are preserved under the independent remote CI review.

The initial configuration review correctly checked the new workflow's
own interfaces but did not catch this cross-workflow frozen-input
dependency. Its original report and execution receipt remain unchanged.
The successful R55 job does not erase the inherited R54 failure.

## Minimal forward correction

1. Remove only the newly introduced R55 Lake target line. The resulting
   `lakefile.lean` bytes exactly equal the R54 freeze and commit 805145c.
2. Have the R55 Lean action build the existing
   `Narayanan54SharedCoreC4` target to prepare the pinned dependencies.
   Its next step still runs the original frozen R55 verifier, which
   independently compiles all eight source snapshots, including
   `Narayanan55TwoShort`, into a new empty project-object directory.

The R55 verifier invokes Lean directly, so this complete compilation
does not need a registered Lake library for the new module. Its source
hash, expected implementation argument, full typed wrappers, definition
bodies, dependency checks, original gates and all mathematical proofs
remain unchanged. All prior project build objects are still excluded.
The four independent mathematical controls and prose checks remain.

No R54 source, frozen file, old runner, old workflow or exception is
edited. No new tolerance is added to an old frozen-input check. This is
a new forward commit; the earlier proof, successful R55 execution and
failed R54 execution remain in history. Actual CI for the corrected
revision must be read separately before success is claimed.
