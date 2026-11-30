# Q: the short SG-1 reply needed at the even-row base

**Status:** independently reviewed short-base proof. See the
[audit](../audit/CRIM4_Q_SIX_LEFT_EVEN_ROW_REVIEW.md) for the
separate Reviewer and fresh-context Verifier evidence.
**Fixed input checkpoint:** `9061df7a0679e423c644145caa33c061f113dff5`.
**Scope:** the single value

$$\boxed{G(K)=1,\qquad K=(2,1,1,1,1,1).}\tag{1}$$

This supplies the user's proposed reply from the central-decrement child
of X2(6,0): S7=(1,1,1,1,1,1,1) merges its first two increments to K.
Consequently G(S7)!=1. No exact value of S7, X2(6,0), X4(6,0), or
X5(6,0) is assumed or concluded in this standalone note.

The proof uses four explicitly named short terminal-zero helpers. It uses
no one-domino finite SG certificate and does not repeat the accepted
short-endpoint proof.

## 1. Exact fixed inputs

All source statements below are read at the fixed commit above.

| Input | Fixed statement and domain |
|---|---|
| Legal moves | `CRIM4_COMPOSITION_GAME.md`, Sections 1–2: positive-coordinate decrement, adjacent merge, final deletion, with leading-zero normalization |
| Conjugation | Old Section 3.2 and Endpoint Section 1: reverse the canonical boundary word and exchange E/N; SG is invariant |
| Protected ends | **Old**, `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, Lemma 1: a canonical boundary word beginning EE and ending NN is P exactly when its length is even |
| Terminal-zero one | Old Lemma 2: G(d,1^n,0)=1 for odd d>=3 and odd n>=1; here (d,n)=(3,3) |
| H endpoint | **Endpoint**, `CRIM4_Q_SIX_LEFT_TERMINAL_OBSTRUCTION.md`, (1): G(1,2,1,1,0)=2 |
| Even-interface rectangle bound | **Interface**, `CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md`, Section 4.2: G(1,1,1,c,0)>=3 for every even c>=2; here c=2 |
| Final-drop bound | Endpoint Section 4: G(2,1,1,1,1)>=3, the a=0 member of P_a=(1^a,2,1^(4-a)) |
| Exact zero classification | The adopted 17-state P/N DFA, applied only to canonical boundary words; rejecting states give no positive SG value |

The H endpoint and final-drop bound are already proved at this checkpoint.
Their proofs use S5 and old short inputs; neither assumes K, S7, or the
new even-c six-left-one candidate. The current argument therefore has no
cycle through the requested base.

## 2. A complete deletion classification for the four short helpers

The four helper words below have odd length, initial E-run of length two,
and final N-run of length two. For each such displayed word, every
single-letter deletion except the initial-E type and final-N type retains
initial EE and final NN and has even length. The protected-ends lemma
makes every such child P. No canonical trimming occurs in those deletions.

Deleting either initial E gives the same first-increment-decrement child;
deleting either final N gives the same final-zero-deletion child. These
two exceptional types and the protected class exhaust all letters, hence
all composition operations. The final-zero-deletion child in every row
below is P, so each helper has an actual zero option.

Introduce, in dependency order,

$$
\begin{aligned}
E&=(2,0,1,1,0),\\
C&=(2,2,1,1,0),\\
D&=(2,1,1,2,0),\\
A&=(2,1,0,1,1,0).
\end{aligned}
$$

| Helper | Canonical length | Initial-E child | Why it is not SG 1 | Final-N child, SG 0 |
|---|---:|---|---|---|
| E | 9 | (1,0,1,1,0) | Fixed DFA state 2, hence P | (2,0,1,1), state 2 |
| C | 11 | (1,2,1,1,0) | Fixed H endpoint, SG 2 | (2,2,1,1), state 2 |
| D | 11 | (1,1,1,2,0) | Fixed Interface Section 4.2 at c=2, SG at least 3 | (2,1,1,2), state 2 |
| A | 11 | Z=(1,1,0,1,1,0) | Merge its first two 1s to E, whose SG 1 is proved by the first row | (2,1,0,1,1), state 2 |

For E, all children are P. For C and D, the only possibly non-P child
in the complete classification has its indicated fixed value different
from 1. Thus each of E,C,D has zero present and one absent in its
option values, so each has SG 1.

For the last row, the literal legal edge

$$Z=(1,1,0,1,1,0)\longrightarrow(2,0,1,1,0)=E$$

shows G(Z)!=1, without assigning Z an exact value. Applying the same
complete deletion classification proves G(A)=1. We have established

$$\boxed{G(E)=G(C)=G(D)=G(A)=1.}\tag{2}$$

The four auxiliary domains here are just the four displayed positions.
No classification of a larger positive-Grundy family is needed.

## 3. Complete twelve-child mex at K

K has six positive increments. Its six decrements, five adjacent merges,
and final deletion give twelve distinct children. The labels refer to
its six coordinates.

| Operation | Child | Fixed DFA state | Exclusion of SG 1 |
|---|---|---:|---|
| D1 | (1,1,1,1,1,1)=S6 | 10 | SG 0 |
| D2 | (2,0,1,1,1,1) | 2 | SG 0 |
| D3 | (2,1,0,1,1,1) | 8 | Decrement final 1 to A=1 |
| D4 | (2,1,1,0,1,1) | 2 | SG 0 |
| D5 | (2,1,1,1,0,1) | 8 | Decrement final 1 to (2,1,1,1,0,0), conjugate to old (3,1,1,1,0)=1 |
| D6 | (2,1,1,1,1,0) | 2 | SG 0 |
| M12 | (3,1,1,1,1) | 8 | Decrement final 1 to old (3,1,1,1,0)=1 |
| M23 | (2,2,1,1,1) | 8 | Decrement final 1 to C=1 |
| M34 | (2,1,2,1,1) | 2 | SG 0 |
| M45 | (2,1,1,2,1) | 8 | Decrement final 1 to D=1 |
| M56 | (2,1,1,1,2) | 2 | SG 0 |
| Delete final 1 | (2,1,1,1,1) | 5 | At least 3 by the fixed Endpoint Section 4 |

The two uses of old (3,1,1,1,0) are exactly Old Lemma 2 at d=n=3.
For the D5 reply, boundary reversal with E/N exchange, or direct
partition transposition, gives

$$(2,1,1,1,0,0)'=(3,1,1,1,0).$$

Every asserted reply is a single legal decrement of a positive final 1.
The six P children are certified by the adopted DFA. The other five
nonterminal children have the displayed SG-1 replies and hence cannot
have SG 1. The final-deletion child has the fixed lower bound at least 3.
Thus the complete option set contains 0 and contains no 1. Its mex is 1,
which proves (1).

Distinctness is immediate from the table: the decrement children have
length six, with D1 all ones and D2–D6 different zero locations. The
merge and final-deletion children have length five; M12 begins with 3,
M23–M56 have their second 2 in different locations, and final deletion
has only its initial 2.

## 4. Role in the proposed even-c induction

The user-specified base move is literally

$$
X_2(6,0)\longrightarrow S_7\longrightarrow K.
$$

The first edge decrements its final 2 to 1; the second merges the first
two 1s. By (1), the central-decrement child S7 is not SG 1. This
closes only that child's no-one obligation in the proposed X2 mex.
The remaining X2 children and the c->c-2 induction are addressed by a
separate proof; no part of that proof is an input to this note.

## 5. Fixed-source hashes and verification scope

| Fixed source at 9061df7 | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md | 9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415 |
| research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md | 39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126 |
| research/CRIM4_Q_SIX_LEFT_TERMINAL_OBSTRUCTION.md | 73b8e3158a5dfcacd59f4ade77dc8bb23c1bde4949eb394d04b05107eab13f74 |
| research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md | 5e418237d37a1f1d899cff9fe8df60951827fa96d5fac6da18dcab459793638f |
| research/crim4_family_automaton_check.py, literal data only | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |

The independent Reviewer and fresh-context Verifier checked the
named immediate move tables, protected-end cases, explicit replies,
conjugations, source domains and absence of circular dependencies.
Their separate programs, actual results and execution records are
preserved in the [audit](../audit/CRIM4_Q_SIX_LEFT_EVEN_ROW_REVIEW.md).
No SG evaluator, recursion, game-tree search, parameter sweep, old
test/certificate execution or CI run is used. Publication changes
only status, source locators and audit navigation; the frozen
mathematical argument is preserved there without alteration.
