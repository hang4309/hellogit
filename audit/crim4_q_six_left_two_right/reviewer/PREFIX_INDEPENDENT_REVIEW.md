# Independent review of the first-merge and E5 conditional reductions

## Verdict and object

**APPROVE the exact stated supports, conditional reductions, and
failed-certificate conclusions.** The reviewed object is
`CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md`, SHA-256
`4e9b338fff29837cdc060a91d292b93739adcda763f827ab25b1ed69e2e5169f`.
Its seven actual accepted sources at
`5275716774783ba7434176e07e4f6d64d6062fac` are bound in
`prefix_source_manifest.json`.

Here the draft's L means `(2,1,1,1,1,d,1,1)`, the parent's first
merge child. It is different from the candidate called L in the
separate M45-interface draft. The present conclusions are

* `G(L_d)=1 iff G(T_d)!=1`, where `T_d=(2,1,1,1,1,d,1)`;
* `I_d=(1^5,d,1)` has value one iff its eight specified residual
  children all avoid one;
* `I_d=1` is a sufficient, unproved premise for `T_d!=1` and
  hence `L_d=1`.

All these statements are for odd d>=3. The eight residual I rows,
T's no-one condition, the parent's M12 no-two condition, and
`X5(6,2)` itself remain open.

## Execution evidence and retained reviewer failure

I independently wrote `check_prefix.py`, using only my already
frozen algebra core. It reads the fixed DFA transition tuple and
the literal accepting-set payload by AST. The old program is
never executed: its `frozenset(...)` Call node is not evaluated;
only its set-literal argument is passed to `ast.literal_eval`.

The first execution genuinely returned **exit 1**. It had reached
the proof's finite-state identity table, where my parser mistakenly
treated six rows as parent-operation groups. There are only five
such groups; the sixth row is `P_i meld(d,1)`. This caused
`KeyError: 'P_i meld(d'`, before the I-table and failure-route
checks could finish. It was a reviewer implementation error,
not a mathematical counterexample or a failed author theorem.

The complete failed version is preserved under
`failed_runs/prefix_parser_v1/`: program, raw output, actual exit
code, receipt, explanatory note, and exact correction diff. The
failed program hash is
`bb29dd8b73a966e9e9e2271b6a6730bce472d405d28d5b5e4153fe0ffd3fe05a`;
the failed raw-output hash is
`0096b9cb8e48886197a16ad59993679ef7fa0eedb3459076f304d4059d91833c`.
The correction changes the parser slice from six rows to five and
its associated comment. It changes no proof, test assertion, source
constant, or mathematical expected result.

The corrected checker actually returned **exit 0**. It completed
all eleven new named tables, all 875 affine collision decisions,
all finite DFA identities, thirty explicit edges, exact input
domains and the dependency graph. This second run completes the
previously failed review. It does not rerun any completed earlier
parent/interface, central, or Delta checker.

| Final artifact | SHA-256 |
|---|---|
| `check_prefix.py` | `e7de93a1ab49d5747c591f0ed6712742ec00b421e819a859ff7640368707cb31` |
| `static_core.py` | `15e36ad2524a93052e0de72f591becf7021d54198da76c8ca8e2ca9090425125` |
| `prefix_raw.log` | `6344ea27ea7670c511ed5d860e6e1d7aae48188fcc995f0c339993ed168b6c5d` |

`prefix_execution_receipt.json` records the actual command and
exit. `prefix_observations.json` contains the complete generated
ledgers and transition certificates. No author checker/result or
sibling review was read.

## Eight terminal supports

For each of the four fixed P_i prefixes, I checked the full
one-step table, not merely the protected-end prose. Each prefix
has canonical length ten and state 2. The whole terminal-zero
word has odd length d+14. Only the first-increment decrement is
non-P. Its displayed actual reply is correct in all four cases:
remove the relevant zero by a merge, or decrement the indicated
2, reaching `(1^4,d,1,0)`. Old Theorem 3 applies because S4 is
OAE, d is odd and at least three, and the tail length is one.

All other child types are P. Ordinary deletions retain protected
EE/NN at even length. The final-N child is independently
certified by prefix state 2, odd E-run seed 4, the EE fixed point,
and suffix NEN ending at state 2. Raw/distinct counts are
14/12 for P1 and P2 and 13/12 for P3 and P4, with exactly the
listed zero-merge and final-merge/drop duplicates.

Both double-zero families have complete valid mex-one proofs.
The shorter `(2,1,1,1,d,0,0)` is all-P; in the longer
`(2,1,1,1,1,d,0,0)` the sole non-P first-decrement child
merges its first pair to the shorter proved family. Their counts
are 12/10 and 14/12; each has the stated sole triple collision.

Both positive-even terminal-zero families are also valid for
**every even c>=2**, including c=2. The shorter is all-P.
The longer's only non-P first-decrement child merges to the
shorter value-one family. The terminal-N exceptions really end
in DFA state 2. Their counts are 11/10 and 13/12, with only
the final-merge/drop duplication. No c=0 base or unproved
odd-parameter value is used.

These are eight exact new value-one families. All first-E,
last-N, and protected ordinary deletion classes are exhausted;
trailing zeros are kept throughout. The full affine collision
checks find no extra endpoint collisions.

## Seven lower bounds and the sixteen-child parent

Each of the four P_i extensions has a literal zero final-deletion
option and a literal one final-decrement option to its proved
support. The odd zero-gap extension uses the longer double-zero
support in the same way. The positive-even extension uses the
longer even support; in the parent application `c=d+1>=4`,
well inside its proved positive-even domain.

The remaining prefix `R=(3,1,1,1)` has top-to-bottom rows
`(6,5,4,3)` and conjugate `(4,4,4,3,2,1)`. Its odd-indexed
row and column lengths are even, so it is OAE. Its zero and
one suffix options are therefore exactly the old P preservation
and specified terminal-zero lift. This establishes the seventh
lower bound. None is promoted from “at least two” to an exact
value two.

The full L table has sixteen raw operations and sixteen
distinct children. Its eight P rows are

`D1,D2,D4,D6,D8,M34,M56,M78`.

Its seven established lower-bound rows are

`D3,D5,D7,M12,M23,M45,M67`.

They all avoid one. Only Drop=T_d is unresolved. Since zero
is already present, the claimed equivalence follows directly
from the complete mex definition. If T is one, only the lower
bound two follows for L. The literal decrement T->I proves
the sufficient implication, but supplies no proof of I=1.

Every entry of the displayed parent DFA identity table agrees
with independently computed seed, EE fixed point and suffix.

## Fourteen-child I table

The I table has seven decrements, six merges and a final
deletion, all distinct for odd d>=3. Its two P rows are D1
and Drop. The four resolved positive replies are:

| Row | Actual target and source |
|---|---|
| D2 | `(1^3,d,1)=1`, Interface, positive odd d |
| M45 | `(1^3,d+2,1)=1`, Interface, odd d+2>=5 |
| M56 | `(1^4,d+2)=1`, Four's positive odd row |
| M67 | `S5=1`, Four's fixed base |

The remaining rows are precisely
`D3,D4,D5,D6,D7,M12,M23,M34`. All their P/N labels and
every prefix-state/least-exponent/seed/suffix entry in the
separate table match. D6 contains the positive even central
parameter d-1>=2; the draft does not invoke an odd-I induction
at that even parameter. Zero is present, so the eight no-one
conditions are necessary and sufficient for I=1. None has
been silently discharged using N status.

## Three failed certificates and rejected P guesses

1. The appended B tuple `(1,1,0,1,1,d,1,1)` merges on
   either side of its internal zero to accepted `X_d(4,2)=2`.
   It is therefore not two. The preceding parent-D4 first
   decrement reaches that tuple, but this does not prove a
   no-two condition for the parent D4 child itself.
2. The parameter-one I instance is S7. Its first-pair merge
   reaches accepted `(2,1^5)=1`, so I1 is not one. This
   rules out that proposed induction base. It says nothing
   against a separate proof beginning at d=3.
3. The shifted S2 suffix is J=`(3,1,1,d,1)`. Its final
   decrement reaches H=`(3,1,1,d,0)`. I independently
   checked H's nine-operation/eight-child table: all children
   are P, the only duplicate is M45=Drop, and the final-N
   exception has exactly the claimed state-8/E^3-to-5/N-to-2
   chain. Thus H=1 and J!=1. The proposed equal-value-one
   shifted premise fails, but the unresolved I=1 statement
   is not refuted.

Finally I.D4, I.M12 and I.M34 all end in state 5. Their
common prefix-state/odd-E/suffix trace is exactly as stated.
They are N; the three discarded P guesses are not accepted
inputs and do not appear as premises in any proof.

## Independence and final severity

The graph orders accepted inputs, terminal supports, seven
lower bounds and then the L conditional mex. The I conditional
reduction and H failure support are independent branches.
Topological elimination succeeds, with no cycle through L,
T, I or the six-left/two-right parent.

**P0=0, P1=0, P2=0 in the author draft.** The one reviewer
parser failure is explicitly retained as execution history.
No SG evaluator, recursive SG calculation, game-tree expansion,
parameter sweep, old test/program execution or CI run occurred.
Approval is limited to the stated conditional scope. Later
publication verification must be byte/diff-only.
