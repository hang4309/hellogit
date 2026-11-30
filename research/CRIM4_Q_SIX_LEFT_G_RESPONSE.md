# Q: one G row closes the D6 and M12 exclusions

**Status:** independently reviewed proof, relative to the fixed inputs.
See the [review record](../audit/CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_REVIEW.md) for the separate Reviewer and
fresh-context Verifier evidence. Review requirements in the preserved
author text below have been met for this note's stated scope.
Frozen input hashes identify the archived author objects, before these
publication-only status edits. The combined current conclusion is in
[the odd-boundary assembly](CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_CLOSURE.md).
**Fixed accepted-input checkpoint:**
`f03275461ca53370cce7fc7686566c8dbeb6a59d`.

Define

$$\mathcal G_t=(2,1,1,1,0,t).$$

We first prove the independent even-row helper and then the needed odd row:

$$\boxed{
G(\mathcal G_c)=1\quad(c\ge0\text{ even}),\qquad
G(\mathcal G_d)=2\quad(d\ge3\text{ odd}).
}\tag{1}$$

For every odd d>=3 this supplies the two actual SG-2 replies

$$
\begin{aligned}
(2,1,1,1,1,d)&\longrightarrow\mathcal G_d
&&\text{by decrementing its fifth coordinate},\\
(1,1,1,1,1,0,d)&\longrightarrow\mathcal G_d
&&\text{by merging its first two ones}.
\end{aligned}
\tag{2}
$$

At d=5 these are respectively the M12 and D6 children of the current
parent X5(6,0). Thus both children avoid 2. No other parent exclusion
or exact parent value is asserted by this note.

## 1. Inputs and absence of a dependency cycle

Use the composition rules at the fixed checkpoint: decrement a positive
increment with leading-zero trimming, merge an adjacent pair, or delete
the final increment. Trailing zeros are retained.

Write **Old** for
[positive auxiliary lemmas](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md) and
**Even** for [the six-left even-row proof](CRIM4_Q_SIX_LEFT_EVEN_ROW.md).

| Exact input | Source and domain |
|---|---|
| G(3,1,1,1,0)=1 | Old Lemma 2 at odd spike 3 and odd tail length 3 |
| Conjugation invariance | Old Section 3.2; reverse the canonical word and exchange E/N |
| G(U_c)=1, U_c=(2,1,1,0,c) | Even equation (2), all even c>=0 |
| Protected-end P rule | Old Lemma 1: initial EE, terminal NN, even canonical length |
| Exact P/N table | The adopted fixed 17-state DFA, used for zero/nonzero only |
| G(U_d)=2, odd d>=3 | [Separate odd-U proof](CRIM4_Q_SIX_LEFT_ODD_U_SUPPORT.md), equation (1), a new input requiring review with this note |

The original odd-U input was frozen with SHA-256
`9df81e1ade317b1b4428f3e91189b14a7f9f887243619ee793cf7937a7734f83`.
It uses the separately frozen L_d=(3,0,0,d) proof with SHA-256
`7f23122e5a63bbf1912bac215626574de2936a380dbaa0f7e4533b6a5c53f7c4`.
The L proof depends only on fixed old elementary values; the odd-U proof
uses L and fixed even U, not the G family or any unresolved parent value.

The even half of (1) below does not use odd U. Its inputs are only Old
and the fixed even-U theorem. The odd half uses the completed even-G
half and the separate odd-U theorem. In particular, no forward claim
about G_d is used to exclude 1 from an odd predecessor in the even
induction. That exclusion has an actual reply to a smaller even G.

## 2. The even G row has value 1

The actual c=0 base is

$$\mathcal G_0=(2,1,1,1,0,0).$$

Its conjugate is exactly (3,1,1,1,0), so G(G0)=1 by Old Lemma 2.
For clarity, its bottom-to-top row lengths are (2,3,4,5,5,5);
transposing gives bottom-to-top lengths (3,4,5,6,6), hence increments
(3,1,1,1,0). This is an accepted old SG-1 value, not an odd-G premise.

For every positive even c, G_c has five positive decrements, five
adjacent merges and final deletion. Only M45 and M56 coincide,
giving ten distinct children:

| Operation(s) | Child | DFA state | Exclusion of SG 1 |
|---|---|---:|---|
| D1 | (1,1,1,1,0,c) | 9 | Merge its first two 1s to fixed U_c=1 |
| D2 | (2,0,1,1,0,c) | 2 | P |
| D3 | (2,1,0,1,0,c) | 2 | P |
| D4 | (2,1,1,0,0,c) | 2 | P |
| D6 | (2,1,1,1,0,c-1)=G_(c-1) | 8 | Decrement its last coordinate again to G_(c-2)=1 |
| M12 | (3,1,1,0,c) | 2 | P |
| M23 | (2,2,1,0,c) | 2 | P |
| M34 | (2,1,2,0,c) | 2 | P |
| M45 or M56 | (2,1,1,1,c) | 2 | P |
| Delete c | (2,1,1,1,0) | 2 | P |

Induct on even c in steps of two, from c=0. In the central row,
c-1 is positive and the second decrement is legal. At c=2 its
target is exactly the base G0. At every larger even parameter it
is the already proved smaller even G.

The table contains eight P children and two children with actual
SG-1 replies. Thus zero is present and one absent in the complete
option set, proving the even half of (1).

The state assertions are all-parameter statements. Write c=2+2h,
h>=0. After each constant prefix and the least E block, the state
before the final N is respectively 12 for D1, 4 for D6 and 5 for
each variable P row. Each of 12,4,5 is fixed by EE, and final N
sends them respectively to 9,8,2. The constant drop has state 2.
No parameter samples or positive values from DFA rejection are used.

## 3. The odd G row has value 2

Now let d>=3 be odd. The same complete ten-child table has the
following actual no-two replies. Every reply in the last column
goes to the single established position U_d=(2,1,1,0,d)=2.

| Operation(s) | Child | Exact value or single SG-2 reply |
|---|---|---|
| D1 | (1,1,1,1,0,d) | Merge its first two 1s to U_d |
| D2 | (2,0,1,1,0,d) | Merge its first 2 with the following zero to U_d |
| D3 | (2,1,0,1,0,d) | Merge its third-coordinate zero with its following 1 to U_d |
| D4 | (2,1,1,0,0,d) | Merge its adjacent zeros to U_d |
| D6 | (2,1,1,1,0,d-1)=G_(d-1) | 1 by Section 2 |
| M12 | (3,1,1,0,d) | Decrement initial 3 to 2, reaching U_d |
| M23 | (2,2,1,0,d) | Decrement second-coordinate 2 to 1, reaching U_d |
| M34 | (2,1,2,0,d) | Decrement third-coordinate 2 to 1, reaching U_d |
| M45 or M56 | (2,1,1,1,d) | Decrement its fourth coordinate 1 to zero, reaching U_d |
| Delete d | (2,1,1,1,0) | 0 by protected ends: initial EE, terminal NN, length 10 |

All eight reply rows have an actual SG-2 option and therefore cannot
themselves have SG 2. The central child has value 1 and the terminal
child value 0. Consequently the option set contains both 0 and 1
and omits 2, proving the odd half of (1).

At d=3 the only even-G call is G2, already included in Section 2.
Every U call is exactly U3, which is inside the separate odd-U
theorem's d>=3 domain. No call to U1, G1 as an assigned value, or
an odd-spike theorem with lower bound 5 is needed.

## 4. Complete coverage and distinctness

For either positive parameter domain, the parent has six coordinates,
only its fifth coordinate is zero, and all other coordinates are
positive. Hence the eleven operations listed in Sections 2 and 3
are exhaustive. M45 and M56 both remove that zero and are identical.

Among the length-six decrement children, D1 begins with 1, D2,D3,D4
create zeros at different earlier coordinates, and D6 changes only
the positive final coordinate. There is no extra collision even at
c=2 or d=3. The distinct merge children have length five and
different first increments or placements of the new 2. The drop
child ends in 0, whereas every merge child ends in the positive
unchanged parameter. Thus the exact distinct count is ten throughout.

## 5. Two parent replies and exact scope

For odd d>=3, the parent M12 type (2,1,1,1,1,d) may decrement its
penultimate 1 to produce G_d. The parent D6 type (1,1,1,1,1,0,d)
may merge its first two 1s to produce the same G_d. These are
literal one-step moves in the fixed composition rules.

By (1), both parent children therefore avoid SG 2. This proves the
two exclusions (2), including the selected parameter d=5.

The fixed current ledger has six unclosed no-two rows. This note
closes exactly D6 and M12. Any B-row result, D5/M23 result or M34
result is a separate proof object and is not assumed here. The
coordinator must update the combined ledger only after their own
independent reviews. This note makes no exact parent-X5 claim and
does not establish general Q or the staircase conclusion.

## 6. Fixed source hashes and review boundary

| Fixed source at f032754 | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md | 9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415 |
| research/CRIM4_Q_SIX_LEFT_EVEN_ROW.md | 6308267004d537603b81069b3118a760d622118e11293bfaf4f9217935ca401e |
| research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md | 262aca0b10dd9f98d0c13ede41ebd13c4a9ae2ba1e50c91d48007b6afb754fbb |
| research/crim4_family_automaton_check.py, literal data only | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |

The new-U and new-L draft hashes in Section 1 bind additional
unpromoted inputs. They and the present frozen proof require separate
independent review. The source dependency order is old inputs to
even G, and old inputs to L to odd U, followed by odd G and the
two parent exclusions.

No SG evaluator, SG recursion, exploratory game-tree search, numerical
parameter sweep, old program/test/certificate execution or CI run is
used. Existing positive theorems are reused without re-proving them;
the old automaton program is only a source of literal transition data.
