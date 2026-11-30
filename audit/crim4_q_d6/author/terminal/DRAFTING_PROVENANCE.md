# Auxiliary D6 drafting provenance

Role: auxiliary drafter, not independent reviewer. Fixed repository source:
`6eacee8f915d56d170e84354bb65e81f395f6e90`.

## Scope and actual executions

The main author assigned four terminal supports with prefixes
`(1,0,1,1,1)`, `(1,1,1,0,1)`, `(2,1,1,1)`, `(1,1,2,1)` before
`(0,d,1,0)`, for all odd d>=3. Four shorter named supports were then
introduced to supply their explicitly identified N-child replies.

The preserved author executions are:

| Run | Actual exit code | Preserved script, output, and ledger |
|---|---:|---|
| Four assigned parents' complete tables | 0 | `support_tables_v1.py`, `.log`, `.json` |
| Eight named parents' complete tables | 0 | `support_tables_v2.py`, `.log`, `.json` |
| Eight tables plus literal reply checks | 0 | `check_d6_terminal_supports_r0.py`, `.log`, `d6_terminal_supports_ledger_r0.json` |
| Final version, both old DFA constants read through AST | 0 | `check_d6_terminal_supports.py`, `.log`, `d6_terminal_supports_ledger.json` |

The final manuscript is assembled by `render_support_note.py` from the
new ledger plus the explicitly authored proof text. The renderer does
not perform a mathematical check. All these records are author
provenance, not an independent pass or acceptance result.

No failed program execution occurred in this auxiliary drafting
session. The false mathematical candidate below was rejected before
inclusion in the final checker or manuscript. Earlier actual outputs
have been retained instead of overwritten.

## Rejected OAE candidate and correction

The common long-support N child is
`X_d=(1,1,1,1,0,d,1,0)`. An initial route proposed dropping its final
zero to the main author's separate `A_d=(1^4,0,d,1)` theorem. This
would have introduced an unnecessary new cross-draft dependency.

A subsequent suggestion from the main drafter used local M12,
giving `(2,1,1,0,d,1,0)`, and asserted that `(2,1,1,0)` was OAE with
tile word `EE|ENEN|NN`. This assertion was wrong. The auxiliary
drafter initially acknowledged it, then checked the literal word and
retracted that acknowledgement immediately: the actual word is
`EENENENN`, while `EE|ENEN|NN` is `EEENENNN`. The actual prefix's
partition is `[4,4,3,2]`; its third row has odd length 3. Thus the
proposed Old Theorem 3 application was invalid and was not used.

The main drafter then corrected the move to M34, whose target prefix
`(1,1,2,0)` has exact tile word `ENEN|EE|NN`. Independently, the
auxiliary drafter identified the simpler valid reply M45 (also M56):
`X_d -> (1,1,1,1,d,1,0)`. Its prefix is exactly `S4` with tile word
`ENEN|ENEN`, so Old Theorem 3 applies at the unchanged odd d>=3.
The final auxiliary manuscript and checker consistently use M45.

The other old lift target `(2,0,d,1,0)` was checked separately:
prefix `(2,0)` has exact word `EE|NN` and partition `[2,2]`. It is
valid OAE. No arbitrary positive-SG prefix preservation is asserted.

## Domain observations sent to the main drafter

Accepted D8 support `C_d=(1^5,0,d,0,0)` holds for all odd d>=3.
The five-left even interface holds only at even c>=4. In the main
D6 proof its actual reported call is c=d+1, which is even and at
least 4 even when d=3. This auxiliary proof itself does not call
either D8 C or the even interface.

All accepted positive calls inside this auxiliary proof use exactly
Old Theorem 3, n=1, and unchanged odd d>=3. A central decrement
d-1 is used only in a P/N profile, not as a positive-value theorem
parameter. The old shared D5/D6 candidate's value is not assumed.
