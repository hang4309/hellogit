# Independent ROUND47 finite control

This is a fresh, exact computation for one specified graph and one actual directed target. It is finite evidence, not an all-parameter theorem.

Pinned original definitions: `9bc3a099ed1c1eeab9f0569287d603d32688cc92`, ROUND21, ROUND25, ROUND36. No old verifier or R47 drafter/reviewer report is read.

## Actual graph and target

F has vertices 0..34, the prescribed four core paths, extra edges 5–8, 7–9, 6–10, clique {11,12,13,14} completely joined to 0..10, and the four directed single-bridge C5 satellites. Connectivity, all cover parts, every cycle edge, and vertex disjointness are checked literally.

The actual target has root 10, matching {{7,9},{5,11}}, directed even cycle (6,12,1,2,3,4,13,14,8,0), and the increasing cyclic directions on 15..19, 20..24, 25..29, 30..34. Rotation is identified and reversal remains distinct.

## Complete inverse inventory

| Adjacent borrowed block | Two formal directions | Actual? | Original K (each) | Full raw degrees (core; four satellites) | Whole W (each) | Normalized named edge (each) |
| --- | ---: | --- | ---: | --- | ---: | ---: |
| (0, 6) | 2 | No | — | — | — | — |
| (0, 8) | 2 | Yes | 1 | 34, 0, 0, 0, 0 | 17/10 | 1/34 |
| (1, 2) | 2 | No | — | — | — | — |
| (1, 12) | 2 | No | — | — | — | — |
| (2, 3) | 2 | No | — | — | — | — |
| (3, 4) | 2 | No | — | — | — | — |
| (4, 13) | 2 | No | — | — | — | — |
| (6, 12) | 2 | No | — | — | — | — |
| (8, 14) | 2 | Yes | 1 | 30, 0, 0, 0, 0 | 3/2 | 1/30 |
| (13, 14) | 2 | No | — | — | — | — |

Every legal inverse is round-tripped through the complete literal forward I operation. Every formal slot, failed cross edge, nominal old direction, matching, and retained cycle is in the lossless ledger. No invalid slot is counted as an actual row. Every actual row is tested using its original K, not its larger W.

All four actual inverse rows pass K=1. The four satellite I channels have raw degree zero and K contribution zero in every row. They are retained explicitly in the whole-row sum.

## Actual pool traffic and restoration

| Borrowed block in named inverse | Actual old directions | Active-pool outputs d per direction | Distinct active groups per direction | Legal new fixed-borrow exits a per direction | Loss per direction | Increment per exit per direction |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| (0, 8) | 2 | 4 | 4 | 2 | 2/17 | 1/17 |
| (8, 14) | 2 | 0 | 0 | 0 | 0 | 0 |

The {8,14} inverse directions remain unchanged but stay in H. The {0,8} inverse directions each meet four actual T10 groups. These groups differ by their actual retained directed even cycles; they are obtained from legal I outputs and pass the original ROUND25 full-cover, induced-cycle, consecutive-matching, and lexicographic-selector tests. Each group has the five true root columns and two actual source directions. Their public new row weights are 1/2 at roots 9 and 10, giving one per new direction and aggregate one at each active pool.

For each modified old direction, all four normalized active-pool edges are withdrawn once. Its single total loss is restored equally on its two actual root-10 outputs borrowing {0,8}. Both output directions are legal and both lie outside every ROUND25 pool. The named target is one of these two output directions, so each of the two modified old directions adds 1/17 to it. Their row masses remain exactly one.

### Old R46 versus new R47 T10 exit choice

For these modified old directions the deleted-root path has endpoints 6 and 14. Borrowing {7,9}, the old R46 choice, gives zero legal I outputs: vertex 6 has neither required edge to 7 nor to 9. These are failed formal patterns, not exits or usable capacity. Borrowing {0,8}, the new choice, gives exactly two actual directed outputs: the pattern with 6–0 and 14–8 succeeds; the other pattern fails at 6–8. The successful targets have recovered five-vertex support {5,7,9,10,11}, which fails the original induced-C5 condition, so the new exits are outside all ROUND25 pools.

## Full column residual and final load

| Quantity | Exact value |
| --- | ---: |
| H, all original-K-qualified normalized baseline | 32/255 |
| S0, structurally missing inverse-slot mass | 4/5 |
| SK, actual inverse mass rejected by original K | 0 |
| SW, full-row normalization release | 19/255 |
| 1 − H, original column residual | 223/255 |
| Delta, combined increment from every modified actual ancestor | 2/17 |
| Final load | 62/255 |
| Final slack | 193/255 |

$$H=2/30+2/34=32/255,$$
$$S_0=16/20=4/5,\quad S_K=0,$$
$$S_W=2(1/20-1/30)+2(1/20-1/34)=19/255,$$
$$1-H=S_0+S_K+S_W=223/255,$$
$$\Delta=2(1/17)=2/17,\quad H+\Delta=62/255,\quad 1-H-\Delta=193/255>0.$$

The named column itself is outside the ROUND25 pools, so it has no direct new-row addition or withdrawal. Its unchanged qualified ancestors and changed qualified ancestors are each counted once. The finite control therefore passes at this column.

## Evidence boundary

This computation verifies the entire inverse inventory and the proposed rule’s complete contribution to the named column. It does not certify every changed column of this graph, every ROUND25 group globally, a universal local repair, a Hall theorem, or the arbitrary-n Narayanan conjecture. The ledger preserves all attempted forward operations and all observed group identities, so the finite result is auditable without inferred pool signatures or decimal arithmetic.

Artifacts: `finite_control.ledger.json.gz` is the single lossless ledger; `input.json` is the full named input; `manifest.sha256.json` hashes the code, input, originals, report, and ledger. `executed_commands.json` preserves subprocess argv, exits, stdout, and stderr. `program_stdout.txt` preserves the emitted exact summary.
