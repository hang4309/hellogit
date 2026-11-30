# Q module: two zero gaps after the four-left-one prefix

**Status:** proved by complete symbolic mex arguments on the stated domains.
**Input checkpoint:** ab45922aec042178ac06f29c9feb0e1c6838ca04.

Write meld as boundary-word concatenation. All names in this note
are local. For odd d>=5 and p,q>=0, put
$$
Z_d(p,q)=(d,1^p,0,1^q,0,1),
$$
and define the finite collection of prefixes
$$
S=(1,1),\quad D=(2,0),\quad R=(3,1),\quad
C=(1,1,0,0),\quad A=(1,1,1,1).
$$
We prove
$$
\boxed{G(P\diamond Z_d(p,q))=2
\quad(P\in\{D,R,C,A\},\ d\ge5\text{ odd},\ p,q\ge0).}
\tag{1}
$$
The bare and S-prefix cases are already proved inputs. In particular,
$$
\boxed{G(1^4,d,1^p,0,1^q,0,1)=2
\quad(d\ge5\text{ odd},\ p,q\ge0).}
\tag{2}
$$
This is a new two-gap family, not a claim that arbitrary OAE prefixes
preserve positive nimbers. Its finite prefix closure is explicit below.

## 1. Exact inputs already proved at the checkpoint

Use these source abbreviations:

- **Old:** research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md.
- **S2:** research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md.
- **Four:** research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md.
- **Closure:** research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md.

For F_{c,k}(t)=(c,1^t,0^k,1), the established inputs are:

| Prefix P | F values used, all t>=0 | Source |
|---|---|---|
| empty | SG 2 for c even>=4,k=1 and d odd>=5,k=2 | Old Theorem 4 |
| S | Same two domains | S2 Section 3 |
| D | Same two domains | Four Part I Section 2 |
| R | Same two domains | Four Part I Section 5 |
| C | Same two domains | Four Part I Section 7 |
| A | Same two domains | Closure Sections 7.1 and 7.2 |

Old Lemma 6.3 gives G(Z_d(p,q))=2. S2 Section 5.1 gives
G(S meld Z_d(p,q))=2. Both hold for all odd d>=5 and p,q>=0.
These two earlier proofs are used without being repeated.

All five displayed prefixes are OAE. We use only these established
zero/one facts, with their hypotheses checked in Section 2:

1. Old Lemma 3.1: an OAE prefix preserves the P status of a canonical
   P suffix starting with EE.
2. Old Corollary 1.1 and S2 Section 1's all-P suffix lift: an odd-length
   suffix beginning with EEE and ending with NNN has value 1, also
   after S.
3. Four Part I Section 1 extends precisely that protected-ends SG-1
   suffix class through D,R,C,A, by the finite contraction table there.

The structural prefix-pair deletion table in Four I.1 applies to
any nonempty canonical suffix. In its target notation, the paired
deletions have the following complete contraction outcomes:

| Prefix | E-pair outcomes | N-pair outcomes |
|---|---|---|
| D | empty prefix | empty prefix, initial suffix increment raised by 2 |
| R | S or D | empty prefix, initial suffix increment raised by 4 |
| C | empty prefix | S or D |
| A | S or C | S with initial suffix increment raised by 2, or R |

An E or N first deleted in the prefix can be followed by deletion
of its paired letter. The cited structural proof ensures that this
letter survives canonical trimming and is legal to delete, including
when the first deletion is a prefix/suffix interface merge. We use
that already-proved legality; no new general prefix theorem is assumed.

Every target has a strictly earlier prefix in the order
$$
\{\text{empty},S\},\quad D,\quad\{R,C\},\quad A.
\tag{3}
$$
The spills are 0,2,4. Thus they preserve the full odd-d>=5 domain
of Z, leave p and q unchanged, and require no induction decreasing d.

## 2. Uniform zero and one witnesses

Fix one of the prefixes P in (1). Deleting the final 1 gives
$$
P\diamond(d,1^p,0,1^q,0).
\tag{4}
$$
The displayed suffix has boundary length d+2p+2q+3, which is even.
It begins with at least EEE and ends with at least NN, also when
p=0 or q=0. It is P by Old's protected-ends lemma. Its initial EE
allows Old's OAE-prefix P preservation, so (4) has value 0.

Decrementing the final 1 instead gives
$$
P\diamond(d,1^p,0,1^q,0,0).
\tag{5}
$$
This suffix has odd boundary length d+2p+2q+4, begins with EEE,
and ends with at least NNN. It is exactly the protected-ends SG-1
class covered after D,R,C,A by Four I.1. Hence (5) has value 1.
This restricted SG-1 fact is not an arbitrary positive-value lift.

The two legal moves therefore supply 0 and 1 throughout every
parameter domain in (1), including adjacent zeros at q=0.

## 3. Complete induction and reply classification

Induct first through the finite prefix order (3), proving the
entire odd-d>=5, p,q>=0 family for a prefix before using it as a
contracted-prefix input for a later prefix. Within each fixed new
prefix P, use induction on L=p+q, simultaneously for every odd d>=5.

At L=0,
$$
P\diamond Z_d(0,0)=P\diamond F_{d,2}(0)
$$
is already SG 2 by the corresponding input in Section 1. We do
not reprove any of these F bases.

For L>0, a move deleting a prefix letter has the legal paired
reply from the contraction table. The reply is an earlier-prefix
Z family, possibly with d raised by 2 or 4. Its value is 2 by the
outer induction or the bare/S inputs. Thus every prefix-move child
avoids 2. This includes the left interface merge.

For every other move, the prefix remains P. The final deletion
and final decrement were handled in Section 2. All remaining
suffix moves have the following replies; P is retained on both
the child and the target in every row.

| First suffix move | Single legal reply and resulting SG-2 target |
|---|---|
| Decrement d, p>0 | Merge d-1 with its first following 1: Z_d(p-1,q) |
| Decrement d, p=0 | Merge d-1 with its following zero: F_{d-1,1}(q) |
| Decrement a 1 in either variable run | Merge its new zero with its successor; if the successor is an old zero, merge the two zeros. The corresponding run length falls by one, giving Z_d(p-1,q) or Z_d(p,q-1) |
| Merge two 1s within either variable run | Decrement the new 2 to 1, giving Z with that run length reduced by one |
| Merge d with its first following 1, p>0 | Decrement d+1 back to d: Z_d(p-1,q) |
| Merge away the first zero | The child is (d,1^{p+q},0,1); decrement its last preceding 1: Z_d(L-1,0) |
| Merge away the second zero, q>0 | The child is (d,1^p,0,1^{q+1}); decrement the penultimate tail 1: Z_d(p,q-1) |
| Merge away a zero, q=0 and p>0 | The child is (d,1^p,0,1); decrement its last preceding 1: Z_d(p-1,0) |

The first-zero row is used only at L>0. At q=0 the zeros are
adjacent; the last row includes their mutual merge and either
zero/positive interface. The only case q=p=0 is the already-proved
F base. A merge with the final distinguished 1 is a zero-removal
move and is included in the last two rows. Decrements of the two
zero coordinates are not legal and create no missing move class.

Each recursive Z reply reduces L by exactly one. The only external
suffix reply is F_{d-1,1}(q), where d-1 is even and at least 4.
It lies in the already-proved F domain for the same prefix P.
All moves are one reply from the first child, with no paired move
being silently counted as a single move from the original parent.

Prefix-letter deletions, positive suffix-coordinate decrements,
all suffix adjacent merges, and final deletion are exhausted.
Every child avoids 2 while Section 2 supplies 0 and 1. Its mex is
2. The inner induction closes for each prefix, and then the finite
outer induction proves (1), including (2).

## 4. Consequence: all internal-right-zero children after S4 avoid 2

For odd d>=5 and p>=0,r>=1, consider
$$
Y_{d,p,r}=(1^4,d,1^p,0,1^r).
$$
If r=1, decrement d. The target is
$$
(1^4,d-1,1^p,0,1),
$$
of SG 2 by Closure 7.1, because d-1>=4 is even.
If r>=2, decrement the penultimate tail 1. The target is
$$
(1^4,d,1^p,0,1^{r-2},0,1)
=A\diamond Z_d(p,r-2),
$$
of SG 2 by (2). Therefore
$$
\boxed{G(Y_{d,p,r})\ne2
\quad(d\ge5\text{ odd},\ p\ge0,\ r\ge1).}
\tag{6}
$$
No parity condition on p+r is needed for this exclusion.

Every internal-right-1 decrement of X_d(4,n), for n>=2, has
this form with p+r=n-1. The final-right-1 decrement is the
separate terminal-zero witness; it is not being included in (6).

At the selected n=4, the three internal-right-zero children have
the following value-two replies, with the four-left-one prefix
written out by A throughout:

| Child | SG-2 reply |
|---|---|
| A meld (d,0,1,1,1) | A meld Z_d(0,1)=(1^4,d,0,1,0,1) |
| A meld (d,1,0,1,1) | A meld Z_d(1,0)=(1^4,d,1,0,0,1), also the old restricted F family |
| A meld (d,1,1,0,1) | A meld F_{d-1,1}(2)=(1^4,d-1,1,1,0,1) |

The first of these is the new nonadjacent-zero application; the
second and third are consistent with already-proved F results.

## 5. Precise unproved scope and the J/E obstruction

This note proves no exact value for
$$
P\diamond J_d(p,s)=P\diamond(d,1^p,2,1^s,0,1)
$$
at the four new prefixes. The otherwise similar J repair table
has an s=0 row requiring
$$
G(P\diamond E_{d-1}(p))=2,\qquad
E_c(p)=(c,1^p,2,1).
$$
The general D/R/C/A-prefixed E family is not among the fixed inputs.
It must be proved or bypassed before copying the J argument.
In particular, the old E p=0 reply that drops a final 1 would
require G(1^4,d,2)=2. That route is false as an SG-2 reply:
X_d(4,2)=2 has (1^4,d,2) as an option, so G(1^4,d,2)!=2.
This uses the newly proved v=2 base only to reject that route.

For X_d(4,4), the terminal-right-merge child (1^4,d,1,1,2)
already drops its final 2 to X_d(4,2)=2. Its exact value is not
needed and is not asserted. The other right-side double-spike
children still need valid exclusions. This note also does not
settle the left-prefix children of X_d(4,4), the full u=4 strip,
general even-even X5, general Q!=2, or exact Q=3.

No SG evaluator, game-tree recursion, finite-parameter sweep,
old-certificate rerun, or new automaton theorem is used.
