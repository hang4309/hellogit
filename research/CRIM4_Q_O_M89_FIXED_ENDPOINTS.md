# Q: the actual Q2 and R1 endpoints for the O-M89 reply

Author manuscript. Independent review and fresh verification are separate.
Fixed accepted source commit: `714b1451054e5e84dd2c3aa5712091d54ca929b8`.
Every name below is local to its explicitly written tuple.

This note proves exactly the two fixed statements

\[
G(2,0,0,2,2)=2,\qquad G(2,0,0,0,1,2)=2.
\tag{1}
\]

These are actual endpoint proofs, not substitutions into the old
even-parameter-at-least-four or odd-parameter-at-least-three theorems.
The proof uses no value of W, V, O, or the original parent.

## 1. Accepted inputs

The composition-game rules are positive-coordinate decrement (trimming
only resulting leading zeros), adjacent merge, and final-coordinate
deletion. Internal and final zeros remain. See
`CRIM4_COMPOSITION_GAME.md`, Sections 1–2.

For zero values use the already adopted P/N automaton, with initial state
0, columns E,N, and accepting states `{0,1,2,4,10,14,16}`. Its literal
transition data are in `crim4_family_automaton_check.py`; its finite-sweep
program is not run. For a tuple p its canonical word is the concatenation
of `E^(p_i)N` over its coordinates. A rejecting state supplies no exact
positive value.

The exact positive contracts are:

| Contract | Source, domain and actual use |
|---|---|
| G(1,0,0,c,2)=1 | `CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md`, Section 2, equation (2), every even c>=2. Used at actual c=2. |
| G(2,0,0,2,1)=1 | `CRIM4_Q_O_M23_M67_SHARED_REPLY.md`, Section 2, equation (4), the separately proved fixed L2. |
| G(2,0,0,0,t)=1 | `CRIM4_Q_D4_CGAP_OBSTRUCTION.md`, Section 2, equation (5), every positive odd t, with its actual t=1 base. Used at t=1 and t=3. |

Each source is bound to the fixed commit above. In particular the L2
contract is the explicit boundary proof in Section 2, not the older
EvenL theorem whose domain starts at four.

## 2. Complete fixed proof for Q2

Let Q2=(2,0,0,2,2). There are three positive-coordinate decrements,
four adjacent merges and one final deletion: eight raw legal operations.
Exactly M12=M23=M34 coincide. The six distinct children are:

| Operation(s) | Complete child | Canonical word | DFA state | Exact value |
|---|---|---|---:|---:|
| D1 | (1,0,0,2,2) | ENNNEENEEN | 9 | 1 by the first contract at c=2 |
| D4 | (2,0,0,1,2) | EENNNENEEN | 2 | 0 |
| D5 | (2,0,0,2,1) | EENNNEENEN | 8 | 1 by the actual L2 contract |
| M12,M23,M34 | (2,0,2,2) | EENNEENEEN | 2 | 0 |
| M45 | (2,0,0,4) | EENNNEEEEN | 2 | 0 |
| drop | (2,0,0,2) | EENNNEEN | 2 | 0 |

Every displayed state is obtained by the literal automaton transitions
from state zero on the displayed word. The four zero rows end in an
accepting state; the other two values use positive contracts, not their
rejecting states. The list is complete and its value set is exactly
`{0,1}`. Therefore

\[
\boxed{G(Q2)=\operatorname{mex}\{0,1\}=2.}
\tag{2}
\]

## 3. Complete fixed proof for R1

Let R1=(2,0,0,0,1,2). There are three positive-coordinate decrements,
five adjacent merges and one final deletion: nine raw legal operations.
Exactly M12=M23=M34=M45 coincide. The six distinct children are:

| Operation(s) | Complete child | Canonical word | DFA state | Exact value |
|---|---|---|---:|---:|
| D1 | (1,0,0,0,1,2) | ENNNNENEEN | 2 | 0 |
| D5 | (2,0,0,0,0,2) | EENNNNNEEN | 2 | 0 |
| D6 | (2,0,0,0,1,1) | EENNNNENEN | 2 | 0 |
| M12,M23,M34,M45 | (2,0,0,1,2) | EENNNENEEN | 2 | 0 |
| M56 | (2,0,0,0,3) | EENNNNEEEN | 8 | 1 by the third contract at t=3 |
| drop | (2,0,0,0,1) | EENNNNEN | 8 | 1 by the third contract at t=1 |

The D5 move retains all four internal zeros; no trimming is permitted
there. The four zero rows end in accepting state 2. M56 and drop use
the actual positive-odd contract, which explicitly includes t=1.
Thus the complete value set is again `{0,1}`, proving

\[
\boxed{G(R1)=2.}
\tag{3}
\]

## 4. Exact combinations with the unchanged old domains

The old `CRIM4_Q_O_M23_M67_SHARED_REPLY.md`, Section 6.2, equation
(12), proves G(2,0,0,c,2)=2 only for even c>=4. Combining that
unchanged result with (2), by the two disjoint cases c=2 and c>=4,
gives

\[
G(2,0,0,c,2)=2\quad\text{for every even }c\ge2.
\tag{4}
\]

Likewise `CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md`, Section 2,
equation (2), proves G(2,0,0,0,d,2)=2 for odd d>=3. Combining it
with (3), by the cases d=1 and d>=3, gives

\[
G(2,0,0,0,d,2)=2\quad\text{for every positive odd }d.
\tag{5}
\]

Equations (4) and (5) are explicitly assembled domains. They do not
relabel the old theorems as having always included these endpoints.
No W1 or zero-parameter value is assumed. These two supports alone do
not establish any O exclusion, O=2, original D4, general Q, or the
staircase formula. A subsequent manuscript must supply its own complete
legal-option table and the actual one-step use of these supports.

## 5. Verification scope

There are two complete fixed tables, 17 raw operations and 12 rows
summed within those tables; this is not a claim of 12 globally distinct
positions. The two mex deductions are from displayed exact values.
No SG recursion, game-tree search, numerical parameter sweep, CI, or
proof-assistant formalization is used. The accompanying author inventory
only regenerates these two specified one-layer tables and literal words,
checks duplicates and states, and binds source bytes. It is not an
independent acceptance decision.
