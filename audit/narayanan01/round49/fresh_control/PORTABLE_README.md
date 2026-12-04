# R49 portable independent control evidence

This package contains the complete original frozen evidence for exactly two controls: A with q=2 and B with N=62, q=5N-6. It contains no parameter sweep and the reproduction entry point has no graph-parameter options.

## Reproduce from the extracted package root

Run with Python 3.12 or another compatible Python 3 version, using only the standard library:

```sh
python3 reproduce.py --output reproduced_run
```

The output directory must not exist. The driver verifies the complete package and every original payload before running. It copies the byte-identical original frozen verifier, input, freeze receipt, historical runner and definition snapshots into the new directory, then executes the verifier there. It does not invoke git or access the original repository. Absolute historical paths retained inside original input/receipts are provenance only and are not used for this replay.

The two original controls run exactly once. The driver preserves new stdout, stderr, command, exit code, UTC timestamps, input hashes and a complete reproduction manifest. It compares every A/ and B/ result artifact, including every actual direction and unchanged H contribution, byte-for-byte against the original hashes. It compares the combined summary after removing only its elapsed runtime. New logs necessarily have new timestamps.

Read `reproduced_run/reproduction_receipt.json` for the process result and all comparison outcomes. Exit zero requires the verifier to succeed and all scientific records to reproduce exactly.

## Original evidence and lossless compression

`original_run/` contains the original script, public input, pre-execution freeze, original execution runner, all allowed definition snapshots, original stdout/stderr, exit/time manifest and all outputs. The original files have not been edited.

Every `.jsonl` ledger is stored as a `.jsonl.gz` file. The compression is lossless, and the complete original uncompressed SHA256 and byte count are recorded in `archive_mapping.json` alongside the archived filename, encoding, compressed hash and compressed length. All other original files are stored without alteration. `original_run/manifest.json` is the exact original execution manifest, so its JSONL hashes refer to the original uncompressed payloads. `package_manifest.json` separately hashes the actual archived files.

To inspect one complete ledger without altering the package:

```sh
gzip -dc original_run/B/inverse_slots.jsonl.gz
```

The canonical contexts and operation records allow every actual cycle, source, target, direction, channel, pattern and output to be reconstructed. The full unchanged qualified H ledger is retained, as are the per-slot S0, SK and SW contributions. Satellite directions for A use the explicit sixteen-context reconstruction recorded in the original README.

## Observed results and scope

The original execution completed successfully with exit 0 and empty stderr. A found eight induced long-odd supports and 9,856 actual directed R25 sources. B exhausted 620 candidate inverse slots, found 604 actual qualified directions and changed four directions. Its exact baseline was 648479588829019/771872286215940, its total increment was 1/164, and its final one-column load was 163296531789901/192968071553985, strictly below one. The original summaries and complete ledgers supply all details.

These finite controls do not constitute an all-q proof or a global Hall theorem and do not resolve the arbitrary-n symmetric 0/1 Narayanan conjecture. No new graph parameters or additional enumeration is introduced by this package.
