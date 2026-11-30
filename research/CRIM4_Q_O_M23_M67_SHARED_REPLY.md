# Q: a shared middle-prefix value-two reply closes O-M23 and O-M67

**Mathematical manuscript.** Fixed accepted repository input:
`40ef6b9aef3663d4e1efbb1dd70541d7291ef0de`.
This is an author proof. Its acceptance requires separate independent
review and fresh verification, including its precisely bound new companion.

For every even integer c>=4, put

$$A_c=(1,2,0,0,c,1,1).$$

We prove

$$\boxed{G(A_c)=2\quad(c\ge4\text{ even}).}\tag{1}$$

For odd d>=3 the two actual children of
`O_d=(1,1,1,0,0,1,d,1,1)` then have literal value-two replies:

$$\begin{aligned}
P_d&=(1,2,0,0,1,d,1,1)
 \xrightarrow{M56} A_{d+1},\\
V_d&=(1,1,1,0,0,d+1,1,1)
 \xrightarrow{M23} A_{d+1}.
\end{aligned}\tag{2}$$

They are respectively O's local M23 and M67 children. Both therefore
avoid two. Each arrow in (2) is one legal move from the displayed source;
neither uses a two-edge path as if it were one reply.

The proof is direct on every c>=4. Its central row uses a separately
proved odd B family, whose least t=3 case uses an actual new fixed
L2 base. No value of A at c=2, no O equality, and no original-parent
equality is assumed. A second independently authored reply for V, if
accepted separately, is not a premise of this manuscript.

## 1. Exact inputs and dependency order

The composition rules are `CRIM4_COMPOSITION_GAME.md`, Sections 1-2:
decrement a positive coordinate, trimming only resulting leading zeros;
merge adjacent coordinates by their sum; or delete the final coordinate.
Internal and terminal zeros remain. All indices are local.

The following old statements are used at the pinned repository input.
Their exact domains, including every lower bound, are retained.

| Name | Exact statement and source |
|---|---|
| F2 | `CRIM4_Q_TERMINAL_TWO_SUPPORT.md`, Section 2, (6): G(1,0,0,c,1)=2 at every positive even c. |
| F1 | The same Section 2, (6): G(1,0,c,1)=1 at every positive even c. |
| R2 | `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, Part III Section 2, (2.3): G(1,0,0,c,0)=1 at every positive even c. |
| Mrow | Four Part I Section 6: G(2,0,0,t)=3 at positive odd t and 0 at positive even t. Only odd t=3 is needed positively below. |
| S2 rectangle | `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md`, Section 2.3, (2.3): G(1,1,t,0)=2 for odd t>=3. Used only at the actual fixed t=3. |
| EvenL | `CRIM4_Q_ORIGINAL_D4_REDUCTION.md`, Section 7: G(2,0,0,c,1)=1 for even c>=4. Its domain is not silently extended to 2. |
| Dold | `CRIM4_Q_SECOND_ZERO_LAST_REPLY.md`, Section 2, (2): G(2,0,0,t,1)=2 for odd t>=3. |
| Uold | Four Part I Section 4.1: G(3,0,c,1)=2 for even c>=2. |
| Wold | Four Part I Section 4.3: G(3,0,t,0,1)=2 for odd t>=3. |
| ThreeRow | `CRIM4_Q_THREE_TWO_ZERO_ROW.md`, (1): G(3,0,0,t)=2 for every positive odd t. |
| CF | Four Part I Section 7: G(1,1,0,0,c,1^q,0,1)=2 for even c>=4 and q>=0. Used only at q=0. |
| Mone | `CRIM4_Q_LEFT_ZERO_BOUNDARY.md`, Section 3, (4): G(1,2,0,t,1)=2 for odd t>=3. |

One separately frozen new premise is needed:
`CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md`, SHA-256

`e5a45d2d15167d7a0f9f2c43b22585b1f406eca9427b7a6f0f4a8c87ab70789e`.

Its hash was checked before reading. We import only its Section 2, (2):

$$G(T_{2,c})=1,\quad T_{2,c}=(1,0,0,c,2),
\qquad c\ge2\text{ even}.\tag{C}$$

The uses here have c>=4. The companion's other T3 result is not used.
Independent acceptance of (1) requires independent acceptance of (C).

The zero input is the literal 17-state DFA in
`crim4_family_automaton_check.py`, initial state 0, columns E,N,
accepting states {0,1,2,4,10,14,16}. The old program is not executed.
DFA rejection never assigns a positive nimber.

The dependency order is old inputs -> actual L2 -> L on even c>=2;
old DFA -> S and T; then L,S,T -> B_even; ThreeRow -> R_odd;
B_even,S,R_odd,Uold,Wold,Dold -> B_odd; then L,F2,C -> I,Q;
finally all these values and CF,Mone -> A -> (2).
There is no dependency on a value of O, V, P, or the original parent.

## 2. The actual fixed L2 base

Write L_c=(2,0,0,c,1). The old EvenL theorem applies only at even
c>=4. Here we prove the additional fixed position L2 separately.

The central child in L2 is

$$Z=(2,0,0,1,1)\cong(1,1,3,0).\tag{3}$$

Its bottom-to-top row lengths are (2,2,2,3,4). The conjugate's
bottom-to-top row lengths are (1,2,5,5), whose increments are
(1,1,3,0). Equivalently, the boundary words are `EENNNENEN` and
`ENENEEENN`; reversal followed by E/N exchange takes the first
to the second. Conjugation preserves G. The S2 rectangle input at
actual odd t=3 therefore gives G(Z)=2.

L2 has three positive decrements, four adjacent merges and drop:
eight operations and six different children.

| Operation(s) | Complete child | Why it is not one |
|---|---|---|
| D1 | (1,0,0,2,1) | Exactly 2 by F2(2) |
| D4 | (2,0,0,1,1) | Exactly 2 by the actual conjugation (3) |
| D5 | (2,0,0,2,0) | D1 reaches (1,0,0,2,0)=1 by R2(2) |
| M12,M23,M34 | (2,0,2,1) | D1 reaches (1,0,2,1)=1 by F1(2) |
| M45 | (2,0,0,3) | Exactly 3 by Mrow(3) |
| drop | (2,0,0,2) | P, value 0 |

The last word is `EENNNEEN` and its DFA state is 2. The complete
option set has zero and no one, so

$$\boxed{G(L_2)=1.}\tag{4}$$

Combining this fixed proof with the unchanged old c>=4 theorem gives

$$G(L_c)=1\quad\text{for every even }c\ge2.\tag{5}$$

This assembly is explicit: calls at 2 use (4); calls at 4 or higher
use the old theorem. It is not a claim that its old contract already
included 2.

## 3. Two short all-P supports

### 3.1 S_t=(3,0,0,t,1,0), every positive odd t

There are three positive decrements, five merges and drop: nine
operations, six distinct children.

| Operation(s) | Complete child | Value |
|---|---|---:|
| D1 | (2,0,0,t,1,0) | 0 |
| D4 | (3,0,0,t-1,1,0) | 0 |
| D5 | (3,0,0,t,0,0) | 0 |
| M12,M23,M34 | (3,0,t,1,0) | 0 |
| M45 | (3,0,0,t+1,0) | 0 |
| M56,drop | (3,0,0,t,1) | 0 |

Each zero is a full-domain DFA identity listed below. At t=1 the
D4 child is literally (3,0,0,0,1,0), retaining all three internal
zeros. Its variable E-run has exponent zero; the initial run state
is already EE-fixed. No trim or missing t=0 positive-value premise
is used. The complete mex is

$$\boxed{G(S_t)=1\quad(t\ge1\text{ odd}).}\tag{6}$$

### 3.2 T_c=(3,0,0,c,0,0), every positive even c

Its two positive decrements, five merges and drop give eight
operations and four distinct children.

| Operation(s) | Complete child | Value |
|---|---|---:|
| D1 | (2,0,0,c,0,0) | 0 |
| D4 | (3,0,0,c-1,0,0) | 0 |
| M12,M23,M34 | (3,0,c,0,0) | 0 |
| M45,M56,drop | (3,0,0,c,0) | 0 |

These are again all-P DFA identities, including c=2. Hence

$$\boxed{G(T_c)=1\quad(c\ge2\text{ even}).}\tag{7}$$

## 4. The even B family has value one, including B2

Let B_x=(3,0,0,x,1,1). For even c>=2 its four positive decrements,
five adjacent merges and drop give ten operations and eight children.

| Operation(s) | Complete child | Why it is not one |
|---|---|---|
| D1 | (2,0,0,c,1,1) | P, value 0 |
| D4 | (3,0,0,c-1,1,1) | D6 reaches S_(c-1)=1 by (6) |
| D5 | (3,0,0,c,0,1) | D6 reaches T_c=1 by (7) |
| D6 | (3,0,0,c,1,0) | P, value 0 |
| M12,M23,M34 | (3,0,c,1,1) | P, value 0 |
| M45 | (3,0,0,c+1,1) | P, value 0 |
| M56 | (3,0,0,c,2) | P, value 0 |
| drop | (3,0,0,c,1) | D1 reaches L_c=1 by (5) |

The three nonzero-classified children each have a legal value-one
reply; no positive value is assigned from their DFA states. At c=2
the reply calls are exactly S1, T2 and the separately proved L2.
Thus the table contains zero and excludes one, proving

$$\boxed{G(B_c)=1\quad(c\ge2\text{ even}).}\tag{8}$$

This proof does not use an odd B value.

## 5. The odd B family has value two

First put R_t=(3,0,0,t,2), odd t>=3. Its three positive decrements,
four merges and drop give eight operations and six children:

| Operation(s) | Complete child | Exact value |
|---|---|---:|
| D1 | (2,0,0,t,2) | 0 by DFA |
| D4 | (3,0,0,t-1,2) | 0 by DFA |
| D5 | (3,0,0,t,1) | 0 by DFA |
| M12,M23,M34 | (3,0,t,2) | 0 by DFA |
| M45 | (3,0,0,t+2) | 2 by ThreeRow |
| drop | (3,0,0,t) | 2 by ThreeRow |

Its entire option-value set is {0,2}, so

$$\boxed{G(R_t)=1\quad(t\ge3\text{ odd}).}\tag{9}$$

Now the complete table of B_t, odd t>=3, is:

| Operation(s) | Complete child | Why it is not two |
|---|---|---|
| D1 | (2,0,0,t,1,1) | Drop reaches Dold_t=(2,0,0,t,1)=2 |
| D4 | B_(t-1)=(3,0,0,t-1,1,1) | Exactly 1 by (8), including t-1=2 |
| D5 | (3,0,0,t,0,1) | M12 reaches Wold_t=(3,0,t,0,1)=2 |
| D6 | S_t=(3,0,0,t,1,0) | Exactly 1 by (6) |
| M12,M23,M34 | (3,0,t,1,1) | D4 reaches Wold_t=(3,0,t,0,1)=2 |
| M45 | (3,0,0,t+1,1) | M12 reaches Uold_(t+1)=(3,0,t+1,1)=2 |
| M56 | R_t=(3,0,0,t,2) | Exactly 1 by (9) |
| drop | (3,0,0,t,1) | P, value 0 |

All indices after the first column act on the child in that row.
In particular M12 merges the leading 3 with the following zero;
D4 in the shorter five-entry child decrements its first terminal 1.
The smallest t=3 uses B2 from (8), whose proof explicitly uses the
actual fixed L2 base. Wold is used at t>=3, Uold at even t+1>=4,
and Dold at t>=3. Every call is inside its exact domain.

There are zero and one options and no two option. Hence

$$\boxed{G(B_t)=2\quad(t\ge3\text{ odd}).}\tag{10}$$

The two B parity results are acyclic direct proofs: the even result
uses S,T,L only; the odd result then uses that established even result.
There is no implicit mutual induction or unproved B1.

## 6. Two even short value-two replies

From now on c>=4 is even.

### 6.1 I_c=(2,0,0,c,1,0)

Its three positive decrements, five merges and drop give nine
operations and six children.

| Operation(s) | Complete child | Why it is not two |
|---|---|---|
| D1 | (1,0,0,c,1,0) | Drop reaches F2(c)=(1,0,0,c,1)=2 |
| D4 | (2,0,0,c-1,1,0) | P, value 0 |
| D5 | (2,0,0,c,0,0) | P, value 0 |
| M12,M23,M34 | (2,0,c,1,0) | P, value 0 |
| M45 | (2,0,0,c+1,0) | P, value 0 |
| M56,drop | L_c=(2,0,0,c,1) | Exactly 1 by old EvenL |

Zero and one occur and every child avoids two. Therefore

$$\boxed{G(I_c)=2\quad(c\ge4\text{ even}).}\tag{11}$$

### 6.2 Q_c=(2,0,0,c,2)

Its three positive decrements, four merges and drop give eight
operations and six children.

| Operation(s) | Complete child | Exact value |
|---|---|---:|
| D1 | T2_c=(1,0,0,c,2) | 1 by the bound new companion (C) |
| D4 | (2,0,0,c-1,2) | 0 by DFA |
| D5 | L_c=(2,0,0,c,1) | 1 by old EvenL |
| M12,M23,M34 | (2,0,c,2) | 0 by DFA |
| M45 | (2,0,0,c+2) | 0 by DFA |
| drop | (2,0,0,c) | 0 by DFA |

The complete option-value set is {0,1}. Consequently

$$\boxed{G(Q_c)=2\quad(c\ge4\text{ even}).}\tag{12}$$

No claim at c=2 is needed for (11) or (12).

## 7. Complete A mex and the two original O exclusions

A_c=(1,2,0,0,c,1,1) has five positive decrements, six merges and
drop: twelve operations and ten distinct children.

| Operation(s) | Complete child | Why it is not two |
|---|---|---|
| D1, with leading trim | (2,0,0,c,1,1) | P, value 0 |
| D2 | (1,1,0,0,c,1,1) | D6 reaches CF_c=(1,1,0,0,c,0,1)=2 |
| D5 | (1,2,0,0,c-1,1,1) | M12 reaches B_(c-1)=2 by (10) |
| D6 | (1,2,0,0,c,0,1) | D2 reaches CF_c=(1,1,0,0,c,0,1)=2 |
| D7 | (1,2,0,0,c,1,0) | D1 and leading trim reaches I_c=2 by (11) |
| M12 | B_c=(3,0,0,c,1,1) | Exactly 1 by (8) |
| M23,M34,M45 | (1,2,0,c,1,1) | M45 reaches Mone_(c+1)=(1,2,0,c+1,1)=2 |
| M56 | (1,2,0,0,c+1,1) | D1 and leading trim reaches Dold_(c+1)=(2,0,0,c+1,1)=2 |
| M67 | (1,2,0,0,c,2) | D1 and leading trim reaches Q_c=2 by (12) |
| drop | (1,2,0,0,c,1) | P, value 0 |

The central reply has odd c-1>=3; at c=4 it reaches B3, fully
covered by the actual L2 -> B2 -> B3 chain. CF uses even c>=4,
q=0. The two c+1 odd calls have c+1>=5. The I,Q calls use even
c>=4. Thus no parameter extension or missing endpoint is hidden.

This is the entire option set. It contains zero and one and omits
two. The mex proves (1).

Finally the original O-M23 child P_d has its fifth coordinate 1
adjacent to its sixth coordinate d. Merging those coordinates gives
exactly A_(d+1). The original O-M67 child V_d has second and third
coordinates both 1. Merging them gives the same A_(d+1). Because
d>=3 is odd, d+1>=4 is in (1)'s proved even domain. This proves

$$\boxed{G(P_d)\ne2,\quad G(V_d)\ne2
\quad(d\ge3\text{ odd}).}\tag{13}$$

Starting from the accepted six noncentral O conditions, these two
closures leave D2,D8,M12,M89. For a general fixed d the central
condition remains separate; at d=3 it has the known actual O1=2
reply, and for larger d the smaller-O induction premise is still
required. O=2, original D4, the original parent, general Q=3 and the
staircase formula remain unproved. Original-parent counts remain
13/18 for odd d>=5 and 12/18 at d=3.

## 8. Whole-domain proof objects and exact source bindings

Every variable table has a single affine parameter x. Its canonical
word is u E^(x+b) v. On its stated parity domain x=m+2n, n>=0,
the appendix gives q=delta(0,u), r=delta(q,E^(m+b)), the exact
identity delta(r,EE)=r, and s=delta(r,v). This proves every asserted
zero uniformly over the entire domain. In S's t=1 central row the
seed exponent is zero and r is already EE-fixed. Fixed L2 words
are evaluated directly. Positive values come only from the complete
mex arguments, actual conjugation, exact inputs, and legal replies.

The operation lists include every positive decrement, adjacent merge
and final deletion. Full resulting tuples, with leading trim only,
determine the displayed duplicate classes. Pairwise equality of all
distinct affine rows is solved exactly and intersected with each
whole stated parity domain. No numerical parameter sweep or sampled
SG values are used. In particular the t=1 and c=2 boundaries do not
create an extra collision.

The author bookkeeping records the fixed input, source and companion
hashes, complete tables, exact DFA profiles, collision equations,
actual replies, domain calls and the fixed conjugation. It is author
evidence, not an independent acceptance verdict. No SG evaluator,
recursive game tree, old mathematical checker or CI is executed.

### Source byte bindings

| Repository path | SHA-256 |
|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `research/CRIM4_Q_TERMINAL_TWO_SUPPORT.md` | `63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f` |
| `research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |
| `research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md` | `4d6772fd03b26fefc29dfd0e04d8a343071adc7e9c65780b1f1e4c74e1a6c7f8` |
| `research/CRIM4_Q_SECOND_ZERO_LAST_REPLY.md` | `ddf2afbdeaa7e46d7b9857f3cd4090049257addda81679b63dd938c957a3b2bd` |
| `research/CRIM4_Q_THREE_TWO_ZERO_ROW.md` | `220a1035590dbbceccd2982e535a727a2b5aeed763586dece1ed5cddc0e27d73` |
| `research/CRIM4_Q_LEFT_ZERO_BOUNDARY.md` | `417344d8f75247e482a913956c3d56c17e33676c11dea08e7f4e96267041130c` |

### Complete canonical-word profiles

Each variable table uses x=minimum+2n with n>=0. Every EE image
below equals its displayed seed state. The six L2 rows are fixed words.

#### L2

| Operations | Fixed canonical word | Final state |
|---|---|---:|
| D1 | `ENNNEENEN` | 12 |
| D4 | `EENNNENEN` | 5 |
| D5 | `EENNNEENN` | 5 |
| M12,M23,M34 | `EENNEENEN` | 5 |
| M45 | `EENNNEEEN` | 5 |
| drop | `EENNNEEN` | 2 |

#### S

Domain: x=1+2n.

| Operations | u | q | Seed exponent | r | EE image | v | Final state |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `EENNN` | 5 | 1 | 8 | 8 | `NENN` | 2 |
| D4 | `EEENNN` | 2 | 0 | 2 | 2 | `NENN` | 2 |
| D5 | `EEENNN` | 2 | 1 | 4 | 4 | `NNN` | 2 |
| M12,M23,M34 | `EEENN` | 5 | 1 | 8 | 8 | `NENN` | 2 |
| M45 | `EEENNN` | 2 | 2 | 2 | 2 | `NN` | 2 |
| M56,drop | `EEENNN` | 2 | 1 | 4 | 4 | `NEN` | 2 |

#### T

Domain: x=2+2n.

| Operations | u | q | Seed exponent | r | EE image | v | Final state |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `EENNN` | 5 | 2 | 5 | 5 | `NNN` | 2 |
| D4 | `EEENNN` | 2 | 1 | 4 | 4 | `NNN` | 2 |
| M12,M23,M34 | `EEENN` | 5 | 2 | 5 | 5 | `NNN` | 2 |
| M45,M56,drop | `EEENNN` | 2 | 2 | 2 | 2 | `NN` | 2 |

#### B_even

Domain: x=2+2n.

| Operations | u | q | Seed exponent | r | EE image | v | Final state |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `EENNN` | 5 | 2 | 5 | 5 | `NENEN` | 2 |
| D4 | `EEENNN` | 2 | 1 | 4 | 4 | `NENEN` | 8 |
| D5 | `EEENNN` | 2 | 2 | 2 | 2 | `NNEN` | 8 |
| D6 | `EEENNN` | 2 | 2 | 2 | 2 | `NENN` | 2 |
| M12,M23,M34 | `EEENN` | 5 | 2 | 5 | 5 | `NENEN` | 2 |
| M45 | `EEENNN` | 2 | 3 | 4 | 4 | `NEN` | 2 |
| M56 | `EEENNN` | 2 | 2 | 2 | 2 | `NEEN` | 2 |
| drop | `EEENNN` | 2 | 2 | 2 | 2 | `NEN` | 5 |

#### R_odd

Domain: x=3+2n.

| Operations | u | q | Seed exponent | r | EE image | v | Final state |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `EENNN` | 5 | 3 | 8 | 8 | `NEEN` | 2 |
| D4 | `EEENNN` | 2 | 2 | 2 | 2 | `NEEN` | 2 |
| D5 | `EEENNN` | 2 | 3 | 4 | 4 | `NEN` | 2 |
| M12,M23,M34 | `EEENN` | 5 | 3 | 8 | 8 | `NEEN` | 2 |
| M45 | `EEENNN` | 2 | 5 | 4 | 4 | `N` | 8 |
| drop | `EEENNN` | 2 | 3 | 4 | 4 | `N` | 8 |

#### B_odd

Domain: x=3+2n.

| Operations | u | q | Seed exponent | r | EE image | v | Final state |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `EENNN` | 5 | 3 | 8 | 8 | `NENEN` | 5 |
| D4 | `EEENNN` | 2 | 2 | 2 | 2 | `NENEN` | 5 |
| D5 | `EEENNN` | 2 | 3 | 4 | 4 | `NNEN` | 5 |
| D6 | `EEENNN` | 2 | 3 | 4 | 4 | `NENN` | 5 |
| M12,M23,M34 | `EEENN` | 5 | 3 | 8 | 8 | `NENEN` | 5 |
| M45 | `EEENNN` | 2 | 4 | 2 | 2 | `NEN` | 5 |
| M56 | `EEENNN` | 2 | 3 | 4 | 4 | `NEEN` | 5 |
| drop | `EEENNN` | 2 | 3 | 4 | 4 | `NEN` | 2 |

#### I

Domain: x=4+2n.

| Operations | u | q | Seed exponent | r | EE image | v | Final state |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `ENNN` | 3 | 4 | 9 | 9 | `NENN` | 9 |
| D4 | `EENNN` | 5 | 3 | 8 | 8 | `NENN` | 2 |
| D5 | `EENNN` | 5 | 4 | 5 | 5 | `NNN` | 2 |
| M12,M23,M34 | `EENN` | 2 | 4 | 2 | 2 | `NENN` | 2 |
| M45 | `EENNN` | 5 | 5 | 8 | 8 | `NN` | 2 |
| M56,drop | `EENNN` | 5 | 4 | 5 | 5 | `NEN` | 8 |

#### Q

Domain: x=4+2n.

| Operations | u | q | Seed exponent | r | EE image | v | Final state |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `ENNN` | 3 | 4 | 9 | 9 | `NEEN` | 9 |
| D4 | `EENNN` | 5 | 3 | 8 | 8 | `NEEN` | 2 |
| D5 | `EENNN` | 5 | 4 | 5 | 5 | `NEN` | 8 |
| M12,M23,M34 | `EENN` | 2 | 4 | 2 | 2 | `NEEN` | 2 |
| M45 | `EENNN` | 5 | 6 | 5 | 5 | `N` | 2 |
| drop | `EENNN` | 5 | 4 | 5 | 5 | `N` | 2 |

#### A

Domain: x=4+2n.

| Operations | u | q | Seed exponent | r | EE image | v | Final state |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `EENNN` | 5 | 4 | 5 | 5 | `NENEN` | 2 |
| D2 | `ENENNN` | 10 | 4 | 2 | 2 | `NENEN` | 5 |
| D5 | `ENEENNN` | 12 | 3 | 15 | 15 | `NENEN` | 12 |
| D6 | `ENEENNN` | 12 | 4 | 12 | 12 | `NNEN` | 12 |
| D7 | `ENEENNN` | 12 | 4 | 12 | 12 | `NENN` | 12 |
| M12 | `EEENNN` | 2 | 4 | 2 | 2 | `NENEN` | 5 |
| M23,M34,M45 | `ENEENN` | 9 | 4 | 9 | 9 | `NENEN` | 12 |
| M56 | `ENEENNN` | 12 | 5 | 15 | 15 | `NEN` | 12 |
| M67 | `ENEENNN` | 12 | 4 | 12 | 12 | `NEEN` | 12 |
| drop | `ENEENNN` | 12 | 4 | 12 | 12 | `NEN` | 14 |

### Author proof-object accounting

The nine complete table instances contain 82 raw operations and 60
distinct rows summed within their respective tables. Exact equality
checks cover 182 row pairs, including the fixed L2 table. There are
21 context-specific literal-edge checks, 23 whole-domain parameter
inclusions, and one actual fixed conjugation. These count symbolic
proof objects, not sampled parameters, independent tests or globally
unique game positions. The independent review must check the mathematical
contracts and complete mex arguments, not infer acceptance from these
author counts.
