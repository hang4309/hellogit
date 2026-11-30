# D4 short-gap author evidence

Role: Drafter only. No independent mathematical certification is claimed.
All new files were written under this author directory. The source
repository was only read, and no branch, PR, repository file, or remote
was modified by this Drafter.

The fixed accepted old source checkpoint is
`b7084d4cd0c3bdc12126109f3278a7b51a7d896c`.
Accepted old sources were fetched with literal `git show COMMIT:path`
commands. Their raw contents and each source command's stderr/exit
record are under `sources/`; every top-level mathematical execution
also printed the source hashes it used. The source DFA program was
parsed as AST data only and was never imported or executed.

## Mathematical bodies

- `frozen/CRIM4_Q_D4_U1_OBSTRUCTION.md` proves four short fixed-zero-
  length parity families and uses U1's D4 move to exclude U1 from one.
- `frozen/CRIM4_Q_D4_U2_OBSTRUCTION.md` proves E(c) and V_even by complete
  one-step tables, excludes U2 from one, and conditionally derives
  Bgap=1 and A>=3 using the separate frozen U1 and odd-gap inputs.

Each body needs independent Reviewer and fresh-context Verifier
acceptance. The author did not read any new review report.

## Actual mathematical executions

The commands, stdout, stderr and exit statuses are retained in
matching basename files. These are the actual process outputs.

| Program | What it actually does |
|---|---|
| `symbolic_tables.py` | Reads accepted source blobs, parses the DFA literals, enumerates one legal step only for the explicitly named U1_odd, U2_even, R3, R4, F3, F4 tables, compares affine rows, and records finite seed/EE identities for the exploratory U1/U2 rows. It computes no nimber. |
| `seal_u1.py` | Checks the frozen odd-gap dependency hash, copies the U1 body into `frozen/`, and emits its SHA-256. No mathematical grading. |
| `u2_symbolic_tables.py` | The two additional named complete one-step tables are E(c) and V_even. It checks their affine row distinctions, the V seed/EE identities, and four stated U2/V reply edges. No descendants are recursively enumerated. |
| `u2_consequence_checks.py` | Checks exactly three literal moves of A and one all-odd DFA identity for its zero witness. It does not enumerate A's entire table or compute a positive value. |
| `seal_u2.py` | Checks the U1 and odd-gap dependency hashes, freezes the U2 body and emits its SHA-256. No mathematical grading. |

No mathematical execution in this record used SG evaluation, a
recursive game tree, parameter sampling/sweeps, old mathematical
program/test/certificate execution, or CI. The exact mex inductions
are mathematical arguments in the bodies, not generated SG tables.

## Preserved dead end and boundary warning

The original requested U1=1 route was strictly disproved: U1 has the
literal D4 move to F4(d)=1. The new U1 theorem is an exclusion, not an
assertion that the desired Bgap no-one condition was established.

The exploratory U2_even table at the actual c=2 seed has one
`EE_fixed: false` flag for its central predecessor: prefix state 3
followed by E reaches 6; EE then reaches 11. The script reported this
flag and exited zero because that exploratory print was not an asserted
uniform theorem. The false flag is preserved in its actual stdout. No
all-parameter conclusion or positive nimber was taken from this row.
The successful U2 proof uses a different named support V_even whose
eight displayed seed/EE fixed-point identities are all checked at c=2.

The U2=1 route was then also strictly disproved: U2 has a D4 move to
V_(d-1)=1. This makes both residual children avoid one, which is the
logical condition for Bgap=1 in the frozen complete Bgap table. The
body explicitly preserves this direction. A has actual 0,1,2 witnesses
and hence is at least three; no exact A, original D4, R, H or original
parent value was inferred.

The full U1/U2 exploratory inventories remain evidence only; the
positive proof promotes precisely the four short tables in the U1
body and the two short tables in the U2 body. No audit count is used
as a substitute for those exact mathematical statements.
