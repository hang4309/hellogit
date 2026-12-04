# R51 publication CI: independent exact-commit audit

**PASS — all requested R51 remote execution checks passed; no blocking
finding.** This is verification of actual remote compilation, frozen
contracts and the named numerical replay. It is not certification of an
encoded graph theorem or `Narayanan01.Conjecture`.

## Exact publication and run

| Item | Independently observed value |
|---|---|
| Commit | `9882c517fb5946e292169329d423a19a77a038b0` |
| Tree | `bcab01b60d2440ccb3681828e71d9ea99314a16d` |
| Parent | `342bd92dd00871d880482a2ad67ae71cb1bcff34` |
| Workflow | `.github/workflows/narayanan-round51.yml` |
| Run | [47335992747](https://github.com/hang4309/open-math-research/actions/runs/47335992747), push, attempt 1 |
| Job | `145051370771`, `shifted-root-and-column` |
| Job interval | 2026-12-04 12:37:44–12:40:02 UTC |
| Actual run and job head | Both equal the exact commit above |
| Result | Run, job and all 10 recorded steps: completed/success |

The verifier fetched 19 key source files at that immutable SHA. They
matched the reviewed local bytes, including the new Lean source
`c32e7e37bcfebb070dbbabbf6624df4e3a65a483f7d0805fc54e64da397be28d`,
the approved specification, independent definitions, original frozen
wrapper, separately approved call adapter, checker and publication scripts.
The final manuscript hash is
`957db9e1c6169cb557e3fc872f0e0587439acc9dd5b1c035fdff10e3f61a4b9e`.
The complete mapping is in [source_bindings.json](remote_9882c517/source_bindings.json).

## Fresh compilation and the cache boundary

The job log reports Lean 4.36.0, compiler commit
`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. The initial `lean-action`
stage restored the parent-checkpoint Lake cache and fetched mathlib cache.
That cached/incremental build is separate from the following independent
source-compilation stage.

The downloaded [fresh receipt](remote_9882c517/artifact/narayanan-r51-fresh/receipt.json)
binds the actual commit, records a newly created empty object directory,
and contains these five successful commands:

| Command | Actual exit code |
|---|---:|
| Explicit `lean -o` compilation of `Narayanan50CoupledRestoration.lean` | 0 |
| Explicit `lean -o` compilation of `Narayanan51ShiftedRoot.lean` | 0 |
| Explicit `lean -o` compilation of `IndependentDefinitions.lean` | 0 |
| Explicit `lean -o` compilation of `FrozenContractAdapter.lean` | 0 |
| Frozen `check_axioms.py` on the actual compiled output | 0 |

Each command receipt and its stdout/stderr SHA256 was checked against the
downloaded bytes. All stderr files are empty. Exactly the four expected
new project objects are present in the artifact.

The receipt explicitly records removal of

```text
/home/runner/work/open-math-research/open-math-research/.lake/build/lib/lean
```

Every fresh command puts `/tmp/narayanan-r51-fresh/objects` first on
`LEAN_PATH`; no current-project build path remains. Retained paths are
external dependency caches and the pinned Lean library. Thus the four
project modules were freshly source-compiled, while external dependencies
were reused. This is not a from-scratch rebuild of all mathlib.

The job logged a nonblocking cache-save reservation conflict after the
initial build. The subsequent fresh compilation, replay, notation check
and artifact upload all succeeded; that cache-save message is not counted
as fresh compilation evidence.

## Frozen contracts and 28 actual closures

All six runtime hash gates matched the independently fetched published
sources and the pre-implementation/adapter records:

1. Approved specification snapshot.
2. Independent definitions.
3. Original frozen wrapper.
4. Frozen axiom checker.
5. Live public specification.
6. Separate one-call adapter.

See [frozen_input_hashes.json](remote_9882c517/artifact/narayanan-r51-fresh/frozen_input_hashes.json).
The adapter still changes only explicit application of the natural
parameter `n`; mathematical statements and all seven independent
definitions remain frozen.

The verifier independently reran the **frozen output parser only** on the
downloaded compiler stdout and command receipt. It recovered exactly 28
expected closures: seven public definitions, seven public theorems, seven
`rfl` checks and seven complete-type wrappers. Its entire result equals
the remote `axioms.json` result. There are no missing, extra or duplicate
closures, and no additional axiom. The only names present are:

```text
propext, Classical.choice, Quot.sound
```

The actual public definition bodies and theorem types are preserved in
[04_contract.stdout.txt](remote_9882c517/artifact/narayanan-r51-fresh/04_contract.stdout.txt).
The independent recheck is in
[independent_remote_axiom_recheck.json](remote_9882c517/independent_remote_axiom_recheck.json).
No Lean or witness computation was repeated locally for this remote audit.

## Actual N=60 replay and artifact integrity

The workflow really reran the independently written `N=60` control in a
new directory. Its source hash before/after execution matches the source
fetched at the exact commit, its exit code is zero, and stderr is empty.

The verifier independently compared all four artifact payloads to the
frozen evidence at the same commit:

| Payload | Compared decoded bytes | Result |
|---|---:|---|
| `summary.json` | 5,115 | Equal |
| `columns.json` | 68,981 | Equal |
| `complete_sources.json.gz` | 6,909,334 | Equal after decompression |
| `inverse_slots.json.gz` | 1,798,886 | Equal after decompression |

The two JSON files also match raw bytes. The two gzip encodings differ in
compressed bytes; their decoded contents match exactly, as required by
the published replay contract. The audit does not claim gzip-byte identity.

The generic GitHub text transport rejected attempts to retrieve the two
binary source blobs. Their exact-commit Git object bytes were instead
checked against independently fetched remote directory blob IDs at that
same SHA, then decompressed and compared with the successfully downloaded
workflow artifact. This source-identity check and all decoded hashes are
recorded in
[independent_four_ledger_comparison.json](remote_9882c517/independent_four_ledger_comparison.json).

Artifact `15840603882`, named
`narayanan-r51-9882c517fb5946e292169329d423a19a77a038b0`, belongs to this
exact run/head. The downloaded ZIP is 841,241 bytes; its SHA256 matches
both GitHub's artifact API and the upload log:

```text
4ef12cfd80cd61ccff080880ce4db433795b4e49511cbedb31932baa411192d2
```

All 30 members were checked against the recorded member hashes. The
[download manifest](remote_9882c517/artifact_download_receipt.json) and
auditable text/JSON/log files are retained. ZIP, `.olean`, repeated gzip
payloads and expiring download transport URLs are excluded from Git
evidence.

## Scope and reproducible audit record

This run confirms successful remote checking of the approved seven-
definition/seven-theorem finite-set and real-arithmetic interface, plus
the one named `N=60` replay. It does not formally encode graph legality,
physical source/column identities, complete inverse enumeration, original
K admission or the analytical graph-domain arguments. The named replay
does not establish the unbounded `L≥128` or extended profile theorems by
finite testing. The original arbitrary-size permanent conjecture remains
open. Other workflows are outside this focused report.

The full original job log is
[job_145051370771.log](remote_9882c517/job_145051370771.log), SHA256
`fcc4a8d133b90d2c1cbd34e0ddb9e8ae617bb3dd99d6626c4b5ce6e1800bf58e`.
The fresh remote receipt SHA256 is
`425fee541f3cc47c38c5cc39ac1094d2b512876d4412333697053fc56ee3ec18`.

[REMOTE_VERIFICATION.json](remote_9882c517/REMOTE_VERIFICATION.json)
contains the complete successful check list. The verifier's
[audit_remote_artifact.py](audit_remote_artifact.py) reproduces these
artifact checks without running Lean or the witness. Initial static
reviews and genuine transport failures remain separately recorded;
previous evidence was not overwritten or relabelled.
