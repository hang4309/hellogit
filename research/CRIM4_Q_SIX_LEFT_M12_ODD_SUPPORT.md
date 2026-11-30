# Q: an odd terminal row supplies the M12 exclusion

**Status:** independently reviewed for the stated domains. See the
[M12 review record](../audit/CRIM4_Q_M12_REVIEW.md) for the separate
Reviewer and fresh-context Verifier evidence. Review requirements
in the preserved author body below have been met for this scope.
**Fixed accepted-input checkpoint:**
`e3bf7bd655826ed87601ad3cf81e2b456bc33f2b`.

For every odd integer d>=3 define

$$W_d=(2,1,1,1,1,d),\quad T_d=(2,1,1,1,1,d,1),\quad
L_d=(2,1,1,1,1,d,1,1).$$

The new support equality is

$$\boxed{G(W_d)=1\qquad(d\ge3\text{ odd}).}\tag{1}$$

It gives the user's requested actual reply: deleting T_d's final 1
reaches W_d. Thus G(T_d)!=1. The previously accepted first-merge
reduction then gives

$$\boxed{G(L_d)=1\qquad(d\ge3\text{ odd}).}\tag{2}$$

L_d is the original M12 child of X_d(6,2), so this closes that
child's exclusion of SG 2. No exact value of T_d, X_d(6,2),
general Q or the staircase is asserted. In particular the disproved
candidate I_d=(1^5,d,1)=1 is not a premise.

## 1. Exact inputs and separate new support

All fixed sources below are read at the stated checkpoint. D_i and
M_ij always refer to local coordinates of the displayed position;
M_ij has j=i+1. A decrement of the first coordinate is followed by
leading-zero trimming. Internal and trailing zeros are retained.
Meld, where used by an old theorem, is boundary-word concatenation,
not a disjunctive sum.

| Fixed input | Exact source and domain actually used |
|---|---|
| Composition moves and canonicalization | `CRIM4_COMPOSITION_GAME.md`, Sections 1-2 |
| Static zero classification | The adopted 17-state P/N automaton; only its literal data are read from `crim4_family_automaton_check.py` |
| G(2,1,0,1,1,0)=1 | `CRIM4_Q_SIX_LEFT_EVEN_BASE.md`, equation (2), helper A |
| G(V_c)=1, V_c=(2,0,1,1,c) | `CRIM4_Q_SIX_LEFT_EVEN_ROW.md`, equation (2), all even c>=0; used here at c>=2 |
| G(R_c)=1, R_c=(3,1,1,1,c) | The same equation (2), all even c>=0; used at c=d-1>=2 |
| G(Gcal_c)=1, Gcal_c=(2,1,1,1,0,c) | `CRIM4_Q_SIX_LEFT_G_RESPONSE.md`, equation (1), all even c>=0; used at c=d-1>=2 |
| G(Ycal_d)=1, Ycal_d=(2,2,1,0,d) | `CRIM4_Q_SIX_LEFT_MIDDLE_ONE_SUPPORT.md`, equation (1), odd d>=3 |
| G(2,1,1,1,1)>=3 | `CRIM4_Q_SIX_LEFT_TERMINAL_OBSTRUCTION.md`, Section 4, the explicit P0 three-witness bound |
| G(L_d)=1 iff G(T_d)!=1 | `CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md`, equation (1), odd d>=3 |

The sole separate new input is the narrow even-row support

$$G(C_c)=1,\qquad C_c=(2,1,1,2,c),\qquad c\ge0\text{ even}.\tag{C}$$

Its separate source is
[CRIM4_Q_M12_EVEN_TERMINAL_SUPPORT.md](CRIM4_Q_M12_EVEN_TERMINAL_SUPPORT.md),
frozen author SHA-256
`6047b19b2715336034040bc99fff6516266c0dcef9e43e03f6d9119320d025c3`.
That hash was matched before reading the proof. It proves the short
row M_c=(2,1,2,c) first, then C_c, using their actual c=0 positions
and decreasing c by two. It uses none of W_d, T_d, L_d or the
A_c family below. Both new proofs require independent review.
Conversely Section 2 below does not use (C). Section 3 uses (C)
only at c=d-1>=2 in its M45 row. Neither author proof assigns a
positive SG value solely from a rejecting automaton state.

The old even-row proofs also use no W_d equality. Their smaller
odd predecessors are excluded from value 1 by literal replies to
preceding even parameters, not by a future odd-row value.
The accepted first-merge equivalence has its own complete sixteen-child
proof; its sufficient I_d=1 candidate was never needed for that
logical equivalence. It may therefore be used with the new,
different sufficient condition supplied here.

## 2. An even row with one internal zero

For every even c>=0 put

$$A_c=(2,1,0,1,1,c).$$

We prove the new helper

$$\boxed{G(A_c)=1\qquad(c\ge0\text{ even}).}\tag{3}$$

Its actual c=0 base is (2,1,0,1,1,0), exactly the accepted
helper A of the short even-base proof. Its last zero is retained.
This is an old fixed value; no new W or odd A value supplies it.

For even c>=2, the five positive decrements, five adjacent merges
and final deletion give eleven raw operations and ten different
children. Only M23 and M34 coincide:

| Operation(s) | Complete child | DFA state | Exclusion of value 1 |
|---|---|---:|---|
| D1 | (1,1,0,1,1,c) | 9 | M12 reaches fixed V_c=(2,0,1,1,c)=1 |
| D2 | (2,0,0,1,1,c) | 2 | P |
| D4 | (2,1,0,0,1,c) | 2 | P |
| D5 | (2,1,0,1,0,c) | 2 | P |
| D6 | (2,1,0,1,1,c-1)=A_(c-1) | 8 | D6 reaches A_(c-2)=1 by induction |
| M12 | (3,0,1,1,c) | 2 | P |
| M23 or M34 | (2,1,1,1,c) | 2 | P |
| M45 | (2,1,0,2,c) | 2 | P |
| M56 | (2,1,0,1,c+1) | 2 | P |
| Delete c | (2,1,0,1,1) | 2 | P |

For D1, its first two coordinates are adjacent positive 1s, so
M12 is legal and produces exactly V_c. For D6, the displayed
child has positive final coordinate c-1>=1. Its second decrement
is legal and reaches the strictly smaller even parameter c-2.
At c=2 this is precisely the retained-zero base A0.

The five decrement children have six coordinates. D1 starts with
1, D2/D4/D5 have different zero patterns, and D6 changes only the
positive last coordinate. The distinct merge children have five
coordinates and different initial entries or zero/new-2 positions.
The final deletion has five coordinates ending in 1, whereas the
only matching earlier prefix among the merge children would need
the additional internal zero or a distinct c+1>=3 entry.
There are therefore no additional collisions, including at c=2.

Eight children are P, and the other two have actual value-one
options. Thus zero occurs and one is absent from the entire option
set. Its mex is 1. Induction on c in steps of two from c=0
proves (3). No value of an odd A predecessor is assigned.

## 3. The complete twelve-child odd W mex

Fix any odd d>=3. W_d has six positive increments, five adjacent
pairs and a final deletion, hence twelve operation types. Their
twelve outcomes are all different:

| Operation | Complete child | DFA state | Why its value is not 1 |
|---|---|---:|---|
| D1 | (1,1,1,1,1,d) | 14 | P |
| D2 | (2,0,1,1,1,d) | 2 | P |
| D3 | (2,1,0,1,1,d)=A_d | 8 | Decrement its last coordinate to A_(d-1)=1 by (3) |
| D4 | (2,1,1,0,1,d) | 2 | P |
| D5 | (2,1,1,1,0,d)=Gcal_d | 8 | Decrement its last coordinate to fixed Gcal_(d-1)=1 |
| D6 | (2,1,1,1,1,d-1) | 2 | P |
| M12 | (3,1,1,1,d)=R_d | 8 | Decrement its last coordinate to fixed R_(d-1)=1 |
| M23 | (2,2,1,1,d) | 8 | Decrement local coordinate 4 to fixed Ycal_d=(2,2,1,0,d)=1 |
| M34 | (2,1,2,1,d) | 2 | P |
| M45 | (2,1,1,2,d)=C_d | 8 | Decrement its last coordinate to C_(d-1)=1 by separate (C) |
| M56 | (2,1,1,1,d+1) | 2 | P |
| Delete d | (2,1,1,1,1) | 5 | Fixed bound at least 3 |

Every value-one reply is a single legal move from its displayed
child. The four last-coordinate decrements use the positive odd
d>=3 and reach the even parameter d-1>=2. The M23 reply instead
keeps the same odd d, in Ycal's exact domain, and decrements a
positive fourth-coordinate 1. No reply changes two coordinates.
In particular none is a reply at d=1, c=0, or an undefined
parameter-zero extension.

Six children are P. Five others have explicit value-one options,
and the final-deletion child has the established bound at least
3. Therefore every child avoids 1, and the six P children supply
zero. The complete mex is 1, proving (1) directly for all odd
d>=3. There is no induction on d and no W1 premise.

### Complete coverage and no endpoint collisions

All six coordinates are positive, so the six decrements are
exhaustive. Initial 2 becomes 1 without any trimming. The four
internal 1 decrements leave zeros at their distinct positions,
and the final decrement stays positive since d-1>=2. All
six decrement children consequently have length six and are distinct.

The five merges have length five. M12 starts with 3; M23/M34/M45
have their second 2 at different positions; M56 has exactly the
initial 2 and final d+1. The drop has exactly the initial 2 and
four following 1s. Since d>=3 and d+1>=4, none of those six
shorter rows coincide. No exceptional collision occurs at d=3.

## 4. All-parameter P/N identities

The accepted DFA has initial state 0 and accepting states
{0,1,2,4,10,14,16}. Its word for increments (t1,...,tr) is
E^t1 N ... E^tr N. The calculations in the two new tables are
unbounded fixed-point identities as follows.

For A_even, write c=2+2h with h>=0. For the table's D1 row,
the constant prefix has state 12; E^2 leaves state 12; EE fixes
12; the final N gives state 9. For D6, the constant prefix has
state 2; the minimum E exponent c-1=1 reaches 4; EE fixes 4;
final N gives 8. Each other variable row except M56 has prefix
state 5; E^2 and further EE fix 5; final N gives 2. M56 has
prefix state 8 and exponent c+1=3+2h: E^3 reaches 5, EE fixes
5, and final N gives 2. The constant final-deletion row has state 2.

For W_odd, write d=3+2h. The exact data are:

| Row(s) | Prefix state before variable E block | Minimum exponent | State after minimum exponent and further EE | Final N state |
|---|---:|---:|---:|---:|
| D1 | 3 | 3 | 11 | 14 |
| D2, D4, M34 | 8 | 3 | 5 | 2 |
| D3, D5, M12, M23, M45 | 2 | 3 | 4 | 8 |
| D6 | 5 | 2 | 5 | 2 |
| M56 | 5 | 4 | 5 | 2 |

The fixed final-deletion row has state 5. Thus the exact six
accepting rows are proved uniformly throughout the domain. A
rejecting state is merely a label; the exclusions in Sections 2
and 3 rely on actual replies or a fixed bound, never an inferred
positive value from that state.

## 5. The M12 reduction, endpoint scope and dependency order

T_d has positive final coordinate 1. Deleting it produces W_d
exactly. Equation (1) makes this a value-one option, so by mex
G(T_d)!=1. On the same odd d>=3 domain, the fixed first-merge
equivalence gives G(L_d)=1, proving (2).

The parent X_d(6,2)=(1^6,d,1,1) merges its first two 1s to
L_d. Consequently its M12 child is exactly 1 and is not 2.
This is an unconditional M12 closure for odd d>=3, including d=3.

For the selected d=5, combine this with the eight earlier closed
parent rows and the e3bf7bd central-D7 result. The still unproved
parent no-two obligations are exactly

$$D3,D4,D5,D6,D8,M23,M34,M45.$$

The same eight-row remainder holds for odd d>=5. At d=3 the
existing D7 theorem does not apply: its substituted even central
parameter would be 2 rather than at least 4. That boundary still
has the preceding eight rows and D7 open. The present support
does not extend the old central theorem to c=2.

The dependency order is fixed inputs; separately M_even then
C_even; independently A_even; W_odd; the actual T deletion;
and finally the accepted L equivalence. No new even helper uses
an odd W value; no step uses a value for I_d or a parent equality.
The positive old inputs were proved without the new statements.

The author checks concern only these explicitly named symbolic
one-step tables, affine collisions, literal replies, static DFA
fixed points and source domains. No SG evaluator or SG recursion,
game-tree expansion, parameter sweep, old certificate/test execution
or CI run is used. Author transcription checks are not independent
approval; the frozen mathematical objects require separate review.

## 6. Fixed source hashes

Every entry below was read at fixed HEAD e3bf7bd:

| Path under research/ | SHA-256 |
|---|---|
| CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| crim4_family_automaton_check.py | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |
| CRIM4_Q_SIX_LEFT_EVEN_BASE.md | ca28a7450f505eb3c8a013ab9dde8aee1384f908b1cfe5c778a541712fed6a26 |
| CRIM4_Q_SIX_LEFT_EVEN_ROW.md | 6308267004d537603b81069b3118a760d622118e11293bfaf4f9217935ca401e |
| CRIM4_Q_SIX_LEFT_G_RESPONSE.md | 682f2cbb7454956a2b92b4fff56297f7535d0f51586f5c87ba4fa8797e54d6de |
| CRIM4_Q_SIX_LEFT_MIDDLE_ONE_SUPPORT.md | 78b71ee220b1d25ed030a037b73f5781382ca632e3ece026574ea12bacbfc37c |
| CRIM4_Q_SIX_LEFT_TERMINAL_OBSTRUCTION.md | 73b8e3158a5dfcacd59f4ade77dc8bb23c1bde4949eb394d04b05107eab13f74 |
| CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md | 42ed578d2b84417d0ffb36d6b1b3a4d4f5037d38973ba4b66735e11798e6bcec |
