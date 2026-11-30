# Q: a value-one terminal child and two value-two drop replies for C

**Author mathematical manuscript; independent acceptance is separate.**
Fixed accepted input: `ad41ccec394051a4014da064dd8f3180041d728f`.

For every odd integer d>=3 define the three exact local families

$$\begin{aligned}
T1_d&=(1,0,1,0,0,1,d,0,0),\\
J0_d&=(1,0,0,1,d,0),\\
J4_d&=(1,0,0,0,0,1,d,0).
\end{aligned}$$

We prove, with the precise companion premise below for J4 only,

$$\boxed{G(T1_d)=1,\qquad G(J0_d)=G(J4_d)=2
\quad(d\ge3\text{ odd}).}\tag{1}$$

These give the actual value-one terminal decrement and two actual
value-two replies from children of

$$C_d=(1,0,1,0,0,1,d,0,1).$$

This note does not assert a value of C. Each of the three support
proofs is a direct complete mex argument, with no new induction.

## 1. Exact contracts and dependency boundary

The complete rules are `CRIM4_COMPOSITION_GAME.md`, Sections 1-2:
positive-coordinate decrement with only resulting leading-zero
trimming, adjacent merge, and drop of the final coordinate. Internal
and final zeros remain. Reply indices are local to the tuple beside
the reply.

Abbreviate `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` by Four and
`CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` by S2. The positive old inputs are:

| Contract | Exact accepted tuple, source and domain |
|---|---|
| Old R | `CRIM4_Q_O_M12_RIGHT_SUPPORT.md`, Section 2, (4): G(2,0,0,1,d,0,0)=1 for odd d>=3. |
| Odd L | S2 Section 2.1, (2.1): G(1,d,0)=3 for every positive odd d. Used at d>=3. |
| Two-zero even rectangle | Four Part III Section 2, (2.3): G(1,0,0,c,0)=1 for every positive even c. Used at c=d+1>=4. |
| Short H | Four Part II Section 2, (2.2): G(1,0,0,1,d)=1 for every positive odd d. Used at d>=3. |
| Four-zero even rectangle | `CRIM4_Q_D4_U1_OBSTRUCTION.md`, Section 3, (3): G(1,0,0,0,0,c,0)=1 for every positive even c. Used at c=d+1>=4. |

The only new companion premise is the frozen mathematical manuscript
`CRIM4_Q_O_D2_SHORT_SUPPORT.md`, SHA-256

`010a6b0f083f142b83b39054c09d0133a617c84b51c1d75964efdbf08ade5255`.

Its bytes were hash-checked before its mathematical text was read.
Only its Section 2 and (1) contract is imported:

$$G(L_d)=1,\qquad L_d=(1,0,0,0,0,1,d),
\quad d\ge1\text{ odd}.\tag{C}$$

Here it is used only at the unchanged odd d>=3. Independent
acceptance of the J4 assertion requires independent acceptance of
that exact companion as well. The companion proves L from its
actual old d=1 base and old contracts, without T1, J0, J4 or C.
Thus the dependency is acyclic. T1 and J0 require no new companion.

Only zero/nonzero information is taken from the accepted literal
17-state DFA, initial state 0, E/N columns, accepting states
{0,1,2,4,10,14,16}. Its literal data are read by AST from
`crim4_family_automaton_check.py`; the old program is not executed.
Rejecting states never provide exact positive values.

## 2. The actual terminal-decrement child T1 equals one

T1 has four positive coordinates, eight adjacent pairs and drop:
thirteen raw operations and eight distinct children.

| Operation(s) | Complete child | Why its value is not one |
|---|---|---|
| D1 and leading trim | (1,0,0,1,d,0,0) | P, value 0 |
| D3 | (1,0,0,0,0,1,d,0,0) | P, value 0 |
| D6 | (1,0,1,0,0,0,d,0,0) | P, value 0 |
| D7 | (1,0,1,0,0,1,d-1,0,0) | P, value 0 |
| M12,M23 | (1,1,0,0,1,d,0,0) | M12 reaches (2,0,0,1,d,0,0)=1 by Old R |
| M34,M45,M56 | (1,0,1,0,1,d,0,0) | P, value 0 |
| M67 | (1,0,1,0,0,d+1,0,0) | P, value 0 |
| M78,M89,drop | (1,0,1,0,0,1,d,0) | P, value 0 |

The exceptional child's initial adjacent entries are 1 and 1.
Their merge gives exactly Old R, preserving both final zeros.
Thus this child avoids one. Every other child is zero, so the
complete table contains zero and excludes one. Hence G(T1_d)=1.
T1 is not asserted to have only P children: its exceptional row
has rejecting DFA state 9.

## 3. The two-zero-gap J0 drop target equals two

J0 has three positive coordinates, five adjacent pairs and drop:
nine raw operations and six distinct children.

| Operation(s) | Complete child | Exact value |
|---|---|---:|
| D1 and leading trim | (1,d,0) | 3, Odd L |
| D4 | (1,0,0,0,d,0) | 0, DFA |
| D5 | (1,0,0,1,d-1,0) | 0, DFA |
| M12,M23,M34 | (1,0,1,d,0) | 0, DFA |
| M45 | (1,0,0,d+1,0) | 1, two-zero even rectangle |
| M56,drop | (1,0,0,1,d) | 1, Short H |

All positive values are old exact contracts. The parameter d+1 is
even and at least four, and d is positive odd. Thus the complete
option-value set is exactly {0,1,3}, whose mex is two:

$$G(J0_d)=2.\tag{3}$$

The final zero of J0 is an actual coordinate. Its last merge and
its drop agree, but neither is identified with a decrement of d.

## 4. The four-zero-gap J4 drop target equals two

J4 has three positive coordinates, seven adjacent pairs and drop:
eleven raw operations and six distinct children.

| Operation(s) | Complete child | Exact value |
|---|---|---:|
| D1 and leading trim | (1,d,0) | 3, Odd L |
| D6 | (1,0,0,0,0,0,d,0) | 0, DFA |
| D7 | (1,0,0,0,0,1,d-1,0) | 0, DFA |
| M12,M23,M34,M45,M56 | (1,0,0,0,1,d,0) | 0, DFA |
| M67 | (1,0,0,0,0,d+1,0) | 1, four-zero even rectangle |
| M78,drop | L_d=(1,0,0,0,0,1,d) | 1, exact companion (C) |

The last row uses the full tuple L_d from (C), not a row with one
fewer zero. The parameter remains odd d>=3. The other positive
one input uses even d+1>=4. Therefore this complete option-value
set is again exactly {0,1,3}, establishing G(J4_d)=2.

At d=3 the two central decrement children in Sections 3-4 contain
the actual coordinate d-1=2 and are P by their own minimum-seed
identities. No positive theorem is extended to an excluded endpoint,
and no unproved J0_1 or J4_1 value is assumed.

## 5. Actual applications to C and exact scope

The three literal application edges are

$$\begin{aligned}
C_d&\xrightarrow{D9}T1_d,\\
(1,0,0,1,d,0,1)&\xrightarrow{\mathrm{drop}}J0_d,\\
(1,0,0,0,0,1,d,0,1)&\xrightarrow{\mathrm{drop}}J4_d.
\end{aligned}$$

The last two sources are respectively C's D1 and D3 children.
Each of them has a value-two option and is therefore not two.
The first edge supplies a genuine value-one option of C. A path
from C through either drop-reply source is two moves and is not
counted as a direct option of C of value two.

The other C exclusions remain outside this note. No C=2, O-local
D2 exclusion, O equality, original-parent equality, general Q=3 or
staircase formula is inferred from these three supports alone.

## 6. Complete one-layer and whole-domain evidence

The tables list all positive-coordinate decrements, adjacent merges
and drops. Their duplicate groups are exactly those shown. All
distinct-row collisions are ruled out by full tuple lengths and
simultaneous affine coordinate equations on odd d>=3, including
the endpoint d=3. There are 28+15+15=58 row-pair comparisons.

For every child the canonical word is u E^(d+b) v. Appendix A gives
q=delta(0,u), the actual least exponent 3+b, seed
r=delta(q,E^(3+b)), delta(r,EE)=r and the final state. Every odd
d>=3 is 3+2n, proving the identities for all n>=0. All 20 children
here are variable; there are no fixed child words in this count.

The author evidence checks three complete tables, 33 raw operations,
20 rows summed within tables, 58 pair equations, 20 actual minimum
seed/EE/suffix profiles and four literal reply/application edges.
Its pre-execution script snapshots, actual UTC/argv/exit code and
raw streams are preserved in `runs/c_support_author/`.

The author does not assign independent acceptance. No SG evaluator,
recursive game tree, numerical parameter sweep, old mathematical
checker/certificate or CI is executed. Positive values are proved
by the complete mex arguments and exact contracts above.

## Appendix A. Actual whole-domain child profiles

### T1_odd

| Operations | u | q | Minimum exponent | r=EE(r) | v | Final |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENNNEN` | 10 | 3 | 4 | `NNN` | 2 |
| D3 | `ENNNNNEN` | 10 | 3 | 4 | `NNN` | 2 |
| D6 | `ENNENNNN` | 2 | 3 | 4 | `NNN` | 2 |
| D7 | `ENNENNNEN` | 5 | 2 | 5 | `NNN` | 2 |
| M12,M23 | `ENENNNEN` | 3 | 3 | 11 | `NNN` | 9 |
| M34,M45,M56 | `ENNENNEN` | 8 | 3 | 5 | `NNN` | 2 |
| M67 | `ENNENNN` | 5 | 4 | 5 | `NNN` | 2 |
| M78,M89,drop | `ENNENNNEN` | 5 | 3 | 8 | `NN` | 2 |

### J0_odd

| Operations | u | q | Minimum exponent | r=EE(r) | v | Final |
|---|---|---:|---:|---:|---|---:|
| D1 | `EN` | 3 | 3 | 11 | `NN` | 12 |
| D4 | `ENNNN` | 7 | 3 | 8 | `NN` | 2 |
| D5 | `ENNNEN` | 10 | 2 | 2 | `NN` | 2 |
| M12,M23,M34 | `ENNEN` | 5 | 3 | 8 | `NN` | 2 |
| M45 | `ENNN` | 3 | 4 | 9 | `NN` | 9 |
| M56,drop | `ENNNEN` | 10 | 3 | 4 | `N` | 8 |

### J4_odd

| Operations | u | q | Minimum exponent | r=EE(r) | v | Final |
|---|---|---:|---:|---:|---|---:|
| D1 | `EN` | 3 | 3 | 11 | `NN` | 12 |
| D6 | `ENNNNNN` | 7 | 3 | 8 | `NN` | 2 |
| D7 | `ENNNNNEN` | 10 | 2 | 2 | `NN` | 2 |
| M12,M23,M34,M45,M56 | `ENNNNEN` | 5 | 3 | 8 | `NN` | 2 |
| M67 | `ENNNNN` | 3 | 4 | 9 | `NN` | 9 |
| M78,drop | `ENNNNNEN` | 10 | 3 | 4 | `N` | 8 |

## Appendix B. Fixed accepted source hashes

| Source under research/ | SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |
| `CRIM4_Q_D4_U1_OBSTRUCTION.md` | `144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0` |
| `CRIM4_Q_O_M12_RIGHT_SUPPORT.md` | `2f4b251fc9b079013973df963b32f37c3a8da6894d59528adf9608e74194ff8b` |
