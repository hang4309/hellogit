# Independent ROUND46 named q=4 literal-I audit

Scope: exactly the supplied graph and actual directed target. No earlier audit, verifier, result, or drafter scratch was read. No infinite-family claim is made.

## Target and exact column ledger

Target ID: `t_a5af2bec086226f6`. Root 9; matching (0,10),(3,11); even circle (4,5,6,12,1,2,13,14,8,7); four ascending satellite C5 directions.

| Quantity | Exact value |
| --- | ---: |
| formal_slot_count | 20 |
| actual_deduplicated_inverse_rows | 8 |
| H_original_normalized_load | 33/272 |
| S0_unavailable_slot_mass | 3/5 |
| SK_legal_original_K_rejected_mass | 1/5 |
| SW_qualified_normalization_release | 107/1360 |
| positive_slack_identity_total | 1 |
| old_total_Delta | 1/8 |
| new_R25_mass_at_this_target | 0 |
| final_load | 67/272 |
| final_slack | 205/272 |

## Every adjacent block and old direction

| Block | Old direction | Legal | K | Complete W | Status | Original f |
| --- | ---: | --- | ---: | ---: | --- | ---: |
| (1, 2) | 0 | True | 1/5 | 3/2 | legal_rejected_K | 0 |
| (1, 2) | 1 | True | 1/5 | 3/2 | legal_rejected_K | 0 |
| (2, 13) | 0 | False | — | — | unavailable | 0 |
| (2, 13) | 1 | False | — | — | unavailable | 0 |
| (13, 14) | 0 | False | — | — | unavailable | 0 |
| (13, 14) | 1 | False | — | — | unavailable | 0 |
| (8, 14) | 0 | True | 6/5 | 17/10 | qualified | 1/34 |
| (8, 14) | 1 | True | 6/5 | 17/10 | qualified | 1/34 |
| (7, 8) | 0 | True | 1 | 8/5 | qualified | 1/32 |
| (7, 8) | 1 | True | 1 | 8/5 | qualified | 1/32 |
| (4, 7) | 0 | False | — | — | unavailable | 0 |
| (4, 7) | 1 | False | — | — | unavailable | 0 |
| (4, 5) | 0 | False | — | — | unavailable | 0 |
| (4, 5) | 1 | False | — | — | unavailable | 0 |
| (5, 6) | 0 | True | 4/5 | 3/2 | legal_rejected_K | 0 |
| (5, 6) | 1 | True | 4/5 | 3/2 | legal_rejected_K | 0 |
| (6, 12) | 0 | False | — | — | unavailable | 0 |
| (6, 12) | 1 | False | — | — | unavailable | 0 |
| (1, 12) | 0 | False | — | — | unavailable | 0 |
| (1, 12) | 1 | False | — | — | unavailable | 0 |

## Selected old rows: all groups and exits

### s_c7138b7099661082

Odd cycles: ((1, 2, 13, 14, 9, 4, 5, 6, 12), (15, 16, 17, 18, 19), (20, 21, 22, 23, 24), (25, 26, 27, 28, 29), (30, 31, 32, 33, 34)). Matching: ((0, 10), (3, 11), (7, 8)).

K=1; complete W=8/5; literal odd-channel degrees=[32, 0, 0, 0, 0]; total actual degree=32.

All R25 pool groups: 4; all pool outputs: 4; withdrawn live outputs: 4; actual exits: 2.

Total loss counted once=1/8; equal increment on each exit=1/16; complete final row mass=1.

| Group | Actual retained even circles |
| --- | --- |
| g_1481db223c58a5a7 | ((1, 2, 13, 14, 3, 11, 4, 5, 6, 12),) |
| g_37202ee8241a23a6 | ((1, 2, 13, 14, 11, 3, 4, 5, 6, 12),) |
| g_a0a4a29ae38d6004 | ((1, 12, 6, 5, 4, 11, 3, 14, 13, 2),) |
| g_c28e55174b435e0c | ((1, 12, 6, 5, 4, 3, 11, 14, 13, 2),) |

| Exit target | Root | Actual even circles | Matching |
| --- | ---: | --- | --- |
| t_a5af2bec086226f6 | 9 | ((1, 2, 13, 14, 8, 7, 4, 5, 6, 12),) | ((0, 10), (3, 11)) |
| t_1b8d36091659aed0 | 9 | ((1, 12, 6, 5, 4, 7, 8, 14, 13, 2),) | ((0, 10), (3, 11)) |

### s_3f71e923da043cab

Odd cycles: ((1, 12, 6, 5, 4, 9, 14, 13, 2), (15, 16, 17, 18, 19), (20, 21, 22, 23, 24), (25, 26, 27, 28, 29), (30, 31, 32, 33, 34)). Matching: ((0, 10), (3, 11), (7, 8)).

K=1; complete W=8/5; literal odd-channel degrees=[32, 0, 0, 0, 0]; total actual degree=32.

All R25 pool groups: 4; all pool outputs: 4; withdrawn live outputs: 4; actual exits: 2.

Total loss counted once=1/8; equal increment on each exit=1/16; complete final row mass=1.

| Group | Actual retained even circles |
| --- | --- |
| g_1481db223c58a5a7 | ((1, 2, 13, 14, 3, 11, 4, 5, 6, 12),) |
| g_37202ee8241a23a6 | ((1, 2, 13, 14, 11, 3, 4, 5, 6, 12),) |
| g_a0a4a29ae38d6004 | ((1, 12, 6, 5, 4, 11, 3, 14, 13, 2),) |
| g_c28e55174b435e0c | ((1, 12, 6, 5, 4, 3, 11, 14, 13, 2),) |

| Exit target | Root | Actual even circles | Matching |
| --- | ---: | --- | --- |
| t_a5af2bec086226f6 | 9 | ((1, 2, 13, 14, 8, 7, 4, 5, 6, 12),) | ((0, 10), (3, 11)) |
| t_1b8d36091659aed0 | 9 | ((1, 12, 6, 5, 4, 7, 8, 14, 13, 2),) | ((0, 10), (3, 11)) |

## Complete qualified inverse contributions at the named target

| Actual old row | Baseline f | Selected | Added | Withdrawn | Final contribution |
| --- | ---: | --- | ---: | ---: | ---: |
| s_1863b1ba761edd5a | 1/34 | False | 0 | 0 | 1/34 |
| s_c7138b7099661082 | 1/32 | True | 1/16 | 0 | 3/32 |
| s_c1f01abea463ec8c | 1/34 | False | 0 | 0 | 1/34 |
| s_3f71e923da043cab | 1/32 | True | 1/16 | 0 | 3/32 |

## Definitions and coverage

The original gate is K>=1, with r equal to missing-F cross edges from each odd cycle to all old matching endpoints. The literal row enumeration independently computes degrees and complete W; W never replaces the K gate. Each original cap is beta=1/(4 L A), A=Phi(old even)+(L+1)/(2L). The normalized current edge is beta/W for qualified rows.

S0 sums beta over unavailable directed inverse slots; SK sums beta over legal but original-K-rejected inverse rows; SW sums beta−beta/W over qualified inverses. The report checks H+S0+SK+SW=1 with exact rational arithmetic. No nonqualified inverse is silently counted as an admitted row, and no unchanged qualified inverse is removed from the receiving column.

The JSON contains every formal inverse slot and its legality failure, every actual inverse row and every odd channel, all literal cross-pattern attempts, every deduplicated actual output, full R25 tests, every selected row’s full pool groups (including their five actual root targets), exits, and exact weights.

This named control verifies only the displayed local outcome. It does not prove a common flow for every actual residual cover, any unbounded parameter range, or the Narayanan conjecture.
