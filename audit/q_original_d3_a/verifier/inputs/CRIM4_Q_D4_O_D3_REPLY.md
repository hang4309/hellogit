# Q: a value-two terminal reply closes the local O-D3 exclusion

**Status:** author reconstruction, pending independent review and verification.
This manuscript reconstructs a result described in the preceding conversation;
it does not claim to recover the former manuscript byte-for-byte or inherit
its reported review verdict. The fixed repository input is
`6495f318a05ab106f31f42c5a8a606964a938a08`.

For every odd integer d>=3, put

$$O_d=(1,1,1,0,0,1,d,1,1),\qquad
U^{O3}_d=(1,1,0,0,0,1,d,1,1),\qquad
K^{O3}_d=(1,1,0,0,0,1,d,1).$$

We prove

$$\boxed{G(K^{O3}_d)=2,\qquad G(U^{O3}_d)\ne2
\quad(d\ge3\text{ odd}).}\tag{1}$$

The actual edges are `O_d --D3--> U^{O3}_d --drop--> K^{O3}_d`.
Only the second edge is the value-two reply. In particular this does
not provide an O option of value two and does not prove O=2.

The superscript O3 denotes the **local D3 move in O**, not the still-open
D3 row of the original parent `X_d(6,2)`. The original D4 obligation
`G(1,1,1,0,1,1,d,1,1)!=2` remains open.

## 1. Rules, fixed inputs, and dependency order

All indices are local to their displayed tuple. The rules are exactly
positive-coordinate decrement with only leading-zero trimming, adjacent
merge, and final-coordinate deletion. Internal and final zeros remain.

The only imported positive values are the following already-proved statements.

| Contract | Exact source, statement, and domain |
|---|---|
| Rectangle | `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md`, Section 2.1: G(c,0)=2 for positive odd c. Used at c=5. |
| Prefix rectangle | The same file, Section 2.3, (2.3): G(1,1,c,0)=2 for odd c>=3. Used only at c=5. |
| F4 | `CRIM4_Q_D4_U1_OBSTRUCTION.md`, (5): G(1,0,0,0,0,c,1)=1 for every positive odd c. Used at c=d>=3. |
| R4 | The same file, (3): G(1,0,0,0,0,c,0)=3 for every positive odd c. Used at c=d>=3. |
| E | `CRIM4_Q_D4_U2_OBSTRUCTION.md`, Section 2, (3): G(1,0,0,0,1,c)=2 for positive odd c. Used at c=d>=3. |
| L | `CRIM4_Q_D4_CGAP_OBSTRUCTION.md`, Section 3, (6): G(1,1,0,0,0,c)=2 for every positive odd c. Used at c=d and c=d+2. |
| N | The same file, Section 5, (8): G(1,1,0,0,0,c,0)=1 for odd c>=3. Used at c=d. |
| Cgap | The same file, (1): G(1,1,0,0,1,c,1)=1 for odd c>=3. Used at c=d. |
| Optional K endpoint | `CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md`, (1): G(1,1,1,c,1)=2 for positive even c. Used only at c=4 to identify the actual K1. |

Conjugation preserves legal moves and G by exchanging row and column
deletions. It reverses the boundary word and exchanges E,N. The three
fixed conjugations used below are explicitly displayed; they are not SG
lookups or deductions from P/N status.

For zero statements use the accepted public 17-state P/N automaton as
transcribed in `crim4_family_automaton_check.py`, initial state 0, columns
E,N, accepting states `{0,1,2,4,10,14,16}`. Its literal transition data
are parsed without executing the old program. A rejecting state is used
only as a nonzero label, never to assign a positive nimber.

The proof establishes two shorter supports before K:

$$B^{O3}_d=(2,0,0,0,0,d,1),\qquad
R^{O3}_d=(1,1,0,0,0,0,d,0).$$

The fixed rectangle supplies B's exclusion; B uses a strictly decreasing
induction from its actual d=1 base. R uses only old positive theorems and
a one-edge response. K then uses B, R, and old values. None of these
arguments imports a value of O, U^{O3}, the original D4, or the original
parent. The letters B and R in the author checker mean only these
superscripted tuples, not older similarly named families.

## 2. Fixed rectangle and the actual B1 base

The rectangle

$$(2,0,0,0,0)\cong(5,0)$$

has value two by the Rectangle contract. Its boundary words are
`EENNNNN` and `EEEEENN`, respectively. Consequently every position
`(2,0,0,0,0,d)` has a literal drop reply of value two and avoids two,
for every positive d.

The actual base of the B support is

$$B^{O3}_1=(2,0,0,0,0,1,1)\cong(1,1,5,0),\qquad
G(B^{O3}_1)=2.\tag{2}$$

The two words are `EENNNNNENEN` and `ENENEEEEENN`. The target is
inside the accepted Prefix rectangle theorem at c=5. No theorem with
an odd-parameter lower bound of three is silently applied at d=1.

## 3. The B support has value two by decreasing induction

For odd d>=3, B has three positive coordinates, six adjacent pairs,
and a final coordinate: ten raw operations and six distinct successors.

| Operation(s) in B | Complete successor | DFA state | Complete exclusion of two |
|---|---|---:|---|
| D1 | (1,0,0,0,0,d,1) | 9 | Exactly 1 by F4 |
| D6 | (2,0,0,0,0,d-1,1) | 8 | Its D6 reaches B^{O3}_{d-2}=2 by induction |
| D7 | (2,0,0,0,0,d,0) | 2 | P, value 0 |
| M12,M23,M34,M45,M56 | (2,0,0,0,d,1) | 2 | P, value 0 |
| M67 | (2,0,0,0,0,d+1) | 2 | P, value 0 |
| drop | (2,0,0,0,0,d) | 5 | Drop reaches (2,0,0,0,0)=2 by Section 2 |

Induct on n in d=2n+1, n>=0, with the actual base (2). At a step
d>=3 the central child's sixth entry is d-1>=2. Its one legal D6
reply produces the same B tuple at d-2>=1, reducing n by exactly one.
In particular at d=3 the reply is literally

$$(2,0,0,0,0,2,1)\xrightarrow{D6}(2,0,0,0,0,1,1)=B^{O3}_1.$$

The table supplies zero and one and excludes two in every row.
Therefore its mex proves

$$\boxed{G(B^{O3}_d)=2\quad(d\ge1\text{ odd}).}\tag{3}$$

The zero facts are established uniformly in Section 6. No positive
value of the central even child is needed, only its literal value-two
reply. The induction does not call K or O.

## 4. The R support has value two directly

For odd d>=3 the R support has three positive coordinates, seven
adjacent pairs, and drop: eleven raw operations, six distinct successors.

| Operation(s) in R | Complete successor | DFA state | Complete exclusion of two |
|---|---|---:|---|
| D1 | (1,0,0,0,0,d,0) | 12 | Exactly 3 by R4 |
| D2 | (1,0,0,0,0,0,d,0) | 2 | P, value 0 |
| D7 | (1,1,0,0,0,0,d-1,0) | 2 | P, value 0 |
| M12 | (2,0,0,0,0,d,0) | 2 | P, value 0 |
| M23,M34,M45,M56,M67 | (1,1,0,0,0,d,0) | 9 | Exactly 1 by N |
| M78,drop | (1,1,0,0,0,0,d) | 8 | Its M23 reaches (1,1,0,0,0,d)=2 by L |

The last response merges the second 1 with the following zero, removing
exactly one zero. This is a single legal move, not an assumed value of
the source. The complete table supplies zero and one and avoids two,
so

$$\boxed{G(R^{O3}_d)=2\quad(d\ge3\text{ odd}).}\tag{4}$$

No d=1 assertion for R is used. The d=3 central child has d-1=2
and is P by its own uniform DFA profile; no c>=4 positive theorem
is invoked at c=2.

## 5. Complete K proof and the local O-D3 reply

For odd d>=3, K has five positive coordinates, seven adjacent pairs,
and drop: thirteen raw operations, ten distinct successors.

| Operation(s) in K | Complete successor | DFA state | Complete exclusion of two |
|---|---|---:|---|
| D1, leading trim | (1,0,0,0,1,d,1) | 5 | Drop reaches E(d)=(1,0,0,0,1,d)=2 |
| D2 | (1,0,0,0,0,1,d,1) | 2 | P, value 0 |
| D6 | (1,1,0,0,0,0,d,1) | 2 | P, value 0 |
| D7 | (1,1,0,0,0,1,d-1,1) | 14 | P, value 0 |
| D8 | (1,1,0,0,0,1,d,0) | 9 | Its D6 reaches R^{O3}_d=2 by (4) |
| M12 | (2,0,0,0,1,d,1) | 8 | Its D5 reaches B^{O3}_d=2 by (3) |
| M23,M34,M45,M56 | (1,1,0,0,1,d,1) | 9 | Exactly 1 by Cgap |
| M67 | (1,1,0,0,0,d+1,1) | 14 | P, value 0 |
| M78 | (1,1,0,0,0,1,d+1) | 9 | Its M67 reaches (1,1,0,0,0,d+2)=2 by L |
| drop | (1,1,0,0,0,1,d) | 12 | Its D1 and leading trim reaches E(d)=2 |

All five nontrivial replies are one legal step. In particular, D8's
reply decrements the sixth-coordinate isolated 1, retaining the final
zero; M12's reply decrements its fifth-coordinate isolated 1, retaining
the final 1. They reach different support families, as their tuples
show. The M78 reply merges 1+(d+1) to d+2, which is positive odd and
inside the L theorem. The first-coordinate reply in the final row
trims only its newly leading zero; the original three internal zeros
remain behind the new first 1.

There are zero options and a one-valued Cgap option, and every option
avoids two. The complete mex is therefore two, proving the first
part of (1). No induction on K is needed.

For completeness, the same literal family has the actual endpoint

$$K^{O3}_1=(1,1,0,0,0,1,1,1)\cong(1,1,1,4,1),\qquad
G(K^{O3}_1)=2.\tag{5}$$

The conjugate words are `ENENNNNENENEN` and `ENENENEEEENEN`.
This uses the Three-left interface at the included even parameter 4.
It is a separately checked fixed endpoint, not a premise for the
odd-d>=3 K proof and not a value borrowed from the unrelated shorter
K family in the O conditional manuscript.

Finally,

$$O_d\xrightarrow{D3}(1,1,0,0,0,1,d,1,1)
\xrightarrow{drop}K^{O3}_d.$$

The first move changes the third initial 1 to zero. The second removes
only the final increment of U^{O3}. By (1)'s established K equality,
the latter move is an SG-2 reply from U^{O3}, hence
`G(U^{O3}_d)!=2` for every odd d>=3.

## 6. Uniform DFA identities and exact successor collisions

For every variable row below the canonical word has the form
`u E^(d+b) v`. The columns record

$$q=\delta(0,u),\qquad r=\delta(q,E^{3+b}),\qquad
\delta(r,EE)=r,\qquad s=\delta(r,v).$$

Writing arbitrary odd d>=3 as d=3+2k, k>=0, the exact EE fixed
point proves the displayed state on the entire domain. These are finite
transition identities with a symbolic proof of all parameters, not
sampled parameter checks. The least d-1 exponent is 2.

### B profiles

| Operations | u | q | 3+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENNNNN` | 3 | 3 | 11 | `NEN` | 9 |
| D6 | `EENNNNN` | 5 | 2 | 5 | `NEN` | 8 |
| D7 | `EENNNNN` | 5 | 3 | 8 | `NN` | 2 |
| M12,M23,M34,M45,M56 | `EENNNN` | 2 | 3 | 4 | `NEN` | 2 |
| M67 | `EENNNNN` | 5 | 4 | 5 | `N` | 2 |
| drop | `EENNNNN` | 5 | 3 | 8 | `N` | 5 |

### R profiles

| Operations | u | q | 3+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENNNNN` | 3 | 3 | 11 | `NN` | 12 |
| D2 | `ENNNNNN` | 7 | 3 | 8 | `NN` | 2 |
| D7 | `ENENNNNN` | 10 | 2 | 2 | `NN` | 2 |
| M12 | `EENNNNN` | 5 | 3 | 8 | `NN` | 2 |
| M23,M34,M45,M56,M67 | `ENENNNN` | 13 | 3 | 15 | `NN` | 9 |
| M78,drop | `ENENNNNN` | 10 | 3 | 4 | `N` | 8 |

### K profiles

| Operations | u | q | 3+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENNNNEN` | 5 | 3 | 8 | `NEN` | 5 |
| D2 | `ENNNNNEN` | 10 | 3 | 4 | `NEN` | 2 |
| D6 | `ENENNNNN` | 10 | 3 | 4 | `NEN` | 2 |
| D7 | `ENENNNNEN` | 12 | 2 | 12 | `NEN` | 14 |
| D8 | `ENENNNNEN` | 12 | 3 | 15 | `NN` | 9 |
| M12 | `EENNNNEN` | 8 | 3 | 5 | `NEN` | 8 |
| M23,M34,M45,M56 | `ENENNNEN` | 3 | 3 | 11 | `NEN` | 9 |
| M67 | `ENENNNN` | 13 | 4 | 12 | `NEN` | 14 |
| M78 | `ENENNNNEN` | 12 | 4 | 12 | `N` | 9 |
| drop | `ENENNNNEN` | 12 | 3 | 15 | `N` | 12 |

For complete affine distinctness, compare every pair of named successor
rows. Equal tuple lengths are necessary; when they hold, every coordinate
equality is an affine equation in d. Solving those equations simultaneously
and intersecting with odd d>=3 gives exactly the grouped duplicates shown
in the three proof tables and no additional collision, including d=3.
There are 15 such pair comparisons for B, 15 for R, and 45 for K.

## 7. Exact progress and the unchanged frontier

The O conditional manuscript at the fixed input lists nine unresolved
noncentral exclusions: D2, D3, D6, D8, M12, M23, M67, M78, M89.
Equation (1) settles exactly the **local D3** member, leaving

**D2, D6, D8, M12, M23, M67, M78, M89.**

Consequently its global conditional equivalence can be sharpened to:
O_d has value two for every odd d>=3 if and only if those eight
noncentral children avoid two for every odd d>=3. The proof is the
same decreasing induction from the independently proved actual O1=2,
using the central reply O_(d-2). This is an equivalence, not a proof of
either side. At a single d there are nine pointwise exclusions left,
including the central one; at d=3 the actual O1 base removes the central
condition and leaves the eight noncentral rows.

No value for O at d>=3 has been established here. The original D4
and all other original-parent residual obligations stay open. The
original parent remains at thirteen of eighteen exclusions for odd
d>=5, and twelve of eighteen at d=3, with its extra D7 endpoint.

## 8. Author evidence boundary

The new `author_check.py` reads pinned source bytes and parses only the
literal DFA table. It independently generates one layer of moves from
each displayed parent, checks the complete manually specified tables,
solves all 75 affine collision comparisons exactly, checks all 22 DFA
seed/fixed-point/suffix profiles, and checks ten literal replies and
three fixed conjugations. The recorded observations expose the actual
tuples and states. There is no SG evaluator, recursive game expansion,
parameter sweep, old mathematical checker execution, or CI invocation.

This is the author's structural evidence, not an independent acceptance
verdict and not a Lean formalization. The complete positive-value
argument consists of the old contracts, fixed bases, legal replies,
strict B induction and complete mex tables written above. Separate
review and fresh verification are required before claiming independent
acceptance.

### Fixed accepted source hashes

| Path | SHA-256 |
|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |
| `research/CRIM4_Q_D4_U1_OBSTRUCTION.md` | `144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0` |
| `research/CRIM4_Q_D4_U2_OBSTRUCTION.md` | `20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975` |
| `research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md` | `b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1` |
| `research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md` | `39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126` |
| `research/CRIM4_Q_D4_O_TWO_REDUCTION.md` | `3f3768d2f7392e527ef5ba705f405fc30ba43aa238d9e5716b8742433072715d` |
