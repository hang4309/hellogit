# Independent review: middle-decrement O-D6 candidate

## Verdict

**Approve the exact claims `G(J_d)=2` and `G(P_d)!=2` for every odd
`d>=3`, using the separately and independently reviewed new terminal-two
L premise. P0: none. P1: none.**

The companion was independently checked and approved before this review
used its `L_d=1` statement. This is not acceptance by author cross-citation.
The exact identities of both manuscripts and the companion review are
recorded below.

**P2, acknowledged scope limitation:** the proof excludes U's D2 child P
as a direct value-two reply. It does not prove `U_d!=2`, assign P an
exact nimber, close an O row, or advance the original-parent exclusion
count. The manuscript preserves those limits. No blocking revision is
required.

## Hash identity and accepted dependency

The following draft was hash-verified before it was read:

`draft_od6_middle/CRIM4_Q_O_D6_MIDDLE_REPLY_OBSTRUCTION.md`

SHA-256:
`d5e25e753119c84630d06659dd54864956c3b04bb4e6cb0d3647c9051f69ee88`.

The fixed repository HEAD is
`72d33fcc7e748547fafff40c010b604be76cd7a2`.
The composition-rule file, literal DFA file and Cgap contract source
were independently compared byte-for-byte with that commit.

The new premise is exactly Section 4 (4) of
`CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md`, SHA-256
`dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d`.
It says

`G(1,1,0,0,0,d,2)=1` for odd `d>=3`.

Its independent review is `historical_before_portable/REVIEW_FOUR_ZERO.md`, SHA-256
`2af39a977e1e9a4e6e64053967eba95f3b1c400012327d0a15d0ab66b00f1134`.
That review reconstructed all four companion families, their whole-domain
tables, the actual even endpoint and all positive dependencies. The
companion L proof does not use U, P or J. Its acceptance is therefore a
valid earlier premise here, not a cycle through the current conclusion.

No pending terminal-zero T or Y result was read or used.

## Independent execution

The independent script was written without reading the author's checker
or observations. It extracts only literal DFA data by AST and executes
no repository module. No SG evaluator, recursive game tree, parameter
sweep, old mathematical checker/certificate, or CI was run.

Command:

```sh
python /workspace/scratch/41e6a1a96562/reviewer_od6/middle_review.py
```

Final observed exit code: **0**.

An initial reviewer-script run stopped at its table-validation assertion
because its parser mistook the alias parameter `(d+2)` in `E_(d+2)`
for the displayed tuple. The reviewer parser was corrected to require a
comma in a tuple. No mathematical data or manuscript content was changed.
The final run reconstructed and checked all rows as follows:

| Family | Raw legal operations | Distinct rows | Exact affine pair comparisons |
|---|---:|---:|---:|
| J | 12 | 8 | 28 |
| P | 14 | 10 | 45 |
| **Total** | **26** | **18** | **73** |

The independent legal-move generator included every positive decrement,
every adjacent merge, and final deletion. Its label set, literal tuples,
and duplicate groups agreed exactly with the frozen tables. It trimmed
all newly leading zeros in D1 and preserved internal or terminal zeros.

Every pair of distinct displayed rows was tested by solving all affine
coordinate equations simultaneously over the rationals and intersecting
the result with odd `d>=3`. All **73** intersections were empty; there
is no omitted collision at `d=3`.

## Whole-domain DFA verification

For all **18** variable successor rows, the exact tuple independently
generated its prefix u and suffix v in `u E^(d+b) v`. The computed
identities were

`q=delta(0,u)`, `r=delta(q,E^(3+b))`, `delta(r,EE)=r`, and
`s=delta(r,v)`.

Every printed prefix, seed exponent, intermediate state, suffix and
final state matched. These identities cover all `d=3+2k`, `k>=0`;
they are not finite parameter evidence. In particular J's central
decrement uses exponent two at `d=3`, reaches run state 2, and ends
in accepting state 2. Its zero conclusion does not borrow a positive
contract with an incompatible lower bound.

J's five P successor groups are exactly D1, D3, D7, D8 and
M34/M45/M56/M67. Its M12/M23 group ends in rejecting state 9 and
receives the exact value one only from the independently accepted
new terminal-two L theorem. The two E rows reject and are handled
by actual value-two replies, not by assigning a positive nimber
from the automaton.

P's only P successor row is drop. All its other DFA states reject.
The inventory does not assign those rows any exact positive values
other than the separately proved M89 child J.

## Actual replies, domains and complete mex

The old row theorem is exactly Cgap Section 3 (6):

`G(1,1,0,0,0,t)=2` for every positive odd t.

For `E_t=(1,0,1,0,0,0,t)`, M12 is the literal one-step move to
that old row. This remains legal for every positive odd `t`, including
one. The manuscript's Section 2 statement therefore has its stated
domain, even though the main proof uses only `t=d>=3` and
`t=d+2>=5`.

The full proof of J covers its eight distinct rows:

| Row group | Established information |
|---|---|
| D1 | P, value zero |
| D3 | P, value zero |
| D7 | P, value zero, including central `d-1=2` |
| D8 | P, value zero |
| M12/M23 | New terminal-two L at the same odd d, exactly one |
| M34/M45/M56/M67 | P, value zero |
| M78 | E(d+2) has one M12 reply to Old row L(d+2)=2; hence avoids two |
| drop | E(d) has one M12 reply to Old row L(d)=2; hence avoids two |

Thus zero and one occur, and every child avoids two. The direct
complete mex conclusion is `J_d=2`. No induction, presumed J1,
larger-family theorem, or new parameter extension is used.

The independent script checked **six** literal edges: the two old-row
replies at d and d+2, the generic positive-odd E(t) reply, U-to-P,
P-to-J, and O-to-U. It checked four exact domain mappings as well.
The decisive source chain is precisely

`U_d --D2--> P_d --M89--> J_d`.

Only the second edge reaches a proved value-two target from its source.
It proves `P_d!=2`; it supplies no direct value-two option of U.

## Severity and scope record

| Grade | Review result |
|---|---|
| P0 | None. No stated conclusion was contradicted by independent reconstruction. |
| P1 | None. All moves, duplicate groups, domain equations, DFA periods, exact replies and positive prerequisites were present and valid. |
| P2 | U's exclusion and P's exact positive value remain unassigned. The companion premise required independent acceptance, which was completed first in this review sequence. |

This is a separate Reviewer judgment. It does not claim a separate
fresh-context implementation verification or formal proof assistant
certificate. The repository and frozen manuscripts were not modified.

## Evidence files

| File | SHA-256 |
|---|---|
| `middle_review.py` | `a6a01c7affea25e58a76e445383ebf0dfa6a7a70e756361350bf5b7eb3820252` |
| `middle_review.json` | `3010a498e1a7d684a1d6cb61dcc64521ba22393f402157de026e6aa1b4dbe4a4` |

All affine equations, row records, DFA identities, reply tuples,
source hashes and dependency identities are retained in the observations.
Directory: `/workspace/scratch/41e6a1a96562/reviewer_od6/`.

## Portable I/O revision and recorded rerun

The final script accepts explicit repository, manuscript and output-directory arguments; companion arguments are available where needed. Only I/O location handling was changed. All 34 assertion ASTs and all 16 function definitions are identical to the pre-portability script. The exact diff and comparison records are retained.

The script was then actually executed with every required path supplied explicitly. Its real return code is 0. Its new observations are byte-for-byte identical to the pre-portability observations, so the mathematical records and their hashes above remain unchanged. The exact argv, timestamps and hashes are in `portable_runs/middle/execution.json`; the unedited captured streams and exit code are `stdout.txt`, `stderr.txt` and `exit_code.txt` in the same directory.

The pre-portability script and report bytes remain under `historical_before_portable/` with their original hashes. `PORTABILITY.md` documents use from another filesystem location. The fixed accepted-source commit requirement remains unchanged. This report grades only its named frozen manuscript; the later even-K review records the combined frontier after the two genuine O exclusions.
