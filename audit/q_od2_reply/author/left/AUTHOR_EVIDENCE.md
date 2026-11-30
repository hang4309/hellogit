# Author evidence: local O-D2 obstruction and even central support

These are author records. They do not constitute independent review, fresh verification, mathematical acceptance, or publication authorization. Both mathematical files and all old positive contracts are fixed to the accepted repository input `ad41ccec394051a4014da064dd8f3180041d728f`.

## Frozen mathematical objects

| File | Bytes | SHA-256 |
|---|---:|---|
| `CRIM4_Q_O_D2_D3_REPLY_OBSTRUCTION.md` | 10,704 | `559f9a6d2c9c91f379cb48b38581c58a8b1b7b63e0e8e6128012b3601ffe0391` |
| `CRIM4_Q_O_D2_EVEN_CENTRAL_SUPPORT.md` | 15,922 | `4524fce4387efacec804437093eaf8b45012af2f8389ed60ebb807b3ed27c9be` |

The first note proves `G(1,0,0,0,0,1,d,2)=2` and hence `(1,0,0,0,0,1,d,1,1)!=2` for odd `d>=3`. It rules out the latter as a value-two response from the local O-D2 source's D3 child; it closes no O row.

The second note proves `Z_c=(1,0,1,0,0,0,c,0,0)=1` and `T_c=(1,0,1,0,0,0,c,0,1)=2` for every even `c>=2`, together with the actual fixed `E2=(1,0,1,0,0,0,2)=2`. T has one unified complete table, including its true c=2 endpoint. The proof then descends by two in its even-parameter induction. Two displayed children of `(1,0,1,0,0,1,d,0,1)` have replies to `T_(d-1)=2`, including `d=3 -> c=2`.

Neither note alone assigns an exact value to the latter source, the local O-D2 source, O, or the original parent. Any combined O-row closure belongs to a separate complete main proof and its independent acceptance.

## Actual manuscript-bound executions

There was exactly one manuscript-bound execution for each frozen mathematical object. Both exited 0; neither required a retry. Both actual stderr streams are empty. Earlier interactive one-layer explorations are indexed separately and are not represented as additional final manuscript-bound runs.

| Run directory | Actual UTC start | Actual UTC finish | Exit |
|---|---|---|---:|
| `j4_author_run01` | 2026-11-30 22:59:04.293850 | 2026-11-30 22:59:04.370146 | 0 |
| `even_t_author_run01` | 2026-11-30 23:01:31.580739 | 2026-11-30 23:01:31.670678 | 0 |

Each directory contains actual `execution.json`, `stdout.txt`, `stderr.txt`, `observations.json`, and an `executed_sources/` snapshot of its own checker and the helper. The wrapper copied those code bytes before invocation and measured the checker, helper and mathematical-file hashes before and after execution. All hashes were unchanged. Packaging subsequently reread the live files, snapshots and captured streams and checked their hashes against those recorded values.

| Actual executed code | SHA-256 |
|---|---|
| `author_check_j4.py` | `c51c2652c2ba227d371258abbe7b1153fca05c3923063148ed71120a03600d94` |
| `author_check_even_t.py` | `3eb4338ff6824e0c4f6d4604451e39cde916146c2c5fb97a9db7785e0dc07bd5` |
| `affine_author.py` | `ac873042e47aac075d7128633835adc48021dbb780bf53e9ed2bee95dc595cb2` |

The actual executable was `/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python`. Each `execution.json` preserves the complete argv, timestamps, return code and stream hashes. The mathematical SHA is hardcoded and checked by its corresponding author checker.

| Actual record | SHA-256 |
|---|---|
| `j4_author_run01/execution.json` | `1ebef1debcb54454bd0776fb0b663e308f7b48070a65b173eb1fcc59c2f88216` |
| `j4_author_run01/observations.json` | `da31e62bb29f25ef177320970531f3d0c16d0f1f06d6cded7fe09dd27bcb03bb` |
| `even_t_author_run01/execution.json` | `0719c8d9013b3dfdf83f7521a5e2617c2a7f28074e4956a8d8de7728be25a835` |
| `even_t_author_run01/observations.json` | `a00a675ee21abaf8e1dac2343d4277e244f0b1e2bbe7131bc50904e7060667bb` |

## Scope of the first run

The J4 proof uses 12 raw moves, eight distinct rows, 28 affine pairs and eight child EE profiles. Its C candidate inventory adds 14 raw moves, ten rows, 45 affine pairs and ten profiles. The total is two complete tables, 26 raw moves, 18 within-table rows, 73 affine pairs, 18 profiles, five specified edges and one complete mex argument. Three distinct old positive contracts supply four parameter-specific uses.

The measured final states are:

- J4: `[12,2,2,2,2,9,8,8]`.
- C candidate: `[14,5,5,5,5,5,12,5,5,2]`.

The C inventory does not provide a second mex claim or an exact positive C value. The previously accepted B obstruction is not part of these counts.

## Scope of the even-T run

| Object | Tables | Raw moves | Within-table rows | Affine pairs | Fixed pairs | Child EE profiles | Fixed child words |
|---|---:|---:|---:|---:|---:|---:|---:|
| Z, even c>=2 | 1 | 12 | 6 | 15 | 0 | 6 | 0 |
| Actual E2 | 1 | 10 | 6 | 0 | 15 | 0 | 6 |
| T, even c>=2 | 1 | 13 | 8 | 28 | 0 | 8 | 0 |
| Total | 3 | 35 | 20 | 43 | 15 | 14 | 6 |

There are three complete mex proofs: Z, fixed E2 and T by its actual base plus strict induction. T2 is the boundary specialization of the same complete T table and is not counted again as a fourth table. Fourteen specified edges comprise ten support replies, two C-child identifications and two applications to `T_(d-1)`.

The measured final states are:

- Z: `[2,2,2,9,2,2]`.
- Actual E2: `[2,2,8,9,2,2]`.
- T: `[5,5,5,5,12,5,5,2]`.

The Z non-P row uses an actual reply to old S=1, with the old S2 boundary imported separately. Z is not an all-P table. Both Z and T central profiles use their actual minimum exponent one; the EE identities already hold at that seed.

The actual T2 record lists every one of its eight specialized rows with its prior-input certificate: R3(2), H1, H2, Z2, CF2, CF2, E2 and DFA-zero respectively. The induction record retains source rank `(c-2)/2`, target rank `(c-4)/2`, exact rank difference one, and target parameter `c-2>=2` on the step domain `c>=4`.

Two new fixed conjugate applications are checked literally:

| Source | Source word | Exact conjugate | Conjugate word |
|---|---|---|---|
| `(1,0,0,0,0,0,2,0)` | `ENNNNNNEENN` | `(2,0,6)` | `EENNEEEEEEN` |
| `(1,0,1,0,0,0,1,0)` | `ENNENNNNENN` | `(2,4,2)` | `EENEEEENEEN` |

The third literal conjugacy check is the old accepted S2 boundary `(2,0,0,0,2,0,0) <-> (3,0,4,0)`. It is recorded as an old input, not a third newly proved boundary theorem. The positive values come from their old contracts or the complete manuscript proofs, never from a DFA rejection.

## Inputs, limitations and portability

`source_hashes.json` records the five pinned old inputs used by the J4 proof. `T_source_hashes.json` records the twelve pinned inputs used by the even-T proof. Both actual observations also include the real `git show` commands, source byte counts and SHA-256 values. The programs do not depend on current repository HEAD equalling the accepted pin, only on the exact pinned objects remaining available.

The helper is the author's own affine one-layer code copied into this new scratch directory with the new pin. No old sealed package was changed. It generates only explicitly requested named one-layer tables, solves simultaneous affine coordinate equations with exact rational arithmetic, and reads the old literal DFA transition table as inert AST data. It contains no SG evaluator, recursive game-tree expansion, parameter sweep or old-checker invocation. The record is supporting author bookkeeping, not a machine derivation of the imported positive theorems or an independent acceptance verdict.

Keep each checker adjacent to `affine_author.py`. A portable author replay uses an actual repository containing the pin and a fresh output directory:

```text
python /absolute/path/author_check_j4.py --repo /absolute/path/open-math-research --manuscript /absolute/path/CRIM4_Q_O_D2_D3_REPLY_OBSTRUCTION.md --output-dir /absolute/path/new_j4_output
python /absolute/path/author_check_even_t.py --repo /absolute/path/open-math-research --manuscript /absolute/path/CRIM4_Q_O_D2_EVEN_CENTRAL_SUPPORT.md --output-dir /absolute/path/new_even_t_output
```

These commands write observations and print actual results. They do not recreate the original capture timestamps or archival wrapper records. Independent verification must use separate code and assess the old contracts, endpoints, legal moves, conjugacies and induction, rather than count an author replay as independent acceptance.

## Preserved exploration and delivery inventory

`EXPLORATION_HISTORY.json` lists and hashes the actual early named-table and fixed-conjugate files. All remain in scratch. The first B candidate was recognized as exactly an already accepted not-two family and was abandoned without claiming a new theorem. Its old source binding is retained in that index.

All actual fixed-conjugate word records are retained in the curated package:

- `actual_T2_conjugation.json`;
- `T2_named_child_conjugations.json`;
- `T2_reply_target_conjugations.json`.

Several identities in those early records were exploratory and were not used as positive-value premises. Their files retain the original statement that the literal conjugation alone inferred no positive value. They do not add complete proof tables, new positive families or mex arguments to either mathematical manuscript.

`SHA256SUMS.txt` lists both frozen mathematical files, the three code files, two source ledgers, this evidence note, the exploration index, all three fixed-conjugate record files, and the twelve actual run/capture files. It excludes itself and the early parameterized table payloads retained only as indexed scratch history. This inventory protects byte identity; it does not decide mathematical acceptance.
