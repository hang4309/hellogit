# Root-author contribution provenance for M34

Role: author of two narrow support fragments, not an independent grader.
Accepted input: `9b1535a18da79a7b65d1c0bd6d3033e035957f87`.

The root wrote the Eshort=(3,1,1,c) even-c support and the
R=(2,2,d), fixed F=(5,0,1), P=(3,2,d,1) odd-parameter reply.
The main author is responsible for integrating these proofs into
the complete A-interface and L=M34 argument. The new reviewer
and fresh-context verifier receive frozen mathematical manuscripts
without these checkers, execution outputs or verdict-like author claims.

## Actual executions

| Record | Script | Actual exit | Observed result |
|---|---|---:|---|
| run_01 | check_even_short.py | 0 | Exact named Eshort ledger, prescribed replies, all affine pairs and seed/EE identities checked |
| run_02_odd_merge | check_odd_merge_reply.py, first frozen bytes | 1 | Rejecting state for F D1 was incorrectly transcribed as 5 instead of 8; the assertion failed before output |
| run_03_odd_merge | revised frozen bytes | 1 | After correcting F D1, the improved diagnostic identified P M12 and M23 final states as 8 rather than the drafted 5 |
| run_04_odd_merge | final frozen bytes | 0 | Corrected state numbers, full R/F/P tables, exact collisions and all prescribed replies checked |

Every run directory contains the executed source bytes, stdout,
stderr, actual inner exit code, and a timestamped execution record
with source and output hashes. The record-producing wrapper itself
exited normally even when the inner mathematical script failed;
that wrapper exit is not treated as success of the mathematics.
Both failed run outputs and source versions are retained.

The state corrections change only labels between two rejecting
states, not any P/N classification, positive source contract, legal
reply, complete option set or mex. Nevertheless the failed assertions
were actual runs and are disclosed as such. Final mathematical
fragments were frozen only after these corrections. No result was
reported as independently accepted by the author.

## Scope and exposures

The root read old fixed sources through repository files / git show,
and read or received drafting messages from the main and auxiliary
authors. The root's author checks are therefore not independent of
the drafting process. Later independent reports may be used as
acceptance gates, but they do not retroactively make these author
checks independent.

The new scripts only AST-read two literal DFA constants from the
fixed old source. They do not import or execute it. The permitted
math consists of complete one-step tables for the explicitly named
families, single prescribed legal replies, exact affine collision
solutions, and finite DFA seeds with EE fixed-point identities.
No SG evaluator, game-tree expansion, parameter sample/sweep,
old mathematical test/certificate or CI was run.

The final fragment hashes are recorded in FROZEN_ROOT_SUPPORT.json.
Archive provenance can be inspected after the separate independent
mathematical decisions; it is not a substitute for those decisions.
