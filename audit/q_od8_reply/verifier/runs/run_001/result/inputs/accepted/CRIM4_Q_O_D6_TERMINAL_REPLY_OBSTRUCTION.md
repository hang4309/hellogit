# Q: the terminal candidate for local O-D6 is not two

**Status:** author draft, pending independent review and verification.
**Fixed accepted input:** `72d33fcc7e748547fafff40c010b604be76cd7a2`.

For every odd integer d>=3, define the local O-D6 source and its
proposed terminal reply by

$$U^{O6}_d=(1,1,1,0,0,0,d,1,1),\qquad
K^{O6}_d=(1,1,1,0,0,0,d,1).$$

The source U^{O6} is the sixth-coordinate decrement child of
`O_d=(1,1,1,0,0,1,d,1,1)`. This manuscript proves

$$\boxed{G(M_d)=2,\quad M_d=(1,2,0,0,0,d,1),\qquad
G(K^{O6}_d)\ne2\quad(d\ge3\text{ odd}).}\tag{1}$$

The decisive edge is `K^{O6}_d --M23--> M_d`. Thus the legal
`U^{O6}_d --drop--> K^{O6}_d` edge cannot be an SG-2 reply. This
is an unbounded counterargument to the proposed helper value, not
an unresolved gap in its proof and not finite SG evidence.

It does **not** prove `G(U^{O6}_d)!=2`. Section 7 supplies U^{O6}'s
complete one-step table and retains all still-unassigned positive values.
The original parent D6, already proved in the repository, is a different
row; this manuscript concerns only the local O-D6 source displayed above.

## 1. Rules, old inputs, and dependency order

All move indices are local to the displayed tuple. The game rules are
positive-coordinate decrement, trimming only leading zeros, adjacent
merge, and deletion of the final coordinate. Internal and terminal zeros
remain. These are `CRIM4_COMPOSITION_GAME.md`, Sections 1-2.

The following exact old positive statements are the only imported ones.

| Contract | Accepted statement and exact source |
|---|---|
| Jold | `CRIM4_Q_D4_CGAP_OBSTRUCTION.md`, Section 2, (5): G(2,0,0,0,t)=1 for every positive odd t. Used at t=d>=3. |
| Kold | The same file, Section 4, (7): G(2,0,0,0,t,0)=2 for odd t>=3. Used at t=d. |
| Lold | The same file, Section 3, (6): G(1,1,0,0,0,t)=2 for every positive odd t. Used only in the K diagnostic at t=d. |
| F3 | `CRIM4_Q_D4_U1_OBSTRUCTION.md`, Section 4, (4): G(1,0,0,0,t,1)=2 for every positive odd t. Used at t=d. |
| Dold | `CRIM4_Q_SECOND_ZERO_LAST_REPLY.md`, Section 2, (2): G(2,0,0,t,1)=2 for odd t>=3. Used at t=d. |
| Actual M1 | `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md`, Section 3, (3.1): G(1,1,c,1^q,0,1)=2 for every even c>=4 and q>=0. Used only at c=4,q=0. |

Conjugation exchanges row and column deletions and preserves G. Its
boundary-word operation is reversal followed by exchange of E,N. The
actual M1 conjugation is explicitly displayed in Section 5.

For zero statements use the accepted public P/N DFA, with initial state
0, transition columns E,N, and accepting set `{0,1,2,4,10,14,16}`.
The literal transition data are read by AST from the pinned
`crim4_family_automaton_check.py`; that old checker is not executed.
A rejecting state is never assigned an exact positive nimber.

Three short new support families, displayed with the same arbitrary
odd d>=3, are

$$A_d=(2,0,0,0,d+1),\qquad
E_d=(3,0,0,0,d-1,0),\qquad
B_d=(3,0,0,0,d,1).$$

We establish A=2 and E=1 independently from old contracts and P facts,
then B=1 using E and Jold, then M=2 by a strictly decreasing induction.
Only then is K^{O6} excluded. There is no dependency on U^{O6}, O,
the original parent, or any unproved exact nimber. These A/B/E/M names
are local and do not denote older families with the same letters.

## 2. A short even terminal row has value two

The central parameter in A is d+1, hence even and at least four.
A has two positive coordinates, four adjacent pairs, and drop:
seven raw operations, four distinct children.

| A operation(s) | Complete child | DFA state | Exact value |
|---|---|---:|---:|
| D1 | (1,0,0,0,d+1) | 2 | 0 |
| D5 | (2,0,0,0,d) | 8 | 1, Jold |
| M12,M23,M34,M45 | (2,0,0,d+1) | 2 | 0 |
| drop | (2,0,0,0) | 2 | 0 |

Thus its entire option-value set is exactly `{0,1}`, and

$$\boxed{G(A_d)=2\quad(d\ge3\text{ odd}).}\tag{2}$$

Only the stated even row range d+1>=4 is claimed or needed. In
particular this support is not substituted at d-1=2 later.

## 3. The even terminal-zero support has value one, including c=2

E's variable coordinate is d-1, hence every even c>=2 occurs exactly
once in its stated domain. E has two positive coordinates, five adjacent
pairs, and drop: eight raw operations, four distinct children.

| E operation(s) | Complete child | DFA state | Exact value |
|---|---|---:|---:|
| D1 | (2,0,0,0,d-1,0) | 2 | 0 |
| D5 | (3,0,0,0,d-2,0) | 2 | 0 |
| M12,M23,M34,M45 | (3,0,0,d-1,0) | 2 | 0 |
| M56,drop | (3,0,0,0,d-1) | 2 | 0 |

All four whole-domain identities are recorded in Section 8. At d=3
the D5 child contains the positive coordinate d-2=1, which is
included explicitly in its seed. There is no hidden c>=4 hypothesis.
The option-value set is `{0}`, so

$$\boxed{G(E_d)=1\quad(d\ge3\text{ odd}).}\tag{3}$$

## 4. The short odd B support has value one

B has three positive coordinates, five adjacent pairs, and drop:
nine raw operations, six distinct children.

| B operation(s) | Complete child | DFA state | Complete exclusion of one |
|---|---|---:|---|
| D1 | (2,0,0,0,d,1) | 2 | P, value 0 |
| D5 | (3,0,0,0,d-1,1) | 8 | Its D6 reaches E_d=1 by (3) |
| D6 | (3,0,0,0,d,0) | 2 | P, value 0 |
| M12,M23,M34,M45 | (3,0,0,d,1) | 2 | P, value 0 |
| M56 | (3,0,0,0,d+1) | 2 | P, value 0 |
| drop | (3,0,0,0,d) | 5 | Its D1 reaches (2,0,0,0,d)=1 by Jold |

Both non-P rows have single-step replies to already proved value-one
positions. The central child's reply decrements its final 1, producing
an actual final zero; it does not delete that increment. At d=3 it
reaches E with the included even coordinate 2.

The complete option set contains zero and avoids one. Therefore

$$\boxed{G(B_d)=1\quad(d\ge3\text{ odd}).}\tag{4}$$

No induction on B or unproved base value is used.

## 5. The M family equals two, with its actual d=1 base

For the induction base only, define the same literal tuple at d=1:

$$M_1=(1,2,0,0,0,1,1)\cong(1,1,4,0,1).$$

The canonical words are `ENEENNNNENEN` and `ENENEEEENNEN`.
Reverse and exchange E,N to obtain the second word from the first.
The right-hand position is exactly the accepted S2 F theorem at even
c=4,q=0, so

$$\boxed{G(M_1)=2.}\tag{5}$$

For odd d>=3, M has four positive coordinates, six adjacent pairs,
and drop: eleven raw operations, eight distinct successors.

| M operation(s) | Complete child | DFA state | Complete exclusion of two |
|---|---|---:|---|
| D1 with leading trim | (2,0,0,0,d,1) | 2 | P, value 0 |
| D2 | (1,1,0,0,0,d,1) | 12 | Its D1 reaches (1,0,0,0,d,1)=2 by F3 |
| D6 | (1,2,0,0,0,d-1,1) | 12 | Its D6 reaches M_(d-2)=2 by induction |
| D7 | (1,2,0,0,0,d,0) | 12 | Its D1 reaches (2,0,0,0,d,0)=2 by Kold |
| M12 | B_d=(3,0,0,0,d,1) | 5 | Exactly 1 by (4) |
| M23,M34,M45,M56 | (1,2,0,0,d,1) | 12 | Its D1 reaches (2,0,0,d,1)=2 by Dold |
| M67 | (1,2,0,0,0,d+1) | 12 | Its D1 reaches A_d=2 by (2) |
| drop | (1,2,0,0,0,d) | 14 | P, value 0 |

Induct on n in d=2n+1, n>=0. At a step d>=3, the D6 child has
positive sixth coordinate d-1>=2. Its literal D6 reply is

$$(1,2,0,0,0,d-1,1)\xrightarrow{D6}
(1,2,0,0,0,d-2,1)=M_{d-2}.$$

The rank falls by exactly one, and at d=3 the target is precisely the
proved M1 of (5). The support B, used at the same d, was already
proved without reference to M. Every other imported call has odd
parameter d>=3, while A uses even d+1>=4. There is no circular
assumption or domain extension.

Zero and one occur, and every child avoids two, so complete mex gives

$$\boxed{G(M_d)=2\quad(d\ge1\text{ odd}).}\tag{6}$$

## 6. Complete K6 table and the fatal value-two child

For odd d>=3, K^{O6} has five positive coordinates, seven adjacent
pairs, and drop: thirteen raw operations, ten distinct children.

| K^{O6} operation(s) | Complete child | DFA state | Established information |
|---|---|---:|---|
| D1 | (1,1,0,0,0,d,1) | 12 | Its D1 reaches F3(d)=2, so this child avoids two |
| D2 | (1,0,1,0,0,0,d,1) | 2 | P, value 0 |
| D3 | (1,1,0,0,0,0,d,1) | 2 | P, value 0 |
| D7 | (1,1,1,0,0,0,d-1,1) | 8 | No exact value assigned here |
| D8 | (1,1,1,0,0,0,d,0) | 2 | P, value 0 |
| M12 | (2,1,0,0,0,d,1) | 2 | P, value 0 |
| M23 | M_d=(1,2,0,0,0,d,1) | 9 | Exactly 2 by (6) |
| M34,M45,M56,M67 | (1,1,1,0,0,d,1) | 9 | No exact value assigned here |
| M78 | (1,1,1,0,0,0,d+1) | 2 | P, value 0 |
| drop | (1,1,1,0,0,0,d) | 5 | Its D1 reaches (1,1,0,0,0,d)=2 by Lold, so this child avoids two |

In particular the literal M23 operation merges K's second and third
initial 1s and preserves the three following zeros:

$$K^{O6}_d\xrightarrow{M23}(1,2,0,0,0,d,1)=M_d.$$

By (6), this option has SG 2. Therefore

$$\boxed{G(K^{O6}_d)\ne2\quad(d\ge3\text{ odd}).}\tag{7}$$

No other unresolved row of K needs to be assigned a value to establish
(7). The actual same edge at d=1 also reaches M1=2, so the natural
K1 value-two anchor is unavailable as well; this is not needed in the
main domain d>=3 conclusion.

## 7. Complete local O-D6 ledger and the remaining possible replies

U^{O6} has six positive coordinates, eight adjacent pairs, and drop:
fifteen raw operations, twelve distinct successors. This is its complete
table on the full odd d>=3 domain.

| U^{O6} operation(s) | Complete child | DFA state | Status in this manuscript |
|---|---|---:|---|
| D1 | (1,1,0,0,0,d,1,1) | 12 | Non-P; exact value unassigned |
| D2 | (1,0,1,0,0,0,d,1,1) | 8 | Non-P; exact value unassigned |
| D3 | (1,1,0,0,0,0,d,1,1) | 8 | Non-P; exact value unassigned |
| D7 | (1,1,1,0,0,0,d-1,1,1) | 2 | P, value 0 |
| D8 | (1,1,1,0,0,0,d,0,1) | 8 | Non-P; exact value unassigned |
| D9 | (1,1,1,0,0,0,d,1,0) | 2 | P, value 0 |
| M12 | (2,1,0,0,0,d,1,1) | 8 | Non-P; exact value unassigned |
| M23 | (1,2,0,0,0,d,1,1) | 14 | P, value 0 |
| M34,M45,M56,M67 | (1,1,1,0,0,d,1,1) | 14 | P, value 0 |
| M78 | (1,1,1,0,0,0,d+1,1) | 8 | Non-P; exact value unassigned |
| M89 | (1,1,1,0,0,0,d,2) | 2 | P, value 0 |
| drop | K^{O6}_d=(1,1,1,0,0,0,d,1) | 5 | Avoids two by (7) |

Five rows are P, six remain non-P with unassigned exact values, and
the terminal K row has now been excluded from two. Thus a direct
SG-2 reply from U^{O6}, if one exists, must lie among its local
D1, D2, D3, D8, M12 or M78 children. This does not assert that any
of those children equals two or that a value-two reply is the only
possible route to proving U^{O6} avoids two.

There is an SG-zero option, but no exact SG-one witness for U^{O6}
is established in this manuscript. Its complete positive mex remains
unassigned. In particular, `U^{O6} -> K^{O6} -> M` is a two-move
chain, so the SG-2 value of M cannot be used as an option value of
U^{O6}. The local O-D6 exclusion and every larger parent statement
remain open.

## 8. Whole-domain DFA profiles and exact collision equations

For every variable row below write the canonical word as
`u E^(d+b) v`. The profile gives q=delta(0,u),
r=delta(q,E^(3+b)), delta(r,EE)=r, and s=delta(r,v).
Since arbitrary odd d>=3 is d=3+2k, k>=0, these exact finite
transition identities prove the displayed states for the whole domain.
The single constant word is evaluated literally. No parameter samples
are used; in particular E's d-2=1 endpoint is a displayed seed.

### A profiles

| Operations | u | q | 3+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENNNN` | 7 | 4 | 5 | `N` | 2 |
| D5 | `EENNNN` | 2 | 3 | 4 | `N` | 8 |
| M12,M23,M34,M45 | `EENNN` | 5 | 4 | 5 | `N` | 2 |
| drop | constant `EENNNN` | — | — | — | — | 2 |

### E profiles

| Operations | u | q | 3+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | `EENNNN` | 2 | 2 | 2 | `NN` | 2 |
| D5 | `EEENNNN` | 5 | 1 | 8 | `NN` | 2 |
| M12,M23,M34,M45 | `EEENNN` | 2 | 2 | 2 | `NN` | 2 |
| M56,drop | `EEENNNN` | 5 | 2 | 5 | `N` | 2 |

### B profiles

| Operations | u | q | 3+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | `EENNNN` | 2 | 3 | 4 | `NEN` | 2 |
| D5 | `EEENNNN` | 5 | 2 | 5 | `NEN` | 8 |
| D6 | `EEENNNN` | 5 | 3 | 8 | `NN` | 2 |
| M12,M23,M34,M45 | `EEENNN` | 2 | 3 | 4 | `NEN` | 2 |
| M56 | `EEENNNN` | 5 | 4 | 5 | `N` | 2 |
| drop | `EEENNNN` | 5 | 3 | 8 | `N` | 5 |

### M profiles

| Operations | u | q | 3+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | `EENNNN` | 2 | 3 | 4 | `NEN` | 2 |
| D2 | `ENENNNN` | 13 | 3 | 15 | `NEN` | 12 |
| D6 | `ENEENNNN` | 9 | 2 | 9 | `NEN` | 12 |
| D7 | `ENEENNNN` | 9 | 3 | 11 | `NN` | 12 |
| M12 | `EEENNNN` | 5 | 3 | 8 | `NEN` | 5 |
| M23,M34,M45,M56 | `ENEENNN` | 12 | 3 | 15 | `NEN` | 12 |
| M67 | `ENEENNNN` | 9 | 4 | 9 | `N` | 12 |
| drop | `ENEENNNN` | 9 | 3 | 11 | `N` | 14 |

### K profiles

| Operations | u | q | 3+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENENNNN` | 13 | 3 | 15 | `NEN` | 12 |
| D2 | `ENNENNNN` | 2 | 3 | 4 | `NEN` | 2 |
| D3 | `ENENNNNN` | 10 | 3 | 4 | `NEN` | 2 |
| D7 | `ENENENNNN` | 7 | 2 | 5 | `NEN` | 8 |
| D8 | `ENENENNNN` | 7 | 3 | 8 | `NN` | 2 |
| M12 | `EENENNNN` | 2 | 3 | 4 | `NEN` | 2 |
| M23 | `ENEENNNN` | 9 | 3 | 11 | `NEN` | 9 |
| M34,M45,M56,M67 | `ENENENNN` | 3 | 3 | 11 | `NEN` | 9 |
| M78 | `ENENENNNN` | 7 | 4 | 5 | `N` | 2 |
| drop | `ENENENNNN` | 7 | 3 | 8 | `N` | 5 |

### U profiles

| Operations | u | q | 3+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENENNNN` | 13 | 3 | 15 | `NENEN` | 12 |
| D2 | `ENNENNNN` | 2 | 3 | 4 | `NENEN` | 8 |
| D3 | `ENENNNNN` | 10 | 3 | 4 | `NENEN` | 8 |
| D7 | `ENENENNNN` | 7 | 2 | 5 | `NENEN` | 2 |
| D8 | `ENENENNNN` | 7 | 3 | 8 | `NNEN` | 8 |
| D9 | `ENENENNNN` | 7 | 3 | 8 | `NENN` | 2 |
| M12 | `EENENNNN` | 2 | 3 | 4 | `NENEN` | 8 |
| M23 | `ENEENNNN` | 9 | 3 | 11 | `NENEN` | 14 |
| M34,M45,M56,M67 | `ENENENNN` | 3 | 3 | 11 | `NENEN` | 14 |
| M78 | `ENENENNNN` | 7 | 4 | 5 | `NEN` | 8 |
| M89 | `ENENENNNN` | 7 | 3 | 8 | `NEEN` | 2 |
| drop | `ENENENNNN` | 7 | 3 | 8 | `NEN` | 5 |

For distinctness, compare every pair of displayed successor rows in
each table. A collision requires equal lengths and simultaneous equality
of every coordinate, all affine functions of d. Exact solution of those
equations has empty intersection with odd d>=3 for all different rows.
The repeated raw operations are exactly the merge/drop groups shown.
The six tables have respectively 6,6,15,28,45,66 pair comparisons:
166 in total. No extra boundary collision at d=3 is omitted.

## 9. Scope and author evidence

The new positive conclusions are A=2, E=1, B=1 and M=2 on their
stated domains. Equation (7) is an exact negative conclusion for the
proposed K6 helper. No row is removed from O's eight currently remaining
noncentral exclusions. Original D4, the original parent, general Q and
the staircase conjecture remain open.

The author checker verifies six complete manually specified one-layer
tables against a separate legal-move generator: 63 raw operations,
44 distinct successor rows, and 166 exact affine pair comparisons.
It checks 43 variable DFA seed/EE/suffix identities and one fixed word,
ten literal replies, and the actual M1 conjugation. Source bytes are
checked against the stated accepted commit. The observed tuple/state
records are retained alongside the code.

These checks do not evaluate any SG value, expand a game tree, run a
parameter sweep, execute an old mathematical checker/certificate, or
invoke CI. The positive proof is the stated source contracts, actual
base, legal replies, strictly decreasing M induction and complete mex
arguments. This author evidence is not an independent review verdict
and not a Lean formalization.

### Fixed accepted source hashes

| Path | SHA-256 |
|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |
| `research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md` | `b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1` |
| `research/CRIM4_Q_D4_U1_OBSTRUCTION.md` | `144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0` |
| `research/CRIM4_Q_SECOND_ZERO_LAST_REPLY.md` | `ddf2afbdeaa7e46d7b9857f3cd4090049257addda81679b63dd938c957a3b2bd` |
