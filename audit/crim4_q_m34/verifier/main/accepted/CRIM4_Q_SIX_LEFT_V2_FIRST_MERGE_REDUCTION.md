# Q: the first left merge at two right ones has one exact residual condition

**Current update:** the [odd terminal support](CRIM4_Q_SIX_LEFT_M12_ODD_SUPPORT.md)
now proves G(2,1^4,d)=1 for odd d>=3. Deleting the last 1 of T_d
therefore excludes 1, and this note's accepted equivalence yields
G(L_d)=1. The residual and I_d=1 discussion below is the preserved
historical checkpoint; I_d=1 has independently been refuted.

**Status:** independently reviewed for the stated auxiliary lemmas,
conditional reductions and certificate obstructions. The target
X5(6,2)=2 remains unproved. See the
[separate review record](../audit/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REVIEW.md).
Review requirements in the preserved author body have been met for
this stated scope; frozen originals and revisions remain archived.
**Fixed accepted-source checkpoint:**
`5275716774783ba7434176e07e4f6d64d6062fac`.

For odd d>=3 define

$$L_d=(2,1,1,1,1,d,1,1),\qquad
T_d=(2,1,1,1,1,d,1),\qquad I_d=(1,1,1,1,1,d,1).$$

L_d is the M12 child of the current parent X_d(6,2). The new result is

$$\boxed{G(L_d)=1\quad\Longleftrightarrow\quad G(T_d)\ne1.}\tag{1}$$

The complete L table has sixteen distinct children: eight are P,
seven have actual zero and one options and therefore value at least 2,
and only the final-deletion child T_d is unresolved for exclusion of 1.
In particular

$$G(I_d)=1\ \Longrightarrow\ G(T_d)\ne1\ \Longrightarrow\ G(L_d)=1,\tag{2}$$

because decrementing T_d's initial 2 reaches I_d. No exact value
of I_d or T_d is assumed or established in (1).

Section 6 records the complete fourteen-child reduction for the
candidate I_d=1: six rows are closed and eight remain. It does not
declare that candidate true. Section 7 gives two failed reply
certificates and records three rejected P guesses.

## 1. Exact accepted inputs

Write **Old** for `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`,
**Four** for `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, and
**Interface** for `CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md`, read
at the fixed commit above. Meld means literal canonical-word
concatenation. Indices in every table refer to the displayed tuple.

| Input | Exact source and domain used |
|---|---|
| Legal moves and leading-zero trimming | `CRIM4_COMPOSITION_GAME.md`, Sections 1-2; trailing zeros are retained |
| A canonical word with initial EE, final NN and even length is P | Old Lemma 1 |
| An OAE prefix preserves an EE-initial P suffix | Old Lemma 3.1 |
| G(P meld(d,1,0))=1 for every OAE P and odd d>=3 | Old Theorem 3 at the permitted odd tail length n=1 |
| G(1,1,1,d,1)=1 | Interface equation (1), positive odd d; used at d and d+2 |
| G(1^4,t)=1 for positive odd t | Four Part II, the exact row formula; used at t=d+2 |
| G(S5)=1 | Four Part II.1 |
| G(X_d(4,2))=2 for odd d>=3 | `CRIM4_Q_FOUR_LEFT_BASE_D3.md`, equation (1), combining its d=3 endpoint with the older d>=5 theorem |
| G(2,1,1,1,1,1)=1 | `CRIM4_Q_SIX_LEFT_EVEN_BASE.md`, equation (1); gives the accepted S7!=1 exclusion |
| Zero classification | The accepted 17-state DFA, applied only for P/N; its literal transition data are read without executing the old script |

The new support arguments below use the specified Old theorem only
for terminal-zero suffix (d,1,0). They make no assertion that an
arbitrary OAE prefix preserves another positive value.

## 2. Four fixed prefixes before the terminal-zero one-witness

Set

$$
P_1=(2,1,0,1,1),\quad P_2=(2,1,1,1,0),\quad
P_3=(2,2,1,1),\quad P_4=(2,1,1,2).
$$

Each prefix word has length 10, starts with EE, and ends in DFA
state 2. We prove the four narrow assertions

$$G(P_i\diamond(d,1,0))=1\qquad(1\le i\le4,\ d\ge3\text{ odd}).\tag{3}$$

This is a list of four fixed prefixes, not a general prefix principle.

### Complete deletion classification

Each whole word has length d+14, which is odd. Apart from deleting
one of its first two E letters or one of its last two N letters,
every single-letter deletion preserves initial EE and terminal NN
at even length, with no canonical trimming. Every such child is
therefore P by Old Lemma 1. The first two E deletions coincide at
the initial-2 decrement. Its complete exception and reply table is:

| Prefix | Exceptional first-E child | Actual SG-1 reply |
|---|---|---|
| P1 | (1,1,0,1,1,d,1,0) | Merge the zero with its next 1 to (1^4,d,1,0) |
| P2 | (1,1,1,1,0,d,1,0) | Merge the zero with d to (1^4,d,1,0) |
| P3 | (1,2,1,1,d,1,0) | Decrement the 2 to (1^4,d,1,0) |
| P4 | (1,1,1,2,d,1,0) | Decrement the 2 to (1^4,d,1,0) |

The reply value is exactly 1 by Old Theorem 3 with OAE prefix S4,
odd d>=3 and suffix tail length 1. Thus no exceptional first-E
child has value 1.

Either final-N deletion gives P_i meld(d,1), a P-position. Indeed,
from prefix state 2 an odd E block of length at least 3 reaches 4;
N then reaches 8 and the final EN reaches accepting state 2.
This also supplies an actual zero option.

These three deletion classes cover every legal composition operation.
For P1 and P2 there are fourteen raw operations and twelve distinct
children: the two zero-adjacent merges at the internal zero coincide,
and the final merge with 0 coincides with final deletion. For P3
and P4 there are thirteen operations and twelve children, with only
the final merge/drop duplicate. No further collision can occur at
d=3: changed coordinates, prefix shapes, and the last positive
parameter distinguish the remaining tuples.

Zero occurs and one is omitted, proving (3). Therefore the literal
final deletion and final decrement give

$$G(P_i\diamond(d,1,1))\ge2\qquad(1\le i\le4).\tag{4}$$

This is only a lower bound, sufficient to exclude 1 from the four
children where it is used. No exact value 2 is inferred.

## 3. The two other suffix lower bounds

### 3.1 A double-zero one-witness

For odd d>=3 we prove

$$G(2,1,1,1,d,0,0)=1,\qquad
G(2,1,1,1,1,d,0,0)=1.\tag{5}$$

For the first tuple, the word has odd length d+12, starts EE and
ends NNN. Every deletion except either of the first two E letters
retains EE/NN at even length and gives P. The exceptional first-E
child is (1^4,d,0,0). Its suffix (d,0,0) has even length, starts
EEE and ends NNN, so it is P; its S4 prefix preserves P by Old
Lemma 3.1. Thus every child of the first tuple is P, giving SG 1.

For the second tuple the same exhaustive classification holds at
odd length d+14. Its first-E child is (1^5,d,0,0). Merging its
first two 1s gives the first tuple in (5), already proved SG 1.
All other children are P. A zero option exists, for example final
deletion, so the complete mex is again 1.

In composition operations the first tuple has twelve operations
and ten distinct children, and the second fourteen operations and
twelve children. In each case the two merges beside the terminal
zero block and final deletion form the sole triple duplicate. The
protected-end classification covers all these operations, including
both terminal N deletions and all central decrements.

Consequently, deleting or decrementing the final 1 in
(2,1^4,d,0,1) gives respectively a protected-end P-position and
the second value in (5). Hence

$$G(2,1^4,d,0,1)\ge2.\tag{6}$$

### 3.2 A positive even-spike one-witness

For every even c>=2 we prove

$$G(2,1,1,1,c,0)=1,\qquad
G(2,1,1,1,1,c,0)=1.\tag{7}$$

Each word has odd length, starts EE and ends exactly NN. Every
deletion other than a first E or one of the last two Ns is a
protected even-length P child.

For the first tuple, the exceptional first-E child is (1^4,c,0).
It is P by the S4 OAE prefix and the EE-initial even rectangle
suffix (c,0). Either exceptional final-N deletion gives
(2,1,1,1,c), also P: its constant prefix has DFA state 5, an
even E block keeps state 5, and final N reaches accepting state 2.
Thus every child is P and the value is 1.

For the second tuple, the exceptional first-E child is (1^5,c,0).
Merging its first two 1s reaches the first tuple in (7), of value
1. Either terminal-N deletion gives (2,1^4,c), also P by the
same state-5/even-E identity. All remaining children are P, so
the complete mex is 1. The two full operation counts are eleven
and thirteen, respectively, with only the final merge/drop duplicate,
giving ten and twelve distinct children.

No parameter-zero induction is used: these direct arguments cover
every positive even c>=2. Final deletion and decrement now give

$$G(2,1^4,c,1)\ge2\qquad(c\ge2\text{ even}).\tag{8}$$

## 4. The one OAE prefix used for a lower bound

Put R=(3,1,1,1). Its partition is (6,5,4,3), whose conjugate is
(4,4,4,3,2,1). All odd-indexed row lengths in both partitions are
even, so this particular fixed R is OAE.

Dropping the final 1 of R meld(d,1,1) gives R meld(d,1), which
is P by OAE-prefix preservation of the EE-initial P suffix (d,1).
Decrementing the final 1 gives R meld(d,1,0), exactly 1 by Old
Theorem 3. Therefore

$$G(3,1,1,1,d,1,1)\ge2\qquad(d\ge3\text{ odd}).\tag{9}$$

Only this lower bound is claimed; it is not an SG-2 reply theorem.

## 5. Complete sixteen-child table and exact condition

L_d=(2,1,1,1,1,d,1,1) has eight positive coordinates. Its eight
decrements, seven merges, and final deletion give sixteen different
children throughout odd d>=3:

| Operation | Complete child | Exclusion of value 1 |
|---|---|---|
| D1 | (1,1,1,1,1,d,1,1) | P, state 14 |
| D2 | (2,0,1,1,1,d,1,1) | P, state 2 |
| D3 | (2,1,0,1,1,d,1,1) | >=2 by (4), P1 |
| D4 | (2,1,1,0,1,d,1,1) | P, state 2 |
| D5 | (2,1,1,1,0,d,1,1) | >=2 by (4), P2 |
| D6 | (2,1,1,1,1,d-1,1,1) | P, state 2 |
| D7 | (2,1,1,1,1,d,0,1) | >=2 by (6) |
| D8 | (2,1,1,1,1,d,1,0) | P by even length and protected ends; also state 2 |
| M12 | (3,1,1,1,d,1,1) | >=2 by (9) |
| M23 | (2,2,1,1,d,1,1) | >=2 by (4), P3 |
| M34 | (2,1,2,1,d,1,1) | P, state 2 |
| M45 | (2,1,1,2,d,1,1) | >=2 by (4), P4 |
| M56 | (2,1,1,1,d+1,1,1) | P, state 2 |
| M67 | (2,1,1,1,1,d+1,1) | >=2 by (8), c=d+1>=4 even |
| M78 | (2,1,1,1,1,d,2) | P, state 2 |
| Drop final 1 | (2,1,1,1,1,d,1)=T_d | The sole remaining condition is G(T_d)!=1 |

The eight decrement children have eight coordinates and distinct
changed coordinates. The merge children have seven coordinates and
are distinguished by their first coordinate 3, the position of the
new 2, or their central/final increment changes. M78 has final 2;
the drop has final 1 and still has d rather than d+1. At d=3 no
merge or decrement collision appears. This is the complete list.

There is an exact zero child, and the first fifteen rows avoid 1.
Consequently the mex is 1 if and only if the last row avoids 1,
proving (1). If G(T_d)=1, these data instead give G(L_d)>=2;
they do not establish any exclusion of 2 in that alternative.

For the sufficient implication (2), T_d's initial 2 may legally
decrease to 1, producing exactly I_d. If that target is 1, T_d
cannot have value 1, and (1) supplies L_d=1. This conditional
argument is not a proof of the premise I_d=1.

### Exact finite-state identities for the zero rows

All variable exponents below are b+2h for arbitrary h>=0. The
state immediately after E^b is fixed by a further EE. Reading the
displayed remaining suffix then gives the exact terminal state.

| Zero assertion | Prefix state | b | After E^b and after further EE | Remaining letters | Final state |
|---|---:|---:|---:|---|---:|
| D1 | 3 | 3 | 11 | N EN EN | 14 |
| D2,D4,M34 | 8 | 3 | 5 | N EN EN | 2 |
| D6 | 5 | 2 | 5 | N EN EN | 2 |
| M56 | 5 | 4 | 5 | N EN EN | 2 |
| M78 | 5 | 3 | 8 | N EEN | 2 |
| P_i meld(d,1), i=1..4 | 2 | 3 | 4 | N EN | 2 |
| The two drops in (7) | 5 | 2 | 5 | N | 2 |

D8 and the additional protected-end zeros in Sections 2-3 have
their complete protected-end proofs above. These identities prove
unbounded P assertions; they are not parameter samples. No rejecting
state determines any exact positive value.

## 6. The proposed five-left, one-right interface has eight residual rows

The family I_d=(1^5,d,1), odd d>=3, has seven decrements, six
merges and final deletion. All fourteen children are distinct:

| Operation | Complete child | Current justified status for excluding 1 |
|---|---|---|
| D1 | (1,1,1,1,d,1) | P, state 2 |
| D2 | (1,0,1,1,1,d,1) | Decrement its first 1 and trim two leading zeros to old (1^3,d,1)=1 |
| D3 | (1,1,0,1,1,d,1) | Unresolved; DFA state 12 |
| D4 | (1,1,1,0,1,d,1) | Unresolved; DFA state 5 |
| D5 | (1,1,1,1,0,d,1) | Unresolved; DFA state 12 |
| D6 | (1,1,1,1,1,d-1,1)=I_(d-1) | Unresolved; DFA state 12 |
| D7 | (1,1,1,1,1,d,0) | Unresolved; DFA state 12 |
| M12 | (2,1,1,1,d,1) | Unresolved; DFA state 5 |
| M23 | (1,2,1,1,d,1) | Unresolved; DFA state 12 |
| M34 | (1,1,2,1,d,1) | Unresolved; DFA state 5 |
| M45 | (1,1,1,2,d,1) | Merge 2+d to old (1^3,d+2,1)=1 |
| M56 | (1,1,1,1,d+1,1) | Merge its last two increments to old (1^4,d+2)=1 |
| M67 | (1,1,1,1,1,d+1) | Delete d+1 to old S5=1 |
| Drop final 1 | (1,1,1,1,1,d) | P, state 14 |

The seven decrement children have distinct changed coordinates,
including the central value d-1>=2 and terminal zero. The shorter
merge/drop rows are distinguished by their 2 location, their final
increment d+1, or their central d versus d+1. This includes d=3.

Thus the exact reduction is

$$G(I_d)=1\quad\Longleftrightarrow\quad
G(Y)\ne1\text{ for every }Y\text{ in rows }D3,D4,D5,D6,D7,M12,M23,M34.\tag{10}$$

The four positive replies on the resolved rows are actual legal
operations. Their source parameters are d>=3, d+2>=5, or the fixed
S5. Together with the two zeros they justify six closed rows.
The eight rejecting-state rows are not assigned positive values.

For complete reproducibility of their P/N labels, all prefixes
before the central parameter in this table end in states 3,5,10,12
or 13. Their EE fixed points are as follows:

| Rows | Prefix state | Least variable E exponent | State after that exponent, fixed by EE | Remaining letters | Terminal state |
|---|---:|---:|---:|---|---:|
| D1 | 10 | 3 | 4 | N EN | 2 |
| D2,D4,M12,M34 | 5 | 3 | 8 | N EN | 5 |
| D3,M23,M45 | 12 | 3 | 15 | N EN | 12 |
| D5 | 13 | 3 | 15 | N EN | 12 |
| D6 | 3 | 2 | 9 | N EN | 12 |
| D7 | 3 | 3 | 11 | NN | 12 |
| M56 | 10 | 4 | 2 | N EN | 5 |
| M67 | 3 | 4 | 9 | N | 12 |
| Drop | 3 | 3 | 11 | N | 14 |

## 7. Failed shortcuts, with exact reasons

### 7.1 Appending two ones does not preserve the old B value

The natural first-decrement reply from the current parent D4 is

$$B_d^{(2)}=(1,1,0,1,1,d,1,1).$$

Merging on either side of its internal zero gives exactly
X_d(4,2)=(1,1,1,1,d,1,1), of value 2 by the accepted n=2
theorem for every odd d>=3. Therefore

$$\boxed{G(B_d^{(2)})\ne2\qquad(d\ge3\text{ odd}).}\tag{11}$$

This is a strict failed-reply certificate for that proposed D4
route. The old B_d=2 at zero right length is not a proof for the
new tuple, and (11) does not itself exclude 2 from parent D4.

### 7.2 Neither the odd interface base nor its naive S2 lift is available

The literal parameter-1 instance I1 is S7. Its first-pair merge
reaches the accepted (2,1^5)=1, so G(I1)!=1. Hence an odd-d
induction for I_d=1 cannot start at d=1. A d=3 base and its
complete remaining conditions would need a new proof.

There is also a false sufficient input in a naive S2 prefix pairing.
The shifted suffix would be J_d=(3,1,1,d,1). It has a last-1
decrement to H_d=(3,1,1,d,0), and H_d has value 1 for odd d>=3.
Here is the complete nine-operation/eight-child table for H_d:

| Operation(s) | Child | Zero certificate |
|---|---|---|
| D1 | (2,1,1,d,0) | EE/NN protected ends, even length |
| D2 | (3,0,1,d,0) | EE/NN protected ends, even length |
| D3 | (3,1,0,d,0) | EE/NN protected ends, even length |
| D4 | (3,1,1,d-1,0) | EE/NN protected ends, even length |
| M12 | (4,1,d,0) | EE/NN protected ends, even length |
| M23 | (3,2,d,0) | EE/NN protected ends, even length |
| M34 | (3,1,d+1,0) | EE/NN protected ends, even length |
| M45 or drop | (3,1,1,d) | Prefix state 8; E^3 reaches 5, EE fixes 5, final N reaches accepting state 2 |

All eight are distinct and P, so G(H_d)=1 and consequently
G(J_d)!=1. This refutes that proposed shifted SG-1 input, not
the unresolved I_d=1 assertion itself.

During author coordination, three provisional guesses would have
called the I_d children D4,M12,M34 P. They were checked before
adoption and rejected: their common prefix state is 5 and the
exact trace is E^(3+2h) to 8, then N EN to state 5. All three
are N, as recorded in Section 6. These were rejected working
guesses, not accepted source theorems or edits to an old proof.

## 8. Dependencies, hashes, and exact open scope

The dependency order in this note is accepted Old/Four/Interface
inputs -> fixed-prefix terminal-zero supports -> the seven lower
bounds -> the complete L conditional mex. The independent I table
uses only accepted inputs and static P/N facts; (10) is not assumed
when proving any support. The H_d failure certificate also uses
only old protected-end and static P facts. There is no cycle through
L, T, I or the parent X_d(6,2).

| Fixed source at 5275716 | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md | 9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415 |
| research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md | 39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126 |
| research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| research/CRIM4_Q_FOUR_LEFT_BASE_D3.md | d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd |
| research/CRIM4_Q_SIX_LEFT_EVEN_BASE.md | ca28a7450f505eb3c8a013ab9dde8aee1384f908b1cfe5c778a541712fed6a26 |
| research/crim4_family_automaton_check.py, literal transitions only | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |

No exact value of L_d,T_d,I_d, or X_d(6,2) is promoted without
its stated residual condition. In particular the parent M12 no-two
condition remains open unless a value-one certificate for L_d, or
another independent no-two certificate, is completed. The current
parent's D3,D4,D5,D6,M23,M34 obligations are not declared closed
by this conditional note.

Only new named one-step lists and exhaustive deletion classes,
literal replies, exact finite-state identities and source-domain
checks are used. No SG evaluator, recursive SG computation,
exploratory game tree, parameter sweep, old test/certificate or CI
execution is used. Independent review of the frozen proof is required.
