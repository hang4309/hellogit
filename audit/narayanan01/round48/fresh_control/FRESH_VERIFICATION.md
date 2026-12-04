# ROUND48 fresh-context verification: three named finite controls

## Scope and independence

This report verifies only the public named controls A (`q=2`), B (`q=6`), and C (`q=4`). It does not certify an all-parameter construction, a common flow for every graph in the carrier family, or the arbitrary-`n` Narayanan conjecture.

The fixed conjecture remains `per(I + Adj(G)) >= H(G)` for arbitrary `n >= 1` and simple undirected `G`, with `H` counting directed Hamilton vertex orderings, reversal separately, without a closing-edge requirement; `F` is the complement of `G`.

The repository was read-only. Its initial HEAD was verified as `193f84e458e65ea3d7d5cbf7a4412cb7c494f8d3`. No repository file was changed, and no commit, push, issue write, or Lean/Lake/CI run was performed.

The verifier read the original R21/R25/R36 definitions and public exact R44–R47 Lean contracts. It did not read or import prior verifier scripts, prior round evidence, new ROUND48 drafts, or another agent's calculations. The public meanings of `H,S0,SK,SW` were confirmed before execution without expected numerical values.

The verifier uses only Python standard-library modules and exact `Fraction` arithmetic. No expected numerical answers occur in its assertions. Assertions check source coverage, actual adjacency, original source domains, operation identity uniqueness, inverse reconstruction, the original `K <= W` relation, exact column decomposition, and candidate row balance.

## Frozen executable and execution

The executable was frozen and its SHA256 communicated before its first run:

`verify_r48.py`

`f4be9b5c82f5063b449de0d28ac7570105ea2a931095ab3d3db4ec9c45d00d45`

It ran once, without subsequent edits, using:

```sh
python /workspace/scratch/b2c15bdc70ea/r48_fresh/verify_r48.py --out /workspace/scratch/b2c15bdc70ea/r48_fresh/run1
```

The observed exit code was zero. The run enumerates only the three specified controls, not a range of parameters or graph orders. Long-cycle rotations are identified, reversals are separate, two-cycles have one orientation, and cycle families are unlabelled.

## Control A: complete original ROUND25 source domain at q=2

The graph has 33 vertices. The induced-cycle reconstruction found the following seven core odd supports of length at least five, in addition to the four satellite C5 supports. The table gives one direction of each undirected core cycle; its reverse is separately included in the source ledger.

Every residual includes ordinary vertices `11,12`, their edge, and their edges to every retained core vertex. The residual-edge column below lists the additional edges among retained core vertices. The JSON summary records every residual edge explicitly.

| Canonical core cycle | Retained core vertices | Residual core edges | Actual directed residual even covers | ROUND25 groups | Actual source rows |
| --- | --- | --- | ---: | ---: | ---: |
| `(0,1,2,3,4,5,6)` | `7,8,9,10` | `78,79,9-10` | 20 C6 | 320 | 640 |
| `(0,1,2,3,4,5,8)` | `6,7,9,10` | `6-10,79,9-10` | 20 C6 | 320 | 640 |
| `(0,1,2,3,4,7,8)` | `5,6,9,10` | `56,6-10,9-10` | 20 C6 | 320 | 640 |
| `(0,1,2,3,4,9,10)` | `5,6,7,8` | `56,57,58,78` | 36 C6 | 576 | 1152 |
| `T=(0,8,7,9,10)` | `1,2,3,4,5,6` | `12,23,34,45,56` | 36 C8 + 8 C4/C4 | 704 | 1408 |
| `U=(4,5,6,10,9)` | `0,1,2,3,7,8` | `01,08,12,23,78` | 36 C8 + 8 C4/C4 | 704 | 1408 |
| `V=(5,6,10,9,7)` | `0,1,2,3,4,8` | `01,08,12,23,34` | 36 C8 + 8 C4/C4 | 704 | 1408 |
| **Total** | | | **228** | **3648** | **7296** |

The satellite supports are `(13,14,15,16,17)`, `(18,19,20,21,22)`, `(23,24,25,26,27)`, and `(28,29,30,31,32)`. Every actual satellite direction is retained. Each residual directed even cover therefore has 16 distinct retained-satellite direction contexts and two selected-core directions, giving 16 groups and 32 actual rows.

The verifier independently obtains all bridge-deleted components, enumerates every component cover allowed by the original ROUND25 rules, combines their actual orientations, and checks the complete 33-vertex cover. This full-domain enumeration agrees exactly with the seven-core-support/residual-cover reconstruction. At this control every source has exactly five odd cycles. Source counts by even spectrum are:

| Retained even spectrum | Actual source rows |
| --- | ---: |
| one C6 | 3072 |
| one C8 | 3456 |
| two C4s | 768 |

Every source's lexicographically least sorted odd support was selected from its actual family. Every deletion target was reconstructed independently from its singleton root, all matching endpoints, the induced-cycle test, the consecutive deletion matching, the retained directed cycles, and the original selector. The reconstruction returns the same group for all roots and both selected directions. Neither ambient triangles nor arbitrary residual tours were excluded.

The complete actual-source ledger has 7296 records, each including its original full source and every deletion target. The residual-cover ledger has 228 records and preserves every tour and its direction; two C4s are an unlabelled family and are not counted twice by swapping their order.

## Control B: an actual old row shared across T and V groups at q=6

Here `o1=11,...,o6=16`. For the supplied actual source, the core channel has length 11, matching size three, `r_G=23`, `A=6/11`, and edge weight `beta=1/24`.

| Channel | Original K contribution | Actual I output count | Actual I mass |
| --- | ---: | ---: | ---: |
| supplied core odd cycle | 5/3 | 60 | 5/2 |
| each of the four C5 satellites | 0 | 0 | 0 |
| **Complete row** | **5/3** | **60** | **5/2** |

Each satellite has `r_G=29`: its unique bridge meets matching vertex 0, and every other satellite-to-matching pair is a missing F edge. These channels were actually enumerated, not dropped by assumption.

The exact core output counts by root are 12 at root 10; 6 at each of `o2,o6`; 12 at each of `o3,o4,o5`; and zero at `o1,1,2,3,4`. Both cross patterns and both output directions were checked for every root and borrowed matching pair. The full ledger has 372 formal operation records, including each illegal operation's missing actual cross edges, and 60 distinct actual directed outputs. The normalized old weight on every actual output of this row is `1/60`.

At root 10:

| Borrowed matching pair | Remaining matching | Reconstructed support | Actual outcome |
| --- | --- | --- | --- |
| `08` | `56,79` | `{5,6,7,9,10}` | four distinct actual V groups |
| `56` | `08,79` | `{0,7,8,9,10}` | four distinct actual T groups |
| `79` | `08,56` | `{0,5,6,8,10}` | four actual I outputs, none a ROUND25 pool |

All eight T/V outputs pass the original full ROUND25 source-domain and selector tests. The four outputs borrowing `79` fail the induced-cycle test. Thus borrowing `08` or `56` cannot be labelled an outside-pool exit for this actual row. These conclusions follow from actual edge identities and actual directed even tours; no formal degree expression is treated as an edge.

The supplied new allocation activates T at roots 8 and 9, U at roots 6 and 10, and V at roots 6 and 9. The shared row in this control has no active pool edge under that allocation. Its eight pool memberships are real but unchanged by the candidate.

## Control C: complete receiving-column ledger at q=4

Here `o0=11,o1=12,o2=13,o3=14`. The receiving target is root 6, matching `{57,1-11}`, retained four actual C5 satellites, and the actual even tour

`R=(0,8,12,2,3,4,13,14,9,10)`.

There is exactly one actual even cycle in this target. Its normalization is `Phi(E_t)=5/9`, so every formal inverse direction has `w_R=1/20`. The root adjacency word in this actual tour order is

`(1,0,1,0,0,0,1,1,0,1)`.

All ten adjacent blocks and both old directions were examined. Three blocks are structurally usable: `08`, `9-14`, and `9-10`. These give six actual inverse directions. The other fourteen formal directions are recorded with their missing root cross edges.

| Restored block | Old core cycle, one of its two actual directions | r_G | Original K | Complete W | Actual degree | Original admission | Baseline per direction | Increment here per direction |
| --- | --- | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| `08` | `(6,12,2,3,4,13,14,9,10)` | 23 | 4/5 | 7/5 | 28 | excluded | 0 | 0 |
| `9-14` | `(6,10,0,8,12,2,3,4,13)` | 19 | 8/5 | 17/10 | 34 | qualified, unchanged | 1/34 | 0 |
| `9-10` | `(6,0,8,12,2,3,4,13,14)` | 20 | 7/5 | 9/5 | 36 | qualified, affected V6 | 1/36 | 1/18 |

Each row of this table represents both actual old directions; the complete ledger records them separately. Every old source's four satellite channels was enumerated. All have zero original K contribution and zero actual I output count. Their `r_G` is 29 for the `08` block family and 30 for the other two families. Thus the displayed W values are complete old-row values, not core-only values with omitted positive channels.

The `08` family demonstrates why `W>=1` cannot replace the original K gate: both actual directions have `W=7/5` but are excluded by `K=4/5`.

The `9-14` family contributes two unchanged qualified inverse directions. Omitting these would understate the current column load by `1/17`.

### Candidate loss and repair, charged by actual row and actual column

Each affected `9-10` old direction has four active V6 pool edges, all borrowing `1-11`. Their complete normalized loss is `4/36=1/9`, counted once per actual old row. The same-root repair relation borrowing `9-10` has exactly two actual directed outputs: the displayed target tour R and its reverse. Only one cross pattern is legal. Equal sharing gives increment `1/18` to each repair output from each old direction.

Both old directions reach the same two actual receiving targets; they do not receive separate capacities. Each receiving target therefore gets aggregate increment `1/9`.

The four active pool edges and the two repair edges are disjoint. Both repair outputs recover support `{1,5,6,7,11}`, whose induced graph is not a chordless cycle. They are outside every original ROUND25 pool, independently of the selected T/U/V list. Each affected normalized old row remains exactly one after its one combined withdrawal and equal restoration. No other actual inverse of the receiving target receives a candidate increment.

### Complete column decomposition and final residual

The exact four-part decomposition is:

| Quantity | Exact value | Included contribution |
| --- | ---: | --- |
| `H` | `35/306` | `2/34 + 2/36`, all original-K-qualified normalized inverses |
| `S0` | `7/10` | fourteen structurally unavailable formal directions |
| `SK` | `1/10` | the two actual `08` inverse directions excluded by K |
| `SW` | `131/1530` | normalization release from all four qualified directions |
| `H+S0+SK+SW` | `1` | exact identity |

The target is outside every ROUND25 pool, so it has no direct new-source allocation and no candidate withdrawal. Its aggregate selected increment is `1/9`. Consequently:

`final load = 35/306 + 1/9 = 23/102`,

`final residual = 1 - 23/102 = 79/102`.

This is a positive residual for this named receiving column, with every actual inverse included. It does not establish an all-q column bound.

## Evidence files and audit limits

The compressed ledgers contain:

| File under `run1/` | Records |
| --- | ---: |
| `control_A_full_source_ledger.jsonl.gz` | 7296 full original source rows |
| `control_A_residual_covers.jsonl.gz` | 228 actual directed residual covers |
| `control_B_full_I_operations.jsonl.gz` | 372 legal/illegal operation identities |
| `control_B_actual_targets.jsonl.gz` | 60 actual directed outputs with full pool tests |
| `control_C_full_inverse_ledger.jsonl.gz` | 20 formal inverse directions, including every actual inverse |
| `control_C_all_inverse_row_operations.jsonl.gz` | 2088 complete operation identities across the six actual inverse rows |
| `control_C_all_inverse_row_targets.jsonl.gz` | 196 actual directed outputs across those six rows |

`run1/verification_results.json` contains all three summaries and exact numerical results. Its SHA256 is `696c7a3d8a003be8c8068d66fb896b54e7e97616dfc116673ba182290cde7e00`. Per-file hashes are in `run1/SHA256SUMS.txt`; the parent manifest additionally covers this report, the frozen verifier, and the original-definition hash record.

No mismatch was found among the requested named-control reconstructions, source identities, original K qualifications, full W values, and exact candidate accounting. This verification gives no verdict on any unretrieved ROUND48 draft or any universal theorem. The arbitrary-n conjecture remains open.
