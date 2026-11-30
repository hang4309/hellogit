# Q module: two short replacement families for the R prefix

**Status:** proved symbolic lemmas on the stated domains.
**Fixed input checkpoint:** 064d7b7d2f1e389a07e329b8e4357ba1e5895bed.

We prove
$$
\boxed{G(3,0,c,3)=2\quad(c\ge2\text{ even}),}
\tag{1}
$$
$$
\boxed{G(3,0,d,2,1)=2\quad(d\ge3\text{ odd}).}
\tag{2}
$$
These are replacement replies for the two short R-prefixed E/J
obstructions. No R E/J/X or A E/X value is assumed in this note.
All auxiliary names below are local.

## 1. Fixed mathematical inputs

Use these abbreviations:

- **Four:** [four-left-one prefix reduction](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md).
- **Old:** [positive auxiliary lemmas](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md).
- **Support:** [terminal-two support](CRIM4_Q_TERMINAL_TWO_SUPPORT.md).
- **Rules:** [composition game](CRIM4_COMPOSITION_GAME.md).

The required established positive values, with their exact domains, are:

| Fixed input | Domain and source |
|---|---|
| G(2,0,c)=2 | positive even c, Four I.2 |
| G(2,0,d)=1 | positive odd d, Four I.2 |
| G(3,c)=2 | positive even c, Four I.3's elementary two-row statement |
| G(3,0)=2 | the fixed rectangle used in Four I.4.1 |
| G(2,0,0,c)=3 for odd c and 0 for even c | positive c, Four I.6's M_c formula |
| G(U_c)=G(3,0,c,1)=2 | even c>=2, Four I.4.1 |
| G(W_d)=G(3,0,d,0,1)=2 | odd d>=3, Four I.4.3 |
| G(2,0,d,2)=2 | odd d>=3, Support Section 4 |
| G(F_(3,2)(0))=G(3,0,0,1)=2 | Old Theorem 4, d=3,k=2,q=0 |
| G(E_c(0))=G(c,2,1)=2 | even c>=4, Old Lemma 6.2 |

These source theorems are accepted inputs, not reproved here.
The legal increment moves are positive decrement, adjacent merge,
and final-increment deletion. Each table below lists the complete
distinct child set, collapsing duplicate merges beside zeros.

For P facts we use the fixed seventeen-state automaton already adopted
in Old. Its relevant transition fragment is

| State | E | N | Accepting |
|---|---:|---:|---|
| 2 | 4 | 5 | yes |
| 4 | 2 | 8 | yes |
| 5 | 8 | 2 | no |
| 8 | 5 | 5 | no |

From the initial state, EE reaches 2, EEE reaches 4, EEE N reaches 8,
and EEE NN reaches 5. EE fixes each of 2,4,5,8. Thus statements
below involving any even or odd E-run follow from a seed plus the
EE loop for all lengths, not from checking a bounded list of values.
Automaton state 2 denotes a P position, not SG 2.

## 2. A restricted terminal-two value one

Put V_c=(3,0,c,2), for positive even c. Its complete six distinct
children are:

| Child | Value or P certificate |
|---|---|
| (2,0,c,2) | P, final DFA state 2 |
| (3,0,c-1,2) | P, final DFA state 2, including c=2 |
| (3,0,c,1) | U_c, SG 2 by Four I.4.1 |
| (3,c,2), from either zero-adjacent merge | P, final DFA state 2 |
| (3,0,c+2) | P, final DFA state 2 |
| (3,0,c), by final deletion | P, final DFA state 2 |

For the five P families, substitute c=2+2h with arbitrary h>=0.
The transition fragment above gives state 2 in every case. For
example EEE NN reaches 5; an odd E-run reaches 8; N EE N then
reaches 2, proving the second row even at c-1=1. The first row
starts EE NN at state 2, and E^even N EE N returns to 2.
The fourth starts EEE N at 8, and E^even N EE N reaches 2.
The last two start EEE NN at 5, and E^even N reaches 2.

Consequently the option-value set is exactly {0,2}, and
$$
\boxed{G(V_c)=1\quad(c\ge2\text{ even}).}
\tag{3}
$$

## 3. Three fixed short bases

First, T=(3,0,0,2) has precisely four distinct children:

| Child | Established value |
|---|---:|
| (2,0,0,2) | 0 by Four I.6 |
| (3,0,0,1) | 2 by the bare F theorem |
| (3,0,2), from all three adjacent merges | 0 by the even-row DFA identity in Section 2 |
| (3,0,0), by final deletion | 0 by protected EE/NN ends at even length |

Thus G(T)=mex{0,2}=1.

Second, L=(3,0,3) has precisely four distinct children:

| Child | Established value |
|---|---:|
| (2,0,3) | 1 by Four I.2 |
| (3,0,2) | 0 by Section 2's DFA identity |
| (3,3), from either adjacent merge | 0: EEE N EEE N ends at accepting state 2 |
| (3,0), by final deletion | 2 by the fixed rectangle input |

Thus G(L)=mex{0,1,2}=3.

Finally, B=(3,0,0,3) has precisely four distinct children:

| Child | Established value |
|---|---:|
| (2,0,0,3) | 3 by Four I.6 |
| (3,0,0,2) | 1 by the first short base above |
| (3,0,3), from all three adjacent merges | 3 by the second short base above |
| (3,0,0), by final deletion | 0 by protected ends |

Therefore
$$
\boxed{G(3,0,0,3)=2.}
\tag{4}
$$
These are complete short mex arguments from fixed inputs. No recursive
SG program or expansion of an unclassified game tree is used.

## 4. The even-central last-three family

Let K_c=(3,0,c,3), with even c>=2. Induct on c in steps of two.
Its complete six distinct children and exclusions are:

| Child | Value or one legal reply to SG 2 |
|---|---|
| (2,0,c,3) | Delete final 3 to (2,0,c), SG 2 |
| (3,0,c-1,3), c>=4 | Decrement c-1 to c-2, reaching K_(c-2), SG 2 by induction |
| (3,0,1,3), c=2 | Decrement its 1 to reach (3,0,0,3), SG 2 by (4) |
| (3,0,c,2) | V_c, SG 1 by (3) |
| (3,c,3), from either zero-adjacent merge | Delete final 3 to (3,c), SG 2 |
| (3,0,c+3) | Delete its last increment to (3,0), SG 2 |
| (3,0,c), by final deletion | SG 0 by the even-row DFA identity |

The two central-decrement rows partition one child type; there are
six distinct children at each parameter. All even-row calls allow
c=2. The inductive call has c-2>=2 and the same even parity.
Zero and one occur, and every other child avoids two. The complete
mex is two, proving (1) for all positive even c.

## 5. The odd-central terminal-two-one family

Let H_d=(3,0,d,2,1), with odd d>=3. Its final deletion gives
(3,0,d,2), a P position: from state 5 after EEE NN, an odd E-run
reaches 8, then N EE N reaches accepting state 2.

Its final decrement gives N_d=(3,0,d,2,0), of SG 1. Indeed the
whole boundary word begins EEE, ends NN and has odd length d+10.
Every deletion other than one of the last two N's preserves EE/NN
and has even length, hence is P. Either exceptional N deletion
gives the same P child (3,0,d,2) just checked. Every child is P,
so the mex of N_d is 1. This is an NN proof on the whole word;
no NNN-only positive-value lemma is being applied to it.

The complete eight distinct H_d children are:

| Child | Value or one legal reply to SG 2 |
|---|---|
| (2,0,d,2,1) | Delete final 1 to (2,0,d,2), SG 2 by Support |
| (3,0,d-1,2,1) | Merge adjacent d-1 and 2 to U_(d+1)=(3,0,d+1,1), SG 2 |
| (3,0,d,1,1) | Decrement the penultimate 1 to W_d=(3,0,d,0,1), SG 2 |
| (3,0,d,2,0) | N_d, SG 1 by the preceding paragraph |
| (3,d,2,1), from either zero-adjacent merge | Merge 3 and d to (d+3,2,1)=E_(d+3)(0), SG 2 by Old |
| (3,0,d+2,1) | Decrement d+2 to d+1, reaching U_(d+1), SG 2 |
| (3,0,d,3) | Decrement d to d-1, reaching K_(d-1), SG 2 by (1) |
| (3,0,d,2), by final deletion | SG 0 by the DFA identity |

Every reply is a single move. The target domains are odd d>=3 for
Support and W_d, even d+1>=4 for U, even d+3>=6 for bare E, and
even d-1>=2 for K. Thus the smallest d=3 case is explicitly covered.
The children include zero and one and exclude two, proving (2).

## 6. Dependency boundary

The dependency order is fixed old inputs, then V and the three short
bases, then the even K induction, then H. H does not depend on an
R-prefixed E/J/X value or an A-prefixed E/X value. In particular,
using the bare E_(d+3)(0) input in the zero-removal row is distinct
from using the new R-prefixed E theorem these replies will support.

The theorem domains are c>=2 even for K and d>=3 odd for H. This
note does not itself prove the selected R target or X_d(4,4).
It supplies two exact value-two input families for those subsequent
complete mex arguments. General Q and the staircase claim remain
outside the conclusions of this note.
