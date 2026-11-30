# Q: the first remaining D4 short-gap witness is never one

**Status:** independently reviewed and checked by a fresh-context Verifier
for the exact statements and parameter domains below. Its stated companion
premises have also been accepted. Original D4 and the original parent remain open.
See the [review record](../audit/CRIM4_Q_D4_SHORT_INTERFACE_REVIEW.md) and
[current Q Section 29](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#29-both-short-gaps-equal-one-the-a1-shortcut-is-refuted-30-november-2026).

The mathematical body from the accepted-input marker onward is preserved
byte-for-byte from the separately hashed author manuscript. Draft-stage
review requests and conditional acceptance wording there are historical.
The body preserves the first-stage conclusion that U2 was then the sole
remaining Bgap witness. The accepted U2 companion now excludes it too.

**Fixed accepted input:** `b7084d4cd0c3bdc12126109f3278a7b51a7d896c`.

For odd integers d>=3, let

$$U_1(d)=(1,0,0,1,0,d,1).$$

We prove the strict obstruction

$$\boxed{G(U_1(d))\ne1\qquad(d\ge3\text{ odd}).}\tag{1}$$

The literal D4 move reaches `(1,0,0,0,0,d,1)`, whose value one is
proved below by four short parity recurrences. The result does not
assign an exact positive value to U1 and does not prove the required
Bgap exclusion. Relative to the separately frozen odd-gap supplement,
it leaves **only U2** as a possible value-one witness in that test.

## 1. Exact accepted contracts

All positive values below are taken from the actual source statements
at the fixed accepted input. A P/N rejecting state is not used as a
positive-value assertion.

| Contract | Accepted statement and domain |
|---|---|
| Game | `CRIM4_COMPOSITION_GAME.md`, Sections 1-2: decrease one positive increment by one, trim only leading zero increments, merge any adjacent pair, or delete the final increment. |
| Conjugation | Conjugation preserves G; used throughout `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, notably Parts II-III, and explicitly in `CRIM4_Q_TERMINAL_TWO_SUPPORT.md`. |
| Two-row rectangle | `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md`, Section 2.1: G(c,0)=2 for odd c, 0 for even c, every positive c. |
| Two increments | S2 Section 2.1, equation (2.1): G(c,1)=0 for odd c, 3 for even c, every positive c. |
| Two-row base | S2 Section 2.2: G(2,c)=3 for odd c, 0 for even c, every positive c; used at c=4,5. |
| S2-row base | S2 Section 2.2, equation (2.2): G(1,1,c)=1 for odd c, 2 for even c, every positive c; used at c=4,5. |
| Hook | Four Part III, stated input preceding Section 1: G(1,0^k,c)=3 if k+c is even and 0 if k+c is odd, for k>=0 and c>=1. Only k=3,4 and positive c,c+1 are used below. |
| R2 | Four Part III Section 2, equation (2.3): G(1,0,0,c,0)=3 for odd c and 1 for even c, for every positive c. |
| F2 | `CRIM4_Q_TERMINAL_TWO_SUPPORT.md`, Section 2, equation (6): G(1,0,0,c,1)=1 for odd c and 2 for even c, for every positive c. Its actual c=1 base is part of that proof. |

Write

$$R_k(c)=(1,0^k,c,0),\qquad F_k(c)=(1,0^k,c,1),\qquad
H_k(c)=(1,0^k,c).$$

Only the four named families R3, R4, F3 and F4 are newly proved.
There is no assertion about arbitrary k. The complete source domains
above include all substitutions at the smallest new parameter c=2.

## 2. Actual bases at c=1

For k=3 or 4, the bottom-to-top row lengths of R_k(1) are
`1` repeated k+1 times, then `2,2`. Its conjugate has bottom-to-top
row lengths `2,k+3`, hence increments `(2,k+1)`.

For F_k(1), the bottom-to-top row lengths are `1` repeated k+1 times,
then `2,3`. Its conjugate has bottom-to-top lengths `1,2,k+3`, hence
increments `(1,1,k+1)`.

The accepted S2 contracts therefore give the four actual bases:

| New base | Exact conjugate | Accepted value |
|---|---|---:|
| R3(1)=(1,0,0,0,1,0) | (2,4) | 0 |
| R4(1)=(1,0,0,0,0,1,0) | (2,5) | 3 |
| F3(1)=(1,0,0,0,1,1) | (1,1,4) | 2 |
| F4(1)=(1,0,0,0,0,1,1) | (1,1,5) | 1 |

These are theorem applications and explicit conjugations, not computed
SG lookups. No zero-parameter target is silently substituted for a
position obtained by deleting the last increment.

## 3. Two terminal-zero parity recurrences

For c>=2, the entire option set of R3(c) is the following four rows.

| Operation(s) | Exact child |
|---|---|
| D1, with all resulting leading zeros trimmed | (c,0) |
| D5 | R3(c-1)=(1,0,0,0,c-1,0) |
| M12,M23,M34,M45 | R2(c)=(1,0,0,c,0) |
| M56, drop | H3(c)=(1,0,0,0,c) |

This lists its two positive decrements, five merges and final deletion:
eight raw operations and four distinct children. Starting at R3(1)=0,
ordinary induction on c gives

$$\boxed{G(R_3(c))=0\ (c\text{ odd}),\qquad
G(R_3(c))=2\ (c\text{ even}),\quad c\ge1.}\tag{2}$$

Indeed at even c>=2 the four child values are `(0,0,1,0)`, whose mex
is 2. At odd c>=3 they are `(2,2,3,3)`, whose mex is 0.

Similarly, the complete R4(c) table for c>=2 is

| Operation(s) | Exact child |
|---|---|
| D1, with leading trimming | (c,0) |
| D6 | R4(c-1)=(1,0,0,0,0,c-1,0) |
| M12,M23,M34,M45,M56 | R3(c)=(1,0,0,0,c,0) |
| M67, drop | H4(c)=(1,0,0,0,0,c) |

There are two decrements, six merges and drop: nine raw operations,
four distinct children. With R4(1)=3 and the already-proved (2),
induction gives

$$\boxed{G(R_4(c))=3\ (c\text{ odd}),\qquad
G(R_4(c))=1\ (c\text{ even}),\quad c\ge1.}\tag{3}$$

At even c the four values are `(0,3,2,3)`, with mex 1. At odd c>=3
they are `(2,1,0,0)`, with mex 3. Both c=2 transitions call only
their displayed actual c=1 bases.

## 4. Two final-one parity recurrences

For c>=2 the complete F3(c) table is

| Operation(s) | Exact child |
|---|---|
| D1, with leading trimming | (c,1) |
| D5 | F3(c-1)=(1,0,0,0,c-1,1) |
| D6 | R3(c)=(1,0,0,0,c,0) |
| M12,M23,M34,M45 | F2(c)=(1,0,0,c,1) |
| M56 | H3(c+1)=(1,0,0,0,c+1) |
| drop | H3(c)=(1,0,0,0,c) |

The three positive decrements, five merges and final deletion give
nine raw operations and six distinct children. From F3(1)=2,
induction using (2) and the accepted F2 contract proves

$$\boxed{G(F_3(c))=2\ (c\text{ odd}),\qquad
G(F_3(c))=1\ (c\text{ even}),\quad c\ge1.}\tag{4}$$

At even c>=2 the six values in table order are `(3,2,2,2,3,0)`,
whose mex is 1. At odd c>=3 they are `(0,1,0,1,0,3)`, whose mex
is 2. The first induction step uses exactly F3(1), R3(2) and F2(2).

Finally, the complete F4(c) table for c>=2 is

| Operation(s) | Exact child |
|---|---|
| D1, with leading trimming | (c,1) |
| D6 | F4(c-1)=(1,0,0,0,0,c-1,1) |
| D7 | R4(c)=(1,0,0,0,0,c,0) |
| M12,M23,M34,M45,M56 | F3(c)=(1,0,0,0,c,1) |
| M67 | H4(c+1)=(1,0,0,0,0,c+1) |
| drop | H4(c)=(1,0,0,0,0,c) |

The three positive decrements, six merges and drop give ten raw
operations and six distinct children. With F4(1)=1, (3) and (4),
induction gives

$$\boxed{G(F_4(c))=1\ (c\text{ odd}),\qquad
G(F_4(c))=2\ (c\text{ even}),\quad c\ge1.}\tag{5}$$

At even c the six values are `(3,1,1,1,0,3)`, with mex 2. At odd
c>=3 they are `(0,2,3,2,3,0)`, with mex 1.

For each R table, different tuple lengths separate three of the four
rows; the two shorter rows are distinguished by the position of the
variable and the retained terminal zero. For each F table, the two
full-length children differ in their last entry, while among the three
shorter children F_(k-1)(c) has a positive penultimate entry and final
1, and the two H children have penultimate 0 and distinct final entries
c+1 and c. The trimmed two-entry child has a different length. Thus
there is no extra collision at c=2 or at any larger parameter. Exact
affine comparisons in the author evidence check these same equalities;
the displayed grouped labels are the complete duplicate groups.

## 5. The literal obstruction and the remaining Bgap test

The fourth coordinate of U1(d) is positive. Its legal D4 move is

$$
(1,0,0,1,0,d,1)\xrightarrow{D4}
(1,0,0,0,0,d,1)=F_4(d).
$$

No leading-zero trimming occurs because the first coordinate remains
one. The target's four internal zeros are all retained. For every odd
d>=3, (5) gives this exact target value one. A position cannot have
the same Grundy value as any of its options, so (1) follows.

The use at d=3 is F4(3), proved from the actual F4(1) base through
F4(2). There is no imported theorem restricted to d>=5 or c>=4 here.

The odd-gap supplement `CRIM4_Q_D4_ODD_GAP_REPLIES.md`, frozen at
SHA-256
`c59dc979f2eacfa1289d9c85786c37f0844f07bf2729b9bf4cb72930f754f51b`,
proves, conditionally on its independently accepted inputs,

$$G(B^{gap}_d)=1\quad\Longleftrightarrow\quad
G(U_1(d))\ne1\ \text{and}\ G(U_2(d))\ne1,$$

where Bgap=(1,0,0,1,1,d,1) and U2=(1,0,0,1,1,d-1,1).
Relative to that separately frozen statement, (1) simplifies it to

$$\boxed{G(B^{gap}_d)=1\quad\Longleftrightarrow\quad
G(U_2(d))\ne1.}\tag{6}$$

Equivalently, Bgap differs from one if and only if U2 has value one.
Neither side of this last equivalence is proved here. In particular,
the desired short A theorem requires Bgap to differ from one; proving
U1 differs from one removes a possible witness and does not establish
the needed exclusion. No exact value of U2, Bgap, A, original D4, the
original parent, or general Q is assigned.

## 6. Dependencies and evidence boundary

The positive dependency order is accepted R2 -> R3 -> R4 and accepted
F2 plus R3 -> F3, followed by R4 plus F3 -> F4. Every induction calls
only c-1 in the same family. All four have explicit accepted c=1
bases. U1 is not used in any support proof. The frozen odd-gap input
is needed only for consequence (6), not for the new obstruction (1).

The promoted positive proofs use exactly four complete named one-step
tables: R3, R4, F3 and F4. These have 36 raw operations and 20 distinct
successor rows in total. There are 6,6,15,15 distinct-row affine pair
comparisons. The single U1 D4 edge is also explicitly checked in the
author's U1 exploratory inventory. These are counts of actual finite
mathematical objects, not claims about coverage of arbitrary games.

The author also inspected U1's and U2's complete one-step inventories.
The U2 c=2 central-predecessor profile has an EE-fixed-point flag of
false: the seed E^1 reaches state 6, and the subsequent EE reaches
state 11. That exploratory row is not promoted to an all-parameter
profile. No U2 value is inferred from it or from any rejecting state.

Only new symbolic one-step bookkeeping, exact affine equalities,
literal transition data parsed by AST, and the explicit mathematical
mex inductions above were used. No SG evaluator, recursive game tree,
parameter sweep, old mathematical program/test/certificate execution,
or CI was used. Actual source commands, outputs, stderr and exit
statuses are retained in author evidence. This draft still requires
independent Reviewer and fresh-context Verifier decisions.

## Appendix. Accepted-source bindings

| Source | SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |
| `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `CRIM4_Q_TERMINAL_TWO_SUPPORT.md` | `63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f` |
| `crim4_family_automaton_check.py` (literal data used only in exploratory P/N inventory) | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
