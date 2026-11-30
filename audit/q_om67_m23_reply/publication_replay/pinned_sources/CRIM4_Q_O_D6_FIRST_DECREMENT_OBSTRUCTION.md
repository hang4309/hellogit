# Q: the first-decrement candidate for local O-D6 is not two

**Status:** author draft, pending independent review and verification.
**Fixed accepted input:** `72d33fcc7e748547fafff40c010b604be76cd7a2`.

For every odd integer d>=3, define

$$U^{O6}_d=(1,1,1,0,0,0,d,1,1),\qquad
Y_d=(1,1,0,0,0,d,1,1),\qquad
T_d=(1,1,0,0,0,d,1,0).$$

Here U^{O6} is the local sixth-coordinate decrement child of
`O_d=(1,1,1,0,0,1,d,1,1)`. The actual legal moves are

$$U^{O6}_d\xrightarrow{D1\text{ and leading trim}}Y_d,
\qquad Y_d\xrightarrow{D8}T_d.$$

This manuscript proves

$$\boxed{G(T_d)=2,\qquad G(Y_d)\ne2\quad(d\ge3\text{ odd}).}\tag{1}$$

Thus U^{O6}'s first-decrement child Y cannot supply a direct value-two
reply. The proposed exclusion of two from Y's final-decrement child
T was false: its complete mex is exactly two. This is an unbounded
mathematical obstruction, not a finite counterexample or an unresolved
gap in a proof of T!=2.

It does not establish the desired exclusion for U^{O6}. The chain
U^{O6}->Y->T contains two moves, so T's SG value is not thereby an
option value of U^{O6}. All move indices below are local to their
displayed source tuples.

## 1. Rules, exact old contracts, and dependency order

The legal moves are positive-coordinate decrement, trimming only
leading zeros, adjacent merge, and deletion of the final coordinate.
Internal and terminal zeros are retained. Conjugation preserves G;
on boundary words it reverses the word and exchanges E and N.

All sources in the following table are pinned to the accepted commit
above. No proposed current-row theorem is imported.

| Contract | Exact accepted statement and use |
|---|---|
| Rules | `CRIM4_COMPOSITION_GAME.md`, Sections 1-2. |
| Rectangle | `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md`, Section 2.1: G(c,0)=2 for positive odd c and 0 for positive even c. The only positive use below is (3,0)=2. |
| Bare F | `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, Theorem 4: G(a,1^q,0^k,1)=2 for a>=3, k>=1, q>=0 and a+k odd. Used at a=3, k=d-1>=2 even, q=0. |
| OAE Y | The same file, Theorem 3: G(mu meld (d,1^n,0))=1 for any OAE prefix mu, odd d>=3 and odd n>=1. Used at n=1 and the two explicit prefixes in Section 6. |
| R1, R2 | `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, Part III Section 2: G(1,0,c,0)=0 for odd c and 2 for even c; equation (2.3): G(1,0,0,c,0)=3 for odd c and 1 for even c. Both hold for every positive c. |
| R3, R4 | `CRIM4_Q_D4_U1_OBSTRUCTION.md`, Section 3, equations (2)-(3): G(1,0^3,c,0)=0/2 and G(1,0^4,c,0)=3/1 for odd/even positive c, respectively. |
| F3 | The same file, Section 4, equation (4): G(1,0^3,c,1)=2 for odd c and 1 for even c, every positive c. |
| F2 | `CRIM4_Q_TERMINAL_TWO_SUPPORT.md`, Section 2, equation (6): G(1,0,0,c,1)=1 for odd c and 2 for even c, every positive c. |
| Diagnostic actual A4,1 | Four, Part II Section 4, equation (4.2): G(2,1,t)=2 for odd t>=3. Used only at t=5. |

For zero statements use the accepted public P/N DFA with initial state
0, transition columns E,N and accepting set `{0,1,2,4,10,14,16}`.
Its literal data are read by AST from the pinned
`crim4_family_automaton_check.py`; that old checker is not executed.
Every new whole-domain P assertion used here has an exact seed plus
EE fixed-point identity in Section 8. A rejecting DFA state is never
used as an exact positive-value assertion.

The new short supports are the following explicitly named families:

$$H(c)=(c,0,0),\qquad
\mathcal D_k(c)=(1,0^k,c,0,0)\quad(k=0,1,2,3,4),$$

$$B_d=\mathcal D_4(d)=(1,0,0,0,0,d,0,0),\qquad
A_{3,c}=(1,0,0,0,c,1,0).$$

The subscript 3 in A_{3,c} denotes the three zeros, not an arbitrary
prefix-lifting assertion. We prove only the stated k=0,1,2,3,4 facts
for the double-zero families, not a formula for unbounded k.

The dependency order is H and D0; D1; D2 by induction on c; D3;
D4 by induction on c; the even A3 family; T; then Y!=2. The even
zero facts for D1 and D3 are direct DFA identities. No step assumes
a value of T, Y, U^{O6}, O, or the original parent.

## 2. The three-row rectangle boundary must be separated

For odd c>=3 the DFA gives

$$G(H(c))=0.$$

The canonical word is E^c NNN. Starting from state 0, EEE reaches
state 4, EE fixes 4, and NNN ends in accepting state 2. This proves
the assertion for every odd c>=3.

At c=2 the actual rectangle is

$$(2,0,0)\cong(3,0),\qquad G(H(2))=2.\tag{2}$$

Its words are `EENNN` and `EEENN`; they are exchanged by reversal
and E/N exchange. The right-hand value is the accepted odd two-row
rectangle contract. In particular H(2) is not value one.

For even c>=4, the complete one-layer table is

| Operation(s) | Child | Value |
|---|---|---:|
| D1 | (c-1,0,0) | 0, since c-1>=3 is odd |
| M12,M23,drop | (c,0) | 0, even two-row rectangle |

This accounts for one positive decrement, two merges and drop:
four raw moves and two distinct children. Thus

$$\boxed{G(H(c))=1\quad(c\ge4\text{ even}).}\tag{3}$$

No assertion about H(1) is used. Equations (2)-(3) distinguish the
small even boundary from the stable even range.

## 3. Complete tables for the double-terminal-zero supports

Write R_k(c)=(1,0^k,c,0) only for the already established single-zero
families in Section 1. For each of the four specified k=1,2,3,4 and
every c>=2, the entire option set of D_k(c) is

| Operation type | Exact child |
|---|---|
| D1, trimming all resulting leading zeros | H(c)=(c,0,0) |
| D_(k+2) | D_k(c-1)=(1,0^k,c-1,0,0) |
| Merge any pair from the initial 1 through the central c | D_(k-1)(c)=(1,0^(k-1),c,0,0) |
| Either merge involving the final two zeros, or drop | R_k(c)=(1,0^k,c,0) |

Here D_k denotes the family in mathematical formulas, while a label
such as D4 in a move column denotes a coordinate decrement. The full
local move labels are made explicit below.

| Family | Central decrement | Merges reaching D_(k-1)(c) | Operations reaching R_k(c) | Raw / distinct moves |
|---|---|---|---|---:|
| D1(c)=(1,0,c,0,0) | D3 | M12,M23 | M34,M45,drop | 7 / 4 |
| D2(c)=(1,0,0,c,0,0) | D4 | M12,M23,M34 | M45,M56,drop | 8 / 4 |
| D3(c)=(1,0,0,0,c,0,0) | D5 | M12,M23,M34,M45 | M56,M67,drop | 9 / 4 |
| D4(c)=(1,0,0,0,0,c,0,0) | D6 | M12,M23,M34,M45,M56 | M67,M78,drop | 10 / 4 |

Each row also includes D1. There are exactly two positive coordinates,
k+3 adjacent pairs and one final deletion, giving k+6 raw operations.
All four displayed children are distinct for c>=2. In particular the
zero-block merge retains two terminal zeros, whereas the last group
retains only one; no zero was silently trimmed at the right end.

### 3.1 D0 at odd c>=3 and the two direct even zero families

For every odd d>=3,

$$\mathcal D_0(d)=(1,d,0,0)\cong(3,0^{d-1},1).$$

The source word is E N E^d N^3. Reversal and exchange gives
E^3 N^d E N, precisely the target word. Bare F applies at leading
increment 3, zero-block length d-1>=2 even and q=0, since
3+(d-1)=d+2 is odd. Therefore

$$G(\mathcal D_0(d))=2\quad(d\ge3\text{ odd}).\tag{4}$$

For even c>=2, the words of D1(c) and D3(c) have prefixes `ENN`
and `ENNNN`, respectively. Both prefixes lead to state 7. Reading
EE reaches state 5, EE fixes 5, and NNN ends in state 2. Hence

$$G(\mathcal D_1(c))=G(\mathcal D_3(c))=0
\quad(c\ge2\text{ even}).\tag{5}$$

This includes c=2 directly and uses no induction hypothesis.

### 3.2 D1 at odd c>=3

For odd d>=3, the four complete children of D1(d), in the table order
above, have values

$$0,\quad0,\quad2,\quad0.$$

These follow from H(d)=0, the even case (5) at d-1>=2, (4), and
the accepted odd R1 value zero. The complete mex is one:

$$G(\mathcal D_1(d))=1\quad(d\ge3\text{ odd}).\tag{6}$$

### 3.3 D2: actual c=1, actual c=2, and strict descent

The literal c=1 position satisfies

$$\mathcal D_2(1)=(1,0,0,1,0,0)\cong(3,3).$$

The source word `ENNNENNN` and target word `EEENEEEN` are actual
conjugates. The source DFA state is accepting state 10, so its value
is zero. We do not assume an odd-parameter value-two formula at c=1.

At the actual next position c=2 the full table is

| Operation(s) | Child | Value |
|---|---|---:|
| D1 | H(2)=(2,0,0) | 2 by (2) |
| D4 | D2(1)=(1,0,0,1,0,0) | 0, the actual base just proved |
| M12,M23,M34 | D1(2)=(1,0,2,0,0) | 0 by (5) |
| M45,M56,drop | R2(2)=(1,0,0,2,0) | 1 by the accepted R2 theorem |

Consequently G(D2(2))=mex{2,0,0,1}=3.

Now induct over all integers c>=2, with rank c-2. For an odd step
c>=3, the full four child values are

$$0,\quad3,\quad1,\quad3,$$

using (6) and the accepted odd R2 value. The central child has
parameter c-1 even and is already proved. Their mex is two.
For an even step c>=4, the four values are

$$1,\quad2,\quad0,\quad1,$$

using (3), the preceding odd D2 case, (5) and the accepted even R2
value. Their mex is three. The only same-family call is c-1, and it
strictly decreases c-2 by one. At c=3 it calls precisely the true
D2(2)=3 base. Thus

$$\boxed{G(\mathcal D_2(d))=2\ (d\ge3\text{ odd}),\qquad
G(\mathcal D_2(c))=3\ (c\ge2\text{ even}).}\tag{7}$$

### 3.4 D3 at odd c>=3

Its complete four child values at odd d>=3 are

$$0,\quad0,\quad2,\quad0,$$

from H(d), the direct even D3 case (5), the now-proved D2(d)=2,
and accepted R3(d)=0. Therefore

$$G(\mathcal D_3(d))=1\quad(d\ge3\text{ odd}).\tag{8}$$

### 3.5 D4 and the value-two B family

The actual c=1 position is

$$\mathcal D_4(1)=(1,0,0,0,0,1,0,0)\cong(3,5).$$

The source and target words are `ENNNNNENNN` and `EEENEEEEEN`.
The source DFA state is accepting state 10. Hence D4(1)=0.

At c=2 the full table is

| Operation(s) | Child | Value |
|---|---|---:|
| D1 | H(2)=(2,0,0) | 2 by (2) |
| D6 | D4(1)=(1,0,0,0,0,1,0,0) | 0, the actual base just proved |
| M12,M23,M34,M45,M56 | D3(2)=(1,0,0,0,2,0,0) | 0 by (5) |
| M67,M78,drop | R4(2)=(1,0,0,0,0,2,0) | 1 by the accepted R4 theorem |

Thus D4(2)=3. With D3 already established, the c>=3 induction has
the same exact four values as D2: `(0,3,1,3)` at odd c>=3 and
`(1,2,0,1)` at even c>=4. The same rank c-2 strictly decreases
at every same-family call, and the c=3 step calls only D4(2)=3.
Therefore

$$\boxed{G(\mathcal D_4(d))=2\ (d\ge3\text{ odd}),\qquad
G(\mathcal D_4(c))=3\ (c\ge2\text{ even}).}\tag{9}$$

In particular

$$\boxed{G(B_d)=G(1,0,0,0,0,d,0,0)=2\quad(d\ge3\text{ odd}).}\tag{10}$$

Neither this conclusion nor (7) is extended to c=1. The fixed number
of support families is essential to the dependency order: D2 is
proved before D3, which is proved before D4.

## 4. The even three-zero family is exactly two

For every even c>=2 define

$$A_{3,c}=(1,0,0,0,c,1,0).$$

It has three positive coordinates, six merges and a final deletion:
ten raw operations and the following six distinct children.

| Operation(s) | Exact child | DFA state | Exclusion of two |
|---|---|---:|---|
| D1, with leading trim | (c,1,0) | 2 | P, value 0 |
| D5 | (1,0,0,0,c-1,1,0) | 2 | P, including c-1=1 |
| D6 | D3(c)=(1,0,0,0,c,0,0) | 2 | P by (5) |
| M12,M23,M34,M45 | (1,0,0,c,1,0) | 9 | Its drop reaches F2(c)=(1,0,0,c,1)=2 |
| M56 | R3(c+1)=(1,0,0,0,c+1,0) | 2 | P, since c+1>=3 is odd |
| M67,drop | F3(c)=(1,0,0,0,c,1) | 8 | Exactly 1 by the accepted F3 theorem |

The c-1=1 case in the second row has the seed E^1 after prefix
`ENNNN`; state 8 is already fixed by EE, and suffix `NENN` ends
in state 2. Thus the even range starts at c=2 without an extra
unproved base. The zero-merge row has a literal one-move reply to
the already proved F2(c)=2, so it cannot itself have value two.

The complete option set contains zero and one and avoids two.
Consequently

$$\boxed{G(A_{3,c})=2\quad(c\ge2\text{ even}).}\tag{11}$$

No exact value is assigned to its zero-merge child; none is needed.

## 5. The alternative four-zero reply fails despite its true d=1 base

The candidate second-decrement reply from T is

$$A_{4,d}=(1,0,0,0,0,d,1,0).$$

For odd d>=3 it has the literal move

$$A_{4,d}\xrightarrow{D7}(1,0,0,0,0,d,0,0)=B_d.$$

Equation (10) therefore proves G(A4,d)!=2 on this entire domain.
Its actual d=1 value does not rescue the proposed induction:

$$(1,0,0,0,0,1,1,0)\cong(2,1,5),\qquad G(A_{4,1})=2$$

by Four Part II Section 4, (4.2). The actual words are
`ENNNNNENENN` and `EENENEEEEEN`. Thus A4,1 really is a value-two
base, but every later odd parameter has the now-proved value-two
D7 option. This diagnostic base is not used to prove T.

## 6. The complete T table has mex two

Return to T_d=(1,1,0,0,0,d,1,0), odd d>=3. There are four positive
coordinates, seven merges and drop: twelve raw operations and eight
distinct children. This is its entire one-layer table.

| Operation(s) | Exact child | DFA state | Complete exclusion of two |
|---|---|---:|---|
| D1, with leading trim | (1,0,0,0,d,1,0) | 2 | P, value 0 |
| D2 | A4,d=(1,0,0,0,0,d,1,0) | 12 | Its D7 reaches B_d=2 by (10) |
| D6 | (1,1,0,0,0,d-1,1,0) | 12 | Its D1 with leading trim reaches A3,d-1=2 by (11) |
| D7 | (1,1,0,0,0,d,0,0) | 12 | Its D2 reaches B_d=2 by (10) |
| M12 | (2,0,0,0,d,1,0) | 5 | Exactly 1 by the specific OAE Y theorem below |
| M23,M34,M45,M56 | (1,1,0,0,d,1,0) | 5 | Exactly 1 by the same specific OAE Y theorem |
| M67 | (1,1,0,0,0,d+1,0) | 12 | Its D1 with leading trim reaches R3(d+1)=2 |
| M78,drop | (1,1,0,0,0,d,1) | 12 | Its D1 with leading trim reaches F3(d)=2 |

Both value-one applications use exactly the accepted Theorem 3 with
the suffix `(d,1,0)=Y_d(1)`. Its hypotheses are odd d>=3 and n=1.
The two prefixes are genuinely OAE:

| Prefix | Canonical word | Exact OAE tile decomposition |
|---|---|---|
| (2,0,0,0) | `EENNNN` | `EE` `NN` `NN` |
| (1,1,0,0) | `ENENNN` | `ENEN` `NN` |

Their actual top-to-bottom partitions are (2,2,2,2) and (2,2,2,1).
In each, every odd-indexed row has even length 2, and the only
odd-indexed column has even height 4. Thus OAE also follows directly
from its definition, without needing a converse to the tile lemma.

The meld is literal concatenation of the displayed prefix and suffix.
This is the old theorem for its specified Y suffix; no assertion
that arbitrary positive nimbers survive an OAE prefix is used.

Every reply in the T table is one legal move from that child, not a
two-move reply credited to the same child. The domains are explicit:
B uses the original odd d>=3; A3 uses even d-1>=2; R3 uses even
d+1>=4, within its positive-even contract; F3 uses odd d>=3.

There is a value-zero child and there are value-one children. Every
other child has a proved value-two option, so avoids two. Complete mex
therefore gives

$$\boxed{G(T_d)=2\quad(d\ge3\text{ odd}).}\tag{12}$$

This proof does not recurse on T or assume a value for T1. Its only
inductions are the strictly decreasing D2 and D4 inductions already
finished in Section 3.

## 7. Consequence and precise remaining scope

The literal D8 move from Y_d changes only its final 1 to 0 and
reaches T_d. Equation (12) implies

$$\boxed{G(Y_d)\ne2\quad(d\ge3\text{ odd}).}\tag{13}$$

Therefore the U^{O6} D1 move does not supply the hoped-for SG-two
reply. No exact value of Y is claimed. In particular there is no
need to finish all the other rows of a proposed positive mex proof
for Y=2 after its explicit value-two child has been established.

The new exact positive results are D0 odd=2; D1/D3 odd=1 with their
even P cases; D2/D4 odd>=3=2 and even>=2=3, with their actual
c=1 zeros; A3 even>=2=2; and T odd>=3=2. The exact negative
results are A4 odd>=3!=2 and Y odd>=3!=2. All names are local to
this note and do not silently identify earlier similarly named families.

No row is removed from O's eight remaining noncentral exclusions.
The local O-D6 source U^{O6}, original D4, the original parent,
general Q and the staircase conjecture remain open. This proof is
independent of the separately frozen obstruction to the terminal
candidate K^{O6}; it does not assume that manuscript's conclusions.

## 8. Whole-domain DFA evidence and exact collision checks

The companion author checker specifies eleven one-layer tables:
H even>=4; D1 odd; the actual D2(2) base, D2 odd and D2 even>=4;
D3 odd; the actual D4(2) base, D4 odd and D4 even>=4; A3 even>=2;
and T odd. It verifies 96 raw operations, 48 distinct successor
rows and 92 exact affine pair comparisons. It does not evaluate G.

In the profiles below, the parameter d is always arbitrary odd d>=3.
Use c=d+1 for an even>=4 table and c=d-1 for A3 even>=2. A
variable canonical word is written `u E^(d+b) v`. Its profile gives
q=delta(0,u), r=delta(q,E^(3+b)), the literal identity
delta(r,EE)=r, and s=delta(r,v). Since d=3+2m for arbitrary m>=0,
these identities prove the displayed state for the entire domain.
They are not tests at finitely many parameter values. All eight
constant base rows are evaluated as literal words.

For distinctness, each pair of displayed children in a table is
compared by equal length and simultaneous equality of all coordinates.
Each coordinate is affine in d. The exact solution set has empty
intersection with odd d>=3 for every pair of different rows; constant
base rows are compared literally. Thus no additional boundary
collision is omitted, including the smallest d=3 substitution.

The author evidence also verifies eight specified legal replies,
four actual fixed conjugations, D0's symbolic block conjugation and
the two OAE tile identities. Its role is tuple, domain and transition
checking. The exact positive claims rest on the old theorem contracts,
the actual bases, the complete tables, and the stated strict inductions.
This is author evidence, not an independent review verdict or a Lean
formalization. No SG solver, recursive game tree, finite parameter
sweep, old checker/certificate execution, or CI run is used.

### H_even_ge4 profiles

| Operation(s) | u | q | seed exponent | r, fixed by EE | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | empty | 0 | 3 | 4 | `NNN` | 2 |
| M12,M23,drop | empty | 0 | 4 | 2 | `NN` | 2 |

### D1_odd profiles

| Operation(s) | u | q | seed exponent | r, fixed by EE | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | empty | 0 | 3 | 4 | `NNN` | 2 |
| D3 | `ENN` | 7 | 2 | 5 | `NNN` | 2 |
| M12,M23 | `EN` | 3 | 3 | 11 | `NNN` | 9 |
| M34,M45,drop | `ENN` | 7 | 3 | 8 | `NN` | 2 |

### D2_actual2 profiles

| Operation(s) | u | q | seed exponent | r, fixed by EE | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | constant `EENNN` | — | — | — | — | 5 |
| D4 | constant `ENNNENNN` | — | — | — | — | 10 |
| M12,M23,M34 | constant `ENNEENNN` | — | — | — | — | 2 |
| M45,M56,drop | constant `ENNNEENN` | — | — | — | — | 9 |

### D2_odd profiles

| Operation(s) | u | q | seed exponent | r, fixed by EE | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | empty | 0 | 3 | 4 | `NNN` | 2 |
| D4 | `ENNN` | 3 | 2 | 9 | `NNN` | 12 |
| M12,M23,M34 | `ENN` | 7 | 3 | 8 | `NNN` | 5 |
| M45,M56,drop | `ENNN` | 3 | 3 | 11 | `NN` | 12 |

### D2_even_ge4 profiles

| Operation(s) | u | q | seed exponent | r, fixed by EE | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | empty | 0 | 4 | 2 | `NNN` | 5 |
| D4 | `ENNN` | 3 | 3 | 11 | `NNN` | 9 |
| M12,M23,M34 | `ENN` | 7 | 4 | 5 | `NNN` | 2 |
| M45,M56,drop | `ENNN` | 3 | 4 | 9 | `NN` | 9 |

### D3_odd profiles

| Operation(s) | u | q | seed exponent | r, fixed by EE | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | empty | 0 | 3 | 4 | `NNN` | 2 |
| D5 | `ENNNN` | 7 | 2 | 5 | `NNN` | 2 |
| M12,M23,M34,M45 | `ENNN` | 3 | 3 | 11 | `NNN` | 9 |
| M56,M67,drop | `ENNNN` | 7 | 3 | 8 | `NN` | 2 |

### D4_actual2 profiles

| Operation(s) | u | q | seed exponent | r, fixed by EE | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | constant `EENNN` | — | — | — | — | 5 |
| D6 | constant `ENNNNNENNN` | — | — | — | — | 10 |
| M12,M23,M34,M45,M56 | constant `ENNNNEENNN` | — | — | — | — | 2 |
| M67,M78,drop | constant `ENNNNNEENN` | — | — | — | — | 9 |

### D4_odd profiles

| Operation(s) | u | q | seed exponent | r, fixed by EE | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | empty | 0 | 3 | 4 | `NNN` | 2 |
| D6 | `ENNNNN` | 3 | 2 | 9 | `NNN` | 12 |
| M12,M23,M34,M45,M56 | `ENNNN` | 7 | 3 | 8 | `NNN` | 5 |
| M67,M78,drop | `ENNNNN` | 3 | 3 | 11 | `NN` | 12 |

### D4_even_ge4 profiles

| Operation(s) | u | q | seed exponent | r, fixed by EE | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | empty | 0 | 4 | 2 | `NNN` | 5 |
| D6 | `ENNNNN` | 3 | 3 | 11 | `NNN` | 9 |
| M12,M23,M34,M45,M56 | `ENNNN` | 7 | 4 | 5 | `NNN` | 2 |
| M67,M78,drop | `ENNNNN` | 3 | 4 | 9 | `NN` | 9 |

### A3_even_ge2 profiles

| Operation(s) | u | q | seed exponent | r, fixed by EE | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | empty | 0 | 2 | 2 | `NENN` | 2 |
| D5 | `ENNNN` | 7 | 1 | 8 | `NENN` | 2 |
| D6 | `ENNNN` | 7 | 2 | 5 | `NNN` | 2 |
| M12,M23,M34,M45 | `ENNN` | 3 | 2 | 9 | `NENN` | 9 |
| M56 | `ENNNN` | 7 | 3 | 8 | `NN` | 2 |
| M67,drop | `ENNNN` | 7 | 2 | 5 | `NEN` | 8 |

### T_odd profiles

| Operation(s) | u | q | seed exponent | r, fixed by EE | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENNNN` | 7 | 3 | 8 | `NENN` | 2 |
| D2 | `ENNNNN` | 3 | 3 | 11 | `NENN` | 12 |
| D6 | `ENENNNN` | 13 | 2 | 12 | `NENN` | 12 |
| D7 | `ENENNNN` | 13 | 3 | 15 | `NNN` | 12 |
| M12 | `EENNNN` | 2 | 3 | 4 | `NENN` | 5 |
| M23,M34,M45,M56 | `ENENNN` | 10 | 3 | 4 | `NENN` | 5 |
| M67 | `ENENNNN` | 13 | 4 | 12 | `NN` | 12 |
| M78,drop | `ENENNNN` | 13 | 3 | 15 | `NEN` | 12 |

### Fixed accepted source hashes

| Path | SHA-256 |
|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
| `research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |
| `research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `research/CRIM4_Q_D4_U1_OBSTRUCTION.md` | `144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0` |
| `research/CRIM4_Q_TERMINAL_TWO_SUPPORT.md` | `63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f` |

