# Q: exact original-D4 reductions and narrow short supports

**Status:** independently reviewed for the exact supports and conditional equivalences; the mathematical body below is frozen. Current results and scope are in [Q Section 30](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#30-o-has-a-proved-one-valued-reply-the-reported-false-routes-are-retired-1-december-2026). Bgap=Cgap=1 and A>=3 supersede the historical short-gap unknowns; the O terminal target now has value one. External [#17](https://github.com/hang4309/open-math-research/issues/17) reports finite counterexamples to the universal H=1 and R=2 goals, which are retired from current navigation. These SG values were not independently recomputed here. The conditional formulas remain valid diagnostic identities; original D4 remains open. See the [original review](../audit/CRIM4_Q_D4_REDUCTION_REVIEW.md) and [new review](../audit/CRIM4_Q_D4_O_AND_ROUTES_REVIEW.md).

**Fixed accepted input:** `b7084d4cd0c3bdc12126109f3278a7b51a7d896c` in `hang4309/open-math-research`, research branch `crim4-staircase-sg-20261129`.

For every odd integer d>=3 set

\[
H_d=(1,1,1,0,1,1,d,1,1),\qquad R_d=(1,1,1,0,1,1,d,1).
\]

H is precisely the original D4 child of X_d(6,2)=(1^6,d,1,1). Its actual final deletion is H_d -> R_d. Consequently proving G(R_d)=2 would exclude value two from original D4. This note gives the complete conditional mex reduction for R; it does not prove G(R_d)=2 or close original D4.

## 1. Accepted inputs and their precise use

All source statements below are read at the fixed accepted input above.

| Name | Exact source and statement used |
|---|---|
| Game | `CRIM4_COMPOSITION_GAME.md`, Sections 1-2: positive-coordinate decrement with leading-zero trimming, adjacent merge, and final deletion. Internal and trailing zeros remain. |
| DFA | Literal `TRANSITIONS` and `ACCEPTING` in `crim4_family_automaton_check.py`, used only for P/N. The old program is not run. Accepting states are {0,1,2,4,10,14,16}. |
| B | `CRIM4_Q_SIX_LEFT_D4_ODD_B.md`, equation (1): G(1,1,0,1,1,d)=2 for every odd d>=3. |
| I obstruction | `CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md`, equations (1)-(2): G(1^5,d,0)=1 and G(1^5,d,1)!=1 for odd d>=3, by the actual last-coordinate decrement. |
| Original ledger | `CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md`, Section 2, identifies original D4 as H_d. This note's local operation indices always refer to R or the displayed child. |

A legal option with value two prevents its parent from having value two; it does not exclude value one. No positive value is inferred from a rejecting DFA state.

## 2. The full legal option table of R

R has eight coordinates, exactly seven of them positive. Thus its seven decrements, seven adjacent merges and final deletion are all fifteen raw composition operations. Exactly M34=M45 coincide, giving fourteen distinct children.

| Local move in R | Complete child | Final DFA state | Accepted information or remaining obligation |
|---|---|---:|---|
| D1 and trim | A_d=(1,1,0,1,1,d,1) | 12 | Its drop is B_d=(1,1,0,1,1,d), value 2; hence A_d!=2 |
| D2 | (1,0,1,0,1,1,d,1) | 2 | P, value 0 |
| D3 | (1,1,0,0,1,1,d,1) | 2 | P, value 0 |
| D5 | (1,1,1,0,0,1,d,1) | 2 | P, value 0 |
| D6 | (1,1,1,0,1,0,d,1) | 2 | P, value 0 |
| D7 | C_d=(1,1,1,0,1,1,d-1,1) | 8 | OPEN: G(C_d)!=2 |
| D8 | (1,1,1,0,1,1,d,0) | 2 | P, value 0 |
| M12 | (2,1,0,1,1,d,1) | 2 | P, value 0 |
| M23 | M_d=(1,2,0,1,1,d,1) | 9 | OPEN: G(M_d)!=2 |
| M34, M45 | I_d=(1,1,1,1,1,d,1) | 9 | Accepted I_d!=1; OPEN: G(I_d)!=2 |
| M56 | (1,1,1,0,2,d,1) | 2 | P, value 0 |
| M67 | E_d=(1,1,1,0,1,d+1,1) | 8 | OPEN: G(E_d)!=2 |
| M78 | (1,1,1,0,1,1,d+1) | 2 | P, value 0 |
| drop | T_d=(1,1,1,0,1,1,d) | 5 | D1 and trim reaches B_d, value 2; hence T_d!=2 |

The exact two established exclusions use different local operations:

\[
A_d\xrightarrow{\mathrm{drop}}B_d,\qquad
T_d\xrightarrow{D1\text{ and trim}}B_d.
\]

Both use the same accepted odd d>=3 theorem. The terminal zero in R's D8 child is retained; that child is P by its own DFA identity.

## 3. Exact logical reduction

There are eight zero children and six nonzero children. Of the latter, A and T are already excluded from two; I is already excluded from one. Therefore the complete table gives the exact equivalence

\[
\begin{split}
G(R_d)=2\quad\Longleftrightarrow\quad&
G(C_d),G(M_d),G(I_d),G(E_d)\ne2,\\
&1\in\{G(A_d),G(C_d),G(M_d),G(E_d),G(T_d)\}.
\end{split}
\tag{1}
\]

The first line abbreviates four separate inequalities. The second line is a genuine additional witness condition, not a consequence of the first. Zero already occurs in the complete option set. These two conditions are therefore exactly what is missing to make its mex two.

If a separate proof later excludes value one from A, then A may be removed from the second line. That removal is not justified merely by A's value-two reply, nor by the present fixed-input note. Similarly T's value-two reply does not exclude T from being the one-witness.

Equation (1), if discharged, would make H's single final deletion an actual SG-2 reply and thereby close original D4. This is only a sufficient route for excluding two from H, not an equivalence with H's no-two statement. No original-parent SG value, general Q conclusion, or staircase formula is asserted.

## 4. All-parameter identities and the d=3 endpoint

For every variable tuple, factor its canonical word as u E^(d+b) v. The exact finite profile is

\[
q=\delta(0,u),\quad r=\delta(q,E^{3+b}),\quad
\delta(r,EE)=r,\quad s=\delta(r,v).
\]

Since any odd d>=3 is 3+2k with k>=0, this proves the table's state s on the whole domain. The complete profile list is below. Spaces are omitted from literal words.

| Local row | u | seed exponent | q | r = EE-fixed state | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENENNENEN` | 3 | 12 | 15 | `NEN` | 12 |
| D2 | `ENNENNENEN` | 3 | 2 | 4 | `NEN` | 2 |
| D3 | `ENENNNENEN` | 3 | 10 | 4 | `NEN` | 2 |
| D5 | `ENENENNNEN` | 3 | 10 | 4 | `NEN` | 2 |
| D6 | `ENENENNENN` | 3 | 2 | 4 | `NEN` | 2 |
| D7 | `ENENENNENEN` | 2 | 5 | 5 | `NEN` | 8 |
| D8 | `ENENENNENEN` | 3 | 5 | 8 | `NN` | 2 |
| M12 | `EENENNENEN` | 3 | 2 | 4 | `NEN` | 2 |
| M23 | `ENEENNENEN` | 3 | 9 | 11 | `NEN` | 9 |
| M34,M45 | `ENENENENEN` | 3 | 3 | 11 | `NEN` | 9 |
| M56 | `ENENENNEEN` | 3 | 2 | 4 | `NEN` | 2 |
| M67 | `ENENENNEN` | 4 | 5 | 5 | `NEN` | 8 |
| M78 | `ENENENNENEN` | 4 | 5 | 5 | `N` | 2 |
| drop | `ENENENNENEN` | 3 | 5 | 8 | `N` | 5 |

For completeness of the collision claim, two distinct affine tuples can agree only if their lengths agree and all coordinate equations (a_i-a'_i)d+(b_i-b'_i)=0 hold simultaneously. Solving each of the 91 distinct-row pairs and intersecting with odd d>=3 yields no additional coincidence. The sole grouped identity M34=M45 is literal at every parameter.

The d=3 endpoint has central coordinate d-1=2 and merged coordinate d+1=4. Every displayed operation remains legal, the seed exponents are 2, 3 or 4, and the same exact profiles apply. No positive-value theorem at even c>=4 is applied at c=2. The only positive parameterized input in the two completed no-two replies is B_d at d=3, already in its accepted domain.

## 5. Verification and boundary

The author's new executions reconstruct only expressly named one-step tables, solve affine collision equations, and verify finite DFA seeds and exact EE fixed points. The only additional positive reply identities needed by the R reduction in Sections 1-5 are the two displayed edges to B. No SG evaluator, SG recursion, game-tree expansion, parameter sample or sweep, old mathematical program/test/certificate execution, or CI run is used.

This is an authored conditional reduction. Independent Reviewer and fresh-context Verifier judgment must precede promotion. The complete table and its exact residual conditions may be reused after that review; none of the four residual inequalities or the positive one-witness condition is certified here.

## 6. A short value-one reply for A's middle merge

These short positive assertions use, in addition to Game/DFA, the following precise accepted inputs:

- **OldB:** `CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md`, Section 3.1, equation (3): G(2,0,1,d,0)=1 for odd d>=3.
- **Old22:** `CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md`, Section 5.1: B_d=(2,2,d) has value 1 for every positive odd d. Here only d>=3 is used.

### 6.1 E_c=(2,0,2,c,0) has value one for even c>=2

There are three positive decrements, four adjacent merges and final deletion: eight raw operations, six distinct children. The only duplicate groups are M12=M23 and M45=drop. Every child is P.

| Operation(s) | Complete child | State | Value or exact reason |
|---|---|---:|---|
| D1 | `(1,0,2,c,0)` | 2 | P, value 0 |
| D3 | `(2,0,1,c,0)` | 2 | P, value 0 |
| D4 | `(2,0,2,c-1,0)` | 2 | P, value 0 |
| M12,M23 | `(2,2,c,0)` | 2 | P, value 0 |
| M34 | `(2,0,c+2,0)` | 2 | P, value 0 |
| M45,drop | `(2,0,2,c)` | 2 | P, value 0 |

The complete option-value set is {0}, so G(E_c)=1 for every even c>=2. In particular E_2 is proved by this same full table; its central-decrement child has actual last positive parameter 1. No larger-domain old positive theorem is substituted at 1 or 2.

| Row | u | q | Seed exponent | EE-fixed r | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENNEEN` | 2 | 2 | 2 | `NN` | 2 |
| D3 | `EENNEN` | 8 | 2 | 8 | `NN` | 2 |
| D4 | `EENNEEN` | 5 | 1 | 8 | `NN` | 2 |
| M12,M23 | `EENEEN` | 2 | 2 | 2 | `NN` | 2 |
| M34 | `EENN` | 2 | 4 | 2 | `NN` | 2 |
| M45,drop | `EENNEEN` | 5 | 2 | 5 | `N` | 2 |

### 6.2 Y_d=(2,0,2,d,1) has value one for odd d>=3

This family has four positive decrements, four merges and final deletion: nine raw operations, eight distinct children. Only M12=M23 coincide. Five children are P; each of the other three has the following actual SG-1 reply.

| Operation(s) | Complete child | State | Value or exact reason |
|---|---|---:|---|
| D1 | `(1,0,2,d,1)` | 2 | P, value 0 |
| D3 | `(2,0,1,d,1)` | 8 | D5 reduces the final 1 to OldB_d=(2,0,1,d,0)=1 |
| D4 | `(2,0,2,d-1,1)` | 8 | D5 reduces the final 1 to E_(d-1)=1 from Section 6.1 |
| D5 | `(2,0,2,d,0)` | 2 | P, value 0 |
| M12,M23 | `(2,2,d,1)` | 2 | P, value 0 |
| M34 | `(2,0,d+2,1)` | 2 | P, value 0 |
| M45 | `(2,0,2,d+1)` | 2 | P, value 0 |
| drop | `(2,0,2,d)` | 5 | M12 removes the initial internal zero, reaching Old22_d=(2,2,d)=1 |

Zero occurs and one is absent, so G(Y_d)=1. The only even use is c=d-1>=2, inside the newly proved full domain. The parameter d=3 therefore uses the actual E_2 table, not an assumed c>=4 result.

| Row | u | q | Seed exponent | EE-fixed r | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENNEEN` | 2 | 3 | 4 | `NEN` | 2 |
| D3 | `EENNEN` | 8 | 3 | 5 | `NEN` | 8 |
| D4 | `EENNEEN` | 5 | 2 | 5 | `NEN` | 8 |
| D5 | `EENNEEN` | 5 | 3 | 8 | `NN` | 2 |
| M12,M23 | `EENEEN` | 2 | 3 | 4 | `NEN` | 2 |
| M34 | `EENN` | 2 | 5 | 4 | `NEN` | 2 |
| M45 | `EENNEEN` | 5 | 4 | 5 | `N` | 2 |
| drop | `EENNEEN` | 5 | 3 | 8 | `N` | 5 |

The literal application is

\[
(1,1,0,2,d,1)\xrightarrow{M12}(2,0,2,d,1)=Y_d,
\]

so this A-child cannot have value one. No value of A is a premise of either short proof.

## 7. A different proposed reply is rigorously excluded from value one

Let

\[
L_c=(2,0,0,c,1),\quad c\ge4\text{ even};\qquad
X_d=(2,0,0,1,d,1),\quad d\ge3\text{ odd}.
\]

We prove G(L_c)=1 and then G(X_d)!=1. The latter follows from the literal merge M45 in X, reaching L_(d+1). Thus X cannot be used as an SG-1 reply from A's D4 child.

The accepted additional positive contracts are:

| Contract | Exact source and domain |
|---|---|
| G(1,0,0,c,1)=2 and G(1,0,c,1)=1 | `CRIM4_Q_TERMINAL_TWO_SUPPORT.md`, Section 2, equation (6), positive even c |
| G(2,0,0,t,1)=2 | `CRIM4_Q_SECOND_ZERO_LAST_REPLY.md`, Section 2, equation (2), odd t>=3 |
| G(1,0,0,c,0)=1 | `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, Part III Section 2, equation (2.3), positive even c |
| G(2,0,0,c)=0 for positive even c, and G(2,0,0,t)=3 for positive odd t | Four Part I Section 6 and Part II table (0.1) |

The eight operations give six distinct children, with only the three zero-adjacent merges M12=M23=M34 coinciding:

| Operation(s) | Complete child | State | Value or exact reason |
|---|---|---:|---|
| D1 | `(1,0,0,c,1)` | 12 | Exactly 2 by TerminalTwoSupport (6), positive even c |
| D4 | `(2,0,0,c-1,1)` | 5 | Exactly 2 by SecondZero (2), at odd t=c-1>=3 |
| D5 | `(2,0,0,c,0)` | 5 | D1 reaches old (1,0,0,c,0)=1; hence this child is not 1 |
| M12,M23,M34 | `(2,0,c,1)` | 5 | D1 reaches old (1,0,c,1)=1; hence this child is not 1 |
| M45 | `(2,0,0,c+1)` | 5 | Exactly 3 by the old odd M row at t=c+1>=5 |
| drop | `(2,0,0,c)` | 2 | P, value 0 |

The drop is zero; all five remaining children avoid one. Therefore the complete mex is one for even c>=4. The lower bound 4 is retained because the central predecessor uses the old odd theorem at c-1>=3. No claim at c=2 is made here.

| Row | u | q | Seed exponent | EE-fixed r | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENNN` | 3 | 4 | 9 | `NEN` | 12 |
| D4 | `EENNN` | 5 | 3 | 8 | `NEN` | 5 |
| D5 | `EENNN` | 5 | 4 | 5 | `NN` | 5 |
| M12,M23,M34 | `EENN` | 2 | 4 | 2 | `NEN` | 5 |
| M45 | `EENNN` | 5 | 5 | 8 | `N` | 5 |
| drop | `EENNN` | 5 | 4 | 5 | `N` | 2 |

Here the DFA profiles are written with the actual c=4 seed and EE increment. The author had also established the same P/N identities at c=2, but a P/N identity does not extend the positive-value theorem's domain. At X's least d=3 the target parameter is c=d+1=4, exactly inside the proved domain.

The attempted auxiliary Ezero_c=(2,0,0,c,0) is itself not one at even c>=2: its first decrement reaches the accepted (1,0,0,c,0)=1. It is therefore not a value-one replacement for L. This single-edge exclusion uses an old theorem and makes no exact Ezero value claim.

## 8. Complete short A table and its exact two remaining conditions

Set

\[
A_d=(1,1,0,1,1,d,1),\quad
B^{gap}_d=(1,0,0,1,1,d,1),\quad
C^{gap}_d=(1,1,0,0,1,d,1).
\]

No positive value for Bgap or Cgap is assumed in this manuscript. A has six positive decrements, six adjacent merges and drop: thirteen raw operations and twelve distinct children, with M23=M34 the sole duplicate. Four children are P.

Its accepted positive replies, besides Section 6's Y, are precisely:

| Name | Accepted source and exact use |
|---|---|
| ThreeOdd | `CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md`, equation (1): G(1,1,1,d,1)=1 for positive odd d; used at d>=3 |
| Wv | `CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md`, Section 4.1, equation (4): G(2,0,1,0,d,1)=1, odd d>=3 |
| Delta | `CRIM4_Q_SIX_LEFT_V2_ZERO_REPLY_OBSTRUCTION.md`, equation (1): G(1,1,0,1,1,d,0)!=1 via M12 to Vstar=(2,0,1,1,d,0)=1, odd d>=3 |
| EvenV | `CRIM4_Q_SIX_LEFT_EVEN_ROW.md`, Section 2, equation (2): G(2,0,1,1,c)=1, every even c>=0; used at c=d+1>=4 |
| B | The accepted odd B theorem from Section 1, at the same d>=3 |

| Operation(s) | Complete child | State | Value or exact reason |
|---|---|---:|---|
| D1 | `(1,0,1,1,d,1)` | 5 | M12 removes the zero and reaches ThreeOdd=(1,1,1,d,1)=1 |
| D2 | `(1,0,0,1,1,d,1)` | 9 | Bgap: OPEN exclusion of value 1 |
| D4 | `(1,1,0,0,1,d,1)` | 9 | Cgap: OPEN exclusion of value 1 |
| D5 | `(1,1,0,1,0,d,1)` | 9 | M12 reaches accepted Wv=(2,0,1,0,d,1)=1 |
| D6 | `(1,1,0,1,1,d-1,1)` | 14 | P, value 0 |
| D7 | `(1,1,0,1,1,d,0)` | 9 | Accepted Delta!=1, by M12 to Vstar |
| M12 | `(2,0,1,1,d,1)` | 2 | P, value 0 |
| M23,M34 | `(1,1,1,1,d,1)` | 2 | P, value 0 |
| M45 | `(1,1,0,2,d,1)` | 9 | M12 reaches Y_d=1 by Section 6 |
| M56 | `(1,1,0,1,d+1,1)` | 14 | P, value 0 |
| M67 | `(1,1,0,1,1,d+1)` | 9 | M12 reaches EvenV_(d+1)=(2,0,1,1,d+1)=1 |
| drop | `(1,1,0,1,1,d)` | 12 | Exactly 2 by the accepted odd B theorem |

All six completed non-P exclusions are independent of A, Bgap and Cgap. Thus its complete mex gives the exact equivalence

\[
G(A_d)=1\quad\Longleftrightarrow\quad
G(B^{gap}_d)\ne1\ \text{and}\ G(C^{gap}_d)\ne1.
\tag{2}
\]

This is a conditional reduction, not a claim that either remaining inequality holds. In particular, a future proof G(Bgap)=1 would immediately refute A=1. Since A also has a zero child and its drop child B has value two, such a proof would establish the stronger lower bound G(A)>=3, without assigning an exact value.

Two natural proposed replies from Cgap must be kept separate:

- M12 reaches X_d=(2,0,0,1,d,1), which is **not one** by Section 7.
- M34 merges the two zeros and reaches (1,1,0,1,d,1), whose exact value is **two** by accepted `CRIM4_Q_SECOND_ZERO_LAST_REPLY.md`, Section 4, equation (1).

Neither can supply the missing SG-1 reply. The second edge does give Cgap!=2, but that is different from the inequality needed in (2).

| Row | u | q | Seed exponent | EE-fixed r | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENNENEN` | 5 | 3 | 8 | `NEN` | 5 |
| D2 | `ENNNENEN` | 3 | 3 | 11 | `NEN` | 9 |
| D4 | `ENENNNEN` | 3 | 3 | 11 | `NEN` | 9 |
| D5 | `ENENNENN` | 9 | 3 | 11 | `NEN` | 9 |
| D6 | `ENENNENEN` | 12 | 2 | 12 | `NEN` | 14 |
| D7 | `ENENNENEN` | 12 | 3 | 15 | `NN` | 9 |
| M12 | `EENNENEN` | 2 | 3 | 4 | `NEN` | 2 |
| M23,M34 | `ENENENEN` | 10 | 3 | 4 | `NEN` | 2 |
| M45 | `ENENNEEN` | 9 | 3 | 11 | `NEN` | 9 |
| M56 | `ENENNEN` | 12 | 4 | 12 | `NEN` | 14 |
| M67 | `ENENNENEN` | 12 | 4 | 12 | `N` | 9 |
| drop | `ENENNENEN` | 12 | 3 | 15 | `N` | 12 |

## 9. The original H table after the available terminal supports

The independent companion author manuscript `CRIM4_Q_D4_TERMINAL_SUPPORTS.md` was received at frozen SHA-256

`77f95920555b5e28e3b6d96ff79df5062a8610664595d820c680720df5aca7df`.

Its hash was verified before reading. It proves T2=(1,0,1,0,1,1,d,1,0)=1 and T56=(1,1,1,0,2,d,1,0)=1 for every odd d>=3, together with two shorter supports. It depends only on exact Old OAE suffix calls with S2/S4, not on H, A, R or any new value from this manuscript. Those companion results require independent review together with this note before these H-row exclusions are promoted.

Three other exact old inputs are used:

- `CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md`, Section 8: T2old=(1,1,1,0,1,0,d,1,0)=1, odd d>=3.
- `CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md`, Section 5, family B: (1,1,1,0,1,1,d,0,0)=1 on odd d>=3. This support includes d=3 independently of that note's initially narrower main D8 theorem.
- `CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md`, Section 2 equation (3), exact fixed prefix P1=(2,1,0,1,1): G(2,1,0,1,1,d,1,0)=1, odd d>=3. This is a proved specific prefix, not a generic positive-value lift.

For the H D3 row the terminal target is

\[
(1,1,0,0,1,1,d,1,0).
\]

Its exact prefix mu=(1,1,0,0,1,1) has word ENEN|NN|ENEN, top-to-bottom rows (4,3,2,2,2,1) and column heights (6,5,2,1). Every odd-indexed entry in each list is even. Therefore mu is OAE, and `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, Theorem 3, applied only to the precise suffix (d,1,0), gives this target value one.

Finally, `CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md`, equation (1), proves G(1^5,c,1)=1 for even c>=4. It is used only at c=d+1>=4.

H has eight positive decrements, eight merges and drop: seventeen raw operations and sixteen distinct children. Only M34=M45 coincide. The complete table has six P rows and ten non-P rows.

| Operation(s) | Complete child | State | Value or exact reason |
|---|---|---:|---|
| D1 | `(1,1,0,1,1,d,1,1)` | 12 | S_d=(1,1,0,1,1,d,1,1): OPEN exclusion of 1; drop reaches A, whose value is conditional |
| D2 | `(1,0,1,0,1,1,d,1,1)` | 8 | D9 reaches companion T2=1 |
| D3 | `(1,1,0,0,1,1,d,1,1)` | 8 | D9 reaches the exact OAE-prefix terminal target above, value 1 |
| D5 | `(1,1,1,0,0,1,d,1,1)` | 8 | O_d=(1,1,1,0,0,1,d,1,1): OPEN exclusion of 1 |
| D6 | `(1,1,1,0,1,0,d,1,1)` | 8 | D9 reaches accepted D6 T2old=1 |
| D7 | `(1,1,1,0,1,1,d-1,1,1)` | 2 | P, value 0 |
| D8 | `(1,1,1,0,1,1,d,0,1)` | 8 | D9 reaches accepted D8 family B=1 |
| D9 | `(1,1,1,0,1,1,d,1,0)` | 2 | P, value 0 |
| M12 | `(2,1,0,1,1,d,1,1)` | 8 | D8 reaches the accepted exact P1-prefix terminal target, value 1 |
| M23 | `(1,2,0,1,1,d,1,1)` | 14 | P, value 0 |
| M34,M45 | `(1,1,1,1,1,d,1,1)` | 14 | P, value 0 |
| M56 | `(1,1,1,0,2,d,1,1)` | 8 | D8 reaches companion T56=1 |
| M67 | `(1,1,1,0,1,d+1,1,1)` | 2 | P, value 0 |
| M78 | `(1,1,1,0,1,1,d+1,1)` | 8 | M34 removes the internal zero, reaching (1^5,d+1,1)=1 by FiveEven |
| M89 | `(1,1,1,0,1,1,d,2)` | 2 | P, value 0 |
| drop | `(1,1,1,0,1,1,d,1)` | 5 | R_d: OPEN exclusion of 1; D1 reaches A, whose value is conditional |

There are seven completed non-P exclusions in this table, and exactly three remaining ones. Therefore, relative to the companion's independent support proof, the exact mex equivalence is

\[
G(H_d)=1\quad\Longleftrightarrow\quad
G(S_d)\ne1,\quad G(O_d)\ne1,\quad G(R_d)\ne1.
\tag{3}
\]

Both endpoint children have an actual move to A: S drops its final 1, and R decrements its first 1 and trims. If A were one, those two endpoints would avoid one. Equation (2) records precisely why A cannot simply be assumed one.

The candidate final-decrement reply from O is (1,1,1,0,0,1,d,1,0). It is not proved to have value one in either frozen manuscript. Consequently O's inequality remains explicit; no terminal-zero suffix generalization is used to fill it.

Equation (3) does not assert H=1. Equation (1) is a different sufficient route toward H!=2, via H's actual drop to an SG-2 R if that separate mex were closed. Neither route is discharged here. In particular original D4 remains one of D3,D4,D5,M23,M45 in the original parent's open set for odd d>=5, and original D7 also remains open at d=3.

| Row | u | q | Seed exponent | EE-fixed r | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENENNENEN` | 12 | 3 | 15 | `NENEN` | 12 |
| D2 | `ENNENNENEN` | 2 | 3 | 4 | `NENEN` | 8 |
| D3 | `ENENNNENEN` | 10 | 3 | 4 | `NENEN` | 8 |
| D5 | `ENENENNNEN` | 10 | 3 | 4 | `NENEN` | 8 |
| D6 | `ENENENNENN` | 2 | 3 | 4 | `NENEN` | 8 |
| D7 | `ENENENNENEN` | 5 | 2 | 5 | `NENEN` | 2 |
| D8 | `ENENENNENEN` | 5 | 3 | 8 | `NNEN` | 8 |
| D9 | `ENENENNENEN` | 5 | 3 | 8 | `NENN` | 2 |
| M12 | `EENENNENEN` | 2 | 3 | 4 | `NENEN` | 8 |
| M23 | `ENEENNENEN` | 9 | 3 | 11 | `NENEN` | 14 |
| M34,M45 | `ENENENENEN` | 3 | 3 | 11 | `NENEN` | 14 |
| M56 | `ENENENNEEN` | 2 | 3 | 4 | `NENEN` | 8 |
| M67 | `ENENENNEN` | 5 | 4 | 5 | `NENEN` | 2 |
| M78 | `ENENENNENEN` | 5 | 4 | 5 | `NEN` | 8 |
| M89 | `ENENENNENEN` | 5 | 3 | 8 | `NEEN` | 2 |
| drop | `ENENENNENEN` | 5 | 3 | 8 | `NEN` | 5 |

## 10. Exact completeness, dependencies, and author boundary

The six tables promoted as mathematical objects in this manuscript are R, E, Y, L, A and H. Together they have 70 raw operations and 62 distinct successors. Their distinct-row affine equality obligations are respectively 91,15,28,15,66,120, totaling 335. All are solved over the complete domain; grouped labels exhaust the actual coincidences. Endpoint values d=3 and even c=2 or c=4 are covered by their exact table domains, not by sampling.

For E,Y,A,H and R, the finite seed and EE fixed-point identities use the least parameter in their stated domain. L's displayed c=4 profile is the same state reached from the author's c=2 classification after one more EE; its **positive-value proof is restricted to c>=4** because of the independent odd predecessor source.

The only new exact positive facts in this main manuscript are E_c=1, Y_d=1 and L_c=1, with their explicitly stated bounds. The positive dependency order is accepted sources -> E -> Y, and separately accepted sources -> L. L then excludes X from one. Y supplies one row in A's conditional reduction; no A value is assumed. Accepted sources and the independent companion supports supply seven rows of H; no H value is assumed. The R reduction uses only accepted old inputs. All conditional equivalences are complete mex statements with their unresolved assumptions retained.

The author retained each executed source, output, exit status and prefreeze correction. In particular an early informal description incorrectly removed the A and drop rows from R's possible one-witness set merely because they had value-two replies. That logical error was caught and corrected before this manuscript was frozen. Section 3 explicitly preserves the correct witness set. An informal proposal to call the L central child P was also rejected by its exact state 5; the final proof uses its accepted exact value two and keeps c>=4.

Other inspected candidates, including EX=(2,0,0,1,c,0), the K=(2,c,1) table, Z=(1,0,0,2,d,1), and the full X option inventory, are preserved only as author exploration. Their positive values are not promoted or assumed unless explicitly proved above (only the single X!=1 exclusion is used). The complete Bgap one-step inventory is likewise exploratory here; a separate author may later prove it, but this frozen main manuscript assumes no such result.

All allowed computation was new symbolic one-step bookkeeping, exact affine equalities, literal reply checks and finite-state identities. No SG evaluator/recursion, game-tree expansion, numerical parameter sweep, old checker/test/certificate execution, or CI run occurred. This author's checks are not independent grades. Independent Reviewer and fresh-context Verifier acceptance must bind this mathematical object and the companion object before publication.

## 11. The nested Bgap residual reduces to exactly three conditions

A second companion manuscript, `CRIM4_Q_D4_GAP_S_SUPPORT.md`, was received at frozen SHA-256

`d07d2a06fa4c053b164677d5bb51c3ca5d9579a18d6ac504b446891f5f8b063c`.

Its hash was checked before reading. It proves S_c=(1,0,0,2,c)=1 for every even c>=0, with the actual S0 base, and excludes Z_d=(1,0,0,2,d,1) from one by M56 to S_(d+1). It also supplies the complete twelve-operation, ten-distinct-child table for Bgap=(1,0,0,1,1,d,1), leaving five conditional no-one rows. Its frozen five-condition equivalence remains valid; this section removes two of those conditions using independent old contracts.

The two extra actual replies are

\[
U_4=(1,0,1,1,d,1)\xrightarrow{M12}(1,1,1,d,1)=1,
\]

\[
U_5=(1,0,0,1,d+1,1)\xrightarrow{M56}(1,0,0,1,d+2)=1.
\]

The first value is accepted ThreeOddInterface at the same odd d>=3. The second is accepted Four Part II Section 2, equation (2.2), H_t=(1,0,0,1,t)=1 at positive odd t=d+2>=5. Thus both U4 and U5 avoid one. These operations are local to the displayed six-coordinate child: M12 removes one initial zero in U4, and M56 merges the final d+1 with the final 1 in U5. Neither is a reversed or two-step move.

The gap manuscript's other three unresolved children remain

\[
\begin{aligned}
U_1(d)&=(1,0,0,1,0,d,1),\\
U_2(d)&=(1,0,0,1,1,d-1,1),\\
U_3(d)&=(1,0,0,1,1,d,0).
\end{aligned}
\]

Consequently its complete mex sharpens to

\[
\boxed{G(B^{gap}_d)=1\quad\Longleftrightarrow\quad
G(U_1(d))\ne1,\quad G(U_2(d))\ne1,\quad G(U_3(d))\ne1.}
\tag{4}
\]

Equivalently, Bgap avoids one if and only if at least one of U1,U2,U3 has value one. Combining (4) with (2), the original short A candidate has value one if and only if Cgap avoids one and at least one of U1,U2,U3 has value one. No side of these alternatives is established here. In particular Bgap=1 is not asserted, so A=1 is neither proved nor refuted by the completed results.

The current nested breakpoint is **three** Bgap conditions, not five. The companion's earlier five-condition table is retained unchanged as the exact earlier stage. The new Section 11 work checks only the two displayed literal replies and their old domains; it does not rerun the companion's mathematics.

## Appendix. Fixed accepted-source byte bindings

| Source | SHA-256 |
|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `research/CRIM4_Q_SIX_LEFT_D4_ODD_B.md` | `98a3c8575939f8069d7ac4598a66d7e975a36c25e658864164ff520173f0e57f` |
| `research/CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md` | `6c67668167c390e86075a00db03baf96cb8e2870e65e71e51b4d558eaa7f70b3` |
| `research/CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md` | `1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973` |
| `research/CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md` | `8f7bb04eebcf51448a11649c41a383479cd86728712e491ef99f0a8726316e28` |
| `research/CRIM4_Q_TERMINAL_TWO_SUPPORT.md` | `63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f` |
| `research/CRIM4_Q_SECOND_ZERO_LAST_REPLY.md` | `ddf2afbdeaa7e46d7b9857f3cd4090049257addda81679b63dd938c957a3b2bd` |
| `research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md` | `39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126` |
| `research/CRIM4_Q_SIX_LEFT_V2_ZERO_REPLY_OBSTRUCTION.md` | `aed65d89782d07c50251e343d6f2f57c130282fe6004dd6a919576e8afcdce44` |
| `research/CRIM4_Q_SIX_LEFT_EVEN_ROW.md` | `6308267004d537603b81069b3118a760d622118e11293bfaf4f9217935ca401e` |
| `research/CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md` | `0b17e2660d89c2273a60a7b4dcda1410dc9707442ef96568c3658e851c992583` |
| `research/CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md` | `48f1076cc5b0039f7f43799be9ffd748e30967f5743ca05295f28f015301f5ea` |
| `research/CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md` | `94e6abc2f8eb45f484538650b0eaca199c52bd30a403733b144112be6e479a8d` |
| `research/CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md` | `89f0e441bba2935dd9918ee396d9f893554895f968af07050fcbb0e32f3acc58` |
| `research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
| `research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md` | `a521e2f96f3223818e6a7b663d9b094fff690224c6291e7e5c6286e360a46b8c` |
