# Reproduce ROUND48 evidence

Use the research branch `narayanan-01-20261201` and its actual final SHA.
The main arbitrary-n conjecture remains open. None of these finite checks
proves the all-q analytical theorem in ROUND48.

## Lean and exact published statement checks

With the repository's pinned Lean 4.36.0/mathlib dependencies available,
run from the repository root. Supply a NEW output directory; the validation
runner refuses an existing directory.

```sh
python3 audit/narayanan01/round48/run_local_validation.py /tmp/narayanan48-new-local-run
```

This builds all six research targets, runs notation checks, prints the actual
public declarations and checks all 34 standard-axiom closures. It stores each
command, timestamp, exit status, full stdout/stderr and source hashes.
The source gate requires the exact reviewed new module, not merely a theorem name.

To compile the independently written wrapper against a normal fresh Lake build:

```sh
lake build Narayanan48MatchingConflicts
lake env lean audit/narayanan01/round48/fresh_lean/source/R48FreshPublicWrapper.lean
```

The archived independent execution went further: it removed the repository
project object directory, separately compiled public R47/new R48 into its own
empty object directory, compiled the wrapper, then recorded actual --deps output.
Its original command arrays, dependency paths and object hashes are in
`fresh_lean/EXECUTION_RECEIPT.json`; those historical runners preserve their
original execution paths. No compiled binary needs to be committed.

## Three named finite controls, no parameter sweep

Run the unchanged independent verifier in a fresh output directory:

```sh
python3 audit/narayanan01/round48/fresh_control/verify_r48.py --out /tmp/narayanan48-new-control-run
```

The verifier uses standard-library Fraction arithmetic. Its --out option creates
or reuses the supplied directory and writes the named output files, so choose
a fresh directory to preserve prior records. It runs ONLY A(q=2), B(q=6) and
C(q=4), with full actual tours/directions, original selectors, all original K
gates and every complete W. No expected-answer assertions occur in the script.

The seven ledgers and three mathematical summaries reproduce byte-for-byte.
Aggregate metadata records the verifier's absolute path, so that metadata may
differ in a different checkout. Root actually reproduced all 10 mathematical
files from this archived public path; see public_reproduction.json.

## Lossless archive and final byte seal

```sh
python3 audit/narayanan01/round48/fresh_control/archive_bundle.py verify audit/narayanan01/round48/fresh_control
```

This checks the original full-result hash, all seven unchanged gzip ledgers,
byte-exact reconstruction of all three individual summaries, and the frozen
finite-delivery manifest. It does not run new numerical cases.

The completed evidence continuation includes `SHA256SUMS.txt` and `verify_seal.py`.
Run:

```sh
python3 audit/narayanan01/round48/verify_seal.py
```

The seal checks exact bytes, archive mappings and real stored CI-record structure.
It also verifies the old R47 seal against its published initial commit, because
live HANDOFF/status/Lake files have correctly advanced. It never rewrites an old
seal or treats a historical seal as a current all-file checksum.

The five archived remote CI runs all tested proof commit
`996759fae6725787a2d20fda1f70c431d61598a0`. Their complete decoded logs are
losslessly compressed in `remote_ci/`, with actual run/job/step results and
raw/compressed byte hashes in its manifest. The final evidence continuation
keeps the tested mathematical manuscript, Lean sources and workflows unchanged.

The analytical proof, finite ledger, local compilation, independent object
compilation and actual remote CI are separate evidence categories. In particular,
the local matching module is not the graph-level flow or permanent conjecture.
