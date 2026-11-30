# D6 auxiliary manuscript — independent sealed mathematical review

## Judgment and exact scope

**APPROVE the eight auxiliary SG-1 statements for every odd d>=3.** No P0, P1, or P2 mathematical defect was found in this frozen manuscript. This judgment does not approve the still-unread main D6 manuscript, original D5, any original-parent equality, general Q, exact Q=3, or the staircase result.

The reviewed manuscript is `CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md`, SHA-256 `45b163fbb4c7951a0822659eb09737f31e5b6044fcd5147b267747a67b3e21de`. Its hash was recomputed and matched before content was read. The accepted source object is `6eacee8f915d56d170e84354bb65e81f395f6e90`.

## Independent mathematical findings

The complete one-step tables contain the following observed counts. These are counts obtained by this reviewer's program, not adopted from the author's execution statement.

| Named parent | Operations | Different children | P | N with actual SG-1 reply |
|---|---:|---:|---:|---:|
| V | 11 | 8 | 7 | 1 |
| J | 10 | 8 | 7 | 1 |
| P3 | 11 | 8 | 8 | 0 |
| P4 | 10 | 8 | 8 | 0 |
| T1 | 15 | 12 | 11 | 1 |
| T2 | 15 | 12 | 9 | 3 |
| T3 | 14 | 12 | 11 | 1 |
| T4 | 14 | 12 | 9 | 3 |
| Total | 100 | 80 | 70 | 10 |

Every positive-coordinate decrement, every adjacent merge, and final deletion is present. Leading zeros are trimmed only after an actual leading decrement. Internal and final zeros are retained. Each displayed grouping is exactly the operation collision group; solving affine coordinate equations over all odd d>=3 produces no additional collision, including at d=3.

For each of the 80 distinct rows, the independent checker reconstructs the canonical prefix, variable E block and fixed suffix. It verifies the manuscript's prefix state, seed exponent, seed state, EE fixed point and final state. The all-parameter conclusion follows from d=3+2k and that fixed point. The check uses no parameter enumeration or positive nimber inference from a rejecting DFA state.

The ten N-row replies are literal single legal moves. Their dependencies are acyclic: V and J use OldRect; P3 and P4 are all-P mex arguments; T1 and T3 use OldS4; T2 uses V, P3 and OldS4; T4 uses J, P4 and OldS4. There is no dependency on the main proof or a different same-task draft.

OldRect is exactly `(2,0) meld (d,1,0)` and OldS4 is exactly `(1,1,1,1) meld (d,1,0)`. The fixed prefixes have row/column lists `(2,2)` and `(4,3,2,1)` respectively. Direct odd-index parity checks establish OAE. Both calls use exactly the allowed suffix Y_d(1), with odd d>=3 and n=1; no general positive-value preservation claim is used.

In the four long-support tables, the common N child `(1,1,1,1,0,d,1,0)` really reaches OldS4 by local M45. The zero disappears through that merge, not normalization. The central-decrement rows have d-1>=2 and need only their P classifications; no positive theorem is called at d-1. Thus d=3 requires no separate positive-value extension.

Every complete table contains a P child. Every other child has an option with SG 1 and therefore cannot itself have SG 1. These two facts prove the claimed mex 1 in the stated dependency order. This is a direct all-odd argument without induction in d.

## Role separation and evidence

The reviewer wrote `review_symbolic_core.py` and `review_auxiliary.py` independently and actually executed the new narrow checker. No separate author checker, JSON ledger, execution-output file, provenance directory, or fresh-verifier report was read. The manuscript itself quotes a two-line author-output claim in Appendix B; it was encountered during the full manuscript read, disclosed to the coordinator immediately, and not used as acceptance evidence. This report does not claim total non-exposure to author-run assertions.

The checker parses only the mathematical manuscript before Appendix B. Old executable source is never imported or executed; only the literal transition table and accepting-state set are AST-read from the fixed Git object. Positive-value source hypotheses are separately checked against the exact accepted theorem. No SG evaluator, recursion, game-tree expansion, parameter sweep, old mathematical test/certificate, or CI was run.

The auxiliary mathematical checker passed on its first actual execution, with exit code 0 and empty stderr. Its original executed bytes, complete stdout, empty stderr, observations and execution metadata are preserved under `runs/auxiliary_v1/`. No failed auxiliary-checker version exists. A prior source-discovery command, before any manuscript arrived, had a path-uniqueness assertion fail because historical archived DFA copies exist; the explicit `research/` path was then used. That preparation event did not run a mathematical checker or old program.

## Execution binding

- `review_auxiliary.py`: `4e11ec8fd0b04fda0dbea9f8d9114436960e77da3b88d9676682af921315332c`.
- `review_symbolic_core.py`: `674ce63d0c364732392704318c3d3eb9fb3377a24d059f2db6287c24696811d0`.
- Raw stdout SHA-256: `e941796e0bbd015152e8f35cfd397182033350e0f1809514c4a5e61a7f91a1bc`.
- Raw stderr SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- Observation JSON SHA-256: `0d57af86da32abd4843ba9d98ded660a4b61db9e886b6b07ee50556ed96752f1`.
- Execution metadata SHA-256: `b14d46ce7d7369c307e7d740276509e8ea7d3c4251b78672e6444c7da0065056`.

This judgment is sealed before any main-manuscript review or fresh-verifier result is read. Later publication binding is a separate byte/scope exercise and must not rerun this mathematics.
