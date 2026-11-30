# Q module: the R-prefix odd-spike strip beyond four right ones

**Status:** proved on the stated domains; independently reviewed.
**Fixed repository input:** `51e8d15167099ac50de40762d6ab717c0592960a`.
**Audit:** [independent review and fresh verification](../audit/CRIM4_Q_GENERAL_STRIP_REVIEW.md).
**New external dependency:** the separately authored L lemma in Section 1.2;
its exact frozen author bytes are bound there.

Put `R=(3,1)`, `S=(1,1)`, and `D=(2,0)`. Meld means literal
concatenation of canonical increment sequences, equivalently their
boundary words. The legal moves are positive-coordinate decrement,
adjacent merge, and final-increment deletion, with leading zeros trimmed.

The claim proved from the exact inputs below is

$$
\boxed{G(R\diamond(d,1^n))=2
\qquad(d\ge5\text{ odd},\ n\ge6\text{ even}).}
\tag{R.X}
$$

Together with the fixed n=4 theorem, this gives the R strip for all even
n>=4. In particular it provides the two left-merge replies needed at
`X_d(4,6)`. No new A-prefix theorem is asserted in this note.

The necessary intermediate results are

$$
G(R\diamond B_c(q))=1,\qquad
G(R\diamond M_c(q))=2,\qquad
G(R\diamond E_c(p))=2
\tag{R.BME}
$$

for even c>=4 and p,q>=0, and

$$
G(R\diamond J_d(p,s))=2
\qquad(d\ge5\text{ odd},\ p,s\ge0),
\tag{R.J}
$$

where

$$
B_c(q)=(c,1^q,0,2),\quad M_c(q)=(c,1^q,0,3),\quad
E_c(p)=(c,1^p,2,1),
$$
$$
J_d(p,s)=(d,1^p,2,1^s,0,1).
$$

The p=0 E, (p,s)=(0,0) J, and n=4 X statements are fixed inputs,
not reproved here. The old D/C short-row and rectangle replies do not
apply to R; Section 4 supplies the missing M boundary using L and K.

## 1. Exact inputs and their dependency boundary

### 1.1 Fixed repository theorems

Abbreviations refer to the SHA-256 manifest in Section 10.

| Input | Exact domain | Source |
|---|---|---|
| `G(B_c(q))=1`, `G(M_c(q))=2`, `G(E_c(p))=2` | c>=4 even, p,q>=0 | Old 6.1--6.2 |
| The same B/M/E values after S | c>=4 even, p,q>=0 | S2 4 |
| The same B/M/E values after D | c>=4 even, p,q>=0 | DC 2.2--2.3, 4 |
| Bare, S- and D-prefixed J have SG 2 | d>=5 odd, p,s>=0 | Old 6.4; S2 5.2; DC 5 |
| Bare, S- and D-prefixed `(d,1^n)` have SG 2 | d>=5 odd, n>=4 even | Old 8; S2 7; DC 7 |
| `G(R meld F_{c,1}(q))=2` | c>=4 even, q>=0 | Four I.5 |
| `G(R meld F_{d,2}(q))=2` | d>=5 odd, q>=0 | Four I.5 |
| `G(R meld Z_d(p,q))=2` | d>=5 odd, p,q>=0 | TwoGap (1) |
| `G(U_c)=2`, `U_c=(3,0,c,1)` | c>=2 even | Four I.4.1 |
| `G(K_c)=2`, `K_c=(3,0,c,3)` | c>=2 even | HK (1) |
| `G(R meld E_c(0))=2` | c>=4 even | R4 6 |
| `G(R meld J_d(0,0))=2` | d>=5 odd | R4 5 |
| `G(R meld(d,1^4))=2` | d>=5 odd | R4 4 |
| `G(R meld(d,1^t,0))=1` | d>=3 odd, t>=1 odd | Old Theorem 3; R is OAE |

Here `F_{a,k}(q)=(a,1^q,0^k,1)` and
`Z_d(p,q)=(d,1^p,0,1^q,0,1)`.
The fixed P facts are Old Lemma 1 (EE/NN ends and even word length),
Old Corollary 1.1 (EEE/NNN ends and odd word length give SG 1),
Old Lemma 3.1 (OAE prefixes preserve the P status of EE-initial
suffixes), and the adopted odd-spike P theorem
`G(d,1^t)=0` for odd d>=3 and odd t>=1.

### 1.2 One separately authored new input

The new short lemma required here is precisely

$$
G(L_d)=2,\qquad L_d=(3,0,d,0,3),\qquad d\ge3\text{ odd}.
\tag{L}
$$

This is not a fixed-checkpoint input. The separately authored
[L proof](CRIM4_Q_R_ZERO_THREE_REPLACEMENT.md) uses fixed old inputs,
including bare M from Old Lemma 6.1; it does not use the new R
B/M/E/J/X chain in this note. The only use of (L) here is at
d=c-1>=3 in the q=0 M base.

**External proof binding:** [byte-frozen reviewed L draft](../audit/crim4_q_general_strip/frozen/l_author.md),
with current proof at [the L note](CRIM4_Q_R_ZERO_THREE_REPLACEMENT.md),
SHA-256 `66ca70e33b3f8827f0c1a1bd68ac12c246e71de670360a294f78ce3744b2b36b`.
The source hash was read and matched before this binding was made.
The linked audit separately records the independent verdict on this dependency.

## 2. The complete four-type R prefix reply table

For a suffix `W=(a,rest)`, all operations in R, including its right
interface, have the following one-move replies from the resulting child:

| First prefix operation | Child | One legal reply |
|---|---|---|
| Decrement the first 3 | `(2,1,a,rest)` | Decrement its first 2: `S meld W` |
| Decrement R's 1 | `(3,0,a,rest)` | Decrement its first 3: `D meld W` |
| Merge 3 and R's 1 | `(4,a,rest)` | Merge 4 with a: `(a+4,rest)` |
| Merge R's 1 with a | `(3,a+1,rest)` | Merge 3 with a+1: `(a+4,rest)` |

This is Four I.1's fixed structural closure, written in increments.
It applies to every B/M/E/J/X family used below. The lower-prefix
values have the full required variable-run domains. The bare shift
is c+4>=8 even or d+4>=9 odd; it preserves every input domain.
Thus every R-prefix child avoids the target value, whether it is 1
for B or 2 for M/E/J/X. None of these four operations is counted
again among the suffix operations below.

## 3. Even-spike exclusions with the correct b=1 reply

For every even c>=4 and every b>=1,

$$
G(R\diamond(c,1^b))\ne2.
\tag{3.1}
$$

At b=1, decrement R's increment 1 to reach
`U_c=(3,0,c,1)=2`. This is one legal move and uses c>=4 inside
the fixed U domain c>=2. At b>=2, decrement the penultimate tail
1 to reach `R meld F_{c,1}(b-2)=2`; b-2>=0.

The b=1 proof does not delete the last 1 to an R-prefixed even row.
Those rows have SG 1 by Four I.3 and cannot supply the needed reply.

## 4. The B and M families

### 4.1 B has SG 1

Fix c>=4 even and q>=0. All four prefix-child types avoid 1 by
Section 2, using the fixed bare/S/D B values.

Decrementing the final 2 in `R meld B_c(q)` gives the old
`R meld F_{c,1}(q)=2`. Old Lemma 6.1's complete symbolic B
classification proves that every other bare suffix child is P.
Every such child begins with EE: its first increment is at least
c-1>=3, including c=4. They remain P after R by Old Lemma 3.1.
Deleting the final 2 is one such zero option. Therefore the complete
option set contains 0 and omits 1, and

$$
G(R\diamond B_c(q))=1.
\tag{4.1}
$$

### 4.2 The actual M base q=0

All four prefix-child types of `R meld M_c(0)` avoid 2 by
Section 2 and the fixed bare/S/D M theorems.
The complete suffix-child list is:

| Suffix child, retaining R | Value or one legal reply |
|---|---|
| `(c-1,0,3)` | Decrement R's 1 to `L_{c-1}=(3,0,c-1,0,3)=2` by (L) |
| `(c,0,2)` | SG 1 by (4.1) at q=0 |
| `(c,3)`, from either zero-adjacent merge | Decrement R's 1 to `K_c=(3,0,c,3)=2` by HK |
| `(c,0)`, by final deletion | P by Old Lemma 1 and OAE P preservation |

There is no zero-coordinate decrement. The central L parameter is
odd c-1>=3 and the K parameter is even c>=4. Thus c=4 is fully
covered. The children include 0 and 1 and exclude 2, proving
`G(R meld M_c(0))=2` without either false R row/rectangle input.

### 4.3 M for arbitrary q

Induct on q>=1, with the q=0 result above as base. Prefix children
again avoid 2 by Section 2. The final deletion gives the P suffix
`(c,1^q,0)`, and hence a P complete position; the final-3 decrement
gives `R meld B_c(q)=1` by (4.1).

Every remaining suffix operation has one reply to
`R meld M_c(q-1)`:

| First suffix move | Single legal reply |
|---|---|
| Decrement c | Merge c-1 with the first following 1 |
| Decrement one of the q run 1s | Merge its new zero with its successor; if last in the run, merge it with the old zero |
| Merge c with the first run 1 | Decrement the new c+1 back to c |
| Merge two run 1s | Decrement their new 2 to 1 |
| Merge away the old zero at either edge | In `(c,1^q,3)`, decrement the last run 1 |

At q=1 the first and last run 1 are the same existing coordinate;
the internal-pair merge class is empty. Every displayed reply still
gives `M_c(0)`. For q>1 all variable-index instances have the same
target with one fewer run 1. Together with final decrement/deletion
these exhaust all suffix decrements and merges. Hence

$$
G(R\diamond M_c(q))=2
\qquad(c\ge4\text{ even},\ q\ge0).
\tag{4.2}
$$

Consequently, for every p>=0,

$$
G(R\diamond(c,1^p,3))\ne2.
\tag{4.3}
$$

For p=0 decrement R's 1 to reach `K_c=2`. For p>=1 decrement
the last preceding run 1 to reach `R meld M_c(p-1)=2`.
In particular p=1 uses the newly supplied, genuine M base.

## 5. The NN terminal-zero one witness

For c>=4 even and p>=0,

$$
G(R\diamond(c,1^p,2,0))=1.
\tag{5.1}
$$

First `(c,1^p,2)` is P. In the fixed four-state table of Old
Lemma 1, `E^c N` sends the initial state to 5 for every positive
even c; `EN` fixes 5; and `EEN` sends 5 to accepting state 2.
The even c identity is a seed plus the EE loop, and the p identity
is a fixed point, so both hold at arbitrary lengths. The suffix
starts EE; therefore `R meld(c,1^p,2)` is P as well.

The full word `R meld(c,1^p,2,0)` has length c+2p+11, which is odd,
begins EEE, and ends NN. Deleting any letter other than either of
the final two N's leaves initial EE and terminal NN at even length,
with no canonical trimming, hence gives a P position by Old Lemma 1.
Deleting either of those two exceptional N's gives the same
`R meld(c,1^p,2)`, already P. Thus all children are P and the mex
is 1. This proof concerns NN ends and does not invoke an NNN-only
positive-value lemma on an NN word.

## 6. Extend the fixed E base to arbitrary p

The exact p=0 input is R4 Section 6:
`G(R meld E_c(0))=2` for every even c>=4. Induct on p>=1.
Prefix children avoid 2 by Section 2, using the full fixed bare/S/D
E families. Final deletion gives `R meld(c,1^p,2)=0` by Section 5;
final decrement gives the value-one position in (5.1).

The following suffix moves have one reply to `R meld E_c(p-1)`:

| First suffix move | Single legal reply |
|---|---|
| Decrement c | Merge c-1 with its first following 1 |
| Decrement one of the p run 1s | Merge the new zero with its successor, including the distinguished 2 at the run's end |
| Merge c with its first following 1 | Decrement c+1 back to c |
| Merge two run 1s | Decrement their new 2 to 1 |
| Merge the last run 1 with the distinguished 2 | Decrement the new 3 to 2 |

The other two nonterminal suffix types are fully excluded:

| First suffix move | Result and exclusion |
|---|---|
| Decrement the distinguished 2 | `R meld(c,1^{p+2})`, not 2 by (3.1) |
| Merge the distinguished 2 with the final 1 | `R meld(c,1^p,3)`, not 2 by (4.3) |

At p=1, every reply in the first table that exists reaches the
fixed `E_c(0)`. The run-internal merge row is absent; the last-run-1
row remains legal. There are no other suffix operations. The complete
mex is 2, giving

$$
G(R\diamond E_c(p))=2
\qquad(c\ge4\text{ even},\ p\ge0).
\tag{6.1}
$$

## 7. Extend the fixed J base to arbitrary p,s

Use induction on l=p+s, simultaneously for all odd d>=5.
The l=0 value is the fixed R4 Section 5 theorem
`G(R meld J_d(0,0))=2`.

For l>=1, all four prefix-child types avoid 2 by Section 2 and
the full bare/S/D J values. Final deletion leaves a full word
of length d+2p+2s+11, which is even, begins EEE and ends NN;
it is P by Old Lemma 1. Final decrement leaves a full word of
length d+2p+2s+12, which is odd, begins EEE and ends NNN;
it has SG 1 by Old Corollary 1.1.

All other suffix moves have the following single replies, retaining R:

| First suffix move | Reply and target |
|---|---|
| Decrement d, p>0 | Merge d-1 with the first following 1: `J_d(p-1,s)` |
| Decrement d, p=0 | Merge d-1 with the distinguished 2: `F_{d+1,1}(s)` |
| Decrement the distinguished 2 | In `(d,1^{p+s+1},0,1)`, decrement the last preceding 1: `F_{d,2}(p+s)` |
| Decrement a 1 in the p-run | Merge its new zero with its successor, including the distinguished 2: `J_d(p-1,s)` |
| Decrement a 1 in the s-run | Merge its new zero with its successor, including the old zero: `J_d(p,s-1)` |
| Merge two 1s in either run | Decrement the new 2 to 1: J with that run length reduced by one |
| Merge the last p-run 1 with the distinguished 2, p>0 | Decrement the new 3 to 2: `J_d(p-1,s)` |
| Merge the distinguished 2 with the first s-run 1, s>0 | Decrement the new 3 to 2: `J_d(p,s-1)` |
| Merge d with its first following 1, p>0 | Decrement the new d+1 to d: `J_d(p-1,s)` |
| Merge d with the distinguished 2, p=0 | Decrement the new d+2: `F_{d+1,1}(s)` |
| Merge away the old zero at either edge, s>0 | In `(d,1^p,2,1^{s+1})`, decrement the penultimate tail 1: `J_d(p,s-1)` |
| Merge away the old zero at either edge, s=0 | In `(d,1^p,2,1)`, decrement d: `E_{d-1}(p)` |

The two fixed F domains are satisfied: d+1>=6 is even, and d>=5
is odd, with nonnegative run lengths. The E target has even
d-1>=4 and p>=0, covered by (6.1). All J targets reduce l by
exactly one. A decrement row for a variable run occurs only if
that run is nonempty; a pair merge within one run occurs only
if its length is at least two. At s=1 the penultimate tail 1
exists and its decrement reaches `J_d(p,0)`. At p=0 the central
interface rows use F; at s=0 the zero-removal rows use E. These
include every boundary when l=1. The zero itself cannot be
decremented. Thus all suffix decrements, adjacent merges and the
final deletion have been covered, and the complete mex is 2.
This proves (R.J).

## 8. The complete even-n strip, starting from the fixed n=4 theorem

Induct on even n>=6, simultaneously for every odd d>=5, with the
fixed n=4 theorem in R4 as the starting input.

Final deletion gives `R meld(d,1^{n-1})=0`: the bare suffix is P
by the odd-spike theorem and begins EE. Final decrement gives
`R meld(d,1^{n-1},0)=1` by Old Theorem 3, since n-1 is positive
odd and R is OAE. All four prefix-child types avoid 2 by Section 2,
using the fixed bare/S/D strips for this same n and odd central
parameters d or d+4, never a new R value at the same n.

The complete remaining suffix classification is:

| Suffix child, with R retained | Value or one legal reply/exclusion |
|---|---|
| `(d-1,1^n)` | Not 2 by (3.1), even d-1>=4 and b=n>=6 |
| `(d+1,1^{n-1})` | Not 2 by (3.1), even d+1>=6 and b=n-1>=5 |
| `(d,1^{n-1},0)` | Exact SG 1, as above |
| `(d,1^p,0,1)`, p=n-2 | Decrement d: `R meld F_{d-1,1}(p)=2` |
| `(d,1^p,0,1^r)`, r>=2, p+r=n-1 | Decrement the penultimate tail 1: `R meld Z_d(p,r-2)=2` |
| `(d,1^p,2,1)`, p=n-3 | Decrement d: `R meld E_{d-1}(p)=2` by (6.1) |
| `(d,1^p,2,1^r)`, r>=2, p+r=n-2 | Decrement the penultimate tail 1: `R meld J_d(p,r-2)=2` by (R.J) |
| `(d,1^{n-2},2)` | Delete the final 2: `R meld(d,1^{n-2})=2` by the earlier n stage |
| `(d,1^{n-1})`, final deletion | Exact SG 0, as above |

The zero-child rows partition every tail-1 decrement by the
number r of remaining tail ones; r=0 is the value-one row.
The two-spike rows partition every tail merge by r=0, r=1, or
r>=2. The central decrement and central/first-tail interface
merge are separate first rows. With the four R prefix operations,
this exhausts every positive decrement, adjacent merge and final
deletion. All reply parameters are in their displayed domains.

At n=6 the only R X reply is at n-2=4, already fixed; for later
n it is an earlier induction stage. The E and J theorems were
completed for all run lengths before this induction began.
Thus the complete option set contains 0 and 1 and omits 2. Its
mex is 2, proving (R.X) for every even n>=6.

The resulting legal left-merge replies, for these n and also fixed n=4,
are

$$
(2,1,1,d,1^n)\longrightarrow(3,1,d,1^n),
\qquad
(1,2,1,d,1^n)\longrightarrow(3,1,d,1^n).
$$

They respectively merge the leading 2,1 and leading 1,2.
Both targets have SG 2, so both displayed children of `X_d(4,n)`
avoid 2. This consequence alone does not assert a complete mex
for their four-left-one parent.

## 9. Acyclic order and precise scope

The dependency order is:

1. Fixed checkpoint facts, including HK, R E(0), R J(0,0), R X at n=4,
   all bare/S/D auxiliaries and strips, and R F/Z values.
2. The separately supplied L proof, independent of the present R chain.
3. The even-spike exclusion; B; then the genuine M(0) base and the
   induction on q; then the terminal-three exclusion.
4. The direct NN value-one witness; E by induction on p from fixed E(0).
5. J by induction on p+s from fixed J(0,0), using the completed E family.
6. R X by induction on even n from fixed n=4, using completed E/J.

The R M boundary does not invoke either an R even row or an R odd
rectangle as value 2. No general positive-nimber OAE preservation,
new R X value, A E/J/X value, or n=2 R equality is an input.
Only the fixed P-preservation statement and specifically delimited
one-witness theorems are used.

The new strip has exactly d>=5 odd, n>=6 even, and extends the
fixed R n=4 conclusion. The auxiliary domains are c>=4 even for
B/M/E and d>=5 odd for J, with nonnegative displayed run lengths.
The separate L input has odd d>=3. No lower endpoint is inferred.
The full A strip, general even-even X5, general Q exclusion, exact Q=3,
and the staircase formula are outside this note's conclusions.

This author derivation uses only complete symbolic one-step families,
fixed finite-state identities and well-founded parameter inductions.
It does not run an SG evaluator, expand a game tree, enumerate a
parameter grid, rerun an old certificate or test, or execute CI.
Separate independent review and fresh verification are recorded in the audit linked above.

## 10. Fixed-source hash manifest

All paths below are relative to the fixed repository. The read-only
checkout was at `51e8d15167099ac50de40762d6ab717c0592960a` with
empty `git status --short` when these sources were read.

| Name | Path | SHA-256 |
|---|---|---|
| Current handoff | `HANDOFF.md` | `af252346fbb29d39d71f48002f9f0c6eab7143aedf0b1dffbd45cf3f1e39b9a7` |
| Rules | `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| Old | `research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
| S2 | `research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |
| Four | `research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| DC | `research/CRIM4_Q_DC_PREFIX_X_STRIPS.md` | `e9971dfa4d6a519c3337f92ab5ca858f82d3c5a66ef0d40566271a808ce27ccf` |
| TwoGap | `research/CRIM4_Q_FOUR_LEFT_TWO_GAPS.md` | `123ec6148083ada4af4b1b15d160027b31175b3b7eeca7fcdd7c4456d9e55a96` |
| HK | `research/CRIM4_Q_R_SHORT_REPLACEMENTS.md` | `0dfd7590f0311656dbbdbfd155fad7b82177a350ecc77bfb89e5489b4599de91` |
| R4 | `research/CRIM4_Q_R_FOUR_RIGHT_ONES.md` | `61a4b86341226b55961f5a11fa519b7424577c3a3bfcd22c3ea6f988b6b91e6d` |

The new L proof is deliberately separate from this fixed-source list;
Section 1.2 binds its final author bytes for independent review of
the assembled derivation.
