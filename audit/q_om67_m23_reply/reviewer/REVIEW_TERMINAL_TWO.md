# Independent review: O-M67 terminal-two support

## Decision and exact scope

**Accepted relative to the fixed accepted inputs at commit
`40ef6b9aef3663d4e1efbb1dd70541d7291ef0de`. P0: none. P1: none.
P2: no correction required; retain the scope restriction stated below.**

The frozen mathematical manuscript was hashed before it was read:

`CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md`

SHA-256: `e5a45d2d15167d7a0f9f2c43b22585b1f406eca9427b7a6f0f4a8c87ab70789e`.

The accepted new claims are exactly, for every even integer c >= 2:

- `G(1,0,0,c,2)=1`.
- `G(1,0,0,0,c,2)=2`.
- `G(1,1,0,0,0,c,2) != 2`, by its literal local D1 move to the second family.

This manuscript alone closes no O residual row and assigns no value to O,
the O-M67 child, the original parent, or general Q. The manuscript states
this boundary correctly.

## Independent reconstruction and evidence

The Reviewer wrote and actually executed `terminal_two_review.py`, independently
from the game rules. No author checker or author observations were read, imported,
or run. The old automaton program was not executed: only its two literal data
assignments were read through an AST. No SG evaluator, recursive game tree,
numeric parameter sweep, old mathematical check, or CI was used.

The genuine independent run reconstructed:

| Object | Result |
|---|---|
| T2 complete operation set | 3 decrements, 4 adjacent merges, drop: 8 operations, 6 children |
| T3 complete operation set | 3 decrements, 5 adjacent merges, drop: 9 operations, 6 children |
| Duplicate groups | T2 M12/M23/M34; T3 M12/M23/M34/M45; no others |
| Pairwise affine equality analysis | All 15 pairs in each table, 30 total, impossible on the full even c>=2 domain |
| DFA word profiles | All 12 rows reconstructed and compared to the manuscript's complete table |
| True transient | T2 D4 only: run state 6 at c=2; EE leads to 11 and then fixes 11 |
| Legal replies | T2 D4-child D5 -> F2(c-1); shorter-zero child D4 -> F1(c); L D1 -> T3(c) |
| Old contract calls | 4 F-family calls and 4 hook calls; every parameter is in its exact positive domain |
| Old-base conjugations | F2(1) -> (1,1,3), F3(1) -> (1,1,4), checked by both boundary words and Ferrers transpose |
| New induction obligations | None; the dependency graph is old inputs -> T2 -> T3 -> literal source exclusion |

All 30 collision certificates use exact coefficient equations, not sampled
parameters. The actual c=2 child tuples are recorded separately as the genuine
smallest endpoint. Finite iteration in the DFA is over at most 17 states, not
over values of c.

## Full-domain DFA and endpoint findings

For `(c,2)`, start state 0 reaches 2 after the initial EE, EE fixes 2,
and the suffix NEEN returns to accepting state 2. For the T3 central
child `(1,0,0,0,c-1,2)`, ENNNN reaches 7, the initial E reaches 8,
EE fixes 8, and NEEN reaches accepting state 2. Both identities include c=2.

The T2 central child has the genuinely different profile ENNN -> 3,
then E -> 6 at c=2; NEEN gives rejecting state 5. A subsequent EE
gives 11, EE fixes 11, and NEEN gives rejecting state 12 for c>=4.
The manuscript does not misuse this rejection as an exact positive value.
Its exclusion from value 1 comes from the legal reply to F2(c-1)=1.

## Exact positive contracts and complete mex obligations

The pinned Terminal-two-support §2(6) proves F1 even=1, F2 odd=1 and
F2 even=2 for every positive parameter; F2(1) is an actual proved base.
The pinned U1-obstruction §4(4) proves F3 even=1 for every positive
even parameter, including 2. The pinned Four Part III hook statement
has k>=0, t>=1; all four uses here have k=2 or 3 and t=c or c+2.
Their minimum arguments are 2 or 4. No restricted c>=4 prefix theorem
is imported at c=2.

In the independent row order, the T2 certificates are
`0, !=1, 2, !=1, 3, 3`. Both inequalities have actual value-1 reply
edges. Zero occurs and every child avoids 1, so the complete mex is 1.
For T3 the complete exact value list is `0,0,1,1,0,0`; its value set
is exactly `{0,1}`, so the mex is 2. There is no unexamined child
type and no implicit T2/T3 value at parameter 0 or 1.

For the final source exclusion, D1 produces `(0,1,0,0,0,c,2)` and
trims only the leading zero. It reaches exactly T3(c). This is a
specific legal edge, not a theorem that deletion of a prefix preserves
positive values.

## Reproduction, actual execution and transparent harness correction

The final script accepts `--repo`, `--proof-dir` (or an explicit
`--manuscript`), and `--output-dir`. It requires the pinned repo HEAD,
reads accepted source bytes with `git show`, checks their hashes and
their equality to the working source files, and checks the frozen
manuscript hash before decoding its text.

The final explicit run was:

```bash
python /workspace/scratch/41e6a1a96562/reviewer_om67/terminal_two_review.py \
  --repo /workspace/scratch/41e6a1a96562/open-math-research \
  --proof-dir /workspace/scratch/41e6a1a96562/om67_frozen_inputs \
  --output-dir /workspace/scratch/41e6a1a96562/reviewer_om67/terminal_two_run
```

It exited **0**; stdout, empty stderr, actual argv, script hash and exit
are in `terminal_two_run/run03.*`. Final script SHA-256:
`5e864dad9cf473e5b5a8fb1d53dfcdf6060a32e88946e81f6d78f9e492da57e4`.
The complete finite symbolic observations are in
`terminal_two_run/terminal_two_observations.json`.

The first Reviewer harness run failed before any new mathematical
checking because its source-text guard expected capitalized
`For positive c,` while the fixed source says `Define, for positive c,`.
The Reviewer corrected only that literal-text guard. The failed run,
its exact script snapshot, stdout/stderr and exit are preserved as
`terminal_two_run/run01.*` and `reviewer_script_run01.py`. Run02 passed
with explicit `--manuscript`; run03 passed after adding the requested
alternative `--proof-dir` locator. No author manuscript was changed.

## Severity ledger

- **P0: none.** No false accepted claim or scope escalation found.
- **P1: none.** No missing child, collision, boundary, contract-domain,
  legal-reply, DFA, dependency, or mex obligation found.
- **P2: informational scope guard only.** These two supports and L!=2
  are accepted; closure of O-M67 requires a separately reviewed longer
  argument. The frozen manuscript already says this correctly.

