# Fresh independent numerical verification: the one N = 52 control

## Verdict

**EXACT MATCH.** The independent implementation agrees with the supplied implementation evidence on all 12 physical actual directed columns, every exact rational H/S0/SK/SW ledger, every per-even-circle ledger, every pool withdrawal fraction, the two pool types’ loss combined once per actual selected old row, and the shared increments on the four common exit columns. The comparison completed 553 checks with zero failures.

This is finite corroboration of the one specified N = 52 input. It is not a graph-family proof, an unrestricted Hall proof, or a max-flow computation. No size sweep was performed.

## Independence and freeze order

- Only the task’s public graph and column specification and the original ROUND21, ROUND25, and ROUND36 definition files were used to build the independent verifier.
- Input and independent source were frozen at 2026-12-04T09:50:33.936299+00:00, before execution.
- The independent run began at 09:50:38.253223 UTC and finished at 09:50:43.383363 UTC; elapsed time was 5.130163759 seconds, exit code 0, and stderr was empty.
- Independent numerical outputs were frozen at 2026-12-04T09:51:12.743508+00:00, before reading supplied R50 evidence.
- Only after this freeze were supplied `control_N52/columns.json`, `summary.json`, and `receipt.json` read for comparison. Other receipt-listed files and `witness/control.py` were read only as bytes to verify their hashes. The R50 manuscript, implementation source text, and reviewer calculations were not used.
- The original independent source and numeric files remained byte-for-byte equal to their precomparison freeze throughout comparison.

## Exact independent construction and accounting

The graph has q = 254 ordinary vertices 11 through 264; Z is 219 through 264; the four directed pure C52s occupy 11 through 218; four directed C5 satellites occupy 265 through 284. There are 285 vertices. The core has exactly the 18 specified F-edges and no edge 04.

Each of the 12 columns contains five actual directed even circles of length 52. Each actual circle contributes 52 adjacent two-vertex blocks and both reconstructed old odd directions. Therefore each column has 520 formal inverse slots, and the control has 6,240 slots. The verifier checks literal F edges, reconstructs full physical source identities, and confirms every legal inverse through a separately coded forward I operation. Every actual source-target edge is counted once.

For each legal reconstructed predecessor, the verifier applies the original ROUND21 K >= 1 gate. It enumerates the complete original I row over every old odd channel, every release root, every matching pair, both attachment patterns, and both output directions. Actual outputs are deduplicated before W is formed. Reversal invariance is used only to cache numerical row calculations; the two actual row identities remain distinct.

With A = Phi(E_t), a formal inverse using R has weight 1/[4(|R|-1)A]. In this control every such inverse weight is 1/520. H is the sum of qualified weights divided by complete W; S0 is the lost formal weight from literal illegality; SK is the lost legal weight from failure of the original K gate; SW is the qualified raw-to-normalized reduction. Every column satisfies H + S0 + SK + SW = 1 exactly.

The run encountered 6,084 legal source-target edges, 6,060 qualified edges, and 5,528 distinct legal actual predecessor rows across these columns. Each of the four pure C52 inverse choices contributes H = 26/151 in every column, for total pure-circle load 104/151. These retained-circle ancestors are included in every ledger below.

## Column ledgers

Each pair of labels below consists of two distinct columns whose new even circles have opposite directions. The comparison matched full directed physical identities before comparing numbers; it did not identify a column merely by its label or by its numerical ledger.

| Actual supplied labels | Legal slots per column | Qualified slots per column | H | S0 | SK | SW | rho |
| --- | ---: | ---: | --- | --- | --- | --- | --- |
| T10_0, T10_1 | 506 | 506 | 423103722408937/493787490175980 | 7/260 | 0 | 28694744592691/246893745087990 | 1 |
| T10_2, T10_3 | 508 | 508 | 849850600849259/987574980351960 | 3/130 | 0 | 22986837529685/197514996070392 | 1 |
| V10_0, V10_1 | 508 | 508 | 2153852006789/2502721000260 | 3/130 | 0 | 58222778693/500544200052 | 902491506659/2153852006789 |
| V10_2, V10_3 | 506 | 506 | 107231084551/125136050013 | 7/260 | 0 | 290718359233/2502721000260 | 89326119089/214462169102 |
| exit79_0, exit79_1 | 506 | 500 | 3157625667/3719718145 | 7/260 | 3/260 | 838052791/7439436290 | 0 |
| exit79_2, exit79_3 | 508 | 502 | 76121172203/89273235480 | 3/130 | 3/260 | 2012367179/17854647096 | 0 |

For T columns h = 1 and rho = 1. For V columns h = 1/2 and rho = (H-1/2)/H. Every pool column has post-withdrawal load (1-rho)H+h = 1. Each exit has h = 0 and rho = 0.

## The selected old rows and shared exits

Both actual directions of the specified Q have r_G = 23 in their main odd channel, K = 1, W = 1, full I degree 520, and current edge weight f = beta = 1/520. Their satellite odd channels have no legal output and no positive K contribution.

The two pool types use one combined loss account per actual old row:

| Quantity per actual selected old direction | Exact value |
| --- | --- |
| Loss to the four T columns | 1/130 |
| Loss to the four V columns | 385945526972737067545439/120099141058172788208704280 |
| Combined loss ell = T loss + V loss | 261957014714813241522479/24019828211634557641740856 |
| Increment sent by that direction to each exit, ell/4 | 261957014714813241522479/96079312846538230566963424 |
| Increment from both actual directions at each physical exit, 2(ell/4) | 261957014714813241522479/48039656423269115283481712 |

The supplied summary’s `per_exit_increment` is the contribution of one actual old direction. Each exit column’s `increment` includes both directions. These are consistent and were checked separately; no exit capacity is duplicated by pool origin.

| Physical common exits | Full baseline H | Combined increment from both selected directions | Final load |
| --- | --- | --- | --- |
| exit79_0, exit79_1 | 3157625667/3719718145 | 261957014714813241522479/48039656423269115283481712 | 11743512185909284406329328269075643/13745690898246148333697210992466480 |
| exit79_2, exit79_3 | 76121172203/89273235480 | 261957014714813241522479/48039656423269115283481712 | 35386737590662468540961816750323139/41237072694738445001091632977399440 |

All four final exit loads are strictly below one. This verifies the stated selected-row accounting on these four actual columns. The finite check does not establish an all-row or all-graph augmentation theorem.

## Evidence integrity and artifacts

The supplied receipt’s implementation SHA256 equals the actual SHA256 of `witness/control.py`:

`c92aa680289c3971e81db0373be54647396ea5a774aea96cb0714f779097880e`

All six files listed by the supplied receipt also match their recorded SHA256 and byte counts. Both the independent and comparison runs returned exit code zero and empty stderr.

- `input.json`: exact input specification.
- `independent_verify.py`: frozen independent verifier.
- `freeze_before_execution.json`: input/source freeze and hashes of the three allowed definition files.
- `run_receipt.json`, `run.stdout`, `run.stderr`: actual independent command, timing, exit code, and logs.
- `independent_columns.json`: full physical columns and all 6,240 inverse slots with status, K, W, and normalized weights.
- `independent_rows.json`: full physical identities and complete per-channel ledgers for the 5,528 distinct legal predecessors.
- `independent_summary.json`: graph layout, selected actual rows, combined losses, and checks.
- `freeze_before_comparison.json`: independent result hashes frozen before any evidence access.
- `compare_frozen_results.py`, `comparison.json`: exact comparison logic, 553-check result, and full physical identity mapping.
- `comparison_receipt.json`, `comparison.stdout`, `comparison.stderr`: actual comparison command, timing, exit code, and logs.

No supplied source, manuscript, or witness output was changed. All artifacts written for this verification are confined to `audit/narayanan01/round50/fresh_numeric/`. No commit or push was performed.

## Lossless publication archives

After the independent mathematical run and exact comparison, deterministic gzip copies were made for the two large frozen JSON outputs. Both original local files remain unchanged. The original freeze manifests continue to bind the uncompressed bytes and their original SHA256 values.

| Original frozen file | Original bytes | Published gzip file | Gzip bytes |
| --- | ---: | --- | ---: |
| `independent_rows.json` | 31,816,671 | `independent_rows.json.gz` | 737,451 |
| `independent_columns.json` | 2,677,303 | `independent_columns.json.gz` | 311,796 |

The gzip headers use mtime 0 and an empty filename, with compression level 9. A second independent encoding produced identical gzip bytes. Each archived file was then actually decompressed and compared byte for byte with its original; both comparisons succeeded, and both original hashes still equal the precomparison freeze. `archive_mapping.json` records original paths, original hashes, original byte counts, gzip paths, gzip hashes, compressed sizes, and these verification results. `archive_frozen.py` and its actual receipt/stdout/stderr preserve the archival procedure.

The public gzip artifacts therefore restore the complete original frozen data without loss. In a fresh checkout, from this directory, restore them with:

```sh
gzip -dk independent_rows.json.gz independent_columns.json.gz
```

The only raw output files recommended for exclusion from Git are `independent_rows.json` and `independent_columns.json`. Their gzip files, all other scripts, results, comparison records, and old freeze manifests remain public evidence. This packaging step did not repeat or modify the mathematical control.
