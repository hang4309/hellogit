# Independent compatibility review V2: preserve the R54 freeze and full R55 verification

## Verdict

**APPROVED for the exact two configuration changes reviewed below.**
Removing only the newly added `lean_lib Narayanan55TwoShort` line restores
the exact R54-frozen lakefile. Changing the R55 workflow's preliminary
Lake target to `Narayanan54SharedCoreC4` still prepares every external
dependency required by the unchanged R55 direct-source verifier. That
verifier continues to compile and check all eight modules, including R55
and the full frozen contract. No mathematical or formal gate is removed.

This review confirms the compatibility mechanism and the actual revised
bytes. It does not claim that the revised commit has already passed remote
R54 or R55 CI. No Lean compilation, mathematical-control replay or remote
workflow was run by this reviewer during V2.

## 1. The observed failure and correction to the prior review

The published proof revision is
`2fa296ab8ae478be688e4c6cc256fca1aebe87d0`. The reported R55 run is
47395558694 and the contemporaneous R54 run is 47395558385.

The saved R54 failure artifact was read independently:

* `remote_ci_review/r54_failure_artifact/narayanan-r54-fresh/receipt.json`
  records `passed=false`, this proof revision, and zero command records.
* Its `frozen_input_hashes.json` has exactly one mismatch: `lakefile.lean`.
* The expected hash is
  `1c0fcb9e55a75661c6e4c51c7e1a884fbece7cf0a5f58848b8b2d9aa85ffd527`;
  the actual extended lakefile hash was
  `4c7858a7bcdfe23f7e1f82a75cd1751776ea5084e68a35ab0b3069b997196f68`.

The R54 runner explicitly adds the current root lakefile to its fixed
integrity set using `freeze["lakefile_sha256_at_freeze"]` before discovering
Lean or compiling any project source. The failure is therefore an intended
fixed-input rejection, not a failed R54 proof compilation. No contract needs
to be weakened to resolve it.

The earlier configuration review verified the R55 interfaces, runner and
gates but missed this inherited R54 exact-lakefile compatibility constraint.
Its broader readiness conclusion must be qualified by this V2 finding.
The prior report and receipt remain byte-for-byte intact; V2 does not
rewrite that history or treat the earlier green R55 result as proof that
all inherited workflows were healthy.

The saved R55 receipt was also read: it records `passed=true` and eight
actual source compilations for the published proof. That evidence is
distinct from the failed R54 gate and from any future revised-commit run.

## 2. Exact revised bytes and minimal diff

The actual revised files were compared byte-for-byte to the published
proof revision, not merely checked by line count.

| File | Exact approved revised SHA256 |
| --- | --- |
| `lakefile.lean` | `1c0fcb9e55a75661c6e4c51c7e1a884fbece7cf0a5f58848b8b2d9aa85ffd527` |
| `.github/workflows/narayanan-round55.yml` | `a33992c8b1878eb0054421b0d5987665d18ab883457b273e59bb2ebb82209328` |

The new lakefile is exactly the published lakefile with the single line
`lean_lib Narayanan55TwoShort` removed. Its resulting hash equals R54's
`lakefile_sha256_at_freeze` exactly. Every input in the R54 failure
artifact's original integrity set now matches its original expected hash.

The new R55 workflow is exactly the published workflow with

    build-args: Narayanan55TwoShort

replaced by

    build-args: Narayanan54SharedCoreC4

There are no other workflow changes. Research-branch restrictions,
permissions, timeouts, the full direct verifier command, implementation
hash, dependency paths, Python/SymPy setup, four controls, old lint,
issue-repair gates and artifact upload remain unchanged. The revised YAML
parses and all embedded run blocks pass shell syntax checking.

## 3. Why removing the Lake target does not remove R55 verification

The preliminary Lean action step uses Lake to install/setup Lean, obtain
the Mathlib cache and build the registered R54 dependency target. R55's
production source imports `Narayanan54SharedCoreC4`. Thus the R54 build
prepares the unchanged package/toolchain dependencies that R55 requires.

The authoritative R55 verification step does not ask Lake to build an R55
target. Its pinned Python runner selects the actual Lean executable,
checks Lean 4.36.0 and the nine package revisions, clears inherited Lean
search paths and creates an empty project-object directory. It copies
the eight source files to an immutable attempt directory and calls the
Lean executable directly, in order:

1. R50 CoupledRestoration
2. R51 ShiftedRoot
3. R52 MixedProfiles
4. R53 CoreC4
5. R54 SharedCoreC4
6. R55 TwoShort
7. IndependentDefinitions
8. FrozenContract

For R55 the effective command remains

    lean -o <objects>/Narayanan55TwoShort.olean <sources>/Narayanan55TwoShort.lean

This is direct source compilation, with the freshly compiled R54 object
available in the explicit LEAN_PATH. It does not consult a Lake library
registration to decide whether to compile the supplied source file. The
subsequent FrozenContract compilation imports the newly created R55 object
from the same fresh object directory. The copied lakefile is execution
evidence; it is not the scheduler of these direct compile commands.

The runner still requires eight compilation commands and exactly eight
fresh `.olean` objects. R55 cannot be silently omitted merely because
its Lake target is no longer registered. Any R55 compile failure or frozen
contract failure still fails the verification step and the workflow.

The one convenience that is removed is using `lake build Narayanan55TwoShort`
as a registered library target. This is intentional: the CI's full direct
verifier remains the required R55 validation route.

## 4. No frozen contract or verification gate was weakened

The following published bytes remain unchanged:

| File | Unchanged SHA256 |
| --- | --- |
| `Narayanan55TwoShort.lean` | `7efc67d22f82310f6c034a7470dd64293f5bb16a31abc6bc7e153a8c0568bbbe` |
| R55 `formal_contract/run_verification.py` | `fef424c4f454fe70afdcd2da4a7c9997c9cc3df0039f1e6663ae127e47e35509` |
| R55 `formal_contract/FrozenContract.lean` | `11d8bab8cc06587fea592e2cb64351b5ae3b3501f68d76e4336e77269a125794` |
| R55 `formal_contract/IndependentDefinitions.lean` | `588a2a6438cf7fbae529ea3ee03491dbeb17b6428eedeac94f6071151efaa2c3` |
| R55 `formal_contract/check_axioms.py` | `24258b96f0dc969e95140ebe9ebae2dd553b07b1a65afd7592a33208b4373b73` |
| R55 `formal_contract/expected_declarations.json` | `ed918d842c5537787953d6a1a5911c2f2461cb4efae9e31d1c5f8193c50a5a29` |
| R55 `formal_contract/freeze_receipt.json` | `5c45ef4d6f2cbf303ed5b2cb4186aed345d366ac1652507898e735b1b9245a73` |
| R55 `PUBLIC_SPEC.md` | `7b29a95ede01584c9a367887f8e2c53aa1aa46abb2f1f8c33e8078b2dd597fb0` |
| R54 `formal_contract/freeze_receipt.json` | `896244ff31cc4294160d2b6b44da3e275b8e582afa0905ff8e9b11596d23be57` |
| R54 `formal_contract/run_ci_diagnostic_v2.py` | `7aebd48df1cb0134023e54e0e6bcf46209db9aa88b3714ae3d94d11a70502771` |
| `.github/workflows/narayanan-round54.yml` | `8c3ed697945d0ff1d40ecac6a6b567c8a020d89268d0bbf5360b187fa699ce57` |

Every R55 frozen-file and baseline hash was checked again and matches.
The R55 runner's 19 whole-definition rfl checks, nine full typed wrappers,
75 type/axiom-closure declarations and 38 body prints are unchanged.
The actual original-K definitions, complete W interfaces and original
implementation handoff hash remain fixed.

R54's frozen runner and workflow are unchanged. The fixed-lakefile check
is retained and now satisfied. Its original seven-module compile and
60-closure contract remain in force; no bypass, exclusion or replacement
expected hash is introduced.

## 5. Preserved prior records and next execution boundary

The old local configuration report still hashes to
`9f84da8c78fcc4f568af18366fd6c3602433286f14a87bcbfb95585577030bdd`.
Its original execution receipt still hashes to
`f95ea5ec847f298337c348522bc4d2f7b30227c3b773bcc55bdd0f21c98b8fbe`.
The failed R54 artifact and successful published-revision R55 artifact
were not changed. Their different outcomes remain explicitly attributable
to the original proof revision.

`compatibility_v2_checks.json` records the exact two-line diff checks,
restored R54 integrity checks, R55 fixed-input checks, unchanged published
source hashes and preserved prior local review hashes. The reviewer did
not trigger a remote run or reprove R54. The revised commit still needs
its own actual R54/R55 CI receipts before being described as remotely
verified; the old R55 success cannot be relabeled as that later execution.

This minimal repair is approved because it restores the original R54
fixed contract while preserving the complete independent R55 direct-source
validation. No mathematical theorem or control result changes.
