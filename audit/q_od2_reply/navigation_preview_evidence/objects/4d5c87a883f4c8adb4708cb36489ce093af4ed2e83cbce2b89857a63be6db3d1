# Q module: the last left-merge reply and the four-left-one base

**Status:** proved by complete symbolic mex arguments on the stated domains.
**Input checkpoint:** [a388675](https://github.com/hang4309/open-math-research/commit/a38867595284c3eb0d2bc1a6f8de761e0f88ddef).

For odd d>=3 put
$$
M_d=(1,1,2,d,1,1),\qquad L_d=(1,1,2,d,1).
$$
We prove
$$
\boxed{G(L_d)=2,\qquad G(M_d)\ne2\quad(d\ge3\text{ odd}).}
\tag{1}
$$
The second assertion follows by deleting the last 1. No exact value
of M_d is claimed.

Combining (1) with the two independent new left-zero replies and
the established inputs gives
$$
\boxed{G(X_d(4,2))=2\quad(d\ge5\text{ odd}),}
\qquad X_d(a,b)=(1^a,d,1^b).
\tag{2}
$$
In particular G(X5(4,2))=2. The proof of (1) does not use (2) or
either new left-zero note; the combination is made only in Section 4.

## 1. Exact old inputs for the terminal reply

From the [Interface proof](CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md):
$$
G(E_c)=1\ (c\ge1\text{ odd}),\qquad
G(E_c)=2\ (c\ge2\text{ even}),\qquad E_c=(1,1,1,c,1),
$$
and, from its Section 2,
$$
G(2,d,1)=2\quad(d\ge1\text{ odd}).
$$
From [S2 Section 2.2](CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md),
$$
G(1,1,2)=2.
$$
These are already proved positive values. All zero statements use
the adopted complete P/N DFA, not a new automaton or SG evaluator.

## 2. Complete ten-child mex for L_d

The legal increment rules are positive decrement with leading-zero
trimming, adjacent merge, and final-increment deletion.

| Move | Child | Information excluding SG 2 |
|---|---|---|
| Decrement first 1 and trim | (1,2,d,1) | Decrement its first 1 and trim to (2,d,1), of value 2 |
| Decrement second 1 | (1,0,2,d,1) | P |
| Decrement 2 | (1,1,1,d,1)=E_d | SG 1 |
| Decrement d | (1,1,2,d-1,1) | Decrement its 2 to E_(d-1), of value 2 |
| Decrement final 1 | (1,1,2,d,0) | P |
| Merge first two 1s | (2,2,d,1) | P |
| Merge second 1 with 2 | (1,3,d,1) | P |
| Merge 2 with d | (1,1,d+2,1) | P |
| Merge d with final 1 | (1,1,2,d+1) | P |
| Delete final 1 | (1,1,2,d) | Delete d to (1,1,2), of value 2 |

There are five positive-coordinate decrement types, four adjacent
merges and one last deletion. They give ten different compositions
throughout odd d>=3. The parameter d-1 is even and at least 2,
so its E_(d-1) reply includes the d=3 endpoint through the already
proved E_2 value. All three displayed response moves are legal.

The six P children are verified below. The table contains an SG-0
option and the SG-1 option E_d, and every option avoids SG 2.
Its mex is 2, proving G(L_d)=2 and then (1).

## 3. Uniform P identities

For the existing DFA, the following fixed prefix states hold:
$$
\delta(0,\operatorname{word}(1,0,2))=2,\qquad
\delta(0,\operatorname{word}(1,1,2))=5,
$$
$$
\delta(0,\operatorname{word}(2,2))=2,\qquad
\delta(0,\operatorname{word}(1,3))=14,\qquad
\delta(0,\operatorname{word}(1,1))=10.
$$
For odd d>=3, E^d sends 2 to 4 and 5 to 8. From 14 it sends
14 to 16, since one E reaches 16 and EE fixes 16.
From 10, E^(d+2) reaches 4: EEE reaches 4 and EE fixes 4.
Finally E^(d+1) fixes 5. All run statements have a fixed seed
and an EE loop and therefore hold without a parameter bound.

| Child | Prefix state | E-run output | Suffix | Final state |
|---|---:|---:|---|---:|
| (1,0,2,d,1) | 2 | 4 | NEN | 2 |
| (1,1,2,d,0) | 5 | 8 | NN | 2 |
| (2,2,d,1) | 2 | 4 | NEN | 2 |
| (1,3,d,1) | 14 | 16 | NEN | 14 |
| (1,1,d+2,1) | 10 | 4 | NEN | 2 |
| (1,1,2,d+1) | 5 | 5 | N | 2 |

Both 2 and 14 are accepting. In particular the fourth row follows
16 -> 9 -> 11 -> 14 under NEN; a rejecting intermediate state
does not affect the final P classification.

## 4. Full mex of X_d(4,2) for odd d>=5

This section uses the following additional proved inputs:

- [Old](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md), including the odd-spike
  odd-outer-total P theorem and the OAE-prefix SG-1 terminal-zero lift.
- [Closure](CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md), including
  G(1^4,c,1^q,0,1)=2 for even c>=4, q>=0, and
  G(X_c(4,b))!=2 for even c>=4, b>=1.
- [Interface](CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md):
  G(X_c(3,2))!=2 for every even c>=2.
- [First merge](CRIM4_Q_FIRST_LEFT_MERGE.md):
  G(2,1,1,d,1,1)=1 for odd d>=3.
- [Terminal two](CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md):
  G(1,2,1,d,2)=2 for odd d>=3.
- [Earlier C reply](CRIM4_Q_LEFT_ZERO_C_REPLY.md):
  G(1,1,1,0,d,1,1)!=2 for odd d>=3.
- [First-zero terminal reply](CRIM4_Q_FIRST_ZERO_LAST_REPLY.md):
  G(1,0,1,1,d,1,1)!=2 for odd d>=3.
- [Second-zero terminal reply](CRIM4_Q_SECOND_ZERO_LAST_REPLY.md):
  G(1,1,0,1,d,1,1)!=2 for odd d>=3.

The last two notes are independent of this section and of (1).
For X_d(4,2)=(1,1,1,1,d,1,1), the complete distinct option list is:

| Move | Child | Information excluding SG 2 |
|---|---|---|
| Decrement first left 1 and trim | (1,1,1,d,1,1) | Odd-spike odd-outer-total P |
| Decrement second left 1 | (1,0,1,1,d,1,1) | First-zero terminal reply |
| Decrement third left 1 | (1,1,0,1,d,1,1) | Second-zero terminal reply |
| Decrement fourth left 1 | (1,1,1,0,d,1,1) | Earlier C reply |
| Decrement d | X_(d-1)(4,2) | Closure, since d-1>=4 is even |
| Decrement penultimate 1 | (1,1,1,1,d,0,1) | Decrement d to (1^4,d-1,0,1), SG 2 by Closure |
| Decrement final 1 | (1,1,1,1,d,1,0) | SG 1 by Old's OAE-prefix terminal-zero lift |
| Merge first two left 1s | (2,1,1,d,1,1) | SG 1 by First merge |
| Merge second and third left 1s | (1,2,1,d,1,1) | Merge final two 1s to (1,2,1,d,2), SG 2 by Terminal two |
| Merge third and fourth left 1s | (1,1,2,d,1,1) | Delete final 1 to L_d=2 by (1) |
| Merge fourth left 1 with d | X_(d+1)(3,2) | Interface, since d+1 is even and at least 6 |
| Merge d with first right 1 | X_(d+1)(4,1) | Closure, since d+1>=6 is even |
| Merge final two 1s | (1,1,1,1,d,2) | Merge second and third left 1s to (1,2,1,d,2), SG 2 |
| Delete final 1 | (1,1,1,1,d,1) | Odd-spike odd-outer-total P |

All seven increments are positive. Their seven decrements, six adjacent
merges and one final deletion produce fourteen distinct children for
every odd d>=5. Thus the list is complete. The first or last row gives
zero, the seventh or eighth gives one, and every row excludes two.
This proves (2) by mex.

The restriction d>=5 is essential to the present proof's inputs:
the central c=d-1 and the right-zero reply both invoke Closure at
even c>=4. This section does not establish the d=3 extension.

As an immediate response corollary, for every even c>=4,
$$
\boxed{G(X_c(5,2))\ne2.}
\tag{3}
$$
Merge its fifth left 1 with c to reach X_(c+1)(4,2), whose value is
2 by (2), since c+1>=5 is odd. In particular G(Q(5,2))!=2.
This is an exclusion only; no exact Q value is assigned.

## 5. Research boundary after this base

The three formerly remaining exclusions at X5(4,2) are all closed
by the three independent terminal-deletion reply proofs.
Consequently X5(4,2)=2 is now established, with the stronger
odd-d>=5 formula (2).

This does not prove the entire u=4 strip for larger even right sides.
The next natural fixed case is X5(4,4), or a uniform induction on
positive even right-side length using the new v=2 base. Such a step
must still exhaust all of its internal zero and merge children.
No value for those unproved families is presumed here.

The general even-even X5 theorem, general Q!=2, exact Q=3 and the
original staircase conclusion remain open. For even u>=6,v=0,
the SG-1 witness is still missing. No SG recursion, parameter scan,
old finite certificate rerun, or formal proof certification is used.
