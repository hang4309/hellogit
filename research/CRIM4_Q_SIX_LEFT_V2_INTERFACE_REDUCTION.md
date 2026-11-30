# Q: the last internal merge and the unresolved preceding merge at six left ones

**Status:** the accepted auxiliary results and complete conditional table remain unchanged below. The local L_d means L^{M45}_d=(1,1,1,2,1,d,1), not either proved M12/M34 family. External [#16](https://github.com/hang4309/open-math-research/issues/16) reports G(L_d)=5 at d=3,5,7,9; these finite SG values were not independently recomputed here. The universal L_d=2 terminal-reply goal is retired, and its old unresolved no-two conditions are not a current work plan. Original M45 remains open. See [Q Section 30](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#30-o-has-a-proved-one-valued-reply-the-reported-false-routes-are-retired-1-december-2026) and the [original review](../audit/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REVIEW.md). The frozen mathematical body is preserved.

**Fixed repository input:** `5275716774783ba7434176e07e4f6d64d6062fac`.
**Domain:** odd d>=3. All operation indices below are local to the displayed parent.

## 1. One direct existing-input application

For P_d=X_d(6,2)=(1^6,d,1,1), its M56 child is

$$V_d=(1,1,1,1,2,d,1,1).$$

Merging V_d's coordinates 5 and 6 gives

$$V_d\longrightarrow(1^4,d+2,1,1)=X_{d+2}(4,2).$$

The target has SG 2 by the fixed four-left n=2 theorem. Its parameter
d+2 is odd and at least 5, inside both the older d>=5 theorem and its
later d>=3 endpoint extension. Thus G(V_d)!=2 for all odd d>=3.
No new mex or exact value of V_d is needed.

## 2. A complete conditional table for the M45 terminal reply

The preceding parent merge is

$$U_d=(1,1,1,2,1,d,1,1).$$

Its final deletion reaches the newly named candidate

$$L_d=(1,1,1,2,1,d,1).$$

If G(L_d)=2 were proved, U_d would avoid 2. The following is a complete
one-step reduction of that candidate; it does not claim the required value.

Every coordinate of L_d is positive. There are seven decrements, six
adjacent merges, and one final deletion, producing fourteen different
children for every odd d>=3.

| Operation | Child | Fixed DFA final state | Established information |
|---|---|---:|---|
| D1 and trim | (1,1,2,1,d,1) | 5 | N; exact value and exclusion of 2 remain open |
| D2 | (1,0,1,2,1,d,1) | 8 | N; exclusion of 2 remains open |
| D3 | (1,1,0,2,1,d,1) | 14 | P, hence 0 |
| D4 | (1,1,1,1,1,d,1)=X_d(5,1) | 9 | N; exclusion of 2 remains open |
| D5 | (1,1,1,2,0,d,1) | 9 | N; exclusion of 2 remains open |
| D6 | (1,1,1,2,1,d-1,1) | 14 | P, hence 0, including d=3 |
| D7 | (1,1,1,2,1,d,0) | 9 | N; exclusion of 2 remains open |
| M12 | (2,1,2,1,d,1) | 8 | N; exclusion of 2 remains open |
| M23 | (1,2,2,1,d,1) | 14 | P, hence 0 |
| M34 | (1,1,3,1,d,1) | 2 | P, hence 0 |
| M45 | (1,1,1,3,d,1) | 14 | P, hence 0 |
| M56 | (1,1,1,2,d+1,1) | 14 | P, hence 0 |
| M67 | (1,1,1,2,1,d+1) | 9 | At least 3 by the three replies below |
| Drop final 1 | (1,1,1,2,1,d) | 12 | Drop d to E_2=(1,1,1,2,1), SG 2 by Interface |

For M67 put c=d+1, a positive even parameter at least 4. Its three
single-move witnesses are:

| Operation on (1,1,1,2,1,c) | Result | Value and source |
|---|---|---|
| Decrement first 1 and trim | (1,1,2,1,c) | 0, Evenrow Section 3's fixed DFA row |
| Merge coordinates 3 and 4 | (1,1,3,1,c) | 1, Evenrow Section 3, all even c>=0 |
| Delete c | (1,1,1,2,1)=E_2 | 2, Interface theorem at c=2 |

Consequently M67 is neither 1 nor 2. The last row of the main table
also avoids 2, but its exact value is not assigned.

Thus six P children and two additional exclusions settle eight of the
fourteen no-two rows. Precisely D1, D2, D4, D5, D7 and M12 still need
exclusions of 2. A value-one option also still needs proof. It would
have to lie among those six rows or the final-deletion row: the six P
rows are zero, and M67 is at least 3.

Equivalently, the complete table proves

$$G(L_d)=2$$

if and only if all six unresolved rows avoid 2 and at least one of
those six rows or the final-deletion row has value 1. This is an exact
conditional mex criterion, not a proof that either condition holds.
In particular X_d(5,1) is not assigned value 1 merely because it is N.

## 3. Uniform zero certificates and collision check

A variable child is written as prefix, then d+b, then suffix. If s is
the fixed DFA state after the prefix, the following table gives its
state t after E^(3+b), together with the literal remaining suffix.
In every row E^2 fixes t. Therefore the same result holds for every
odd d>=3, using d=3+2k and a fixed-point identity, not a parameter sweep.

| Operation | Prefix state s | b | t after E^(3+b) | Remaining suffix | Final state |
|---|---:|---:|---:|---|---:|
| D1 | 5 | 0 | 8 | NEN | 5 |
| D2 | 8 | 0 | 5 | NEN | 8 |
| D3 | 14 | 0 | 16 | NEN | 14 |
| D4 | 3 | 0 | 11 | NEN | 9 |
| D5 | 9 | 0 | 11 | NEN | 9 |
| D6 | 12 | -1 | 12 | NEN | 14 |
| D7 | 12 | 0 | 15 | NN | 9 |
| M12 | 8 | 0 | 5 | NEN | 8 |
| M23 | 14 | 0 | 16 | NEN | 14 |
| M34 | 2 | 0 | 4 | NEN | 2 |
| M45 | 14 | 0 | 16 | NEN | 14 |
| M56 | 12 | 1 | 12 | NEN | 14 |
| M67 | 12 | 1 | 12 | N | 9 |
| Drop | 12 | 0 | 15 | N | 12 |

The accepting states are the fixed source set {0,1,2,4,10,14,16}.
The table uses them only for P/N classification. No rejecting state
is translated into a particular positive nimber.

For distinctness, D2--D7 have seven coordinates. D2, D3, D5 and D7
have zeros in distinct locations. D4 and D6 have no zero: their fourth
coordinates are respectively 1 and 2, so they also differ. The variable
coordinate in D6 is d-1>=2, including the endpoint d=3.
D1 and all merge/deletion children have six coordinates. D1 starts
(1,1,2,1); M12/M23 start (2,1)/(1,2), M34 has a 3 at coordinate 3,
and M45 has a 3 at coordinate 4. M56 starts (1,1,1,2) and has
a final 1; D1 starts (1,1,2,1). M67 and final deletion both start
(1,1,1,2,1), with final coordinates d+1 and d respectively.
No odd d>=3 can make any listed pair coincide. The accompanying
new checker also solves the affine coordinate equalities directly.

## 4. A failed terminal-two lifting shortcut

The alternative reply merging U_d's two final ones reaches

$$H_d=(1,1,1,2,1,d,2)=(1,1)\diamond W_d,
\qquad W_d=(1,2,1,d,2).$$

The fixed Terminal-two theorem proves G(W_d)=2 for odd d>=3.
However the S2 prefix reply lemma requires the same target value for
both W_d and W_d^(+2). The latter is

$$W_d^{(+2)}=(3,2,1,d,2),$$

which is P, not SG 2. Indeed its prefix (3,2,1) reaches DFA state 5;
E^3 reaches state 8, which E^2 fixes; the suffix NEEN reaches state 2.
Thus this uniform DFA certificate gives G(W_d^(+2))=0.
The sufficient hypotheses of that particular prefix lemma fail.
This refutes only that attempted certificate, not G(H_d)=2 itself.
No exact value of H_d is assigned here.

## 5. Source binding and scope

The source files below were read at the fixed checkpoint. The checker
reads only the literal DELTA and ACCEPTING assignments via ast.literal_eval
from the old DFA transcription; it does not import or execute that script.
It uses new named symbolic one-step tables, literal reply checks, affine
collision equations, and finite fixed-point transitions. It performs no
SG evaluation, game-tree expansion, parameter sweep, or old test rerun.

| Fixed source file | SHA-256 |
|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/crim4_q_child_automaton_check.py` | `e47d9dd2e1ea8b844c1c2bebb1f2f7e8cd7ff1b77d70fced4a0b3f2f37829431` |
| `research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md` | `39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126` |
| `research/CRIM4_Q_FOUR_LEFT_BASE_D3.md` | `d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd` |
| `research/CRIM4_Q_SIX_LEFT_EVEN_ROW.md` | `6308267004d537603b81069b3118a760d622118e11293bfaf4f9217935ca401e` |
| `research/CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md` | `2da770257b61926ac3518d2f1a475204778395ef75dd502443b0885d4c69e33f` |
| `research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |

Dependencies are fixed four-left n=2 for the parent M56 application;
fixed Interface E2 and Evenrow S_c for the two L exclusions; and the fixed
DFA solely for zero/nonzero status. Neither X_d(6,2), M45, nor L_d is used
as a premise. M56 is closed, while M45 and its proposed L reply remain open.
