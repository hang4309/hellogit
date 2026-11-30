# Q: two even terminal supports for the first-merge route

**Status:** independently reviewed for the stated domains. See the
[M12 review record](../audit/CRIM4_Q_M12_REVIEW.md) for the separate
Reviewer and fresh-context Verifier evidence. Review requirements
in the preserved author body below have been met for this scope.
**Accepted source checkpoint:**
`e3bf7bd655826ed87601ad3cf81e2b456bc33f2b`.

For even c>=0 define

$$M_c=(2,1,2,c),\qquad C_c=(2,1,1,2,c).$$

We prove

$$\boxed{G(M_c)=G(C_c)=1\qquad(c\ge0\text{ even}).}\tag{1}$$

Consequently, for every odd d>=3, the specific tuple
J_d=(2,1,1,2,d) has a legal final-coordinate decrement to
C_(d-1), and hence

$$\boxed{G(J_d)\ne1\qquad(d\ge3\text{ odd}).}\tag{2}$$

This is an exclusion, not an exact positive value of J_d.
No value of W_d=(2,1^4,d), I_d=(1^5,d,1), the parent X_d(6,2),
or general Q is assumed.

## 1. Exact source inputs

All source files below are read at the fixed checkpoint above.

| Input | Exact use |
|---|---|
| `CRIM4_COMPOSITION_GAME.md`, Section 2 | Decrement a positive coordinate, trim leading zeros, merge adjacent coordinates, or drop the final coordinate; retain trailing zeros. |
| Adopted R07 17-state P/N DFA | Read only the literal transition table in `crim4_family_automaton_check.py`; accepting states are 0,1,2,4,10,14,16. No positive nimber is inferred from a rejecting state. |
| `CRIM4_Q_SIX_LEFT_EVEN_BASE.md`, Section 2, equation (2) | Its fixed helper D=(2,1,1,2,0) is exactly C_0 and has SG 1. Its proof predates both families introduced here. |

The dependency order is fixed C_0, the independently calculated M_0,
the even M induction, the even C induction, then (2). The positive
source C_0 does not depend on M_c, C_c at positive c, or W_d.

## 2. The complete fixed base M_0

M_0=(2,1,2,0) has three positive decrements, three adjacent merges,
and final deletion. They give six distinct children because the
last merge and final deletion coincide:

| Operation | Child | Exact final DFA state |
|---|---|---:|
| D1 | (1,1,2,0) | 2 |
| D2 | (2,0,2,0) | 2 |
| D3 | (2,1,1,0) | 2 |
| M12 | (3,2,0) | 2 |
| M23 | (2,3,0) | 2 |
| M34 or final deletion | (2,1,2) | 2 |

These finite-state computations concern only this explicitly named
one-step base table. Every child is P. There is at least one child,
so the complete option-value set is {0}, with mex 1. Thus G(M_0)=1.

## 3. Complete mex for the even M row

For even c>=2 all four entries of M_c are positive. Its four
decrements, three merges, and final deletion give exactly eight
distinct children:

| Operation | Complete child | Exclusion of value 1 |
|---|---|---|
| D1 | (1,1,2,c) | P, state 2 |
| D2 | (2,0,2,c) | P, state 2 |
| D3 | (2,1,1,c) | P, state 2 |
| D4 | M_(c-1)=(2,1,2,c-1) | D4 replies to M_(c-2)=1 |
| M12 | (3,2,c) | P, state 2 |
| M23 | (2,3,c) | P, state 2 |
| M34 | (2,1,c+2) | P, state 2 |
| Final deletion | (2,1,2) | P, state 2 |

For the six nonconstant P rows, the fixed prefix before the final
E block ends in state 5. The exponent is c or c+2, positive even.
The exact identities delta(5,EE)=5 and delta(5,N)=2 therefore
prove the claimed terminal state for every even c>=2.

The fixed drop row has state 2 directly. The predecessor's prefix
has state 2, and its final exponent is odd c-1>=1; from state 2,
E sends to 4, EE fixes 4, and N sends 4 to 8. State 8 is rejecting,
but its positive value is not needed or asserted.

Induct in steps of two from M_0. The only child not already P has
a legal decrement of its last positive coordinate c-1 to c-2,
reaching the induction value 1. At c=2 this reaches the retained
trailing-zero base M_0. Hence that child is not 1. The complete
table contains zero and excludes one, proving G(M_c)=1.

The four decrement children have length four with distinct changed
coordinates. The four length-three children are distinguished by
their first coordinate (3 or 2), second coordinate (3 or 1), or
last coordinate c+2>=4 versus 2. Thus no collision occurs in the
whole domain, including c=2.

## 4. Complete mex for the even C row

For even c>=2 the five decrements, four adjacent merges, and final
deletion give the following ten distinct children:

| Operation | Complete child | Exclusion of value 1 |
|---|---|---|
| D1 | (1,1,1,2,c) | M12 merges its first two 1s to M_c=1 |
| D2 | (2,0,1,2,c) | P, state 2 |
| D3 | (2,1,0,2,c) | P, state 2 |
| D4 | (2,1,1,1,c) | P, state 2 |
| D5 | C_(c-1)=(2,1,1,2,c-1) | D5 replies to C_(c-2)=1 |
| M12 | (3,1,2,c) | P, state 2 |
| M23 | (2,2,2,c) | P, state 2 |
| M34 | (2,1,3,c) | P, state 2 |
| M45 | (2,1,1,c+2) | P, state 2 |
| Final deletion | (2,1,1,2) | P, state 2 |

For all seven nonconstant P rows, the prefix before the final
E block has state 5, and the exponent is c or c+2. The exact
state-5/EE/N identities in Section 3 prove all these P assertions
without sampling c. The fixed drop row has state 2 directly.

For completeness, D1's prefix has state 12; EE fixes state 12,
and N sends it to 9. The predecessor prefix has state 2, and
the odd final exponent gives state 8 as in Section 3. These
rejecting states do not assign positive values; the displayed
literal replies supply the needed exclusions of 1.

Induct on even c from the already accepted C_0=1. The D1 child
has the actual SG-1 reply M_c, already proved in Section 3,
with no reference to this C induction. The predecessor has a
legal last decrement to C_(c-2), including C_0 at c=2. Every
other child is P. The complete option set contains 0 and omits
1, so its mex is 1. This proves G(C_c)=1 in the entire domain.

The five decrement children have length five and are distinct
by changed coordinate. The five length-four children begin
respectively (3,1), (2,2), (2,1,3), or (2,1,1); within the last
prefix pair, c+2>=4 differs from the constant final 2. Thus
the table has no collisions even at c=2.

## 5. The odd J exclusion and verification scope

For odd d>=3, the final coordinate of J_d is positive and
d-1>=2 is even. Its D5 move is literally

$$(2,1,1,2,d)\longrightarrow(2,1,1,2,d-1)=C_{d-1}.$$

The target has value 1 by (1), so the parent cannot have value
1. This proves (2) without an exact value for J_d and without
any recurrence for the larger W_d or M12 parent.

The accompanying author script constructs only the named M_0,
M_c and C_c one-step tables; checks the exact affine collisions
and the displayed replies; and verifies fixed finite-state seeds
and EE fixed-point identities. It performs no SG evaluation,
recursive game expansion, parameter sweep, old program execution,
or CI run. Its output is author evidence, not independent review.
