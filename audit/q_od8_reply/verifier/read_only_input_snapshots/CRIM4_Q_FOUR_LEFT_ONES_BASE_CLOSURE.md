# Q module: closing the four-left-one base and two restricted F families

**Proof inputs:** the Q notes at
[06c127f](https://github.com/hang4309/open-math-research/commit/06c127f867f866950712377ec5a25139c9a8f7f0).
The preceding audit and documentation corrections are in
[cfbce8c](https://github.com/hang4309/open-math-research/commit/cfbce8cdcc91f74368b9e0dc856d51dada21d583).

**Result:** the explicit handoff condition `G(1,1,1,1,3,0,1)!=2`
is proved below. It closes the existing four-left-one F induction and
also gives both restricted F domains and the even-spike exclusion in
Section 7. The full even-even X5 theorem and exact Q=3 remain open.

The argument uses complete symbolic mex lists and unbounded inductions.
It uses no recursive SG enumeration or finite parameter sweep. The
previously established public P/N theorem remains an attributed input.
No Lean formalization of these Q results is claimed.

## Result and proof inputs

Put
$$
 B=(1,1,1,1,3,0,1),\qquad C_*=(1,1,1,1,2,0,1).
$$
We prove $G(C_*)=2$. Since decrementing B's central 3 reaches
C_*, the resulting exclusion is $G(B)\ne2$.

The proof uses complete option lists, explicit single-move replies, and
the already-proved Q inputs. Section 4A proves the last exceptional-child
exclusion directly; the old finite one-domino certificate is not an input.

Notation for those notes:

- **Old:** [positive auxiliary lemmas](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md).
- **S2:** [two-left-one lemmas](CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md).
- **Four:** [four-left-one reduction](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md).

Conjugation preserves G, reverses the boundary word, and swaps E and N.
All positions use the increment encoding and its three legal move types.
Repeated moves producing the same child are listed once.
The P/N claims use precisely the already-adopted R07 DFA or its protected-end
and OAE-prefix consequences from Old. No DFA reconstruction or SG recursion
is used here.

## 1. Existing values used repeatedly

The following are established in Old, S2, and Four:

1. $G(3,0,0,1)=2$, the bare $F_{3,2}(0)$ value from Old Theorem 4.
2. $G(3,0,c,1)=2$ for positive even c (Four I.4.1), in particular c=2.
3. $G(3,0,c)=0$ for positive even c, and $G(3,0,d)=3$ for odd
   d>=3 (Four II.4 / elementary protected-end and complete option arguments).
   Also $G(3,0,1)=3$, by conjugation to $(1,2,0,0)$ or by the
   complete options $(2,0,1)=1,(3,0,0)=0,(3,1)=0,(3,0)=2$.
4. $G(2,0,c)=1$ for positive odd c and 2 for positive even c
   (Four I.2 / III.2).
5. $G(2,0,d,0)=2$ for positive odd d, including d=1
   (Four III.2); positive even d gives 0.
6. $G(1,0,2,0)=2$, $G(1,0,0,2,0)=1$,
   $G(1,1,1,0)=2$, and $G(3,1,1)\ge4$
   (Four III.1--2 and I.3).
7. $G(2,2,0)=2$ (Four I.4.2), and $G(3,3,0)=1$:
   for the latter, all deletions except the final two Ns retain protected
   EE/NN ends at even length, while those two Ns each give $(3,3)$,
   which is P. Thus every option is P.
8. $G(1,1,2)=G(1^4,2)=2$ by the row formulas in S2.2.2 and Four II.
9. $G(1,1,4,0,1)=2$ by S2.3; its domain includes c=4, q=0.
10. $G(1,1,0,0,c)=1$ for positive odd c and 2 for positive even c
    (Four I.6).

The 3-by-3 rectangle $3,0,0$ has value 0, by its even-length protected
ends. Its value is not 1; the complete mex for $3,0,1$ in item 3 is
therefore $\operatorname{mex}\{0,1,2\}=3$.

## 2. Two SG-1 helpers

### 2.1 $T_2=(3,0,1,1)$ has value 1

Its complete list of distinct options is
$$
 (2,0,1,1),\quad(3,0,0,1),\quad(3,0,1,0),\quad
 (3,1,1),\quad(3,0,2),\quad(3,0,1).
$$
These are respectively:

| Child | Information sufficient for the mex |
|---|---|
| $(2,0,1,1)$ | P; its word EENN(EN)^2 ends in DFA state 2 |
| $(3,0,0,1)$ | SG 2 by Old Theorem 4 |
| $(3,0,1,0)$ | P by even-length protected ends |
| $(3,1,1)$ | At least 4 by Four I.3 |
| $(3,0,2)$ | P |
| $(3,0,1)$ | SG 3 by item 3 above |

Thus there is a zero option and no one option; $G(T_2)=1$.
By conjugation this also proves
$$
 G(1,1,2,0,0)=1.
\tag{2.1}
$$

### 2.2 $T_R=(3,0,3,1)$ has value 1

Its complete distinct options are
$$
 (2,0,3,1),\quad(3,0,2,1),\quad(3,0,3,0),\quad
 (3,3,1),\quad(3,0,4),\quad(3,0,3).
$$
The first child has a one option: drop its final 1 to $(2,0,3)$.
The second has value 2 by Four I.4.1. The third is protected-ends P.
The fourth has a one option: decrement its final 1 to $(3,3,0)$.
The fifth is P, and the sixth has value 3. Thus no child has value 1,
and a zero child exists. Therefore
$$
 G(T_R)=1.
\tag{2.2}
$$
Its conjugate is $(1,1,0,0,2,0,0)$, so that position has value 1 as well.

## 3. Four small c=2 prefix bases

Write $S=(1,1)$, $D=(2,0)$, $R=(3,1)$, $K=(1,1,0,0)$,
and $W=(2,0,1)$. The goal of this section is only the four fixed values
$$
 G(S\diamond W)=G(D\diamond W)=G(R\diamond W)=G(K\diamond W)=2.
\tag{3.0}
$$
These are **not** inferred from the old c>=4 F theorem.

### 3.1 The S base: $(1,1,2,0,1)$

The distinct children consist of four prefix moves and four suffix types:

| Child | Why it is not SG 2 |
|---|---|
| $(1,2,0,1)$ | P; word EN EENN EN ends at accepting state 14 |
| $(1,0,2,0,1)$ | Drop final 1 to $(1,0,2,0)$, SG 2 |
| $(2,2,0,1)$ | Merge first two increments to $(4,0,1)$, bare SG 2 |
| $(1,3,0,1)$ | Merge first two increments to $(4,0,1)$, bare SG 2 |
| $(1,1,1,0,1)$ | Drop final 1 to $(1,1,1,0)$, SG 2 |
| $(1,1,2,0,0)$ | SG 1 by (2.1) |
| $(1,1,2,1)$ | Drop final 1 to $(1,1,2)$, SG 2 |
| $(1,1,2,0)$ | P by OAE-prefix preservation of the even rectangle |

The last row supplies 0; the terminal-decrement row supplies 1.
The complete mex therefore gives $G(S\diamond W)=2$.

### 3.2 The D base: $(2,0,2,0,1)$

Its distinct options and exclusions are:

| Child | Information / SG-2 reply |
|---|---|
| $(1,0,2,0,1)$ | Drop final 1 to $(1,0,2,0)$, SG 2 |
| $(2,0,1,0,1)$ | Drop final 1 to $(2,0,1,0)$, SG 2 |
| $(2,0,2,0,0)$ | SG 1, as justified below |
| $(2,2,0,1)$ | Drop final 1 to $(2,2,0)$, SG 2 |
| $(2,0,2,1)$ | Drop final 1 to $(2,0,2)$, SG 2 |
| $(2,0,2,0)$ | P by protected ends |

For its one option, $(2,0,2,0,0)$ is conjugate to $(3,0,2,0)$.
Every deletion from the latter except its last two Ns retains EE/NN and
makes even length. Each of those last two deletions gives $(3,0,2)$,
also P. Thus all of its children are P, proving value 1.
The displayed option list supplies 0 and 1 and excludes 2, proving
$G(D\diamond W)=2$.

### 3.3 A replacement at the boundary: $W_1=(3,0,1,0,1)$ is SG 2

The distinct options are
$$
 (2,0,1,0,1),\ (3,0,0,0,1),\ (3,0,1,0,0),\
 (3,1,0,1),\ (3,0,1,1),\ (3,0,1,0).
$$
The first drops its last 1 to $(2,0,1,0)$, of value 2.
The second merges two adjacent zeros to $(3,0,0,1)$, of value 2.
The fourth decrements its middle 1 to $(3,0,0,1)$.
The fifth decrements its penultimate 1 to $(3,0,0,1)$.
The third has odd boundary length, begins EEE and ends NNN, so has value 1.
The sixth is protected-ends P. Thus all children avoid 2 and 0,1 occur;
$G(W_1)=2$. This establishes the e=1 boundary independently of Four I.4.3,
whose stated range begins at e=3.

### 3.4 The R base: $(3,1,2,0,1)$

Its distinct options are completely covered by the following table:

| Child | Information / SG-2 reply |
|---|---|
| $(2,1,2,0,1)$ | Decrement initial 2 to $(1,1,2,0,1)$, Section 3.1 |
| $(3,0,2,0,1)$ | Decrement middle 2 to $W_1$, Section 3.3 |
| $(3,1,1,0,1)$ | Decrement its first 1 to $W_1$ |
| $(3,1,2,0,0)$ | SG 1: odd length, EEE/NNN protected ends |
| $(4,2,0,1)$ | Merge first two increments to $(6,0,1)$, bare SG 2 |
| $(3,3,0,1)$ | Merge first two increments to $(6,0,1)$, bare SG 2 |
| $(3,1,2,1)$ | Decrement its first 1 to $(3,0,2,1)$, SG 2 |
| $(3,1,2,0)$ | Protected-ends P |

The zero and one rows and the complete no-two list prove $G(R\diamond W)=2$.

### 3.5 Two minor K-boundary helpers

First,
$$
 G(1,0,0,0,2,0)=2.
\tag{3.1}
$$
Its distinct children are $(2,0)$, $(1,0,0,0,1,0)$,
$(1,0,0,2,0)$, and $(1,0,0,0,2)$.
Their values are respectively 0,0,1,0. The second is P from the DFA
chain ENNNN to state 7, then E to 8, then NN to 2. The third is
Four III.2's B_2 value 1, and the last is the published hook value 0.
This proves (3.1).

Second,
$$
 G(1,1,0,0,1,0)=2.
\tag{3.2}
$$
Its complete options are listed here:

| Child | Information / SG-2 reply |
|---|---|
| $(1,0,0,1,0)$ | Decrement first 1, trim, and reach $(1,0)$, SG 2 |
| $(1,0,0,0,1,0)$ | P by the same DFA chain |
| $(1,1,0,0,0,0)$ | OAE, hence P |
| $(2,0,0,1,0)$ | Even-length protected-ends P |
| $(1,1,0,1,0)$ | Merge the first two 1s to $(2,0,1,0)$, SG 2 |
| $(1,1,0,0,1)$ | SG 1 by the K-prefix odd-row formula in Four I.6 |

This proves (3.2). It is the missing e=1 rectangle boundary, proved here
without extending Four I.6 beyond its stated range by assumption.

### 3.6 The K base: $(1,1,0,0,2,0,1)$

Its complete distinct children are:

| Child | Information / SG-2 reply |
|---|---|
| $(1,0,0,2,0,1)$ | P: ENNN EENN EN ends at accepting DFA state 14 |
| $(1,0,0,0,2,0,1)$ | Drop final 1 to the SG-2 position (3.1) |
| $(1,1,0,0,1,0,1)$ | Drop final 1 to the SG-2 position (3.2) |
| $(1,1,0,0,2,0,0)$ | SG 1 by (2.2) and conjugation |
| $(2,0,0,2,0,1)$ | Merge adjacent zeros to $(2,0,2,0,1)$, Section 3.2 |
| $(1,1,0,2,0,1)$ | Merge away its first zero to $(1,1,2,0,1)$, Section 3.1 |
| $(1,1,0,0,2,1)$ | Drop final 1 to $(1,1,0,0,2)$, SG 2 by Four I.6 |
| $(1,1,0,0,2,0)$ | OAE-prefix preservation of the P rectangle $(2,0)$ |

There is a zero option, a one option, and no two option. Thus the last
identity of (3.0) follows.

## 4. The remaining one witness for C_* is SG 1

Let
$$
 T=(3,0,1,1,1,1).
$$
It is conjugate to $(1^4,2,0,0)$. We prove $G(T)=1$.

Its initial-prefix move types are:

- decrement its first 3, giving $(2,0,1^4)$, which is P:
  EENN reaches DFA state 2 and each pair (EN)^2 returns state 2;
- merge away its first zero, giving $(3,1^4)$. This child has the
  SG-1 option $(3,1^3,0)=Y_3(3)$ by Old Lemma 2, so it is not SG 1.

For completeness every remaining move can be checked in increment notation:

| Child of T | A legal SG-1 reply / established value |
|---|---|
| $(3,0,0,1,1,1)$ | Decrement its first remaining tail 1 to $(3,0,0,0,1,1)$ |
| $(3,0,1,0,1,1)$ | Decrement its first tail 1 to $(3,0,0,0,1,1)$ |
| $(3,0,1,1,0,1)$ | Decrement its final 1 to $(3,0,1,1,0,0)$ |
| $(3,0,1,1,1,0)$ | P by even-length protected ends |
| $(3,0,2,1,1)$ | Merge its 2 with the following 1 to $(3,0,3,1)=T_R$ |
| $(3,0,1,2,1)$ | Merge its 1 with the following 2 to $T_R$ |
| $(3,0,1,1,2)$ | Drop final 2 to $(3,0,1,1)=T_2$ |
| $(3,0,1,1,1)$ | Drop final 1 to $T_2$ |

The first reply $(3,0,0,0,1,1)$ is conjugate to
$(1,1,4,0,0)$, whose SG is 1 by S2's all-P suffix lift:
the suffix $(4,0,0)$ and its first increment raised by 2 both have odd
length and protected EEE/NNN ends. The other reply
$(3,0,1,1,0,0)$ itself has odd length and protected EEE/NNN ends,
so is SG 1 by Old Corollary 1.1. Finally T_R and T_2 were proved
SG 1 in Section 2.

This is the complete child list: one initial decrement, four tail
decrements, the old-zero merge, three tail-one merges, and final deletion.
It includes a P option and has no SG-1 option. Therefore
$$
 \boxed{G(T)=G(1^4,2,0,0)=1.}
\tag{4.1}
$$

## 4A. A symbolic SG-2 reply from the last exceptional child

The remaining central-decrement child is
$$
 P_*=(1^5,0,1).
$$
This section proves $G(P_*)\ne2$ without the fixed one-domino certificate.
It does not prove or need its exact value.

### 4A.1 $H=(1,0,2,0,0,1)$ has value 2

First, $(4,0,2)$ has value 1. Its complete distinct children are
$(3,0,2),(4,0,1),(4,2),(4,0)$, with values respectively
0,2,0,0, by the existing short row formulas and bare F theorem.
Thus its mex is 1.

Now H has exactly the following six distinct child types:

| Child | Information / SG-2 reply |
|---|---|
| $(2,0,0,1)$ | Conjugate to $(1,3,0)$, hence SG 3 by S2.2.1 |
| $(1,0,1,0,0,1)$ | Drop final 1 to $(1,0,1,0,0)$, conjugate to $(3,2)$, SG 2 |
| $(1,0,2,0,0,0)$ | Conjugate to $(4,0,2)$, just proved SG 1 |
| $(1,2,0,0,1)$ | Decrement its final 1 to $(1,2,0,0,0)$, conjugate to $(4,0,1)$, bare SG 2 |
| $(1,0,2,0,1)$ | Drop final 1 to $(1,0,2,0)$, SG 2 |
| $(1,0,2,0,0)$ | Conjugate to $(3,0,2)$, P |

The first three are its positive-increment decrements. Merging at either
edge of the first zero gives the fourth; merging at any of the remaining
three zero edges gives the fifth. The final deletion gives the sixth.
Thus the list is complete, 0 and 1 occur, and no child is SG 2:
$$
 G(H)=2.
\tag{4A.1}
$$

### 4A.2 The one witness $L=(1,1,2,1,0,0)$

Let $W_0=(2,1,0,0)$. Its complete distinct options are
$$
 (1,1,0,0),\quad(2,0,0,0),\quad(3,0,0),\quad(2,1,0).
$$
All are P: the first is OAE and the other three have even length and
protected EE/NN ends. Thus $G(W_0)=1$.
Also $W_0^{+2}=(4,1,0,0)$ has odd length and protected EEE/NNN ends,
so has SG 1 by Old Corollary 1.1.

The S2 prefix reply lemma therefore excludes 1 from all four prefix
children of $L=S2\diamond W_0$. The suffix children of L are precisely
$$
 (1^4,0,0),\quad(1,1,2,0,0,0),\quad
 (1,1,3,0,0),\quad(1,1,2,1,0).
$$
The first is OAE, since its word is (EN)^4 NN. Each of the other three
is S2 melded with an EE-initial P suffix, respectively
$(2,0,0,0),(3,0,0),(2,1,0)$, so is P by OAE-prefix preservation.
The complete mex therefore contains 0 and omits 1, proving
$$
 G(L)=1.
\tag{4A.2}
$$
This proof handles the first suffix increment 2 explicitly; it does not
apply the all-P suffix lift under its stronger initial-EE-for-every-child
hypothesis, which W_0 does not meet.

### 4A.3 $Z=(1,1,2,1,0,1)$ has value 2

Its four prefix-child types are:

| Child | Information / SG-2 reply |
|---|---|
| $(1,2,1,0,1)$ | P; EN EEN EN N EN ends in accepting DFA state 14 |
| $(1,0,2,1,0,1)$ | Decrement its internal 1 to H, SG 2 by (4A.1) |
| $(2,2,1,0,1)$ | Merge first two increments to $(4,1,0,1)$, bare SG 2 |
| $(1,3,1,0,1)$ | Merge first two increments to $(4,1,0,1)$, bare SG 2 |

The complete suffix-child types are:

| Child | Information / SG-2 reply |
|---|---|
| $(1,1,1,1,0,1)$ | Merge its third and fourth 1s to $(1,1,2,0,1)$, Section 3.1 |
| $(1,1,2,0,0,1)$ | Merge adjacent zeros to $(1,1,2,0,1)$ |
| $(1,1,2,1,0,0)$ | SG 1 by (4A.2) |
| $(1,1,3,0,1)$ | Decrement 3 to $(1,1,2,0,1)$ |
| $(1,1,2,1,1)$ | Decrement its penultimate 1 to $(1,1,2,0,1)$ |
| $(1,1,2,1,0)$ | P by OAE-prefix preservation of $(2,1,0)$ |

These lists include every decrement, every adjacent merge, and the final
deletion. They supply 0 and 1 and exclude 2. Consequently
$$
 \boxed{G(Z)=2.}
\tag{4A.3}
$$
In $P_*=(1,1,1,1,1,0,1)$, merge the third and fourth left 1s. This
single legal move gives Z. Therefore
$$
 \boxed{G(P_*)\ne2.}
\tag{4A.4}
$$

## 5. The complete mex at C_*

### 5.1 Prefix options

Use exactly the legal paired-prefix contractions of Four I.1 for
A=S4=(1,1,1,1). That table is a word identity, independent of the old
c>=4 positive-value restriction. We apply it at c=2 only after proving
all its actual targets independently in Section 3.

| Initial prefix deletion | Legal reply target |
|---|---|
| E1 or E2 | S meld W, SG 2 by Section 3.1 |
| E3 or E4 | K meld W, SG 2 by Section 3.6 |
| N3 or N4 | S meld (4,0,1), SG 2 by S2.3 |
| N1 or N2 | R meld W, SG 2 by Section 3.4 |

These eight word deletions cover all four left-1 decrements and the four
prefix/interface merges. The legality and normalization argument is the
one already proved in Four I.1; c=2 still leaves a nonempty suffix, so
no paired letter disappears. Thus every prefix child of C_* is not SG 2.

### 5.2 Suffix options

The distinct suffix children are exactly

| Child | Value / exclusion |
|---|---|
| $(1^5,0,1)$ | Has the SG-2 reply Z by (4A.3)--(4A.4), so is not SG 2 |
| $(1^4,2,0,0)$ | SG 1 by (4.1) |
| $(1^4,2,1)$ | Drop final 1 to $(1^4,2)$, SG 2 by Four II |
| $(1^4,2,0)$ | P by OAE-prefix preservation of the even-width rectangle |

Together with the prefix table, this is a full mex proof: 0 and 1 occur,
and every option avoids 2. Hence
$$
 \boxed{G(C_*)=2.}
\tag{5.1}
$$
Decrementing the central 3 in B gives C_*, so
$$
 \boxed{G(1,1,1,1,3,0,1)\ne2.}
\tag{5.2}
$$
No exact value for B is asserted.

## 6. Consequences of the existing reduction

The exclusion (5.2), together with Four Part IV, immediately yields
$G(1^4,4,1^q,0,1)=2$ for every q>=0, and therefore
$G(Q(4,b))\ne2$ for every b>=1 (b=1 was already proved by the row formula).
Those consequences use the prior complete equivalence and q-induction;
their complete arguments remain in Four. The remaining general X5
theorem and exact Q=3 are not implied.

## 7. Two restricted-F families and the even-spike exclusion

The already-proved prefix exclusions in Four I apply
throughout the following domains; none is inferred from an arbitrary OAE
positive-value preservation principle.

### 7.1 Every positive even central c at least 4, one zero

Write
$$
 A_c(q)=(1^4,c,1^q,0,1).
$$
The new base is $G(A_2(0))=2$, proved in Section 5. Induct on even c>=4
to prove $G(A_c(0))=2$.

Every prefix child is already not SG 2 by Four I.7. Dropping the final 1
gives the P position $(1^4,c,0)$. Decrementing the final 1 gives
$(1^4,c,0,0)$, SG 1 by Four I.1's protected-ends prefix argument.
The remaining distinct suffix-child types are:

| Child | SG-2 reply |
|---|---|
| $(1^4,c-1,0,1)$ | Decrement c-1 to c-2, giving $A_{c-2}(0)$ |
| $(1^4,c,1)$ | Drop final 1 to $(1^4,c)$, SG 2 by Four II |

At c=4 the first target is the newly proved A_2(0); for larger even c it
is the earlier c-step. Thus the complete mex proves $G(A_c(0))=2$
for every even c>=4.

For each fixed such c, induct on q>=1. The prefix exclusions and the
zero/one witnesses are unchanged. The entire q-induction repair table
of Four Part IV is a word identity for any such c: central decrement
is repaired by merging its first following 1; an internal decrement by
merging away the new zero; central or internal merge by decrementing the
new increment; and old-zero removal by decrementing the penultimate tail
1. Every repair reaches $A_c(q-1)$, including q=1. Therefore
$$
 \boxed{G(1^4,c,1^q,0,1)=2
 \quad(c\ge4\text{ even},\ q\ge0).}
\tag{7.1}
$$
No q>=1 assertion at c=2 is made by this corollary.

### 7.2 Every odd central d at least 5, two zeros

Write
$$
 B_d(q)=(1^4,d,1^q,0,0,1).
$$
At q=0 its prefix children avoid 2 by Four I.7. Its final drop and
final decrement are respectively SG 0 and SG 1 by the same protected-end
OAE-prefix arguments. Its other distinct suffix children are:

| Child | SG-2 reply |
|---|---|
| $(1^4,d-1,0,0,1)$ | Merge adjacent zeros to $A_{d-1}(0)$ |
| $(1^4,d,0,1)$ | Decrement d to reach $A_{d-1}(0)$ |

Because d-1>=4 is even, both targets belong to the proved domain (7.1).
This proves $G(B_d(0))=2$.

For q>=1 use the complete fixed-k=2 F repair table already proved in
S2.3 / Four I.7: central and internal decrements or merges restore
q-1, and merging away one old zero is repaired by decrementing the last
preceding 1, creating a second zero. The prefix S4 remains fixed and
every recursive reply is $B_d(q-1)$. Hence
$$
 \boxed{G(1^4,d,1^q,0,0,1)=2
 \quad(d\ge5\text{ odd},\ q\ge0).}
\tag{7.2}
$$

### 7.3 The resulting even-spike exclusion strip

For every even c>=4 and b>=1,
$$
 \boxed{G(X_c(4,b))\ne2.}
\tag{7.3}
$$
If b=1, drop the final 1 to $(1^4,c)$, SG 2 by Four II. If b>=2,
decrement the penultimate right-side 1 to obtain
$A_c(b-2)=(1^4,c,1^{b-2},0,1)$, SG 2 by (7.1).

This is an exclusion, not an exact value for X_c(4,b), and it does not
establish all other no-two conditions of the main even-even X5 target.
