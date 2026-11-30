# Q: an even central reply for two children of the O-D2 D8 candidate

**Author mathematical manuscript; independent review and fresh verification
are separate.** Fixed accepted repository input:
`ad41ccec394051a4014da064dd8f3180041d728f`.

For every even c>=2 define

$$T_c=(1,0,1,0,0,0,c,0,1),\qquad
Z_c=(1,0,1,0,0,0,c,0,0).$$

The exact new results are

$$\boxed{G(Z_c)=1,\qquad G(T_c)=2\quad(c\ge2\text{ even}),
\qquad G(E_2)=2,\quad E_2=(1,0,1,0,0,0,2).}\tag{1}$$

E2 is a separately proved fixed boundary, not a new assertion about
all parameters of a row family. T2 is the actual boundary instance
of the one complete T table below. It is not counted as a second
parameterized family or a fourth table.

For odd d>=3, T_(d-1) supplies two actual replies from children of
the separately investigated source C_d=(1,0,1,0,0,1,d,0,1).
This note alone does not assign a value to C, close O-D2, or assign
any parent value. All letters and indices are local to their full
displayed tuples.

## 1. Rules, exact old contracts and dependency order

The rules in `CRIM4_COMPOSITION_GAME.md`, Sections 1-2, are a
positive-coordinate decrement with only newly leading zeros trimmed,
an adjacent merge, and final-coordinate deletion. Internal and final
zeros remain.

The accepted 17-state P/N DFA starts at 0, has E/N columns, and
accepts {0,1,2,4,10,14,16}. Its literal assignments in
`crim4_family_automaton_check.py` are read as data; that program is
not executed. Only acceptance gives value zero. No exact positive
value is inferred from rejection.

The following are the precise old positive inputs.

| Contract | Complete accepted statement | Source and exact use |
|---|---|---|
| R3 | G(1,0,0,0,c,0)=2 for positive even c | `CRIM4_Q_D4_U1_OBSTRUCTION.md`, Section 3, (2); use every even c>=2 |
| Bare F | G(a,1^q,0^k,1)=2 for a>=3, k>=1, q>=0, a+k odd | `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, Theorem 4; a=c>=4 even, q=0,k=1 |
| CF | G(1,1,0,0,c,0,1)=2 for even c>=4 | `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, Part I Section 7, C-prefix F at q=0,k=1 |
| Actual CF2 | G(1,1,0,0,2,0,1)=2 | `CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md`, Section 3.6 |
| Old E-even | G(1,0,1,0,0,0,c)=2 for even c>=4 | `CRIM4_Q_O_EVEN_GAP_REPLY.md`, Section 2.1, (3); use only c>=4 |
| S-even | G(2,0,0,0,c,0,0)=1 for even c>=4 | `CRIM4_Q_O_M67_EVEN_REPLY.md`, Section 2, (2) |
| Actual S2 | G(2,0,0,0,2,0,0)=1 | `CRIM4_Q_O_D8_THREE_ZERO_REPLY.md`, Section 2, actual S2 conjugate (3,0,4,0) |
| L-odd | G(1,1,0,0,0,t)=2 for every positive odd t | `CRIM4_Q_D4_CGAP_OBSTRUCTION.md`, Section 3, (6); use only actual t=1 |
| L-even | G(1,1,0,0,0,c)=1 for even c>=2 | `CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md`, Section 2, (2); use only actual c=2 |
| D-row | G(2,0,c)=2 for even c>=2 | Four-left reduction, Part I Section 2; use only c=6 |
| Two-terminal-two | G(2,c,2)=2 for even c>=2 | `CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md`, Section 3.1; use only c=4 |

All old sources are fixed at the pin above. In particular the old
E-even, CF and S-even formulas are not extended from c>=4 to two.
The actual CF2 and S2 are separate accepted inputs; E2 is proved
in Section 3. The positive-odd L theorem explicitly includes its
actual t=1 base, which is the only such call in this proof.

The acyclic order is old inputs; Z and fixed E2 independently;
the two fixed conjugate targets in Section 4; the actual T2 base;
then T by decreasing even parameter. No value of C, O, or a
currently proposed sibling family is assumed.

## 2. The terminal-double-zero support Z has value one

Z has three positive coordinates, eight adjacent pairs and drop:
twelve raw operations and six distinct children.

| Z operation(s) | Complete child | Value or actual reply excluding one |
|---|---|---|
| D1, leading trim | (1,0,0,0,c,0,0) | P, value 0 |
| D3 | (1,0,0,0,0,0,c,0,0) | P, value 0 |
| D7 | (1,0,1,0,0,0,c-1,0,0) | P, value 0 |
| M12,M23 | W_c=(1,1,0,0,0,c,0,0) | Its M12 reaches (2,0,0,0,c,0,0)=1 by S-even or actual S2 |
| M34,M45,M56,M67 | (1,0,1,0,0,c,0,0) | P, value 0 |
| M78,M89,drop | (1,0,1,0,0,0,c,0) | P, value 0 |

The nonzero child W does not have its exact value asserted. Its
M12 sums its first two 1s, retaining all three zeros and both
terminal zeros. At c>=4 its target is the exact S-even contract.
At c=2 it is the independently accepted S2 boundary. The actual
old conjugate words are

$$\texttt{EENNNNEENNN}\ \longleftrightarrow\
\texttt{EEENNEEEENN},$$

for S2=(2,0,0,0,2,0,0) and (3,0,4,0), whose value one is in
the old c=4 contract. We import that accepted fixed value; no
new S theorem or extension to c=2 is presumed.

Thus W cannot be one. Every other child is zero by the following
literal identities. There is a zero option and no one option, so

$$G(Z_c)=1\qquad(c\ge2\text{ even}).\tag{2}$$

Write c=2+2n, n>=0, and each word as u E^(c+b) v. The entries
q, seed exponent, r, EE(r), final are the actual prefix state,
minimum exponent, its resulting state, EE image, and suffix image.

| Z operation(s) | u | q | Seed exponent | r | EE(r) | v | Final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | ENNNN | 7 | 2 | 5 | 5 | NNN | 2 |
| D3 | ENNNNNN | 7 | 2 | 5 | 5 | NNN | 2 |
| D7 | ENNENNNN | 2 | 1 | 4 | 4 | NNN | 2 |
| M12,M23 | ENENNNN | 13 | 2 | 12 | 12 | NNN | 9 |
| M34,M45,M56,M67 | ENNENNN | 5 | 2 | 5 | 5 | NNN | 2 |
| M78,M89,drop | ENNENNNN | 2 | 2 | 2 | 2 | NN | 2 |

Every seed is EE-fixed, including the actual central exponent one
at c=2. The table has five P rows and one N row; it is not an
all-P table. All 15 pairs of different complete rows are separated
by lengths and simultaneous coordinate equations on even c>=2.

## 3. The actual E2 boundary has value two

Consider the one fixed source E2=(1,0,1,0,0,0,2). Its three
positive decrements, six adjacent merges and drop give ten raw
operations and six distinct children.

| E2 operation(s) | Complete fixed child | Value or actual reply excluding two | Actual canonical word | DFA final |
|---|---|---|---|---:|
| D1, leading trim | (1,0,0,0,2) | 0 | ENNNNEEN | 2 |
| D3 | (1,0,0,0,0,0,2) | 0 | ENNNNNNEEN | 2 |
| D7 | (1,0,1,0,0,0,1) | M12 reaches (1,1,0,0,0,1)=2 by L-odd at its actual t=1 | ENNENNNNEN | 8 |
| M12,M23 | (1,1,0,0,0,2) | Exactly 1 by L-even at c=2 | ENENNNNEEN | 9 |
| M34,M45,M56,M67 | (1,0,1,0,0,2) | 0 | ENNENNNEEN | 2 |
| drop | (1,0,1,0,0,0) | 0 | ENNENNNN | 2 |

The stated replies and old-value calls retain every displayed zero.
The fixed words establish the four zero rows. The remaining rows
give one and an actual value-two response. All six tuples are
pairwise distinct; the 15 comparisons are fixed comparisons, not
parameter samples. The complete mex is therefore

$$G(1,0,1,0,0,0,2)=2.\tag{3}$$

This is an independent fixed proof from old inputs. It does not
invoke the c>=4 E-even theorem at two and does not use T2.

## 4. Two exact fixed value-two targets for T2

Conjugation reverses the canonical word and exchanges E,N; it
preserves legal row/column deletions and G. Two fixed replies need
the following actual identities.

| Name | Complete fixed target | Source word | Actual conjugate | Conjugate word | Old value |
|---|---|---|---|---|---|
| H1 | (1,0,0,0,0,0,2,0) | ENNNNNNEENN | (2,0,6) | EENNEEEEEEN | 2 by D-row at c=6 |
| H2 | (1,0,1,0,0,0,1,0) | ENNENNNNENN | (2,4,2) | EENEEEENEEN | 2 by Two-terminal-two at c=4 |

Each right-hand word is literally the reverse-and-exchange of its
left-hand word. Both old parameters lie in their stated even
domains. Consequently G(H1)=G(H2)=2. These are two fixed theorem
applications, not numerical Grundy evaluations or general claims
about moving internal zeros.

## 5. The complete T table, including its true c=2 boundary

T has four positive coordinates, eight adjacent merges and drop:
thirteen raw operations and eight distinct children on even c>=2.

| T operation(s) | Complete child | Complete exclusion of two |
|---|---|---|
| D1, leading trim | (1,0,0,0,c,0,1) | drop reaches R3(c)=(1,0,0,0,c,0)=2, every even c>=2 |
| D3 | (1,0,0,0,0,0,c,0,1) | If c>=4, D1 with leading trim reaches (c,0,1)=2 by Bare F; if c=2, drop reaches H1=2 |
| D7 | (1,0,1,0,0,0,c-1,0,1) | If c>=4, its D7 reaches T_(c-2)=2 by the strictly smaller induction parameter; if c=2, drop reaches H2=2 |
| D9 | Z_c=(1,0,1,0,0,0,c,0,0) | Exactly 1 by Section 2 |
| M12,M23 | (1,1,0,0,0,c,0,1) | Its M23 reaches (1,1,0,0,c,0,1)=2: CF at c>=4, actual CF2 at c=2 |
| M34,M45,M56,M67 | (1,0,1,0,0,c,0,1) | Its M12 reaches the same exact CF target, with the same endpoint split |
| M78,M89 | (1,0,1,0,0,0,c,1) | drop reaches (1,0,1,0,0,0,c)=2: Old E-even at c>=4, the actual E2 proof at c=2 |
| drop | (1,0,1,0,0,0,c,0) | P, value 0 |

These are single replies from the displayed T children. They are
not value-two options of T. In the central row, the second D7 is
legal because c-1>=3 when c>=4. It reduces that same coordinate
to c-2>=2 and leaves the final zero followed by one intact.

The D3 reply at c>=4 removes the first 1 and all five newly
leading zeros, leaving exactly (c,0,1). Bare F applies because
c>=4 and c+1 is odd. At c=2 that bare target is not covered by
Bare F and is not used: the actual alternative is the displayed
drop to H1.

The first CF reply merges the child's second 1 with its following
zero; the second merges the initial 1 with its following zero.
Both literally reach (1,1,0,0,c,0,1). No arbitrary prefix
preservation of positive values is asserted.

The whole-domain profiles, all starting at c=2, are:

| T operation(s) | u | q | Seed exponent | r | EE(r) | v | Final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | ENNNN | 7 | 2 | 5 | 5 | NNEN | 5 |
| D3 | ENNNNNN | 7 | 2 | 5 | 5 | NNEN | 5 |
| D7 | ENNENNNN | 2 | 1 | 4 | 4 | NNEN | 5 |
| D9 | ENNENNNN | 2 | 2 | 2 | 2 | NNN | 5 |
| M12,M23 | ENENNNN | 13 | 2 | 12 | 12 | NNEN | 12 |
| M34,M45,M56,M67 | ENNENNN | 5 | 2 | 5 | 5 | NNEN | 5 |
| M78,M89 | ENNENNNN | 2 | 2 | 2 | 2 | NEN | 5 |
| drop | ENNENNNN | 2 | 2 | 2 | 2 | NN | 2 |

The drop row is zero on the entire domain. Every other rejecting
state is only a nonzero record; the exclusions and one witness
come from the mathematical certificates in the preceding table.

The displayed groups exhaust all literal duplicate operations.
For all 28 pairs of different rows, compare their lengths and,
when the lengths agree, solve every affine coordinate equation
simultaneously. No solution is an even integer c>=2. In
particular no extra collision is omitted at c=2. This method
likewise gives the 15 Z comparisons already stated in Section 2.

## 6. Actual base and strict even-parameter induction

First specialize the entire Section 5 table at c=2. Its drop row
is zero; its D9 row is the already proved Z2=1. The six other
rows are excluded from two respectively by R3(2), H1, H2,
actual CF2, actual CF2, and fixed E2. All these statements are
proved before T is invoked. Therefore this same complete table
has mex two at its actual least parameter:

$$G(T_2)=2.$$

Now use induction on n=(c-2)/2. For even c>=4, every certificate
in Section 5 is already unconditional except the central D7
reply. Its target is T_(c-2), which has rank n-1 and value two
by induction. The reply is legal and strictly decreases the rank.
All eight options therefore avoid two, while zero and one are
present. Their complete mex is two, proving

$$\boxed{G(T_c)=2\quad(c\ge2\text{ even}).}\tag{4}$$

The boundary and induction step use the same eight-row table.
The proof makes no call to T0, assumes no odd-parameter T value,
and does not replace the actual T2 boundary by a c>=4 theorem.

## 7. Two exact uses in the separate C proof

For odd d>=3, let C_d=(1,0,1,0,0,1,d,0,1). Its two children
of interest have the actual source edges

$$\begin{aligned}
C_d&\xrightarrow{D6}(1,0,1,0,0,0,d,0,1),\\
C_d&\xrightarrow{D7}(1,0,1,0,0,1,d-1,0,1).
\end{aligned}$$

From these respective children, the actual replies are

$$\begin{aligned}
(1,0,1,0,0,0,d,0,1)
&\xrightarrow{D7}(1,0,1,0,0,0,d-1,0,1)=T_{d-1},\\
(1,0,1,0,0,1,d-1,0,1)
&\xrightarrow{D6}(1,0,1,0,0,0,d-1,0,1)=T_{d-1}.
\end{aligned}$$

Here d-1 is even and at least two, so (4) gives both targets
value two. The least d=3 calls exactly T2, whose true base was
proved above. Each of these two C children therefore avoids two.
This supplies two exclusions to a separate complete C mex proof;
it is not itself a C value claim or an O-D2 closure.

## 8. Counts, author evidence and scope

| Source table | Type and domain | Raw operations | Within-table rows | Affine pairs | Fixed pairs | EE profiles | Fixed child words |
|---|---|---:|---:|---:|---:|---:|---:|
| Z | Even c>=2 | 12 | 6 | 15 | 0 | 6 | 0 |
| Actual E2 | One fixed source | 10 | 6 | 0 | 15 | 0 | 6 |
| T | Even c>=2, with actual boundary cases in the certificates | 13 | 8 | 28 | 0 | 8 | 0 |
| Total | Three complete tables | 35 | 20 | 43 | 15 | 14 | 6 |

There are three complete mex proofs: Z on its full even domain,
fixed E2, and T on its full even domain by its explicit T2 base
and strictly decreasing induction. The T2 specialization is not
counted again as a fourth table or a fourth new value family.
There are two new fixed conjugate applications, H1 and H2; the
separate S2 conjugacy is an old accepted boundary input.

The specified edge records comprise ten support-proof replies
(one for Z, one for E2, and eight case-specific replies for T),
two C-to-child identifications and two application replies: fourteen
in total. The T-D9 one witness and other listed table operations
are already included in their complete source tables. These counts
refer to actual symbolic proof objects, not parameter samples or
globally unique positions.

The author's bookkeeping reads pinned source bytes, generates only
the three explicitly named one-layer tables, compares every complete
row pair, checks literal words and actual minimum-seed/EE/suffix
identities, checks fixed conjugate words and the stated single
edges, and records the endpoint domains and strict induction rank.
It does not compute Grundy values. No SG evaluator, recursive game
tree, numerical parameter sweep, old mathematical checker or
certificate, or CI is executed. Author observations are not an
independent review verdict or a formalization.

The earlier B/C/J4 exploration and obstruction, and exploratory
conjugates not used in this proof, are retained as separate author
history and are excluded from the table and mex counts above.
No value of C, A=(1,0,1,0,0,1,d,1,1), O, original D4, the
original parent, general Q or a staircase is concluded here.

## 9. Fixed source identities

All following research sources are read with git show at the stated
accepted input; no old program is executed.

| Source | SHA-256 |
|---|---|
| CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| crim4_family_automaton_check.py | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |
| CRIM4_Q_O_M67_EVEN_REPLY.md | 11c0e70a7e360f92a2c1b205c3940a149fb2dd3d3deb2c0a37fcf9dc248b3c64 |
| CRIM4_Q_O_D8_THREE_ZERO_REPLY.md | 742657471d4409ef2ef7f6284030e8d9b20270d0cbbb51de87df48aa74e825bd |
| CRIM4_Q_D4_U1_OBSTRUCTION.md | 144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0 |
| CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md | 9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415 |
| CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md | ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9 |
| CRIM4_Q_O_EVEN_GAP_REPLY.md | c62f4451e8ac4c433fd30b945264b3b877ffc04c55fd32c23f17a481606dcd15 |
| CRIM4_Q_D4_CGAP_OBSTRUCTION.md | b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1 |
| CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md | 75333c4d70e74372b119adac680fef6c2a1173ad9a48351a5b22f847e082275a |
| CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md | 2da770257b61926ac3518d2f1a475204778395ef75dd502443b0885d4c69e33f |
