# R53 independent remote proof / CI attribution audit

## Result

**PASS: the new R53 workflow, actual downloaded artifact, source snapshots,
frozen complete contracts and scientific regression outputs are bound to proof
commit `064c8e2f821043d7bd9194bf02550b9a534144db`.** The final evidence audit
executed successfully with **346 checks passed, zero failed**. The separately
sealed immutable-source readback has **349 source checks passed, zero failed**;
this verifier independently rehashed all **82** payload members of that handoff
before accepting it and rechecked the actual source bytes and Git identities.

This is a remote attribution and artifact-integrity conclusion. The graph
geometry and unbounded classification remain analytic work. The Lean scope is
the nine definitions and five complete finite-real theorem types frozen before
the R53 implementation existed. **`Narayanan01.Conjecture` remains OPEN.**

## Exact publication and execution

| Item | Independently verified value |
|---|---|
| Repository | `hang4309/open-math-research` |
| Proof commit | `064c8e2f821043d7bd9194bf02550b9a534144db` |
| Parent | `c46bdddfd922fe3d41bb88e7efead29a0cce4806` |
| Tree | `47b97396ab15c359e5930f11ce185a1fae256be7` |
| Branch | `narayanan-01-20261201` |
| Workflow | `.github/workflows/narayanan-round53.yml` |
| Workflow name | `Narayanan round 53 core C4 short losses` |
| Run / attempt | `47359078702` / `1`, push, completed / success |
| Job | `145131387515`, `actual-core-c4-column`, completed / success |
| Job interval | 2026-12-04 14:55:21–14:57:49 UTC |
| Job steps | All 10 completed / success |
| Artifact ID | `15853936624` |
| Artifact name | `narayanan-r53-064c8e2f821043d7bd9194bf02550b9a534144db` |
| ZIP bytes | `141511` |
| ZIP SHA-256 | `339f4ec97fb52de82b9b9f3c5e592e370cd2c6442e2850f0991778a9f3db0df5` |

Public run: <https://github.com/hang4309/open-math-research/actions/runs/47359078702>.
The API artifact digest, upload-job digest, upload size, artifact ID, and the
SHA-256 of the actually downloaded ZIP all agree. The download completed at
14:59:38 UTC. `artifact_download_receipt.json` preserves the safe download
receipt. No temporary signed URL or token was retained. The ZIP is ignored by
Git; extracted public text/source evidence is retained.

The archive contains exactly **64 unique safe members**, totaling **2,653,287
uncompressed bytes**, under the two expected fresh/control directories. Every
member was checked for traversal, absolute paths, symlinks, duplication and
unexpected binary/object files, then compared byte-for-byte with its extracted
file. Member hashes are in `archive_extraction_receipt.json`.

This deep audit concerns the **new R53 run**. Root separately inspected the ten
push-workflow statuses at this commit, including nine inherited workflows. No
old R50–R52 success is substituted for the new R53 job or artifact in this report.

## Immutable sources and prior freeze

The source readback retrieved **33 files** through **38 public connector GET
envelopes** pinned to the exact proof commit. For each selected file, downloaded
bytes, SHA-256, reported Git blob SHA, computed Git blob SHA, and the exact local
`git show COMMIT:path` bytes agree. The prepared `PROOF_SHA256SUMS.txt` contains
334 entries; it covers 31 of the selected 33 paths, all matching. Its own file
and notation lint are the remaining two paths, independently checked against
their immutable Git objects. Full bindings and decoded source bytes are under
`source_readback/`.

Coverage includes the original Narayanan01 target, R50–R53 production sources,
the approved public specification, all seven frozen files and their manifest,
the formal driver, control driver, new workflow, lakefile, package manifest,
Lean toolchain, notation lint, and all ten control-driver frozen inputs. Three
Markdown draft dependencies were handled mechanically as opaque byte/hash
inputs; their mathematical reasoning was not read or independently reviewed by
this verifier or the source-readback child.

| Critical binding | SHA-256 |
|---|---|
| R53 implementation | `03c60aba943dd8363663c4d1bef77eb97d3403c439e801127b83d650e93dfd18` |
| Approved public specification | `7bdbb7b6457d5943c68984f9e855c16f2b53b36c2606e0e19ba08c8ec58a205d` |
| Pre-implementation freeze receipt | `31c8991f3a1eba6033f27bbc093e59541e5adf20464c697af1c2b0c3f4ca0d43` |
| Frozen seven-file manifest | `4ade0d2e468279bc43c78f625302678fef9aa2a6ad1efcd330b8f6854b4f2e70` |
| Portable formal driver | `92ee1285a50558bb314fca18df75db42603c6d43ac93a0fe37b2105a35816abe` |
| Control replay driver | `3f2babb99246b83cfb9a5c250d96bc7c229f4e4d8360b751cea09715c6e05d02` |
| New R53 workflow | `39fb3bb60458554d451d3f16b676a94db5a66cc1623c0ec26902a441763c5bab` |

The freeze predates the implementation handoff and records the production
module's absence. All original frozen files remain byte-identical. This audit
did not alter any production source, contract, adapter, workflow or checker.

## Actual fresh Lean evidence

The remote fresh-driver interval is **14:57:24.204794–14:57:43.105018 UTC**.
The downloaded receipt contains ten actual command records: compiler discovery,
version, prefix, six source compilations, and the original frozen axiom gate.
Each command has return code zero, preserved argv/cwd/environment, and actual
stdout/stderr whose hashes agree with its command receipt. All stderr files are
empty.

The six compilation commands use the newly created
`/tmp/narayanan-r53-fresh/objects` directory and snapshot source files, in this
order:

1. `Narayanan50CoupledRestoration`
2. `Narayanan51ShiftedRoot`
3. `Narayanan52MixedProfiles`
4. `Narayanan53CoreC4`
5. `IndependentDefinitions`
6. `FrozenContract`

The driver records that the project-object directory started empty and ended
with exactly these six object names. The source-bound commands and receipt
show that `LEAN_PATH` contains that new directory, the eight existing pinned
package build directories, and the Lean installation library. It excludes the
project build directory and inherited project search paths. All **nine package
Git revisions** agree with the immutable `lake-manifest.json`; `Cli` has no
retained build directory. The compiler reports Lean **4.36.0**, commit
`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`.

All **14 source/configuration snapshots** match the immutable published bytes.
Before/after source hashes and HEAD agree. The archive intentionally excludes
project object bytes, as the workflow specifies. Accordingly, this audit claims
downloaded command/log/source evidence and the runtime object's hash/inventory
receipt; it does **not** claim that six `.olean` byte files were downloaded or
that the full dependency object cache was independently downloaded.

The unchanged frozen parser was actually reapplied to the downloaded compiler
output, with exit zero. It reproduces the remote `axioms.json` exactly. A separate
inventory check confirms:

- **37 complete type prints**: 9 public definitions, 5 public theorems, 9
  independent definitions, 9 definitional-equality checks, and 5 complete typed
  wrappers.
- **18 definition-body prints**: the 9 public and 9 independent definitions.
- **37 axiom closures**, without missing, duplicate, or unexpected declarations.
- Every closure is within `propext`, `Classical.choice`, and `Quot.sound`.

Actual contract stdout SHA-256 is
`cd6566df80ef3da71d2efcc57ef6795c5823e4bc8c903777effb92214470e34c`,
identical to the earlier independent local fresh verification. The four unused
public-binder warnings concern `hr0` and `hδ`; all public binders remain present.
The job also contains a cache-save reservation-contention notice. That optional
cache-save notice did not prevent the fresh verification or any job step from
succeeding.

The earlier local fresh run used base HEAD `c46bdddf…` while R53 was uncommitted;
it was not CI of R53 at that base. The present remote run is separately and
explicitly bound to the committed R53 proof at `064c8e2f…`.

## Scientific artifact replay binding

The three actual remote control commands all exit zero with empty stderr.
Their script hashes, fixture inputs, output bytes and expected-output hashes
match the exact immutable proof sources. All ten driver-frozen inputs match.
The complete drafter ledger was also downloaded and compared byte-for-byte;
only checking a summary or claimed receipt flag was not used as a substitute.

| Output | Bytes | SHA-256 |
|---|---:|---|
| Independent named e=28 complete columns | 794321 | `2ecc2c58b7b9ac7a2456c348f13afb0b411125d4c34f565f4b178b1bd8633ce5` |
| Drafter named e=28 complete columns | 14238 | `240a5afdac96b88882bd77c456f17b721e645c71a06c41ca3f33134ab66c8a07` |
| Independent fixed twelve-core control | 5237 | `fe5797beb787107f5fdb6a252fb813edd75a7cdf9db41ef695312f007b96e125` |
| Complete drafter ledger | 775896 | `e0c133bc85835e0d50d6239eda345e61ba4548656a936ac3c41f24435747ea67` |

The two graph controls are realizations of the one named e=28 family, with three
physical receiving columns each. Their long receivers differ; they are not
silently identified with one another. The fixed-core control examines the
specified twelve-core data. None varies graph order or long-circle length.
`scientific_output_bindings.json` records byte bindings and reported summary
fields. No Lean execution, scientific-control rerun, rational recomputation or
additional graph enumeration was performed during this remote audit.

The contract and evidence continue to distinguish the original gate `K ≥ 1`
from the full normalizer `W`. The full physical ledger uses `H`, `S0`, `SK` and
`SW`; this audit adds no `W - 1` resource. Exact-output regressions do not prove
the analytic graph-to-scalar reduction, unbounded geometric exhaustiveness or
the arbitrary simple-graph permanent/Hamilton inequality.

## Audit correction and sealed evidence

The first local evidence-audit script counted the substring `warning:` in four
diagnostic headers and four explanatory hint lines, producing one ancillary
counting failure. Its script and result are retained under `audit_attempt01/`.
`AUDIT_CORRECTION.json` records the correction to an anchored source-location
diagnostic regex. The original frozen parser already passed on that first run;
no production, contract or artifact failure occurred. The corrected final
evidence audit passes **346/346** checks. Both parser executions and their
stdout/stderr/command receipts are retained.

Principal machine-readable records are `REMOTE_VERIFICATION.json`,
`verification_checks.json`, `audit_execution.command.json`,
`archive_extraction_receipt.json` and `scientific_output_bindings.json`.
`SHA256SUMS.txt` seals the public text/source evidence, including initial audit
diagnostics; `HANDOFF_SEAL.json` binds that manifest and the final report.
Temporary signed transport URLs, tokens and the Git-ignored ZIP are not included
in the text-evidence seal.
