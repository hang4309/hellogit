# Q module: a zero-three replacement for the R strip

**Status:** proved on the stated domains; independently reviewed.
**Fixed input checkpoint:** 51e8d15167099ac50de40762d6ab717c0592960a.
**Audit:** [independent review and fresh verification](../audit/CRIM4_Q_GENERAL_STRIP_REVIEW.md).

All auxiliary names in this note are local. We prove

$$
\boxed{G(L_d)=2,\qquad L_d=(3,0,d,0,3),\qquad d\ge3\text{ odd}.}
\tag{1}
$$

This supplies a missing short reply for the R-prefixed M family. No
general R strip, R M/E/J lift, or A-prefixed positive value is assumed.

## 1. Fixed inputs and rules

Use the increment-game rules from [Rules](CRIM4_COMPOSITION_GAME.md):
decrement one positive coordinate, merge adjacent coordinates, or
delete the final coordinate, with leading-zero trimming when needed.
The four fixed value inputs used below are:

| Input | Exact domain | Fixed source |
|---|---|---|
| G(2,0,d,0)=2 | odd d>=3 | Four I.2 |
| G(W_d)=G(3,0,d,0,1)=2 | odd d>=3 | Four I.4.3 |
| G(K_c)=G(3,0,c,3)=2 | even c>=2 | HK Section 4 |
| G(M_c(0))=G(c,0,3)=2 | even c>=4 | Old Lemma 6.1 |

Here Four is [the four-left-one reduction](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md),
HK is [the completed H/K note](CRIM4_Q_R_SHORT_REPLACEMENTS.md), and Old is
[the positive auxiliary lemmas](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md).
These are accepted inputs at the fixed checkpoint, not new lemmas
being reproved in this note.

For P certificates use Old Lemma 1's fixed transition fragment:

| State | E | N | Accepting |
|---|---:|---:|---|
| 2 | 4 | 5 | yes |
| 4 | 2 | 8 | yes |
| 5 | 8 | 2 | no |
| 8 | 5 | 5 | no |

Initial EE reaches 2. The prefixes EE NN, EEE N and EEE NN reach
2, 8 and 5 respectively. EE fixes each of the four displayed states.
Thus the odd run d=3+2h and the even run d-1=2+2h, for arbitrary
h>=0, are treated by exact loop identities, not bounded samples.
An accepting automaton state means SG 0, not SG 2.

## 2. The terminal-two support

For odd d>=3 set V_d=(3,0,d,0,2). Its three decrements, four
adjacent merges and final deletion produce six distinct children:

| Child | Value or P certificate |
|---|---|
| (2,0,d,0,2) | P, final DFA state 2 |
| (3,0,d-1,0,2) | P, final DFA state 2 |
| (3,0,d,0,1) | W_d, value 2 by Four I.4.3 |
| (3,d,0,2), either merge at the first zero | P, final DFA state 2 |
| (3,0,d,2), either merge at the second zero | P, final DFA state 2 |
| (3,0,d,0), final deletion | P, final DFA state 2 |

Here are the complete fixed transition identities for the five P rows.
The start column is the state immediately before the listed remaining
word. A zero increment contributes just N.

| Child | Start | Remaining word | Final state |
|---|---:|---|---:|
| (2,0,d,0,2) | 2 after EE NN | E^d NN EE N | 2 |
| (3,0,d-1,0,2) | 5 after EEE NN | E^(d-1) NN EE N | 2 |
| (3,d,0,2) | 8 after EEE N | E^d NN EE N | 2 |
| (3,0,d,2) | 5 after EEE NN | E^d N EE N | 2 |
| (3,0,d,0) | 5 after EEE NN | E^d NN | 2 |

All identities follow from the four-state table and the EE loop.
The even run has length at least two, including d=3. Both duplicate
merge pairs are included; neither zero has a legal decrement.
The exact option-value set is {0,2}, hence

$$
\boxed{G(V_d)=1\qquad(d\ge3\text{ odd}).}
\tag{2}
$$

## 3. Complete mex for L

The complete six distinct children of L_d are as follows. A reply
is exactly one legal move from that child.

| Child | Value or one SG-2 reply |
|---|---|
| (2,0,d,0,3) | Delete final 3 to (2,0,d,0)=2 by Four I.2 |
| (3,0,d-1,0,3) | Merge d-1 with the following zero to K_(d-1)=(3,0,d-1,3)=2 |
| (3,0,d,0,2) | V_d, value 1 by (2) |
| (3,d,0,3), either merge at the first zero | Merge the first 3 and d to (d+3,0,3)=M_(d+3)(0)=2 by Old |
| (3,0,d,3), either merge at the second zero | Decrement d to K_(d-1)=2 |
| (3,0,d,0), final deletion | P by Section 2's DFA identity |

Again there are eight raw legal operations and six distinct children.
Every other listed child has an SG-2 option and therefore avoids 2.
The last-decrement and last-deletion children supply 1 and 0. The
complete mex is 2, proving (1).

Every invocation is in its exact source domain, even at d=3:
the Four inputs allow odd d>=3; K uses the positive even parameter
d-1>=2; and bare M uses even d+3>=6. No new induction or unexplained
numerical base value is required for L.

## 4. Consequence and dependency boundary

Let R=(3,1) and let c>=4 be even. The central-decrement child of
R meld M_c(0)=R meld(c,0,3) has the legal one-step reply

$$
(3,1,c-1,0,3)\longrightarrow(3,0,c-1,0,3)=L_{c-1},
$$

by decrementing R's second increment. Its target has value 2 by (1),
since c-1 is odd and at least three. The zero-removal child
R meld(c,3) similarly decrements that prefix 1 to the already-proved
K_c=2. These are replacements for the invalid R row/rectangle
replies, whose actual values are 1.

The dependency order is fixed W/K/D-rectangle/bare-M inputs, then
the complete V mex, then the complete L mex. L uses the bare old
M theorem, not a new R-prefixed M theorem. Its proof does not use
the R strip that these replies are intended to support.

This note supplies the two boundary exclusions above; it does not
alone assert the whole R M or X theorem, X_d(4,6), general Q, or
the staircase conclusion. No old proof or certificate was rerun;
no SG evaluator, game-tree expansion or parameter sweep was used.

## 5. Frozen source manifest

All sources are Git objects at the fixed input checkpoint.

| Source | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md | 9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415 |
| research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| research/CRIM4_Q_R_SHORT_REPLACEMENTS.md | 0dfd7590f0311656dbbdbfd155fad7b82177a350ecc77bfb89e5489b4599de91 |
