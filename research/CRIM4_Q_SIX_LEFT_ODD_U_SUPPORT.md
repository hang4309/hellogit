# Q: the odd U row and two failed short replies

**Status:** independently reviewed proof, relative to the fixed inputs.
See the [review record](../audit/CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_REVIEW.md) for the separate Reviewer and
fresh-context Verifier evidence. Review requirements in the preserved
author text below have been met for this note's stated scope.
Frozen input hashes identify the archived author objects, before these
publication-only status edits. The combined current conclusion is in
[the odd-boundary assembly](CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_CLOSURE.md).
**Fixed accepted-input checkpoint:**
`f03275461ca53370cce7fc7686566c8dbeb6a59d`.

For odd d>=3 define

$$U_d=(2,1,1,0,d).$$

This note proves the narrow new value

$$\boxed{G(U_d)=2\qquad(d\ge3\text{ odd}).}\tag{1}$$

It complements, but does not re-prove, the fixed even-row result
G(U_c)=1 for even c>=0. The sole new input outside this note is the
separately frozen short L row described below. No parent six-left
equality, new G/Z row, or unfinished D5 exclusion is assumed.

## 1. Exact inputs and the dependency boundary

All old inputs are read at the fixed commit above. Write **Four** for
[the four-left-one reduction](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md),
**Old** for [the positive auxiliary lemmas](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md),
and **Even** for [the six-left even-row proof](CRIM4_Q_SIX_LEFT_EVEN_ROW.md).

| Input | Exact source and domain used |
|---|---|
| Legal moves | Composition game Sections 1-2: positive decrement with leading-zero trimming, adjacent merge, final deletion; trailing zeros remain |
| G(U_c)=1 | Even equation (2), all even c>=0; used here at c=d-1>=2 |
| G(1,1,1,0)=2 | Four III.1, or the conjugate of Four II.1's C=(2,1,1)=2 |
| G(2,0,1,0)=2 | Four III.2 equation (2.2), the explicitly included positive odd parameter 1 |
| G(2,2,0)=2 | Four II.1's displayed complete short mex |
| G(2,1,1)=2 | Four II.1's displayed C mex |
| Protected-end P rule | Old Lemma 1: initial EE, terminal NN and even canonical word length imply SG 0 |
| New L_d=(3,0,0,d)=2 | [Separate three-spike/two-zero row](CRIM4_Q_THREE_TWO_ZERO_ROW.md), equation (1), positive odd d; only d>=3 is used here |

The reviewed-new-input candidate for L was frozen as
`CRIM4_Q_THREE_TWO_ZERO_ROW.md`, SHA-256
`7f23122e5a63bbf1912bac215626574de2936a380dbaa0f7e4533b6a5c53f7c4`.
Its four-child parity induction starts from old F_(3,2)(0) and uses
only old elementary values. It assumes neither U_d nor any later
parent exclusion. It must be reviewed together with the present note
before either is promoted.

The fixed even-U proof also has no dependency on (1): its odd
predecessor was excluded from 1 by a reply to the preceding even U,
not by assuming an exact odd-U value. Adding (1) therefore creates
no cycle through the even row.

## 2. The complete eight-child mex

U_d has four positive decrement operations, four adjacent merges and
one final deletion: nine operations. Only M34 and M45 coincide,
giving eight different children. All indices below are local to
U_d's five coordinates.

| Operation(s) | Child | Value or actual SG-2 reply |
|---|---|---|
| D1 | (1,1,1,0,d) | Delete d to fixed (1,1,1,0)=2 |
| D2 | (2,0,1,0,d) | Delete d to fixed (2,0,1,0)=2 |
| D3 | (2,1,0,0,d) | Merge the initial 2+1 to new L_d=(3,0,0,d)=2 |
| D5 | (2,1,1,0,d-1)=U_(d-1) | 1 by the fixed even-U theorem |
| M12 | (3,1,0,d) | Decrement its second coordinate 1 to L_d=(3,0,0,d)=2 |
| M23 | (2,2,0,d) | Delete d to fixed (2,2,0)=2 |
| M34 or M45 | (2,1,1,d) | Delete d to fixed (2,1,1)=2 |
| Delete d | (2,1,1,0) | 0: its canonical word begins EE, ends NN and has length 8 |

The table exhausts every legal first move. Every reply is one legal
operation on the displayed child. The four deletions use a positive
last increment d. The two new-L replies use either the initial
adjacent pair 2,1 or a positive isolated coordinate 1.

Six children therefore have actual options of value 2 and cannot
themselves have value 2. The other two children have exact values
1 and 0. The option set contains both 0 and 1 and contains no 2.
Its mex is 2, proving (1). No value of a further descendant or of
an unresolved parent is needed.

### Distinctness and least parameter

The four decrement children have five coordinates. D1 has initial
increment 1; D2,D3 have their new zero in different locations; D5
changes only its positive final increment d-1>=2. They are distinct.
The three distinct merge children have four coordinates: the first
starts with 3, the second has its second coordinate 2, and the third
starts 2,1,1. The final-deletion child also starts 2,1,1 but ends 0,
whereas the last merge child ends d>=3. No additional collision is
possible anywhere in the domain.

At d=3 the central child calls exactly U_2=1, and both L replies
call exactly L_3=2. Their proofs include those endpoints. No
zero-parameter extension or odd-spike lower bound 5 is used.

## 3. Two concrete exclusions for the continuing parent work

Define only for this paragraph

$$H_d=(1,1,1,1,0,d),\qquad A_d=(2,1,1,1,d).$$

There are actual single moves

$$
H_d\xrightarrow{\text{merge its first two 1s}}U_d,
\qquad
A_d\xrightarrow{\text{decrement its fourth coordinate}}U_d.
$$

Thus for odd d>=3,

$$\boxed{G(H_d)\ne2,\qquad G(A_d)\ne2.}\tag{2}$$

In particular, deleting the first 1 of the parent D6 child to H_d
cannot be an SG-2 reply, and deleting the first 1 of the parent M23
child to A_d cannot be an SG-2 reply. These are failed-candidate
certificates, not proofs that D6 or M23 themselves avoid 2.

The positive value (1) is also available as an actual reply in
separately written continuing Q proofs. Those proofs must supply
their own complete mex tables; they are not conclusions of this note.

## 4. Fixed source hashes and verification scope

| Fixed source at f032754 | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md | 9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415 |
| research/CRIM4_Q_SIX_LEFT_EVEN_ROW.md | 6308267004d537603b81069b3118a760d622118e11293bfaf4f9217935ca401e |

This note uses a complete named symbolic first-move table, fixed
positive theorem inputs and the separately frozen L proof. It uses
no SG evaluator, recursive game computation, exploratory game-tree
search, parameter sweep, old test/certificate or CI execution.
Independent review must check both frozen new arguments, the exact
source domains, all literal replies, complete coverage, collisions
and the acyclic dependence old inputs -> L -> odd U.
