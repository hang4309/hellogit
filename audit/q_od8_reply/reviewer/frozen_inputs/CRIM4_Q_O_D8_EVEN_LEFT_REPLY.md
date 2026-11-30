# Q: an even zero-gap value-two reply for the O-D8 route

**Status:** frozen author manuscript, pending independent review and fresh
verification. Fixed accepted source checkpoint:
`e223fab2ac62853f5fba48fcc040e4f5ea14294a`.
All letters and move indices below are local to their complete tuples.

For every even c>=4, define

\[
R_c=(2,0,0,0,c,0,1).
\]

This note proves

\[
\boxed{G(R_c)=2\quad(c\ge4\text{ even}).}\tag{1}
\]

For odd d>=3, the actual reply

\[
B_d=(2,0,0,0,1,d,0,1)
\xrightarrow{M56}R_{d+1}
\]

therefore excludes B_d from two. B is the local D2 child of
`E_d=(2,1,0,0,1,d,0,1)`. This proves one exclusion needed in E's
complete mex, not E=2 or an O-D8 closure by itself. No R2 value
or odd-parameter R formula is asserted.

## 1. Rules and exact source contracts

The game rules in `CRIM4_COMPOSITION_GAME.md`, Sections 1-2, are
positive-coordinate decrement, trimming only newly leading zeros;
adjacent merge; and deletion of the final coordinate. Internal and
terminal zeros remain. The canonical word is
`E^(a_1) N ... E^(a_r) N`.

The accepted 17-state DFA starts at 0, has E/N transition columns,
and accepts `{0,1,2,4,10,14,16}`. Its literal data are read from
`crim4_family_automaton_check.py`; the old program is not executed.
Only an accepting state supplies a zero value. Rejecting states
provide no exact positive value.

The five positive inputs are the following precise accepted contracts.

| Name | Complete contract and exact source | Use below |
|---|---|---|
| Bare F | `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, Theorem 4: G(a,1^q,0^k,1)=2 for a>=3, k>=1, q>=0 and a+k odd | a=c>=4 even, q=0, k=1, giving G(c,0,1)=2 |
| Old K | `CRIM4_Q_D4_CGAP_OBSTRUCTION.md`, Section 4, equation (7): G(2,0,0,0,t,0)=2 for odd t>=3 | t=c-1>=3 |
| Old S | `CRIM4_Q_O_M67_EVEN_REPLY.md`, Section 2, equation (2): G(2,0,0,0,c,0,0)=1 for even c>=4 | Same even c>=4 |
| Old F | `CRIM4_Q_O_EVEN_GAP_REPLY.md`, Section 2.3, equation (5): G(2,0,0,c,0)=2 for even c>=4 | Same even c>=4 |
| Old A | `CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md`, Section 2, equation (2): G(2,0,0,0,t+1)=2 for odd t>=3 | t=c-1>=3, giving G(2,0,0,0,c)=2 |

These are identity or explicitly displayed affine substitutions. In
particular Bare F applies because c+1 is odd and c>=4 exceeds its
leading-increment minimum 3. Both t=c-1 calls have odd parameter
at least 3. None of these contracts is extended to c=2.

## 2. Complete one-layer table

R has positive coordinates 1,5,7, six adjacent pairs and final
deletion. Thus there are ten raw operations and six distinct children.

| R operation(s) | Complete child | Established value or actual value-two reply |
|---|---|---|
| D1 | (1,0,0,0,c,0,1) | Its D1, with leading trimming, reaches (c,0,1)=2 by Bare F |
| D5 | (2,0,0,0,c-1,0,1) | Its drop reaches (2,0,0,0,c-1,0)=2 by Old K |
| D7 | (2,0,0,0,c,0,0) | Exactly 1 by Old S |
| M12,M23,M34,M45 | (2,0,0,c,0,1) | Its drop reaches (2,0,0,c,0)=2 by Old F |
| M56,M67 | (2,0,0,0,c,1) | Its drop reaches (2,0,0,0,c)=2 by Old A |
| drop | (2,0,0,0,c,0) | P, value 0, DFA state 2 |

Each listed reply is one legal move from its displayed source. In
the first row, that source's initial 1 becomes zero and its four
resulting leading zeros are removed, leaving exactly `(c,0,1)`.
The penultimate zero is retained. The three drop replies remove
only their final coordinate. They do not decrement a final 1 into
zero. The D7 row of the R table, by contrast, retains both terminal
zeros and is precisely the Old S family.

The only duplicate groups are the four zero-block merges and
M56=M67. To exclude additional collisions, separate length-seven
decrement children from length-six merge/deletion children. Within
the former, D1 has first coordinate 1, while D5 and D7 differ at
the central and final coordinates. Within the latter, the zero-block
merge has positive c in coordinate 4, where the other two have zero;
those last two rows have different final coordinates, 1 and 0.
Thus all six rows remain distinct throughout even c>=4.

## 3. Exact word identities

Write each child word as `u E^(c+b) v`, with c=4+2n and n>=0.
The following gives the prefix state q, actual minimum exponent,
seed state r, its EE image and the final state after v. Every
displayed r is EE-fixed, so these are whole-domain identities.

| R operation(s) | u | q | Seed exponent | r | EE(r) | v | Final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `ENNNN` | 7 | 4 | 5 | 5 | `NNEN` | 5 |
| D5 | `EENNNN` | 2 | 3 | 4 | 4 | `NNEN` | 5 |
| D7 | `EENNNN` | 2 | 4 | 2 | 2 | `NNN` | 5 |
| M12,M23,M34,M45 | `EENNN` | 5 | 4 | 5 | 5 | `NNEN` | 5 |
| M56,M67 | `EENNNN` | 2 | 4 | 2 | 2 | `NEN` | 5 |
| drop | `EENNNN` | 2 | 4 | 2 | 2 | `NN` | 2 |

The central c-1 child has minimum exponent 3. It is not assigned
an exact value from state 5; its old K reply supplies the required
exclusion. The D7 child's exact one likewise comes from Old S,
not from that same rejecting state. No parameter sweep is used.

## 4. Complete mex and the actual orientation edges

The complete R table contains zero in its drop row and one in its
D7 row. Every other child has an actual value-two option and
therefore differs from two. The table consequently contains zero
and one and excludes two everywhere. Its mex is exactly two,
proving (1), without induction or any new companion premise.

For odd d>=3, E's actual D2 edge is

\[
(2,1,0,0,1,d,0,1)\xrightarrow{D2}
(2,0,0,0,1,d,0,1)=B_d.
\]

B's M56 merges its fifth coordinate 1 and sixth coordinate d:

\[
B_d\xrightarrow{M56}(2,0,0,0,d+1,0,1)=R_{d+1}.
\]

The new parameter c=d+1 is even and at least four, so (1) applies,
including exactly d=3 -> c=4. Hence

\[
\boxed{G(B_d)\ne2\quad(d\ge3\text{ odd}).}\tag{2}
\]

This is a single reply from B. The two-edge chain from E is not
counted as an E option of value two. E=2, O-D8, O=2, the original
parent equality, general Q=3 and the staircase formula remain
outside this manuscript's claims. The result does not depend on
the separately investigated L=1 route, any new R2 proof, or any
new odd-leading-three support.

## 5. Source bindings and proof-object accounting

All accepted sources are read with `git show` at the stated pin.
The author bookkeeping reconstructs one complete table, ten raw
operations, six distinct rows, all fifteen exact affine row-pair
equations, six canonical-word identities, four proof replies and
two orientation edges. It checks five old theorem substitutions.
These are symbolic proof-object counts, not globally distinct
positions, parameter samples, or independent acceptance decisions.

The earlier five-table L=1 exploration is retained as unused author
history and is excluded from this manuscript and its denominators.
No SG evaluator, recursive game tree, numerical parameter sweep,
old mathematical checker/certificate or CI is executed. A separate
Reviewer and fresh Verifier must independently assess the frozen
mathematics before it is accepted.

| Accepted research source | SHA-256 |
|---|---|
| CRIM4_COMPOSITION_GAME.md | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| crim4_family_automaton_check.py | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
| CRIM4_Q_D4_CGAP_OBSTRUCTION.md | `b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1` |
| CRIM4_Q_O_M67_EVEN_REPLY.md | `11c0e70a7e360f92a2c1b205c3940a149fb2dd3d3deb2c0a37fcf9dc248b3c64` |
| CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md | `55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c` |
| CRIM4_Q_O_EVEN_GAP_REPLY.md | `c62f4451e8ac4c433fd30b945264b3b877ffc04c55fd32c23f17a481606dcd15` |
