# Independent Reviewer decision: O-M12 right supports

**ACCEPT, relative to the fixed accepted input. P0: none. P1: none.
P2: retain the correctly stated limited scope; no manuscript correction required.**

Fixed repo pin: `30f25b37b1f39a9080e8f2e5ce915bb01853c821`.
Frozen manuscript: `CRIM4_Q_O_M12_RIGHT_SUPPORT.md`.
SHA-256, matched before reading:
`2f4b251fc9b079013973df963b32f37c3a8da6894d59528adf9608e74194ff8b`.

## Accepted conclusions

For every odd d>=3:

- R(d)=(2,0,0,1,d,0,0) has value 1.
- U(d)=(2,1,0,0,1,d,0,0) has value 1.
- E(d)=(2,1,0,0,1,d,0,1) differs from 1, by its actual D8 reply to U(d).

For every even c>=4, F(c)=(2,1,0,0,1,c,1) differs from 1, by
its actual M56 reply to Wj(c+1)=(2,1,0,0,c+1,1)=1.

The parent-identification statements are correct: in
P(d)=(2,1,0,0,1,d,1,1), D7 produces E(d) and M67 produces
F(d+1). This support note does not assign an exact value to P or
close O-M12. No O, original-parent, general Q or staircase equality
is accepted from this note.

## Independent implementation and real run

The Reviewer independently reconstructed the one-layer move relation,
affine comparisons, canonical words, complete mex certificates and
reply edges in `right_review.py`. No author code or author observations
were read. The core helpers are Reviewer-owned code reused from the
previous independently written symbolic mechanism; that previous
frozen package was not edited or executed.

The current accepted Game, DFA and Wj source were read by `git show`
at the pin, hash checked, and compared byte-for-byte to working files.
Only DFA literal assignments were parsed by inert AST. No SG evaluator,
recursive game tree, parameter sweep, old mathematical checker or CI
was run. Positive values were never inferred from rejecting states.

The actual review command was:

```bash
python /workspace/scratch/41e6a1a96562/reviewer_om12/right_review.py \
  --repo /workspace/scratch/41e6a1a96562/open-math-research \
  --proof-dir /workspace/scratch/41e6a1a96562/draft_om12_right \
  --output-dir /workspace/scratch/41e6a1a96562/reviewer_om12/right_review
```

It was executed through `capture_command.py`, which saved the executing
script bytes before the run. The actual UTC interval was
`2026-11-30T21:10:22.790395+00:00` to
`2026-11-30T21:10:22.860291+00:00`, with **exit 0** and empty stderr.
The complete record is `commands/right_review_01/`: actual argv,
UTC start/finish, exit, raw stdout/stderr, script snapshot and hashes.
The earlier hash and read commands are separately retained in
`commands/right_hash_01/` and `commands/right_read_01/`.

Detailed symbolic observations are in `right_review/observations.json`.
The script accepts portable `--repo`, `--proof-dir`, `--manuscript`
and `--output-dir` locations, preserving the fixed source and manuscript
identity guards.

## Complete tables and all-domain equality checks

| Family | Raw operations | Distinct children | All row pairs |
|---|---:|---:|---:|
| R | 10 | 6 | 15 |
| U | 12 | 8 | 28 |
| Sum within tables | 22 | 14 | 43 |

Every positive-coordinate decrement, every adjacent merge and drop
was independently generated and compared with the manuscript. Full
tuple equality yields exactly the printed duplicate classes. The
Reviewer solved each of the 43 distinct-row equality systems using
exact affine coefficients, intersecting with all odd d>=3. There is
no additional collision at d=3 or at any larger allowed parameter.

All 14 canonical-word profiles match: the literal prefix, prefix
state, minimum E exponent, seed state, EE fixed point, suffix and
final state were reconstructed independently. Minimum exponents are
2, 3 or 4. Every profile is already stationary at the true d=3 seed;
there is no missing boundary transient.

## Complete mex and the non-P U row

R has six distinct zero children, each with final DFA state 2.
Its exact option-value set is therefore `{0}`, so R=1.

U has seven zero children and exactly one non-P row, its D1 child
Z=(1,1,0,0,1,d,0,0), whose DFA state is 9. The legal local M12
move from this Z is exactly R=(2,0,0,1,d,0,0). Since the target is
now proved 1, Z differs from 1. Thus all eight U children avoid 1
and zero occurs, so the complete mex proves U=1. No exact positive
value is assigned to Z merely from state 9.

This chain is direct and acyclic: Game/DFA -> R -> Z has a value-1
option -> U -> E exclusion. It has no new induction or assumed
small-parameter positive value.

## Exact Wj domain and all five relevant edges

The old Wj contract is the literal family `(2,1,0,0,t,1)=1` for
odd t>=3, from `CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md` §4.2 and (4).
It is not the neighboring Wv or Wp family and supplies no even-t
or t=1 statement. F's local M56 target has t=c+1=5+2n for
c=4+2n, hence it lies entirely in this exact old domain.

The independent code checks all three proof reply edges:
Z M12 -> R, E D8 -> U, and F M56 -> Wj(c+1). It also checks both
parent-identification edges P D7 -> E and P M67 -> F(d+1).
At the actual d=3 endpoint the second chain reaches F4 and then
Wj5. No two-edge path is represented as one parent move.

## Severity ledger

- **P0: none.** No false result, circular use or inflated closure found.
- **P1: none.** Complete moves, exact duplicates/collisions, all-domain
  DFA, real endpoint, reply legality, old source domain and mex coverage
  all pass independent reconstruction and actual execution.
- **P2: scope guard only.** These are two source-specific exclusions
  from value 1 plus their exact supports. A separate full parent mex
  is still needed; the frozen manuscript already makes this explicit.

