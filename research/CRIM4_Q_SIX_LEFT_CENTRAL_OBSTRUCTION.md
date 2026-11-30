# Q boundary: the exact five-obligation central SG-1 route

**Updated checkpoint:** the [even-row theorem](CRIM4_Q_SIX_LEFT_EVEN_ROW.md)
now proves G(X_c(6,0))=1 for every even c>=2, including this c=4
candidate. The five no-one conditions below are closed by its actual
replies. This note preserves the earlier conditional reduction and
failed B5 reply; current parent obligations are in Q Section 20.

**Status:** independently reviewed conditional reduction and failed reply; the central SG-1 value remains open.
**Fixed input checkpoint:** `223f5a5a4ff4dbba708f4b3ad8f09a4ca261e899`.
**Scope:** only the proposed central SG-1 witness for `X5(6,0)`.

Set

$$
Y=X_4(6,0)=(1,1,1,1,1,1,4).
$$

We do not prove or refute G(Y)=1. We reduce it exactly to five
explicit no-one obligations, and reject one proposed SG-1 reply
uniformly in its odd parameter. This does not assign a value to
X5(6,0), and does not start a general X3/T classification.

## 1. Fixed inputs

The increment rules are positive-coordinate decrement with leading-zero
trimming, adjacent merge, and deletion of the final increment; see
[Rules](CRIM4_COMPOSITION_GAME.md). All inputs below refer to the fixed
checkpoint above.

- [Q Sections 2 and 4](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md) give the
  complete move taxonomy and the odd-spike, odd-outer-total P theorem.
- [Four Part II](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md) gives G(S5)=1
  in Section 1, and G(1,1,1,1,c)=1 for positive odd c and 2 for
  positive even c.
- The accepted 17-state P/N automaton has accepting states
  {0,1,2,4,10,14,16}. Its literal transitions, and no executable
  routines, are read from `crim4_family_automaton_check.py`.

No rejecting DFA state is interpreted as a specific positive SG value.

## 2. Complete fourteen-child table

Y has seven positive increments. Its seven decrements, six adjacent
merges and one final deletion produce the following fourteen distinct
compositions. The indices refer to the seven coordinates of Y.

| Move | Child | DFA state | Established information |
|---|---|---:|---|
| D1 | (1,1,1,1,1,4) | 12 | At least 3, by Section 3 |
| D2 | (1,0,1,1,1,1,4) | 2 | SG 0 |
| D3 | (1,1,0,1,1,1,4) | 9 | SG!=1 remains open |
| D4 | (1,1,1,0,1,1,4) | 2 | SG 0 |
| D5 | (1,1,1,1,0,1,4) | 9 | SG!=1 remains open |
| D6 | (1,1,1,1,1,0,4) | 2 | SG 0 |
| D7 | (1,1,1,1,1,1,3)=X3(6,0) | 8 | SG!=1 remains open |
| M12 | (2,1,1,1,1,4) | 2 | SG 0 |
| M23 | (1,2,1,1,1,4) | 9 | SG!=1 remains open |
| M34 | (1,1,2,1,1,4) | 2 | SG 0 |
| M45 | (1,1,1,2,1,4) | 9 | SG!=1 remains open |
| M56 | (1,1,1,1,2,4) | 2 | SG 0 |
| M67 | (1,1,1,1,1,5) | 14 | SG 0 |
| Delete 4 | (1,1,1,1,1,1)=S6 | 10 | SG 0 |

Each state follows by applying the fixed transition table to the child's
canonical boundary word: an increment c contributes E^c N. These are
the exact finite-state certificates for this one parent's complete
first-move classification. They are not sampled SG computations.

There are eight P children and six N children. Distinct decrements
other than D1 retain seven coordinates and have different zero locations
or a changed final 3. D1 has six coordinates beginning with 1 and ending
with 4. M12 through M56 have six coordinates and their single 2 occurs
at different positions. M67 has six coordinates, with five initial ones
and a final 5. The final deletion gives six ones. Thus no two displayed rows
coincide.

## 3. The first N child already avoids one

Let H=(1,1,1,1,1,4). It has these three legal moves:

| Move from H | Target | Fixed SG |
|---|---|---:|
| Decrement its final 4 | (1^5,3)=X3(5,0) | 0, by the odd-spike odd-total theorem |
| Delete its final 4 | S5 | 1, by Four Part II Section 1 |
| Decrement first 1 and trim | (1^4,4) | 2, by Four Part II |

Consequently G(H)>=3. This lower bound uses only these three displayed
witnesses and does not require or claim a complete option-value list
for H.

## 4. Exact remaining condition for the central route

Let $\mathcal U$ consist of the five explicit table rows
D3, D5, D7, M23 and M45.

The complete table already contains SG 0, and its other nine children
avoid SG 1 by Sections 2--3. Hence the mex definition gives exactly

$$
\boxed{G(X_4(6,0))=1
\quad\Longleftrightarrow\quad
\forall U\in\mathcal U,\ G(U)\ne1.}
\tag{1}
$$

Both implications concern this exact central candidate. In particular,
the X3(6,0) no-one condition is retained, rather than inferred from its
nonaccepting DFA state. The existence of some other SG-1 child of
X5(6,0) remains a separate possible route; (1) is not an equivalence
for the desired value of that parent.

## 5. A proposed short SG-1 reply fails

For positive odd d put B_d=(1,1,0,1,1,d). Either merge adjacent to
its zero removes that zero and gives

$$
B_d\longrightarrow(1,1,1,1,d).
$$

The fixed Four Part II odd-row formula gives value 1 to the target.
Therefore

$$
\boxed{G(B_d)\ne1\qquad(d\ge1\text{ odd}).}
\tag{2}
$$

In particular, the D3 child of Y has the legal merge

$$
(1,1,0,1,1,1,4)\longrightarrow(1,1,0,1,1,5)=B_5,
$$

but its target cannot be the required SG-1 reply. Equation (2) does
not determine the D3 child's value, nor B_d's exact value, and does
not close any of the five conditions in (1).

## 6. Source binding and method

| Fixed source | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md | 95923c94eec4b12ee0b6699c8e36f939c32d91bf173b136dc2b846e79d1343e6 |
| research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| research/crim4_family_automaton_check.py, constants only | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |

The independent checkers recorded in the [audit](../audit/CRIM4_Q_SIX_LEFT_BOUNDARY_REVIEW.md)
regenerate the fourteen immediate children, their distinctness and DFA
states, the three fixed-value witnesses for H, and the zero-removal identity
for arbitrary d=1+2h. They compute no positive SG value, recurse through no
game position, and run no old program, parameter sweep, game-tree expansion,
certificate or CI. The frozen author draft is preserved separately.
