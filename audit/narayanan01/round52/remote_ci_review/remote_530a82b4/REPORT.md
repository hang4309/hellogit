# R52 exact-publication remote CI audit

**PASS — the actual R52 publication run, five fresh source compilations,
57-closure frozen contract and both fixed scientific outputs passed the
independent downloaded-evidence audit. No blocking finding remains in this
execution audit.**

The verifier independently read immutable published sources, complete run/job
records, actual job logs and the downloaded artifact. It reran only the
frozen compiler-output parser. It did not rerun Lean or either graph control
locally. The explicit scope remains finite real-weight algebra and the two
named controls; this is not an encoded graph theorem or a proof of
`Narayanan01.Conjecture`.

## 1. Exact publication and actual execution

| Item | Independently observed value |
|---|---|
| Proof commit | `530a82b48136f43f23b06a7609581c7463691c38` |
| Tree | `46190770463f1c4325f6daa40709927e252a351d` |
| Parent | `2992c94715d74d5e49a5c6c27bec47fa45407da3` |
| Workflow | `.github/workflows/narayanan-round52.yml` |
| Run | [47346969354](https://github.com/hang4309/open-math-research/actions/runs/47346969354), push, attempt 1 |
| Job | [145089091872](https://github.com/hang4309/open-math-research/actions/runs/47346969354/job/145089091872), `actual-mixed-column` |
| Job interval | 2026-12-04 13:45:58–13:48:25 UTC |
| Run/job head | Both equal the exact proof commit above |
| Outcome | Run, job and all recorded job steps completed successfully |

The earlier local verification used checkout base `2992c947…` and explicitly
identified the uncommitted delivered file by hash. This remote run now binds
that same source to the actual published `530a82b4…` commit. Neither that
local base nor an earlier R51 run is relabelled as this execution.

The full raw metadata envelopes, including the initial in-progress states
and empty artifact inventories, remain in this directory. The final binding
uses `038_run_completed`, `039_jobs_completed` and `040_artifacts_completed`.
The complete actual [job log](job_145089091872.log) is retained.

## 2. Twenty-five immutable source readbacks

The verifier fetched 25 source files by the exact commit SHA. Every decoded
file matched the prepublication candidate hash, including the implementation,
all frozen contracts, runner, workflow, dependency manifest, scientific
checkers, fixed fixtures, expected outputs and final research manuscript.
The complete mapping is in [source_bindings.json](source_bindings.json),
with raw fetch envelopes and exact decoded bytes under `sources/`.

The checked R52 implementation hash is:

```text
d0a373550abae8ba446235d80c060743d1608089fe520e28d826d4efda21450c
```

The original independent freeze receipt remains
`2e92d46cd37073533125fd206138f47a410cc7a8735aa98fab0cc4ce4b580fd3`.
Its pre-implementation time, eleven independent definitions, eleven `rfl`
equalities, twelve full typed wrappers and 57-closure manifest remain
unchanged. The original frozen wrapper compiled directly; no adapter was
added or substituted.

## 3. Fresh source compilation and actual cache boundary

The artifact's [fresh receipt](artifact/narayanan-r52-fresh/receipt.json)
records the exact proof SHA both before and after execution, stable source
bytes, and a newly created empty project-object directory. Its eight command
records all have return code zero:

| Actual recorded command | Exit code |
|---|---:|
| Lean `--version` | 0 |
| Lean `--print-prefix` | 0 |
| Fresh `lean -o` for `Narayanan50CoupledRestoration` | 0 |
| Fresh `lean -o` for `Narayanan51ShiftedRoot` | 0 |
| Fresh `lean -o` for `Narayanan52MixedProfiles` | 0 |
| Fresh `lean -o` for `IndependentDefinitions` | 0 |
| Fresh `lean -o` for the original `FrozenContract` | 0 |
| Frozen `check_axioms.py` on actual compiler output | 0 |

Every command file equals its receipt entry. Every stdout/stderr SHA256 was
recomputed from the actual downloaded bytes; every stderr file is empty.
The five compile inputs and all eleven snapshot-source files match the
independently fetched immutable source bytes.

The observed compiler is Lean 4.36.0, commit
`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. All nine dependency Git revisions
match the published manifest. All ten frozen/live/baseline content gates
match their independently fetched sources and the sealed freeze receipt.

The initial lean-action stage restored the checkpoint cache keyed by
`2992c947…` and emitted nonblocking module-system warnings during its Lake
build. The following direct source-compilation stage is separate. For all
five compilations and the frozen gate, `LEAN_PATH` begins with

```text
/tmp/narayanan-r52-fresh/objects
```

and then contains only the pinned external dependency caches and the Lean
library. The current project build path

```text
/home/runner/work/open-math-research/open-math-research/.lake/build/lib/lean
```

is explicitly excluded. The metadata-only version/prefix commands precede
this path replacement and are not counted as source compilations. External
dependency caches are reused; this is not a rebuild of all mathlib.

The published workflow deliberately excludes `objects/` from artifact upload.
The audit therefore verifies actual successful source commands, exact source
snapshots and compiler output. It makes no claim that compiled `.olean`
objects are present in the downloaded archive.

## 4. Actual 57 closures, complete definition bodies and types

The actual
[contract compiler output](artifact/narayanan-r52-fresh/05_contract.stdout.txt)
contains all 22 implementation/independent definition bodies, all 57
declaration types and the complete 57-closure inventory:

| Declaration group | Count |
|---|---:|
| Public implementation definitions | 11 |
| Public implementation theorems | 12 |
| Independent definitions | 11 |
| Independent definition equalities | 11 |
| Complete typed theorem wrappers | 12 |
| **Total actual closures** | **57** |

The verifier checked the independently fetched checker and declaration
manifest against their original frozen hashes, then ran that checker on the
downloaded stdout and command receipt. The complete independent parser result
equals both the remote `axioms.json` and the result embedded in the fresh
receipt. It reports no missing, unexpected or duplicate closure, no missing
definition-body/type print, no compiler diagnostic error and no additional
axiom. The entire observed axiom union is:

```text
Classical.choice
Quot.sound
propext
```

The actual contract stdout also has the same SHA256 as the independently
compiled local output:
`b8d058c46713ad09a54f9a9c41bdcf90eb8d619fa4bc97eb56d8906f9b7d3e78`.
The new remote verdict is based on the remote bytes and execution records;
this equality is an additional consistency observation.

See [independent_remote_axiom_recheck.json](independent_remote_axiom_recheck.json)
and its exact command/stdout/stderr records. This parser run did not invoke
Lean or execute either scientific checker.

## 5. Two actual scientific outputs, compared byte for byte

The job executed both named independent controls in a newly reconstructed
fixture. The artifact includes the exact frozen first manuscript and V2
draft, along with the two original checker scripts. Their bytes match the
six frozen input hashes and immutable published sources.

| Actual output | Physical columns | Compared bytes | SHA256 | Result |
|---|---:|---:|---|---|
| `n190_one_receiver.stdout.json` | 1 | 2904 | `7bf4338b5e6eea9eb638571772ee74b04d24b5a6aacba9ac466cd3bbf0fdca95` | Byte-identical to published expected output |
| `e38_two_receivers.stdout.json` | 2 | 48372 | `cd1dd4b62521c36611593666057c3cd75458010913038a880538e56e6c94208b` | Byte-identical to published expected output |

Both actual control return codes are zero and both stderr files are empty.
Every script/output/error hash in the control receipt agrees with downloaded
bytes. The control receipt binds the exact proof commit, exactly two named
graphs and three physical columns.

The verifier additionally read the three reported complete ledgers and
checked their rational identities
`S0+SK+SW=1-H`, `final_load=H+Delta`, and
`final_slack=1-final_load`, with nonnegative entries and final load at most
one. This is a consistency check on the recorded output, not another graph
enumeration. Details are in
[independent_control_byte_comparison.json](independent_control_byte_comparison.json)
and [reported_column_ledger_check.json](reported_column_ledger_check.json).

These fixed N=190/e=38 controls remain finite diagnostics. They do not
establish the unbounded real-parameter intervals or the analytical source
union by finite extrapolation. The full two-circle algebraic interval
`x≥30` is part of the checked Lean contract, with its stated finite-ledger
hypotheses; its graph interpretation remains analytical.

## 6. Artifact integrity, preservation and sensitive transport handling

Artifact **15848535765**, named
`narayanan-r52-530a82b48136f43f23b06a7609581c7463691c38`, belongs to this
exact run and head. The actual ZIP download has **65,632 bytes** and SHA256:

```text
73d7fc42d6a24f594d3238553d831cf4b2e33f58cfde6eb6463b60b6632e7dbb
```

That digest matches both the GitHub artifact API and the actual upload log.
All **48 file members** were safely extracted and independently rehashed
against the download/member manifest. The members contain only the fresh
verification and the two named controls under their expected top-level
directories.

[artifact_download_receipt.json](artifact_download_receipt.json) retains the
artifact ID, name, byte count, ZIP digest and every member hash. The download
metadata is sanitized. No usable signed download URL or credential remains
in repository files; the temporary transport envelope was removed. The ZIP
itself is ignored by Git, and no compiler object was uploaded or committed
as part of this remote artifact.

All initially incomplete status reads remain separate from final completed
metadata. No retrieval or audit failure was overwritten. The downloaded-
evidence audit passed on its first execution.

## 7. Reproducible audit record and scope

[audit_downloaded_evidence.py](audit_downloaded_evidence.py) reproduces the
28 evidence checks, and [REMOTE_VERIFICATION.json](REMOTE_VERIFICATION.json)
records all of them as true with an empty failed-check list.

| Record | SHA256 |
|---|---|
| Fresh remote execution receipt | `7752905edccb01be04d33cda2f88fd6fb582418151db4b724009be97d44f241e` |
| Complete actual job log | `da115bcccbb80125ecb7b4faa356f8dc57d511212de8e7b57ffc61e1cf0b28f6` |
| Actual contract compiler stdout | `b8d058c46713ad09a54f9a9c41bdcf90eb8d619fa4bc97eb56d8906f9b7d3e78` |

This focused verdict certifies successful remote checking of the approved
eleven-definition/twelve-theorem finite-set and real-arithmetic interface,
plus actual byte-identical replay of the two named controls. It does not
formally encode graph legality, original-`K` classification, source identity,
complete physical inverse enumeration, the analytical source-union theorem,
or the arbitrary-size permanent conjecture. Other workflows are outside this
focused artifact audit and are recorded separately by root.

The earlier read-only issue/protected-state refresh is preserved separately
under `../intake_refresh/`; this phase did not modify it or perform any remote
write, issue comment, PR change or ref update.
