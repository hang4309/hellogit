# Replay instructions and JSON comparison rules

## Two entry points and their output types

`verify_f.py` is the narrow mathematical checker. It accepts `--repo`,
`--proof-dir`, and `--output`. **Its `--output` is a new JSON file**, whose
parent directory must already exist. It refuses to overwrite an old file.

`run_frozen_f.py` is the provenance recorder. It accepts the same flag names,
but **its `--output` is a new directory**. It creates that directory, copies
and hashes `verify_f.py` before execution, invokes the exact frozen copy,
and saves raw stdout/stderr and the actual subprocess exit status. It
refuses to reuse an existing directory. The checker must be beside the
recorder under the exact filename `verify_f.py`.

The proof filename is fixed to
`CRIM4_Q_ORIGINAL_D3_A_D2_REPLY_TWO.md`; `--proof-dir` names the directory
containing it. It can be a flat final `research/` directory. The script
does not expect author or reviewer directories and does not consume them.

## Recommended one-time root replay

Use the recorder unchanged with a fresh output directory:

```sh
python3 /workspace/scratch/bd9537b63cd9/u2_fresh/run_frozen_f.py \
  --repo /workspace/scratch/41e6a1a96562/open-math-research \
  --proof-dir /workspace/scratch/bd9537b63cd9/u2_draft \
  --output /workspace/scratch/bd9537b63cd9/u2_root_fresh_replay
```

Expected results: actual return code 0, 73 passed per-assertion checks,
empty stderr, the same fixed source and proof hashes, and identical
mathematical observations. Retain the replay's raw artifacts separately;
do not replace `run_001`.

If all three files are copied flat into a different directory, invoke its
`run_frozen_f.py`, pass that directory as `--proof-dir`, and use a new
output-directory path. Source `git show` still uses the fixed commit
`6154612f14970fc488489487e0212fc006cff3ec`, independently of checkout HEAD.

## Fields expected to vary between honest runs

`evidence.json` is an observation document with execution metadata. Its
whole-file hash is not expected to match a replay because these fields vary:

- `started_utc` and `finished_utc`.
- `argv` (interpreter, snapshot, repository, proof and result paths).
- `program.path`; `program.sha256` and `program.bytes` should remain fixed.
- `locations.repo`, `locations.proof_dir`, and `locations.output` when the
  corresponding paths change.
- The repository-path element in each `pinned_sources[].git_argv` when
  replaying from another checkout.

With unchanged proof, pin and program, all other evidence fields are
deterministic. In particular, `checks`, all 45 collision records, ten EE
profiles, four edges, actual F1 conjugacy, old source hashes, contract
substitutions, induction data, residual lists, accepted scope, and explicit
limitations should be identical. The last stdout line contains the result
file path and hash and therefore changes. The preceding 73 per-assertion
stdout lines remain identical.

`pre_execution.json` and `execution.json` deliberately contain changing
paths and timestamps. The following values also vary as a consequence:

- `pre_execution.snapshot_written_utc`, `cwd`, both argv arrays, and source
  and snapshot paths.
- `actual_started_utc`, `actual_finished_utc`, and `actual_argv`.
- Hashes of `pre_execution.json`, `evidence.json`, and `stdout.txt` in
  `artifact_hashes`, and `actual_stdout_sha256`.
- The whole-file hash of `execution.json` itself.

The before/after checker snapshots, recorder snapshot and proof snapshot
must retain their fixed hashes. Raw stderr is expected to stay empty with
SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
The actual return code, source-unchanged flags, evidence check count and
passed/failed outcomes should remain unchanged.

## Immutable version/run binding

The delivered checker hash is
`b149e85d7d6cc1e8fb00c3b81ee45b2ba14f2d55db089bd176c9605131cb8a17`.
Its sole Verifier run is `run_001`. The recorder hash is
`d21d6356afe0c29a232e964cd814c27905ac0e2f87b9e8b959ac19cf50dd931a`.
Neither script was revised after this successful run. If a later actor
changes either script, that is a new version and requires its own preserved
snapshot and new run directory; the original run cannot be relabeled.
