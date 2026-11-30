# Q: a terminal-zero value-one reply for the O-M12 D5 child

**Status:** frozen author manuscript, pending independent review and verification.
Fixed accepted input: `30f25b37b1f39a9080e8f2e5ce915bb01853c821`.
The letters below are local names for their complete displayed tuples.

For every odd integer d>=3, define

\[
Z_d=(2,1,0,0,0,d,1,0),\qquad
J_d=(2,1,0,0,0,d,1,1).
\]

This note proves

\[
\boxed{G(Z_d)=1,\qquad G(J_d)\ne1\quad(d\ge3\text{ odd}).}\tag{1}
\]

The second conclusion uses the actual last-coordinate decrement
`J_d --D8--> Z_d`. It does not assign an exact value to J, prove the
O-M12 child itself equal to one, or close any O row by itself.

## 1. Exact accepted inputs

The legal moves are positive-coordinate decrement, trimming only newly
leading zeros; adjacent merge; and deletion of the final coordinate.
Internal and final zeros remain. These are the rules in
[the composition-game encoding](CRIM4_COMPOSITION_GAME.md), Sections 1-2.

The canonical word of `(a_1,...,a_r)` is
`E^(a_1) N ... E^(a_r) N`. The literal transition table in
`crim4_family_automaton_check.py` has initial state 0 and accepting states
`{0,1,2,4,10,14,16}`. Its accepted classification supplies only value
zero versus nonzero. The old program is read as literal data and is not
executed.

The sole exact positive-value input is

\[
T_d=(1,1,0,0,0,d,1,0),\qquad
G(T_d)=2\quad(d\ge3\text{ odd}),\tag{2}
\]

proved in [the O-D6 first-decrement obstruction](CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md),
Section 6, equation (12). The complete tuple and parameter are unchanged
in its use below. The source includes d=3; neither a T1 value nor an
extension of any c>=4 theorem to c=2 is used.

## 2. Complete one-layer table of Z

Exactly coordinates 1,2,6,7 of Z are positive. Four decrements, seven
adjacent merges and final deletion give twelve raw operations. There
are eight distinct children. The complete table is:

| Operation(s) | Complete child | Exact value and reason |
|---|---|---|
| D1 | (1,1,0,0,0,d,1,0) | 2 by the exact old T contract (2) |
| D2 | (2,0,0,0,0,d,1,0) | 0, DFA state 2 |
| D6 | (2,1,0,0,0,d-1,1,0) | 0, DFA state 2 |
| D7 | (2,1,0,0,0,d,0,0) | 0, DFA state 2 |
| M12 | (3,0,0,0,d,1,0) | 0, DFA state 2 |
| M23,M34,M45,M56 | (2,1,0,0,d,1,0) | 0, DFA state 2 |
| M67 | (2,1,0,0,0,d+1,0) | 0, DFA state 2 |
| M78,drop | (2,1,0,0,0,d,1) | 0, DFA state 2 |

D1 changes the initial 2 to 1; there is no leading-zero trimming in
that move. D7 retains both terminal zeros. The M78/drop row retains
the final 1, so it is distinct from every terminal-zero row.

The only duplicate groups are the four zero-block merges and the
M78/drop pair displayed above. To see that there is no additional
collision, first separate the length-eight decrement children from the
length-seven merge/deletion children. Among the four decrement rows,+D1 has first entry 1, D2 has second entry 0, and the other two have
different central and penultimate entries. Among the shorter rows,+M12 has first entry 3. The zero-block merge has its positive variable
in coordinate 5, where the final two shorter rows have zero. Those
last two rows have different last entries, 0 and 1. All these
distinctions hold for every d>=3, including d=3.

## 3. Whole-domain zero identities

Write a child's canonical word as `u E^e v`. In the following table,
q is the state after u and the seed exponent is the actual least
exponent at d=3. Every displayed seed state is fixed by reading EE.
Because d is odd and rises by two, these are exact identities on the
entire domain, not parameter samples.

| Operations | u | q | Seed exponent | Seed state | EE image | v | Final state |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `ENENNNN` | 13 | 3 | 15 | 15 | `NENN` | 9 |
| D2 | `EENNNNN` | 5 | 3 | 8 | 8 | `NENN` | 2 |
| D6 | `EENENNNN` | 2 | 2 | 2 | 2 | `NENN` | 2 |
| D7 | `EENENNNN` | 2 | 3 | 4 | 4 | `NNN` | 2 |
| M12 | `EEENNNN` | 5 | 3 | 8 | 8 | `NENN` | 2 |
| M23,M34,M45,M56 | `EENENNN` | 5 | 3 | 8 | 8 | `NENN` | 2 |
| M67 | `EENENNNN` | 2 | 4 | 2 | 2 | `NN` | 2 |
| M78,drop | `EENENNNN` | 2 | 3 | 4 | 4 | `NEN` | 2 |

In particular the central d-1 child uses seed exponent 2, while the
d+1 child uses seed exponent 4. Their zero conclusions include the
actual d=3 endpoint directly. No positive-value claim is inferred
from the rejecting state 9 in the first row; its value two comes
solely from the old theorem (2).

## 4. Mex and the literal reply

The complete table has option-value set exactly `{0,2}`. It contains
zero and excludes one in every row. Therefore its mex is one,
proving the first statement of (1).

The eighth coordinate of J is 1, so its legal D8 move gives

\[
(2,1,0,0,0,d,1,1)
\xrightarrow{D8}
(2,1,0,0,0,d,1,0)=Z_d.
\]

A position with a value-one option cannot itself have value one.
This proves the second statement of (1) on exactly the same odd
d>=3 domain. The proof uses no induction or unproved smaller J value.

For orientation only, O's M12 child is
`P_d=(2,1,0,0,1,d,1,1)`. Its local D5 move reaches J. Thus this note
supplies the no-one certificate for that particular child in a
possible complete mex proof of P. The two-edge path
`P_d --D5--> J_d --D8--> Z_d` is not a value-one option of P and
does not prove P=1 on its own. No O=2, original-parent equality,
general Q=3 or staircase conclusion is claimed here.

## 5. Exact source bindings and author evidence

The source bytes below were retrieved at the fixed commit with
`git show` and SHA-256 hashed. All positive reasoning is relative
to the exact accepted contract (2).

| Source path | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| research/crim4_family_automaton_check.py | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| research/CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md | `c7e6df9c3f4b0cd2e80b2ffaea771cc7c443b62d37c3ff83205c4b7b66237055` |

The author bookkeeping reconstructs this one complete table, checks
all 28 pairs of distinct rows as exact affine equations on the whole
odd domain, records all eight canonical-word identities, and checks
the two literal orientation/reply edges above. These are symbolic
proof-object counts, not SG samples or independent-review decisions.
The only exact positive theorem use is the identity substitution
d to d in (2), which preserves the lower bound and parity.

No SG evaluator, recursive game-tree expansion, numerical parameter
sweep, old mathematical checker/certificate or CI is used. The
author's code and outputs are supporting bookkeeping and do not
constitute independent acceptance.
