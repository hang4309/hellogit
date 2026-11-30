# Q module: the internal-zero reply has value two

**Status:** proved by complete symbolic mex arguments for odd d>=3.
**Input checkpoint:** [515f55d](https://github.com/hang4309/open-math-research/commit/515f55df522f636b5b9543ab1c022d0f5902e399).

For odd d>=3, define locally
$$
 C_d=(1,1,1,0,d,0,1),\qquad Z_d=(1,1,1,0,d,1,1).
$$
The name C_d in this note denotes this internal-zero reply, not the
unrelated C_d=(1,2,0,d,2) in the terminal-two support note. It is the
candidate called C_d^* in the preceding left-zero boundary note.

We prove
$$
 \boxed{G(C_d)=2\quad(d\ge3\text{ odd}).}
\tag{1}
$$
Decrementing the penultimate 1 of Z_d is a legal increment move and gives
C_d. Therefore
$$
 \boxed{G(Z_d)\ne2\quad(d\ge3\text{ odd}).}
\tag{2}
$$
No exact value for Z_d is asserted. The argument is a complete mex proof
with ten distinct children of C_d. It uses no SG recursion or parameter
sweep.

## 1. Already-established inputs and dependency scope

The cited repository inputs are:

- **Old:** [positive auxiliary lemmas](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md).
- **S2:** [two-left-one lemmas](CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md).
- **Four:** [four-left-one reduction](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md).
- **Closure:** [four-left-one base closure](CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md).
- **First:** [first left-merge proof](CRIM4_Q_FIRST_LEFT_MERGE.md).
- **Zero:** [left-zero boundary](CRIM4_Q_LEFT_ZERO_BOUNDARY.md).

In particular, the following already-proved values are used with exactly
these domains:

| Existing result | Domain and source |
|---|---|
| G(1,1,0,d)=2 | Odd d>=3; Four I.6 / III.2 |
| G(1,1,0,d,0)=1 | Odd d>=3; Four III.2, equation (2.4) |
| G(1,1,0,0,d,0)=2 | Odd d>=3; Four I.6 |
| G(3,0,d,0,1)=2 | Odd d>=3; Four I.4.3 |
| G(1,1,c,0,1)=2 | Even c>=4; S2 Section 3 |
| G(1,1,0,0,c,0,1)=2 | Even c>=4; Four I.7; c=2 separately by Closure Section 3.6 |
| G(2,1,d,0,0)=1 | Odd d>=3; the auxiliary L_d proved in First Section 3.1 |
| G(1,1,1,0,d,1)>=3 | Odd d>=3; Zero Section 4 |

The seventh row is the repaired auxiliary from the earlier review. We do
not reuse the rejected assertion that (1,1,1,d,0,0) is P. The last row is
an independent lower bound proved before any exclusion for Z_d; using it
here is not circular.

All P claims below are applications of the adopted complete P/N DFA, or of
Old's protected-ends consequences. Its accepting states are
{0,1,2,4,10,14,16}. No new P/N automaton or finite SG certificate is needed.

## 2. A short SG-2 reply for the second leading decrement

Define
$$
 T_d=(1,0,1,0,d,0)\qquad(d\ge3\text{ odd}).
$$
We claim
$$
 \boxed{G(T_d)=2.}
\tag{3}
$$
Its complete distinct options are the following six positions:

| Child | Information excluding SG 2 |
|---|---|
| (1,0,d,0) | P |
| (1,0,0,0,d,0) | P |
| (1,0,1,0,d-1,0) | P |
| (1,1,0,d,0) | SG 1 by Four III.2 |
| (1,0,1,d,0) | P |
| (1,0,1,0,d) | Merge the first zero with an adjacent 1 to (1,1,0,d), SG 2 by Four I.6 |

The first three are its three positive-increment decrements. The first two
adjacent edges merge to row four, the next two to row five, and the final
edge to row six. Final-increment deletion also gives row six. Thus no
option has been omitted, and all multiplicities are accounted for.

The four zero assertions are fixed-DFA identities. The prefixes (1,0),
(1,0,0,0), (1,0,1,0), and (1,0,1) have states 7, 7, 2, and 5,
respectively. An odd E-run sends 7 or 5 to 8, and NN sends 8 to accepting
state 2. An even E-run d-1>=2 fixes 2, and NN again ends at 2. Hence all
four statements hold uniformly, including d=3.

The complete option set contains 0 and 1 and contains no 2, proving (3).
Therefore the second leading decrement of C_d satisfies
$$
 G(1,0,1,0,d,0,1)\ne2,
\tag{4}
$$
because deleting its final 1 reaches T_d. Its exact value is not needed.

## 3. The terminal-decrement child has value one

Let
$$
 H_d=(1,1,1,0,d,0,0)\qquad(d\ge3\text{ odd}).
$$
Then
$$
 \boxed{G(H_d)=1.}
\tag{5}
$$
Here is its complete distinct option list, with eight rows:

| Child | Information excluding SG 1 |
|---|---|
| (1,1,0,d,0,0) | Drop the final zero to (1,1,0,d,0), SG 1 by Four III.2 |
| (1,0,1,0,d,0,0) | P |
| (1,1,0,0,d,0,0) | P |
| (1,1,1,0,d-1,0,0) | P |
| (2,1,0,d,0,0) | P |
| (1,2,0,d,0,0) | Merge its initial 1 and 2 to (3,0,d,0,0), SG 1 by Old Corollary 1.1 |
| (1,1,1,d,0,0) | Merge its first two 1s to (2,1,d,0,0), SG 1 by First Section 3.1 |
| (1,1,1,0,d,0) | P |

The first four rows are decrements of the four positive increments.
Merging the first two left 1s gives row five; merging the second and third
left 1s gives row six. Either edge incident to the first zero gives row
seven. Either edge incident to the final zero block gives row eight,
as does deleting the final zero. This exhausts all legal moves.

For row six, the reply (3,0,d,0,0) has boundary length d+8, which is odd,
begins with EEE, and ends with NNN. Old Corollary 1.1 therefore gives value
1. For row seven, the already-proved positive reply is used directly;
we do not assign a zero value to that child.

The remaining five P claims can all be read from the short DFA table in
Section 5. Thus H_d has a zero option and no option of value 1. Its mex is
1, proving (5).

## 4. Complete ten-child mex for C_d

For odd d>=3, all distinct children of C_d=(1,1,1,0,d,0,1) appear below:

| Move class | Child | Value or legal reply excluding SG 2 |
|---|---|---|
| Decrement first left 1 and trim | (1,1,0,d,0,1) | P, DFA final state 14 |
| Decrement second left 1 | (1,0,1,0,d,0,1) | Drop final 1 to T_d, SG 2 by Section 2 |
| Decrement third left 1 | (1,1,0,0,d,0,1) | Drop final 1 to (1,1,0,0,d,0), SG 2 by Four I.6 |
| Decrement d | (1,1,1,0,d-1,0,1) | Decrement third left 1 to (1,1,0,0,d-1,0,1), SG 2 as justified below |
| Decrement final 1 | H_d=(1,1,1,0,d,0,0) | SG 1 by Section 3 |
| Merge first two left 1s | (2,1,0,d,0,1) | Merge initial 2 and 1 to (3,0,d,0,1), SG 2 by Four I.4.3 |
| Merge second and third left 1s | (1,2,0,d,0,1) | Merge initial 1 and 2 to the same SG-2 position |
| Merge at either edge of first zero | (1,1,1,d,0,1) | Merge third left 1 with d to (1,1,d+1,0,1), SG 2 by S2 Section 3 |
| Merge at either edge of second zero | (1,1,1,0,d,1) | At least 3 by Zero Section 4 |
| Delete final increment | (1,1,1,0,d,0) | P, DFA final state 2 |

For the central-decrement reply put c=d-1. If d>=5, c>=4 is even,
and the target (1,1,0,0,c,0,1) is the C-prefix F value from Four I.7.
If d=3, the target is exactly (1,1,0,0,2,0,1), whose value 2 was proved
separately in Closure Section 3.6. Thus the smallest parameter is covered
without extending the old c>=4 theorem by assumption.

For the first-zero merge reply, d+1>=4 is even even when d=3, so the S2
input is always inside its stated domain. Four I.4.3 also includes d=3.
Every reply above is a single legal move from the displayed child.

There are five positive-increment decrements, four distinct merge targets,
and one final deletion. The two duplicate merge pairs are exactly the two
edges surrounding each zero. The ten displayed compositions are pairwise
different for every d>=3, including d=3. Hence the table is the complete
option set, not just a list of selected witnesses.

It contains value 0 (first or last row) and value 1 (the H_d row).
Every row excludes value 2. Therefore
$$
 G(C_d)=\operatorname{mex}\{G(Y):Y\text{ is a child of }C_d\}=2.
$$
This proves (1) and, by the penultimate-1 decrement of Z_d, proves (2).

## 5. Explicit uniform DFA identities used above

Write word(p) for the boundary word of an increment prefix p. The
following fixed prefix states follow from the already-adopted transition
table:

| Prefix p | State after word(p) |
|---|---:|
| (1,0) | 7 |
| (1,0,0,0) | 7 |
| (1,0,1) | 5 |
| (1,0,1,0) | 2 |
| (1,1,0) | 13 |
| (1,1,0,0) | 10 |
| (1,1,1,0) | 7 |
| (2,1,0) | 2 |

For every odd d>=3 and every positive even c, the E-run identities are:

| Starting state | Run | State after run | Reason the range is unbounded |
|---|---|---:|---|
| 7 | E^d | 8 | E sends 7 to 8; EE fixes 8 |
| 5 | E^d | 8 | E sends 5 to 8; EE fixes 8 |
| 2 | E^d | 4 | E sends 2 to 4; EE fixes 4 |
| 10 | E^d | 4 | EEE sends 10 to 4; EE fixes 4 |
| 13 | E^d | 15 | E sends 13 to 15; EE fixes 15 |
| 2 | E^c | 2 | EE fixes 2 |
| 7 | E^c | 5 | EE sends 7 to 5; EE fixes 5 |

The required suffix identities are
$$
 \delta^*(8,NN)=2,\quad
 \delta^*(2,NN)=2,\quad
 \delta^*(4,NNN)=2,\quad
 \delta^*(5,NNN)=2,\quad
 \delta^*(15,NNEN)=14.
$$
These give the four P rows for T_d, the five P rows for H_d, and the two
P rows for C_d as follows:

| Family / child | Prefix state | E-run output | Remaining suffix | Final state |
|---|---:|---:|---|---:|
| T child (1,0,d,0) | 7 | 8 | NN | 2 |
| T child (1,0,0,0,d,0) | 7 | 8 | NN | 2 |
| T child (1,0,1,0,d-1,0) | 2 | 2 | NN | 2 |
| T child (1,0,1,d,0) | 5 | 8 | NN | 2 |
| H child (1,0,1,0,d,0,0) | 2 | 4 | NNN | 2 |
| H child (1,1,0,0,d,0,0) | 10 | 4 | NNN | 2 |
| H child (1,1,1,0,d-1,0,0) | 7 | 5 | NNN | 2 |
| H child (2,1,0,d,0,0) | 2 | 4 | NNN | 2 |
| H/C child (1,1,1,0,d,0) | 7 | 8 | NN | 2 |
| C child (1,1,0,d,0,1) | 13 | 15 | NNEN | 14 |

The repeated H/C row is one identity used twice. All final states are
accepting. The E^d identities are algebraic finite-state identities with
EE cycles; they do not depend on checking a bounded list of d values.

## 6. Consequence and exact remaining boundary

The user's proposed move has now been verified on its full stated domain:
$$
 (1,1,1,0,d,1,1)\longrightarrow(1,1,1,0,d,0,1),\qquad
 G(1,1,1,0,d,0,1)=2.
$$
At d=5 this closes the third internal-left-zero exclusion from X5(4,2).
The four remaining conditions from the previous checkpoint consequently
reduce to these three:

- G(1,0,1,1,5,1,1) is not 2;
- G(1,1,0,1,5,1,1) is not 2;
- G(1,1,2,5,1,1) is not 2.

The parent already has SG-0 and SG-1 options. Therefore G(X5(4,2))=2
if and only if these three children all avoid 2. None of these three
exclusions is asserted here. The full u=4 strip, the general even-even
X5 theorem, and general Q conclusions remain open.

The earlier failed reply Z_d -> (1,1,1,0,d,1) remains failed: that child
has value at least 3. The successful internal decrement proved here
uses a different child and does not alter the failed-route certificate.
