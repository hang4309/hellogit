# Portable independent review evidence

## Mathematical outcome

All five hash-bound manuscripts were independently reviewed. No P0 or
P1 mathematical defect was found in their stated scopes. The four
obstruction notes establish their exact support values and reject named
candidate replies. The even-gap note additionally proves the genuine
value-two reply family and closes **O-local D6 and M78**.

The resulting six noncentral O residuals are
`D2,D8,M12,M23,M67,M89`. The separately qualified central condition
remains at a general parameter. O=2 and original D4 are not proved.
Original-parent closed counts remain 13/18 at odd d>=5 and 12/18
at d=3. The detailed verdicts are in the five REVIEW files.

## I/O portability only

Every standalone review script accepts:

```text
--repo PATH
--manuscript PATH
--output-dir PATH
```

The middle and even scripts additionally accept `--companion PATH`.
The middle script also accepts `--companion-review PATH`, pointing to
the exact historical independent four-zero review identified by its
unchanged hash. It is included as
`historical_before_portable/REVIEW_FOUR_ZERO.md`.

Defaults retain the original scratch paths, but passing all arguments
removes dependence on those paths. The mathematical input identity
guards are unchanged: `--repo` must point to a checkout at accepted
commit `72d33fcc7e748547fafff40c010b604be76cd7a2`, and every manuscript
or companion must retain the exact frozen bytes. A later repository HEAD
is not a substitute for this accepted-source checkout.

Only argument parsing, path assignment and output-directory creation
were changed. `portable_io_changes.diff` records the complete edits.
`portability_assertion_preservation.json` compares the before/after
ASTs: all **227 assertions** and all **92 function definitions** are
identical. These counts are code-preservation observations, not empirical
mathematical success rates.

## Standalone invocations from another location

The paths below are placeholders for actual local paths. No common
environment variable is repurposed.

```sh
python /path/to/reviewer/independent_review.py --repo /path/to/pinned-checkout --manuscript /path/to/CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md --output-dir /path/to/output/terminal

python /path/to/reviewer/four_zero_review.py --repo /path/to/pinned-checkout --manuscript /path/to/CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md --output-dir /path/to/output/four_zero

python /path/to/reviewer/middle_review.py --repo /path/to/pinned-checkout --manuscript /path/to/CRIM4_Q_O_D6_MIDDLE_REPLY_OBSTRUCTION.md --companion /path/to/CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md --companion-review /path/to/reviewer/historical_before_portable/REVIEW_FOUR_ZERO.md --output-dir /path/to/output/middle

python /path/to/reviewer/first_decrement_review.py --repo /path/to/pinned-checkout --manuscript /path/to/CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md --output-dir /path/to/output/first_decrement

python /path/to/reviewer/even_reply_review.py --repo /path/to/pinned-checkout --manuscript /path/to/CRIM4_Q_O_EVEN_GAP_REPLY.md --companion /path/to/CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md --output-dir /path/to/output/even
```

## Actual explicit-path executions

All five commands were actually executed again after the I/O revision.
Each finished with exit code zero, and each output JSON was byte-for-byte
identical to its pre-portability version.

| Run | Complete tables / raw / distinct / pair comparisons | Real exit code | Observation SHA-256 |
|---|---|---:|---|
| terminal | 6 / 63 / 44 / 166 | 0 | `07195964ec7c2f1e44239a856c130ceee3b016076a7f0dc31d3961742c1ce0bf` |
| four_zero | 4 / 42 / 28 / 86 | 0 | `1248623d065d7475adb6d4b2d4af96a4f9ef9f0e13ab7fb462b7f8dd3587607c` |
| middle | 2 / 26 / 18 / 73 | 0 | `3010a498e1a7d684a1d6cb61dcc64521ba22393f402157de026e6aa1b4dbe4a4` |
| first_decrement | 11 / 96 / 48 / 92 | 0 | `d4df8a79d44167347a52f81b56da930acea6575f80838cf1b692713c674da880` |
| even | 7 / 68 / 48 / 152 | 0 | `64fbbce9109bfdd5492b6925f2bbc81ee5417bff73327aa063383bd5c903edd4` |

These are symbolic table-accounting totals, not parameter samples,
independent holdout cases, SG evaluations, or theorem-certification rates.

For each run, `portable_runs/<name>/` contains:

- `execution.json`: real argv, cwd, start/end timestamps, exit code,
  script/manuscript hashes and stream hashes;
- `stdout.txt` and `stderr.txt`: captured streams without editing;
- `exit_code.txt`: the actual process exit code;
- `observations/`: the newly generated independent observation file.

`portable_runs/executions.json` is the combined execution index.
`run_portable_reviews.py` is the runner used to capture those files and
to compare assertion/function ASTs. It is an orchestration script and
does not contain a mathematical SG evaluator.

## Final standalone script hashes

| Script | SHA-256 |
|---|---|
| `independent_review.py` | `2f5b8ad8cb636a25087f1a9f1184fb2ec1660ff7c4e7b7fafc2d44e912550d47` |
| `four_zero_review.py` | `f56878b1cc7288e27cfb8d83d6df7ef50cf6503aeeb12357887362670805eba8` |
| `middle_review.py` | `a6a01c7affea25e58a76e445383ebf0dfa6a7a70e756361350bf5b7eb3820252` |
| `first_decrement_review.py` | `9e5c69b01def18165134236b0d127ee31a51470f007b2a372dde1336ac02a6c9` |
| `even_reply_review.py` | `7641853b29c1d5c1646b492316adb061463613a472c1a2b2a7b34a01ec0c778f` |

The full final tree is sealed by `SHA256SUMS.txt`. Its own hash is
reported separately at handoff. The original pre-portability files and
their hashes are preserved under `historical_before_portable/`; the
earlier middle-parser development failure remains explicitly documented
in both historical and final middle review reports.

No frozen mathematical manuscript, accepted repository file, or remote
object was changed in this portability pass.
