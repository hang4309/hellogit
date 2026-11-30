# Q module: the first internal-left-zero child has a terminal reply

**Status:** proved by complete symbolic mex arguments on the stated domains.
**Input checkpoint:** [a388675](https://github.com/hang4309/open-math-research/commit/a38867595284c3eb0d2bc1a6f8de761e0f88ddef).

For every odd d>=3 define, locally in this note,
$$
A_d=(1,0,1,1,d,1,1),\qquad K_d=(1,0,1,1,d,1).
$$
This K_d is the terminal-deletion reply for the first internal left zero.
It is different from the K_d=(1,1,1,0,d,1) used in the earlier
left-zero boundary note. Complete tuples, rather than matching names,
determine every reference below.

We prove
$$
\boxed{G(K_d)=2\quad(d\ge3\text{ odd}).}
\tag{1}
$$
Deleting the final 1 of A_d is a legal move to K_d, so
$$
\boxed{G(A_d)\ne2\quad(d\ge3\text{ odd}).}
\tag{2}
$$
No exact value of A_d is required or asserted. At d=5 this closes the
first of the three remaining child exclusions for X5(4,2).

The superficially analogous penultimate-1 decrement does not supply
an SG-2 reply here. Its target
$$
A_d^*=(1,0,1,1,d,0,1)
$$
can merge away its last internal zero to K_d. Hence (1) also proves
$$
\boxed{G(A_d^*)\ne2\quad(d\ge3\text{ odd}).}
\tag{3}
$$
Thus the successful reply is terminal deletion. The older proved
internal-zero reply C_d=(1,1,1,0,d,0,1) remains valid for its own
different parent; it is neither redone nor generalized by a zero shift.

## 1. Previously established inputs

Only the following positive values are needed:

1. From the [three-left-one interface proof](CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md),
   for E_c=(1,1,1,c,1),
   $$
   G(E_c)=1\quad(c\ge1\text{ odd}),\qquad
   G(E_c)=2\quad(c\ge2\text{ even}).
   \tag{4}
   $$
2. From [S2 Section 2.1](CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md),
   $$
   G(1,c,1)=2\quad(c\ge2\text{ even}).
   \tag{5}
   $$
3. From S2 Section 2.2, G(1,1,c)=2 for positive even c.
   Conjugation of the fixed prefix
   $$
   \Pi=(1,0,1,1)
   $$
   is (1,1,2), so
   $$
   \boxed{G(\Pi)=2.}
   \tag{6}
   $$
   Explicitly, its boundary word ENNENEN becomes ENENEEN under
   reverse-and-exchange E/N, which is the word of (1,1,2).

All zero assertions below use the already-adopted complete P/N DFA.
The accepting states are {0,1,2,4,10,14,16}. The original DFA theorem
and the older positive-value proofs are inputs, not results reproved
by this note. Neither an arbitrary OAE positive-value preservation
claim nor any unresolved X5/Q statement is used.

## 2. Complete ten-child mex proof for K_d

The legal increment moves are positive decrement with leading-zero
trimming, adjacent merge, and final-increment deletion. The complete
distinct option list of K_d is:

| Move class | Child | Information excluding SG 2 |
|---|---|---|
| Decrement first 1 and trim both leading zeros | (1,1,d,1) | P |
| Decrement the 1 immediately after the zero | (1,0,0,1,d,1) | P |
| Decrement the next left 1 | (1,0,1,0,d,1) | P |
| Decrement d | (1,0,1,1,d-1,1) | Merge either edge of its zero to E_(d-1), of value 2 by (4) |
| Decrement final 1 | (1,0,1,1,d,0) | P |
| Merge either edge of the zero | (1,1,1,d,1)=E_d | SG 1 by (4) |
| Merge the two adjacent left 1s | (1,0,2,d,1) | P |
| Merge the left 1 adjacent to d with d | (1,0,1,d+1,1) | Decrement first 1 and trim both leading zeros to (1,d+1,1), of value 2 by (5) |
| Merge d with final 1 | (1,0,1,1,d+1) | P |
| Delete final increment | (1,0,1,1,d) | Delete d to reach Pi=(1,0,1,1), of value 2 by (6) |

There are five positive-coordinate decrements, five adjacent merges,
and one final deletion. The first two adjacent merges, at the two
edges of the single zero, coincide. All other displayed targets are
different throughout d>=3. Thus eleven formal move types give exactly
ten distinct children. These are move types in increment notation;
multiple columns can induce the same positive-coordinate decrement.

In row four, d-1>=2 is even, so the interface theorem applies also
when d=3: the reply is exactly E_2=(1,1,1,2,1), already of value 2.
In row eight, d+1>=4 is even, so (5) applies without a boundary
exception. All three displayed replies are one legal move from their
respective child. No induction on K_d is involved.

The six P assertions are verified uniformly in Section 3. Therefore
the option set contains 0, contains 1 through E_d, and contains no 2.
Consequently
$$
G(K_d)=\operatorname{mex}\{G(Y):K_d\longrightarrow Y\}=2.
$$
This proves (1) on the entire stated odd-parameter domain.

## 3. Uniform DFA identities for the six zero children

Let word(p) be the boundary word of the increment prefix p.
The following fixed prefix states are read from the existing DFA:

| Prefix p | Boundary word | State |
|---|---|---:|
| (1,1) | ENEN | 10 |
| (1,0,0,1) | ENNNEN | 10 |
| (1,0,1,0) | ENNENN | 2 |
| (1,0,1,1) | ENNENEN | 5 |
| (1,0,2) | ENNEEN | 2 |

For every odd d>=3 the needed E-run identities are:

- From state 10, EEE reaches 4 and EE fixes 4; hence E^d reaches 4.
- From state 2, E reaches 4 and EE fixes 4; hence E^d reaches 4.
- From state 5, E reaches 8 and EE fixes 8; hence E^d reaches 8.
- From state 5, EE returns to 5; hence E^(d+1) reaches 5.

The first identity explicitly needs an odd run of length at least
three. None of these assertions is extrapolated from a bounded list
of parameter values. The suffix transitions are
$$
4\xrightarrow{NEN}2,\qquad
8\xrightarrow{NN}2,\qquad
5\xrightarrow{N}2.
$$
They give:

| Child from Section 2 | Prefix state | State after E-run | Remaining suffix | Final state |
|---|---:|---:|---|---:|
| (1,1,d,1) | 10 | 4 | NEN | 2 |
| (1,0,0,1,d,1) | 10 | 4 | NEN | 2 |
| (1,0,1,0,d,1) | 2 | 4 | NEN | 2 |
| (1,0,1,1,d,0) | 5 | 8 | NN | 2 |
| (1,0,2,d,1) | 2 | 4 | NEN | 2 |
| (1,0,1,1,d+1) | 5 | 5 | N | 2 |

Every row ends in accepting state 2 and is therefore P. This completes
the zero claims used in the mex proof without an SG evaluator or
parameter scan.

## 4. Consequences and remaining scope

The original target A_d has a terminal-deletion option of value 2,
so (2) follows directly. The attempted internal-zero reply A_d^*
also has K_d as an option (merge the zero with d or with the final 1),
so its value is not 2, proving (3). No exact positive value of A_d
or A_d^* is inferred from these exclusions.

At the input checkpoint, X5(4,2) had fourteen distinct children,
eleven already known not to have value 2. This note closes one more,
namely A_5=(1,0,1,1,5,1,1). Combining it with that checkpoint leaves
exactly these two exclusions:
$$
G(1,1,0,1,5,1,1)\ne2,\qquad
G(1,1,2,5,1,1)\ne2.
$$
Since the parent already has zero and one witnesses, G(X5(4,2))=2
is equivalent to those two exclusions together. This note proves
neither of them. It does not establish the entire u=4 strip, the
general even-even X5 theorem, general Q!=2, or exact Q=3.

The argument contains no SG recursion, finite-parameter sweep, rerun
of an old certificate, or new automaton theorem.
