# Reproducing the one named ROUND46 control

Use the portable source. It accepts original-document and output directories and reads no earlier output. All numerical, enumeration, qualification, and recipe logic is identical to the first executed source; `r46_fresh_portability.diff` shows the only changes. Both real executions exited zero and produced byte-identical ledger and report files. The original execution, original source, original stdout/stderr, and portable execution are retained separately.

From a directory holding these scratch artifacts:

```sh
python3 r46_fresh_verify_portable.py --repo r46_fresh_inputs --output-dir r46_fresh_repeat
```

If no `--repo` is given, discovery starts at the script's own directory and walks its ancestors, checking each directory and its `open-math-research` and `repo` children for the original `research/NARAYANAN_01_ROUND21.md`. `--output-dir` always chooses an independent result location. The script hash-checks all four original documents before computing.

The frozen scratch inputs have the exact hashes recorded at the top of the ledger and in the portability provenance. For an audit archive, these four already-versioned public originals need not be duplicated: the independently hash-verified pinned Git revision `cdfa93e3cde0589fba042be0ec35ec54cb1954ef` contains their exact bytes. Extract the four explicit paths from that revision into an input root, preserve their `research/` subdirectory, then run the command with `--repo` pointing to that root. The verifier will reject any byte mismatch. The four actual pinned `git show` commands, statuses, and byte hashes are recorded in `r46_fresh_git_originals_provenance.json`.

For example, from the checked-out repository, these explicit commands extract only the four original paths:

```sh
mkdir -p /tmp/r46-originals/research
git show cdfa93e3cde0589fba042be0ec35ec54cb1954ef:research/NARAYANAN_01_ROUND21.md > /tmp/r46-originals/research/NARAYANAN_01_ROUND21.md
git show cdfa93e3cde0589fba042be0ec35ec54cb1954ef:research/NARAYANAN_01_ROUND25.md > /tmp/r46-originals/research/NARAYANAN_01_ROUND25.md
git show cdfa93e3cde0589fba042be0ec35ec54cb1954ef:research/NARAYANAN_01_ROUND36.md > /tmp/r46-originals/research/NARAYANAN_01_ROUND36.md
git show cdfa93e3cde0589fba042be0ec35ec54cb1954ef:research/NARAYANAN_01_ROUND46.md > /tmp/r46-originals/research/NARAYANAN_01_ROUND46.md
python3 /path/to/r46_fresh_verify_portable.py --repo /tmp/r46-originals --output-dir /tmp/r46-independent-output
```

Canonical mathematical artifacts are `r46_fresh_ledger.json` and `r46_fresh_report.md`; the duplicate files under `r46_fresh_portable_run/` serve only as retained rerun evidence. A permanent archive may retain a single canonical ledger/report together with both execution records, both sources, and the recorded byte-equality results.

The Lean check is independently reproducible from the command arrays, source hashes, and `LEAN_PATH` in `r46_fresh_lean_execution.json`. Its build uses separately recompiled R45 and R46 sources in a scratch module directory ahead of cached Mathlib dependencies. No repository file is modified by this verification.
