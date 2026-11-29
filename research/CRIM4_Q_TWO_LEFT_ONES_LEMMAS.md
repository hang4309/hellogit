# Q module: exact X5 equality with two left ones

**Parent checkpoint:** PR #5 at
[635078d](https://github.com/hang4309/open-math-research/commit/635078d8a8f87d93c5d366b833cd9b9358da7bef).

**Scope and result.** This note proves
$$
\boxed{G(X_d(2,n))=2\quad(d\ge5\text{ odd},\ n\ge4\text{ even}).}
$$
It closes the entire u=2 strip of the requested even-even X5 domain
u+v>=6. General even-even X5 and exact Q=3 are not asserted. The proof
uses symbolic option classifications and inductions, not a finite SG sweep.

Write $X_d(a,b)=(1^a,d,1^b)$, $Q=X_4$, and $S_2=(1,1)$.
For a composition W starting in a positive increment, write
$\widehat W=S_2\diamond W=(1,1,W)$; meld is boundary-word
concatenation. If W starts in d, let $W^{+2}$ denote W with that
first increment replaced by d+2. Legal increment moves are positive
decrement followed by leading-zero trimming, adjacent merge, and
final-increment deletion. Boundary-word moves delete one E or N
and then trim leading N's and trailing E's.

The source of all previously proved positive values is
[the positive auxiliary note at the parent checkpoint](https://github.com/hang4309/open-math-research/blob/635078d8a8f87d93c5d366b833cd9b9358da7bef/research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md),
called **Old** below. We use its protected-ends P/N lemma, OAE-prefix
P/N preservation for EE-initial suffixes, SG-1 terminal-zero lift,
exact bare F/B/M/E/Z/J/D values, and bare boundary theorem. Old's P/N
input is the pinned public R07 automaton cited there. No other research
module or unproved positive-nimber formula is imported.

## 1. What adding S2 does to the four prefix moves

The prefix has word ENEN. Deleting either prefix E and replying by
deleting the other E leaves the bare suffix W after leading-N trimming.
Deleting either prefix N and replying by deleting the other N leaves
EE followed by W, namely $W^{+2}$.

All replies are legal: leading-N trimming cannot remove the remaining E;
the suffix has an N to its right, so that E cannot be lost by trailing-E
trimming. After an N deletion, the other prefix N still has an E to
its left and the nonempty suffix to its right. Thus:

**Prefix reply lemma.** If $G(W)=G(W^{+2})=j$, every prefix-move
child of $\widehat W$ has an SG-j option, hence is not of value j.
The interface merge of the last prefix 1 with the first suffix
increment counts as a prefix-N deletion and is included.

For reference, if $W=(d,\rho)$, the four children and replies are
$$
\begin{array}{c|c}
(1,d,\rho)&(d,\rho)\\
(1,0,d,\rho)&(d,\rho)\\
(2,d,\rho)&(d+2,\rho)\\
(1,d+1,\rho)&(d+2,\rho).
\end{array}
$$
Here the first two replies decrement the leading 1 and trim; the last
two merge it or the leading 2 with the next increment.

Also, S2 is OAE. Thus $\widehat R$ is P whenever R is P and starts
with EE, by Old Lemma 3.1. Equivalently, after ENEN the DFA is in
state 10, and states 0 and 10 agree after EE.

**All-P suffix lift.** Suppose every option of W is P and still
starts with EE, and the same is true of $W^{+2}$. Then
$$
G(\widehat W)=1.
$$
Every suffix-move child is P by the preceding P/N preservation.
Bare W and $W^{+2}$ both have SG 1, so every prefix-move child
avoids 1 by the prefix reply lemma. A suffix move exists and gives
0. This proves mex 1. In particular this applies to an odd-length
suffix beginning with EEE and ending with NNN; adding two initial
E's preserves those hypotheses.

## 2. The small-width boundary inputs, proved symbolically

These are auxiliary compositions in this proof, not claims about the
previously named T/U/V modules.

### 2.1 Two increments and one terminal zero

A positive row has value 1 at odd length and 2 at even length.
A two-row rectangle $(c,0)$ has value 2 for odd c and 0 for even c:
the even case is P; in the odd case its row-deletion option is an
odd row of value 1 and its column-deletion option is an even-width
rectangle of value 0. At c=1 the latter option is empty.

Set $I_c=(1,c)$, $\bar I_c=(c,1)$, $L_c=(1,c,0)$ and $K_c=(1,c,1)$,
for c>=1. We have
$$
\begin{array}{c|cc}
 &c\text{ odd}&c\text{ even}\\ \hline
G(I_c)=G(\bar I_c)&0&3\\
G(L_c)&3&1\\
G(K_c)&1&2.
\end{array}\tag{2.1}
$$
Here is a full induction proof, including the boundaries.

- The options of $I_c$ are $(c), I_{c-1}, (c+1), (1)$.
  At c=1 interpret $I_0=(1,0)$, an even column of value 2.
  The base option values are {1,2}; for c>=2 they are
  $\{1,2,G(I_{c-1})\}$. This gives odd value 0 and even value 3.
- The options of $\bar I_c$ are $(c-1,1),(c,0),(c+1),(c)$.
  At c=1 the first normalizes to the singleton and the values are
  {1,2}. For positive even c, the latter three values are {0,1,2}
  and the first is 0; for odd c>=3 they are {1,2} and the first
  is 3. This proves the same parity formula.
- The options of $L_c$ are $(c,0),L_{c-1},(c+1,0),I_c$.
  At c=1, $L_0=(1,0,0)$ is an odd column of value 1, giving
  {0,1,2}. The general value set is
  $\{0,2,G(I_c),G(L_{c-1})\}$: it is {0,1,2} for odd c and
  {0,2,3} for even c. Thus L has the asserted values.
- The complete K options are
  $\bar I_c,K_{c-1},L_c,\bar I_{c+1},I_{c+1},I_c$.
  At c=1, $K_0=(1,0,1)$ is conjugate to $I_2$, hence has value 3.
  The I and bar-I options supply exactly {0,3}. For odd c, L has
  value 3 and the preceding K has value 2 (or 3 at c=1), giving
  mex 1. For even c, L and the preceding K have value 1, giving
  mex {0,1,3}=2.

All these lists include every decrement, merge and final deletion;
repeated moves to the same child do not affect mex.

### 2.2 A row after S2

For positive c, both $(1,0,c)$ and $(2,c)$ have SG 3 for odd c and
SG 0 for even c. For $(1,0,c)$ the complete options are
$$
(c),\quad(1,0,c-1),\quad I_c,\quad(1,0).
$$
At c=1, $(1,0,0)$ has value 1. The option-value sets for odd and
even c are respectively {0,1,2} and {2,3}, proving the formula by
induction. For $(2,c)$ the options are
$$
I_c,\quad(2,c-1),\quad(c+2),\quad(2).
$$
At c=1 the second option is the P rectangle $(2,0)$; the same
induction gives odd value 3 and even value 0.

Define $R^*_c=\widehat{(c)}=(1,1,c)$. Its complete options are
$$
I_c,\quad(1,0,c),\quad R^*_{c-1},\quad(2,c),\quad I_{c+1},\quad S_2.
$$
The five nonrecursive types have value set {0,3}.
The boundary $R^*_0=(1,1,0)=L_1$ has value 3 by (2.1). Therefore
$$
\boxed{G(R^*_c)=1\ (c\text{ odd}),\qquad
G(R^*_c)=2\ (c\text{ even}),\quad c\ge1.}\tag{2.2}
$$
This follows from $G(R^*_c)=\operatorname{mex}\{0,3,G(R^*_{c-1})\}$;
no staircase positive value is assumed as a base.

### 2.3 A two-row rectangle after S2

Let $C^*_c=\widehat{(c,0)}=(1,1,c,0)$.
For positive even c, the suffix $(c,0)$ is P with initial EE, so
$G(C^*_c)=0$ by Section 1.
For odd c>=3 its complete options are
$$
L_c,\quad(1,0,c,0),\quad C^*_{c-1},\quad(2,c,0),\quad L_{c+1},\quad R^*_c.
$$
Their values are respectively 3,0,0,0,1,1. To justify the two
additional zeros: $(2,c,0)$ has even boundary length, starts EE
and ends NN; for $(1,0,c,0)$, ENN reaches DFA state 7, an odd
positive E-run reaches 8, and NN reaches accepting state 2.
Thus
$$
\boxed{G(C^*_c)=2\ (c\ge3\text{ odd}),\qquad
G(C^*_c)=0\ (c\ge2\text{ even}).}\tag{2.3}
$$

### 2.4 Two odd row lengths after S2

For odd c>=3, the bare position $(c,2)$ has SG 2: its two decrement
options $(c-1,2)$ and $(c,1)$ are P (DFA state 2), and its merge
and final-deletion options are odd rows of value 1.
For $\widehat{(c,2)}=(1,1,c,2)$, the four prefix children have SG-2
replies to $(c,2)$ or $(c+2,2)$ by Section 1. The suffix-decrement
children are P by EE-initial P/N preservation. The other two
suffix children are $R^*_{c+2}$ and $R^*_c$, both of value 1.
Consequently
$$
\boxed{G(1,1,c,2)=2\quad(c\ge3\text{ odd}).}\tag{2.4}
$$

## 3. The exact restricted F lift

For $F_{d,k}(q)=(d,1^q,0^k,1)$, we prove only the two domains needed
below:
$$
\boxed{G(\widehat{F_{c,1}(q)})=2
\quad(c\ge4\text{ even},\ q\ge0),}\tag{3.1}
$$
$$
\boxed{G(\widehat{F_{d,2}(q)})=2
\quad(d\ge5\text{ odd},\ q\ge0).}\tag{3.2}
$$
Bare F and its initial increment raised by 2 have value 2 by Old
Theorem 4. Thus every prefix child avoids 2 by Section 1.

Dropping the final 1 gives a P suffix with protected ends EE and NN,
and hence a P complete position. Decrementing that final 1 gives
$\widehat{(d,1^q,0^{k+1})}$ of value 1 by the all-P suffix lift:
its suffix has odd length, begins EEE and ends NNN.

**First q=0 base, even c and k=1.** The remaining suffix children
are $\widehat{(c-1,0,1)}$ and $\widehat{(c,1)}$. Dropping their final
1 reaches respectively $C^*_{c-1}$ and $R^*_c$, both of value 2
by (2.2),(2.3). This proves (3.1) at q=0.

**Second q=0 base, odd d>=5 and k=2.** The remaining suffix children
are $\widehat{(d-1,0,0,1)}$ and $\widehat{(d,0,1)}$. From the first,
merge away one zero to reach the just-proved
$\widehat{F_{d-1,1}(0)}$; from the second, drop the final 1 to
reach $C^*_d$. Both replies have value 2. This proves (3.2) at q=0.

For either fixed parameter class, induct on q>=1. Every other suffix
child replies to $\widehat{F_{d,k}(q-1)}$ as follows:

| First suffix move | Reply |
|---|---|
| Decrement d | Merge it with the first following 1 |
| Decrement an internal 1 | Merge away the created zero; merge two zeros if it touches the old block |
| Merge d with the first following 1 | Decrement d+1 back to d |
| Merge two 1s | Decrement the new 2 to 1 |
| Merge involving the old zero block | Decrement the last preceding 1, restoring the zero-block length |

For the last row at k=1 the child suffix is $(d,1^{q+1})$;
decrement its penultimate 1 to reach $(d,1^{q-1},0,1)$.
All required 1s exist at q>=1, including q=1. The S2 prefix stays
unchanged. These are all suffix moves other than the zero and one
options. Thus every other child avoids 2, closing both inductions.

**Useful consequence.** For even c>=4 and every b>=1,
$$
\boxed{G(X_c(2,b))\ne2.}\tag{3.3}
$$
At b=1 drop the final 1 to $R^*_c$ of value 2. At b>=2 decrement
the penultimate 1 to $\widehat{F_{c,1}(b-2)}$ of value 2.
This includes $Q(2,b)\ne2$ for every b>=1, without an odd-total
restriction.

## 4. The even-spike auxiliary lifts

Use the bare families and their established values from Old Section 6:
$$
B_c(q)=(c,1^q,0,2),\quad M_c(q)=(c,1^q,0,3),\quad
E_c(p)=(c,1^p,2,1),\qquad c\ge4\text{ even}.
$$
We claim
$$
G(\widehat B_c(q))=1,\qquad
G(\widehat M_c(q))=2,\qquad
G(\widehat E_c(p))=2.\tag{4.1}
$$
For each family, raising its first increment by 2 stays in the same
bare theorem. Therefore Section 1 excludes the claimed value from
all prefix children. It remains to check the suffix children.

### 4.1 B and M

In B, decrementing the final 2 gives $\widehat F_{c,1}(q)$ of
value 2. Every other bare suffix child is P and still begins EE,
as proved by the symbolic transition identities in Old Lemma 6.1;
its prefixed version is consequently P. A zero option exists and
there is no one option, so $G(\widehat B_c(q))=1$.

In M, dropping the final 3 gives P and decrementing it gives
$\widehat B_c(q)$ of value 1. At q=0 the other suffix children
$\widehat{(c-1,0,3)}$ and $\widehat{(c,3)}$ can drop their final 3
to $C^*_{c-1}$ and $R^*_c$, both of value 2.
For q>=1 every other suffix child has a reply to
$\widehat M_c(q-1)$: restore a decremented central c by merging
the first 1; merge away a newly created zero; decrement a new
c+1 back to c or a new 2 back to 1; or, if the old zero was
merged away, decrement the last preceding 1.
These exhaust suffix decrements and merges. Induction on q proves
the second assertion of (4.1).
It also gives
$$
G(\widehat{(c,1^p,3)})\ne2\qquad(p\ge0):\tag{4.2}
$$
for p=0 drop the 3 to $R^*_c$; for p>0 decrement the last preceding
1 to $\widehat M_c(p-1)$.

### 4.2 E

Dropping E's last 1 gives a P suffix $(c,1^p,2)$ starting EE,
hence a P complete position. Decrementing it gives
$\widehat{(c,1^p,2,0)}$ of SG 1 by the all-P suffix lift.
Indeed, every bare deletion except the last two N positions
preserves EE and NN and gives even length, hence P. Either
exceptional deletion returns the P position $(c,1^p,2)$.
All children still start EE and adding 2 to c preserves this argument.

For p>=1, the following suffix moves reply to $\widehat E_c(p-1)$:
a central decrement followed by merging the first 1; a decremented
prefix 1 followed by merging its zero; a new c+1 or a new 2 formed
among the prefix 1s followed by decrement; and merging the last
prefix 1 with the distinguished 2 followed by decrementing the
resulting 3 to 2.

The two remaining types are decrementing the distinguished 2,
which gives $X_c(2,p+2)\ne2$ by (3.3), and merging it with the
last 1, which gives the no-two position in (4.2).
At p=0, the central-decrement child $\widehat{(c-1,2,1)}$ drops its
last 1 to $\widehat{(c-1,2)}$ of value 2 by (2.4).
The central merge instead gives $X_{c+2}(2,1)\ne2$ by (3.3).
These handle all boundary cases. Induction on p proves the last
assertion in (4.1).

## 5. Two odd-spike auxiliary lifts

Let d>=5 be odd and all following parameters nonnegative. Define
$$
Z_d(p,q)=(d,1^p,0,1^q,0,1),\qquad
J_d(p,s)=(d,1^p,2,1^s,0,1).
$$
Then
$$
\boxed{G(\widehat Z_d(p,q))=2,\qquad
G(\widehat J_d(p,s))=2.}\tag{5.1}
$$
These are local Q-proof auxiliaries, as in Old, not imported formulas
from other modules.

For each family, every prefix child avoids 2 by the bare values from
Old Lemmas 6.3 and 6.4 and the prefix reply lemma. Dropping the last
1 gives a protected-ends even-length P suffix and hence P after S2;
decrementing it gives a protected-ends odd-length SG-1 suffix, and
the all-P suffix lift gives SG 1 after S2 as well.

### 5.1 Z, by induction on p+q

At p=q=0, this is (3.2). Every other suffix child is handled by the
following complete reply list; a hat is retained on every target.

| First suffix move | SG-2 reply after S2 |
|---|---|
| Decrement d, p>0 | Merge the first following 1, reaching $\widehat Z_d(p-1,q)$ |
| Decrement d, p=0 | Merge its following zero, reaching $\widehat F_{d-1,1}(q)$ |
| Decrement an internal 1 | Merge its new zero with its successor; if adjacent to an old zero, merge the two zeros; the corresponding one-count falls by one |
| Merge two 1s | Decrement the new 2; the corresponding one-count falls by one |
| Merge d with its first following 1 | Decrement d+1 back to d, reaching $\widehat Z_d(p-1,q)$ |
| Merge away the first zero | In $(d,1^{p+q},0,1)$ decrement the last preceding 1, reaching $\widehat Z_d(p+q-1,0)$ |
| Merge away the second zero, q>0 | Decrement the penultimate tail 1, reaching $\widehat Z_d(p,q-1)$ |
| Merge away a zero, q=0,p>0 | Decrement the last preceding 1, reaching $\widehat Z_d(p-1,0)$ |

The first-zero row is used only when p+q>0; the zero case was the
base. The last row includes adjacent zeros and both zero/positive
interfaces. Every recursive Z target has one-count sum reduced by
one; the only external target is the already proved (3.1), with
d-1>=4 even. This proves the first assertion of (5.1).

### 5.2 J, by induction on p+s

The complete other-suffix-child reply list is:

| First suffix move | SG-2 reply after S2 |
|---|---|
| Decrement d, p>0 | Merge its first following 1 to reach $\widehat J_d(p-1,s)$ |
| Decrement d, p=0 | Merge d-1 with the 2 to reach $\widehat F_{d+1,1}(s)$ |
| Decrement the distinguished 2 | Decrement the last preceding 1 in $(d,1^{p+s+1},0,1)$ to reach $\widehat F_{d,2}(p+s)$ |
| Decrement any other internal 1 | Merge away the new zero, reducing p+s by one |
| Merge two 1s | Decrement the resulting 2, reducing p+s by one |
| Merge a 1 with the distinguished 2 | Decrement the resulting 3 to 2, reducing p+s by one |
| Merge d with a following 1, p>0 | Decrement d+1 back to d to reach $\widehat J_d(p-1,s)$ |
| Merge d with 2, p=0 | Decrement the new d+2 to reach $\widehat F_{d+1,1}(s)$ |
| Merge away the final zero, s>0 | Decrement the penultimate tail 1 to reach $\widehat J_d(p,s-1)$ |
| Merge away the final zero, s=0 | Decrement d in $(d,1^p,2,1)$ to reach $\widehat E_{d-1}(p)$ |

The F targets are precisely the two proved domains (3.1),(3.2),
and E was proved in Section 4. Each recursive J target has smaller
p+s. At p=s=0 all applicable rows use F or E, so the same table
closes the actual base. This proves the second assertion of (5.1).

## 6. The lifted terminal-2 base

For odd d>=5 let $D_d(t)=(d,1^t,2)$. We prove
$$
\boxed{G(\widehat D_d(1))=G(\widehat D_d(2))=1.}\tag{6.1}
$$
The bare D values, including when d is increased by 2, are 1 by
Old Lemma 7, so every prefix child avoids 1.
Also
$$
G(X_d(2,2))\ge2:\tag{6.2}
$$
the endpoint $X_d(2,1)$ is P by the odd-spike odd-total theorem,
and the last-1 decrement gives $S_2\diamond(d,1,0)$ of value 1
by Old Theorem 3. No exact value for $X_d(2,2)$ is assumed.

For $\widehat D_d(1)$ the complete suffix children are S2 melded with
$$
(d-1,1,2),\ (d,0,2),\ X_d(0,2),\ (d+1,2),\ (d,3),\ X_d(0,1).
$$
Every listed bare child except $X_d(0,2)$ is P and starts with EE,
as established symbolically in Old Lemma 7; these complete children
are P. The exceptional complete child is $X_d(2,2)$, of value at
least 2 by (6.2). Thus there is a zero option and no one option,
proving the first equality in (6.1). It follows in particular that
$$
G(\widehat{(d,1,3)})\ne1,
$$
since decrementing its last 3 reaches $\widehat D_d(1)$.

For $\widehat D_d(2)$ the complete suffix children are S2 melded with
$$
(d-1,1,1,2),\ (d,0,1,2),\ (d,1,0,2),\ X_d(0,3),
\ (d+1,1,2),\ (d,2,2),\ (d,1,3),\ X_d(0,2).
$$
The first six are P with initial EE by Old Lemma 7 and hence P
after S2. The last two avoid 1 by the preceding paragraph and
(6.2). Prefix children avoid 1 as already proved. Hence mex is 1.
These are symbolic base proofs for every odd d>=5, not table values.

## 7. The complete u=2 odd-spike theorem

**Theorem.** For every odd d>=5 and even n>=4,
$$
\boxed{G(X_d(2,n))=2.}\tag{7.1}
$$

**Proof.** Write this as $\widehat{X_d(0,n)}$ and induct on even n,
simultaneously for all odd d>=5. The zero suffix option is
$X_d(2,n-1)$, P by the odd-spike odd-total result. The one option
is $(1,1,d,1^{n-1},0)$, supplied by Old Theorem 3.

Every prefix child has a reply to bare $X_d(0,n)$ or
$X_{d+2}(0,n)$, both of SG 2 by Old Theorem 8 because n>=4.
All remaining suffix children are covered below. A hat is present
on the entire displayed suffix.

| Suffix child | Why its complete value after S2 is not 2 |
|---|---|
| $X_{d-1}(0,n)$ | (3.3), since d-1>=4 is even |
| $X_{d+1}(0,n-1)$ | (3.3), since n-1>=1 and d+1 is even |
| $(d,1^{n-1},0)$ | SG 1 by Old Theorem 3 |
| $(d,1^p,0,1)$ | Decrement d to reach $\widehat F_{d-1,1}(p)$ of value 2 |
| $(d,1^p,0,1^r)$, r>=2 | Decrement the penultimate tail 1 to reach $\widehat Z_d(p,r-2)$ of value 2 |
| $(d,1^p,2,1)$ | Decrement d to reach $\widehat E_{d-1}(p)$ of value 2 |
| $(d,1^p,2,1^r)$, r>=2 | Decrement the penultimate tail 1 to reach $\widehat J_d(p,r-2)$ of value 2 |
| $(d,1^{n-2},2)$, n=4 | It is $\widehat D_d(2)$ of value 1 by (6.1) |
| $(d,1^{n-2},2)$, n>=6 | Drop the final 2 to reach $X_d(2,n-2)$, of value 2 by induction |

For zero-gap children p+r=n-1; for double-spike children p+r=n-2.
All parameters in the replies are nonnegative. The two endpoint
and terminal-zero options were already included explicitly. Prefix
moves, suffix decrements, suffix merges, and the final deletion have
all been exhausted. Every child avoids 2 while 0 and 1 occur, so mex
is 2. The only recursive use of this theorem is at n-2>=4; n=4 uses
the independently proved symbolic D base. This completes the proof.

The threshold cannot simply be lowered to n=2: by (2.4), merging
the last two 1s in $X_d(2,2)$ gives $(1,1,d,2)$ of value 2. Hence
$$
G(X_d(2,2))\ne2\quad(d\ge5\text{ odd}),
$$
consistently with the original target excluding u+v=4.

## 8. Consequences for Q and the interface condition

Equation (3.3) has already proved the entire additional Q strip
$$
\boxed{G(Q(2,b))\ne2\quad\text{for every }b\ge1.}\tag{8.1}
$$
This even-spike consequence is stronger than merely using (7.1)
on odd b>=5. In particular, it also includes (a,b)=(2,3) directly,
without invoking the old finite total-five certificate.

Merging the last left 1 with the 4 in Q(3,b) reaches X5(2,b).
Therefore (7.1) gives
$$
\boxed{G(Q(3,b))\ne2\quad(b\ge4\text{ even}).}\tag{8.2}
$$
No assertion about Q(3,2) is inferred from this move: its resulting
X5(2,2) is explicitly not 2. The earlier total-five certificate
remains separate; no new finite enumeration is used here.

The initially targeted left-interface exclusion also has a complete
one-left-one proof. For every even c>=4 and every even v>=0,
$$
\boxed{G(X_c(1,v))\ne2.}\tag{8.3}
$$
If v=0, this is $I_c$ of value 3. If v=2, drop the final 1 to K_c
of value 2 by (2.1). If v>=4, merge the first 1 with c to reach
bare $X_{c+1}(0,v)$ of value 2 by Old Theorem 8.
Thus the X6(1,v) left-interface condition is closed at every even v.
The new theorem also gives
$$
G(X_c(3,v))\ne2\quad(c\ge4\text{ even},\ v\ge4\text{ even}),\tag{8.4}
$$
by merging its last left 1 into c, reaching $X_{c+1}(2,v)$.
This excludes an interface child for u=4, without proving the
whole u=4 parent.

## 9. Precise remaining scope and failed generalization

For the original target u,v nonnegative even and u+v>=6:

| Domain | SG-0 option | SG-1 option | Every child avoids SG 2 |
|---|---|---|---|
| u=0, v>=6 | Proved | Proved | Proved in Old |
| u=2, v>=4 | Proved | Proved | Proved here |
| u>=4, v>=2 | Proved | Proved in Old | Open in full |
| u>=6, v=0 | Proved | Open | Open in full |

For u>=4,v>=2 the first unclosed mex condition remains the full
no-SG-2 condition. Even though the u=4 left interface is now excluded
when v>=4, a necessary unclosed child already remains at the central
move:
$$
G(X_4(u,v))\ne2.
$$
For a concrete reply-based approach to that child, decrementing the
penultimate right 1 would require the new input
$$
G(1^u,4,1^q,0,1)=2
\quad(u\ge4\text{ even},\ q=v-2\ge0\text{ even}).\tag{9.1}
$$
Only u=0 and u=2 of this proposed input have been proved. Equation
(9.1) is a sufficient input for this chosen central-child reply,
not a necessary condition for X5 and not sufficient to settle all
other child types. At v=0 the earlier SG-1 witness obstruction
remains; no symmetry exchanging the two axes is used.

The proof deliberately does not assume arbitrary OAE prefixes
preserve positive SG values. An already proved counterexample to
such a general claim is the OAE prefix (4,0): the even row (2) has
SG 2, but its meld (4,0,2) is $B_4(0)$ of SG 1 by Old Lemma 6.1.
Even the old F proof's rectangle helper cannot always be carried
through S2. For even k>=2,
$$
S_2\diamond(2,0^k)\cong(k+1,0,1,1)
\longrightarrow(k+1,0,0,1)=F_{k+1,2}(0).
$$
The last value is 2 by Old Theorem 4, so the prefixed rectangle is
not of value 2, while its bare width-two odd-height rectangle is.
Sections 3--7 avoid this failed helper by using only even c>=4,k=1
and odd d>=5,k=2, whose bases were proved separately.

**Subsequent checkpoint:**
[CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md)
proves the required S4 prefix reply closure and the exact row values
G(1^4,c)=1/2 for odd/even c. It reduces the selected u=4,c=4 F target
in (9.1) to the single exclusion G(1^4,3,0,1)!=2, still unproved.
It also proves the old odd-rectangle helper G(1^4,d,0)=2 false for
odd d>=3; those values are at least 3. Thus no full u=4 X5 theorem
or general Q(4,b) exclusion is claimed at that checkpoint.

All new Q conclusions are exclusions of 2. General Q!=2 and exact
Q=3 remain open. PR #5 remains Draft; this proof makes no change to
its status, to other research modules, or to verification workflows.
