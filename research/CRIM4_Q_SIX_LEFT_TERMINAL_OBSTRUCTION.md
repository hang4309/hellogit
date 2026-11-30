# Q module: the missing short endpoint and failed terminal replies

**Status:** independently reviewed endpoint proof and terminal-reply failure certificate.
**Fixed source checkpoint:** 223f5a5a4ff4dbba708f4b3ad8f09a4ca261e899.
**Independent evidence:** [review record](../audit/CRIM4_Q_SIX_LEFT_BOUNDARY_REVIEW.md).

This note proves the new endpoint

$$
\boxed{G(H)=2,\qquad H=(1,2,1,1,0).}
\tag{1}
$$

The fixed four-left-one note already proves G(1,2,1,d,0)=2 for
odd d>=3. Thus (1) adds precisely d=1 and makes that existing
family valid for every positive odd d; the old d>=3 proof is not
repeated. A second consequence is

$$
\boxed{G(P_a)\ge3\quad(a=0,1,2),\qquad
P_a=(1^a,2,1^{4-a}).}
\tag{2}
$$

These three inequalities identify failed SG-2 replies at the selected
X5(6,0) boundary. They do not provide its missing SG-1 child or
exclude SG 2 from any still-open child of that parent.

## 1. Exact fixed inputs

Write **Four** for [the four-left-one reduction](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md),
**Old** for [positive auxiliary lemmas](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md),
**Interface** for [the three-left-one interface](CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md),
and **Closure** for [the old base closure](CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md).
We use the composition-game rules and conjugation invariance: reverse
the canonical boundary word and interchange E and N.

| Fixed input | Exact source and domain |
|---|---|
| G(S5)=1 | Four II.1 |
| G(2,1,1,1)>=3 and G(1,2,1,1)>=3 | Explicit three-witness rows in Four II.1 |
| G(1,1,0,1,0)=1 | Four III.2, the positive-odd rectangle formula; its d=1 endpoint is included |
| G(2,0,1,0)=2 | Four III.2, equation (2.2), all positive odd parameters |
| G(3,1,1,0)=1 | Four III.4, equation (4.1), positive odd d including d=1 |
| G(1,3,1,0)=3 | Four III.3, the V formula at positive odd parameter 1 |
| G(1,2,2,0)=3 | Four III.3, equation (3.3), even c>=2 |
| G(3,1,0,1)!=2 | Four I.4.2's c=2 boundary row; merging 3 and 1 reaches old F_(4,1)(0)=2 |
| G(1,1,2,0,1)=2 | Closure Section 3.1 |
| G(1,1,1,2,1)=2 | Interface Section 6, positive even c=2 |
| G(1,1,1,1,2)=2 | Four II's positive-even row formula |

Old supplies the protected EE/NN, even-length P theorem. The fixed
odd-spike theorem gives G(X_3(a,b))=0 when a+b is odd. These are
only SG-zero uses of the accepted P/N theory. No positive value is
inferred from a rejecting automaton state.

In particular, the odd-domain inputs used at parameter 1 above are
the explicit III.2/III.3/III.4 statements, not the narrower earlier
odd-d>=3 helpers. The d=1 conclusion (1) is not an input.

## 2. One short lower bound

Set W=(1,2,0,1,0). It has the following actual single-move witnesses:

| Move | Child | Fixed value |
|---|---|---:|
| Merge initial 1 and 2 | (3,0,1,0) | 0: initial EE, final NN, word length 8 |
| Decrement the 2 | (1,1,0,1,0) | 1 by Four III.2 |
| Decrement initial 1 and trim | (2,0,1,0) | 2 by Four III.2 (2.2) |

Thus G(W)>=3. This uses only the three displayed moves; no assertion
about W's exact positive value or its full option set is needed.

## 3. Complete eight-child mex at H

H=(1,2,1,1,0) has four positive-coordinate decrements, four adjacent
merges and final deletion. Its nine raw operations give exactly eight
distinct children: merging the final 1 with the final 0 coincides with
deleting that 0. All children appear below.

| Operation | Child | Value or exclusion of 2 |
|---|---|---|
| Decrement first 1 and trim | (2,1,1,0) | P: initial EE, final NN, word length 8 |
| Decrement 2 | (1,1,1,1,0) | Conjugate to (2,1,1,1), hence at least 3 by Four II.1 |
| Decrement third coordinate | (1,2,0,1,0) | W, at least 3 by Section 2 |
| Decrement fourth coordinate | (1,2,1,0,0) | Conjugate to (3,1,0,1), which avoids 2 by fixed Four I.4.2 |
| Merge first and second coordinates | (3,1,1,0) | 1 by Four III.4 (4.1), including its d=1 endpoint |
| Merge second and third coordinates | (1,3,1,0) | 3 by Four III.3 |
| Merge third and fourth coordinates | (1,2,2,0) | 3 by Four III.3 (3.3) |
| Merge final 1 and 0, or delete final 0 | (1,2,1,1) | At least 3 by Four II.1 |

The fixed exclusion in the fourth row is concrete: after conjugating
that child to (3,1,0,1), merge the first two coordinates to
(4,0,1)=F_(4,1)(0), whose SG is 2 by Old Theorem 4. Conjugation
preserves SG, so the original child also avoids 2. This is the
already established short exclusion, not an assumed value for H_0.

Zero occurs in the first row, one in the fifth, and every row avoids
two. The complete mex proves G(H)=2. Combining this single new
endpoint with the fixed Four III.5 theorem gives

$$
G(1,2,1,d,0)=2\qquad(d\ge1\text{ odd}).
\tag{3}
$$

Only d=1 is newly proved. No parameter scan or recomputation of the
old odd-d>=3 cases is involved.

The conjugate identity

$$
H'=(2,1,1,0,1)
\tag{4}
$$

also supplies G(2,1,1,0,1)=2.

## 4. Three terminal targets have value at least three

The three explicitly named targets P0,P1,P2 have these 0,1,2 witnesses:

| Target | SG-0 option | SG-1 option | SG-2 option |
|---|---|---|---|
| P0=(2,1,1,1,1) | Merge first 2 and next 1 to (3,1,1,1)=X3(0,3) | Decrement 2 to S5 | Decrement penultimate 1 to H'=(2,1,1,0,1) |
| P1=(1,2,1,1,1) | Merge first 1 and 2 to X3(0,3) | Decrement 2 to S5 | Decrement final 1 to H=(1,2,1,1,0) |
| P2=(1,1,2,1,1) | Merge 2 with its following 1 to (1,1,3,1)=X3(2,1) | Decrement 2 to S5 | Decrement penultimate 1 to fixed (1,1,2,0,1) |

Every entry is one legal move. The zero targets have odd outer
total three and central spike three; the one target is the fixed
S5 theorem. This proves (2) without assigning any exact value to
P0,P1 or P2. The P2 no-two consequence was already available in
Closure; its displayed extra witnesses merely record the stronger
lower bound used for the terminal-target table.

For completeness, the other two same-length terminal targets are
fixed values G(P3)=G(1,1,1,2,1)=2 and G(P4)=G(1^4,2)=2.
They are reused, not reproved.

## 5. Consequence for the remaining X5(6,0) children

Use the coordinate labels of P=X5(6,0)=(1,1,1,1,1,1,5).
The four fixed-value terminal replies used in the existing boundary
ledger end at P3/P4 or their conjugates. The six still-open
noncentral children have a different outcome on final deletion:

| Child of P | Its final-deletion target | Certified value |
|---|---|---|
| D4=(1,1,1,0,1,1,5) | (1,1,1,0,1,1), conjugate to P2 | At least 3 |
| D5=(1,1,1,1,0,1,5) | (1,1,1,1,0,1), conjugate to P1 | At least 3 |
| D6=(1,1,1,1,1,0,5) | (1,1,1,1,1,0), conjugate to P0 | At least 3 |
| M12=(2,1,1,1,1,5) | P0 | At least 3 |
| M23=(1,2,1,1,1,5) | P1 | At least 3 |
| M34=(1,1,2,1,1,5) | P2 | At least 3 |

The remaining central child D7=X4(6,0) deletes its final 4 to S6,
whose fixed value is zero. Thus **none of the seven remaining
no-two obligations can be closed by declaring its final-deletion
target to have SG 2**. The apparent success of final deletion in
the neighboring four ledger rows cannot be extended to these rows.

This is a failure certificate for a specific reply strategy. An
option of value at least three or zero does not itself exclude SG 2
from its parent. The seven no-two obligations and the missing SG-1
witness of X5(6,0) therefore remain open after this note.

## 6. Dependency and frozen source manifest

The order is fixed old theorems, W>=3, the complete H endpoint mex,
its conjugate H', the three P lower bounds, and the terminal-target
consequences. No X4(6,0), X5(6,0), or new six-left-one positive value
enters any premise. The construction does not invoke a general X3/T
classification; the two X3 zero targets are fixed odd-total P inputs.

All files below are fixed at the checkpoint above.

| Source | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md | 9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415 |
| research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md | 39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126 |
| research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md | ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9 |
| research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md | 95923c94eec4b12ee0b6699c8e36f939c32d91bf173b136dc2b846e79d1343e6 |

This is a symbolic proof and a finite complete first-move table, not
an SG-recursive computation, game-tree expansion or parameter sweep.
No old test, certificate or CI is run. Separate Reviewer and fresh-context
Verifier evidence, including the unchanged author draft, is preserved in the
[audit](../audit/CRIM4_Q_SIX_LEFT_BOUNDARY_REVIEW.md).
