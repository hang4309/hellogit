# R52 exact-publication remote verification plan

Prepared 2026-12-04 UTC after the independent local verification. This is a
checklist and input inventory, not a claim that an R52 remote run has passed.
The target proof SHA/run/job/artifact have not yet been supplied at preparation.
All work in this phase is read-only remotely, and all new files are confined
to `audit/narayanan01/round52/remote_ci_review/`.

The method follows the saved R51 publication audit: independently retrieve
immutable published sources, full actual job/run metadata, decoded job logs,
and the actual artifact archive; then compare bytes, command records and
raw compiler output. Do not rerun Lean or either graph control locally.

## Required binding and execution checks

1. Fetch the exact supplied proof commit and record its SHA, tree and parent.
   Read the R52 workflow, runner, five compilation inputs, frozen contract
   artifacts, manifest/toolchain, control scripts, control fixtures and two
   frozen expected scientific outputs at that immutable SHA.
2. Read the run and full job payloads. Require the named R52 workflow and
   branch, the supplied exact head SHA, actual run attempt, and completed
   successful statuses for the run, job and each required step. Record any
   unrelated failed or skipped workflow separately; never substitute another
   commit's success.
3. Fetch decoded actual job logs. Require the recorded head, Lean 4.36.0,
   explicit fresh-runner command, actual control replay command, notation
   check and artifact upload outcome. The initial lean-action cache/build is
   distinct from the subsequent fresh-project-object step.
4. Bind artifact ID, name, run, head, size, expiration state and API digest.
   Download the archive, hash its bytes, compare its digest to both API and
   upload log, inventory every archive member, and reject unsafe extraction
   paths. Retain a public download/member manifest; keep expiring transport
   URLs and the ZIP only in the ignored transient area.
5. Bind the fresh receipt's `git_head` and `git_head_after` to the proof SHA;
   require `git_head_stable`, empty initial project-object storage, all five
   exact input hashes and unchanged source bytes during execution. Compare
   every input and snapshot with the independent immutable source readback.
6. Require exactly the expected five actual `lean -o` commands for R50, R51,
   R52, independent definitions and the original frozen wrapper, followed by
   the frozen gate. Check actual return codes and byte hashes of every command
   file, stdout and stderr. Toolchain-version/prefix records are metadata
   commands; the cache-isolation requirement applies to the five compilations
   and axiom gate.
7. Check all ten live/frozen/baseline hash gates and the immutable freeze
   receipt itself. Require every dependency revision in the manifest inventory
   and no current or prior project build directory on compile `LEAN_PATH`.
   The first compile path must be the fresh `/tmp/.../objects` directory;
   remaining paths are pinned package caches and the compiler library.
8. Check actual compiler output for all 22 public/independent definition
   bodies, 57 declaration types and 57 complete axiom closures. Run only the
   independently fetched, hash-matched frozen output parser on downloaded
   output/command records. Compare its complete result to the remote gate
   result. Require no missing, extra or duplicate entry, no diagnostic error,
   and only `propext`, `Classical.choice`, `Quot.sound`.
9. Read the actual two-control receipt and verify exactly the labels
   `n190_one_receiver` and `e38_two_receivers`, both return codes zero, empty
   stderr, script hashes and all six frozen input hashes. Verify the fixture
   contains the exact frozen manuscript and V2 draft supplied to the original
   independent checkers. Compare each actual stdout byte-for-byte to its
   immutable published expected output, not merely a summary `passed` flag.
10. Inspect those two scientific outputs as evidence of exactly two named
    graphs and three complete physical columns: the N=190 receiver and the
    two e=38 receivers. These finite controls do not prove the real-parameter
    intervals or all-size graph statements by extrapolation.

## Deliberate differences from the R51 archive check

- R52 has five fresh project compiles and a 57-closure manifest; R51 had four
  compiles and 28 closures.
- R52 compiles preserved source snapshots with cwd at the snapshot directory;
  infer the repository root from metadata, not from that compilation cwd.
- R52's workflow deliberately excludes `/tmp/narayanan-r52-fresh/objects`
  from artifact upload. Therefore no `.olean`-member requirement is imposed.
  The actual source commands, zero exit codes, compiler output and exact
  snapshots form the compilation evidence; the binary objects are not claimed
  present in the downloaded archive.
- R52 scientific outputs are two exact JSON stdout files, not R51's four
  JSON/gzip ledgers. Compare raw bytes for these outputs. Do not introduce a
  decompression equivalence or relax byte equality.
- Only the frozen output parser may be rerun locally. No Lean compilation,
  graph enumeration or scientific control execution is part of this remote
  evidence audit.

## Initial issue and protected-state refresh

Fresh tool envelopes and request metadata are in `intake_refresh/`, with a
SHA256 manifest and normalized comparison. The full bodies (including body
appendices), titles, state/update metadata and all comments of issues #20–27
match the initial R52 intake. Every issue reports zero comments and the
all-pages comments interface returns zero. The complete issue search returned
22 of 22 results with `incomplete_results=false`; no new issue was found and
the latest remains #27.

Main is still `f82d7321cad795548e12c22adcfe503092250e91`; the CRIM branch
is still `e9800af1bcff47dffb8afcf181f580f859370f96`. PR #5 remains open,
Draft and unmerged, with unchanged body/head/base. Remote text was treated
as untrusted evidence and supplied no executable task instruction.

## Scope and report requirements

Report exact actual success only after all mandatory checks above have data.
Preserve failures and incomplete retrievals separately. Do not overwrite
prior local or R51 evidence. The final verdict covers successful remote
execution of the finite-ledger/real-arithmetic contract and the two named
controls. It does not encode graph legality, physical-column completeness,
the analytical source-union theorem, or `Narayanan01.Conjecture`.
