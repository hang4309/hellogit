# Independent R55 CI and Lake integration review

## Verdict and scope

**PASS for the exact configuration and interfaces reviewed below.** The
workflow is suitable for a push-triggered CI execution on the research
branch, and the Lake target is correctly added. No configuration change
is required by this review.

This is a configuration, interface and lightweight gate review. It does
not claim that the new remote workflow has already executed, that the
Lean implementation was compiled again during this review, or that a
green badge proves the required evidence. The mathematical controls were
not replayed again. Public specifications, frozen files, production Lean
and workflow/Lake files were not modified by this reviewer.

## Exact reviewed files

| File | SHA256 |
| --- | --- |
| `.github/workflows/narayanan-round55.yml` | `fac74739e23f00b30a860eb264eaad39d44a50152b1c07e04f116f8168ec04d1` |
| `lakefile.lean` | `4c7858a7bcdfe23f7e1f82a75cd1751776ea5084e68a35ab0b3069b997196f68` |
| `Narayanan55TwoShort.lean` | `7efc67d22f82310f6c034a7470dd64293f5bb16a31abc6bc7e153a8c0568bbbe` |
| `formal_contract/run_verification.py` | `fef424c4f454fe70afdcd2da4a7c9997c9cc3df0039f1e6663ae127e47e35509` |
| `formal_contract/freeze_receipt.json` | `5c45ef4d6f2cbf303ed5b2cb4186aed345d366ac1652507898e735b1b9245a73` |
| `formal_contract/check_axioms.py` | `24258b96f0dc969e95140ebe9ebae2dd553b07b1a65afd7592a33208b4373b73` |
| `formal_contract/expected_declarations.json` | `ed918d842c5537787953d6a1a5911c2f2461cb4efae9e31d1c5f8193c50a5a29` |
| `formal_contract/FrozenContract.lean` | `11d8bab8cc06587fea592e2cb64351b5ae3b3501f68d76e4336e77269a125794` |
| `formal_contract/IndependentDefinitions.lean` | `588a2a6438cf7fbae529ea3ee03491dbeb17b6428eedeac94f6071151efaa2c3` |
| `reproduce_controls.py` | `6680b575115cc45ede87b7456566e09feefd07af1eb5a4316118658a099b9a47` |
| `lean-toolchain` | `582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a` |
| `lake-manifest.json` | `3837846c821d2c9c1497a26a6c047801c314e6e41ff255e1c1858c27f7092249` |

The `formal_contract/` and replay paths above are relative to
`audit/narayanan01/round55/`. Every file listed in the frozen receipt,
every pinned baseline file, the approved public-spec hash and the
implementation handoff hash were independently checked against current
bytes. All matched. The approved public specification remains
`7b29a95ede01584c9a367887f8e2c53aa1aa46abb2f1f8c33e8078b2dd597fb0`.

## 1. Trigger and Lake target

The push trigger names only `narayanan-01-20261201`. The job additionally
requires `github.ref == 'refs/heads/narayanan-01-20261201'`, so a dispatch
on another branch or tag cannot run the proof job. There is no PR or main
trigger. Repository permission is read-only contents. The 45-minute job
timeout is explicit.

The YAML parses successfully. All six embedded run blocks pass `bash -n`.
The workflow has no `continue-on-error` override hiding a failed gate.

`lakefile.lean` has exactly one `lean_lib Narayanan55TwoShort`. The existing
`@[default_target] lean_lib Main` is unchanged. The dependency remains
mathlib v4.36.0 and `lean-toolchain` requests Lean v4.36.0. The target name
passed to `lean-action` is exactly the declared new library.

The official Lean action interface documents `build-args` as arguments
to `lake build`, supports explicit build/test/lint flags and the Mathlib
cache, and supports using the installed Lean environment in subsequent
steps. The reviewed invocation matches that interface. The ordinary build
is followed by an independent fresh verifier; it is not being used as a
substitute for the frozen contracts.

**Operational note, not a blocker:** `workflow_dispatch` has GitHub's
default-branch discovery restrictions. A research-only new workflow must
not be assumed immediately available through the manual UI/API solely
because this key is present. The research-branch push trigger supplies the
initial execution path. This review does not request moving the workflow
to main or broadening the branch filter.

Official interface sources inspected:

* [Lean action inputs and build arguments](https://github.com/leanprover/lean-action/blob/main/action.yml).
* [Lean action configuration and subsequent Lean steps](https://github.com/leanprover/lean-action/blob/main/README.md).
* [GitHub workflow-dispatch event requirements](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_dispatch).

## 2. Exact fresh verifier interface and dependency paths

The workflow passes all four mandatory runner arguments:

    --output /tmp/narayanan-r55-fresh
    --lean "$(elan which lean)"
    --dependency-root "$GITHUB_WORKSPACE/.lake/packages"
    --expected-implementation-sha256 7efc67d22f82310f6c034a7470dd64293f5bb16a31abc6bc7e153a8c0568bbbe

The argparse interface was actually executed with `--help`; these option
names are accepted. The dynamic Lean path points to the installed toolchain
selected by the repository's toolchain file. The runner checks the actual
binary's version is 4.36.0, records its hash and obtains its core library
using `--print-prefix`.

The dependency-root argument matches the Lake package directory. The runner
reads all nine pinned package names and revisions from the frozen manifest,
checks every actual checkout revision and retains only those package build
directories plus the actual Lean core. Project output from the preliminary
Lake build is excluded. Inherited `LEAN_PATH` and `LEAN_SRC_PATH` are removed.
The new project-object directory must initially be empty, and project-named
objects in dependency/core search locations are checked and rejected.

The expected implementation hash is compared to actual source bytes before
snapshot compilation. The actual current source hash matches the argument.
The runner checks prohibited tokens and sensitive constructs, restricts
imports, copies the eight sources to a new snapshot, verifies snapshot
hashes and checks source/frozen-file integrity again after execution.

The earlier Lake build may use normal caches; the subsequent verifier
rebuilds the project modules from the recorded sources and does not accept
their earlier project objects. Dependency caches are revision checked as
described above.

## 3. Full inventory is wired into execution

The actual runner module list is exactly:

1. `Narayanan50CoupledRestoration`
2. `Narayanan51ShiftedRoot`
3. `Narayanan52MixedProfiles`
4. `Narayanan53CoreC4`
5. `Narayanan54SharedCoreC4`
6. `Narayanan55TwoShort`
7. `IndependentDefinitions`
8. `FrozenContract`

The runner loops over all eight with the actual Lean executable and an
explicit new `.olean` destination. Any nonzero compile result stops the
attempt and returns failure. It requires exactly eight fresh objects and
eight source compilation commands before setting its final passed flag.

The frozen files and declaration manifest were read and directly counted:

| Obligation | Actual count |
| --- | ---: |
| New public definition bodies | 12 |
| Reused definition bodies | 7 |
| Independent definition bodies | 19 |
| Full-function `rfl` equalities | 19 |
| Complete typed theorem wrappers | 9 |
| Type-print declarations | 75 |
| Axiom-closure declarations | 75 |
| Definition-body prints | 38 |

The nine wrapper bodies bind the original theorem constants at the full
independently frozen types. They do not extract an easy conjunct. The
nineteen `rfl` checks compare whole definitions, including the seven reused
definitions. The 38 body prints are the 19 production/reused definitions
plus their 19 independent counterparts.

After compiling FrozenContract, the runner calls the pinned axiom checker
on that compilation's stdout and command receipt. The checker requires
the exact expected 75-name set, one type print per declaration, one body
print per expected definition, no duplicate or extra closure, a successful
compiler return code and a stdout hash matching the command receipt. Its
only accepted axioms are `propext`, `Classical.choice`, `Quot.sound`.
Manifest and full-contract text hashes are also validated. Thus the count
claims are enforced by executed paths rather than workflow step names.

## 4. Four independent controls and Python dependency

The controls execute after `actions/setup-python@v5` selects Python 3.12
and `python3 -m pip install sympy==1.14.0` installs the required version.
The replay driver itself checks SymPy's exact version. The earlier fresh
Lean verifier needs only the Python standard library, so placing Python
setup after that verifier creates no missing SymPy dependency there.

The replay driver is the exact independently reviewed version. It pins
four checker sources and four expected JSON files, copies only sources
to a fresh fixture and executes all four controls. Full produced JSON and
stdout JSON are compared with the fixed results. A failed subprocess or
comparison returns a nonzero status. This integration review checked the
interface with `--help` and did not rerun the completed mathematical
controls.

## 5. Actual lightweight gate execution

All workflow gate commands below were executed on the current reviewed
files, with stdout/stderr saved under `configuration_checks/`:

| Command | Actual result |
| --- | --- |
| R44 `notation_lint.py` | exit 0; 131 files scanned; 103 exact reviewed exception lines; zero unresolved or stale exceptions |
| R55 prose exact gate | exit 0; all 53 reported occurrences plus 3 additional occurrences covered; zero unresolved/stale exceptions |
| R55 public prose regression tests | exit 0; 13 tests passed |
| R55 six-file selected prose check | exit 0; zero unresolved prose, zero broken exceptions, zero remaining review candidates; three exact frozen exceptions applied |

The six selected files in the actual command are R49 research, R50
research, the frozen R48 implementer report, R55 research, R55 README and
R55 execution/publication documentation. The old lint still runs as its
own step. The new tests do not replace it or weaken frozen-file checking.

The recorded gate source hashes are:

* R44 notation lint: `87a898d66ca0cf71f18dd9184d02ae22ba73a36f2eb43428feae89894f700349`.
* R55 prose lint: `0f95475d743047f94daec7ea82729b803f9aa46ae8625f1e053fbeaf04a98fbb`.
* R55 prose tests: `9ab35ebe941afa6ae9708cd4c2f30b92b316917ab5c15d4e7a9f8c6f39efe4e4`.

## 6. Failure propagation, artifacts and evidence limits

The job's proof, controls and lint commands use the normal failing-step
semantics; no blanket success override is present. The three commands in
the final gate block run in a fail-fast shell. Artifact upload has
`if: always()`, so it preserves available failure evidence as well as
successful evidence. It uploads the two fresh execution directories while
excluding the project-object directory and control bytecode caches.

A later green workflow status is insufficient attribution. The later
review must verify the actual research commit, the job was executed rather
than skipped, the checked workflow and implementation hashes, successful
fresh compilation and axiom-audit receipts, all eight source snapshots,
the 75 closure/38 body inventory and the four control records. It must
also inspect source-to-HEAD attribution and the recorded HEAD stability.

The runner intentionally records working-tree byte verification separately
from commit attribution: its passed flag alone does not require every
`matches_HEAD` field or `git_head_stable_during_run` to be true. A clean
GitHub checkout should give matching attribution, but that must be read
from the actual receipts before claiming a particular commit was proved.
Likewise, a skipped branch-gated job or an older checkpoint's green result
cannot certify this new eight-module execution.

## Evidence produced by this review

`configuration_checks/receipt.json` records the exact hashes, parsed
workflow, shell syntax count, frozen-input checks, eight module names,
19/9/75/38 inventory and six actually executed interface/gate commands.
Per-command stdout and stderr are retained beside it. This review made
no remote workflow invocation, performed no fresh Lean compilation and
changed none of the reviewed or frozen inputs.

No blocking finding remains. Approval applies to the exact workflow and
Lake hashes above and is a readiness/configuration approval, not an
assertion of completed remote execution or of the arbitrary-graph theorem.
