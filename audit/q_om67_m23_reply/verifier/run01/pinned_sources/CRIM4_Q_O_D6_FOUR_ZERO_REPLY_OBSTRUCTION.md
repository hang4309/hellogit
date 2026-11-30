# Q: the four-zero child cannot supply the O-D6 value-two reply

**Mathematical manuscript.** Independent acceptance is recorded in the
accompanying audit, not asserted by this author's bookkeeping script.
Fixed repository input: `72d33fcc7e748547fafff40c010b604be76cd7a2`.

For every odd integer d>=3 define

$$U_d=(1,1,1,0,0,0,d,1,1),\qquad
Z_d=(1,1,0,0,0,0,d,1,1).$$

Here U is the **local D6 child of O**, where
`O=(1,1,1,0,0,1,d,1,1)`. Its local D3 move reaches Z.
This note proves

$$\boxed{G(1,1,0,0,0,0,d,2)=2,\qquad G(Z_d)\ne2.}\tag{1}$$

The actual reply is `Z --M89--> (1,1,0,0,0,0,d,2)`.
It excludes Z as a possible value-two option of U. The two-edge
path from U through Z does not provide a single value-two reply from U.
Neither U!=2 nor O=2, original D4, the original parent, or Q=3 is proved.

## 1. Rules, exact inputs, and dependency order

All operation indices are local to the displayed tuple. The legal moves
are: decrement a positive entry and trim only leading zeros; merge an
adjacent pair by summing it; or delete the final entry. Internal and
terminal zeros are retained. These are the rules in
`CRIM4_COMPOSITION_GAME.md`, Sections 1-2.

The following are the only imported positive-nimber formulas.

| Contract | Exact source and domain |
|---|---|
| Bare terminal two | `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md`, Section 2.4: G(t,2)=2 for odd t>=3. |
| Hook | `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, Part III, hook input: G(1,0^k,t)=3 if k+t is even, and 0 otherwise, for k>=0 and t>=1. Here k=4 and positive even t=c or c+2. |
| F3 | `CRIM4_Q_D4_U1_OBSTRUCTION.md`, (4): G(1,0,0,0,t,1)=1 for positive even t, including t=2. |
| F4 | The same file, (5): G(1,0,0,0,0,t,1)=1 for positive odd t, and 2 for positive even t. The actual t=1 base belongs to that proof. |
| Old J | `CRIM4_Q_D4_CGAP_OBSTRUCTION.md`, Section 2, (5): G(2,0,0,0,t)=1 for every positive odd t. |
| Old L | The same file, Section 3, (6): G(1,1,0,0,0,t)=2 for every positive odd t. This L is distinct from the new terminal-two L below. |
| Old N | The same file, Section 5, (8): G(1,1,0,0,0,t,0)=1 for odd t>=3. |
| C terminal two | `CRIM4_Q_LEFT_ZERO_BOUNDARY.md`, Section 5, (6): G(1,1,0,0,t,2)=2 for odd t>=3. Its proof is independent of the unresolved boundary family in that note. |

The automaton input is the literal table in
`crim4_family_automaton_check.py`, with initial state 0, columns E,N,
and accepting set `{0,1,2,4,10,14,16}`. It is used only to prove
value zero or record nonzero status. No positive value is inferred
from a rejecting state.

We prove in order

$$R_d=(2,0,0,0,d,2)=2,\quad
A_c=(1,0,0,0,0,c,2)=1\ (c\ge2\text{ even}),$$
$$L_d=(1,1,0,0,0,d,2)=1,\quad
B_d=(1,1,0,0,0,0,d,2)=2\ (d\ge3\text{ odd}).$$

The notation `=j` in this dependency display means Grundy value j.
These are four exact tuple families, not assertions about arbitrary
zero blocks or OAE prefixes. Each proof below is a direct complete mex
argument; no new induction, assumed positive value at d=1, or value of
U, Z, O, or any other current candidate is used.

## 2. The short R family has value two

For odd d>=3, R has three positive entries, five adjacent pairs,
and a final entry: nine operations and six distinct children.

| Operation(s) | Complete child | DFA state | Exact value |
|---|---|---:|---|
| D1 | (1,0,0,0,d,2) | 2 | 0 |
| D5 | (2,0,0,0,d-1,2) | 2 | 0 |
| D6 | (2,0,0,0,d,1) | 2 | 0 |
| M12,M23,M34,M45 | (2,0,0,d,2) | 2 | 0 |
| M56 | (2,0,0,0,d+2) | 8 | 1 by Old J |
| drop | (2,0,0,0,d) | 8 | 1 by Old J |

The zero facts hold uniformly, including central d-1=2, by Section 6.
The full option-value set is exactly `{0,1}`, so

$$\boxed{G(R_d)=2\quad(d\ge3\text{ odd}).}\tag{2}$$

One secondary consequence is that `(2,0,0,0,d,1,1)` is not of value
two: its M67 move reaches R. This is a separate source tuple, not U.

## 3. An even-parameter support has value one, including c=2

Let c>=2 be even and put `A_c=(1,0,0,0,0,c,2)`.
Its three positive decrements, six adjacent merges, and drop give
ten operations and six distinct children.

| Operation(s) | Complete child | DFA state | Why it is not one |
|---|---|---:|---|
| D1 and leading trim | (c,2) | 2 | P, value 0 |
| D6 | (1,0,0,0,0,c-1,2) | 5 at c=2; 12 at c>=4 | D7 reaches F4(c-1), exactly 1 |
| D7 | (1,0,0,0,0,c,1) | 12 | F4(c), exactly 2 |
| M12,M23,M34,M45,M56 | (1,0,0,0,c,2) | 5 | D6 reaches F3(c), exactly 1 |
| M67 | (1,0,0,0,0,c+2) | 12 | Hook value 3 |
| drop | (1,0,0,0,0,c) | 12 | Hook value 3 |

At c=2, the first nontrivial reply is literally
`(1,0,0,0,0,1,2) --D7--> (1,0,0,0,0,1,1)`.
This is the established F4(1)=1, not a presumed base of A.
The other reply uses F3(2)=1, which is inside its exact domain.
Both terminal entries being decremented are 2 and the decrement is
legal. There is zero and no one among all options, proving directly

$$\boxed{G(A_c)=1\quad(c\ge2\text{ even}).}\tag{3}$$

The c=2 DFA state exception in the central row is retained explicitly.
Both states reject, and that rejection is not the reason for its
no-one conclusion; the displayed legal F4 reply is.

## 4. The three-zero terminal-two L family has value one

For odd d>=3, `L_d=(1,1,0,0,0,d,2)` has four positive entries,
six adjacent pairs, and drop: eleven operations, eight distinct
children. This L is not Old L, whose tuple ends in d without the 2.

| Operation(s) | Complete child | DFA state | Why it is not one |
|---|---|---:|---|
| D1 and leading trim | (1,0,0,0,d,2) | 2 | P, value 0 |
| D2 | (1,0,0,0,0,d,2) | 12 | D7 reaches F4(d)=1 |
| D6 | (1,1,0,0,0,d-1,2) | 12 | D2 reaches A_(d-1)=1 by (3) |
| D7 | (1,1,0,0,0,d,1) | 12 | D7 reaches Old N_d=1 |
| M12 | R_d=(2,0,0,0,d,2) | 5 | Exactly 2 by (2) |
| M23,M34,M45,M56 | (1,1,0,0,d,2) | 5 | Exactly 2 by C terminal two |
| M67 | (1,1,0,0,0,d+2) | 12 | Exactly 2 by Old L |
| drop | (1,1,0,0,0,d) | 12 | Exactly 2 by Old L |

Every response in the table is one legal step from the displayed
child. The central reply changes its second 1 to 0, retaining the
remaining three zeros and final 2, so its target is precisely A_(d-1).
The even parameter d-1>=2 is covered, including d=3 by Section 3.
The D7 response retains its final zero, as required by Old N.

There is a zero option and no one-valued option. Thus

$$\boxed{G(L_d)=1\quad(d\ge3\text{ odd}).}\tag{4}$$

This proof does not require the value of `(1,1,0,0,0,d,1,1)`.
The latter tuple has L as its final-merge option, but its own exact
value is outside this note.

## 5. The four-zero terminal-two family and the actual obstruction

For odd d>=3, `B_d=(1,1,0,0,0,0,d,2)` has four positive
entries, seven adjacent pairs, and drop: twelve operations and
eight distinct children.

| Operation(s) | Complete child | DFA state | Why it is not two |
|---|---|---:|---|
| D1 and leading trim | (1,0,0,0,0,d,2) | 12 | D1 and leading trim reaches (d,2)=2 |
| D2 | (1,0,0,0,0,0,d,2) | 2 | P, value 0 |
| D7 | (1,1,0,0,0,0,d-1,2) | 2 | P, value 0 |
| D8 | (1,1,0,0,0,0,d,1) | 2 | P, value 0 |
| M12 | (2,0,0,0,0,d,2) | 2 | P, value 0 |
| M23,M34,M45,M56,M67 | L_d=(1,1,0,0,0,d,2) | 9 | Exactly 1 by (4) |
| M78 | (1,1,0,0,0,0,d+2) | 8 | M23 reaches Old L_(d+2)=2 |
| drop | (1,1,0,0,0,0,d) | 8 | M23 reaches Old L_d=2 |

The last two replies merge the second 1 with its following zero,
removing exactly one zero and retaining the variable final increment.
They use odd parameters d+2>=5 and d>=3, both inside Old L.
The first reply removes the leading 1 and then all newly leading
zeros; it leaves precisely `(d,2)`.

Zero and one occur, and every child avoids two. Therefore

$$\boxed{G(B_d)=2\quad(d\ge3\text{ odd}).}\tag{5}$$

Finally the exact source identification and reply are

$$U_d\xrightarrow{D3}Z_d=(1,1,0,0,0,0,d,1,1)
\xrightarrow{M89}B_d.$$

Since B is a genuine option of Z of value two, `G(Z_d)!=2`.
This proves (1) and only eliminates the local D3 candidate as a
direct SG-2 reply from U. It does not reduce the eight currently
open noncentral O rows or the original parent's open-row count.

## 6. Complete finite-state identities and collision checks

For each table row the canonical boundary word is `u E^(x+b) v`,
where x is d or c on the displayed parity domain. The profiles below
give q=delta(0,u), the least exponent used in the periodic range,
r after that exponent, delta(r,EE)=r, and s=delta(r,v).
Every larger parameter in that range adds a nonnegative number of
EE blocks. This is a symbolic proof over the full domain, not a
finite parameter sweep. Accepting s means exactly G=0.

For the single A-D6 exception, c=2 has exponent 1, run state 6 and
final state 5. At c=4 the exponent is 3 and the stable run state is
11. Both cases are recorded rather than extending a false fixed
point to c=2. No zero assertion relies on this exceptional row.

All grouped move labels in Sections 2-5 were obtained from every
positive decrement, every adjacent merge and the final deletion.
Apart from the displayed zero-merge groups there are no collisions
on the stated domains. Different lengths immediately separate many
pairs; for equal lengths the coordinate equalities are affine
equations in x. Solving every pair and imposing x>=3 odd or x>=2
even leaves no additional collision. The accompanying observations
record 42 operations, 28 distinct children and all 86 pair checks.

The source files were read at the fixed commit and checked against
working bytes before use. The author program parses only the
literal DFA data from the old file; it does not execute that program,
an SG evaluator, a recursive game tree, a parameter sweep, old
mathematical certificates or CI. Positive values and mex reasoning
are supplied by Sections 1-5, not inferred by the checker.

### R profiles

| Operations | u | q | Periodic start | Exponent | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `ENNNN` | 7 | d=3 | 3 | 8 | `NEEN` | 2 |
| D5 | `EENNNN` | 2 | d=3 | 2 | 2 | `NEEN` | 2 |
| D6 | `EENNNN` | 2 | d=3 | 3 | 4 | `NEN` | 2 |
| M12,M23,M34,M45 | `EENNN` | 5 | d=3 | 3 | 8 | `NEEN` | 2 |
| M56 | `EENNNN` | 2 | d=3 | 5 | 4 | `N` | 8 |
| drop | `EENNNN` | 2 | d=3 | 3 | 4 | `N` | 8 |

### A profiles

| Operations | u | q | Periodic start | Exponent | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `` | 0 | c=2 | 2 | 2 | `NEEN` | 2 |
| D6 | `ENNNNN` | 3 | c=4 | 3 | 11 | `NEEN` | 12 |
| D7 | `ENNNNN` | 3 | c=2 | 2 | 9 | `NEN` | 12 |
| M12,M23,M34,M45,M56 | `ENNNN` | 7 | c=2 | 2 | 5 | `NEEN` | 5 |
| M67 | `ENNNNN` | 3 | c=2 | 4 | 9 | `N` | 12 |
| drop | `ENNNNN` | 3 | c=2 | 2 | 9 | `N` | 12 |

### L profiles

| Operations | u | q | Periodic start | Exponent | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `ENNNN` | 7 | d=3 | 3 | 8 | `NEEN` | 2 |
| D2 | `ENNNNN` | 3 | d=3 | 3 | 11 | `NEEN` | 12 |
| D6 | `ENENNNN` | 13 | d=3 | 2 | 12 | `NEEN` | 12 |
| D7 | `ENENNNN` | 13 | d=3 | 3 | 15 | `NEN` | 12 |
| M12 | `EENNNN` | 2 | d=3 | 3 | 4 | `NEEN` | 5 |
| M23,M34,M45,M56 | `ENENNN` | 10 | d=3 | 3 | 4 | `NEEN` | 5 |
| M67 | `ENENNNN` | 13 | d=3 | 5 | 15 | `N` | 12 |
| drop | `ENENNNN` | 13 | d=3 | 3 | 15 | `N` | 12 |

### B profiles

| Operations | u | q | Periodic start | Exponent | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `ENNNNN` | 3 | d=3 | 3 | 11 | `NEEN` | 12 |
| D2 | `ENNNNNN` | 7 | d=3 | 3 | 8 | `NEEN` | 2 |
| D7 | `ENENNNNN` | 10 | d=3 | 2 | 2 | `NEEN` | 2 |
| D8 | `ENENNNNN` | 10 | d=3 | 3 | 4 | `NEN` | 2 |
| M12 | `EENNNNN` | 5 | d=3 | 3 | 8 | `NEEN` | 2 |
| M23,M34,M45,M56,M67 | `ENENNNN` | 13 | d=3 | 3 | 15 | `NEEN` | 9 |
| M78 | `ENENNNNN` | 10 | d=3 | 5 | 4 | `N` | 8 |
| drop | `ENENNNNN` | 10 | d=3 | 3 | 4 | `N` | 8 |

### Fixed source bytes

| Repository path | SHA-256 |
|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |
| `research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `research/CRIM4_Q_D4_U1_OBSTRUCTION.md` | `144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0` |
| `research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md` | `b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1` |
| `research/CRIM4_Q_LEFT_ZERO_BOUNDARY.md` | `417344d8f75247e482a913956c3d56c17e33676c11dea08e7f4e96267041130c` |

## 7. Scope retained for the next step

The proved values are exactly (2)-(5), with (1)'s Z exclusion and
the secondary R-merge exclusion stated after (2). The even parameter
support includes c=2; no d=1 extension is asserted for the four
new families. In particular no value of U, the local O-D6 child,
is assigned. The unresolved Q target and the original parent
counts are unchanged by this note alone.
