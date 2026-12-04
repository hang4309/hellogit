# ROUND45 fresh independent named-control verification

## Scope and independence

This verifier reconstructed the graph, original R21 I relation and qualification, and full-row normalization directly from R21, R25 §§2–3, R36 §§2–3, R44 §7, and the R45 checkpoint §§2–3. No author script, earlier audit output, or other verifier draft was read. The repository was not modified. This certifies the exact controls below and the stated symbolic witness; it is not graph-order enumeration or a proof of the full graph-level rerouting theorem. No Lean or CI was executed.

The independent calculation was executed **three times**: the original two executions and one final portability rerun. All three observed process exit codes were **0**. The final rerun changed only output-directory plumbing and confirmed that the results, summary, and block ledger are byte-for-byte identical to the prior raw files. Local repository HEAD observed before the calculation was `eace4a2ad1882f496ea6b1943094408e17736841`.

The portable entrypoint is `python r45_fresh_verify.py [output_dir]`; omitting the directory writes to the current directory, and the script creates the chosen directory. The immediately preceding script SHA-256 is preserved in `r45_fresh_portability_provenance.json`. The third run has directly captured `r45_fresh_run3.stdout.txt`, `r45_fresh_run3.stderr.txt`, and `r45_fresh_run3.status.json` with actual start/end timestamps and exit code. The first two runs have observed exit statuses and combined output in the conversation tool responses, but no separately saved direct stdout/stderr/status files; no old stdout was reconstructed.

For each source channel Q, the script counts all roots, matching pairs, the two legal attachment patterns, and both actual output directions. Its exact degree is

`D_Q = 2 sum_(root v,pair ab) [F(qprev,a)F(qnext,b) + F(qprev,b)F(qnext,a)]`.

It computes original `K` using the positive-part missing-edge formula and computes `W` from every channel's actual degree and beta. Targets and sources identify cycle rotation but retain reversal. Inverse rows are deduplicated as actual directed cycle families and unordered matching pairs. The four satellite channels have actual degree zero and positive-part K contribution zero, but are included in the calculation.

## Primary N=56 column

The graph has q=388 ordinary vertices and 419 total vertices. The target root is 2; its matching is `{01,34,(11,12)}`. Its mixed C56 is

`(5,6,13..28,7,8,29..45,9,10,46..62)`.

The six other C56s are the consecutive blocks 63..118 through 343..398. Satellites are 399..403, 404..408, 409..413, 414..418, with their first vertices bridged to 0. Every channel inverse has beta=1/784.

The complete original-qualified inverse ledger is:

| Target channel | Directions | Missing count r | Full degree D | Original K | Complete W |
|---|---:|---:|---:|---:|---:|
| Mixed | 70 | 20 | 800 | 50/49 | 50/49 |
| Mixed | 12 | 20 | 804 | 50/49 | 201/196 |
| Mixed, blocks 56 or 78 | 4 | 23 | 788 | 197/196 | 197/196 |
| Mixed, block 9-10 | 2 | 24 | 784 | 1 | 1 |
| Six ordinary channels together | 672 | 2 | 872 | 109/98 | 109/98 |

All 760 usable directions qualify. The mixed channel has 44 usable blocks; each ordinary channel has 56. In particular, the adjacent block (14,15), with either old direction, gives a concrete full-row `W>K` example: K=50/49 and W=201/196. No global W=K shortcut was used.

Because beta/W=1/D here, the full baseline is

`H = 672/872 + 70/800 + 12/804 + 4/788 + 2/784`

`  = 4966826563/5639668720`.

The exact R44 ledger is

`S0 = 3/98`, `SK = 0`, `SW = 500199237/5639668720`,

and `H + S0 + SK + SW = 1`.

## All twelve selected-row pool columns

Each of the six selected actual old directions has exactly four pool columns, all at root 2. The two directions for a given branch pair share those four columns, giving twelve distinct actual pools altogether. The results file stores a mixed-cycle descriptor for each pool and references the common six ordinary cycles and satellites; it does not repeat whole source covers.

For each B or C pool the complete inverse-degree multiplicities are

`672 x 864; 2 x 804; 2 x 800; 84 x 788; 2 x 794; 6 x 796`.

For each D pool they are

`672 x 864; 4 x 804; 84 x 784; 8 x 792`.

These are 768 qualified directions per pool. The mixed channel has 48 usable blocks and each ordinary channel has 56. All original K gates pass, while **eight actual directions in every pool have W>K**. For B/C those are two rows with (K,W)=(197/196,397/392) and six with (197/196,199/196); for D they are eight rows with (K,W)=(1,99/98).

| Pool class | H | S0 | SK | SW |
|---|---|---|---|---|
| B or C | 3376370446973/3753938149200 | 1/49 | 0 | 14746879259923/183942969310800 |
| D | 55717/61908 | 1/49 | 0 | 34493/433356 |

With the approved new mass h=2/3, the exact overload and withdrawal ratio are

| Class | delta=(H+2/3-1)+ | lambda=delta/H |
|---|---|---|
| B/C | 2125057730573/3753938149200 | 2125057730573/3376370446973 |
| D | 35081/61908 | 35081/55717 |

All overloads are strictly positive. With full proportional withdrawal, each pool's final load is exactly one.

For each selected B/C old direction, total loss is `4 lambda_B/788 = lambda_B/197`; for each selected D direction it is `4 lambda_D/784 = lambda_D/196`. Aggregating all four losses before restoration and dividing equally over its four distinct legal outside-A exits gives increment `lambda_B/788` or `lambda_D/784` per exit. Each affected old row remains exactly one.

Exactly these six actual old directions can increment the named repair column: its only adjacent whole-branch blocks are 56, 78 and 9-10. No 58 block occurs. Any designated dual-root-2 exit borrows 01 or 34, whereas the named target retains both pairs, so such a dual row cannot contribute here. All other qualified inverse directions remain in H once. The script independently verifies that the repair ancestors with an active pool are precisely these six rows.

Thus the complete restoration into this one actual column is

`Delta = 4 lambda_B/788 + 2 lambda_D/784`

`      = 69747472872240832833/14527474034949042156584`.

Its complete final slack is

`1-H-Delta = 121482237703045448675086647/1060941428772328548695329520`

`          ≈ 0.11450418883502265 > 0`.

This calculation includes the full old baseline, unchanged qualified ancestors, and all selected restoring rows at the common target.

## Literal q=8 controls

| Row | Main-channel root degrees in listed Q order | Original K | Complete W | Root-6 B pools | Root-8 X pools |
|---|---|---:|---:|---:|---:|
| Q=(6,11,8,12,13), M={01,23,45,(14,15)}, E={(7,16,9,10,17,18)} | 16,4,16,8,8 | 2 | 13/6 | 4 | 4 |
| Q=(6,11,8,7,12,13,14), M={01,23,45,(9,15)}, E={(10,16,17,18)} | 16,0,4,6,4,16,6 | 18/13 | 3/2 | 4 | 2 |

The main-channel missing counts are respectively 8 and 16; both actual degrees are 52. All satellite contributions are zero. Neither row has an active pool at roots 1,2,3. The new allocation consequently withdraws **zero** from both actual rows; every original normalized edge retains its full baseline and each row retains mass one. This does not prove the unproved uniform seven-root allocation.

## Symbolic witness for every even N>=56

Take the same mixed C_N arrangement with at least three ordinary vertices in each gap, six ordinary C_N channels, and q=7N-4. For the three selected whole-branch blocks, the original missing counts remain r=23,23,24. The source odd cycle has length N-1, the matching has four pairs, and

`A = 7N/[2(N-1)]`, `beta = 1/(14N)`,

`K = (8N-8-2r)/(7N)`.

Thus the selected original K gates hold for all N>=56. Gap spacing makes every two weak vertices avoid distance two in the selected old odd cycle, so no two missing attachments overlap in the degree loss. Consequently `D=16(N-1)-4r` and `W=K` for these selected rows only.

In each of their active pools, every inverse from one of the six ordinary C_N channels has only r=4 missing cross edges, and

`K=W=8(N-2)/(7N) >= 1`, `f=1/[16(N-2)]`.

Those six channels alone supply

`H >= 6(2N)/[16(N-2)] = 3N/[4(N-2)] > 3/4 > 1/3`.

Therefore `delta=H-1/3>0` at h=2/3. This proves nonvacuous positive withdrawal for the symbolic witness; it makes no claim to establish the separate graph-level common-target inequality.

## Artifacts

- `r45_fresh_verify.py`: standalone independent reconstruction.
- `r45_fresh_results.json`: complete column summaries, all twelve compact pool descriptors, selected actual-row losses and restoration, and literal controls.
- `r45_fresh_summary.json`: smaller exact histogram summary.
- `r45_fresh_block_ledger.jsonl`: 4,988 block records, each representing two reversed old directions, reconstructible from target/channel/block and the common templates. The records cover 9,976 actual direction incidences across the repair and twelve pool columns.
- `r45_fresh_manifest.json`: artifact/input SHA-256 hashes and all three observed execution statuses.
- `r45_fresh_portability_provenance.json`: previous and portable script hashes, change scope, and prior raw-result hashes.
- `r45_fresh_run3.stdout.txt`, `r45_fresh_run3.stderr.txt`, `r45_fresh_run3.status.json`: directly captured final execution output and process metadata.
