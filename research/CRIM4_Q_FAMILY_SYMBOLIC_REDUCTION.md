# CRIM Q-family: symbolic response reduction

**Current checkpoint:** [Section 38](#38-the-o-m89-reply-closes-o-and-two-original-parent-rows-1-december-2026)
proves W_d=(1,2,0,0,1,d,2)=2 and excludes O's local M89 child
V_d=(1,1,1,0,0,1,d,2) from two for every odd d>=3. The actual
O1 base and strictly decreasing central reply then prove O_d=2.
Original D4 and D5 both have literal replies to O, so both close.

**Target:** prove G(Q(a,b))=3 for a,b>=0 and odd a+b>=5,
where Q(a,b)=(1^a,4,1^b). This general target remains open.

**Current original-parent ledger:** 15/18 for odd d>=5, with
D3,M23,M45 open; 14/18 at d=3, which additionally retains D7.
No original-parent equality is claimed. The exact new proof and
independent acceptance are in the [O-M89 manuscript](CRIM4_Q_O_M89_REPLY_TWO.md)
and [audit](../audit/CRIM4_Q_O_M89_REVIEW.md). Sections 1–37 retain
their mathematical bytes and historical status wording; Section 38
supersedes only the explicitly changed statuses and counts. Continue only Q.

## 1. Single-spike notation and partition form

For `d>=1`, put

```
X_d(a,b) = (1^a, d, 1^b),       N = a+b.
```

Its bottom-to-top row lengths are

```
1, 2, ..., a, a+d, a+d+1, ..., a+d+b.
```

Equivalently, as a partition in decreasing order,

```
lambda_d(a,b) =
(N+d, N+d-1, ..., a+d, a, a-1, ..., 1).
```

The empty lower tail is omitted when `a=0`. Thus

```
Q(a,b) = X_4(a,b) = S_a ⋄ [4] ⋄ S_b.
```

There are `N+1` rows, the largest part is `N+d`, and the Dyson rank is `d-1`. The canonical boundary word is

```
(EN)^a E^d N (EN)^b.
```

## 2. Exact symbolic move taxonomy for X_d(a,b)

Use the proved increment-game encoding: a column deletion decrements one positive increment; an internal row deletion merges adjacent increments; deleting the top row drops the last increment.

Every move from `X_d(a,b)` is in exactly one of these classes.

1. **Central-column deletion.** Any of the `d` columns in the central gap decrements `d` to `d-1`, giving `X_(d-1)(a,b)`.
2. **Left-staircase column deletion.** A column in the left staircase decrements one of the left-hand 1-increments. Deleting the first column trims the leading zero and gives `X_d(a-1,b)`; any other such deletion creates one zero increment.
3. **Right-staircase column deletion.** A column in the right staircase creates one zero increment among the right-hand 1-increments.
4. **Left-staircase row deletion.** Merging two adjacent left 1-increments creates a 2; deleting the row immediately below the central gap merges `1+d` to `d+1`.
5. **Right-staircase row deletion.** Merging two adjacent right 1-increments creates a 2; deleting the central row, when a right staircase exists, merges the adjacent increments `d` and `1` into `d+1`.
6. **Top-row deletion.** If `b>0`, this gives `X_d(a,b-1)`. If `b=0`, the top row is the central row and the result is the staircase `S_a`.

These cases are exhaustive because the increment encoding has only three legal move types: decrement a positive increment, merge adjacent increments, or delete the final increment.

## 3. Cross-axis response lemma with all boundary indices

Let the increment sequence be `c=(c_1,...,c_{N+1})=(1^a,d,1^b)`, where `N=a+b`. Let `s_i=c_1+...+c_i` be the bottom-to-top row lengths.

The response used below is the standard cross-axis response:
- after deleting bottom-to-top row `i`, delete column `s_i` of the resulting partition;
- after deleting column `j`, delete the row whose top-to-bottom index is the original height of column `j`.

The exact map is as follows.

| First move | Index/range | Perpendicular response | Result |
|---|---|---|---|
| Decrement first left 1 | `c_1`, if `a>0` | None needed; trim leading zero | `X_d(a-1,b)` |
| Decrement an internal left 1 | `c_i`, `2<=i<=a` | Delete bottom-to-top row `i`, merging the zero `c_i` with `c_{i+1}` | `X_d(a-1,b)` |
| Decrement a right 1 | `c_{a+1+k}`, `1<=k<=b` | Delete bottom-to-top row `a+1+k`; merge the zero with the next 1, or drop the final zero when `k=b` | `X_d(a,b-1)` |
| Merge two left 1s | `c_i,c_{i+1}`, `1<=i<a` | Delete column `s_i=i`, decrementing the merged 2 to 1 | `X_d(a-1,b)` |
| Merge left 1 with `d` | `c_a,c_{a+1}`, if `a>0` | Delete column `s_a=a`, decrementing `d+1` to `d` | `X_d(a-1,b)` |
| Merge `d` with first right 1 | `c_{a+1},c_{a+2}`, if `b>0` | Delete column `s_{a+1}=a+d`, decrementing `d+1` to `d` | `X_d(a,b-1)` |
| Merge two right 1s | `c_{a+1+k},c_{a+2+k}`, `1<=k<b` | Delete column `s_{a+1+k}=a+d+k`, decrementing the merged 2 to 1 | `X_d(a,b-1)` |
| Delete the top row | Last increment | No second move needed if `b>0` | `X_d(a,b-1)` |
| Delete the top row | `b=0` | Exceptional boundary | `S_a` |

The central decrement `d|->d-1` is the separate move to `X_{d-1}(a,b)`.

**Proof.** For a column deletion in the left staircase, column `j=i` has original height `N+2-i`. Removing the row at that top-to-bottom index is bottom-to-top row `i`, which merges the zero increment `c_i` with its successor. For a right column `j=a+d+k`, its original height is `b+1-k`, corresponding to bottom-to-top row `a+1+k`; this merges the right zero with its successor, or drops it at the top boundary. For a row deletion at bottom-to-top index `i`, the perpendicular column is the deleted row's length `s_i`; it lies in the newly merged increment and reduces that increment by one. The table lists every adjacent pair, including both interfaces with the central spike. The only top-row case not returning to the single-spike family is `b=0`, when the last increment is `d` and deletion leaves `S_a`. This is an index proof for all `a,b>=0`, not a finite-range observation. `QED`

A separate transcription guard is in `research/crim4_q_base_case_check.py`. It checks the index map on `2<=d<=7`, `0<=a,b<=8`; that bounded sweep is only a typo/boundary check, not the proof above.

## 4. The SG-zero witness is an infinite theorem

The source definitions and hypotheses are explicit. For a partition `lambda=[lambda_1,...,lambda_r]` with conjugate `lambda'`, the paper defines OAE by requiring both `lambda_i` and `lambda'_i` to be even for every odd index `i`; EAO requires both to be odd for every even index `i` (Section 2.2, p. 4). Theorem 1 states that every OAE partition is a P-position. Theorem 2 states that an EAO partition is a P-position if and only if it has even Dyson rank, under the hypotheses `lambda_1>1` columns and `r>1` rows (Section 3.2, pp. 8-9; arXiv:2606.16828v1).

A useful source-theorem application is available for every odd spike, not just `d=3`.

**Lemma.** If `d>=3` is odd and `a+b` is odd, then `X_d(a,b)` is a P-position.

**Proof.** Put `N=a+b`. The partition is

```
lambda_d(a,b) = (N+d, N+d-1, ..., a+d, a, a-1, ..., 1).
```

There are two parity cases.

- If `a` is even and `b` is odd, then the partition is OAE: every odd-indexed row has even length, and every odd-indexed column has even height. For rows, the upper block has lengths `N+d+1-i`; since `N+d` is even, these are even at odd `i`. In the lower block, `b+1` is even, so odd row indices correspond to odd offsets `t`, and `a+1-t` is even. For columns, the heights are `N+2-j` for `j<=a`, `b+1` for `a<j<=a+d`, and `N+d+1-j` for `j>a+d`; these are all even at odd `j`.
- If `a` is odd and `b` is even, then the partition is EAO: every even-indexed row has odd length, and every even-indexed column has odd height. The same formulas show this, since `b+1` is odd, `a+1` is even, and `N+d+1` is odd.

In the second case the number of rows is `r=N+1>1`, the number of columns is `lambda_1=N+d>1`, and the Dyson rank is `|r-lambda_1|=d-1`, which is even. Thus Theorem 2 applies. In the first case Theorem 1 applies without further hypotheses. This is an application of the source's theorems, not a new P/N result. `QED`

In particular, both `X_3(a,b)` and `X_5(a,b)` are P when `a+b` is odd.

## 5. Exact first-level option closure for Q

This section lists every first-level child of `Q(a,b)=X_4(a,b)`, with its exact parameter map. Put `N=a+b`, odd and at least 5.

Define
```
ZL4(p,q,r) = (1^p,0,1^q,4,1^r),  p>=1,
ZR4(p,q,r) = (1^p,4,1^q,0,1^r),  p>=0,
D24(p,q,r) = (1^p,2,1^q,4,1^r),
D42(p,q,r) = (1^p,4,1^q,2,1^r).
```

All Q options are exactly:

| Move in Q | Result | Parameter total |
|---|---|---:|
| Decrement central 4 | `X_3(a,b)` | `N`, odd |
| Decrement first left 1, if `a>0` | `X_4(a-1,b)` | `N-1`, even |
| Decrement internal left 1 at `i=2,...,a` | `ZL4(i-1,a-i,b)` | `N-1`, even |
| Decrement right 1 at `j=1,...,b` | `ZR4(a,j-1,b-j)` | `N-1`, even |
| Merge adjacent left 1s at `i,i+1`, `1<=i<a` | `D24(i-1,a-i-1,b)` | `N-2`, odd |
| Merge last left 1 with central 4, if `a>0` | `X_5(a-1,b)` | `N-1`, even |
| Merge central 4 with first right 1, if `b>0` | `X_5(a,b-1)` | `N-1`, even |
| Merge adjacent right 1s at `j,j+1`, `1<=j<b` | `D42(a,j-1,b-j-1)` | `N-2`, odd |
| Delete top row, if `b>0` | `X_4(a,b-1)` | `N-1`, even |
| Delete top row, if `b=0` | `S_a` | `a=N`, odd |

This is exhaustive: it lists every positive-increment decrement, every adjacent merge, and the final-increment deletion. The two ordered double-spike families must remain distinct; meld order matters in CRIM.

### Exact P/N fingerprints of the new child families

Raghav's public 17-state DFA has the transition identity
```
delta*(s, E^k) = delta*(s, E^(k+2))   for every state s and every k>=2.
```
Consequently, the word block `E^4N` induces exactly the same state transformation as `E^2N`. Replacing a 4-spike block by a 2-spike block therefore preserves P/N status, although it does not preserve Grundy value.

Applying the DFA gives these infinite P/N classifications:
```
ZL4(p,q,r) is P iff p and r have opposite parity;
ZR4(p,q,r) is P iff p and r have the same parity;
D24(p,q,r) is P iff p and r have the same parity;
D42(p,q,r) is P iff p and r have the same parity.
```
The middle parameter q is unrestricted in all four statements.

The final DFA states make the calculation explicit:
- ZL4: state 2 for (p odd, r even); state 8 for (p odd, r odd); state 9 for (p even, r even); state 14 for (p even, r odd).
- ZR4, D24, D42: state 2 for (p even, r even); state 8 for (p even, r odd); state 9 for (p odd, r even); state 14 for (p odd, r odd).

Among these states, 2 and 14 are accepting. This is an application of the existing DFA, not a new automaton or a positive-Grundy result. Source: [Raghav's R07 CRIM solution, Theorem 1](https://github.com/raghavs1729/Research-Math/blob/2fbe0ded702af68698f28916cbdf5a5f3521caef/2026-11-number-theory-q-series/07-other/conj-sweep/R07-crim.md).

### Exact conditional mex closure

For every odd `N=a+b>=7`, the following positive-Grundy statements would close the Q mex:

1. `G(X_4(u,v))=1` for even `u+v>=6`.
2. `G(X_5(u,v))=2` for even `u+v>=6`.
3. `G(ZL4(p,q,r))` and `G(ZR4(p,q,r))` belong to `{0,2}` for even `p+q+r>=6`.
4. `G(D24(p,q,r))` and `G(D42(p,q,r))` belong to `{0,2}` for odd `p+q+r>=5`.

Together with the proved odd-spike P lemma, these give:
- an SG-0 option `X_3(a,b)`;
- an SG-1 option by decrementing the first left 1, or, if `a=0`, deleting the top row, to an even-total `X_4`;
- an SG-2 option by merging the central 4 with an adjacent 1 to an even-total `X_5`;
- no SG-3 option, because every other child lies in ZL4, ZR4, D24, or D42 and has value 0 or 2.

The one-sided boundary `b=0` additionally requires `G(S_a)!=3` for odd `a>=7`, because deleting the top row gives `S_a`. The exact staircase conjecture would imply this, but cannot be assumed here.

**Crucial status:** the four new `{0,2}`-range statements and the even-total X4/X5 positive-Grundy formulas are not proved here. The DFA proves only which members are SG 0; it does not turn rejecting states 8 and 9 into SG 2. This is the exact remaining positive-nimber closure, not a completed Q proof.

## 6. Exact mex status, fixed base case, and the logical gap

Take `N=a+b` odd, `N>=5`, and `Q(a,b)=X_4(a,b)`.

The SG-zero option is proved: decrement a central column to obtain `X_3(a,b)`, which is P by Section 4.

### Stable-range candidates and small exceptions

Finite exact recursion suggests the stable formulas
- `G(X_4(u,v))=1` for even `u+v>=6`;
- `G(X_5(u,v))=2` for even `u+v>=6`.

The lower threshold `u+v=4` has exceptions. For `u=0,1,2,3,4`, the values are:

| Family | SG values at total 4 |
|---|---|
| `X_4(u,4-u)` | `(1,1,1,2,2)` |
| `X_5(u,4-u)` | `(2,2,4,1,1)` |

In particular, `X_5(2,2)` has SG 4. These stable-range formulas remain conjectural; the finite data are not an infinite proof.

### Q at total 5: exact finite base case

The six positions `Q(a,5-a)`, `a=0,...,5`, have the following complete option-SG sets, obtained by memoized mex recursion on the exact increment-game move set:

| `(a,b)` | `G(Q(a,b))` | SG values among all options |
|---|---:|---|
| `(0,5)` | 3 | `{0,1,2}` |
| `(1,4)` | 3 | `{0,1,2}` |
| `(2,3)` | 3 | `{0,1,2,4}` |
| `(3,2)` | 3 | `{0,1,2,4}` |
| `(4,1)` | 3 | `{0,1,2,4,5}` |
| `(5,0)` | 3 | `{0,1,2,4}` |

Thus `N=5` is a valid finite base case: every position has options of SG 0, 1, and 2, and none of its options has SG 3. The reproducible checker is `research/crim4_q_base_case_check.py`. This fixed computation handles the total-4 child exceptions, but it does not prove the general Q family.

### Critical mex correction

The cross-axis response lemma says that a non-central child `Y` has a reply to an even-total `X_4` position. If that target is SG 1, this proves only
```
G(Y) != 1.
```
It does **not** prove `G(Y)!=3`. A position of Grundy value 3 is required to have an SG-1 option, so the earlier inference was logically invalid. The response lemma is still valid as a structural move-pairing statement; its previous use as the no-SG-3 proof is withdrawn.

The actual unresolved mex obligations are:

1. Prove the stable even-total `X_4` SG-1 and `X_5` SG-2 formulas for totals at least 6.
2. Prove that **no** legal Q-option has SG 3. For each non-central child this needs a genuine SG-3 reply (or another independent certificate excluding 3), not merely an SG-1 reply.
3. Handle the one-sided top-row deletion `Q(a,0)->S_a` without assuming the staircase conjecture.

Consequently, the odd-spike P lemma, the exact perpendicular-response map, and the finite `N=5` base case are established, but **`G(Q(a,b))=3` remains unproved**. Do not extend finite tables as a substitute.

## 7. Narrow even-even X5 route for Q != 2 (30 November 2026)

This section starts from PR #5 at commit
[6316eec](https://github.com/hang4309/open-math-research/commit/6316eec00f5549f25352acb47615f04d34289a6a).
The sole positive-nimber target in this step is

$$
\mathsf H:\qquad
G(X_5(u,v))=2
\quad
(u,v\in 2\mathbb Z_{\ge0},\ u+v\ge6).
$$

**Checkpoint status at 7777355: H is not proved.** Section 8 below supersedes the open subcases resolved since this checkpoint. The conditional bridge to Q, the exact zero-option
classification, and the obstruction to a same-family response induction below
are proved symbolically. No new finite SG enumeration is used.

### 7.1 The even-even bridge is sufficient for Q != 2

Let $a+b=N$ be odd and $N\ge7$. Exactly one of $a,b$ is odd.
Choose the even-even pair $(u,v)$ as follows.

| Parity of Q parameters | Even-even pair | Q move to $X_4(u,v)$ | Q move to $X_5(u,v)$ |
|---|---|---|---|
| $a$ odd, $b$ even | $(a-1,b)$ | Decrement the first left 1 and trim its leading zero | Merge the last left 1 with the central 4 |
| $a$ even, $b$ odd | $(a,b-1)$ | Delete the final 1 | Merge the central 4 with the first right 1 |

The required 1 exists because the side in question is odd and hence positive.
Both moves are legal even when that side has length one. Thus
$u,v\ge0$ are even and $u+v=N-1\ge6$, including the boundaries $u=0$
or $v=0$. In addition, central decrement gives

$$
X_5(u,v)\longrightarrow X_4(u,v).
$$

**Conditional bridge theorem.** If H holds, then $G(Q(a,b))\ne2$ for
every odd $a+b\ge7$.

**Proof.** The table supplies an option of Q with value
$G(X_5(u,v))=2$. The mex of a set containing 2 is not 2. This does not
require any exact value for $X_4(u,v)$. $\square$

No odd-odd X5 statement is required. The already completed total-five Q
certificate in Section 6 remains the separate boundary certificate; this
argument does not extend H below its threshold or recompute that certificate.

This bridge also admits the strictly weaker sufficient hypothesis
$2\in\{G(X_4(u,v)),G(X_5(u,v))\}$, since both are Q options.
That disjunction is **also unproved**. The edge $X_5\to X_4$ prevents
both values being 2 but does not force either one to be 2.

### 7.2 All first-level children and the exact zero-option set

Fix even $u,v\ge0$ and put $m=u+v\ge6$. In the following table,
every internal parameter is nonnegative unless otherwise indicated.
The labels ZL5, ZR5, D25, and D52 are only abbreviations for the displayed
children of this one target; no additional family classification is assumed.

| Move from $X_5(u,v)$ | Child | Conditions | Proved P/N status |
|---|---|---|---|
| Central decrement | $X_4(u,v)$ | Always | N |
| Decrement first left 1 | $X_5(u-1,v)$ | $u>0$ | P |
| Decrement internal left 1 | $ZL5(p,q,v)=(1^p,0,1^q,5,1^v)$ | $p\ge1,\ p+q=u-1$ | N |
| Decrement right 1 | $ZR5(u,q,r)=(1^u,5,1^q,0,1^r)$ | $q+r=v-1$ | N |
| Merge two left 1s | $D25(p,q,v)=(1^p,2,1^q,5,1^v)$ | $p+q=u-2$ | N |
| Merge left interface | $X_6(u-1,v)$ | $u>0$ | N |
| Merge right interface | $X_6(u,v-1)$ | $v>0$ | N |
| Merge two right 1s | $D52(u,q,r)=(1^u,5,1^q,2,1^r)$ | $q+r=v-2$ | N |
| Delete final 1 | $X_5(u,v-1)$ | $v>0$ | P |
| Delete final 5 | $S_u$ | $v=0$, hence $u\ge6$ | P |

**Exact zero-option lemma.** The P options of $X_5(u,v)$ are precisely
the endpoint children marked P in the table (as a set, ignoring duplicate
moves).

**Proof.** Its canonical boundary word is
$$
w=(EN)^uE^5N(EN)^v,\qquad |w|=2m+6.
$$
The complete P/N theorem already available implies that every canonical
word of odd length is N:
[Raghav, R07, Corollary 1](https://github.com/raghavs1729/Research-Math/blob/2fbe0ded702af68698f28916cbdf5a5f3521caef/2026-11-number-theory-q-series/07-other/conj-sweep/R07-crim.md).

Every non-endpoint move in the table deletes exactly one letter of $w$
and leaves a word starting with E and ending with N. Hence no canonical
trimming occurs, its length is $2m+5$, and its SG value is nonzero.
There are precisely two possible locations for trimming:

- If $u>0$, deleting the first E also trims the following leading N,
  giving $X_5(u-1,v)$.
- Deleting the last N trims the final E when $v>0$, giving
  $X_5(u,v-1)$; when $v=0$, it trims the final five E's, giving $S_u$.

The two X5 children have odd parameter total, so Section 4 proves they
are P. When $v=0$, $u=m$ is even, so the even-staircase theorem proves
$G(S_u)=0$. This exhausts all moves and proves the claim. $\square$

In particular, an SG-0 child exists for every parameter pair in H:
use the top-row deletion, including the $v=0$ boundary.

### 7.3 The first unclosed mex condition and its smallest chosen input

Let $\mathcal R(u,v)$ be the set of N children in the table. Since
the zero-option condition is already proved, the exact remaining
statement is

$$
G(X_5(u,v))=2
\quad\Longleftrightarrow\quad
\left(\exists\,Y\in\mathcal R(u,v):G(Y)=1\right)
\land
\left(\forall\,Y\in\mathcal R(u,v):G(Y)\ne2\right).
\tag{7.1}
$$

The **first unclosed condition** is the existence of an SG-1 child.
The natural central witness would be supplied by the narrow input

$$
\mathsf C_4:\qquad
G(X_4(u,v))=1
\quad
(u,v\text{ even},\ u+v\ge6).
$$

C4 is not proved. Current P/N information says only $G(X_4(u,v))\ne0$.
C4 is a sufficient input for this chosen witness, **not a necessary
condition for H**: a different child could provide SG 1.

There is a concrete obstruction to declaring C4 an automatic induction
step. Its SG-0 witness is available by merging the central 4 with a
neighboring 1, reaching an odd-total X5. But C4's no-SG-1 condition already
includes the central child

$$
X_4(u,v)\longrightarrow X_3(u,v),\qquad G(X_3(u,v))\ne1.
\tag{7.2}
$$

For these even-even parameters the existing DFA sends $X_3(u,v)$
to rejecting state 8, so only nonzeroness is established. To see the
state calculation without a parameter sweep, write $A=EN$. Then
$A^u$ sends state 0 to 0 if $u=0$, and to 10 if $u>0$ is even;
$E^3N$ sends both 0 and 10 to 8; and $A$ exchanges 8 and 2.
Even $v$ returns to 8.

Moreover, the only moves from $X_3(u,v)$ that can create a 4-spike
are interface merges, giving $X_4(u-1,v)$ or $X_4(u,v-1)$.
Their parameter totals are odd. Thus this central child cannot reply
in one move to any even-even X4 position. Equation (7.2) records a
necessary exclusion for the chosen C4 route; it is not a claim to have
proved or started a separate full X3/T classification.

Even granting C4 would leave the second condition in (7.1) open.
Under C4 the exact remaining requirement would be

$$
\forall\,Y\in\mathcal R(u,v)\setminus\{X_4(u,v)\},
\qquad G(Y)\ne2.
\tag{7.3}
$$

Consequently, the current route does **not** reduce to one missing
X4 equality alone.

### 7.4 Why replies within the even-even X5 family do not close no-two

Here a reply means one legal move from a first-level child.

**Same-family reply lemma.** For an N child $Y$ in the table,
a move $Y\to X_5(s,t)$ with both $s,t$ even exists if and only if
$Y$ is one of the following two endpoint-adjacent cases:

$$
\begin{aligned}
Y&=(1,0,1^{u-2},5,1^v)
   &&\longrightarrow X_5(u-2,v)
   &&(u\ge2),\\
Y&=(1^u,5,1^{v-2},2)
   &&\longrightarrow X_5(u,v-2)
   &&(v\ge2).
\end{aligned}
\tag{7.4}
$$

The first is obtained by decrementing the second left 1 in the parent;
the reply decrements the first remaining 1 and trims two leading zeros.
The second is obtained by merging the last two right 1s; the reply drops
the final 2.

**Exhaustiveness proof.** Inspect the three legal increment operations.

- In ZL5, merging away the unique zero gives $X_5(u-1,v)$, of odd
  parameter total. A decrement or a merge elsewhere retains that zero,
  except that decrementing the first 1 when $p=1$ trims both leading
  zeros, exactly the first case of (7.4). Dropping the last increment
  cannot remove this internal zero while preserving the 5.
- In ZR5, merging away the zero, or dropping it if it is final, gives
  $X_5(u,v-1)$, of odd total. No first-increment trimming can reach
  this zero past the positive 5. Other moves preserve the zero or
  remove the 5.
- In D25, decrementing the 2 to 1 gives $X_5(u-1,v)$. Other moves
  retain the 2, increase an exceptional increment, or remove the 5;
  none yields an even-even X5.
- In D52, decrementing the 2 gives $X_5(u,v-1)$. The only additional
  way to remove the 2 while preserving the 5 is to drop it when it
  is the final increment, exactly the second case of (7.4).
- In the central child X4, the only ways to create a 5-spike are the
  two interface merges, giving $X_5(u-1,v)$ or $X_5(u,v-1)$.
- In either interface child X6, the only way to obtain a 5-spike
  is to decrement the 6, preserving the child's odd parameter total.

Every listed odd total prevents both parameters being even.
These cases exhaust all N children and all possible moves to a
single 5-spike. $\square$

For $m\ge8$, the two replies in (7.4) have total $m-2\ge6$;
a strong induction hypothesis for H could exclude SG 2 for those
two child types. For $m=6$, their totals are 4 and H does not apply.
The known small-parameter exceptions must not be silently absorbed
into the induction.

A mandatory unresolved child is already visible at an interface:
$$
Y_L=X_6(u-1,v)\quad(u>0),\qquad
Y_R=X_6(u,v-1)\quad(v>0).
\tag{7.5}
$$
At least one exists for every $m\ge6$. Both are N, by the zero-option
lemma, and neither can reply to any even-even X5. Their central replies are
$$
Y_L\to X_5(u-1,v),\qquad
Y_R\to X_5(u,v-1),
$$
whose values are **0**, not 2. Thus an SG-2 reply certificate confined
to even-even X5 cannot settle even these mandatory children.
This proves nonclosure of that response scheme; it does not prove that
H is false, or rule out a different mex argument.

### 7.5 Exact scope of the result and the remaining dependency

The proved results of this step are:

1. The even-even bridge H implies $Q\ne2$, including all parameter
   boundaries for odd Q total at least 7.
2. The exact SG-zero option classification for the even-even X5 target.
3. The complete classification (7.4) of replies from N children back
   into even-even X5, and the mandatory interface obstruction (7.5).

The intended equality $G(X_5(u,v))=2$ is **still open**.
The first missing mex condition is an SG-1 child. For the central
witness route, the smallest proposed new input is C4 on even-even
parameters only; even after C4, the no-SG-2 condition (7.3) remains
independent and includes (7.5). No odd-odd X5 formula is needed by
the bridge, and none is assumed here.

If H is eventually proved, then for odd $a+b\ge7$ we may conclude
$G(Q(a,b))\notin\{0,2\}$: the exclusion of 0 is already supplied
by $Q\to X_3(a,b)$. We still may not conclude $G(Q)=3$.
In particular, H and $X_5\to X_4$ imply only $G(X_4)\ne2$,
not $G(X_4)=1$. A proof of exact Q=3 still needs a proved SG-1
option and exclusion of SG 3 from every Q child, including the
one-sided staircase boundary in Section 6.

This update adds no finite SG sweep, changes no verifier or workflow,
and does not merge PR #5 or change its Draft status.

## 8. Proved positive-nimber progress (30 November 2026)

**Checkpoint at 635078d.** Section 9 below supersedes the remaining u=2 cases in this checkpoint.

Complete proofs are in
[CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md).
The preceding Section 7 remains the record of the earlier obstruction;
the following results replace its unresolved claims on the stated subdomains.

### 8.1 The one-witness now covers every positive even right side

For even $u\ge0$ and even $v\ge2$,
$$
\boxed{G(1^u,5,1^{v-1},0)=1.}
$$
Decrementing the last 1 of $X_5(u,v)$ reaches this position.
Its proof lifts a terminal-zero SG-1 suffix through an OAE prefix:
suffix moves are P by the existing automaton, while every prefix
move has a paired reply into a strictly shorter SG-1 position.
The extra E's produced by a row-pair reply are even in number, so
the odd-spike hypothesis is preserved. The induction uses total
word length, even when the spike grows.

Thus the SG-0 and SG-1 option conditions are proved for all
even-even X5 with $v\ge2$. The central X4=1 candidate from Section 7
is no longer required for this witness. The $v=0$ boundary remains
separate.

### 8.2 An exact SG-2 reply family

The auxiliary theorem
$$
\boxed{
G(d,1^q,0^k,1)=2
\quad(d\ge3,\ k\ge1,\ q\ge0,\ d+k\text{ odd})
}
$$
is proved by an induction on $d+k$ at $q=0$, followed by induction
on $q$. Its zero and one options come from protected boundary
ends; each other option has an explicit SG-2 reply.

An immediate unconditional consequence is
$$
G(X_c(0,b))\ne2
\quad(c\ge4\text{ even},\ b\ge1).
$$
For $b\ge2$, decrement the penultimate 1 to reach
$(c,1^{b-2},0,1)$ of SG 2; for $b=1$, drop the final 1 to an
even row of SG 2.

### 8.3 Exact odd-spike boundary theorem

The remaining zero-gap and double-spike options are handled by
additional proved SG-2 reply families in the same proof note.
All dependencies are established before use. In particular, the
terminal-2 base $(d,1,1,2)$ is proved SG 1 symbolically, not assumed
from a finite table. This closes the induction
$$
\boxed{
G(X_d(0,n))=2
\quad(d\ge5\text{ odd},\ n\ge4\text{ even}).
}
$$

Consequently, the target equality is now proved on the entire
required $u=0$ boundary:
$$
G(X_5(0,v))=2\quad(v\ge4\text{ even}).
$$

### 8.4 What this proves for Q and what remains

There are now unconditional infinite Q exclusions:
$$
\boxed{
G(Q(0,b))\ne2\ (b\ge1),\qquad
G(Q(1,b))\ne2\ (b\ge4\text{ even}).
}
$$
The first follows from the even-spike reply family. For the second,
merge the left 1 with the central 4 to reach $X_5(0,b)$ of SG 2.
These cover every a=0 and a=1 member of the original odd-total
Q target.

| Remaining X5 parameter domain | Zero option | One option | No SG-2 option |
|---|---|---|---|
| $u=0,\ v\ge6$ even | Proved | Proved | Proved; exact value 2 |
| $u>0$ even, $v\ge2$ even, $u+v\ge6$ | Proved | Proved | Still open in full |
| $u\ge6$ even, $v=0$ | Proved | Still open | Still open in full |

General Q!=2 and exact Q=3 remain open. No symmetry between the
two parameter axes is assumed. These are symbolic positive-nimber
proofs using the existing P/N theorem; no new finite SG sweep or
Lean formalization is claimed.

## 9. Two-left-one strip proved (30 November 2026)

**Checkpoint at 23ad8b3.** Section 10 below further reduces the proposed u=4 F input; it does not yet prove that input.

The complete new proof is
[CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md](CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md),
built on the preceding positive auxiliary note at parent commit 635078d.

### 9.1 Exact new X5 strip

For every odd d>=5 and every even n>=4,
$$
\boxed{G(X_d(2,n))=2.}
$$
In particular, the entire u=2 part of the requested even-even X5 target
u+v>=6 is proved. Its SG-0 and SG-1 options were already available;
the new argument closes every no-SG-2 option condition.

The four moves in the S2=(1,1) prefix have paired replies to the bare
suffix with initial increment d or d+2, both within previously proved
families. Suffix moves require separate positive-value proofs. The new
note proves the two restricted zero-block families
$$
G(1,1,c,1^q,0,1)=2\quad(c\ge4\text{ even},q\ge0),
$$
$$
G(1,1,d,1^q,0,0,1)=2\quad(d\ge5\text{ odd},q\ge0),
$$
then the necessary B/M/E/Z/J/D lifts. All small-width base values are
proved by symbolic parity recurrences and the P/N theorem. The n=4
terminal-2 base is proved separately; the main induction uses only n-2.

The n>=4 threshold is substantive: X_d(2,2) has a move to
(1,1,d,2), which the new note proves SG 2, so X_d(2,2) itself is not 2.
This lies below the original target's u+v>=6 threshold.

### 9.2 Actual Q consequences and interface exclusions

The restricted zero-block theorem directly gives
$$
\boxed{G(Q(2,b))\ne2\quad(b\ge1).}
$$
For b>=2, decrement the penultimate right 1 to reach
(1,1,4,1^(b-2),0,1) of value 2. For b=1, drop the final 1 to
(1,1,4), also proved SG 2. This includes Q(2,3) symbolically and
does not use the old finite total-five certificate.

The exact X5 strip additionally gives
$$
\boxed{G(Q(3,b))\ne2\quad(b\ge4\text{ even}),}
$$
by merging the last left 1 with the central 4. No claim about Q(3,2)
is inferred from this move; the separate earlier total-five certificate
is unchanged.

The initially targeted left interface is now excluded on two strips:
$$
G(X_c(1,v))\ne2\quad(c\ge4\text{ even},v\ge0\text{ even}),
$$
$$
G(X_c(3,v))\ne2\quad(c\ge4\text{ even},v\ge4\text{ even}).
$$
The second is a consequence of the new exact X_(c+1)(2,v) value;
it does not prove the entire u=4 parent.

### 9.3 First remaining mex conditions and a narrow chosen dependency

| Remaining X5 domain (u,v even, u+v>=6) | Zero option | One option | No SG-2 option |
|---|---|---|---|
| u=0, v>=6 | Proved | Proved | Proved in Section 8 |
| u=2, v>=4 | Proved | Proved | Proved in this step |
| u>=4, v>=2 | Proved | Proved | Still open in full |
| u>=6, v=0 | Proved | Still open | Still open in full |

For u>=4,v>=2, the first missing mex condition is still that every
child avoids SG 2. A concrete necessary child exclusion is now
G(X4(u,v))!=2. For the penultimate-right-1 reply route to this child,
a sufficient new input is
$$
G(1^u,4,1^q,0,1)=2
\quad(u\ge4\text{ even},q=v-2\ge0\text{ even}).
$$
The first new prefix length is u=4. This is only a chosen sufficient
reply lemma for the central child; it is not necessary for the main
theorem and would not alone close its other option classes.
At v=0, the SG-1 witness remains the earlier first obstruction.

The new proof does not assume that arbitrary OAE melds preserve
positive SG values. For example, (4,0) is OAE and the even row (2)
has SG 2, but (4,0,2) has the already proved SG 1. The new note also
gives a symbolic counterexample to carrying all the old F rectangle
helpers through S2. Only the two restricted F domains above are used.

General Q!=2 and exact Q=3 remain open. No odd-odd X5 family is needed
or assumed. No new finite SG sweep, verifier change, or formalization
is claimed. Work remains in Q and PR #5 remains Draft.

## 10. Four-left-one F route reduced to a single position (30 November 2026)

**Historical checkpoint at d4d9c25:** the remaining B condition in this
section is now discharged in Section 11. The equivalence and auxiliary
proofs here remain valid.

Complete symbolic proofs are in
[CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md).
This checkpoint does not prove another full X5 strip or general Q!=2.

### 10.1 The exact current equivalence

Set
$$
F_q=(1^4,4,1^q,0,1),\qquad B=(1^4,3,0,1).
$$
The new proof establishes
$$
\boxed{
[\forall q\ge0\text{ even},\ G(F_q)=2]
\ \Longleftrightarrow\
[\forall q\ge0,\ G(F_q)=2]
\ \Longleftrightarrow\
G(B)\ne2.
}
$$
The condition G(B)!=2 is still open. This equivalence must not be
reported as a proof of the F equality.

Every prefix-move child of F_q now has a proved SG-2 reply. The required
prefix closure is empty, S2, D=(2,0), R=(3,1), C=(1,1,0,0), S4;
all horizontal spills are even. The smaller D/R/C prefixes have proved
restricted F values, and the protected-ends one-witness is proved
independently of F.

At q=0, the complete distinct suffix children are:

| Child | Status |
|---|---|
| B=(1^4,3,0,1) | Its exclusion from SG 2 is the only unresolved mex condition |
| (1^4,4,0,0) | SG 1, proved |
| (1^4,4,1) | Not SG 2: drop the final 1 to (1^4,4), proved SG 2 |
| (1^4,4,0) | P, proved |

For every q>=1, each other suffix child has a legal reply to F_(q-1).
Thus no extra odd-q theorem or infinite auxiliary hypothesis is missing:
B!=2 alone supplies the base and closes the entire q-induction.

### 10.2 New unconditional values and the failed helper

The new row theorem is
$$
\boxed{G(1^4,c)=1\ (c\ge1\text{ odd}),\quad
G(1^4,c)=2\ (c\ge2\text{ even}).}
$$
Its S5 base is proved by explicit mex witnesses, and all later cases
follow by a complete joint induction on c. In particular,
G(X_c(4,1))!=2 for every positive even c, by dropping the final 1.
This supplies a symbolic proof of Q(4,1)!=2, without the old finite
exact certificate.

A separate proved SG-2 family is
$$
\boxed{G(1,2,1,d,0)=2\quad(d\ge3\text{ odd}).}
$$
Consequently G(1^4,d,0)>=3 for every odd d>=3: it has options
of SG 0 (central decrement), 1 (drop zero to the row theorem),
and 2 (merge the middle two left 1s to the displayed family).
So the old proposed response
$$
(1^4,3,0,1)\longrightarrow(1^4,3,0)
$$
cannot certify exclusion of 2. This helper is proved false; the
parent F target remains unproved rather than refuted.

### 10.3 The first unclosed mex condition and minimal selected dependency

The remaining obligation in this chosen route is exactly
$$
\boxed{G(1,1,1,1,3,0,1)\ne2.}
$$
There are no remaining unproved parameter-family inputs in the
reduction to this position.

One possible sufficient reply would be
G(1^4,2,0,1)=2, obtained by decrementing the central 3. This is also
unproved, is not necessary for the exclusion, and must not be inferred
from its smaller S2 analogue. Its candidate SG-1 child
(1^4,2,0,0), conjugate to (3,0,1^4), has not been proved SG 1;
even that witness alone would not close its no-two condition.

The leading-decrement reply (1^3,3,0,1) is known not to be 2:
it can merge its left interface to the proved SG-2 position
(1^2,4,0,1). The drop reply is ruled out by Section 10.2.
Do not retry either as if it were a known SG-2 reply.

If B!=2 is later proved, the resulting F theorem would exclude 2
from Q(4,b) for every b>=2; b=1 is already handled above. This remains
a conditional consequence and would not alone settle all X5(4,v)
child types. The established X5 domains are still u=0 and u=2.
For u>=4,v>=2 the full no-two condition remains open; for u>=6,v=0
an SG-1 witness is also missing. The new X5(4,0)=1 value lies below
the target's u+v>=6 threshold.

General Q!=2 and exact Q=3 remain distinct open statements. This update
contains no new finite SG sweep, no odd-odd X5 classification, and no
T/U/V module work. PR #5 remains Draft.

## 11. Four-left-one base closed and restricted F domains proved (30 November 2026)

**Historical checkpoint at 7e2840e:** the proved F families and Q strip
remain valid. Section 12 supersedes the eight-child remaining list below.

Complete proof:
[CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md](CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md).
It uses the existing symbolic Q inputs and new complete mex arguments;
no finite SG recursion, parameter sweep, or old total-five certificate is
used as a positive-value input.

### 11.1 The former single-position obstruction is closed

The new proof establishes
$$
G(1^4,2,0,1)=2,
\qquad G(1^4,2,0,0)=1.
$$
The first equality supplies an explicit legal SG-2 reply from the old
obstruction:
$$
(1^4,3,0,1)\longrightarrow(1^4,2,0,1).
$$
Therefore
$$
\boxed{G(1^4,3,0,1)\ne2.}
$$
No exact value for that position is asserted. Its previous unresolved
status in Section 10 is superseded.

The new `c=2` base is not imported from the older `c>=4` theorem. Its
smaller prefix values are proved separately; the one witness is handled
by conjugation and SG-1 replies; and its last exceptional child
`(1^5,0,1)` has a proved SG-2 reply `(1,1,2,1,0,1)`.

### 11.2 Two unbounded restricted F families

The existing Part IV reduction immediately gives the selected c=4 family.
A further induction on the even central increment at q=0, followed by the
existing q repair, proves
$$
\boxed{G(1^4,c,1^q,0,1)=2
\quad(c\ge4\text{ even},\ q\ge0).}
$$
The actual c=4 start uses the new c=2,q=0 base. A separate two-zero base
then gives
$$
\boxed{G(1^4,d,1^q,0,0,1)=2
\quad(d\ge5\text{ odd},\ q\ge0).}
$$
These statements do not extend the first formula to c=2,q>=1, and do not
assert positive-SG preservation for arbitrary OAE prefixes.

For every even c>=4 and b>=1, the first family yields
$$
\boxed{G(X_c(4,b))\ne2.}
$$
At b=1, drop the final 1 to the already-proved even row after S4.
At b>=2, decrement the penultimate right-side 1 to the single-zero F
position with q=b-2. In particular,
$$
\boxed{G(Q(4,b))\ne2\quad(b\ge1).}
$$
This is an entire unbounded exclusion strip, not an exact Q=3 theorem.

### 11.3 Exact next boundary within Q

The main even-even X5 equality is still established only on u=0 and u=2.
For u=4 and every even v>=2, the central child X4(4,v) and the right
interface X6(4,v-1) now both avoid 2. The left interface X6(3,v) is
already excluded for even v>=4 by S2 equation (8.4), but the boundary
$$
G(X_6(3,2))\ne2
$$
is not proved here.

For the right-zero child
`ZR5(4,q,r)=(1^4,5,1^q,0,1^r)`, r=0 has the previously proved SG 1
when it occurs in the even-even parent. The new single-zero F theorem
handles r=1 by decrementing 5 to 4; the new two-zero theorem handles
r=2 by decrementing the penultimate tail 1. It does not settle all r>=3.
The other internal left-zero and double-spike children need separate
exclusions.

In particular, after applying the proved inputs, the no-two conditions
not closed by this argument at X5(4,2) are the following eight children:

| Move type | Remaining children whose values must avoid 2 |
|---|---|
| Three internal left decrements | `(1,0,1,1,5,1,1)`, `(1,1,0,1,5,1,1)`, `(1,1,1,0,5,1,1)` |
| Three left-one merges | `(2,1,1,5,1,1)`, `(1,2,1,5,1,1)`, `(1,1,2,5,1,1)` |
| Left interface | `(1,1,1,6,1,1)=X6(3,2)` |
| Terminal right-one merge | `(1^4,5,2)` |

The existing replies to X5(2,v) and X7(2,v) for the endpoint-adjacent
left-zero and left-double children work for even v>=4. At v=2 these
reply positions are known not to be 2 (S2 Section 7), so that argument
cannot be used there. The eight conditions above must not be summarized
as "only the left interface remains."

For all positive even v the SG-0 and SG-1 witnesses are already proved.
For even u>=6,v=0 the one witness remains open as well. General Q!=2,
exact Q=3, and the remaining even-even X5 domains are not claimed.

## 12. Four boundary exclusions closed; four remain (30 November 2026)

**Historical checkpoint at 515f55d.** The four-child remaining set and
selected unresolved reply below are superseded by Section 13. All proved
results and the failed last-deletion certificate remain valid.

This continuation uses the preceding base closure. It adds symbolic
interface, terminal-two and first-left-merge proofs, and records a
rigorously failed reply for one remaining left-zero child. The full
even-even X5 theorem and exact Q=3 remain open.

### 12.1 The left-interface boundary is closed

The [interface note](CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md) proves
$$
G(1,1,1,c,1)=
\begin{cases}
1,&c\ge1\text{ odd},\\
2,&c\ge2\text{ even}.
\end{cases}
$$
Consequently, dropping the final 1 gives
$$
G(X_c(3,2))\ne2\qquad(c\ge2\text{ even}).
$$
Together with S2 (8.4), this closes
$$
G(X_c(3,v))\ne2
\qquad(c\ge4\text{ even},\ v\ge2\text{ even}).
$$
In particular the left-interface child X6(3,v) now avoids 2 throughout
the positive-even-v part of the u=4 target. The odd-c E value is a
necessary local induction input; this does not assert a new full
odd-odd X5 theorem.

### 12.2 Two terminal replies and one exact left-child value

The [terminal-two proof](CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md), using
the independent [support note](CRIM4_Q_TERMINAL_TWO_SUPPORT.md), proves
$$
G(1,2,1,d,2)=2\qquad(d\ge3\text{ odd}).
$$
It gives the two direct exclusions
$$
G(1^4,d,2)\ne2,\qquad
G(1,2,1,d,1,1)\ne2.
$$
The first merges the second and third left 1s; the second merges its
final two 1s. They close two of the former eight boundary obligations
when d=5.

Separately, the [first-left-merge note](CRIM4_Q_FIRST_LEFT_MERGE.md)
proves the exact value
$$
G(2,1,1,d,1,1)=1\qquad(d\ge3\text{ odd}).
$$
Its proof uses the interface theorem but not the terminal-two theorem.
A first draft incorrectly called (1^3,d,0,0) a P position; its DFA
state is actually 9. The published proof instead gives it a legal
SG-1 reply (2,1,d,0,0). The required exclusion is thereby proved
without the false P claim.

### 12.3 Exact remaining conditions at X5(4,2)

The former eight unclosed children in Section 11 are now reduced to
these four:
$$
\mathcal R=
\left\{
\begin{aligned}
 &(1,0,1,1,5,1,1),\\
 &(1,1,0,1,5,1,1),\\
 &(1,1,1,0,5,1,1),\\
 &(1,1,2,5,1,1)
\end{aligned}
\right\}.
$$
They are the three internal left decrements and the last of the
three left-side merges. The first left merge now has value 1; the
middle left merge, left interface and terminal right merge have
explicit SG-2 replies and therefore avoid 2.

The complete parent has fourteen distinct children. Ten are now
proved to avoid 2; its SG-0 and SG-1 witnesses were already proved.
Thus the precise fixed-boundary equivalence is
$$
G(X_5(4,2))=2
\quad\Longleftrightarrow\quad
\forall P\in\mathcal R,\ G(P)\ne2.
$$
This equivalence concerns v=2 only. It neither settles those four
conditions nor reduces every larger even v to these four positions.

### 12.4 A failed reply and a smaller candidate set inside one remaining child

For the selected left-zero child put
$$
Z_d=(1^3,0,d,1,1),\qquad K_d=(1^3,0,d,1).
$$
The [left-zero boundary note](CRIM4_Q_LEFT_ZERO_BOUNDARY.md) proves
$$
G(1,2,0,d,1)=2,\qquad G(K_d)\ge3
\qquad(d\ge3\text{ odd}).
$$
Therefore dropping the last 1 of Z_d is not an SG-2 reply.
The attempted S2-prefix lift also fails its premise:
G(1,0,d,1)=2 whereas G(3,0,d,1)=1.

Among the twelve distinct children of Z_d, only the following four
remain possible SG-2 replies:
$$
\mathcal U_d=
\left\{
\begin{aligned}
 &(1,1,0,d,1,1),\\
 &(1,0,1,0,d,1,1),\\
 &(1,1,1,0,d,0,1),\\
 &(2,1,0,d,1,1)
\end{aligned}
\right\}.
$$
The other eight children are proved not to be 2. This isolates the
one-step reply route, not a necessary condition for G(Z_d)!=2.
A zero child is known, so the full mex condition is
$$
G(Z_d)\ne2
\quad\Longleftrightarrow\quad
[\text{no child of }Z_d\text{ has value }1]
\ \lor\
[\exists Y\in\mathcal U_d:\ G(Y)=2].
$$
Neither disjunct is proved here. The next chosen position remains
G(1,1,1,0,5,1,1)!=2, with the other three members of R also open.
Do not revive the failed last-deletion reply or assume an SG-1 option
of Z_d without proving it.

### 12.5 Scope of this continuation

The original even-even X5 equality remains proved on the u=0 and
u=2 strips only. For u=4, all three central/interface exclusions now
hold at every positive even v, but the complete no-two proof is not
finished. For even u>=6,v=0, the SG-1 witness is still missing as well.
General Q!=2 and exact Q=3 remain open.

The new arguments are complete symbolic mex proofs and parameter
inductions, checked by separate reviewers. Fixed/symbolic move and
DFA checks are transcription aids, not SG recursion or infinite-proof
certificates. No finite parameter sweep, old certificate rerun, new
CI certification or Lean formalization is claimed. PR #5 remains Draft.


## 13. The internal-zero reply closes one more child (30 November 2026)

**Historical checkpoint at a388675.** Its three residual conditions are
closed in Section 14; the C_d proof and failed-route conclusions remain valid.

The user's proposed candidate is now proved on its full stated domain:
$$
C_d=(1,1,1,0,d,0,1),\qquad
\boxed{G(C_d)=2\quad(d\ge3\text{ odd}).}
$$
The complete argument is in
[the internal-zero reply note](CRIM4_Q_LEFT_ZERO_C_REPLY.md).
Its two new auxiliary lemmas are
$$
G(1,0,1,0,d,0)=2,\qquad
G(1,1,1,0,d,0,0)=1
\qquad(d\ge3\text{ odd}).
$$
They follow from complete lists of six and eight distinct options,
respectively. The candidate itself has ten distinct options: five
positive-increment decrements, four distinct adjacent-merge results,
and one final deletion. The first or last child supplies 0; decrementing
the final 1 supplies the displayed SG-1 auxiliary; every child avoids 2.

The central-decrement reply uses Four I.7 at even c=d-1>=4. At d=3,
the target (1,1,0,0,2,0,1) is covered separately by Closure Section 3.6.
No old theorem is extended beyond its proved domain. The SG-1 argument
uses the repaired auxiliary (2,1,d,0,0) from First Section 3.1, never
the rejected P label for (1,1,1,d,0,0).

For the former selected child
$$
Z_d=(1,1,1,0,d,1,1),
$$
decrementing its penultimate 1 is the legal move Z_d -> C_d. Hence
$$
\boxed{G(Z_d)\ne2\quad(d\ge3\text{ odd}).}
$$
This proves the second disjunct of Section 12.4's exact mex boundary.
It does not assert an exact value for Z_d or that Z_d has an SG-1 option.
The old last-deletion reply still has value at least 3 and remains failed.

At X5(4,2), eleven of the fourteen distinct children are now known
to avoid 2. The exact remaining set is
$$
\mathcal R_{\mathrm{new}}=
\left\{
\begin{aligned}
 &(1,0,1,1,5,1,1),\\
 &(1,1,0,1,5,1,1),\\
 &(1,1,2,5,1,1)
\end{aligned}
\right\}.
$$
The already-proved zero and one witnesses give
$$
G(X_5(4,2))=2
\quad\Longleftrightarrow\quad
\forall P\in\mathcal R_{\mathrm{new}},\ G(P)\ne2.
$$
These three exclusions remain open. No further claim about their
values is made by the C_d proof. The whole u=4 strip, the remaining
even-even X5 theorem, general Q!=2 and exact Q=3 remain open.
For even u>=6,v=0, the SG-1 witness also remains missing.

The argument uses old symbolic inputs and complete mex reasoning,
with separate review and a fresh verification pass. Its new finite-state
and affine-move checks are transcription checks, not SG recursion,
parameter sweeps, a new CI certificate, or Lean formalization.


## 14. The four-left-one v=2 base is closed (30 November 2026)

**Historical checkpoint at ab45922.** Section 15 adds the d=3 endpoint
and advances the v=4 reduction; the proofs and domain statements below
remain the record of this earlier argument.

Three independent terminal-deletion reply proofs close the last
three child exclusions from Section 13. For every odd d>=3,
$$
\boxed{
G(1,0,1,1,d,1)=
G(1,1,0,1,d,1)=
G(1,1,2,d,1)=2.
}
$$

| New value-two reply | Complete proof |
|---|---|
| (1,0,1,1,d,1) | [First left-zero terminal reply](CRIM4_Q_FIRST_ZERO_LAST_REPLY.md) |
| (1,1,0,1,d,1) | [Second left-zero terminal reply](CRIM4_Q_SECOND_ZERO_LAST_REPLY.md) |
| (1,1,2,d,1) | [Last left-merge reply](CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md) |

Deleting the last 1 from each corresponding parent with two final 1s
reaches its proved value-two reply. No exact value of those parent
children is needed. The first and last reply proofs have ten distinct
options each; the second also uses a six-option auxiliary
G(2,0,0,d,1)=2 and an explicit lower bound
G(1,0,1,d,1)>=3. Their positive-value dependencies are old inputs,
not one another or the desired X5 conclusion.

The complete fourteen-child mex in
[the combined base proof, Section 4](CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md#4-full-mex-of-x_d42-for-odd-d5)
now establishes the stronger unbounded-parameter statement
$$
\boxed{G(X_d(4,2))=2\qquad(d\ge5\text{ odd}).}
$$
In particular,
$$
\boxed{G(X_5(4,2))=2.}
$$
The previous three-child remaining set is empty for this base.
The parent has old SG-0 and SG-1 witnesses, and all fourteen children
are now proved not to have value 2.

The threshold d>=5 is kept explicit: the central-decrement exclusion
and the right-zero response use the old even parameter c=d-1>=4.
The three new terminal-reply lemmas themselves cover odd d=3, but
the full X_d(4,2) formula is not extended to d=3 by this argument.

Merging the fifth left 1 with c also gives the immediate exclusion
$$
\boxed{G(X_c(5,2))\ne2\qquad(c\ge4\text{ even}),}
$$
because its child X_(c+1)(4,2) has value 2. In particular
G(Q(5,2))!=2; no exact value of Q(5,2) is assigned.

### 14.1 Two similar-looking candidate replies fail

The successful first-zero reply is last deletion. Its alternative
penultimate-1 decrement reaches (1,0,1,1,d,0,1), which can merge
away its final zero to the new value-two reply; hence that alternative
is itself not 2. For the second zero,
$$
G(1,1,0,1,d,0,1)=0\qquad(d\ge3\text{ odd}),
$$
by the fixed DFA. Neither alternative is an SG-2 reply.
This does not affect the previously proved different candidate
(1,1,1,0,d,0,1)=2. Zero positions may not be interchanged.

### 14.2 Next Q checkpoint

The next selected fixed position is X5(4,4), or a uniform extension
from v=2 to larger positive even v. The old central and interface
exclusions and the zero/one witnesses remain available. At v=4,
the terminal-two child (1^4,5,1,1,2) can already delete its final 2
to the newly proved X5(4,2)=2, so that child avoids 2.
Other internal zero and merge children still require their own
proved exclusions; their values are not inferred from this base.

Complete equality on the original target domain is still known on
u=0 and u=2, now augmented by the u=4,v=2 base. The whole u=4 strip,
general even-even X5 equality, general Q!=2 and exact Q=3 remain open.
For even u>=6,v=0, the SG-1 witness still remains missing.
The arguments are symbolic mex proofs and exact finite-state identities,
not an SG parameter sweep or a new CI/Lean certificate.


## 15. Four merge exclusions remain at X5(4,4) (30 November 2026)

**Historical checkpoint at 58318f7:** the four-child ledger below
missed a direct reply for M6,7. Section 16 supplies that reply and
supersedes the count; the new theorems in Sections 15.1--15.3 remain valid.

The then-recorded four-left-one frontier was an explicit four-child obstruction
at X5(4,4). New uniform two-gap and D/C-prefix theorems close all left
and internal-right zero children on the stated strip. The full parent
value and the R/S4 merge-family values are still unproved.

### 15.1 The v=2 base now includes d=3

The separate [endpoint note](CRIM4_Q_FOUR_LEFT_BASE_D3.md) proves
$$
\boxed{G(X_d(4,2))=2\quad(d\ge3\text{ odd}).}
$$
At d=3, the two rows formerly using the general c=d-1>=4 Closure
formula both have one-step replies to its already-proved fixed base
C_*=(1^4,2,0,1)=2. The other twelve rows of the old complete table
already have inputs covering d=3. This supplies the endpoint while
preserving the older d>=5 proof as written.

The resulting direct exclusions are
$$
G(X_c(5,2))\ne2\quad(c\ge2\text{ even}),\qquad
G(1^4,d,2,1)\ne2\quad(d\ge3\text{ odd}).
$$
The second is obtained by decrementing its distinguished 2 to the
newly completed v=2 base. It supplies only one child exclusion for
an attempted even-central E lift, not that entire lift.

### 15.2 A uniform two-gap family and all right-zero exclusions

Put Z_d(p,q)=(d,1^p,0,1^q,0,1), and use the finite prefixes
D=(2,0), R=(3,1), C=(1,1,0,0), A=(1^4).
The [two-gap proof](CRIM4_Q_FOUR_LEFT_TWO_GAPS.md) gives
$$
\boxed{G(P\diamond Z_d(p,q))=2
\quad(P\in\{D,R,C,A\},\ d\ge5\text{ odd},\ p,q\ge0).}
$$
The outer induction follows the exact contracted-prefix order
empty/S2, then D, then R/C, then A. The inner induction decreases
p+q, with the old restricted F families as bases and external replies.
It does not assume arbitrary OAE positive-nimber preservation.

Consequently
$$
\boxed{G(1^4,d,1^p,0,1^r)\ne2
\quad(d\ge5\text{ odd},\ p\ge0,\ r\ge1).}
$$
For r=1, decrement d to the old even-central F family. For r>=2,
decrement the penultimate tail 1 to the new two-gap family.
The final-right-1 decrement is a separate already-proved SG-1 witness.
The d=3 base extension above does not lower this two-gap theorem's d>=5
threshold.

### 15.3 Two further prefix strips and the remaining left zeros

The independent [D/C strip proof](CRIM4_Q_DC_PREFIX_X_STRIPS.md) establishes
$$
\boxed{G(P\diamond(d,1^n))=2
\quad(P\in\{D,C\},\ d\ge5\text{ odd},\ n\ge4\text{ even}).}
$$
For each prefix, it proves the needed B/M, restricted NN terminal-zero,
E/J and terminal-two bases before the X induction. It completes the
whole D sequence before C. The even-row, odd-rectangle and odd-terminal-two
inputs are the actual D/C lemmas; the distinct R/S4 values are not substituted.

Both (1,1,0,1,d,1^n) and (1,1,1,0,d,1^n) can decrement one left 1
to C meld(d,1^n), of value 2. Together with the direct S2 replies,
this closes every left-1 decrement of X_d(4,n) for odd d>=5 and
even n>=4. The older failed C contraction at n=2 remains outside
the new strip's domain.

### 15.4 Historical four-child checkpoint

The [then-published eighteen-child reduction](https://github.com/hang4309/open-math-research/blob/ced35bb71c8fa1f4bea18d555b0611d37235afc1/research/CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md)
recorded fourteen exclusions proved and four remaining:

| Child of X_d(4,4), odd d>=5 | A sufficient candidate reply of value 2, still unproved |
|---|---|
| (2,1,1,d,1,1,1,1) | (3,1,d,1,1,1,1) |
| (1,2,1,d,1,1,1,1) | The same (3,1,d,1,1,1,1) |
| (1,1,1,1,d,2,1,1) | (1,1,1,1,d,2,0,1) |
| (1,1,1,1,d,1,2,1) | (1,1,1,1,d-1,1,2,1) |

Each displayed move is legal, but the target SG-2 claims are candidates.
Other replies may close the same exclusions. Since zero and one witnesses
already exist, G(X_d(4,4))=2 is equivalent to all four child exclusions,
not to the particular candidate target values.

The old inputs already close eleven of the eighteen children. The
adjacent-zero reply (1^4,d,1,0,0,1) is old F_{d,2}(1), not new progress.
The new Z family closes one additional right-zero row, and the C strip
closes two left-zero rows, giving fourteen.

At d=5, the next selected route is to test the candidate
G(3,1,5,1,1,1,1)=2, which would close the first two rows together.
No value is presumed for it. The full u=4 strip, general even-even X5,
general Q!=2, exact Q=3 and staircase conclusion remain open.
For even u>=6,v=0, the SG-1 witness gap is unchanged.
No SG parameter sweep, old finite-certificate rerun or new Lean/CI
certification is part of these results.


## 16. A direct central merge leaves three exclusions (30 November 2026)

**Historical checkpoint at 064d7b7.** Section 17 closes the three remaining
exclusions. The direct M6,7 reply and its domains below remain valid.

The user identified a direct reply for the formerly open M6,7 child.
The [one-step correction](CRIM4_Q_V4_CENTRAL_MERGE_REPLY.md) verifies
$$
(1,1,1,1,d,2,1,1)
\longrightarrow
(1,1,1,1,d+2,1,1)=X_{d+2}(4,2).
$$
It merges the adjacent d and 2. For every odd d>=5 in the current
v=4 table, d+2 is odd and at least seven, so the target has SG 2 by
the old v=2 base. The child therefore avoids 2. An S4-prefixed J
theorem is not needed for this row, and its candidate value remains
unproved.

The exclusion itself holds for every odd d>=1 using the endpoint-completed
base X_e(4,2)=2 for odd e>=3. Only the d=1 instance needs that endpoint;
the earlier odd-e>=5 base suffices for odd d>=3. The eighteen-child
reduction continues to use odd d>=5, matching its other inputs.

The [corrected full table](CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md) now has
fifteen exclusions proved and exactly three remaining:

| Remaining child, odd d>=5 | A sufficient SG-2 reply target, still unproved |
|---|---|
| (2,1,1,d,1,1,1,1) | (3,1,d,1,1,1,1) |
| (1,2,1,d,1,1,1,1) | The same (3,1,d,1,1,1,1) |
| (1,1,1,1,d,1,2,1) | (1,1,1,1,d-1,1,2,1) |

With the existing zero and one witnesses, G(X_d(4,4))=2 is equivalent
to these three children all avoiding 2. The proposed target values
remain sufficient routes, not necessary conditions. The parent value
has not been completed.

The corrected accounting is twelve old-input exclusions, including
M6,7, plus the previously established one Z and two C exclusions.
The earlier fourteen/four record overlooked an available old-base reply;
it did not reveal a false v=2 theorem or require a new J proof.
The [independent correction record](../audit/CRIM4_Q_M67_DIRECT_MERGE_REVIEW.md)
documents the move, source domains, and updated ledger.

At d=5, the next selected candidate remains G(3,1,5,1,1,1,1)=2,
which would close both left-merge children. The other remaining route
is the S4-prefixed E_4(1) candidate. Both are unproved. General Q,
the full u=4 strip, the staircase conclusion, and the even-u>=6,v=0
SG-1 witness gap remain open. No old proof or finite test is repeated.


## 17. The four-left-one v=4 theorem is closed (30 November 2026)

**Historical checkpoint:** this section records the completed v=4 stage; the current full-strip result and next boundary are in Section 18.

The complete [closure proof](CRIM4_Q_FOUR_LEFT_V4_CLOSURE.md) now establishes
G(X_d(4,4))=2 for every odd d>=5. It imports the fifteen accepted exclusions
from the fixed reduction at 064d7b7, then supplies the remaining three
SG-2 replies. The old v=2, two-gap and D/C proofs are reused unchanged.

The new chain consists of three notes with separate author/reviewer roles:

| New input | Exact domain and conclusion |
|---|---|
| [Short H/K replacements](CRIM4_Q_R_SHORT_REPLACEMENTS.md) | G(3,0,c,3)=2 for even c>=2; G(3,0,d,2,1)=2 for odd d>=3 |
| [R with four right ones](CRIM4_Q_R_FOUR_RIGHT_ONES.md) | For R=(3,1), G(R meld(c,2,1))=2 for even c>=4, G(R meld(d,2,0,1))=2 and G(R meld(d,1^4))=2 for odd d>=5 |
| [Four-left-one closure](CRIM4_Q_FOUR_LEFT_V4_CLOSURE.md) | For A=(1^4), G(A meld(c,2,1))=2 for even c>=4; G(X_d(4,4))=2 for odd d>=5 |

The previously remaining rows now close as follows:

| Child, odd d>=5 | One legal SG-2 reply |
|---|---|
| (2,1,1,d,1^4) | Merge its first 2 and next 1 to R meld(d,1^4) |
| (1,2,1,d,1^4) | Merge its first 1 and 2 to the same R meld(d,1^4) |
| (1^4,d,1,2,1) | Merge d and the following 1 to A meld(d+1,2,1), with even d+1>=6 |

The last reply uses the short E(0) theorem. No value for the earlier
A-prefixed E_(d-1)(1) candidate or general A-prefixed J family is needed.
The user's M6,7 reply to X_(d+2)(4,2)=2 remains one of the fifteen prior
exclusions and is not counted again as new progress.

All eighteen children therefore avoid 2. The fixed final-deletion child
X_d(4,3) is P and the fixed final-decrement child has SG 1, giving the
complete mex G(X_d(4,4))=2. In particular, the former selected R target
G(3,1,5,1,1,1,1)=2 and the full selected parent G(X_5(4,4))=2 are proved.

For every even c>=4, the left-interface merge in X_c(5,4) reaches
X_(c+1)(4,4)=2. Thus G(X_c(5,4))!=2; in Q notation this includes
G(Q(5,4))!=2. No exact value of that parent follows from this reply.

The next selected parent on this route is X5(4,6). Its value is not
assigned here. Reuse the existing v=2/v=4, zero-child and prefix results
before selecting any additional merge reply. The new R theorem covers
exactly four right ones, and the new A E theorem covers exactly p=0;
neither is a theorem for arbitrary suffix length.

The v=4 lower bound remains odd d>=5; only the earlier v=2 base includes
d=3. The full u=4 strip, general even-even X5, general Q!=2, exact Q=3,
the staircase conclusion and the even-u>=6,v=0 SG-1 witness gap remain
open. The [independent audit](../audit/CRIM4_Q_V4_CLOSURE_REVIEW.md) records
source domains, new affine/DFA checks, boundary cases and exact artifacts.
No SG recursion, parameter sweep, old certificate or CI run is used.


## 18. The complete four-left-one positive-even strip (30 November 2026)

**Completed checkpoint:** this strip remains proved; the selected zero-right-side continuation is recorded in Section 19.

The [general strip proof](CRIM4_Q_FOUR_LEFT_GENERAL_STRIP.md) establishes

$$
\boxed{G(X_d(4,n))=2\qquad(d\ge5\text{ odd},\ n\ge2\text{ even}).}
$$

The new part is every even n>=6. The accepted n=2 and n=4 proofs
are fixed inputs, not repeated proofs or new results of this continuation.
In particular, the former selected parent X5(4,6) is closed.

### 18.1 The new chain and its exact domains

Put R=(3,1), A=(1^4), B_c(q)=(c,1^q,0,2),
M_c(q)=(c,1^q,0,3), E_c(p)=(c,1^p,2,1), and
J_d(p,s)=(d,1^p,2,1^s,0,1). Every displayed run length is nonnegative.

| New proof | Exact result |
|---|---|
| [R short replacement](CRIM4_Q_R_ZERO_THREE_REPLACEMENT.md) | G(3,0,d,0,2)=1 and G(3,0,d,0,3)=2 for odd d>=3 |
| [R general strip](CRIM4_Q_R_GENERAL_STRIP.md) | R B=1 and R M/E=2 for even c>=4; R J=2 for odd d>=5; R meld(d,1^n)=2 for odd d>=5 and even n>=4, combining the fixed n=4 case |
| [A short replacement](CRIM4_Q_A_ZERO_THREE_REPLACEMENT.md) | G(1,1,1,0,d,0,3)=2 for odd d>=5, via a complete ten-child mex |
| [A general strip](CRIM4_Q_FOUR_LEFT_GENERAL_STRIP.md) | A B=1 and A M/E=2 for even c>=6; A J=2 for odd d>=5; X_d(4,n)=2 for odd d>=5 and even n>=6 |

The new R and C^(3) proofs use the short replacement and fixed inputs,
independently of the downstream A chain. R M(0) uses the short L/K
replies. A M(0) instead decrements A's fourth left 1 to the new
C^(3)_(c-1)=2, requiring even c>=6. The different lower bounds are
intentional: no A M_4(q) or A E_4(p>0) theorem is asserted.

For A J at s=0, the zero-removal child is A meld(d,1^p,2,1).
At p=0 decrement d to the fixed E_(d-1)(0), which permits d-1=4.
At p>0 merge d with the first following 1, reaching
A E_(d+1)(p-1)=2 with even d+1>=6. This closes the whole J domain
without crossing the new E theorem's lower bound.

### 18.2 The former v=6 merge obstruction

At X_d(4,6), the two first left merges now reply to the proved
R meld(d,1^6)=2. The three remaining internal right merges have:

| Child, with A retained | One legal SG-2 reply |
|---|---|
| (d,1,2,1,1,1) | Decrement the penultimate tail 1 to J_d(1,1) |
| (d,1,1,2,1,1) | Decrement the penultimate tail 1 to J_d(2,0) |
| (d,1,1,1,2,1) | Merge d and its first following 1 to E_(d+1)(2) |

The endpoint right merges already reply to fixed n=4 values: merge
d with the adjacent 2 at the first endpoint, or delete the final 2
at the last endpoint. The former is precisely the user's direct
central-merge idea applied at the next right-side length.

For arbitrary even n>=6, the proof partitions each right pair-merge
child A meld(d,1^p,2,1^r) into p=0, r=0, r=1, and p>=1/r>=2.
The replies are respectively X_(d+2)(4,n-2), X_d(4,n-2),
E_(d+1)(p-1), and J_d(p,r-2). Every recursive X call decreases n
by two, simultaneously for all odd d>=5. The fixed zero-child and
prefix exclusions handle all other moves, and the fixed final-deletion
P option and final-decrement SG-1 option supply the mex witnesses.

### 18.3 Consequence for Q and next boundary

For every even c>=4 and every positive even n, the left-interface
merge gives

$$
X_c(5,n)\longrightarrow X_{c+1}(4,n),\qquad
\boxed{G(X_c(5,n))\ne2.}
$$

In particular G(Q(5,n))!=2 for every positive even n. This is an
exclusion, not an exact Q value. The earlier n=2 and n=4 cases remain
prior results; only n>=6 is new here.

The next selected Q-route parent is X5(6,0)=(1^6,5). Its SG-1
witness remains unproved, and the new positive-right strip does not
address this v=0 boundary. Start with its complete one-step options
and the existing exact zero-option lemma; do not assume X4(6,0)=1
or transfer a positive-right terminal-zero witness to v=0.

General even-even X5 beyond the proved u=0,2,4 domains, general
Q!=2, exact Q=3 and the staircase conclusion remain open. The new
strip requires odd d>=5: only the older n=2 theorem includes d=3.
Arbitrary OAE positive-value preservation is still not an input.

The [independent audit](../audit/CRIM4_Q_GENERAL_STRIP_REVIEW.md)
records the four frozen proof objects, separate Reviewer and fresh
Verifier checks, exact source domains, arbitrary-run identities,
finite DFA closures, and final artifact bindings. No SG recursion,
game-tree expansion, parameter sweep, old certificate/test or CI
rerun is used. Sections 7--17 retain historical checkpoints.


## 19. The six-left zero-right boundary remains open (30 November 2026)

**Historical checkpoint:** this section preserves the earlier open ledger
and direct-D3/V route. Section 20 supplied the one-witness and closed
D7; Section 21 now closes all six other no-two rows and proves
G(X_d(6,0))=2 for every odd d>=3. All open/next-task statements
within this historical section refer to its earlier checkpoint.

The selected parent is still

$$P=X_5(6,0)=(1,1,1,1,1,1,5).$$

The [complete boundary ledger](CRIM4_Q_SIX_LEFT_BOUNDARY.md) has fourteen
distinct children. Fixed inputs give SG 0 to D1 and final deletion;
D2, M56 and M67 are at least 3; D3 and M45 avoid 2 by fixed SG-2
terminal replies. Thus seven children already avoid 2, and the seven
remaining no-two obligations are

$$D4, D5, D6, D7, M12, M23, M34.$$

The indices refer to the seven coordinates of P. There is still no
proved SG-1 child. The possible one-witness set after these fixed
exclusions is D3,D4,D5,D6,D7,M12,M23,M34,M45. The parent has not been
reduced to its seven no-two conditions alone.

### 19.1 A new short endpoint and the failed terminal strategy

The [short endpoint proof](CRIM4_Q_SIX_LEFT_TERMINAL_OBSTRUCTION.md)
establishes

$$
G(1,2,1,1,0)=G(2,1,1,0,1)=2.
$$

Only the d=1 endpoint is new. Combined with the fixed Four III.5
theorem, it gives G(1,2,1,d,0)=2 for every positive odd d.
The proof lists all nine legal composition operations and their eight
distinct children, exhibits values 0 and 1, and excludes 2 in every row.
The parameter-1 uses of the old rectangle and row inputs are checked
against their exact statements; the old d>=3 endpoint family is not
reproved or assumed at d=1.

With P_a=(1^a,2,1^(4-a)), this supplies actual 0,1,2 options proving
G(P_a)>=3 for a=0,1,2. The final-deletion targets of D4,D5,D6 are
conjugate to P2,P1,P0 respectively; those of M12,M23,M34 are
P0,P1,P2 themselves.
The final-deletion target of D7 is S6, of value 0. Hence none of the
seven still-open rows can obtain its SG-2 reply by final deletion.
This rejects that reply strategy only: a 0 or >=3 option does not
prove its parent child avoids 2. All seven no-two obligations remain.

### 19.2 Two conditional routes to a one-witness

The [central reduction](CRIM4_Q_SIX_LEFT_CENTRAL_OBSTRUCTION.md)
gives a complete fourteen-child table for X4(6,0). Eight children
are P, and a ninth has actual 0,1,2 options. Therefore X4(6,0)=1
if and only if its five remaining children D3,D5,D7,M23,M45 all
avoid 1. In particular the X3(6,0) condition is retained explicitly.
For B_d=(1,1,0,1,1,d), odd d>=1, removing the zero by a merge
reaches the fixed SG-1 row (1^4,d), so B_d!=1. The proposed reply
to B5 cannot close the central D3 condition.

The separate [direct D3 reduction](CRIM4_Q_SIX_LEFT_D3_WITNESS_REDUCTION.md)
treats Y_d=(1,1,0,1,1,1,d) for every odd d>=3. Its thirteen raw
operations yield twelve distinct children. Four are P; one has a
fixed SG-1 reply; final deletion has fixed SG 2. Consequently
G(Y_d)=1 if and only if all six displayed U_i(d) avoid 1. If any
one of those six has value 1, then G(Y_d)>=3. No Y_d value is
asserted, including at d=5.

At d=5, U6(5)=B6=(1,1,0,1,1,6). Its
[ten-child reduction](CRIM4_Q_SIX_LEFT_B6_REDUCTION.md) isolates

$$
G(B6)=1\quad\Longleftrightarrow\quad G(V)\ne1,
\qquad V=(2,0,1,1,6).
$$

Thus this one D3 obligation B6!=1 is equivalent to G(V)=1.
Determining V is the next selected local test. If V=1, the other
five D3 exclusions still remain; if V!=1, then B6=1 and Y5>=3,
so this particular proposed one-witness fails. Neither alternative
settles the central route, the other possible witnesses, or P itself.
No value of V or B6 is assumed.

### 19.3 Scope and verification

The earlier theorem G(X_d(4,n))=2 for odd d>=5 and positive even n
and its Q(5,n)!=2 consequence remain unchanged. The positive-right
SG-1 witness still cannot be transferred to v=0. General even-even
X5, general Q!=2, exact Q=3 and the staircase conclusion remain open.

The [independent audit](../audit/CRIM4_Q_SIX_LEFT_BOUNDARY_REVIEW.md)
records separate Reviewer and fresh-context Verifier checks of all
five frozen notes, complete immediate-child lists, actual single replies,
conjugations, fixed theorem domains and exact finite-state closures.
It binds status/link changes separately. No SG evaluator or recursion,
game-tree expansion, parameter sweep, old certificate/test or CI rerun
is used. These conditional reductions are not proofs of their open
positive-value premises.


## 20. The six-left even row supplies the one-witness (30 November 2026)

**Historical checkpoint:** the even-row theorem and its proof remain in
force. Section 21 subsequently closes the six no-two rows described
as remaining in Section 20.3 and proves the full odd zero-right boundary.
The earlier next-task language below is retained as checkpoint history.

The [even-row proof](CRIM4_Q_SIX_LEFT_EVEN_ROW.md) establishes

$$\boxed{G(X_c(6,0))=G(1^6,c)=1\qquad(c\ge2\text{ even}).}$$

It uses the user's induction by two in c, accepted P/N classification,
and a separately proved [short base](CRIM4_Q_SIX_LEFT_EVEN_BASE.md).
It does not require the older direct-D3 route or a value for an odd
six-left-one row as an induction premise.

### 20.1 All fourteen children and the six actual replies

For every even c>=2 there are fourteen distinct children. Exactly these
eight are P:

$$D2,D4,D6,M12,M34,M56,M67,\mathrm{drop}.$$

The remaining six have the following SG-1 replies. Indices are those
of the seven coordinates of X_c(6,0).

| Non-P child | One legal reply of SG 1 |
|---|---|
| D1=(1^5,c) | Delete c to fixed S5=1 |
| D3=(1,1,0,1,1,1,c) | Merge the first two 1s to (2,0,1,1,1,c)=1 |
| D5=(1,1,1,1,0,1,c) | Merge the first two 1s to (2,1,1,0,1,c)=1 |
| D7=(1^6,c-1), c>=4 | Decrement the last coordinate again to X_(c-2)(6,0)=1 by induction |
| D7=S7, c=2 | Merge the first two 1s to the new K=(2,1,1,1,1,1)=1 |
| M23=(1,2,1,1,1,c) | Merge the first 1 and 2 to (3,1,1,1,c)=1 |
| M45=(1,1,1,2,1,c) | Merge its third and fourth coordinates to (1,1,3,1,c)=1 |

The two D7 rows partition one child type. Its DFA state is 3 at c=2
and 8 for even c>=4; both are nonaccepting. The replies, not those
states, exclude SG 1. A zero option is present, and every child avoids
1, so the complete mex is 1.

### 20.2 The short base and helper dependencies

The new K proof uses four short terminal-zero positions. Their complete
letter-deletion classifications leave only initial-E and terminal-N
exceptions; these are covered by the accepted H=2 endpoint, Interface
bounds, exact P inputs and one earlier short SG-1 reply. K then has
twelve distinct children: six P, five with actual SG-1 replies, and one
fixed final-drop child of value at least 3. This proves K=1 without
assuming an exact value for S7 or any new even-row value.

The generic row helpers are proved before they are used in the table.
Their c=0 bases, where included, are fixed terminal-zero inputs or the
new short base E=(2,0,1,1,0)=1. Positive even parameters use complete
move lists and induction by two, with c=2 explicitly replying to the
proved c=0 helper base. The two D3/D5 reply families then use their
shorter even-row helpers; no unknown direct-D3 value is a premise.

The tempting paired-zero helper (1,1,0,0,1,1,c)=1 cannot be used on
this domain: at c=2 its central-decrement child is conjugate to the
fixed SG-1 position (1,1,1,3,1). The actual first-pair merges in the
table avoid that failed candidate.

### 20.3 Exact Q-route consequence and next task

For every odd d>=3, decrementing d gives the proved even row, and
final deletion gives S6=0. Hence

$$\boxed{G(X_d(6,0))\ge2\qquad(d\ge3\text{ odd}).}$$

This is a lower bound, with no upper bound asserted. At d=5 the
central child D7=X4(6,0) has exact value 1, so the parent's missing
one-witness is supplied and D7 also avoids 2. The remaining no-two
set is exactly

$$\boxed{D4,D5,D6,M12,M23,M34.}$$

Their explicit positions are (1,1,1,0,1,1,5), (1,1,1,1,0,1,5),
(1,1,1,1,1,0,5), (2,1,1,1,1,5), (1,2,1,1,1,5), and
(1,1,2,1,1,5). None of these six exclusions follows merely from the
new one-witness. The next task is to construct an actual SG-2 reply
or another valid no-two certificate for these rows, starting with D4.
The old terminal-deletion failure certificates remain valid.

One necessary new helper also proves G(2,0,1,1,c)=1 for even c>=0.
Thus the former local test V=(2,0,1,1,6) is now 1; the fixed B6
reduction gives B6>=3. This resolves only U6 of the older direct-D3
route, leaving its other five conditions open. That route is no longer
needed for the one-witness because D7 already supplies it.

The u=4 strip and its Q consequence are reused unchanged. General
Q exclusion, exact Q=3 and the staircase conclusion remain open.
The [independent audit](../audit/CRIM4_Q_SIX_LEFT_EVEN_ROW_REVIEW.md)
records separate Reviewer and fresh-context Verifier checks of both
frozen proofs, source domains, finite-state/affine identities, c=2,
all replies, acyclic induction and exact publication bindings.
No SG evaluator/recursion, exploratory game tree, parameter sweep,
old test/certificate or CI rerun is used.


## 21. The six-left odd boundary is closed (30 November 2026)

The [complete odd-boundary assembly](CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_CLOSURE.md)
proves the unbounded statement

$$\boxed{G(X_d(6,0))=G(1,1,1,1,1,1,d)=2
\qquad(d\ge3\text{ odd}).}$$

This includes X5(6,0). The proof checks the full odd parameter domain,
including d=3, rather than extrapolating from the earlier d=5 ledger.
The even-row theorem in Section 20 supplies the exact one-witness
X_(d-1)(6,0)=1; the new work supplies all six outstanding no-two rows.

### 21.1 Four new replies close the six remaining rows

Every target in the following table has a separate complete proof of
SG 2 for all odd d>=3. Reply indices are local to the displayed child.

| Parent child | One legal SG-2 reply | Proof |
|---|---|---|
| D4=(1,1,1,0,1,1,d) | Decrement its first 1 and trim to B_d=(1,1,0,1,1,d) | [Odd B](CRIM4_Q_SIX_LEFT_D4_ODD_B.md) |
| D5=(1,1,1,1,0,1,d) | Merge coordinates 2,3 to W_d=(1,2,1,0,1,d) | [W reply](CRIM4_Q_SIX_LEFT_D5_M23_REPLY.md) |
| D6=(1,1,1,1,1,0,d) | Merge coordinates 1,2 to G_d=(2,1,1,1,0,d) | [G reply](CRIM4_Q_SIX_LEFT_G_RESPONSE.md) |
| M12=(2,1,1,1,1,d) | Decrement coordinate 5 to G_d | [G reply](CRIM4_Q_SIX_LEFT_G_RESPONSE.md) |
| M23=(1,2,1,1,1,d) | Decrement coordinate 4 to W_d | [W reply](CRIM4_Q_SIX_LEFT_D5_M23_REPLY.md) |
| M34=(1,1,2,1,1,d) | Decrement coordinate 5 to Z_d=(1,1,2,1,0,d) | [Z reply](CRIM4_Q_SIX_LEFT_M34_Z_RESPONSE.md) |

Here G_d denotes the displayed composition; G( ) denotes its Grundy
value. These local B/W/G/Z labels are not declarations about other
similarly named families elsewhere in the project.

The parent has fourteen operations and fourteen different children.
The old zero rows are D1 and final deletion, and D7 is exactly 1.
D2,M56,M67 each have actual 0,1,2 options, while D3,M45 retain
their fixed SG-2 terminal replies. Together with the six new rows
above, this covers all fourteen children: 0 and 1 occur and 2 does
not. The assembly explicitly checks the old Four and Interface source
domains at d,d+1,d+2 and the least endpoint d=3.

### 21.2 The user's B candidate and the new short Lambda input

The [B proof](CRIM4_Q_SIX_LEFT_D4_ODD_B.md) first supplies the new
exact short lemma

$$G(\Lambda_c)=2,\qquad \Lambda_c=(2,0,1,c),\qquad c\ge2\text{ even}.$$

Its complete six-child mex is a new proof; the old weaker exclusion
of value 1 is not silently treated as this exact value. The c=2
endpoint is included. For odd d>=3, B_d has eleven operations and
ten different children, with the sole duplicate M23=M34:

| Operation(s) in B_d | Complete child | Value or actual SG-2 reply |
|---|---|---|
| D1 | (1,0,1,1,d) | Drop d to fixed (1,0,1,1)=2 |
| D2 | (1,0,0,1,1,d) | P |
| D4 | (1,1,0,0,1,d) | P |
| D5 | (1,1,0,1,0,d) | P |
| D6 | (1,1,0,1,1,d-1) | Remove the internal zero by a merge to (1^4,d-1)=2 |
| M12 | (2,0,1,1,d) | Merge its final 1+d to Lambda_(d+1)=2 |
| M23 or M34 | (1,1,1,1,d) | 1 by the fixed Four formula |
| M45 | (1,1,0,2,d) | P |
| M56 | (1,1,0,1,d+1) | 1 by the fixed even-parameter row |
| Drop d | (1,1,0,1,1) | Drop its final 1 to fixed (1,1,0,1)=2 |

Thus the complete B mex contains 0 and 1 and omits 2. All four
suggested reply values are justified in their actual domains. At
d=3 the new Lambda call is Lambda4 and the Four even call is at 2.

### 21.3 The middle-merge witness and the repaired K step

The [H-star support](CRIM4_Q_SIX_LEFT_H_STAR_SUPPORT.md),
[odd U](CRIM4_Q_SIX_LEFT_ODD_U_SUPPORT.md),
[revised K/Pi proof](CRIM4_Q_SIX_LEFT_K_SUPPORT_R2.md), and
[actual middle one-witness](CRIM4_Q_SIX_LEFT_MIDDLE_ONE_SUPPORT.md)
close the ten-child Z mex. Its M12 child Y_d=(2,2,1,0,d) has
exact value 1. Its central child Z_(d-1) has a second decrement
to Z_(d-2)=2, so the induction is on odd d in steps of two from
the accepted Z1 in the four-left base closure. No exact even-Z
value is assumed. The [short L row](CRIM4_Q_THREE_TWO_ZERO_ROW.md)
is proved before the helpers that use it.

An intermediate K draft falsely classified (1,3,0,d), odd d>=3,
as P. Its actual DFA state is 12. The published R2 argument instead
merges its initial 1+3 to Pi_d=(4,0,d)=2, a genuine SG-2 reply.
The superseded draft and failed verification evidence are retained
in the [audit](../audit/CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_REVIEW.md);
their failed check is not counted as a pass. The repaired K theorem
is the only K input used by the final Z and parent proofs.

The audit binds the separate Reviewer and fresh-context Verifier
evidence to all frozen inputs, full one-step lists, domain endpoints,
literal replies, acyclic inductions, and publication files. Promotion
requires both roles to accept the final objects. No SG evaluator or
recursion, game-tree search, parameter sweep, old test/certificate or
CI rerun is part of this continuation.

### 21.4 Exact Q consequences and the next no-two task

The actual merges Q(7,0)->X5(6,0) and Q(6,1)->X5(6,0) now give

$$\boxed{G(Q(7,0))\ne2,\qquad G(Q(6,1))\ne2.}$$

They do not establish exact Q=3. The remaining even-even X5 domain,
general Q exclusion, exact Q=3, and the staircase conclusion remain
open. The earlier u=4 positive-even-right strip is reused unchanged;
axes are not interchanged. The older direct-D3 route for X5(6,0)
is no longer a required task.

Continue only Q at X5(6,2). Its zero witness is final deletion to
X5(6,1)=0. Its one witness is decrementing the last 1 to
(1^6,5,1,0)=1, by Old Corollary 3.1 at even u=6 and positive
even right length v=2. These two witnesses are already proved.
The remaining task is a complete no-two proof for its children;
no exact X5(6,2) value follows from the witnesses alone.


## 22. Six-left, two-right: complete ledger and exact residual conditions (30 November 2026)

The [new parent ledger](CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md)
lists all eighteen different children of X_d(6,2), for every odd d>=3.
The selected target remains X5(6,2). Eight children now have direct
fixed-input exclusions of 2; ten remain open. Neither the conditional
reductions below nor the old zero/one witnesses prove X5(6,2)=2.

### 22.1 The eight closed parent rows

| Parent operation | Established exclusion of 2 |
|---|---|
| D1 | X_d(5,2)=0 by odd outer total 7 |
| D2 | Decrement its leading 1 and trim to X_d(4,2)=2 |
| D9 | (1^6,d,1,0)=1 by the specified Old terminal-zero lift |
| M56 | Merge the adjacent 2+d to X_(d+2)(4,2)=2 |
| M67 | Merge the remaining adjacent 1+(d+1) to X_(d+2)(4,2)=2 |
| M78 | Merge the final (d+1)+1 to X_(d+2)(6,0)=2 |
| M89 | Delete the final 2 to X_d(6,0)=2 |
| Final deletion | X_d(6,1)=0 by odd outer total 7 |

Each reply is one actual legal move. The old n=2 four-left theorem
allows every odd parameter >=3, and the completed six-left zero-right
theorem allows every odd parameter >=3. The shifted calls are at d+2>=5.
The complete parent table has nine decrements, eight merges and a final
deletion; an affine collision check covers the whole domain, including d=3.

Precisely these ten parent exclusions remain unproved:

$$D3,D4,D5,D6,D7,D8,M12,M23,M34,M45.$$

### 22.2 Two exact conditional reductions, not completed parent exclusions

The [central reduction, revised R2](CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md)
proves for every even c>=4 that

$$\boxed{G(X_c(6,2))=1\iff G(X_c(5,2))\ne1.}$$

Seventeen of its eighteen children avoid 1 by complete new arguments.
The necessary helper inputs include the unconditional exact values

$$G(P,c,1,1)=1\qquad(c\ge4\text{ even}),$$

for precisely the following eight fixed prefixes:

$$P\in\{(2,0,1,1),(2,1,1,0),(3,1,1,1),(5,1),
(3,1),(1,1,3,1),(2,0,1,1,1),(2,1,1,0,1)\}.$$

Their terminal-zero supports and complete mexes do not use an unproved
interface or parent value. At c=4, this supplies an exact route to the
original parent's D7 exclusion: prove X4(5,2)!=1, then X4(6,2)=1.
It does not assert that the latter exclusion of 2 is equivalent to
X4(5,2)!=1; other ways of excluding 2 could exist.

Independently, the [first-merge reduction](CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md)
proves, for every odd d>=3,

$$\boxed{G(2,1^4,d,1,1)=1\iff G(2,1^4,d,1)\ne1.}$$

Its sixteen-child table has eight P children, seven with actual zero
and one options, and the single final-deletion residual. The seven
lower bounds use separately proved terminal-zero supports. They are
not promoted to exact SG 2.

The candidate G(I_d)=1, I_d=(1^5,d,1), would suffice for both routes
(using I_(c+1) in the central one), but is still unproved. Its complete
fourteen-child table closes six rows and leaves eight exclusions of 1:
D3,D4,D5,D6,D7,M12,M23,M34. It is a possible sufficient route, not
the only permitted continuation.

### 22.3 The open right-zero and preceding-merge candidates

The central note gives the full seventeen-operation/sixteen-child table
for K_d=(1^6,d,0,1), the parent's D8 child. Seven are P, nine are N;
no positive value is inferred for the latter. The proposed central reply
to (1^6,d-1,0,1) would need a new six-left F theorem. Existing four-left
F results do not apply automatically.

The [interface reduction](CRIM4_Q_SIX_LEFT_V2_INTERFACE_REDUCTION.md)
records the historical terminal-deletion candidate
$L^{M45}_d=(1,1,1,2,1,d,1)$ for original M45.
**Current status (1 December 2026):** external issue
[#16](https://github.com/hang4309/open-math-research/issues/16)
reports G(L^{M45}_d)=5 at d=3,5,7,9. These finite values were not
independently recomputed here. The universal target L^{M45}=2 is
retired from current work; do not try to complete its old six
no-two conditions as a route to M45. Its complete conditional
table remains a valid historical object and does not close M45.
This L^{M45} differs from the proved L^{M12} and L^{M34} below.

### 22.4 Verified boundaries of attempted shortcuts

These are concrete failed certificates, not merely absent proofs:

- The old B_d followed by two ones, (1,1,0,1,1,d,1,1), merges at its
  internal zero to X_d(4,2)=2. It is therefore not 2 and cannot supply
  the proposed first-decrement reply for parent D4.
- The S2 lift of the old terminal-two target would require
  (3,2,1,d,2)=2. That tuple is P, so this particular prefix lemma's
  hypotheses fail. No value of its larger lifted candidate is inferred.
- I_1=S7 has an SG-1 option (2,1^5), so it cannot start an induction
  asserting I_d=1. The shifted S2 input (3,1,1,d,1) also has an actual
  SG-1 option (3,1,1,d,0), and thus is not 1.
- The [new short zero-reply obstruction](CRIM4_Q_SIX_LEFT_V2_ZERO_REPLY_OBSTRUCTION.md)
  proves G(2,0,1,1,d,0)=1 by its complete eight-child mex. Consequently
  Delta_d=(1,1,0,1,1,d,0) has value different from 1. It cannot be
  the SG-1 terminal-decrement reply from the I_d D3 child.

The last certificate makes no exact claim about that D3 child or I_d.
Three provisional P guesses for the I_d rows D4,M12,M34 were rejected
before adoption: each has exact final DFA state 5, not an accepting state.
The [review record](../audit/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REVIEW.md)
preserves the frozen originals, independent evidence, and the central
R1-to-R2 precision repair: a paired reply shortens the word by at least
two letters, with possible additional leading-N trimming.

### 22.5 Exact next breakpoint

Continue only Q. A concrete next task is to attack X4(5,2)!=1 directly,
using the accepted central equivalence; another is the first-merge
residual (2,1,1,1,1,5,1)!=1. I5=1 is only one candidate certificate
for these tasks and must not be silently assumed. The ten original
parent exclusions remain independently necessary until justified.

Reuse the eight closed parent rows and all accepted auxiliary proofs.
Do not repeat the zero/one witnesses, reopen the completed zero-right
boundary, interchange axes, or import an arbitrary OAE positive-value
preservation principle. General Q!=2, exact Q=3, and the staircase
conclusion remain open. Use only new named symbolic one-step arguments,
actual replies, exact finite DFA identities and source/domain checks.
No SG evaluator, recursion, game-tree expansion, parameter sweep, old
test/certificate or CI rerun was part of this continuation. PR #5 stays Draft.


## 23. The even five-left interface closes the central child (30 November 2026)

The new [even-interface theorem](CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md)
proves G(X_c(5,1))=1 for every even c>=4. The
[central application](CRIM4_Q_SIX_LEFT_EVEN_CENTRAL_CLOSURE.md)
then establishes

$$\boxed{G(X_c(5,2))\ge3,\qquad G(X_c(6,2))=1
\quad(c\ge4\text{ even}).}$$

This closes the central D7 exclusion of 2 for X_d(6,2) on odd
d>=5, including the selected d=5. Nine of its eighteen parent
exclusions are now closed; nine remain. X5(6,2)=2 is still open.

### 23.1 The terminal-zero support and the rejected odd interface

The [new odd terminal-zero proof](CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md)
establishes

$$G(1^5,d,0)=1\qquad(d\ge3\text{ odd}).$$

Its thirteen operations have twelve distinct children, with only
the final merge and final deletion coinciding. Six are P. Each
of the other six has an actual SG-1 reply; the only induction
step decreases the odd d by two. The independent base (1^6,0)
is conjugate to the accepted K=(2,1^5), of value 1. The new
[short M45 support](CRIM4_Q_FIVE_LEFT_ZERO_M45_SUPPORT.md)
proves G(1,1,3,d,0)=1 using complete short mex arguments. No
even-interface or larger parent value enters this odd proof.

Consequently the older sufficient candidate I_d=(1^5,d,1)=1
is now refuted throughout odd d>=3: decrement its final 1 to
the proved terminal-zero value. Precisely,

$$\boxed{G(I_d)\ne1\qquad(d\ge3\text{ odd}).}$$

This is an exclusion of 1, not an exact value of I_d. Section
22's proposed use of I_d=1 is a historical, unsuccessful route.
The accepted conditional reductions themselves remain valid.

### 23.2 The complete even-interface mex

For E_c=X_c(5,1), all fourteen children are distinct throughout
even c>=4. D3,D5,M23,M45,M56,M67 are P. Each of the other
eight children has a literal SG-1 reply. Three new terminal-zero
rows supply the replies from D2,D4,M34:

$$
(1,0,1,1,1,c,0),\qquad
(1,1,1,0,1,c,0),\qquad
(1,1,2,1,c,0).
$$

All three are proved to have value 1 by complete new option
tables and shorter explicitly named supports. The D6 child
I_(c-1) decrements its final 1 to the new odd terminal-zero
theorem at c-1>=3. The other four non-P children reply to fixed
accepted value-one rows. Thus zero occurs and one is absent,
proving G(E_c)=1. The proof does not induct in c or assume I_d=1.

### 23.3 Three witnesses and the exact R2 application

The following literal moves from X_c(5,2) are enough:

| Move | Target | Value and domain |
|---|---|---|
| D6 | X_(c-1)(5,2) | 0: odd spike c-1>=3 and odd outer total 7 |
| Final deletion | X_c(5,1) | 1: the new even-interface theorem, c>=4 |
| M56 | X_(c+1)(4,2) | 2: the accepted four-left theorem, odd c+1>=5 |

These give G(X_c(5,2))>=3, without asserting equality to 3.
The accepted [central R2](CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md)
states G(X_c(6,2))=1 iff G(X_c(5,2))!=1 for even c>=4.
Its residual condition is now satisfied. Reusing R2 proves the
central value, without repeating its auxiliary proofs or full table.

For odd d>=5, original D7 is exactly X_(d-1)(6,2), hence has
value 1. At d=3 it would use c=2, outside this result. No new
D7 closure at d=3 and no new even-interface value at c=2 is claimed.

### 23.4 Exact remaining parent obligations

For every odd d>=5, the closed original parent rows are

$$D1,D2,D7,D9,M56,M67,M78,M89,\text{ final deletion}.$$

The remaining nine exclusions of 2 are exactly

$$\boxed{D3,D4,D5,D6,D8,M12,M23,M34,M45.}$$

For d=3, reuse only the previous eight closed rows and keep the
previous ten open rows, including D7. The selected target is still
X5(6,2), so its current count is nine closed and nine open.

The first-merge equivalence
G(2,1^4,d,1,1)=1 iff G(2,1^4,d,1)!=1 remains accepted for odd
d>=3, but its residual is still open. The refutation of I_d=1
does not decide that residual or the value of M12.

Continue at one of these nine original obligations. A concrete
next breakpoint is D8=(1^6,5,0,1): reuse its existing complete
sixteen-child ledger and seek a justified exclusion of 2. Do not
automatically import a four-left F theorem into this six-left row.
The other eight obligations remain independent. Preserve the old
M45 ledger and the failed-certificate records as scoped evidence.

The [current review record](../audit/CRIM4_Q_FIVE_LEFT_EVEN_REVIEW.md)
binds the separate Reviewer and fresh-context Verifier to four
frozen drafts. Their new static checks cover symbolic one-step
tables, literal replies, complete-domain collisions, exact DFA
orbits, source domains and the single odd induction. No SG
evaluator/recursion, game-tree expansion, parameter sweep, old
test/certificate or CI rerun was used. General Q!=2, exact Q=3
and the staircase conclusion remain open. PR #5 remains Draft.


## 24. Odd terminal support closes original M12 (30 November 2026)

The new [odd terminal support](CRIM4_Q_SIX_LEFT_M12_ODD_SUPPORT.md)
proves, for every odd d>=3,

$$\boxed{G(2,1^4,d)=1.}$$

Write W_d=(2,1^4,d), T_d=(2,1^4,d,1), and
L^{M12}_d=(2,1^4,d,1,1). The actual final-deletion move
T_d -> W_d gives G(T_d)!=1. The accepted
[first-merge equivalence](CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md)
then yields

$$\boxed{G(L^{M12}_d)=1\qquad(d\ge3\text{ odd}).}$$

L^{M12}_d is exactly original M12 of X_d(6,2), so its exclusion of
2 is now complete. No exact value of T_d is needed or claimed.

### 24.1 Three even supports and the complete odd mex

The new proof uses three narrowly specified even families:

$$
A_c=(2,1,0,1,1,c),\quad M_c=(2,1,2,c),\quad
C_c=(2,1,1,2,c),\qquad G(A_c)=G(M_c)=G(C_c)=1
\quad(c\ge0\text{ even}).
$$

The [separate M/C support](CRIM4_Q_M12_EVEN_TERMINAL_SUPPORT.md)
first proves M_0 by its full six-child all-P table, then M_even,
then C_even. C_0 and A_0 are fixed values from the previously
accepted short-base proof. Each induction reduces c by two.
At c=2, the predecessor's final 1 decrements to the actual
retained-zero c=0 base. A_even is independent of the M/C proof.

W_d has twelve distinct children for every odd d>=3. The six
P rows are D1,D2,D4,D6,M34,M56. The five rows
D3,D5,M12,M23,M45 have actual SG-1 replies: respectively
A_(d-1), the accepted even Gcal_(d-1), accepted R_(d-1),
accepted Ycal_d, and C_(d-1). Its final-deletion child
(2,1,1,1,1) has the old three-witness bound at least 3.
Thus every child avoids 1 and zero occurs, giving mex 1.
This is a direct all-odd-d argument; it assumes no odd W value.

The proof records all operations, duplicate counts, literal reply
indices, exact DFA seeds and EE fixed points, source domains,
and the acyclic dependency order. Rejecting DFA states alone are
never assigned positive nimbers. The refuted I_d=1 candidate
plays no role in this route.

### 24.2 Exact remaining parent obligations

For every odd d>=5, the ten closed original-parent exclusions
are D1,D2,D7,D9,M12,M56,M67,M78,M89 and final deletion.
The eight still open are exactly

$$\boxed{D3,D4,D5,D6,D8,M23,M34,M45.}$$

This includes the selected d=5. Its old zero/one witnesses
remain valid, but X5(6,2)=2 is still unproved until these eight
exclusions are closed. General Q!=2, exact Q=3 and the staircase
conclusion also remain open.

At d=3 the new M12 closure still applies. The earlier D7 theorem
does not: it requires even c=d-1>=4. Hence d=3 has nine closed
and nine open rows, with D7 added to the displayed eight-row list.
No central c=2 extension is claimed.

### 24.3 Review, publication and next breakpoint

The [new review record](../audit/CRIM4_Q_M12_REVIEW.md) binds
the two frozen author manuscripts to separate independent
Reviewer and fresh-context Verifier checks. Their symbolic
programs and actual execution evidence are preserved separately.
These are model-based mathematical checks, not a Lean formalization.
No SG solver, recursion, game-tree expansion, parameter sweep,
old test/certificate or CI rerun is part of this continuation.

The inherited root HANDOFF gap was corrected first in
[bbcba53](https://github.com/hang4309/open-math-research/commit/bbcba53eadbdbf393d2c3e1cd2e00e1507aeb28d).
The root handoff now includes this M12 result as part of the same
publication as these notes. The older checkpoints remain historical.

Continue only Q. A concrete next obligation is original
D8=(1^6,5,0,1); reuse its existing seventeen-operation/sixteen-child
ledger in the central R2 note and seek a valid exclusion of 2.
The four-left F theorem cannot automatically be used with six
left ones. The other seven obligations remain independent.
Keep PR #5 Draft; do not merge, synchronize its base or modify main.


## 25. Terminal-zero replies close original D8 (30 November 2026)

The new [odd D8 proof](CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md)
proves

$$G(K_d)=1,\qquad K_d=(1^6,d,0,1),\qquad d\ge5\text{ odd}.$$

The [separate endpoint proof](CRIM4_Q_SIX_LEFT_D8_D3_ENDPOINT.md)
establishes the additional fixed support

$$G(1^6,2,0,0)=G(3,0,1^6)=1,$$

where the two positions are conjugate. Substitution into the same
complete K ledger proves G(K_3)=1. Thus the assembled result is

$$\boxed{G(1^6,d,0,1)=1\qquad(d\ge3\text{ odd}).}$$

This tuple is original D8 of X_d(6,2)=(1^6,d,1,1), so the
original D8 exclusion of 2 is closed throughout this odd domain.
The c=2 support is proved separately; the older protected-suffix
theorem continues to have its original even c>=4 domain.

### 25.1 Complete D8 mex and the actual replies

K_d has seventeen legal operations and sixteen different children.
The sole collision is M78=M89. Seven children are P:

$$D3,D5,D9,M23,M45,M67,M78=M89.$$

The nine remaining children have actual moves to positions with
SG 1. In this paragraph and table, operation labels belong to K_d,
not to its original parent X_d(6,2).

| K child | Actual reply target | Exact justification |
|---|---|---|
| D1 | (1^5,d,0) | Delete the last 1; accepted odd terminal-zero theorem, odd d>=3 |
| D2 | (1,0,1,1,1,1,d,0,0) | Decrement the last 1; new named double-zero support |
| D4 | (1,1,1,0,1,1,d,0,0) | Decrement the last 1; new named double-zero support |
| D6 | (1,1,1,1,1,0,d,0,0) | Decrement the last 1; new named double-zero support |
| D7 | (1^6,d-1,0,0) | Decrement the last 1; accepted even c=d-1>=4 lift for d>=5, separate fixed endpoint for d=3 |
| M12 | (2,1,1,1,1,d,0,0) | Decrement the last 1; accepted first-merge note, Section 3.1 equation (5), odd d>=3 |
| M34 | (1,1,2,1,1,d,0,0) | Decrement the last 1; new named double-zero support |
| M56 | (1,1,1,1,2,d,0,0) | Decrement the last 1; new named double-zero support |
| Final deletion | (1^5,d,0) | Decrement the first 1 and trim its leading zero; accepted odd terminal-zero theorem |

Each of the five new target families is proved for all odd d>=3
by its own complete one-step classification and an acyclic chain
of explicit shorter supports. The proofs retain internal and final
zeros, solve all parameter collisions, and use the accepted DFA
only for P/N. A seed plus an exact EE fixed point proves the
all-odd parameter identities; it is not parameter sampling.

Every K child therefore avoids value 1, and its seven P children
supply zero. The complete mex is 1. No exact positive value of
the nine N children is needed.

### 25.2 The c=2 endpoint is an independent argument

The endpoint proof conjugates J=(1^6,2,0,0) to T6=(3,0,1^6).
It supplies a complete fixed one-step ledger, proves its newly
needed named supports, and cites only the exact domains of old
short values and the specified two-left lift. It does not replace
c>=4 by c>=2 in the older OAE protected-suffix theorem.

This closes D8 at d=3 only. Original D7 at d=3 is the different
position X2(6,2)=(1^6,2,1,1); its prior proof still requires
even c>=4 and it remains open.

### 25.3 Exact remaining original-parent obligations

For every odd d>=5, including the selected d=5, the eleven closed
exclusions are D1,D2,D7,D8,D9,M12,M56,M67,M78,M89 and final
deletion. The seven still open are exactly

$$\boxed{D3,D4,D5,D6,M23,M34,M45.}$$

At d=3, ten exclusions are closed and eight remain: add D7 to
that seven-row list. Neither the parent equality X_d(6,2)=2,
general Q!=2, exact Q=3 nor the staircase conclusion is proved
by this one additional closure.

### 25.4 Review and continuation

The [D8 review record](../audit/CRIM4_Q_D8_REVIEW.md) binds the
two frozen manuscripts, separate independent Reviewer and
fresh-context Verifier evidence, and publication-only byte/scope
checks. The authors do not grade their own proof. These are
model-based checks of a symbolic argument, not Lean formalization.
No SG solver, recursive evaluation, game-tree expansion, parameter
sweep, old mathematical test/certificate or CI run was used.

The fixed input is b0d32b. Its root HANDOFF and the relevant
public audit corrections were already current; no new inherited
P0/P1 defect was found in the scoped D8 inputs. The actual root
HANDOFF is updated with these proofs, preserving its historical
tail byte for byte. Older checkpoints retain their historical scope.

Continue only Q at the seven remaining exclusions for d=5.
Do not reprove M12, D7 in its accepted range, D8, the completed
zero-right boundary or the four-left strip. No new parent row
was investigated in this D8 continuation. PR #5 stays Draft;
do not merge, synchronize its base or modify main.


## 26. Complete zero-gap replies close original D6 (30 November 2026)

The new [D6 proof](CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md) establishes

$$\boxed{G(H_d)=1,\qquad H_d=(1^5,0,d,1,1),\qquad d\ge3\text{ odd}.}$$

This is original D6 of X_d(6,2)=(1^6,d,1,1), so its exclusion
of 2 is complete on the entire stated domain. The proof uses the
separately established [eight terminal-zero supports](CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md),
the accepted D8 support C_d=(1^5,0,d,0,0), the five-left even
interface, and exact instances of the old OAE suffix theorem.
It assumes no value of the unresolved common D5/D6 child.

### 26.1 The complete D6 mex

H_d has seventeen raw legal operations and sixteen different
children. The sole duplicate is M56=M67: both remove the internal
zero by merging it with its neighbor, producing the P-position
X_d(5,2). Seven children are P:

$$D3,D7,D9,M23,M45,M56=M67,M89.$$

The remaining nine children have the following actual replies to
positions of SG 1. All operation labels in this table are local
to H_d or to its displayed child, not to the original parent.

| H child | Actual reply | SG-1 target and source |
|---|---|---|
| D1 | Delete the last 1 | A4_d=(1^4,0,d,1), proved in the new D6 note |
| D2 | Decrement the final 1 | T1_d=(1,0,1,1,1,0,d,1,0), new terminal support |
| D4 | Decrement the final 1 | T2_d=(1,1,1,0,1,0,d,1,0), new terminal support |
| D5 | Decrement the final 1 | (1^4,0,0,d,1,0), exact old OAE lift with prefix (1^4,0,0) and suffix (d,1,0) |
| D8 | Decrement the final 1 | C_d=(1^5,0,d,0,0), accepted D8 support |
| M12 | Decrement the final 1 | T3_d=(2,1,1,1,0,d,1,0), new terminal support |
| M34 | Decrement the final 1 | T4_d=(1,1,2,1,0,d,1,0), new terminal support |
| M78 | Merge away the internal zero | (1^5,d+1,1), old five-left even interface at c=d+1>=4 |
| Final deletion | Decrement the first 1 and trim its leading zero | A4_d=(1^4,0,d,1), proved in the new D6 note |

Every P child has value zero. Each other child has an actual option
of value one, so it cannot itself have value one. Thus zero occurs
and one is absent from the complete option set, giving mex one.
The nine N children do not need individual exact positive values.

### 26.2 The new A4 support and the d=3 boundary

The proof establishes A4_d=(1^4,0,d,1) independently before using
it for H's D1 and final-deletion rows. Its three difficult children
merge their first two coordinates to the new supports

$$
Wv_d=(2,0,1,0,d,1),\qquad
Wj_d=(2,1,0,0,d,1),\qquad
Wp_d=(3,1,0,d,1).
$$

These have complete mex arguments using exact accepted short
values, B_d=(2,0,1,d,0), and three explicitly proved even supports:

$$
(2,0,1,0,c,0),\quad (2,1,0,0,c,0),\quad (3,1,0,c,0),
\qquad c\ge2\text{ even}.
$$

The three even supports and B_d have complete all-P child tables,
so their SG values are one. The even-support domain includes c=2
by its own exact argument. Therefore their use at c=d-1 remains
valid at d=3. The old five-left even interface is used only at
c=d+1>=4. No old c>=4 theorem is extended to c=2.

The proof order is finite and acyclic. Internal and final zeros
are retained; all affine child collisions are solved throughout
the stated domains. DFA seeds and exact EE fixed points establish
P/N uniformly, without parameter sampling or inference of a
positive nimber from a rejecting state.

### 26.3 Exact remaining original-parent obligations

For every odd d>=5, including the selected d=5, twelve original
exclusions of 2 are closed:

$$D1,D2,D6,D7,D8,D9,M12,M56,M67,M78,M89,\text{final deletion}.$$

The six still open are exactly

$$\boxed{D3,D4,D5,M23,M34,M45.}$$

At d=3, eleven exclusions are closed and seven remain: add
original D7 to that six-row list. The original d=3 D7 is still
(1^6,2,1,1), distinct from every terminal-zero support used here.
The parent equality X_d(6,2)=2, general Q exclusion of 2,
exact Q=3 and the staircase conclusion remain unproved.

### 26.4 Review and continuation

The [D6 review record](../audit/CRIM4_Q_D6_REVIEW.md) binds the
frozen manuscripts to separate Reviewer and fresh-context Verifier
judgments and later publication-only byte/scope checks. Authors
do not grade their own proof. Development detours, actual checker
executions and any corrections are retained with their true scope.
These are independent model checks of symbolic mathematics, not
a Lean formalization.

The fixed accepted input is 6eacee8. The root HANDOFF, latest PR
state and relevant public audit issues were read first; the scoped
inherited sources revealed no new P0/P1 defect. The actual root
HANDOFF is updated with these proofs, preserving its historical
tail byte for byte. No SG evaluator/recursion, game-tree expansion,
parameter sweep, old mathematical test/certificate or CI was run.

Continue only Q at the six remaining original-parent exclusions
for d=5. Reuse the completed D6, D8, M12, D7 in its stated range,
zero-right boundary and four-left strip. Keep PR #5 Draft; do not
merge, synchronize its base or modify main.


## 27. A proved short interface closes original M34 (30 November 2026)

The new [complete M34 proof](CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md)
establishes, for every odd d>=3,

$$\boxed{G(A_d)=1,\quad A_d=(1,2,1,1,d,1),}$$

and then

$$\boxed{G(L^{M34}_d)=1,\quad L^{M34}_d=(1,1,2,1,1,d,1,1).}$$

L^{M34}_d is original M34 of X_d(6,2)=(1^6,d,1,1). Thus original M34
excludes value 2 on the whole odd d>=3 domain. This L^{M34}_d has two
right ones and is distinct from the old zero-right-boundary M34.
The [separate terminal supports](CRIM4_Q_M34_TERMINAL_SUPPORTS.md)
are proved independently before the long mex uses them.

### 27.1 Prove the short interface before using either endpoint reply

A_d has twelve legal operations and twelve different children.
Four are P: D2,D3,D5,M45. The other eight have literal SG-1
replies. The three new short routes are:

| A child | Actual reply | Separately proved support |
|---|---|---|
| M23: (1,3,1,d,1) | D4 | J_(d-1)=(1,3,1,d-1,1)=1 |
| M34: (1,2,2,d,1) | M12 | P_d=(3,2,d,1)=1 |
| M56: (1,2,1,1,d+1) | M12 | Eshort_(d+1)=(3,1,1,d+1)=1 |

The J theorem covers every even c>=0 by its actual c=0 base and
two-step induction, using the new all-P support (4,1,c,0) for
even c>=2. P_d is proved for every positive odd d by an actual
P_1 base and two-step induction; its new direct supports are
(2,2,d)=1 for positive odd d and the fixed (5,0,1)=1.
Eshort_c is proved directly for every even c>=2.
All remaining A replies use exact accepted tuples and domains.
Its complete option set contains zero and omits one, hence mex one.

Only after this proof are the two endpoint gaps in L closed:

$$
(1,2,1,1,d,1,1)\xrightarrow{\mathrm{drop}}A_d,\qquad
(1,1,2,1,1,d,1)\xrightarrow{D1,\ \mathrm{leading\ trim}}A_d.
$$

No value of the rejected old I_d=(1^5,d,1) candidate is used.

### 27.2 Complete long mex and the ten actual replies

L^{M34}_d has sixteen legal operations and sixteen different successors,
without an exceptional collision at d=3. Its six P rows are

$$D3,D4,D6,D8,M56,M78.$$

The ten remaining rows have the following one-move SG-1 replies.
Every operation index is local to the displayed child of L.

| L child | Actual reply | Exact SG-1 target |
|---|---|---|
| D1 | drop | A_d=(1,2,1,1,d,1), proved first |
| D2 | D8 | V_d=(1,0,2,1,1,d,1,0), new terminal support |
| D5 | D8 | (1,1,2,1,0,d,1,0), accepted D6 T4 |
| D7 | D8 | (1,1,2,1,1,d,0,0), accepted D8 support |
| M12 | D7 | (2,2,1,1,d,1,0), accepted specified FirstMerge prefix |
| M23 | D6, decrement the penultimate 1 | U_d=(1,3,1,1,d,0,1), new terminal support |
| M34 | D7 | (1,1,3,1,d,1,0), exact old OAE lift |
| M45 | D7 | Z_d=(1,1,2,2,d,1,0), new terminal support |
| M67 | D3, decrement the 2 | (1^5,d+1,1), accepted five-left even interface at c=d+1>=4 |
| drop | D1 with leading-zero trimming | A_d, proved first |

The OAE prefix in the M34 row is exactly (1,1,3,1); its word
is ENEN|EE|ENEN and its odd-indexed row and column lengths are
even. The suffix is exactly the permitted Y_d(1)=(d,1,0).
This is an application of the restricted old lifting theorem,
not preservation of arbitrary positive SG values.

For the Z support, T_d=(1,2,2,d,1,0) is first excluded from
value one by D1 with leading trimming to the old specific target
(2,2,d,1,0)=1. It is not moved in reverse to the longer Z.
The new all-P support (4,2,d,1,0)=1 then completes Z's proof.
U and V also have their own complete mex arguments.

Six rows supply zero; every other row has an SG-1 option and
therefore cannot itself have value one. The entire successor set
thus has mex one. The ten non-P children need no individual
exact positive values.

### 27.3 Endpoint and dependency discipline

Every theorem used at d=3 has its actual endpoint proof. The
J_(d-1)=J_2 call descends to the explicitly established J_0;
P_3 descends to the explicitly established P_1. The new H and
Eshort even supports prove their own c=2 cases. The old five-left
even interface is called only at d+1>=4, and no older c>=4
contract is extended to c=2.

The proof order is accepted sources, independent short and terminal
supports, the complete A mex, and only then the complete L mex.
The two inductions have strictly decreasing nonnegative indices.
All leading-zero trimming, retained internal/final zeros and
parameter-dependent child collisions are accounted for exactly.
DFA seeds and EE fixed-point identities certify P/N over the
entire stated domains; they do not supply positive SG values.

### 27.4 Exact remaining original-parent obligations

For every odd d>=5, including d=5, thirteen original exclusions
of value 2 are now closed:

$$D1,D2,D6,D7,D8,D9,M12,M34,M56,M67,M78,M89,\text{final deletion}.$$

The five still open are exactly

$$\boxed{D3,D4,D5,M23,M45.}$$

At d=3, twelve exclusions are closed and six remain: add original
D7=(1^6,2,1,1) to those five. The parent equality X_d(6,2)=2,
general Q exclusion of 2, exact Q=3 and the staircase conclusion
remain unproved. This continuation closes only original M34;
none of the other open original-parent rows is promoted.

### 27.5 Review and continuation

The [M34 audit](../audit/CRIM4_Q_M34_REVIEW.md) binds both frozen
mathematical manuscripts to separate Reviewer and fresh-context
Verifier judgments. Their new checkers were independently written;
author scripts, output and claims were not used to judge the proofs.
Actual failed development attempts and corrected state labels remain
visible in the role archives. Publication binding checks only bytes,
links, provenance and scope after the mathematical decisions are sealed.
This is model-reviewed symbolic mathematics, not a CRIM Lean formalization.

The fixed accepted input is 9b1535a. Actual root HANDOFF, latest PR
HEAD and relevant public audit issues were checked first. Existing
scoped fixes for issues #9, #12 and #15 remain; no new P0/P1
inherited defect was found. The root handoff is updated in this
same publication and its historical tail is preserved byte for byte.
No SG evaluator/recursion, game-tree expansion, parameter sweep,
old mathematical program/test/certificate or CI was executed.

Continue only Q from the five remaining original-parent obligations
at d=5. Reuse the accepted M34 short and terminal supports, D6,
D8, M12, D7 in its domain, zero-right boundary and four-left strip.
Keep PR #5 Draft; do not merge, synchronize its base or modify main.


## 28. Original D4: complete reductions and two short-gap conditions (30 November 2026)

**Current status (1 December 2026):** the condition H=1 is retained
as an exact diagnostic equivalence, not a current universal target.
External [#17](https://github.com/hang4309/open-math-research/issues/17)
reports H=3 for odd d=3..13 and R=1 for odd d=3..15; these SG values
were not independently recomputed here. Both H=1 and R=2 are retired
from current navigation. Section 30 proves the previously open O
terminal target equals one; A>=3 was already proved in Section 29.
Historical unresolved wording below describes the earlier checkpoint.

The [main D4 note](CRIM4_Q_ORIGINAL_D4_REDUCTION.md),
[terminal supports](CRIM4_Q_D4_TERMINAL_SUPPORTS.md),
[even short support](CRIM4_Q_D4_GAP_S_SUPPORT.md), and
[odd-gap supplement](CRIM4_Q_D4_ODD_GAP_REPLIES.md) are independently
reviewed relative to fixed accepted input b7084d4. They prove the exact
support values and conditional reductions below. **Original D4 is still
open; this continuation removes no original-parent obligation.**

### 28.1 The original H table leaves three no-one conditions

For every odd d>=3 set

$$H_d=(1,1,1,0,1,1,d,1,1),\qquad R_d=(1,1,1,0,1,1,d,1).$$

H is precisely original D4 of X_d(6,2). Its seventeen raw operations
give sixteen distinct successors, with only M34=M45 duplicated.
The six P rows are D7,D9,M23,M34=M45,M67,M89. Seven of the ten
N rows now have actual value-one replies:

| H row | Actual reply | Exact SG-1 target/source |
|---|---|---|
| D2 | D9 | New (1,0,1,0,1,1,d,1,0) |
| D3 | D9 | (1,1,0,0,1,1,d,1,0), exact Old OAE lift |
| D6 | D9 | Accepted D6 T2=(1,1,1,0,1,0,d,1,0) |
| D8 | D9 | Accepted D8 B=(1,1,1,0,1,1,d,0,0), including d=3 |
| M12 | D8 | Accepted specific prefix (2,1,0,1,1,d,1,0) |
| M56 | D8 | New (1,1,1,0,2,d,1,0) |
| M78 | M34 | Accepted (1^5,d+1,1), even parameter >=4 |

The OAE prefix in H D3 is exactly (1,1,0,0,1,1), with word
ENEN|NN|ENEN; the suffix is precisely (d,1,0). No arbitrary
positive-value prefix lift is used. The three remaining children are

$$S^{end}_d=(1,1,0,1,1,d,1,1),\quad
O_d=(1,1,1,0,0,1,d,1,1),\quad R_d.$$

Consequently the complete mex gives

$$G(H_d)=1\iff G(S^{end}_d),G(O_d),G(R_d)\ne1.$$

This abbreviates three separate inequalities and does not prove them.
S_end drops to A=(1,1,0,1,1,d,1); R decrements its first coordinate
and trims to the same A. The value of A remains conditional. The
terminal-decrement target (1,1,1,0,0,1,d,1,0) from O remains unproved.

### 28.2 The endpoint A and the nested gap B

A has thirteen operations and twelve distinct children, four P and
eight N. The new Y_d=(2,0,2,d,1)=1 supplies its M45 child's M12
reply. Six N rows are now excluded from one. Thus

$$G(A_d)=1\iff G(B^{gap}_d)\ne1\quad\text{and}\quad G(C^{gap}_d)\ne1,$$

where Bgap=(1,0,0,1,1,d,1) and Cgap=(1,1,0,0,1,d,1).
Neither has an exact value assigned by this continuation.

Bgap's complete table has twelve raw operations, ten distinct
successors, two P and eight N. The companion even-S note first
isolates five unresolved rows; the main note's two exact old-value
replies reduce them to three. The later odd supplement proves

$$J_d=(1,0,2,d),\qquad W_d=(1,0,0,2,d,0),\qquad
G(J_d)=G(W_d)=1$$

for all odd d>=3. Its actual edge

$$(1,0,0,1,1,d,0)\xrightarrow{M45}W_d$$

removes the third remaining no-one condition. The **current** exact
residual is therefore

$$\boxed{G(B^{gap}_d)=1\iff
G(U_1(d))\ne1\quad\text{and}\quad G(U_2(d))\ne1,}$$

$$U_1(d)=(1,0,0,1,0,d,1),\qquad U_2(d)=(1,0,0,1,1,d-1,1).$$

Equivalently, the needed Bgap!=1 holds exactly when at least one of
U1,U2 has value one. Proving both avoid one would instead prove
Bgap=1 and refute A=1. The earlier five- and three-condition frozen
statements remain valid intermediate equivalences; the supplement
is the latest sharpening, not an in-place rewrite of those objects.

### 28.3 Ten exact narrow supports and rejected reply candidates

| New family of value one | Proved domain |
|---|---|
| (2,0,2,c,0) | Even c>=2 |
| (2,0,2,d,1) | Odd d>=3 |
| (2,0,0,c,1) | Even c>=4 only |
| (1,0,2,d,1,0), (3,0,2,d,1,0) | Odd d>=3 |
| (1,0,1,0,1,1,d,1,0), (1,1,1,0,2,d,1,0) | Odd d>=3 |
| (1,0,0,2,c) | Even c>=0, anchored at actual S0 |
| (1,0,2,d), (1,0,0,2,d,0) | Odd d>=3 |

Each has its complete legal table and mex proof. Only even S uses
induction, on c/2 from the retained final-zero S0. The new even E
table proves its own c=2 endpoint. The old five-left even interface
and the new L=(2,0,0,c,1) are used only at c=d+1>=4. At d=3
the odd supplement uses S2, not an unsupported c>=4 theorem at 2.

Two natural proposed value-one replies are rigorously invalid:

$$X_d=(2,0,0,1,d,1)\xrightarrow{M45}(2,0,0,d+1,1)=1,$$

$$Z_d=(1,0,0,2,d,1)\xrightarrow{M56}(1,0,0,2,d+1)=1.$$

Thus X and Z both differ from one. Cgap's other proposed zero-merge
reply (1,1,0,1,d,1) is already proved to have value two, which
also cannot supply a value-one reply. These exclusions do not
decide Cgap, Bgap, A or H.

### 28.4 The separate R=2 route retains its one-witness condition

**Historical conditional route, retired from current work after external #17; see Section 30.**

H's drop to R would exclude H from two if R=2 were established.
R has fifteen operations and fourteen distinct children: eight P
and six N. Its A child and its final-deletion child each have a
literal reply to the old (1,1,0,1,1,d)=2, so those two avoid two.
The four other rows D7,M23,M34=M45,M67 still require no-two
proofs, together with a value-one option. The old I=(1^5,d,1)
is excluded from one; the possible witness set must still retain
A and the drop child, since a value-two reply does not exclude one.
The main note gives the exact necessary and sufficient mex condition.
It is a separate sufficient route toward original D4's no-two
statement, not an already completed parent exclusion.

### 28.5 Original-parent accounting and evidence discipline

The original-parent count is unchanged: odd d>=5 has thirteen
closed exclusions and exactly five open,

$$\boxed{D3,D4,D5,M23,M45.}$$

At d=3, original D7 additionally remains open, giving twelve closed
and six open. The parent value two, general Q exclusion, exact Q=3
and the staircase conclusion remain unproved.

The [D4 review record](../audit/CRIM4_Q_D4_REDUCTION_REVIEW.md) binds
the four frozen mathematical objects, independent Reviewer and
fresh-context Verifier decisions, author execution history and the
separate publication-only checks. The gap author's failed even-B
c=2 EE assertion and all tool/parser failures remain archived.
The initial tentative B=1 guess, the corrected R witness-set mistake,
rejected X/Z and unused M45 exploration are not promoted as results.
No SG evaluator/recursion, game-tree expansion, parameter sweep,
old mathematical program/test/certificate or CI run was used.

This is the historical Section 28 stopping point; current Q work is
directed by Section 30. The historical root-HANDOFF tail is unchanged.
PR #5 remains Draft, with no merge, main edit or base synchronization.


## 29. Both short gaps equal one; the A=1 shortcut is refuted (30 November 2026)

The interrupted Section 28 package was first published and remotely
read back at [e4f01b6](https://github.com/hang4309/open-math-research/commit/e4f01b60ba7d5db1d141c203be992667b8ca277f).
Its conditional equivalences remain valid. This continuation determines
their short-gap values; it does not close original D4.

For every odd d>=3, define

$$A_d=(1,1,0,1,1,d,1),\quad B^{gap}_d=(1,0,0,1,1,d,1),\quad
C^{gap}_d=(1,1,0,0,1,d,1).$$

The three independently reviewed new manuscripts prove

$$\boxed{G(B^{gap}_d)=G(C^{gap}_d)=1,\qquad G(A_d)\ge3.}$$

No exact value of A, original H/D4, R, the original parent, or general Q
is inferred. The earlier proposed A=1 route is false throughout the
stated odd domain, rather than merely awaiting a missing proof.

### 29.1 Both residual Bgap children avoid one

The [U1 obstruction](CRIM4_Q_D4_U1_OBSTRUCTION.md) proves four fixed
short parity families, with actual c=1 conjugate bases. In particular,

$$G(1,0,0,0,0,c,1)=1\quad(c\ge1\text{ odd}).$$

Thus the literal D4 move from U1=(1,0,0,1,0,d,1) reaches value one,
so U1 itself avoids one. The [U2 supplement](CRIM4_Q_D4_U2_OBSTRUCTION.md)
proves E(c)=(1,0,0,0,1,c) has value 2 at odd c and 0 at even c,
including its actual E0 base, and then proves

$$G(V_c)=1,\quad V_c=(1,0,0,0,1,c,1),\quad c\ge2\text{ even}.$$

The literal D4 move from U2=(1,0,0,1,1,d-1,1) reaches V_(d-1).
Hence both residual children avoid one. Substitution into the accepted
Section 28 equivalence gives Bgap=1. The logical direction matters:
these two exclusions do not prove Bgap!=1; they prove its opposite.
At d=3 the reply is the explicitly covered V2. The failed exploratory
EE extrapolation for a different U2 row is not used.

### 29.2 The second gap independently has value one

The [Cgap manuscript](CRIM4_Q_D4_CGAP_OBSTRUCTION.md) proves the complete
ten-child mex for Cgap, using its actual base

$$C^{gap}_1\cong(1,1,1,3,1)=1.$$

The right-hand side is the accepted three-left interface at parameter
3. The only same-family induction step replies from the central
even-parameter child to Cgap_(d-2), so d=3 reaches that actual base.
The other rows are discharged by exact old values and newly proved
J,L,K,N supports. In particular N_d=(1,1,0,0,0,d,0)=1 gives

$$(1,1,0,0,1,d,0)\xrightarrow{D5}N_d,$$

excluding the proposed terminal-zero reply from one. This is an
obstruction to that reply, not an exact assignment to its source.
Cgap's proof uses only the U1 manuscript's short R4/F3 formulas,
not U2 or the Bgap conclusion. The old even-L theorem is used only
at even c=d+1>=4.

### 29.3 Actual zero, one and two witnesses refute A=1

| Operation in A | Exact child | Proved value |
|---|---|---:|
| M23 | (1,1,1,1,d,1) | 0 |
| D2 | Bgap_d | 1 |
| D4 | Cgap_d | 1 |
| drop | (1,1,0,1,1,d) | 2 |

The zero row follows from its exact prefix/EEE/EE/tail identity, and
the value-two row is the accepted odd-B theorem. Therefore 0,1,2
occur in A's option set and G(A)>=3. This is not a proof of G(A)=3.
Either of the two new value-one rows suffices for the lower bound.

S_end=(1,1,0,1,1,d,1,1) drops to A, and
R=(1,1,1,0,1,1,d,1) decrements its first coordinate and trims to A.
Those moves cannot supply the proposed SG-1 reply. An option whose
value is only known to be at least three does not by itself exclude
one or two from its parent. The complete H=1 conditional equivalence
in Section 28 still holds; none of its three remaining no-one rows
is discharged merely by this obstruction.

### 29.4 The alternative R=2 route has a smaller witness set

**Current status (1 December 2026):** the equation below remains
correct, but R=2 is retired as a universal goal. External #17 reports
R=1 for odd d=3..15; its finite SG numbers were not independently
recomputed here. Section 30 records the later exact conditional
sharpening and the direct H!=2 target.

Retain the notation of the complete R table in the
[original reduction](CRIM4_Q_ORIGINAL_D4_REDUCTION.md):

$$\begin{aligned}
C^R_d&=(1,1,1,0,1,1,d-1,1),&M^R_d&=(1,2,0,1,1,d,1),\\
I_d&=(1^5,d,1),&E^R_d&=(1,1,1,0,1,d+1,1),\\
T_d&=(1,1,1,0,1,1,d).
\end{aligned}$$

The four no-two requirements are unchanged. The new A>=3 theorem
now legitimately removes A from the possible one-witness set. Thus
the prior complete equivalence sharpens to

$$\begin{split}
G(R_d)=2\iff{}&G(C^R_d),G(M^R_d),G(I_d),G(E^R_d)\ne2,\\
&1\in\{G(C^R_d),G(M^R_d),G(E^R_d),G(T_d)\}.
\end{split}$$

The first line abbreviates four separate inequalities. The second
line remains a separate unresolved condition. T is retained: its
old value-two reply does not exclude its own value one. I was
already excluded from one by its old actual terminal-zero reply.
No R equality is claimed. The formal implication via H's final
deletion remains true, but R=2 is no longer an active proof route.

### 29.5 Scope and next work

For odd d>=5, the original parent retains thirteen closed no-two
rows and exactly five open: D3,D4,D5,M23,M45. At d=3 original D7
is additionally open, giving twelve closed and six open. None was
removed in this continuation. The parent equality, general Q
exclusion, exact Q=3 and staircase formula remain unproved.

The current continuation is Section 30's direct H!=2 target.
H=1 and R=2 are retired after the external finite report #17;
their conditional equivalences remain diagnostic only. Do not retry
A=1, Bgap!=1 or Cgap!=1 on this odd domain: each is rigorously refuted.
Section 30 now proves the O terminal target
(1,1,1,0,0,1,d,1,0)=1 for every odd d>=3.

The [new review record](../audit/CRIM4_Q_D4_SHORT_INTERFACE_REVIEW.md)
binds the three frozen manuscripts, separate Reviewer and fresh
Verifier decisions, actual execution failures and the publication
scope. Symbolic named one-step tables, exact affine collisions,
literal conjugations and replies, exact finite-state identities and
explicit decreasing mex inductions were used. No SG evaluation,
recursive game expansion, parameter sweep, old checker/test/certificate
or CI was run. This is not CRIM Lean formalization.

The root HANDOFF and current plan are synchronized in this publication.
PR #5 remains Draft; main and the base remain unchanged.


## 30. O has a proved one-valued reply; the reported false routes are retired (1 December 2026)

The starting remote research head was
[629f240](https://github.com/hang4309/open-math-research/commit/629f24039300527772a9952a8ee9517f85623701).
Its preceding D4 and short-gap packages were already published and were
not submitted again. This continuation adds five separately reviewed
mathematical objects and corrects the current route navigation after
public audit issues [#16](https://github.com/hang4309/open-math-research/issues/16)
and [#17](https://github.com/hang4309/open-math-research/issues/17).

**Current direct target:** prove G(H_d)!=2 for the original D4 child
H_d=(1,1,1,0,1,1,d,1,1), for odd d>=3. The universal proposals H=1,
R=2 and the M45 reply L^{M45}=2 are retired from the work plan on the
basis of the explicitly external finite counterexample reports below.
Their accepted conditional identities are retained as diagnostic facts.
No external positive value is promoted to an independently proved
infinite theorem. Original D4 remains open.

### 30.1 A new unconditional O-terminal theorem

For every odd d>=3 put

$$O_d=(1,1,1,0,0,1,d,1,1),\qquad
T^O_d=(1,1,1,0,0,1,d,1,0).$$

The new [O-terminal proof](CRIM4_Q_D4_O_TERMINAL_REPLY.md) proves

$$\boxed{G(T^O_d)=1,\qquad G(O_d)\ne1.}$$

The actual single move is O_d --D9--> T^O_d. The five narrow supporting
families all have value one:

$$\begin{aligned}
Z_0&=(2,0,0,0,1,d,0),&Z_1&=(3,0,0,1,d,0),\\
F_0&=(2,0,0,0,1,d,1,0),&F_1&=(3,0,0,1,d,1,0),\\
E&=(2,1,0,0,d+1,1,0).
\end{aligned}$$

The six complete support/T^O tables have 68 raw operations and 48
distinct rows. Z_0 and Z_1 have only P children. The sole non-P rows
of F_0 and F_1 reply to Z_0 and Z_1, respectively; E's sole non-P row
reaches the accepted Wj=(2,1,0,0,d,1)=1. T^O's four non-P rows have
actual replies to accepted Cgap=1, F_0, F_1 and E. All other children
are zero by complete seed/EE/tail identities. The exact proof uses
neither a positive value inferred from DFA rejection nor an unproved
small-parameter base; d=3 lies in every stated source domain.

This proves O!=1, not O=2. It supplies the value-one option that any
future complete mex proof of O=2 would need. If O=2 were proved
independently, H's actual D5 child O would directly give H!=2.
No such O equality or H exclusion is asserted here.

### 30.2 R and S are now sharper conditional descriptions

The [R note](CRIM4_Q_D4_R_ONE_WITNESS_REDUCTION.md) proves
E^R_d!=1 for odd d>=3 by its actual D7 reply to the accepted FiveEven
B family at c=d+1>=4. It proves C^R_d!=1 only for odd d>=5, by M34
to the accepted five-left even interface at c=d-1>=4.
At d=3 that target has c=2, outside the theorem; C^R_3 is retained.
Every inequality here refers to the displayed family's Grundy value.

With the exact tuples from Section 29.4, define the logical predicates

$$W_d:\ G(M^R_d)=1\ \lor\ G(T^R_d)=1\qquad(d\ge5\text{ odd}),$$
$$W_3:\ G(C^R_3)=1\ \lor\ G(M^R_3)=1\ \lor\ G(T^R_3)=1.$$

The complete accepted R table has an actual zero option, so

$$G(R_d)\ne1\iff W_d.$$

The separate R=2 identity still additionally requires all four
inequalities G(C^R_d),G(M^R_d),G(I_d),G(E^R_d)!=2. None is removed
by the new no-one facts. These statements do not show W_d true and
do not recommend R=2 as a universal target after issue #17.

The [S endpoint note](CRIM4_Q_D4_SEND_CONDITIONAL_REDUCTION.md) uses
S_d=S^{end}_d=(1,1,0,1,1,d,1,1) and

$$\begin{aligned}
P^S_d&=(1,0,1,1,d,1,1),&C^S_d&=(1,1,0,1,1,d-1,1,1),\\
E^S_d&=(1,1,0,1,d+1,1,1),&Z^S_d&=(1,1,0,1,1,d,2),\\
Q^S_d&=(1,0,0,1,d,1,1),&J^S_d&=(1,0,1,1,d,0,1).
\end{aligned}$$

The superscript S keeps its local P/Q/J distinct from the general Q
module and earlier P/Q families. Its complete two tables prove

$$G(S_d)=1\iff
G(P^S_d),G(C^S_d),G(E^S_d),G(Z^S_d)\ne1,$$
$$G(P^S_d)=1\iff G(Q^S_d)\ne1\ \land\ G(J^S_d)\ne1.$$

No remaining condition is discharged. In particular J^S!=2 does not
imply J^S!=1, and A>=3 only removes S's drop child as a one-valued
option. Seven actual replies, three exact OAE prefixes and the source
Theta at c=d+1>=4 justify the exclusions; none calls c>=4 at c=2.

Combining the independent O theorem with the old complete H table
and these conditional formulas gives only

$$G(H_d)=1\iff G(S_d)\ne1\ \land\ W_d,$$

with W_3 as defined above at d=3. Substituting the S formulas is valid
but does not establish either conjunct. This is a retained diagnostic
identity, not the current proof objective and not an equivalence for H!=2.

### 30.3 Audit reports and the three different L symbols

The following numbers are **reported by the external Claude audit**
at checkpoint 629f240. This continuation read the issues but did not
run SG recursion to reproduce their values. They are not premises of
the accepted O/R/S mathematics.

| External report | Exact tuple and finite odd parameters | Reported value | Navigation action |
|---|---|---:|---|
| #16 | L^{M45}_d=(1,1,1,2,1,d,1), d=3,5,7,9 | 5 | Retire the universal terminal-reply target L^{M45}=2 |
| #17 | R_d=(1,1,1,0,1,1,d,1), odd d=3 through 15 | 1 | Retire the universal target R=2 |
| #17 | H_d=(1,1,1,0,1,1,d,1,1), odd d=3 through 13 | 3 | Retire the universal target H=1; retain direct H!=2 |

If the reported finite values hold, even one listed parameter refutes
the corresponding universal target. The issues do not refute the
conditional equivalences: false left and right sides are consistent.
They do not establish any all-d positive formula, and #17 explicitly
did not audit the original-parent accounting.

The source-text naming ambiguity was independently confirmed and is
corrected in Sections 22.3, 24 and 27 and the companion status headers:

| Qualified symbol | Exact tuple | Current accepted mathematical status |
|---|---|---|
| L^{M45}_d | (1,1,1,2,1,d,1) | No exact value proved here; external finite report refutes the proposed universal value two |
| L^{M12}_d | (2,1^4,d,1,1) | Exactly one, every odd d>=3, accepted Section 24 |
| L^{M34}_d | (1,1,2,1,1,d,1,1) | Exactly one, every odd d>=3, accepted Section 27 |

Frozen companion mathematical bodies keep their explicitly local
notation; their new headers provide this cross-reference. Likewise
original D4's H is distinct from the already proved D6 family
(1^5,0,d,1,1)=1. That D6 theorem is not retracted.

### 30.4 Two bounded value-two investigations give explicit stopping points

The [O value-two reduction](CRIM4_Q_D4_O_TWO_REDUCTION.md) uses
the complete O table for the proposed direct H reply. Its sixteen
operations give fourteen different children, with only
M34=M45=M56 coinciding. D1 and drop are zero; D9 is the accepted
T^O=1. Thus G(O_d)>=2 for every odd d>=3.

The common zero-merge child is

$$J^O_d=(1,1,1,0,1,d,1,1)
\xrightarrow{M34}(1^4,d,1,1)=X_d(4,2)=2,$$

so that child avoids two. It is distinct from the five-left I_d
below. The ten remaining pointwise no-two atoms are the central
D7 child and the nine rows

$$D2,D3,D6,D8,M12,M23,M67,M78,M89,$$

with their exact tuples in the O note. No listed noncentral atom
has been discharged. The actual fixed base is

$$O_1=(1,1,1,0,0,1,1,1,1)\cong X_3(4,2),\qquad G(O_1)=2.$$

The central child C^O_d=(1,1,1,0,0,1,d-1,1,1) can decrement its
seventh coordinate to O_(d-2). This unconditionally excludes two
from C^O_3, but only conditionally does so for larger d. Consequently
O_3=2 is equivalent to the nine noncentral exclusions at d=3;
and the universal O_d=2 statement is equivalent to those nine
exclusions for **all** odd d>=3, using strictly decreasing induction
from the displayed O1 base. The latter global equivalence does not
remove the central condition at an arbitrary d without its smaller
O premise. Neither side of the universal equivalence is established.

A shorter right-side proposal K_d=(1,1,1,0,0,1,d) has a different
base: K1 is conjugate to (1,1,3,1,1), whose M45 child is the accepted
(1,1,3,2)=2. Hence K1!=2. This blocks that proposed value-two
starting point; it neither refutes K_d=2 on odd d>=3 nor proves
any needed K value.

The separate [five-left I reduction](CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md)
uses I_d=(1^5,d,1). Its fourteen distinct children include an actual
zero at D1 and the accepted value one (1^5,d,0) at D7, so I_d>=2.
For odd d>=5 its exact remaining criterion is

$$\begin{aligned}
G(I_d)=2\iff{}&G(U^I_d),G(V^I_d),G(W^I_d)\ne2,\\
U^I_d&=(1,0,1,1,1,d,1),\\
V^I_d&=(2,1,1,1,d,1),\\
W^I_d&=(1,1,2,1,d,1).
\end{aligned}$$

At d=3 one must additionally retain
G(1,1,1,1,1,2,1)!=2, the actual D6 child. The old even five-left
interface at c>=4 cannot be called at c=2. None of these residual
conditions is proved. An eventual I=2 proof would exclude two
from L^{M45} via its D4 and from R via its M34 or M45, but this
conditional consequence is not an established analytic refutation
of either candidate. In particular no new exact R value follows.

These bounded investigations preserve the actual next obstacles;
they do not replace external finite reports with unproved all-d
claims or close any original-parent row.

### 30.5 Exact remaining work and publication scope

For X_d(6,2), odd d>=5, the thirteen accepted no-two exclusions remain
closed and exactly D3,D4,D5,M23,M45 remain open. At d=3 original D7
is additionally open: twelve closed and six open. This continuation
closes no additional original-parent row. The parent equality, general
Q exclusion, exact Q=3 and staircase formula remain unproved.

Continue only Q. For D4, seek a complete symbolic value-two proof for
one actual H child, starting with the exact O residual in Section 30.4;
its value-one witness and true O1 base alone are insufficient. Other child candidates
listed in #17 also remain external suggestions. For original M45,
seek a direct exclusion or another rigorously supported reply; do not
resume the retired L^{M45}=2 target. The accepted short-gap values
Bgap=Cgap=1 and A>=3 remain available.

The [review record](../audit/CRIM4_Q_D4_O_AND_ROUTES_REVIEW.md)
binds five frozen manuscripts, separate Reviewer and fresh-context
Verifier reports, actual execution records, the external status check
and the publication-only byte checks. Conditional results remain
conditional. No SG evaluator, recursive game tree, parameter sweep,
old mathematical test/certificate or CI was run. PR #5 remains Draft;
no merge, main modification or base synchronization is part of this work.


## 31. O local D3 is closed and three reply routes are excluded (1 December 2026)

This continuation first reread the remote branch. It was still at
`6495f318a05ab106f31f42c5a8a606964a938a08`: the preceding conversation's
late O-D3/short-K package had not been published. The two results below
were reconstructed and reviewed afresh, not copied from a reported PASS.
The [new review record](../audit/CRIM4_Q_O_D3_RECOVERY_REVIEW.md) supplies
the current acceptance status for the three byte-preserved author
manuscripts; their internal draft labels record the pre-review snapshot.

### 31.1 One O residual is now closed

For every odd d>=3, the [local O-D3 theorem](CRIM4_Q_D4_O_D3_REPLY.md)
proves

$$G(K^{O3}_d)=2,\qquad K^{O3}_d=(1,1,0,0,0,1,d,1).$$

The exact edges are

$$O_d=(1,1,1,0,0,1,d,1,1)
\xrightarrow{D3}U^{O3}_d=(1,1,0,0,0,1,d,1,1)
\xrightarrow{drop}K^{O3}_d.$$

Thus G(U^{O3}_d)!=2. This is **O's local D3**, not the original
X_d(6,2) D3. Its proof has complete B/R/K tables, actual fixed
conjugations, and a strictly decreasing B induction from the true B1.
No O equality is assumed.

The current noncentral O residual is therefore exactly

$$\mathcal R^{new}_d=\{D2,D6,D8,M12,M23,M67,M78,M89\},$$

with the literal tuples in the preserved [O table](CRIM4_Q_D4_O_TWO_REDUCTION.md).
At an arbitrary fixed odd d>=3, O_d=2 iff these eight children
and its central C_d=(1,1,1,0,0,1,d-1,1,1) all avoid two.
There are nine pointwise conditions. At d=3, C3 is already excluded
by its actual O1=2 reply, leaving eight conditions.

Over the whole odd domain, O_d=2 is equivalent to the eight
noncentral exclusions holding for every odd d>=3: induction from
the known O1 proves the reverse implication. Neither side of this
global equivalence has been established. The known terminal reply
T^O=1 and lower bound O>=2 remain unchanged.

### 31.2 The shorter K route is excluded throughout the odd domain

The [short-K obstruction](CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md) proves

$$G(B_d)=2,\quad B_d=(2,1,0,0,1,d),\qquad
G(K^{short}_d)\ne2,\quad K^{short}_d=(1,1,1,0,0,1,d).$$

The latter follows from the actual M12 move to B. The support proof
uses V_c=(2,1,0,0,0,c), with V_even=2 for c>=2 and V_odd=1 for
c>=3. Its real V1 has 0,1,2 options and hence value at least 3;
the induction never substitutes the false V1=1.

Accordingly O-M89's drop to K^{short}_d and O-M78's last-pair
merge to K^{short}_{d+2} are not value-two replies. Both source
exclusions remain open. K^{short} is distinct from K^{O3} above.

### 31.3 New continuation: the leading-trim and common-merge candidates fail

The [O-D2 candidate obstruction](CRIM4_Q_O_D2_FIRST_REPLY_OBSTRUCTION.md)
proves, for every odd d>=3,

$$G(J_d)=2,\quad J_d=(1,0,0,1,d,2),$$
$$G(W_d)\ne2,\quad W_d=(1,0,0,1,d,1,1),\qquad
G(S_d)=0,\quad S_d=(3,0,0,1,d,1,1).$$

J has a complete eight-row mex proof. W has the single M67 reply
to J; S is P by an exact all-odd DFA identity. Also the real W1 is
conjugate to X3(4,0)=1. Therefore the first-decrement reply from
O-D2 to W cannot close that row, and the first-pair merges from
O-M12 and O-M23 to S cannot close those rows. A two-step path
to a value-two position is not a one-step value-two reply.

These are proved unbounded obstructions, not finite counterexample
reports. They remove **no** further row from the eight-item residual.

### 31.4 Original-parent scope and next step

The original X_d(6,2) ledger is unchanged:

| Parameter domain | Closed no-two rows | Open rows |
|---|---:|---|
| odd d>=5 | 13/18 | D3,D4,D5,M23,M45 |
| d=3 | 12/18 | D3,D4,D5,D7,M23,M45 |

In particular original D4's H=(1,1,1,0,1,1,d,1,1) still needs
G(H)!=2. A complete O=2 proof would close it through H --D5--> O,
but that proof is not supplied here. General Q exclusion, exact Q=3
and the staircase formula remain open.

Continue only Q. A concrete next local target is O-D6's child
(1,1,1,0,0,0,d,1,1): construct its complete named table and seek an
actual proved value-two reply. The other seven O rows remain equally
open. Do not retry K^{short}=2, W=2, S=2, or the externally retired
R=2/H=1/M45-L=2 targets. Do not erase the central condition at an
arbitrary parameter without its smaller O premise.

PR #5 remains Draft. No merge, main edit, baseline synchronization,
SG evaluator, recursive game search, parameter sweep, or CI proof
claim is part of this publication.

## 32. Even-gap replies close O-D6 and O-M78 (1 December 2026)

The remote research branch and Draft PR #5 were first reread at
`72d33fcc7e748547fafff40c010b604be76cd7a2`, confirming that the
preceding O-D3 recovery had already been published. It was not
recommitted. The new [review record](../audit/CRIM4_Q_O_EVEN_GAP_REVIEW.md)
binds five frozen mathematical manuscripts, separate Reviewer and
fresh-context Verifier evidence, source hashes and real executions.

### 32.1 An exact even-spike theorem

The [even-gap reply theorem](CRIM4_Q_O_EVEN_GAP_REPLY.md) proves

$$G(K_c)=2,\qquad K_c=(1,1,1,0,0,0,c,1),\quad c\ge4\text{ even}.$$

Its dependency chain contains seven complete one-layer mex tables,
not an assumed parity preservation law. Four other sources are
proved at least three by actual options of values 0,1,2. The proof
does not need a c=2 base or an induction on K. Every smallest
old odd call is at c-1=3 and every EvenL call is at c>=4.

The only new companion needed is the independently accepted
[odd-K support note](CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md):
G(3,0,0,0,c,0)=1 for even c>=2 and
G(1,2,0,0,0,t,1)=2 for positive odd t. The latter has a real
t=1 conjugate base and strictly decreasing t-2 induction. These
proofs do not depend on the even K theorem.

### 32.2 Two actual single-step replies from O children

For odd d>=3 put c=d+1>=4. The exact replies are

$$U_d=(1,1,1,0,0,0,d,1,1)\xrightarrow{M78}K_{d+1},$$
$$V78_d=(1,1,1,0,0,1,d+1,1)\xrightarrow{D6}K_{d+1}.$$

U is O's local D6 child, and V78 is O's local M78 child. Both
therefore avoid two on the whole domain, including d=3 via c=4.
These are exclusions for two O rows, not new original-parent rows.

### 32.3 Exact six-row residual and the central condition

The remaining noncentral set is now

$$\mathcal R_d=\{D2,D8,M12,M23,M67,M89\}.$$

| Local O operation | Complete child still requiring no-two |
|---|---|
| D2 | (1,0,1,0,0,1,d,1,1) |
| D8 | (1,1,1,0,0,1,d,0,1) |
| M12 | (2,1,0,0,1,d,1,1) |
| M23 | (1,2,0,0,1,d,1,1) |
| M67 | (1,1,1,0,0,d+1,1,1) |
| M89 | (1,1,1,0,0,1,d,2) |

For an arbitrary fixed odd d>=3, O_d=2 iff those six children and
C_d=(1,1,1,0,0,1,d-1,1,1) all avoid two: seven pointwise
conditions. At d=3 the actual O1=2 excludes C3, leaving six.
At larger d its decreasing reply is available only after the
smaller O_(d-2)=2 has been proved.

Over the whole odd domain, O=2 is equivalent to all six
noncentral exclusions holding for every odd d>=3, by induction
from the actual O1. Neither side of this equivalence is proved.
O>=2 and its accepted terminal value-one witness remain valid.

### 32.4 Three candidate obstructions and the odd/even distinction

The new [first-decrement obstruction](CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md)
proves T=(1,1,0,0,0,d,1,0)=2, so U's first-decrement child
Y=(1,1,0,0,0,d,1,1) is not two. The proof separates the true
c=2 rectangle from the even c>=4 formula in its short supports.

The [four-zero obstruction](CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md)
proves B=(1,1,0,0,0,0,d,2)=2, so U's D3 child Z is not two.
Its shorter terminal-two L=(1,1,0,0,0,d,2)=1 is then used by
the [middle obstruction](CRIM4_Q_O_D6_MIDDLE_REPLY_OBSTRUCTION.md)
to prove J=(1,0,1,0,0,0,d,2)=2; U's D2 child P therefore
avoids two through a final merge.

The odd terminal K^O6_d=(1,1,1,0,0,0,d,1) has a value-two
M23 option by the first companion and is not two. This is
consistent with the even K_c theorem. The unsuccessful paths
U->Y/P/Z/Kodd->SG2 all have two edges and cannot be used as
U's direct value-two replies. Section 32.2 supplies the actual
one-edge solution instead.

### 32.5 Scope and the next exact target

Original X_d(6,2) remains 13/18 closed for odd d>=5, with
D3,D4,D5,M23,M45 open. At d=3 original D7 also remains open,
so it remains 12/18. Original D4's H still requires H!=2;
the desired H --D5--> O route awaits a complete O=2 proof.
No exact original-parent, general Q, or staircase value is asserted.

Continue only Q. Prefer the remaining O-M67 child
(1,1,1,0,0,d+1,1,1), now with the exact even K and
J_c=(2,1,0,0,c,1)=2 available. Start from complete named
one-step tables and legal replies; do not assume the candidate's
value. Keep all c=2 exceptions. The optional U-D8/W exploration
is an archived author-only checkpoint, not needed for the completed
U exclusion and not an accepted extra theorem.

PR #5 stays Draft. No main edit, merge, baseline synchronization,
SG evaluation, recursive game search, parameter sweep, old
mathematical test or CI run is part of this continuation.

## 33. Shared even replies close O-M23 and O-M67 (1 December 2026)

This continuation starts at accepted input
`40ef6b9aef3663d4e1efbb1dd70541d7291ef0de`. It preserves Section 32's
even K theorem and its O-D6/M78 closures. The new
[shared reply theorem](CRIM4_Q_O_M23_M67_SHARED_REPLY.md) proves

$$G(A_c)=2,\qquad A_c=(1,2,0,0,c,1,1),\qquad c\ge4\text{ even}.$$

Separately, the [even Y theorem](CRIM4_Q_O_M67_EVEN_REPLY.md) proves

$$G(Y_c)=2,\qquad Y_c=(1,1,0,0,0,c,1,1),\qquad c\ge4\text{ even}.$$

The letters A,Y here name the complete tuples just displayed; they
do not rename earlier A/Y families elsewhere in this long note.

### 33.1 Three actual replies close exactly two O rows

For every odd d>=3 put c=d+1>=4. The complete local-child identities are:

| O row | O child | Actual one-move value-two reply from that child |
|---|---|---|
| M23 | (1,2,0,0,1,d,1,1) | M56 -> A_c |
| M67 | V_c=(1,1,1,0,0,c,1,1) | M23 -> A_c |
| M67, alternative proof | the same V_c | D3 -> Y_c |

Each source therefore avoids two. The last two rows concern the same
O child and are counted once. The shared A proof is independent of Y;
Y is independent of A. Neither assumes O=2 or an original-parent value.

### 33.2 The common short support and the actual small boundary

The [terminal-two support](CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md) proves
G(1,0,0,c,2)=1 and G(1,0,0,0,c,2)=2 for every even c>=2.
The shared A proof imports only the first; the Y proof imports only
the second. Their other positive inputs are the exact published
contracts at the fixed input.

The shared proof separately establishes the fixed L2=(2,0,0,2,1)=1.
Its central child (2,0,0,1,1) is actually conjugate to
(1,1,3,0)=2. This supplies the precise endpoint in the chain
L2 -> even B2=(3,0,0,2,1,1)=1 -> odd B3=(3,0,0,3,1,1)=2 -> A4.
The old EvenL theorem remains an old c>=4 contract; the new actual
base is stated separately. No A2 or Y2 value is assumed.

The terminal support preserves its real c=2 DFA transient, and the
shared proof preserves the t=1 zero-exponent row in its all-P support.
Neither boundary is replaced by a generic periodicity assertion.

### 33.3 The current four-row global condition

The remaining noncentral O conditions, for every odd d>=3, are:

| O operation | Full child whose value must avoid two |
|---|---|
| D2 | (1,0,1,0,0,1,d,1,1) |
| D8 | (1,1,1,0,0,1,d,0,1) |
| M12 | (2,1,0,0,1,d,1,1) |
| M89 | (1,1,1,0,0,1,d,2) |

For an arbitrary fixed d the separate central child is still
C_d=(1,1,1,0,0,1,d-1,1,1): five pointwise no-two conditions
remain in general. At d=3 its actual O1=2 reply removes it, leaving
four. For larger d the reply to O_(d-2) can be used only after
that smaller O value has been established.

By the already proved actual O1 base and strict descent, all-odd
O_d=2 is equivalent to the four displayed noncentral exclusions
holding on the whole odd d>=3 domain. Neither side is proved yet.

### 33.4 Candidate obstructions and scope limits

The [terminal-candidate obstruction](CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md)
proves G(1,0,1,0,0,t,1)=2 for positive odd t and
G(1,0,1,0,0,c,2)=2 for even c>=2. The actual odd base is
(1,0,1,0,0,1,1) conjugate to (1,1,3,2)=2; induction lowers
t by two. These values exclude V's M67 and M78 candidates through
their own D2 replies. Those two-edge chains from V are not counted
as V's direct value-two replies or as extra O closures.

Original X_d(6,2) remains 13/18 closed for odd d>=5, with
D3,D4,D5,M23,M45 open; at d=3 D7 also remains open, hence 12/18.
Original D4, O=2, parent equality, general Q=3 and the staircase
formula remain open. The previous failed Kshort/W/S/R/H/L^M45
routes retain their exact recorded obstructions and boundaries.

Continue only Q. Prefer the remaining O-M12 child
(2,1,0,0,1,d,1,1), starting from complete named one-step tables
and actual replies. Do not give a rejecting DFA state an exact
positive value or assume the next candidate's value.

The [independent audit](../audit/CRIM4_Q_O_M23_M67_REVIEW.md) binds the
four frozen manuscripts, separate Reviewer and fresh Verifier,
real symbolic executions and the accessible Gmail/GitHub checks.
No SG evaluation, game-tree expansion, parameter sweep, old
mathematical test, CI, merge, main edit or baseline sync is included.
PR #5 remains Draft.

## 34. The local O-M12 child has value one (1 December 2026)

At accepted input 30f25b37b1f39a9080e8f2e5ce915bb01853c821,
Section 33 left four noncentral O rows. The [new complete mex proof](CRIM4_Q_O_M12_VALUE_ONE.md)
establishes

$$G(V^{12}_d)=1,\qquad V^{12}_d=(2,1,0,0,1,d,1,1),
\qquad d\ge3\text{ odd}.$$

Since O_d=(1,1,1,0,0,1,d,1,1) has M12 to V12, this closes exactly
O-M12. Its local index is distinct from the original parent's already
completed M12.

### 34.1 Complete mex and the four replies

The V12 table has fourteen operations and twelve different children.
Eight are DFA-zero over the whole odd domain. Each other child has
an actual value-one reply:

| V12 row | Complete child | Reply to an exact value-one target |
|---|---|---|
| D5 | (2,1,0,0,0,d,1,1) | D8 -> (2,1,0,0,0,d,1,0), new left support |
| D7 | (2,1,0,0,1,d,0,1) | D8 -> (2,1,0,0,1,d,0,0), new right support |
| M67 | (2,1,0,0,1,d+1,1) | M56 -> (2,1,0,0,d+2,1), old Wj |
| drop | (2,1,0,0,1,d,1) | D1 -> (1,1,0,0,1,d,1), old Cgap |

Thus zero occurs and every V12 option avoids one, proving mex one.
The four responses are from V12's children, not value-one options
of V12 itself. The original O option V12=1 therefore avoids two.

### 34.2 The exact new supports and endpoints

The [left support](CRIM4_Q_O_M12_LEFT_SUPPORT.md) proves
G(2,1,0,0,0,d,1,0)=1 on odd d>=3. Its complete value set is {0,2};
the unique value-two child is the accepted old (1,1,0,0,0,d,1,0).

The [right support](CRIM4_Q_O_M12_RIGHT_SUPPORT.md) first proves
G(2,0,0,1,d,0,0)=1 from all-P children, then proves
G(2,1,0,0,1,d,0,0)=1. The latter has one non-P first child
(1,1,0,0,1,d,0,0), whose M12 reaches the former value-one support.
It is not an all-P table. All later zeros remain present.

All three new short values and V12 include d=3 directly. The
main proof's old positive calls are at least Cgap_3 and Wj_5;
the central d-1=2 row is handled by its actual DFA seed identity.
No new induction, d=1 value, or positive-contract extension is used.

### 34.3 Three noncentral residuals, with the central condition retained

The remaining noncentral O conditions are:

| O operation | Full child whose value must avoid two |
|---|---|
| D2 | (1,0,1,0,0,1,d,1,1) |
| D8 | (1,1,1,0,0,1,d,0,1) |
| M89 | (1,1,1,0,0,1,d,2) |

For an arbitrary fixed odd d>=3, the central
C_d=(1,1,1,0,0,1,d-1,1,1) makes four pointwise no-two conditions.
At d=3 the actual O1=2 reply removes it, leaving three. For larger
d, that reply requires the smaller O_(d-2)=2 statement first.
By the accepted O1 base and strict descent, all-odd O=2 is equivalent
to the three universal noncentral exclusions; neither side is proved.

The original parent X_d(6,2) remains 13/18 closed for odd d>=5,
with D3,D4,D5,M23,M45 open, and 12/18 at d=3, with D7 also open.
O=2, original D4, original-parent equality, general Q=3 and the
staircase formula remain unproved. All previous even A/Y/K limits
and completed local O rows remain intact.

### 34.4 Evidence and continuation

The [independent audit](../audit/CRIM4_Q_O_M12_REVIEW.md) binds the
three frozen mathematical files, separate Reviewer and fresh-context
Verifier, exact source contracts, actual executions and remote/mail
checks. The four full table instances have 48 raw operations,
34 within-table distinct rows and 137 exact row pairs; these are
symbolic counts, not a parameter sweep or sampled success rate.

Continue Q with D2,D8,M89, preferably the O-D8 child
(1,1,1,0,0,1,d,0,1). The present right support gives only a
no-one conclusion for (2,1,0,0,1,d,0,1); it must not be promoted
to an exact value-two reply without a separate complete proof.
Do not reopen the completed O-M12 or the previously excluded
Kshort/W/S/R/H/L^M45 routes. PR #5 remains Draft.

## 35. A value-two reply closes the local O-D8 row (1 December 2026)

At accepted input e223fab2ac62853f5fba48fcc040e4f5ea14294a,
Section 34 left the three noncentral O rows D2,D8,M89. The
[new complete E proof](CRIM4_Q_O_D8_REPLY_TWO.md) establishes

$$G(E_d)=2,\qquad E_d=(2,1,0,0,1,d,0,1),\qquad d\ge3\text{ odd}.$$

The actual O-D8 child is S_d=(1,1,1,0,0,1,d,0,1), and its M12
reaches E_d. Thus G(S_d)!=2 closes exactly O's local D8. No exact
S value is asserted. This local index is distinct from the original
parent's previously completed D8. The earlier proof E_d!=1 is
strengthened by this complete mex; no inference from no-one to
exact two is assumed.

### 35.1 The complete E table and its actual replies

E has thirteen raw operations and ten distinct children:

| E operation(s) | Complete child | Exact value or actual reply excluding two |
|---|---|---|
| D1 | (1,1,0,0,1,d,0,1) | M56 -> (1,1,0,0,d+1,0,1)=2, old CF |
| D2 | (2,0,0,0,1,d,0,1) | M56 -> (2,0,0,0,d+1,0,1)=2, new even R |
| D5 | (2,1,0,0,0,d,0,1) | M12 -> (3,0,0,0,d,0,1)=2, new V |
| D6 | (2,1,0,0,1,d-1,0,1) | M56 -> (2,1,0,0,d,0,1)=2, new F |
| D8 | (2,1,0,0,1,d,0,0) | Exactly 1, old U |
| M12 | (3,0,0,1,d,0,1) | D4 -> (3,0,0,0,d,0,1)=2, new V |
| M23,M34,M45 | (2,1,0,1,d,0,1) | D4 -> (2,1,0,0,d,0,1)=2, new F |
| M56 | (2,1,0,0,d+1,0,1) | D1 -> (1,1,0,0,d+1,0,1)=2, old CF |
| M67,M78 | (2,1,0,0,1,d,1) | drop -> (2,1,0,0,1,d)=2, old B |
| drop | (2,1,0,0,1,d,0) | P, value 0 |

All eight displayed replies start in E's children. They are not
value-two options of E itself. Zero and one occur, and every child
avoids two, so the complete mex is two. Canonical words retain all
internal and final zeros; rejecting DFA states do not supply any
positive value.

### 35.2 The supports and the independently handled R2 endpoint

The [odd middle note](CRIM4_Q_O_D8_ODD_MIDDLE_SUPPORT.md) proves
G(2,1,0,0,d,0,0)=1 and G(2,1,0,0,d,0,1)=2 for odd d>=3.
Its F3 argument uses the separately accepted actual
CF2=(1,1,0,0,2,0,1)=2 base; CF at even c>=4 is not extended to two.

The [even left note](CRIM4_Q_O_D8_EVEN_LEFT_REPLY.md) proves
G(R_c)=2, R_c=(2,0,0,0,c,0,1), only for even c>=4.
The [three-zero note](CRIM4_Q_O_D8_THREE_ZERO_REPLY.md) separately
proves the actual R2=(2,0,0,0,2,0,1)=2 boundary, then proves
G(3,0,0,0,d,0,1)=2 for odd d>=3. Its central reply uses R2 at
d=3 and the even R_(d-1) theorem at d>=5.

Three fixed conjugacies provide the missing R2 inputs:

| Actual source | Actual conjugate and old value |
|---|---|
| (2,0,0,0,1,0) | (2,4,0)=2 |
| (2,0,0,0,2) | (1,0,4,0)=2 |
| (2,0,0,0,2,0,0) | (3,0,4,0)=1 |

The conjugate targets use their old contracts at c=4. The R2
position itself has its own complete fixed table, with zero and
one witnesses and every option excluded from two. It is not a
claim obtained by extending a c>=4 family to c=2.

The acyclic order is old inputs; independently F and even R; R2
from old inputs and V from R2/even R; E from these supports and
its exact old inputs; finally S --M12--> E. No E/O induction or
smaller-E hypothesis is used. The unused five-table L=1 exploration
is outside these dependencies and counts.

### 35.3 Two noncentral residuals and the retained central condition

Exactly two universal noncentral O exclusions remain:

| O operation | Full child whose value must avoid two |
|---|---|
| D2 | (1,0,1,0,0,1,d,1,1) |
| M89 | (1,1,1,0,0,1,d,2) |

For any fixed odd d>=3, keep
C_d=(1,1,1,0,0,1,d-1,1,1). The accepted O table gives

$$G(O_d)=2\iff G(C_d)\ne2,\quad
G(1,0,1,0,0,1,d,1,1)\ne2,\quad
G(1,1,1,0,0,1,d,2)\ne2.$$

These are three pointwise conditions in general. At d=3 the
actual C3 --D7--> O1=2 reply removes the central condition,
leaving two. At larger d, the same edge reaches O_(d-2), whose
value two must first be established before that condition is removed.

With the actual O1 base and strictly decreasing rank n=(d-3)/2,
all-odd O=2 is equivalent to the two noncentral exclusions holding
over the whole odd d>=3 domain. This remains a conditional
equivalence; neither side has been proved.

The original parent X_d(6,2) remains 13/18 closed for odd d>=5,
with D3,D4,D5,M23,M45 open. At d=3 original D7 is also open,
so it remains 12/18. O=2, original D4, original-parent equality,
general Q=3 and the staircase formula remain unproved. All earlier
local O closures and exact even A/Y/K domains remain intact.

### 35.4 Proof objects, acceptance boundary and next task

| Manuscript | Complete tables | Raw operations | Within-table distinct rows | Affine pairs | Fixed pairs | EE profiles | Fixed child words |
|---|---:|---:|---:|---:|---:|---:|---:|
| Odd T/F | 2 | 21 | 14 | 43 | 0 | 14 | 0 |
| Even R, c>=4 | 1 | 10 | 6 | 15 | 0 | 6 | 0 |
| Actual R2 and odd V | 2 | 20 | 12 | 15 | 15 | 6 | 6 |
| Main E | 1 | 13 | 10 | 45 | 0 | 10 | 0 |
| Total | 6 | 64 | 42 | 118 | 15 | 36 | 6 |

There are also three actual fixed conjugacies and six complete mex
arguments. The 42 rows are summed within tables, not globally unique
positions; 133 pair comparisons mean 118 affine plus 15 fixed.
These are symbolic proof-object counts, not numerical samples.

The [audit record](../audit/CRIM4_Q_O_D8_REVIEW.md) defines the
acceptance scope for the exact four frozen mathematical files,
independent Reviewer and fresh-context Verifier evidence, and real
execution records. Author checks and navigation previews alone do
not establish acceptance. No SG evaluator, recursive game tree,
parameter sweep, old mathematical checker/certificate or CI is run.

Continue only Q, prioritizing O-D2=(1,0,1,0,0,1,d,1,1) from
its complete named one-step table; M89 remains the other noncentral
row. Preserve the true central premise and endpoint contracts.
Do not reopen the completed O-D8 or O-M12 rows or the retired
Kshort/W/S/R/H/L^M45 routes. PR #5 stays Draft, with no merge,
main edit or baseline synchronization.

## 36. A complete value-two reply closes the local O-D2 row (1 December 2026)

At accepted source input ad41ccec394051a4014da064dd8f3180041d728f,
Section 35 leaves the two universal noncentral O obligations D2,M89.
The [new main proof](CRIM4_Q_O_D2_REPLY_TWO.md) establishes

$$G(C_d)=2,\quad C_d=(1,0,1,0,0,1,d,0,1),\quad d\ge3\text{ odd}.$$

Its actual application is

$$O_d=(1,1,1,0,0,1,d,1,1)
\xrightarrow{D2}A_d=(1,0,1,0,0,1,d,1,1)
\xrightarrow{D8}C_d.$$

The second arrow is a single legal reply from A, so G(A_d)!=2.
This closes exactly O-local D2, not an additional original-parent
row. No exact A value is asserted. The two-edge path from O to C
is not a direct value-two option of O.

The new C is not the old central O child. In this section write
B_d=(1,1,1,0,0,1,d-1,1,1) for that old child; earlier sections
retain their historical C notation.

### 36.1 The complete C mex

C has five positive decrements, eight adjacent merges and drop:
14 raw operations and ten distinct children.

| C operations | Complete child | Exact value or actual reply excluding two |
|---|---|---|
| D1 and leading trim | (1,0,0,1,d,0,1) | drop -> J0_d=(1,0,0,1,d,0)=2 |
| D3 | (1,0,0,0,0,1,d,0,1) | drop -> J4_d=(1,0,0,0,0,1,d,0)=2 |
| D6 | (1,0,1,0,0,0,d,0,1) | D7 -> T_(d-1)=(1,0,1,0,0,0,d-1,0,1)=2 |
| D7 | (1,0,1,0,0,1,d-1,0,1) | D6 -> the same T_(d-1)=2 |
| D9 | (1,0,1,0,0,1,d,0,0) | Exactly 1 by the terminal-support T1 theorem |
| M12,M23 | (1,1,0,0,1,d,0,1) | M56 -> (1,1,0,0,d+1,0,1)=2 by old CF |
| M34,M45,M56 | (1,0,1,0,1,d,0,1) | M56 -> P_(d+1)=(1,0,1,0,d+1,0,1)=2 |
| M67 | (1,0,1,0,0,d+1,0,1) | M12 -> (1,1,0,0,d+1,0,1)=2 by old CF |
| M78,M89 | (1,0,1,0,0,1,d,1) | drop -> K_d=(1,0,1,0,0,1,d)=2 |
| drop | (1,0,1,0,0,1,d,0) | P, value 0 |

Every reply in the right column begins in that row's displayed
child. The last row supplies zero, D9 supplies one, and the other
eight children have value-two options and hence avoid two. Therefore
the complete mex is two. Rejecting DFA states provide no positive
values. Internal and terminal zeros remain exactly as written.

All unchanged d calls use odd d>=3. The old CF and new P calls
have even parameter d+1>=4. Both T calls use even d-1>=2 and
at d=3 reach the actual T2 proved below. There is no C/O induction
or smaller-C premise in this main argument.

### 36.2 Six frozen manuscripts, precise domains and actual boundaries

The [short-support note](CRIM4_Q_O_D2_SHORT_SUPPORT.md) proves
G(L_d)=1 for L_d=(1,0,0,0,0,1,d) on every positive odd d.
The actual L1 is exactly old F4(1)=(1,0,0,0,0,1,1)=1; its
strict odd induction descends to that real base. It then proves
G(K_d)=2 for K_d=(1,0,1,0,0,1,d), only at odd d>=3.
The terminal H_d=(1,0,1,0,0,1,d,1) consequently avoids two,
and the even (1,0,1,0,0,1,c,1), c>=2, has an actual merge
to K_(c+1)=2. None of those candidate exclusions is counted as
an additional O closure.

The separate [D3 candidate obstruction](CRIM4_Q_O_D2_D3_REPLY_OBSTRUCTION.md)
proves G(J_d)=2 for J_d=(1,0,0,0,0,1,d,2), odd d>=3.
The A-D3 candidate (1,0,0,0,0,1,d,1,1) merges its last two
ones to J_d and is therefore not two. The note also gives that
candidate's complete inventory, but no exact mex for it. This
obstruction is not a dependency of the main C proof. Its J_d
ending in 2 is not the terminal-support J4_d ending in 0.

The [even central support](CRIM4_Q_O_D2_EVEN_CENTRAL_SUPPORT.md)
proves G(Z_c)=1 and G(T_c)=2 for

$$Z_c=(1,0,1,0,0,0,c,0,0),\qquad
T_c=(1,0,1,0,0,0,c,0,1),\qquad c\ge2\text{ even}.$$

It separately proves the fixed E2=(1,0,1,0,0,0,2)=2 by a
complete six-row table. This is not a c=2 application of the
old even-row theorem restricted to c>=4. The actual E2 table
uses old (1,1,0,0,0,1)=2 in its positive-odd domain including
one, and old (1,1,0,0,0,2)=1 in its even domain including two.

Two further fixed value-two targets have actual conjugacies:

| Complete fixed target | Actual conjugate and old value |
|---|---|
| (1,0,0,0,0,0,2,0) | (2,0,6)=2 |
| (1,0,1,0,0,0,1,0) | (2,4,2)=2 |

These are literal reversal-and-E/N-exchange identities; the target
old contracts are called at even 6 and even 4. Together with Z2=1,
fixed E2=2, old R3(2) and the separately accepted actual CF2,
they establish the genuine T2 base in the same eight-row T table.
At c>=4 the central reply reaches T_(c-2), strictly reducing
n=(c-2)/2. No T0 or odd-T value is presumed. The accepted old
S2=(2,0,0,0,2,0,0)=1 used for Z2 is an old fixed input, not
a third new conjugacy or a c>=4 extrapolation. The T2 specialization
is not counted as another table or another mex beyond the T proof.

The [even zero-gap note](CRIM4_Q_O_D2_EVEN_ZERO_REPLY.md) proves
(1,0,1,0,c)=2, (1,0,1,0,c,0,0)=1 and P_c=(1,0,1,0,c,0,1)=2,
only for even c>=4. Its actual M56 application at c=d+1 closes
the common zero-merge child in the C table. The old S2-specific
one witness (1,1,c,0,0)=1 is used on that exact domain; no
arbitrary OAE positive-value preservation is asserted.

The [terminal support](CRIM4_Q_O_D2_C_TERMINAL_SUPPORTS.md) proves
T1_d=(1,0,1,0,0,1,d,0,0)=1, J0_d=(1,0,0,1,d,0)=2 and
J4_d=(1,0,0,0,0,1,d,0)=2, all odd d>=3. Only its J4 proof
uses the new short L theorem, at unchanged d>=3. The other two
supports use old inputs. This order is acyclic, and the unused
candidate inventories do not become positive-value premises.

### 36.3 One noncentral obligation, two pointwise conditions

The sole universal noncentral O obligation is now

$$V_d=(1,1,1,0,0,1,d,2),\qquad
G(V_d)\ne2\quad(d\ge3\text{ odd}).$$

It is O's M89 child and remains unproved. For an arbitrary fixed
odd d>=3 retain the old central B_d=(1,1,1,0,0,1,d-1,1,1).
The complete O table and previously established zero/one witnesses
give precisely

$$G(O_d)=2\iff
\bigl(G(B_d)\ne2\ \text{and}\ G(V_d)\ne2\bigr).$$

Thus there are two pointwise conditions in general. At d=3 the
actual B3 --D7--> O1=2 reply removes the central condition,
leaving only G(V3)!=2. At larger d the reply reaches O_(d-2),
whose value two must first have been established.

Using the accepted actual O1 base and strictly decreasing rank
n=(d-1)/2 gives the conditional equivalence

$$[\forall d\ge3\text{ odd},\ G(O_d)=2]
\iff[\forall d\ge3\text{ odd},\ G(V_d)\ne2].$$

Neither side is proved. In particular this update establishes no
O3 or other d>=3 O equality. The new C theorem is not a proof
that the old central B already avoids two for every parameter.

The original X_d(6,2) ledger remains 13/18 at odd d>=5, with
D3,D4,D5,M23,M45 open; d=3 also retains original D7 and remains
12/18. O=2, original D4, original-parent equality, general Q=3
and the staircase formula remain unproved.

### 36.4 Exact proof-object and acceptance boundaries

| Manuscript | Tables | Raw operations | Within-table rows | Affine pairs | Fixed pairs | EE profiles | Fixed child words | Complete mexes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Short supports | 2 | 21 | 14 | 43 | 0 | 12 | 2 | 2 |
| D3 candidate obstruction | 2 | 26 | 18 | 73 | 0 | 18 | 0 | 1 |
| Even central support | 3 | 35 | 20 | 43 | 15 | 14 | 6 | 3 |
| Even zero-gap reply | 3 | 29 | 20 | 58 | 0 | 19 | 1 | 3 |
| Terminal supports | 3 | 33 | 20 | 58 | 0 | 20 | 0 | 3 |
| Main C | 1 | 14 | 10 | 45 | 0 | 10 | 0 | 1 |
| Total | 14 | 158 | 102 | 320 | 15 | 93 | 9 | 13 |

There are two new fixed conjugacies. The 102 rows are summed
within their tables, not globally unique positions; the 335 pair
comparisons are 320 affine plus 15 fixed. These counts are exact
proof objects, not SG samples. The D3 candidate inventory contributes
no extra mex. T2 is not counted again, and the old O1/S2 conjugacies
and unused explorations are outside the new counts.

The six mathematical objects retain their frozen bytes and author-stage
headings. Separate Reviewer and fresh-context Verifier packages have
sealed ACCEPT for all six, with P0/P1/P2=0. The
[audit record](../audit/CRIM4_Q_O_D2_REVIEW.md) and
[acceptance_gate.json](../audit/q_od2_reply/acceptance_gate.json) define
the exact accepted hashes and scope; the
[evidence directory](../audit/q_od2_reply/) records actual executions.
Author checks and this navigation entry do not constitute independent
acceptance. No SG evaluator, recursive game tree, numeric parameter
sweep, old mathematical checker/certificate or CI is run; no Lean
formalization is claimed.

### 36.5 Exact continuation

Continue only Q, now prioritizing the complete named one-layer
table for O-M89=(1,1,1,0,0,1,d,2). Preserve the old central
premise and every exact endpoint. Do not reopen O-D2, O-D8 or
O-M12, or the retired Kshort/W/S/R/H/L^M45 routes. Earlier O
and original-parent closures retain their precise domains. Keep
PR #5 Draft, with no merge, main edit or baseline synchronization.

## 37. Research hygiene

- The P/N statement for odd-spike `X_d` is an application of Theorem 1 (OAE) and Theorem 2 (EAO, requiring more than one row and column and even Dyson rank), not a new result. Source: Bašić–Gottlieb–Krnc, [CRIM: A Natural Game on Integer Partitions](https://arxiv.org/abs/2606.16828v1), Sections 2.2 and 3.2.
- The 40-parent / 840-child T audit remains finite evidence only.
- No infinite Grundy formula for `X_4`, `X_5`, or the Q family is inferred from finite recursion. The explicit bounded values and total-five certificate in Section 6 remain finite results only.
- PR #5 must remain Draft.


## 38. The O-M89 reply closes O and two original-parent rows (1 December 2026)

The [main proof](CRIM4_Q_O_M89_REPLY_TWO.md), [even support](CRIM4_Q_O_M89_EVEN_SUPPORT.md)
and [actual fixed endpoints](CRIM4_Q_O_M89_FIXED_ENDPOINTS.md) establish

$$G(1,2,0,0,1,d,2)=2,\qquad G(1,1,1,0,0,1,d,2)\ne2
\quad(d\ge3\text{ odd}).$$

The second tuple is O's M89 child V_d. Its single M23 move reaches
the first tuple W_d. W has twelve raw operations and ten different
children; zero and one occur, and the other eight rows have literal
value-two replies. The central reply uses
L_c=(1,2,0,0,0,c,2)=2 at even c=d-1>=2. Its actual c=2 proof
uses Q2=(2,0,0,2,2)=2 and R1=(2,0,0,0,1,2)=2, each proved
by a complete fixed table. The older even c>=4 and odd t>=3
contracts retain their ranges; there is no assumed W1 or smaller W.

The inherited O criterion in Section 36.3 has two pointwise conditions:
B_d=(1,1,1,0,0,1,d-1,1,1)!=2 and V_d!=2. The new direct
proof establishes V_d!=2 independently. Starting at the actual old
O1=(1,1,1,0,0,1,1,1,1)=2, induct on n=(d-1)/2. The legal
edge B_d --D7--> O_(d-2) uses rank n-1 and excludes B_d from
two. The complete inherited O table and its zero/one witnesses yield

$$\boxed{G(O_d)=2,\qquad O_d=(1,1,1,0,0,1,d,1,1),
\quad d\ge3\text{ odd}.}$$

The original X_d(6,2) table has two distinct children with actual replies:

| Original move | Complete child | Reply |
|---|---|---|
| D4 | (1,1,1,0,1,1,d,1,1) | D5 to O_d=2 |
| D5 | (1,1,1,1,0,1,d,1,1) | D4 to O_d=2 |

Thus both original rows now avoid two. The ledger is 15/18 for
odd d>=5, leaving D3,M23,M45; at d=3 it is 14/18, leaving
D3,D7,M23,M45. These counts add exactly two to the previous
13/18 and 12/18; they do not add the local O rows again.

The remaining complete tuples are D3=(1,1,0,1,1,1,d,1,1),
M23=(1,2,1,1,1,d,1,1), M45=(1,1,1,2,1,d,1,1), and the
separate d=3 D7=(1,1,1,1,1,1,2,1,1). Their no-two claims,
the original-parent exact value, X5(6,2)=2, general Q=3, and
the staircase formula remain open. Continue only Q, prioritizing
the original D3 complete one-layer table.

The three frozen manuscripts contain seven new complete tables,
73 raw operations, 56 rows summed within tables and six direct
mex deductions. O uses the old complete table in a new strict induction;
that old table and the original eighteen-row table are not counted
as new inventories. Independent acceptance, exact hashes and actual
execution records are in [the audit](../audit/CRIM4_Q_O_M89_REVIEW.md).
Author bookkeeping is not independent acceptance; no SG recursion,
numerical parameter sweep, CI or Lean formalization is claimed.
PR #5 remains Draft, without merge or main changes.
