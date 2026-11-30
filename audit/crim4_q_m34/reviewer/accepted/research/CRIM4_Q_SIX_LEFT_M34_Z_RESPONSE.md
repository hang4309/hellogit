# Q: an odd Z reply excluding 2 from the remaining middle merge

**Status:** independently reviewed proof, relative to the fixed inputs.
See the [review record](../audit/CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_REVIEW.md) for the separate Reviewer and
fresh-context Verifier evidence. Review requirements in the preserved
author text below have been met for this note's stated scope.
Frozen input hashes identify the archived author objects, before these
publication-only status edits. The combined current conclusion is in
[the odd-boundary assembly](CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_CLOSURE.md).
**Fixed accepted-source checkpoint:**
`f03275461ca53370cce7fc7686566c8dbeb6a59d`.

Define the local narrow family

$$\mathcal Z_t=(1,1,2,1,0,t).$$

With the exact new support inputs in Section 1, this note proves

$$\boxed{G(\mathcal Z_d)=2\qquad(d\ge3\text{ odd}).}\tag{1}$$

This calligraphic Z denotes the displayed increment sequence, not
any differently defined earlier Z family. The proof is an induction
on odd d in steps of two, starting at the already accepted value
G(Z1)=2. It does not assume or assert a value for the even Z row.

In the parent six-left position X_d(6,0)=(1,1,1,1,1,1,d), its
M34 child is

$$\mathcal M_d=(1,1,2,1,1,d).$$

Decrementing the fifth coordinate of M_d gives Z_d, so (1) yields

$$\boxed{G(\mathcal M_d)\ne2\qquad(d\ge3\text{ odd}).}\tag{2}$$

At d=5 this is the selected parent M34 exclusion. The other parent
obligations and the complete parent mex are not conclusions of this
note; they require their separate established inputs.

## 1. Exact old and new inputs

All old inputs are read at the fixed accepted commit above. The legal
move rules are those of `CRIM4_COMPOSITION_GAME.md`, Sections 1-2.
In particular a decrement of the first 1 trims the new leading zero,
internal and trailing zeros remain, and merging adjacent zeros is legal.

The actual odd induction base is

$$G(1,1,2,1,0,1)=2,\tag{3}$$

exactly `CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md`, Section 4A.3,
equation (4A.3). That accepted proof predates every current new input
and is reused as given. Its exact tuple agrees with Z1; no new value
at d=1 is inferred from a theorem whose domain starts at 3.

The other inputs, all used at odd d>=3, are these separately authored
support results:

| Literal input | Source and exact domain used |
|---|---|
| G(1,0,2,0,0,d)=2 | `CRIM4_Q_SIX_LEFT_H_STAR_SUPPORT.md`, equation (1), H-star_d, odd d>=3 |
| G(2,1,1,0,d)=2 | `CRIM4_Q_SIX_LEFT_ODD_U_SUPPORT.md`, equation (1), U_d, odd d>=3 |
| G(1,1,2,0,d)=2 | `CRIM4_Q_SIX_LEFT_K_SUPPORT_R2.md`, equation (1), K_d, odd d>=3 |
| G(2,2,1,0,d)=1 | `CRIM4_Q_SIX_LEFT_MIDDLE_ONE_SUPPORT.md`, equation (1), Y_d, odd d>=3 |
| G(4,1,0,d)=2 | `CRIM4_Q_SIX_LEFT_MIDDLE_ONE_SUPPORT.md`, equation (4), J_d, odd d>=3 |

The Y and J rows in the last two entries are short independent
support inputs, not conclusions inferred from the desired Z mex.
All four new source objects have been frozen and their hashes
checked before freezing this note. They still require independent
review before promotion. The K input is the revised R2 object;
the superseded first K object is not an input.

The complete input freeze identifiers appear in Section 6. No
parent X_d(6,0) equality, no M34 exclusion, and no exact even-Z
value is allowed as an input.

## 2. Complete one-step table and collisions

For odd d>=3, Z_d has five positive decrement operations, five
adjacent merges and a final deletion. The eleven operations have
exactly ten distinct outcomes:

| Operation(s), indexed in Z_d | Complete child |
|---|---|
| D1 | (1,2,1,0,d), after leading-zero trimming |
| D2 | (1,0,2,1,0,d) |
| D3 | (1,1,1,1,0,d) |
| D4 | (1,1,2,0,0,d) |
| D6 | (1,1,2,1,0,d-1)=Z_(d-1) |
| M12 | (2,2,1,0,d)=Y_d |
| M23 | (1,3,1,0,d) |
| M34 | (1,1,3,0,d) |
| M45 or M56 | (1,1,2,1,d) |
| Delete d | (1,1,2,1,0) |

Coordinate 5 is zero, so it has no decrement operation. The only
merge collision is M45=M56, obtained on either side of that zero.
Among the six-coordinate children, D2 has second coordinate 0,
D3 has third coordinate 1, D4 has fourth coordinate 0, and D6
retains the prefix 1,1,2,1,0 while decreasing only the final positive
coordinate. They are pairwise different. All other distinct rows have
five coordinates. Their initial patterns separate D1, M12, M23,
M34, and M45; the final deletion has the same prefix as M45 but
last coordinate 0 rather than d>=3. There is no extra collision at
d=3 or anywhere else in the stated domain.

## 3. Odd induction and the complete mex

Assume for the next odd d>=3 that G(Z_(d-2))=2. At d=3 this
means precisely the accepted base (3); later steps use the preceding
odd case. Resolve the complete table as follows:

| Operation(s) | Child | Exact value or actual SG-2 reply |
|---|---|---|
| D1 | (1,2,1,0,d) | P, final DFA state 14 |
| D2 | (1,0,2,1,0,d) | Decrement its fourth coordinate 1 to H-star_d=(1,0,2,0,0,d)=2 |
| D3 | (1,1,1,1,0,d) | Merge its first two 1s to U_d=(2,1,1,0,d)=2 |
| D4 | (1,1,2,0,0,d) | Merge its fourth and fifth coordinates, both zero, to K_d=(1,1,2,0,d)=2 |
| D6 | Z_(d-1) | Decrement its last coordinate again to Z_(d-2)=2 by the odd induction hypothesis |
| M12 | Y_d=(2,2,1,0,d) | 1 by the independent Y support proof |
| M23 | (1,3,1,0,d) | Merge its first 1+3 to J_d=(4,1,0,d)=2 |
| M34 | (1,1,3,0,d) | Decrement its third coordinate 3 to K_d=(1,1,2,0,d)=2 |
| M45 or M56 | (1,1,2,1,d) | Decrement its fourth coordinate 1 to K_d=(1,1,2,0,d)=2 |
| Delete d | (1,1,2,1,0) | P, final DFA state 2 |

All seven displayed replies are one legal move on the displayed
child. In the central row d-1 is a positive even integer at least 2,
so its second decrement is legal and reaches the earlier odd
parameter d-2>=1. No exact value of that even child is needed:
the actual SG-2 option alone proves that the child is not SG 2.

The seven reply rows therefore avoid value 2. The remaining three
children are two exact zeros and the exact one Y_d. Thus the whole
option set contains 0 and 1 and omits 2. Its mex is 2. Starting at
the actual base Z1, induction in steps of two proves (1) for every
odd d>=3.

The SG-1 witness is the literal merge M12 -> Y_d. It is not replaced
by a P/N classification: a rejecting DFA state would only establish
a positive value, not the exact one required by this mex.

## 4. Exact zero certificates and endpoints

Let d=3+2h, h>=0. In the fixed DFA, reading the constant prefix
word(1,2,1,0) from state 0 reaches state 9. Reading E^3 then
reaches state 11, an additional EE fixes state 11, and the final
N reaches accepting state 14. This exact transition identity proves
that D1 is P for the entire odd domain, without sampling d.

The fixed word(1,1,2,1,0) ends in accepting state 2, proving the
drop is P. The latter zero also follows from Closure Section 4A.3's
OAE-prefix preservation argument for exactly the same tuple.

At the least parameter d=3, all new H-star, U, K, Y and J calls
have parameter exactly 3, within their stated domains. The central
reply is from Z2 to the accepted Z1. No new support result is called
at parameter 1 or 0, and no odd result with lower bound 5 is used.

## 5. The actual M34 exclusion

For the parent X_d(6,0)=(1,1,1,1,1,1,d), merging its third and
fourth coordinates gives M_d=(1,1,2,1,1,d). On this child, the
fifth coordinate is 1. Decrementing it is a single legal move and
gives exactly

$$
(1,1,2,1,1,d)\longrightarrow(1,1,2,1,0,d)=\mathcal Z_d.
$$

For odd d>=3, (1) makes this an actual SG-2 reply. Therefore
M_d cannot itself have value 2, proving (2). In particular, at d=5
this proves G(1,1,2,1,1,5)!=2, the selected middle-merge obligation.
This conclusion does not depend on an exact value of M_d.

## 6. Frozen inputs and noncircular dependency order

The new author inputs are identified exactly as follows:

| New input | Frozen absolute path | SHA-256 |
|---|---|---|
| H-star | /workspace/scratch/261f044369bd/merge_trio_author/CRIM4_Q_SIX_LEFT_H_STAR_SUPPORT.md | 88c68a5e0067319803df11c7e869a901278e9b2f394170ffb35cc65a9ab6d99b |
| Odd U | /workspace/scratch/261f044369bd/odd_u_author/CRIM4_Q_SIX_LEFT_ODD_U_SUPPORT.md | 9df81e1ade317b1b4428f3e91189b14a7f9f887243619ee793cf7937a7734f83 |
| K and Pi, R2 | /workspace/scratch/261f044369bd/odd_k_author/CRIM4_Q_SIX_LEFT_K_SUPPORT_R2.md | f55a00b1796099e14fa909e9a14e240146f5648e5e3d71927ee5d4166be8041f |
| Y and J | /workspace/scratch/261f044369bd/odd_y_author/CRIM4_Q_SIX_LEFT_MIDDLE_ONE_SUPPORT.md | 50cfd950a6e7c9491c13efa510f5c162d7b537a5a72c55ce809645190f9161a1 |

The H-star and odd-U notes each use the same frozen L support,
`/workspace/scratch/261f044369bd/d5_d6_author/CRIM4_Q_THREE_TWO_ZERO_ROW.md`,
SHA-256
`7f23122e5a63bbf1912bac215626574de2936a380dbaa0f7e4533b6a5c53f7c4`.

The old sources used directly by this note have these exact hashes:

| Fixed source at f032754 | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md | ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9 |
| research/crim4_family_automaton_check.py, literal transition data only | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |

The support proofs precede the Z induction: old positive values
and P rules establish the new short support families; those families
establish H-star, U, K, Y and J without assuming Z. The only
recursive Z premise is its strictly smaller odd parameter d-2,
with the independent accepted base (3). The M34 exclusion is a
consequence of the finished Z induction, never a premise of it.

Only complete new symbolic one-step tables, explicit replies,
exact source-domain and collision checks, and static DFA identities
are used. There is no SG evaluator, recursive game computation,
game-tree search or expansion, parameter sweep, old test/certificate
execution, or CI run. Every new frozen author input and this proof
require independent review before their conclusions are promoted.
