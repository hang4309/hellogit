# Q: an even first-decrement family closes O's local M67 row

**Mathematical manuscript.** Fixed accepted repository input:
`40ef6b9aef3663d4e1efbb1dd70541d7291ef0de`.
This author manuscript awaits separate independent review and fresh
verification. Author bookkeeping is not an independent acceptance.

For every even integer c>=4, define

$$Y_c=(1,1,0,0,0,c,1,1),\qquad
V_c=(1,1,1,0,0,c,1,1).$$

We prove

$$\boxed{G(Y_c)=2,\qquad G(V_c)\ne2
\quad(c\ge4\text{ even}).}\tag{1}$$

The second assertion follows from the literal single move
V_c --D3--> Y_c. For odd d>=3, the already identified local M67
child of O_d=(1,1,1,0,0,1,d,1,1) is exactly V_(d+1).
Thus (1) closes that O row on its full required domain.
No c=2 statement about Y or V is asserted.

## 1. Rules, source contracts and acyclic dependencies

The rules are `CRIM4_COMPOSITION_GAME.md`, Sections 1-2:
decrement a positive coordinate by one, trim only resulting leading
zeros, merge adjacent coordinates by their sum, or drop the final
coordinate. All indices in replies are local to the displayed source.

The following are exact already-published contracts at the fixed input.

| Contract | Exact statement and source domain |
|---|---|
| F3 | `CRIM4_Q_D4_U1_OBSTRUCTION.md`, Section 4, (4): G(1,0,0,0,t,1)=2 for positive odd t and 1 for positive even t. |
| F4 | The same note, Section 4, (5): G(1,0,0,0,0,t,1)=2 for positive even t. |
| C-prefix F | `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, Part I Section 7: G(1,1,0,0,c,0,1)=2 for even c>=4, the q=0 case with prefix C=(1,1,0,0) and k=1. No extension to an arbitrary OAE prefix or c=2 is made here. |
| A3 | `CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md`, Section 4, (11): G(1,0,0,0,c,1,0)=2 for every even c>=2. |
| Odd T | The same note, Section 6, (12): G(1,1,0,0,0,t,1,0)=2 for odd t>=3. Its Section 7 consequently gives G(Y_t)!=2 on that odd domain. |
| OAE Y | `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, Theorem 3: an OAE prefix melded with (t,1^n,0) has value one for odd t>=3 and odd n>=1. Used only with the explicit prefix below and n=1. |

One new companion is required:
`CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md`, SHA-256

`e5a45d2d15167d7a0f9f2c43b22585b1f406eca9427b7a6f0f4a8c87ab70789e`.

Its hash was checked before reading. Its Section 3, (3), proves

$$G(T_{3,c})=2,\qquad T_{3,c}=(1,0,0,0,c,2)
\quad(c\ge2\text{ even}).\tag{C}$$

This manuscript uses (C) only at c>=4. Independent acceptance must
include independent acceptance of that companion. The companion
does not use Y, V, or either new support proved below.

The zero-value input is the literal 17-state DFA in
`crim4_family_automaton_check.py`, initial state 0, columns E,N,
accepting states {0,1,2,4,10,14,16}. A rejecting state is never
used to assign a positive value. Its old program is not executed.

The dependency order is old contracts and (C), then S=1, then R=1,
then Y=2, then V!=2. In particular the existing odd Y obstruction
is already proved without an even Y hypothesis. There is no circular
parity induction and no assumption that O or the original parent is two.

## 2. A complete all-P support S

For even c>=4 put

$$S_c=(2,0,0,0,c,0,0).$$

Its two positive coordinates, six adjacent pairs, and drop give nine
operations and four distinct children.

| Operation(s) | Complete child | Value |
|---|---|---:|
| D1 | (1,0,0,0,c,0,0) | 0, DFA state 2 |
| D5 | (2,0,0,0,c-1,0,0) | 0, DFA state 2 |
| M12,M23,M34,M45 | (2,0,0,c,0,0) | 0, DFA state 2 |
| M56,M67,drop | (2,0,0,0,c,0) | 0, DFA state 2 |

The full-domain word identities are given below. Every option is P
and an option exists, so the option-value set is exactly {0} and

$$\boxed{G(S_c)=1\quad(c\ge4\text{ even}).}\tag{2}$$

## 3. A value-one witness R for the final mex

Let

$$R_c=(2,0,0,0,c,1,1),\qquad c\ge4\text{ even}.$$

Its four positive coordinates, six adjacent pairs, and drop give
eleven operations and eight distinct children.

| Operation(s) | Complete child | Why its value is not one |
|---|---|---|
| D1 | (1,0,0,0,c,1,1) | P, value 0 |
| D5 | (2,0,0,0,c-1,1,1) | D7 reaches (2,0,0,0,c-1,1,0), value 1 by the exact OAE Y call below |
| D6 | (2,0,0,0,c,0,1) | D7 reaches S_c=1 by (2) |
| D7 | (2,0,0,0,c,1,0) | P, value 0 |
| M12,M23,M34,M45 | (2,0,0,c,1,1) | P, value 0 |
| M56 | (2,0,0,0,c+1,1) | P, value 0 |
| M67 | (2,0,0,0,c,2) | P, value 0 |
| drop | (2,0,0,0,c,1) | D1 reaches F3(c)=(1,0,0,0,c,1), exactly 1 |

For the D5 reply, set t=c-1>=3 odd. The prefix (2,0,0,0)
has canonical word EENNNN and actual top-to-bottom row lengths
(2,2,2,2); its left-to-right column heights are (4,4).
Every odd-indexed row and column entry is even, so it is OAE.
Melding this prefix with exactly (t,1,0)=Y_t(1) is literal
concatenation of increments, giving the displayed value-one target.
Both source hypotheses t>=3 odd and n=1 odd are satisfied.
No general positive-value preservation by OAE melds is invoked.

Each of the other two replies is also one actual decrement of a
positive coordinate. The table contains zero and excludes one from
every child. Hence

$$\boxed{G(R_c)=1\quad(c\ge4\text{ even}).}\tag{3}$$

## 4. Complete mex proof for the even Y family

Recall Y_c=(1,1,0,0,0,c,1,1), even c>=4. Its five positive
coordinates, seven adjacent pairs, and drop give thirteen operations
and ten distinct children.

| Operation(s) | Complete child | Why its value is not two |
|---|---|---|
| D1 and leading trim | (1,0,0,0,c,1,1) | P, value 0 |
| D2 | (1,0,0,0,0,c,1,1) | Drop reaches F4(c)=(1,0,0,0,0,c,1)=2 |
| D6 | Y_(c-1)=(1,1,0,0,0,c-1,1,1) | D8 reaches old T_(c-1)=2 |
| D7 | (1,1,0,0,0,c,0,1) | M23 reaches (1,1,0,0,c,0,1)=2 by C-prefix F |
| D8 | (1,1,0,0,0,c,1,0) | D1 and trim reaches old A3(c)=(1,0,0,0,c,1,0)=2 |
| M12 | R_c=(2,0,0,0,c,1,1) | Exactly 1 by (3) |
| M23,M34,M45,M56 | (1,1,0,0,c,1,1) | D6 reaches (1,1,0,0,c,0,1)=2 by C-prefix F |
| M67 | (1,1,0,0,0,c+1,1) | D1 and trim reaches F3(c+1)=2 at odd c+1 |
| M78 | (1,1,0,0,0,c,2) | D1 and trim reaches T3(c)=2 by (C) |
| drop | (1,1,0,0,0,c,1) | P, value 0 |

All exclusions with a value-two reply originate in that row's child,
so no multi-edge path is miscounted as a single reply. The proof
has an actual zero option and the actual value-one option R_c.
Every option avoids two; therefore

$$\boxed{G(Y_c)=2\quad(c\ge4\text{ even}).}\tag{4}$$

At c=4 the old T call is at odd 3, the C-prefix F calls are at
even 4, A3 and F4 are at even 4, and F3 is at odd 5. The companion
call is at 4. Each is inside its exact source range. This is a
direct proof for every even c>=4; it neither descends to c=2 nor
claims an unproved c=2 base for Y.

## 5. The actual O-M67 reply and its complete one-layer context

The literal edges for odd d>=3 are

$$O_d=(1,1,1,0,0,1,d,1,1)
\xrightarrow{M67}V_{d+1}
\xrightarrow{D3}Y_{d+1}.$$

The second edge is a single move from the O child. Equation (4)
gives its target value two, so G(V_(d+1))!=2. This is precisely
the required O-local M67 exclusion, including d=3 via c=4.
It is not a claim that O itself has a direct move to Y.

For completeness V_c has six positive coordinates, seven merges,
and drop: fourteen operations, twelve distinct children.

| Operation(s) | Complete child | Information used here |
|---|---|---|
| D1 and leading trim | (1,1,0,0,c,1,1) | Has the C-prefix F value-two reply displayed in Section 4 |
| D2 | (1,0,1,0,0,c,1,1) | P, value 0 |
| D3 | Y_c=(1,1,0,0,0,c,1,1) | Exactly 2 by (4), the successful direct reply |
| D6 | (1,1,1,0,0,c-1,1,1) | P, value 0 |
| D7 | (1,1,1,0,0,c,0,1) | P, value 0 |
| D8 | (1,1,1,0,0,c,1,0) | No exact positive value needed |
| M12 | (2,1,0,0,c,1,1) | P, value 0 |
| M23 | (1,2,0,0,c,1,1) | No exact positive value assumed |
| M34,M45,M56 | (1,1,1,0,c,1,1) | P, value 0 |
| M67 | (1,1,1,0,0,c+1,1) | No exact positive value needed |
| M78 | (1,1,1,0,0,c,2) | No exact positive value needed |
| drop | (1,1,1,0,0,c,1) | No exact positive value needed |

The table is not used to claim an exact mex for V. A single actual
value-two option suffices for its no-two assertion.

## 6. Completeness, exact domains and remaining scope

All four displayed tables list every positive-coordinate decrement,
every adjacent merge and drop. Labels grouped in one row have the
same full affine tuple. For distinct rows, compare tuple lengths and
then solve every coordinate equality (a_i-a'_i)c+(b_i-b'_i)=0.
The solution sets contain no even integer c>=4. This also rules out
an unlisted extra collision at c=4. The four tables have respectively
6,28,45,66 distinct-row pairs, 145 in total, and respectively
9,11,13,14 raw operations, 47 in total. Their 34 distinct rows are
summed within tables, not claimed to be globally unique positions.

For each variable row the canonical word is u E^(c+b) v. The exact
profiles below give q=delta(0,u), r=delta(q,E^(4+b)),
delta(r,EE)=r and the final state. Writing arbitrary c=4+2n proves
the full parity domain. The minimum displayed exponent is 3.
Positive nimbers come only from complete mex reasoning or exact
accepted contracts, never from a rejecting DFA state.

At the fixed input O's remaining noncentral rows were
D2,D8,M12,M23,M67,M89. This manuscript removes exactly M67,
leaving five: D2,D8,M12,M23,M89. For arbitrary fixed odd d>=3,
the central child C_d=(1,1,1,0,0,1,d-1,1,1) remains a separate
condition, making six pointwise conditions. At d=3 its actual O1=2
reply removes it; at larger d the smaller O_(d-2)=2 premise must
first be established. No value of O is assumed or concluded.

The original parent remains 13/18 closed for odd d>=5 and 12/18
at d=3. Original D4, parent equality, general Q=3 and the staircase
formula remain open. This proof does not establish another O row,
an even Y value at c=2, or a parity-neutral Y formula.

No SG evaluator, recursive game tree, numerical parameter sweep,
old mathematical checker or CI is executed. The independent review
and verification records determine acceptance; the author's
one-layer bookkeeping is supporting evidence only.

## 7. Exact canonical-word profiles

The following tables use arbitrary even c=4+2n, n>=0.

### S profiles

| Operations | u | q | 4+b | r=delta(r,EE) | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENNNN` | 7 | 4 | 5 | `NNN` | 2 |
| D5 | `EENNNN` | 2 | 3 | 4 | `NNN` | 2 |
| M12,M23,M34,M45 | `EENNN` | 5 | 4 | 5 | `NNN` | 2 |
| M56,M67,drop | `EENNNN` | 2 | 4 | 2 | `NN` | 2 |

### R profiles

| Operations | u | q | 4+b | r=delta(r,EE) | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENNNN` | 7 | 4 | 5 | `NENEN` | 2 |
| D5 | `EENNNN` | 2 | 3 | 4 | `NENEN` | 8 |
| D6 | `EENNNN` | 2 | 4 | 2 | `NNEN` | 8 |
| D7 | `EENNNN` | 2 | 4 | 2 | `NENN` | 2 |
| M12,M23,M34,M45 | `EENNN` | 5 | 4 | 5 | `NENEN` | 2 |
| M56 | `EENNNN` | 2 | 5 | 4 | `NEN` | 2 |
| M67 | `EENNNN` | 2 | 4 | 2 | `NEEN` | 2 |
| drop | `EENNNN` | 2 | 4 | 2 | `NEN` | 5 |

### Y profiles

| Operations | u | q | 4+b | r=delta(r,EE) | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENNNN` | 7 | 4 | 5 | `NENEN` | 2 |
| D2 | `ENNNNN` | 3 | 4 | 9 | `NENEN` | 12 |
| D6 | `ENENNNN` | 13 | 3 | 15 | `NENEN` | 12 |
| D7 | `ENENNNN` | 13 | 4 | 12 | `NNEN` | 12 |
| D8 | `ENENNNN` | 13 | 4 | 12 | `NENN` | 12 |
| M12 | `EENNNN` | 2 | 4 | 2 | `NENEN` | 5 |
| M23,M34,M45,M56 | `ENENNN` | 10 | 4 | 2 | `NENEN` | 5 |
| M67 | `ENENNNN` | 13 | 5 | 15 | `NEN` | 12 |
| M78 | `ENENNNN` | 13 | 4 | 12 | `NEEN` | 12 |
| drop | `ENENNNN` | 13 | 4 | 12 | `NEN` | 14 |

### V profiles

| Operations | u | q | 4+b | r=delta(r,EE) | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENENNN` | 10 | 4 | 2 | `NENEN` | 5 |
| D2 | `ENNENNN` | 5 | 4 | 5 | `NENEN` | 2 |
| D3 | `ENENNNN` | 13 | 4 | 12 | `NENEN` | 9 |
| D6 | `ENENENNN` | 3 | 3 | 11 | `NENEN` | 14 |
| D7 | `ENENENNN` | 3 | 4 | 9 | `NNEN` | 14 |
| D8 | `ENENENNN` | 3 | 4 | 9 | `NENN` | 9 |
| M12 | `EENENNN` | 5 | 4 | 5 | `NENEN` | 2 |
| M23 | `ENEENNN` | 12 | 4 | 12 | `NENEN` | 9 |
| M34,M45,M56 | `ENENENN` | 7 | 4 | 5 | `NENEN` | 2 |
| M67 | `ENENENNN` | 3 | 5 | 11 | `NEN` | 9 |
| M78 | `ENENENNN` | 3 | 4 | 9 | `NEEN` | 9 |
| drop | `ENENENNN` | 3 | 4 | 9 | `NEN` | 12 |

## 8. Fixed accepted source hashes

| Repository path | SHA-256 |
|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `research/CRIM4_Q_D4_U1_OBSTRUCTION.md` | `144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0` |
| `research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `research/CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md` | `c7e6df9c3f4b0cd2e80b2ffaea771cc7c443b62d37c3ff83205c4b7b66237055` |
| `research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
| `research/CRIM4_Q_D4_O_TWO_REDUCTION.md` | `04b742e5e4b7a846a7f11d65b3360bbf2b3077b12db3c5eeaf9d937d328405a8` |
| `research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md` | `d74d3c34e46f2e85a2b13797eba62714806a74f36fc497dc422c57bb450266f9` |
