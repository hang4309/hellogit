# Independent O-D2 review package

This package contains the independent review of six frozen
mathematical manuscripts against accepted repository pin
`ad41ccec394051a4014da064dd8f3180041d728f`.

Read `REVIEW_SUMMARY.md` for the final decision and separate
proof-object accounting. The six individual review reports explain
the exact accepted scope. `REVIEW_MAIN_ORIGINAL.md` records the one
historical advisory naming defect and its author-supplied correction.

## Portable replay

From any working directory, run:

```sh
python /path/to/reviewer_od2/review_all.py \
  --repo /path/to/open-math-research \
  --proof-dir /path/to/reviewer_od2/frozen_proofs_final \
  --output-dir /path/to/a/new/reviewer_replay_output
```

The output directory must not already exist. The repository needs
the accepted commit object. Its working-tree contents and HEAD are
not mathematical inputs: every old source is read by
`git show ad41ccec394051a4014da064dd8f3180041d728f:research/NAME`.
The replay does not modify the repository.

The driver runs the independent checker once per frozen manuscript,
with exact hash verification before mathematical text is inspected.
Each mathematical execution retains its own preexecution script
snapshot, exact command, UTC timestamps, real exit code, raw stdout
and raw stderr, and detailed observations. No old mathematical
program is executed. The only old Python information used is literal
DFA assignment data parsed through AST.

One manuscript can also be replayed through `capture_run.py` and
`review_od2.py`, with `--scope` equal to `short`, `left`, `right`,
`terminal`, `central`, or `main`. The six-file frozen directory is
needed for scopes with companion premises. The final `main` scope
requires the corrected main hash; the original main's runnable
snapshot and frozen original remain in the historical run package.

## Evidence organization

- `frozen_proofs_final/`: the final six exact mathematical inputs.
- `frozen_proofs/`: retained earlier inputs, including the original
  main manuscript before its naming correction.
- `final_replay/`: successful portable replay of the final script
  and final inputs, with six actual mathematical executions.
- `runs/`: initial independent executions, handoff/source reads,
  original main review and the exact author-revision delta check.
- `SOURCES_HASH_LEDGER.json`: every old mathematical source used,
  fixed to the accepted pin with exact byte hashes.
- `EXECUTION_LEDGER.json`: the actual runs, exit codes, script and
  raw-stream bindings, including retained historical executions.
- `SHA256SUMS`: relative-path seal of the complete delivered package,
  excluding only the seal file itself.

Source-read stdout is retained once as source bytes, rather than
duplicating every old document in two stream encodings. Mathematical
execution streams and full mathematical observations are preserved.
No real failed run is discarded; in this assignment no captured
review execution failed. A mathematical run exiting zero does not
erase an advisory prose finding: the original main's P2 remains in
its history and is resolved only by the separately checked revision.

## Verify the seal

```sh
python /path/to/reviewer_od2/verify_seal.py --root /path/to/reviewer_od2
```

This command checks every listed file and rejects missing, modified,
or unexpected files. It is a structure/hash check, not a replacement
for the independent mathematical review or a fresh-context Verifier.
Keep replay output outside a sealed copy of this package.
