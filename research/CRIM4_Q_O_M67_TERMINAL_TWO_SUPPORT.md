# Q: two even terminal-two supports for the O-M67 continuation

**Mathematical manuscript.** Fixed accepted repository input:
`40ef6b9aef3663d4e1efbb1dd70541d7291ef0de`.
This is an author proof; independent acceptance belongs to the separate
review and fresh-verification records, not to the author's checker.

For every positive even integer c>=2 define

$$T_{2,c}=(1,0,0,c,2),\qquad T_{3,c}=(1,0,0,0,c,2).$$

We prove the precise statements

$$\boxed{G(T_{2,c})=1,\qquad G(T_{3,c})=2
\quad(c\ge2\text{ even}).}\tag{1}$$

In particular the literal move

$$(1,1,0,0,0,c,2)\xrightarrow{D1\text{ and leading trim}}
T_{3,c}$$

proves that the displayed source is not of value two. No value of
O, its M67 child, the original parent, or general Q is assumed or
concluded here. These two short supports do not by themselves close
an O residual row.

## 1. Rules and exact accepted inputs

The rules are `CRIM4_COMPOSITION_GAME.md`, Sections 1-2: decrement
one positive coordinate, trimming only resulting leading zeros;
merge any adjacent pair by summing it; or delete the last coordinate.
Internal and terminal zeros remain. Every operation index below is
local to the tuple on which it acts.

Only the following old positive-value statements are imported.

| Contract | Exact source and domain |
|---|---|
| F2 | `CRIM4_Q_TERMINAL_TWO_SUPPORT.md`, Section 2, (6): G(1,0,0,t,1)=1 for positive odd t and 2 for positive even t. Its actual t=1 base is proved there. |
| F1 | The same Section 2, (6): G(1,0,t,1)=1 for positive even t. |
| F3 | `CRIM4_Q_D4_U1_OBSTRUCTION.md`, Section 4, (4): G(1,0,0,0,t,1)=1 for positive even t, including t=2. |
| Hooks | `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, Part III, stated hook input: G(1,0^k,t)=3 if k+t is even and 0 otherwise, for k>=0 and t>=1. Used only at k=2,3 and even t=c,c+2. |

For zero values use the accepted literal 17-state DFA in
`crim4_family_automaton_check.py`, with start state 0, columns E,N
and accepting states {0,1,2,4,10,14,16}. Its old program is not
executed. A rejecting state never supplies an exact positive value.

The dependency order is old inputs -> T2 -> T3 -> the displayed
source exclusion. Neither proof uses induction or a value of any
longer current candidate.

## 2. Complete direct proof of T2=1

For c>=2 even, T2 has three positive-coordinate decrements, four
adjacent merges and one final deletion: eight raw operations and
six distinct children.

| Operation(s) | Complete child | Why its value is not one |
|---|---|---|
| D1, with leading trim | (c,2) | P, value 0 by the whole-domain identity in Section 4 |
| D4 | (1,0,0,c-1,2) | Its D5 reaches F2(c-1)=(1,0,0,c-1,1), exactly 1 |
| D5 | F2(c)=(1,0,0,c,1) | Exactly 2 by the accepted even F2 formula |
| M12,M23,M34 | (1,0,c,2) | Its D4 reaches F1(c)=(1,0,c,1), exactly 1 |
| M45 | (1,0,0,c+2) | Hook value 3, k=2 |
| drop | (1,0,0,c) | Hook value 3, k=2 |

Both reply decrements act on a final coordinate equal to 2 and are
legal. At the smallest c=2, the first reply uses the actual accepted
F2(1)=1. The second uses F1(2)=1. The hook arguments are 2 and 4,
inside the positive-parameter domain.

The table supplies zero and excludes one from every child, hence

$$\boxed{G(T_{2,c})=1\quad(c\ge2\text{ even}).}\tag{2}$$

## 3. Complete direct proof of T3=2

T3 has three positive-coordinate decrements, five adjacent merges
and one final deletion: nine raw operations and six distinct children.

| Operation(s) | Complete child | Exact value |
|---|---|---:|
| D1, with leading trim | (c,2) | 0 by Section 4 |
| D5 | (1,0,0,0,c-1,2) | 0 by Section 4, including c=2 |
| D6 | F3(c)=(1,0,0,0,c,1) | 1 by the accepted F3 formula |
| M12,M23,M34,M45 | T2(c)=(1,0,0,c,2) | 1 by (2) |
| M56 | (1,0,0,0,c+2) | 0 by the hook formula, k=3 |
| drop | (1,0,0,0,c) | 0 by the same hook formula |

This is the entire option set, whose value set is exactly {0,1}.
Therefore its mex is two and

$$\boxed{G(T_{3,c})=2\quad(c\ge2\text{ even}).}\tag{3}$$

The c=2 step uses F3(2), T2(2), and the literal zero-valued child
(1,0,0,0,1,2). It makes no call to a positive theorem restricted
to c>=4 and assumes no missing c=0 or c=1 value of T2 or T3.

## 4. Exact zero identities and the real c=2 transient

Write delta for the literal DFA transition function. For every even
c=2+2n, n>=0, the word of the bare child (c,2) is E^c NEEN.
The first EE takes 0 to 2, EE fixes 2, and NEEN takes 2 to 2.
Thus the full domain has accepting state 2.

The other required zero child of T3 has word

$$\texttt{ENNNN}\ E^{c-1}\ \texttt{NEEN}.$$

The prefix takes 0 to 7. Since c-1=1+2n, the first E takes 7 to 8,
EE fixes 8, and NEEN takes 8 to 2. This proves its zero value for
every c>=2, including the actual exponent 1 at c=2.

For full transparency, the nonzero central child of T2 does **not**
have the same initial profile. Its prefix ENNN takes 0 to 3. At
c=2 its single E gives state 6 and NEEN ends at state 5. Another
EE takes 6 to 11; EE then fixes 11, and NEEN ends at state 12.
Thus the final state is 5 at c=2 and 12 at c>=4. Both reject, but
neither rejection is the reason for excluding one: that exclusion
comes from the actual F2(c-1)=1 reply in Section 2.

Every other row's canonical word and exact seed/EE/suffix identity
are recorded in the appended profiles and author observations.
Their positive values are justified solely by Sections 1-3.

## 5. Completeness, collisions and literal source exclusion

For each table all positive coordinates, all adjacent pairs and the
last-coordinate deletion are listed. Merging at any edge of the
initial zero block produces exactly the displayed shorter-zero row.
There is no other collision: the trimmed child has length two; the
two full-length decrement children differ in the last entry (2 vs 1);
among the three other shorter children, the zero-block merge has a
positive entry where each hook has zero, and the two hooks have
distinct final entries c+2 and c. These distinctions hold at c=2
as well as at every larger even c. The author bookkeeping solves
all 30 affine row-pair equalities exactly on even c>=2.

The source in the introduction is

$$L_c=(1,1,0,0,0,c,2).$$

Decrementing its first 1 produces one leading zero, which is trimmed;
the following 1 remains, as do the three internal zeros. Hence the
one-step target is exactly T3(c). By (3), L has an option of value
two and cannot itself have value two. This is a source-specific
exclusion; it is not a value-preservation rule for deleting a prefix.

No SG evaluator, recursive game tree, numerical parameter sweep,
old mathematical checker, or CI is used. The mathematical conclusion
is the pair of infinite formulas (1) and this one literal exclusion.

## 6. Fixed source hashes

| Accepted repository path | SHA-256 |
|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `research/CRIM4_Q_TERMINAL_TWO_SUPPORT.md` | `63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f` |
| `research/CRIM4_Q_D4_U1_OBSTRUCTION.md` | `144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0` |
| `research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |

## 7. Complete canonical-word profiles
Every profile uses even c=2+2n. The sole transient is written explicitly.
| Table/operations | u | q | Initial exponent | Initial run state | EE image | v | Final state |
|---|---|---:|---:|---:|---:|---|---|
| T2 D1 | `` | 0 | 2 | 2 | 2 | `NEEN` | 2 |
| T2 D4 | `ENNN` | 3 | 1 | 6 | 11 | `NEEN` | 5 at c=2; 12 at c>=4 |
| T2 D5 | `ENNN` | 3 | 2 | 9 | 9 | `NEN` | 12 |
| T2 M12,M23,M34 | `ENN` | 7 | 2 | 5 | 5 | `NEEN` | 5 |
| T2 M45 | `ENNN` | 3 | 4 | 9 | 9 | `N` | 12 |
| T2 drop | `ENNN` | 3 | 2 | 9 | 9 | `N` | 12 |
| T3 D1 | `` | 0 | 2 | 2 | 2 | `NEEN` | 2 |
| T3 D5 | `ENNNN` | 7 | 1 | 8 | 8 | `NEEN` | 2 |
| T3 D6 | `ENNNN` | 7 | 2 | 5 | 5 | `NEN` | 8 |
| T3 M12,M23,M34,M45 | `ENNN` | 3 | 2 | 9 | 9 | `NEEN` | 9 |
| T3 M56 | `ENNNN` | 7 | 4 | 5 | 5 | `N` | 2 |
| T3 drop | `ENNNN` | 7 | 2 | 5 | 5 | `N` | 2 |
