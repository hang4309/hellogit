# Q module: the three-left-one interface reply

**Proof inputs:** the established Q notes at [2bda035](https://github.com/hang4309/open-math-research/commit/2bda03505c880ad7cfcc0e0cf4c1bf97a17bdfbc).
The argument gives complete symbolic mex lists and a parity induction.
No SG recursion, parameter sweep or new P/N classification is used.

## Statement

Let
$$
 E_c=(1,1,1,c,1)\qquad(c\ge1).
$$
This note proves, by complete symbolic mex lists,
$$
 \boxed{
 G(E_c)=
 \begin{cases}
 1,&c\text{ odd},\\
 2,&c\text{ even}.
 \end{cases}}
\tag{1}
$$
In particular, deleting the final 1 of $X_c(3,2)=(1,1,1,c,1,1)$
reaches $E_c$. Therefore
$$
 \boxed{G(X_c(3,2))\ne2\quad(c\ge2\text{ even}).}
\tag{2}
$$
The requested case is c=6. No exact value for $X_c(3,2)$, and no
full X5 theorem, is asserted.

The odd-c half of (1) is a short auxiliary used in the same induction;
it does not assert an unrestricted odd-odd X5 parameter family.

## 1. Existing proof inputs

Use the already-established Q notes:

- **Old:** [positive auxiliary lemmas](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md).
- **S2:** [two-left-one lemmas](CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md).
- **Four:** [four-left-one reduction](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md).
- **Closure:** [four-left-one base closure](CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md).

The proof below needs only Old, S2 and Four; the newly proved Closure
results remain available but are not required for this particular reply.
Meld denotes boundary-word concatenation, and the legal moves are positive
increment decrement with leading-zero trimming, adjacent merge, and final
increment deletion. A complete option list may omit repeated copies of
one child.

The following inputs are already symbolic theorems, not tabulated values:

1. From S2 Section 2.1, for positive c:
   $$
   G(1,c,1)=1\ (c\text{ odd}),\qquad G(1,c,1)=2\ (c\text{ even}),
   \tag{3}
   $$
   and $G(c,1)=0$ for odd c, 3 for even c.
2. From S2 Section 2.2:
   $$
   G(2,c)=3\ (c\text{ odd}),\qquad G(2,c)=0\ (c\text{ even}),
   \tag{4}
   $$
   $$
   G(1,1,c)=1\ (c\text{ odd}),\qquad G(1,1,c)=2\ (c\text{ even}).
   \tag{5}
   $$
   In particular $G(S_3)=G(1,1,1)=1$.
3. $G(2,c,0)=0$ for positive odd c, by protected ends; and
   $G(2,c,0)=2$ for positive even c, by Four I.4.2.
4. $G(2,1,c,0)=1$ for every positive even c, including c=2
   (Four III.4). Also $G(2,1,c)=0$ for positive even c
   (the DFA calculation used in Four I.3 / II.4).
5. $G(1,1,c,0)=0$ for positive even c, and
   $G(1,1,d,0)=2$ for odd d>=3 (S2 Section 2.3).
6. $G(1,1,0,d,0)=1$ for odd d>=1 (Four III.2, equation (2.4)).
7. $G(1,1,1,d,0)\ge3$ for odd d>=3 (Four III.4).
8. $G(S_5)=1$ has its independent symbolic proof in Four II.1;
   $S_4$ is P. The odd-spike odd-total P theorem applies to
   $X_d(a,b)$ for odd d>=3 and odd a+b.
9. The S2 prefix reply lemma is S2 Section 1: if a suffix W and
   the suffix obtained by raising its first increment by 2 both have
   value j, then every prefix-move child of $(1,1)\diamond W$
   has an SG-j reply. This includes the prefix/suffix interface merge.

The only P/N theorem used is the already-adopted R07 DFA through the
existing Q notes. No new P/N theorem or automaton is claimed.

## 2. A three-increment helper

Put $A_c=(2,c,1)$, c>=1. Then
$$
 \boxed{G(A_c)=2\ (c\text{ odd}),\qquad G(A_c)=1\ (c\text{ even}).}
\tag{6}
$$

The complete distinct option types are
$$
 (1,c,1),\quad A_{c-1},\quad(2,c,0),\quad
 (c+2,1),\quad(2,c+1),\quad(2,c).
\tag{7}
$$
At c=1 the predecessor is the actual position $A_0=(2,0,1)$,
which has value 1 by Four III.1 (or Four III.2's $G(2,0,c)$
formula at c=1). Formula (7) at c=1 has respective values
$$
 1,\ 1,\ 0,\ 0,\ 0,\ 3.
$$
Thus the actual base is $G(A_1)=2$.

For even c>=2, the six option values are
$$
 2,\ 2,\ 2,\ 3,\ 3,\ 0,
$$
using (3)--(4), the existing even-c rectangle value, and the preceding
odd A value. The mex is 1.

For odd c>=3, the six values are
$$
 1,\ 1,\ 0,\ 0,\ 0,\ 3,
$$
so the mex is 2. Induction on c proves (6), including both c=1 and c=2.

## 3. The exact even-c value of $Q_c=(1,1,c,1)$

For every positive even c,
$$
 \boxed{G(Q_c)=3.}
\tag{8}
$$
Take the suffix $W=(c,1)$. Both W and $W^{+2}=(c+2,1)$
have value 3 by S2 Section 2.1. The S2 prefix reply lemma therefore
excludes 3 from every prefix child of $Q_c$.

Its complete remaining suffix-child types are
$$
 (1,1,c-1,1),\quad(1,1,c,0),\quad
 (1,1,c+1),\quad(1,1,c).
$$
The first is P: for c>=4 it is an odd spike with odd outer total 3;
for c=2 it is exactly S4. The second is P by S2 Section 2.3.
The last two have values 1 and 2 by (5). Hence 0,1,2 occur among the
options and 3 does not. This proves (8) at every even c>=2.

## 4. Three exclusions needed for the even step

In this section c>=2 is even.

### 4.1 $G(1,1,1,c)\ge3$

There are three explicit options with values 0,1,2:

| Move | Child | Value |
|---|---|---:|
| Decrement c | $(1,1,1,c-1)$ | 0 |
| Delete c | $S_3$ | 1 |
| Decrement first 1 and trim | $(1,1,c)$ | 2 |

The first is odd-spike P when c>=4 and is S4 when c=2.
Thus all parameter boundaries are covered.

### 4.2 $G(1,1,1,c,0)\ge3$

Again three explicit options provide 0,1,2:

| Move | Child | Value |
|---|---|---:|
| Decrement first 1 and trim | $(1,1,c,0)$ | 0 |
| Merge the first two 1s | $(2,1,c,0)$ | 1 |
| Merge the last left 1 with c | $(1,1,c+1,0)$ | 2 |

The first and third are the S2 rectangle formulas; c+1 is odd and at
least 3. The second is Four III.4's even-c value. Thus this includes c=2.

### 4.3 $G(2,1,c,1)\ge3$

Its explicit witnesses are:

| Move | Child | Value |
|---|---|---:|
| Drop the final 1 | $(2,1,c)$ | 0 |
| Decrement the final 1 | $(2,1,c,0)$ | 1 |
| Merge the internal 1 with c | $(2,c+1,1)=A_{c+1}$ | 2 |

The first two are existing even-c values; the third is (6).
No exact value of this witness parent is required.

## 5. Two elementary P facts used in the same step

For every positive even c,
$$
 (1,1,0,c,1)\quad\text{and}\quad(1,2,c,1)
 \qquad\text{are P.}
\tag{9}
$$
Here are the precise fixed-DFA transitions, valid uniformly in c.

For the first word, $(EN)^2N$ takes the start state to 13.
The first EE of $E^c$ takes 13 to 12, and every additional EE fixes
12. The final NEN takes $12\to9\to11\to14$, an accepting state.

For the second word, EN EEN takes the start state to 12.
Each EE fixes 12, and the same final NEN ends in accepting state 14.
Since c is positive even, the first calculation has the required initial
EE, including c=2.

## 6. Complete joint induction for $E_c$

The actual base is
$$
 E_1=(1,1,1,1,1)=S_5,\qquad G(E_1)=1,
$$
by the already proved symbolic S5 result. Induct on positive c.
For c>=2, the following ten types give every positive decrement,
every adjacent merge, and the final deletion from $E_c$:
$$
\begin{array}{lll}
 (1,1,c,1), &(1,0,1,c,1), &(1,1,0,c,1),\\
 E_{c-1}, &(1,1,1,c,0), &(2,1,c,1),\\
 (1,2,c,1), &(1,1,c+1,1), &(1,1,1,c+1),\\
 (1,1,1,c).
\end{array}
\tag{10}
$$

### 6.1 The even step: c>=2

| Child from (10) | Established information / SG-2 reply |
|---|---|
| $(1,1,c,1)$ | SG 3 by (8) |
| $(1,0,1,c,1)$ | Decrement its first 1 and trim to $(1,c,1)$, SG 2 by (3) |
| $(1,1,0,c,1)$ | P by (9) |
| $E_{c-1}$ | SG 1 by induction, including the c=2 base predecessor E1 |
| $(1,1,1,c,0)$ | At least 3 by Section 4.2 |
| $(2,1,c,1)$ | At least 3 by Section 4.3 |
| $(1,2,c,1)$ | P by (9) |
| $(1,1,c+1,1)$ | Odd-spike, odd-outer-total P |
| $(1,1,1,c+1)$ | Odd-spike, odd-outer-total P |
| $(1,1,1,c)$ | At least 3 by Section 4.1 |

Thus 0 and 1 occur among the options, while no option has value 2.
The complete mex gives $G(E_c)=2$.

### 6.2 The odd step: d>=3

| Child from (10), with c=d | Established information / SG-1 reply |
|---|---|
| $(1,1,d,1)$ | Odd-spike, odd-outer-total P |
| $(1,0,1,d,1)$ | Decrement its first 1 and trim to $(1,d,1)$, SG 1 by (3) |
| $(1,1,0,d,1)$ | Decrement its final 1 to $(1,1,0,d,0)$, SG 1 by Four III.2 |
| $E_{d-1}$ | SG 2 by the preceding even step |
| $(1,1,1,d,0)$ | At least 3 by the existing Four III.4 |
| $(2,1,d,1)$ | Merge its internal 1 with d to $(2,d+1,1)=A_{d+1}$, SG 1 by (6) |
| $(1,2,d,1)$ | Merge 2 with d to $(1,d+2,1)$, SG 1 by (3) |
| $(1,1,d+1,1)$ | SG 3 by (8) |
| $(1,1,1,d+1)$ | At least 3 by Section 4.1; alternatively dropping d+1 supplies an SG-1 reply S3 |
| $(1,1,1,d)$ | Odd-spike, odd-outer-total P |

There is a zero option and no one option. The mex is 1, proving the
odd step. The two steps and the actual E1 base prove (1) for every
positive c.

## 7. Consequence for the selected interface

The legal final-increment deletion
$$
 (1,1,1,c,1,1)\longrightarrow(1,1,1,c,1)=E_c
$$
reaches SG 2 whenever c>=2 is even. The parent cannot then have SG 2.
In particular,
$$
 \boxed{G(1,1,1,6,1,1)\ne2.}
$$
Together with the already-proved S2 (8.4) for even c>=4 and even v>=4,
this closes the selected left-interface exclusions
$G(X_6(3,v))\ne2$ for every positive even v. No claim is made here
about the other unresolved children of $X_5(4,v)$.

## 8. A previously tempting reply remains invalid

Merging the last left 1 with c in $X_c(3,2)$ reaches
$X_{c+1}(2,2)$. For even c>=4, the existing S2 Section 7 explicitly
proves that this position is not SG 2: it can merge its final two 1s to
$(1,1,c+1,2)$, whose SG is 2 by S2 Section 2.4. Therefore that
interface-merge reply does not establish the target exclusion.
The successful reply here is the distinct final-increment deletion to E_c.
