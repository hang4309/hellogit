# Q: both short-gap witnesses are excluded, so the short A candidate is not one

**Status:** independently reviewed and checked by a fresh-context Verifier
for the exact statements and parameter domains below. Its stated companion
premises have also been accepted. Original D4 and the original parent remain open.
See the [review record](../audit/CRIM4_Q_D4_SHORT_INTERFACE_REVIEW.md) and
[current Q Section 29](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#29-both-short-gaps-equal-one-the-a1-shortcut-is-refuted-30-november-2026).

The mathematical body from the accepted-input marker onward is preserved
byte-for-byte from the separately hashed author manuscript. Draft-stage
review requests and conditional acceptance wording there are historical.

**Fixed accepted input:** `b7084d4cd0c3bdc12126109f3278a7b51a7d896c`.

For odd d>=3, write

$$\begin{aligned}
U_2(d)&=(1,0,0,1,1,d-1,1),\\
B^{gap}_d&=(1,0,0,1,1,d,1),\\
A_d&=(1,1,0,1,1,d,1).
\end{aligned}$$

Relative to the two separately frozen mathematical inputs below, this
note proves

$$\boxed{G(U_2(d))\ne1,\qquad G(B^{gap}_d)=1,\qquad
G(A_d)\ge3\quad(d\ge3\text{ odd}).}\tag{1}$$

The new exact support is

$$\boxed{G(1,0,0,0,1,c,1)=1\quad(c\ge2\text{ even}).}\tag{2}$$

U2 reaches (2) by its literal D4 move with c=d-1. Together with
the first witness obstruction, this proves Bgap is one. The earlier
short A=1 route is therefore rigorously refuted, including d=3.
No value of original D4 or the original parent is assigned here.

## 1. Frozen and accepted inputs

The following two new manuscripts are separate mathematical premises
and must be independently accepted before (1) is promoted.

| Frozen mathematical object | SHA-256 and exact statement used |
|---|---|
| `CRIM4_Q_D4_U1_OBSTRUCTION.md` | `a59686b57120a01968bc0b19ed0917c084d9488f071e2cd8a79e4e9bfe347a02`; for every positive c, F3(c)=(1,0,0,0,c,1) has odd value 2 and even value 1; F4(c)=(1,0,0,0,0,c,1) has odd value 1 and even value 2. Also U1(d)=(1,0,0,1,0,d,1) differs from one for odd d>=3. |
| `CRIM4_Q_D4_ODD_GAP_REPLIES.md` | `c59dc979f2eacfa1289d9c85786c37f0844f07bf2729b9bf4cb72930f754f51b`; its complete Bgap table gives G(Bgap)=1 iff both G(U1)!=1 and G(U2)!=1, for odd d>=3. |

The U1 manuscript depends only on old accepted sources for its short
support values. It does not use U2, the new V support, Bgap, or A.
The odd-gap supplement gives only the quoted conditional equivalence;
it does not assume any value established here.

The old accepted contracts are read at the fixed input:

| Abbreviation | Exact accepted source and domain |
|---|---|
| Game | `CRIM4_COMPOSITION_GAME.md`, Sections 1-2: positive decrement, leading-zero trimming only, adjacent merge, final-increment deletion. |
| I | `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md`, Section 2.1, (2.1): G(1,c)=0 at odd c and 3 at even c, positive c. |
| K | The same S2 (2.1): G(1,c,1)=1 at odd c and 2 at even c, positive c. The least odd call below is c-1=1. |
| L | The same S2 (2.1): G(1,c,0)=1 at positive even c. |
| Base | S2 Section 2.2: G(2,4)=0. Conjugation preserves G. |
| Hook | `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, Part III's stated input: G(1,0^k,t)=3 if k+t is even and 0 otherwise, k>=0,t>=1. Only k=3,4 are used. |
| H | Four Part II Section 2, (2.2): G(1,0,0,1,c)=1 at odd c and 2 at even c, every positive c. |
| OldB | `CRIM4_Q_SIX_LEFT_D4_ODD_B.md`, equation (1): G(1,1,0,1,1,d)=2 for odd d>=3; only used for the A lower bound. |
| DFA | Literal transitions in accepted `crim4_family_automaton_check.py`, parsed by AST; the accepted P/N theorem is used only for zero/nonzero. |

## 2. The short drop support E

Set

$$E(c)=(1,0,0,0,1,c),\qquad c\ge0.$$

The actual base E(0) has bottom-to-top row lengths `(1,1,1,1,2,2)`.
Its conjugate has bottom-to-top lengths `(2,6)`, hence increments
`(2,4)`. Thus G(E(0))=0 by the accepted Base contract. This is the
actual final-zero position, not the position obtained by deleting c.

For every c>=1 its complete option table is

| Operation(s) | Exact child | Accepted or inductive value |
|---|---|---|
| D1, trimming all resulting leading zeros | (1,c) | 0 odd / 3 even, I |
| D5 | (1,0,0,0,0,c) | 0 odd / 3 even, Hook k=4 |
| D6 | E(c-1)=(1,0,0,0,1,c-1) | Smaller induction parameter |
| M12,M23,M34,M45 | (1,0,0,1,c) | 1 odd / 2 even, H |
| M56 | (1,0,0,0,c+1) | 0 odd / 3 even, Hook k=3,t=c+1 |
| drop | (1,0,0,0,1) | 3, Hook k=3,t=1 |

The three positive coordinates give D1,D5,D6; five merges and drop
give nine raw operations. Only the displayed four zero-block merges
coincide, leaving six distinct successors for every c>=1.

At c=1 the option values are exactly `(0,0,0,1,0,3)`, whose mex is 2.
At every even c>=2 the values are `(3,3,2,2,3,3)`, whose mex is 0.
At every odd c>=3 they are `(0,0,0,1,0,3)`, whose mex is 2.
Induction on c therefore proves

$$\boxed{G(E(c))=2\ (c\text{ odd}),\qquad
G(E(c))=0\ (c\text{ even}),\quad c\ge0.}\tag{3}$$

The even statement at zero is precisely the proved actual base.
For distinctness, D1 has length two; D5 and D6 have length six and
different fifth coordinates; the three length-five children have
different fourth coordinates or distinct last entries c+1>=2 and 1.
Thus no boundary collision changes the option set at c=1.

## 3. Complete proof of the even V support

For even c>=2, let

$$V_c=(1,0,0,0,1,c,1).$$

It has four positive decrements, six adjacent merges and drop:
eleven raw operations. Its complete eight-child table is

| Operation(s) | Exact child | Complete reason it is not one |
|---|---|---|
| D1, with leading trimming | (1,c,1) | Exactly 2, accepted K at positive even c |
| D5 | F4(c)=(1,0,0,0,0,c,1) | Exactly 2 by the separately frozen F4 theorem at even c>=2 |
| D6 | (1,0,0,0,1,c-1,1) | Its own D1 trims to (1,c-1,1), value 1 by K because c-1 is positive odd |
| D7 | (1,0,0,0,1,c,0) | Its own D1 trims to (1,c,0), value 1 by L at positive even c |
| M12,M23,M34,M45 | (1,0,0,1,c,1) | Its own D4 reaches F3(c)=(1,0,0,0,c,1), value 1 by the frozen even F3 theorem |
| M56 | F3(c+1)=(1,0,0,0,c+1,1) | Exactly 2 by the frozen odd F3 theorem, c+1>=3 |
| M67 | E(c+1)=(1,0,0,0,1,c+1) | Exactly 2 by (3), c+1 odd |
| drop | E(c)=(1,0,0,0,1,c) | Exactly 0 by (3), c even |

All operation indices after the first column are local to the displayed
child. In the D6 row, the first decrement removes the initial 1 and
all three following zeros, leaving exactly `(1,c-1,1)`. The same
leading-zero trim in the D7 row leaves `(1,c,0)`, retaining its final
zero. In the common merge row, the fourth coordinate is the isolated
1, and its decrement gives exactly the three-zero F3(c) target.

The option set contains zero and omits one, so its mex is one. This
proves (2) without induction on V or a value assigned to V at odd
parameters. At c=2, the only lower-parameter reply is the accepted
`(1,1,1)=1`; the other new calls are F4(2), F3(2), F3(3), E(2), E(3),
all inside their explicit proved domains.

There are no additional collisions: D1 has length three; D5,D6,D7
have length seven and differ in their fifth or last coordinates;
the four length-six rows are separated by their zero positions or,
for E(c+1) and E(c), their distinct last entries. These statements
hold throughout even c>=2, including the least parameter.

The following literal DFA identities are supplementary P/N checks,
not positive-value assignments. Every row uses c=2+2m, m>=0.

| Row | Prefix u | q=delta(0,u) | Seed E exponent | r=delta(q,E^seed), with delta(r,EE)=r | Tail v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | `EN` | 3 | 2 | 9 | `NEN` | 12 |
| D5 | `ENNNNN` | 3 | 2 | 9 | `NEN` | 12 |
| D6 | `ENNNNEN` | 5 | 1 | 8 | `NEN` | 5 |
| D7 | `ENNNNEN` | 5 | 2 | 5 | `NN` | 5 |
| M12,M23,M34,M45 | `ENNNEN` | 10 | 2 | 2 | `NEN` | 5 |
| M56 | `ENNNN` | 7 | 3 | 8 | `NEN` | 5 |
| M67 | `ENNNNEN` | 5 | 3 | 8 | `N` | 5 |
| drop | `ENNNNEN` | 5 | 2 | 5 | `N` | 2 |

State 2 is accepting; the other states are rejecting. The final-zero
and odd predecessor rows use explicit value-one replies above,
regardless of their own positive nimbers.

## 4. U2 is excluded, and Bgap is exactly one

For odd d>=3, put c=d-1. The literal D4 operation is

$$
(1,0,0,1,1,d-1,1)\xrightarrow{D4}
(1,0,0,0,1,d-1,1)=V_{d-1}.
$$

The parameter c is even and at least two. Equation (2) therefore
proves G(U2(d))!=1. In particular d=3 reaches V2, which is covered
by the exact least-parameter table above.

The frozen U1 manuscript proves G(U1(d))!=1 on the same odd domain.
Substituting both exclusions into the frozen odd-gap equivalence gives

$$G(B^{gap}_d)=1.$$

This uses the logical direction precisely: **both residual children
avoid one, so Bgap has value one**. It does not turn the two exclusions
into Bgap!=1. The latter inequality was what the abandoned short A=1
route would have required.

## 5. Three literal witnesses refute the short A candidate

For A_d=(1,1,0,1,1,d,1), odd d>=3, the following three actual moves
supply values zero, one and two:

| Operation in A | Exact child | Value |
|---|---|---:|
| M23 | (1,1,1,1,d,1) | 0, exact DFA identity below |
| D2 | Bgap_d=(1,0,0,1,1,d,1) | 1, Section 4 |
| drop | (1,1,0,1,1,d) | 2, accepted OldB theorem at odd d>=3 |

For the zero child, the canonical boundary word is `(EN)^4 E^d NEN`.
The accepted transition data give

$$\delta(0,(EN)^4)=10,\quad\delta(10,EEE)=4,\quad
\delta(4,EE)=4,\quad\delta(4,NEN)=2.$$

Since d=3+2m and 2 is accepting, the child is P throughout the whole
odd domain. No parameter is sampled or extrapolated.

Thus the option set of A contains 0,1,2, and

$$G(A_d)\ge3.$$

This is a lower bound, not an exact value. It refutes A=1 without
requiring any value for Cgap=(1,1,0,0,1,d,1). It also does not settle
the endpoint children S or R of original D4 merely because they
can move to A: an option of unspecified value at least three gives
neither a no-one nor a no-two certificate.

## 6. Dependency and evidence boundary

E uses only old accepted formulas and its exact conjugate base.
V uses E, the old K/L formulas, and the separately frozen F3/F4
theorems. U2 is then excluded by one edge. Only after this do the
U1 obstruction and old odd-gap equivalence establish Bgap=1.
The final A lower bound uses only three literal witnesses. There is
no backward use of Bgap, A, original D4, or the original parent.

The new full tables are exactly E and V: 20 raw operations, 14
distinct successor rows, and 15+28 exact affine pair comparisons.
The four literal U2/V reply identities and the three A witnesses
are separately checked. Source bytes, executed code, stdout, stderr
and actual exit statuses are retained. The earlier exploratory U2
c=2 profile whose EE-fixed-point flag was false is retained in the
U1 author evidence; this proof does not use that profile. The V
table's own c=2 seed identities all satisfy their displayed EE
fixed-point equations.

No SG evaluator, recursive game tree, parameter sweep, old
mathematical checker/test/certificate execution, or CI run was used.
The author has not issued an independent verdict. The two frozen
new dependencies and this body require their separate review and
fresh-context verification before publication.

## Appendix. Old accepted-source hashes

| Source | SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |
| `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `CRIM4_Q_SIX_LEFT_D4_ODD_B.md` | `98a3c8575939f8069d7ac4598a66d7e975a36c25e658864164ff520173f0e57f` |
| `crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
