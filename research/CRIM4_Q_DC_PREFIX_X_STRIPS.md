# Q module: complete odd-spike strips after D and C

**Status:** proved by complete symbolic mex arguments on the stated domains.
**Input checkpoint:** ab45922aec042178ac06f29c9feb0e1c6838ca04.

All prefix and auxiliary names in this note are local. Put
$$
S=(1,1),\qquad D=(2,0),\qquad C=(1,1,0,0),
$$
and write P meld W for concatenation of their canonical boundary words.
We prove the two complete strips
$$
\boxed{G(P\diamond(d,1^n))=2
\quad(P\in\{D,C\},\ d\ge5\text{ odd},\ n\ge4\text{ even}).}
\tag{1}
$$
In particular the value-two C-prefixed strip supplies legal replies
from two internal-left-zero children of X_d(4,n).
This result does not include the different prefix R=(3,1), the
whole four-left-one strip, or arbitrary OAE prefixes.

## 1. Fixed inputs and the finite prefix order

Use these source abbreviations:

- **Old:** [positive auxiliary lemmas](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md).
- **S2:** [two-left-one lemmas](CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md).
- **Four:** [four-left-one reduction](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md).
- **Support:** [terminal-two support](CRIM4_Q_TERMINAL_TWO_SUPPORT.md).
- **First:** [first-left-merge proof](CRIM4_Q_FIRST_LEFT_MERGE.md).
- **Two-gap:** the independent [two-gap prefix lift](CRIM4_Q_FOUR_LEFT_TWO_GAPS.md),
  approved final SHA-256
  123ec6148083ada4af4b1b15d160027b31175b3b7eeca7fcdd7c4456d9e55a96.

Two-gap uses only fixed old F inputs, the already-proved bare/S2 Z
values, and finite prefix contractions; it does not use any theorem
proved in the present note. Only its D and C cases are needed here.

For the whole note, prove all assertions first for P=D and then for
P=C. The exact paired-prefix table from Four I.1 is:

| Prefix | E-pair outcomes | N-pair outcomes |
|---|---|---|
| D | empty prefix | empty prefix, initial suffix increment raised by 2 |
| C | empty prefix | S or D |

The old structural proof guarantees that the second deletion is
legal after any first prefix-letter deletion, including a deletion
representing the prefix/suffix interface merge. Consequently, if a
suffix family has value j after all the listed contracted prefixes,
and at the displayed even central shifts, every current prefix-move
child avoids j. This is a finite closure through empty,S,D,C, not
an unrestricted positive-value preservation assertion.

The bare and S-prefixed versions of all auxiliary families below
are old inputs: F, B, M, E, J and terminal-two T(1),T(2) are in
Old Sections 4,6,7 and S2 Sections 3--6; the bare and S odd-spike
strips are Old Theorem 8 and S2 Theorem 7. All use odd d>=5 or
even c>=4 on the domains repeated below. Every initial spill is
even, so it stays within the appropriate domain.

The following additional short inputs are important at zero-length
run boundaries; none is inferred from a failed R/S4 analogue:

| Input, for P=D or C | Exact domain | Source |
|---|---|---|
| G(P meld(c))=2 | positive even c | Four I.2 for D; Four I.6 for C |
| G(P meld(d,0))=2 | odd d>=3 | Four I.2 for D; Four I.6 for C |
| G(P meld(d,2))=2 | odd d>=3 | Support Section 4 for D; First Section 5, item 1, for C |
| G(P meld F_{c,1}(q))=2 | even c>=4, q>=0 | Four I.2 and I.7 |
| G(P meld F_{d,2}(q))=2 | odd d>=5, q>=0 | Four I.2 and I.7 |
| G(P meld Z_d(p,q))=2 | odd d>=5, p,q>=0 | Independent Two-gap theorem |

Here F_{c,k}(q)=(c,1^q,0^k,1) and
Z_d(p,q)=(d,1^p,0,1^q,0,1).
D,C,S are OAE. We use Old's P preservation only for canonical P
suffixes starting with EE, and the explicitly established protected-ends
SG-1 lift from Four I.1 only when the suffix really ends with NNN.
The different NN suffix required for E is treated separately in Section 3.

## 2. Even-spike exclusions and the B/M lifts

### 2.1 Even-spike exclusion for every positive right side

For every even c>=4 and b>=1,
$$
G(P\diamond(c,1^b))\ne2.\tag{2}
$$
If b=1, delete its final 1 to the even-row input P meld(c), of value 2.
If b>=2, decrement the penultimate tail 1 to
P meld F_{c,1}(b-2), of value 2. Both are one legal move.
This establishes (2) before any new E or X theorem is used.

### 2.2 B has value one

For even c>=4 and q>=0 let
$$
B_c(q)=(c,1^q,0,2),\qquad M_c(q)=(c,1^q,0,3).
$$
We first prove
$$
G(P\diamond B_c(q))=1.\tag{3}
$$
All prefix children avoid 1 by the finite contraction table and
the bare/S versions, or the completed D version when P=C.
The initial shift c+2 retains even c>=4.

Among suffix moves, decrementing the final 2 reaches the old
P-prefixed F_{c,1}(q) of value 2. Old Lemma 6.1 proves, by its
complete symbolic B-option classification, that every other bare
suffix child is P and still starts with EE. The smallest possible
initial increment is c-1>=3, so the EE condition holds at c=4.
They remain P after the OAE prefix P. A zero child exists, for
example deletion of the final 2. Thus there is an option of value
0 and no option of value 1, proving (3).

### 2.3 M has value two, including q=0

We next prove
$$
G(P\diamond M_c(q))=2.\tag{4}
$$
Again the prefix children avoid 2 by the contracted-prefix M values.
Deleting the final 3 gives the P suffix (c,1^q,0), also P after P;
decrementing it gives B_c(q), of value 1 by (3).

At q=0 the only other suffix-child types are (c-1,0,3) and (c,3).
Deleting their final 3 reaches respectively P meld(c-1,0) and
P meld(c), both of value 2 by the short inputs in Section 1.
Here c-1 is odd and at least 3, including c=4. This closes the
actual q=0 mex without using any unproved R or S4 row/rectangle value.

For q>=1, induct on q. All other suffix moves have these replies:

| First suffix move | Single reply to M_c(q-1), with P retained |
|---|---|
| Decrement c | Merge c-1 with the first following 1 |
| Decrement a run 1 | Merge its new zero with the successor, including the old zero at the end |
| Merge c with the first run 1 | Decrement the new c+1 |
| Merge two run 1s | Decrement their new 2 to 1 |
| Merge away the old zero, at either edge | In (c,1^q,3), decrement the last preceding 1 |

The final-3 decrement and deletion were already covered. The table
exhausts all other legal suffix decrements and merges, including q=1.
Every reply has value 2 by induction, so the complete mex is 2.

It follows that for even c>=4 and p>=0,
$$
G(P\diamond(c,1^p,3))\ne2.\tag{5}
$$
At p=0 delete 3 to the even-row value 2; at p>0 decrement the last
preceding 1 to P meld M_c(p-1), of value 2 by (4).

## 3. The NN terminal-zero lift needed for E

For even c>=4 and p>=0 define
$$
W_c(p)=(c,1^p,2,0).
$$
We prove the restricted assertion
$$
G(P\diamond W_c(p))=1.\tag{6}
$$
The suffix has odd boundary length c+2p+5, begins EEEE, and ends
with exactly NN. It is not an NNN suffix, so Four I.1's NNN
statement is not being applied to it.

Every bare deletion other than one of the last two N's leaves
initial EE and terminal NN at even length, hence is P. Deleting
either of those two exceptional N's gives (c,1^p,2), also P.
For that last assertion, the old DFA identity is: E^c N ends at
state 5 for even c; EN fixes 5, and EEN sends 5 to accepting state 2.
Every bare child still starts EE; in particular c-1>=3.
The same properties hold if c is replaced by c+2.

Bare W_c(p) consequently has value 1, and its S-prefixed version
is already proved by the all-P suffix lift in S2 Sections 1 and 4.2.
For P=D, every prefix child has a paired reply to a bare W of value 1.
For P=C, its paired reply has empty,S or D prefix, each already
of value 1. All suffix children are P by OAE-prefix P preservation,
and such a zero child exists. Hence the complete mex is 1.
This proves (6) without a general OAE positive-value principle.

## 4. The E lift, including p=0

For even c>=4 and p>=0, set E_c(p)=(c,1^p,2,1). We prove
$$
G(P\diamond E_c(p))=2.\tag{7}
$$
Prefix children avoid 2 by the contracted-prefix E values. Deleting
the final 1 gives the P suffix (c,1^p,2), which stays P after P.
Decrementing the final 1 gives W_c(p), value 1 by (6).

For p=0 the remaining suffix children and exclusions are:

| Child, with P retained | Reason it avoids 2 |
|---|---|
| (c-1,2,1) | Delete final 1 to (c-1,2), the old P-prefixed odd terminal-two value 2 |
| (c,1,1) | Even-spike exclusion (2) |
| (c+2,1) | Even-spike exclusion (2), at even c+2>=6 |
| (c,3) | Exclusion (5) |

The central child's terminal-two input covers odd c-1>=3, so the
c=4 endpoint is explicitly included. No claim about the distinct
S4-prefixed terminal-two target is used. This completes the p=0 mex.

For p>=1, induct on p. The following first moves have a reply
to P meld E_c(p-1):

| First suffix move | Single reply |
|---|---|
| Decrement c | Merge c-1 with its first following 1 |
| Decrement a run 1 | Merge away the new zero |
| Merge c with its first following 1 | Decrement c+1 back to c |
| Merge two run 1s | Decrement the new 2 to 1 |
| Merge the last run 1 with the distinguished 2 | Decrement the new 3 to 2 |

The two other nonterminal types are decrementing the distinguished
2, which gives (c,1^{p+2}) and is excluded by (2), and merging it
with the final 1, giving (c,1^p,3), excluded by (5).
Final decrement/deletion were the one/zero witnesses. This exhausts
the suffix moves, proves the mex is 2, and completes (7).

## 5. The J lift

For odd d>=5 and p,s>=0 put J_d(p,s)=(d,1^p,2,1^s,0,1).
We prove
$$
G(P\diamond J_d(p,s))=2.\tag{8}
$$
All prefix children avoid 2 by the lower-prefix J inputs. Deleting
the final 1 gives a protected-ends P suffix of even boundary length
d+2p+2s+5, still P after P. Decrementing the final 1 gives an
EEE-initial, NNN-final suffix of odd length d+2p+2s+6. Its value
after D or C is 1 by the restricted protected-ends lift in Four I.1.
Thus 0 and 1 occur.

Use induction on L=p+s, simultaneously for every odd d>=5.
The complete other-suffix-child reply list retains P throughout:

| First suffix move | SG-2 reply |
|---|---|
| Decrement d, p>0 | Merge its first following 1 to J_d(p-1,s) |
| Decrement d, p=0 | Merge d-1 with 2 to F_{d+1,1}(s) |
| Decrement the distinguished 2 | In (d,1^{p+s+1},0,1), decrement the last preceding 1 to F_{d,2}(p+s) |
| Decrement a run 1 | Merge away its new zero, reducing the corresponding run length by one |
| Merge two run 1s | Decrement the new 2 to 1, reducing that run length by one |
| Merge a run 1 with the distinguished 2 | Decrement the new 3 to 2, reducing p+s by one |
| Merge d with a following 1, p>0 | Decrement the new d+1 to J_d(p-1,s) |
| Merge d with the distinguished 2, p=0 | Decrement d+2 to F_{d+1,1}(s) |
| Merge away the final zero, s>0 | Decrement the penultimate tail 1 to J_d(p,s-1) |
| Merge away the final zero, s=0 | In (d,1^p,2,1), decrement d to E_{d-1}(p) |

The two F target domains are old inputs. The E target is covered
by (7), since d-1>=4 is even. Every J target has L decreased by
one. At L=0 all applicable rows use F or E, not a missing earlier
J base. Decrements of the fixed zero are not legal; final decrement
and deletion were already handled. This proves the complete mex
claim (8) for all p,s>=0.

## 6. The two terminal-two SG-1 bases

For odd d>=5 write T_d(t)=(d,1^t,2). We prove exactly the needed
two values
$$
G(P\diamond T_d(1))=G(P\diamond T_d(2))=1.
\tag{9}
$$
The t=0 position is not included; its old value is 2.
First, independently of (1),
$$
G(P\diamond(d,1,1))\ge2.\tag{10}
$$
Deleting its final 1 gives P meld(d,1), which is P by Old's odd-spike
P theorem and OAE-prefix P preservation. Decrementing its final 1
gives P meld(d,1,0), value 1 by Old Theorem 3 with its specific
Y_d(1) suffix. This proves the lower bound needed in (10), without
assigning an exact value. In fact the old t=0 terminal-two option
already excludes value 2, so treating (10) as an equality would be wrong.

All prefix children of the two T positions avoid 1 by the bare/S
values of Old Lemma 7 and S2 Section 6, and by the complete D
version when P=C. The possible d+2 shift remains odd and at least 5.

The complete suffix-child list for T_d(1) is
$$
(d-1,1,2),\ (d,0,2),\ (d,1,1),\ (d+1,2),\ (d,3),\ (d,1).
$$
Old Lemma 7 establishes that all bare entries except (d,1,1) are P
and start with EE. They therefore stay P after P. The exception
has value at least 2 by (10), hence is not 1. A zero option exists
and no child has value 1, proving the t=1 case of (9).

Consequently P meld(d,1,3) is not 1: decrement its final 3 to the
just-proved P meld T_d(1), of value 1.

The complete suffix-child list for T_d(2) is
$$
(d-1,1,1,2),\ (d,0,1,2),\ (d,1,0,2),\ (d,1,1,1),
$$
$$
(d+1,1,2),\ (d,2,2),\ (d,1,3),\ (d,1,1).
$$
The first six are P and EE-initial by Old Lemma 7, so remain P
after P. The last two avoid 1 by the preceding paragraph and (10).
Prefix children also avoid 1, and zero occurs. This proves the
t=2 case of (9). There is no appeal to the desired X strip.

## 7. Complete strip theorem

We can now prove (1). Fix P=D or P=C in the outer order from
Section 1. Induct on even n>=4, simultaneously for all odd d>=5.
The suffix endpoint P meld(d,1^{n-1}) is P: the bare suffix has
odd outer one-count and starts EE. The final-1 decrement gives
P meld(d,1^{n-1},0), of value 1 by Old Theorem 3, because n-1
is positive odd and P is OAE. These supply zero and one.

Every prefix child has its paired reply to an already-proved
lower-prefix X strip, at the same n and possibly at d+2. For D,
the inputs are the bare strip; for C, they are bare, S and the
completed D strip. All are 2 for odd central parameter>=5 and
even n>=4. Thus every prefix child avoids 2.

The remaining suffix children and their exclusions are:

| Suffix child, with P retained | Reason the complete child avoids 2 |
|---|---|
| (d-1,1^n) | Even-spike exclusion (2), since d-1>=4 is even |
| (d+1,1^{n-1}) | Even-spike exclusion (2), since d+1 is even and n-1>=1 |
| (d,1^{n-1},0) | The SG-1 witness just stated |
| (d,1^p,0,1), p=n-2 | Decrement d to the old P-prefixed F_{d-1,1}(p), SG 2 |
| (d,1^p,0,1^r), r>=2, p+r=n-1 | Decrement the penultimate tail 1 to P meld Z_d(p,r-2), SG 2 by Two-gap |
| (d,1^p,2,1), p=n-3 | Decrement d to P meld E_{d-1}(p), SG 2 by (7) |
| (d,1^p,2,1^r), r>=2, p+r=n-2 | Decrement the penultimate tail 1 to P meld J_d(p,r-2), SG 2 by (8) |
| (d,1^{n-2},2), n=4 | P meld T_d(2), value 1 by (9) |
| (d,1^{n-2},2), n>=6 | Delete the final 2 to P meld(d,1^{n-2}), value 2 by the n-induction |
| (d,1^{n-1}), final deletion | The P endpoint just stated |

All reply parameters are nonnegative. At n=4, the only otherwise
recursive terminal-two row uses the independently proved symbolic
T_d(2) value, not an unproved n=2 X value. At n>=6, n-2>=4 is
inside the earlier n-induction domain. Prefix moves include the
left interface; the table includes every suffix decrement, suffix
adjacent merge, and final deletion. Therefore the complete option
set contains 0 and 1 but no 2, and its mex is 2.

After the whole D strip and all its auxiliary families are complete,
the same argument proves the whole C strip. The outer prefix order
and inner parameter inductions are compatible and acyclic.

## 8. Two new left-zero exclusions for X_d(4,n)

For every odd d>=5 and even n>=4, the two legal one-step replies
$$
(1,1,0,1,d,1^n)\longrightarrow(1,1,0,0,d,1^n),
$$
$$
(1,1,1,0,d,1^n)\longrightarrow(1,1,0,0,d,1^n)
$$
decrement respectively the isolated 1 after the zero and the
third initial 1. Their common target is C meld(d,1^n), of value
2 by (1). Thus
$$
\boxed{G(1,1,0,1,d,1^n)\ne2,\qquad
G(1,1,1,0,d,1^n)\ne2
\quad(d\ge5\text{ odd},\ n\ge4\text{ even}).}
\tag{11}
$$
This includes both selected children at d=5,n=4. It neither
assumes nor proves the whole X_d(4,n) value. At n=2 these C-strip
replies are not valid value-two certificates, consistently with
First Section 5's old failed-route warning; that n=2 case was
handled by different replies in the preceding research round.

## 9. Dependency and remaining scope

For each new prefix, the dependency order is:

1. Fixed row, rectangle, terminal-two, F, and independent Z inputs;
   the even-spike exclusion (2).
2. B, then M and its no-two consequence.
3. The restricted NN suffix SG-1 lift, then E.
4. J from E and the old F inputs.
5. The two terminal-two SG-1 bases, using only an independent X(d,2)
   lower bound, never the desired X theorem.
6. The even-n>=4 X strip, then its two left-zero consequences.

The entire sequence is performed for D before C. All lower-prefix
facts for C are therefore available before C uses them. Two-gap
never depends on the present B/M/E/J/T/X chain. No occurrence of
an X(d,2)>=2 lower bound is replaced by the false equality X(d,2)=2
for these prefixes.

The R=(3,1) and A=S4 prefixes are not covered by this theorem.
Their row and rectangle bases differ, so this proof cannot be
copied to them without checking those inputs. General even-even
X5, the full u=4 strip, general Q!=2, exact Q=3 and the staircase
conclusion remain outside the claims of this note.

The argument uses complete symbolic move classifications and
well-founded parameter/prefix inductions. It contains no SG
evaluator, game-tree recursion, parameter scan, old-test rerun,
or new external automaton theorem.
