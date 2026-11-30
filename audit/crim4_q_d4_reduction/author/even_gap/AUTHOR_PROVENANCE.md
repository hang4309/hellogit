# D4 short-gap author provenance

This role drafted a short support and a conditional residual theorem. It did not independently grade them, alter the repository, or publish externally.

## Actual mathematical executions

| Run | Source | Exit | Actual scope |
|---|---|---:|---|
| 01 | checker.py | 0 | Complete S_even and B_odd named one-step tables, 60 affine pair obligations, exact finite DFA seeds and EE fixed points. |
| 02 | terminal_checker.py | 0 | Exploratory named T=(1,0,0,1,1,d,0) and Y=(1,0,1,1,d,0) immediate tables and DFA profiles; no positive values inferred. |
| 03 | even_checker.py | 1 | Attempted B_even then B0 inventory. Failed within B_even at child (1,0,0,1,1,c-1,1) because the c=2 seed state 6 is not fixed by EE (it goes to 11). B_even unfinished, B0 never reached, no even-B claim. |
| 04 | reply_checks.py | 0 | Only six displayed reply identities and five fixed-source byte/hash bindings. No previous table or finite-state proof rerun. |

Every run directory contains the exact executed source snapshot, stdout, stderr, UTC timestamps and actual process exit code. There were no repaired versions or repeated executions after run 03. An attempted display of run 03's empty stdout as JSON also failed with JSONDecodeError; this was an output-reading failure, not another mathematical execution. Its content is reproduced below because that read was not wrapped in the mathematical recorder:

```
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
```

## Corrected preliminary hypothesis

Before the full B ledger was inspected, the author tentatively suggested B=1 might follow from two short replies. The full run 01 ledger instead has eight N children. The author immediately corrected the tentative message to the parent and did not assert B=1 in the manuscript. Only three N rows are closed (D4, M45, M67); five remain exactly as stated in the residual equivalence. This correction is conceptual completeness, not a changed SG result or hidden accepted draft.

## Accepted versus exploratory scope

The manuscript proves S_c=1 for all even c>=0 and Z_d!=1 for odd d>=3, then states the complete five-condition equivalence for B. The attempted even-B branch, exploratory T/Y inventories and any suggestion of B or A values are not mathematical premises. The actual base S0 is an accepted source theorem. No SG evaluator, game-tree expansion, sweep, old mathematical executable or CI was run. New author checkers use only immediate legal operations, fixed DFA literals, exact affine identities, explicit single replies and static source matching.
