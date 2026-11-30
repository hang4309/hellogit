# Q module: proved positive-nimber auxiliary lemmas

**Parent checkpoint:** PR #5, commit
[7777355](https://github.com/hang4309/open-math-research/commit/77773553f16f4bfda2ee189e4e6a5b1687235205).

**Scope:** the Q module only. The results below supply actual positive
Grundy values and an unconditional boundary exclusion for Q. They do not
assert the full even-even X5 equality or exact Q=3. All arguments are
symbolic inductions; no new finite SG enumeration is used.

Write
$$
X_d(a,b)=(1^a,d,1^b),\qquad Q(a,b)=X_4(a,b),\qquad A=EN.
$$
Increment moves are: decrement a positive increment and trim leading
zeros; merge two adjacent increments; or delete the final increment.
A boundary-word move deletes one letter and then strips leading N's and
trailing E's. Meld is boundary-word concatenation, not disjunctive sum.

The P/N input is the already adopted complete automaton in
[Raghav, R07, Theorem 1](https://github.com/raghavs1729/Research-Math/blob/2fbe0ded702af68698f28916cbdf5a5f3521caef/2026-11-number-theory-q-series/07-other/conj-sweep/R07-crim.md).
Its accepting states are $\{0,1,2,4,10,14,16\}$.
We also use the already proved application of the source OAE/EAO
theorems: $X_d(a,b)$ is P when $d\ge3$ is odd and $a+b$ is odd.
OAE means that every odd-indexed row length and every odd-indexed
column height is even, with row indices counted from the top and
column indices from the left.

## 1. A P/N lemma for words with doubled ends

**Lemma 1.** If a canonical boundary word begins with EE and ends with
NN, it is P if and only if its length is even.

**Proof.** Reading EE from the start state gives state 2. The following
four-state set is closed under both letters:

| State | E | N |
|---|---:|---:|
| 2 | 4 | 5 |
| 4 | 2 | 8 |
| 5 | 8 | 2 |
| 8 | 5 | 5 |

At even prefix lengths the state lies in $\{2,8\}$; at odd prefix
lengths it lies in $\{4,5\}$. The final NN sends either 2 or 8 to
accepting state 2, and either 4 or 5 to rejecting state 5.
This proves the assertion for every middle word. $\square$

**Corollary 1.1.** An odd-length canonical word beginning with EEE
and ending with NNN has SG 1.

Every one-letter deletion preserves at least EE at the start and NN
at the end, involves no canonical trimming, and produces an even
length. Lemma 1 makes every option P. The option-value set is therefore
$\{0\}$, whose mex is 1.

## 2. A terminal-zero SG-1 lemma

For odd $d\ge3$ and odd $n\ge1$, define
$$
Y_d(n)=(d,1^n,0).
$$

**Lemma 2.**
$$
G(Y_d(n))=1,
$$
and in fact every option of $Y_d(n)$ is P. Every such option still
has a boundary word beginning with EE.

**Proof.** The word
$$
E^dN(EN)^nN
$$
has odd length, starts with at least EEE, and ends with exactly NN.
A deletion other than one of the last two N's leaves EE and NN at
the ends and changes the length to even, hence gives P by Lemma 1.
Deleting either of the last two N's gives the same position
$X_d(0,n)$, which is P by the established odd-spike, odd-total lemma.
There is no leading-zero or trailing-E trimming in any of these
moves. The first E-run retains length at least $d-1\ge2$.
All options have value zero, so the mex is 1. $\square$

## 3. Lifting this SG-1 suffix across an OAE prefix

The next result is restricted to a specified suffix. It is not a
claim that OAE melds preserve arbitrary Grundy values.

### 3.1 OAE words and their three possible automaton states

**Lemma 3.1.** An OAE canonical word is a concatenation of the tiles
$$
EE,\qquad NN,\qquad ENEN.
$$
Consequently, the automaton state after an OAE prefix belongs to
$\{0,2,10\}$, where state 0 includes the empty prefix.

**Proof.** An OAE partition has even row count $r$ and even width $c$,
by applying its defining conditions at index 1. At a prefix with $e$
letters E and $n$ letters N:

- The next N represents the row with top-to-bottom index $r-n$.
  When $n$ is odd, that row index is odd and $e$ must be even.
  Thus an N step is forbidden when both $e,n$ are odd.
- The next E represents column $e+1$, whose height is $r-n$.
  When $e$ is even, this is an odd column, requiring $n$ even.
  Thus an E step is forbidden when $e$ is even and $n$ is odd.

Starting at parity $(0,0)$, the first-return paths allowed by these
rules are exactly EE, NN, and ENEN. The entire word ends at $(0,0)$,
because $r,c$ are even, proving the tile decomposition.

The automaton acts on these tiles as follows:

| Tile | From 0 | From 2 | From 10 |
|---|---:|---:|---:|
| EE | 2 | 2 | 2 |
| NN | 0 | 2 | 10 |
| ENEN | 10 | 2 | 10 |

This proves the state claim. $\square$

All three states agree after reading EE:
$$
\delta^*(0,EE)=\delta^*(2,EE)=\delta^*(10,EE)=2.
$$
Thus an OAE prefix preserves the P/N status of every canonical suffix
beginning with EE.

### 3.2 Paired deletions in the whole OAE prefix

**Lemma 3.2.** Pair the rows of a nonempty OAE partition $\mu$ by
top-to-bottom indices $(1,2),(3,4),\ldots$. Removing either member and
then its partner leaves an OAE partition $\mu'$ after local
canonicalization. Before that canonicalization the local word is
$$
w(\mu')E^t,\qquad
t=\operatorname{width}(\mu)-\operatorname{width}(\mu'),
$$
with $t\ge0$ even.

Dually, pair columns by left-to-right indices
$(1,2),(3,4),\ldots$. Their paired deletion leaves a raw local word
$$
N^t w(\mu'),\qquad
t=\operatorname{height}(\mu)-\operatorname{height}(\mu'),
$$
where $\mu'$ is OAE and $t$ is even.

**Proof.** Row pairing is possible because the row count is even.
After a pair is removed, remaining row indices shift by zero or two;
odd-indexed rows retain their even lengths. An odd-indexed column
had even height $h$. It cannot contain exactly one of the paired
rows $(2j-1,2j)$, because that would require $h=2j-1$.
Its height therefore decreases by zero or two and remains even.
Discarding empty trailing columns does not reindex any retained
column. Thus $\mu'$ is OAE.

Deleting N's cannot create leading N's. The only local
canonicalization removes trailing E's, and the number removed is the
drop in width. Old and new widths are even, with empty width zero,
so $t$ is even. The column statement follows by conjugation, which
reverses the word and swaps E and N. $\square$

### 3.3 The SG-1 lifting theorem

**Theorem 3.** If $\mu$ is OAE, including the empty partition, then
$$
\boxed{
G\bigl(\mu\diamond Y_d(n)\bigr)=1
\quad(d\ge3\text{ odd},\ n\ge1\text{ odd}).
}
$$

**Proof.** Use strong induction on the total canonical-word length,
simultaneously over $\mu,d,n$.

If a move is made in the suffix $Y_d(n)$, Lemma 2 makes its resulting
suffix P with initial EE. Lemma 3.1 then makes the complete position
with prefix $\mu$ P as well. Such a move always exists, supplying a
zero option.

If a move is made in the prefix $\mu$, answer with its row or column
partner from Lemma 3.2.

- After a row pair, the raw prefix is $w(\mu')E^t$ with $t$ even.
  The extra E's join the first E-run of the suffix, producing
  $\mu'\diamond Y_{d+t}(n)$.
- After a column pair, the raw prefix is $N^t w(\mu')$.
  Since $\mu$ is the whole leftmost prefix, those N's are global
  leading N's and are trimmed. The result is
  $\mu'\diamond Y_d(n)$.

Both resulting positions belong to the theorem's class and are
strictly shorter. The row reply cannot have its partner N removed by
the first move's canonicalization. The column reply's partner E
also survives: the suffix still supplies an N to its right, so it
cannot be discarded as a trailing E. Leading-N trimming does not
remove E's. Thus these replies are legal in the whole position,
including when the prefix becomes empty.

By induction the reply has SG 1. Hence every prefix-move child has
an SG-1 option and cannot itself have SG 1. Suffix-move children have
SG 0. There is a zero option and no option of value 1, proving the
mex is 1. $\square$

**Corollary 3.1: the X5 one-witness for every positive even right side.**
An even staircase $S_u$ is OAE, and meld is concatenation. Therefore
$$
\boxed{
G(1^u,5,1^{v-1},0)=1
\quad(u\ge0\text{ even},\ v\ge2\text{ even}).
}
$$
Decrementing the last 1 of $X_5(u,v)$ reaches this position. Together
with its already proved zero endpoint option,
$$
G(X_5(u,v))\ge2
\quad(u\ge0\text{ even},\ v\ge2\text{ even}).
$$
This closes the one-witness condition without assuming $X_4=1$ or
any exact X3 value. It does not apply when $v=0$.

## 4. An exact SG-2 family with a zero block and a final 1

Define
$$
F_{d,k}(q)=(d,1^q,0^k,1).
$$

**Theorem 4.**
$$
\boxed{
G(F_{d,k}(q))=2
\quad(d\ge3,\ k\ge1,\ q\ge0,\ d+k\text{ odd}).
}
$$

### 4.1 Zero and one options for every parameter

Deleting the final 1 gives
$$
R=(d,1^q,0^k).
$$
It begins with EEE, ends with at least NN, and has even length
$d+k+1+2q$. Thus $G(R)=0$ by Lemma 1.

Decrementing the final 1 gives
$$
J=(d,1^q,0^{k+1}).
$$
It begins with EEE, ends with at least NNN, and has odd length
$d+k+2+2q$. Thus $G(J)=1$ by Corollary 1.1.

It remains to exclude SG 2 from every other option.

### 4.2 Elementary exact values used at the boundary

A single row of length $t$ has SG 1 for odd $t$ and SG 2 for positive
even $t$. This follows from its options empty and the row of length
$t-1$, with the length-one base value 1.

A two-row rectangle of odd width $t\ge3$ has SG 2: its row deletion
gives an odd row of value 1, and its column deletion gives an
even-width two-row rectangle, P by Lemma 1. These are its only two
distinct option types. By conjugation a width-two rectangle of odd
height at least three also has SG 2.

### 4.3 Base family q=0, by induction on d+k

For
$$
F_{d,k}(0)=(d,0^k,1),
$$
the only other option types besides $R,J$ are
$$
C=(d-1,0^k,1),\qquad Z=(d,0^{k-1},1).
$$
All merges involving a zero give Z. When $k=1$, interpret Z as
$(d,1)$.

For C:

- If $k=1$, then $d\ge4$ is even. Deleting C's final 1 reaches a
  two-row rectangle of odd width $d-1$, whose SG is 2.
- If $k\ge2$ and $d\ge4$, merge the first increment $d-1$ with its
  following zero. This reaches $F_{d-1,k-1}(0)$, which has parameter
  sum $d+k-2$, valid parameters, and SG 2 by induction.
- If $d=3$, then $k\ge2$ is even. Deleting C's final 1 reaches a
  width-two rectangle of odd height $k+1$, whose SG is 2.

For Z:

- If $k=1$, then $d$ is even. Deleting Z's final 1 reaches the
  even row $(d)$ of SG 2.
- If $k=2$, then $d$ is odd. Deleting Z's final 1 reaches a two-row
  rectangle of odd width $d$, of SG 2.
- If $k\ge3$, merge away another zero, reaching
  $F_{d,k-2}(0)$, of SG 2 by induction on $d+k$.

Thus both C and Z have a legal SG-2 option and are not SG 2.
The minimum allowed sum $d+k=5$ consists of $(d,k)=(3,2)$ or
$(4,1)$, and the elementary rectangle/row branches cover them
directly. This is a complete induction, not a finite-table base
assumption. Combining the exclusions with R and J proves
$G(F_{d,k}(0))=2$.

### 4.4 Induction on q

Fix valid $d,k$ and let $q\ge1$. Every option other than R and J has
a reply to the single previously proved position $F_{d,k}(q-1)$:

| First move from $F_{d,k}(q)$ | Reply giving $F_{d,k}(q-1)$ |
|---|---|
| Decrement $d$ to $d-1$ | Merge it with the first prefix 1 |
| Decrement a prefix 1 to zero | Merge the new zero with its successor; if adjacent to the old zero block, merge two zeros |
| Merge $d$ with the first prefix 1 | Decrement $d+1$ back to $d$ |
| Merge two prefix 1s to 2 | Decrement the new 2 to 1 |
| Merge involving the zero block, reducing its length from $k$ to $k-1$ | Decrement the last prefix 1 to zero, restoring the zero-block length and reducing the prefix-one count |

The last reply remains valid at $k=1$: the first move gives
$(d,1^{q+1})$, and decrementing its penultimate 1 gives
$(d,1^{q-1},0,1)$. The assumption $q\ge1$ ensures the required 1
exists. When $q=1$, it simply produces the already proved q=0 base.

This table exhausts every positive decrement, adjacent merge, and
final-increment deletion. All listed other children have an SG-2
option by the induction hypothesis, so none has SG 2.
Together with the zero and one options, mex gives 2. $\square$

## 5. An unconditional Q boundary result

**Corollary 5.1.** For every even $d\ge4$,
$$
\boxed{G(X_d(0,b))\ne2\quad(b\ge1).}
$$

If $b=1$, drop the final 1 to reach an even row of SG 2.
If $b\ge2$, decrement the penultimate 1:
$$
X_d(0,b)\longrightarrow
(d,1^{b-2},0,1)=F_{d,1}(b-2),
$$
which has SG 2 by Theorem 4. Thus the parent cannot have SG 2.

At $b=0$ the position is itself an even row and has SG 2, so the
range cannot be extended to zero.

Taking $d=4$ proves the actual Q statement
$$
\boxed{G(Q(0,b))\ne2\quad\text{for every }b\ge1.}
$$
In particular it covers every odd $b\ge5$ in the Q target.
This is unconditional; it does not use the even-even X5 conjecture.

Taking $d=4$ and $d=6$ also proves, for even $v\ge6$,
$$
G(X_4(0,v))\ne2,\qquad G(X_6(0,v-1))\ne2.
$$
These close the central and interface no-two branches of
$X_5(0,v)$. The remaining child types require separate arguments.

The axes must not be interchanged: conjugation of $X_d(a,b)$ is not
$X_d(b,a)$.

## 6. Closing the other boundary-child types

These auxiliary compositions are used only for the Q/X5 boundary
proof below. Their formulas are proved here; they do not import any
unproved statement from the earlier T/U/V research modules.

### 6.1 Two even-spike terminal families

For even $c\ge4$ and $q\ge0$, put
$$
B_c(q)=(c,1^q,0,2),\qquad
M_c(q)=(c,1^q,0,3).
$$

**Lemma 6.1.**
$$
G(B_c(q))=1,\qquad G(M_c(q))=2.
$$

For B, decrementing the final 2 reaches $F_{c,1}(q)$ of SG 2.
Every other option is P. Here is a direct automaton check, not a
bounded sweep. Write $B_j=E^jN$ and $A=EN$ for this paragraph.
For even $c$, $B_c(0)=5$; for odd $j\ge3$, $B_j(0)=8$.
The identities needed for the children are
$$
A(5)=5,\quad A:\{2,8\}\longleftrightarrow\{8,2\},\quad
N(5)=2,\quad N(2)=N(8)=5,
$$
$$
B_2(5)=2,\qquad B_2(2)=B_2(8)=5.
$$
Central decrement or the central interface merge produces an odd
initial spike; the later zero sends state 2 or 8 to 5, and terminal
$B_2$ sends it to 2. A decremented prefix 1 inserts an N; a merged
pair of prefix 1s inserts $B_2$. Either changes state 5 to 2, the
remaining A's stay within $\{2,8\}$, the original zero then gives 5,
and terminal $B_2$ gives 2. Removing the zero by merging gives
$(c,1^q,2)$, also ending in state 2; dropping the final 2 gives
$(c,1^q,0)$, again state 2. This exhausts the other options,
including the absent-prefix boundary $q=0$.
Thus B has option-value set $\{0,2\}$ and SG 1.

For M, dropping the final 3 gives P, while decrementing it gives B
of SG 1. If $q\ge1$, every other option has a reply to $M_c(q-1)$:

- Restore a decremented central $c$ by merging the first prefix 1.
- Merge away a newly decremented prefix 1's zero.
- Decrement a newly merged $c+1$ back to $c$, or a new 2 back to 1.
- If the old zero was merged away, decrement the last prefix 1
  in $(c,1^q,3)$.

For $q=0$, the only other children are $(c-1,0,3)$ and $(c,3)$.
Dropping their final 3 gives respectively a two-row odd-width
rectangle and an even row, both SG 2 by Section 4.2.
These children avoid 2. The q-induction now proves $G(M_c(q))=2$.

In particular,
$$
\boxed{G(c,1^p,3)\ne2\quad(c\ge4\text{ even},\ p\ge0).}
\tag{6.1}
$$
For $p=0$, drop the 3 to an even row; for $p>0$, decrement the last
prefix 1 to reach $M_c(p-1)$.

### 6.2 An even spike followed by a 2 and a final 1

For even $c\ge4$, let
$$
E_c(p)=(c,1^p,2,1),\qquad p\ge0.
$$

**Lemma 6.2.** $G(E_c(p))=2$ for every $p\ge0$.

Dropping the final 1 gives $(c,1^p,2)$, whose automaton state is 2,
hence P. Decrementing that final 1 gives $(c,1^p,2,0)$ of SG 1:
every deletion other than one of its last two N's preserves EE
and NN and produces even length; either exceptional deletion
returns the P position $(c,1^p,2)$.

For $p\ge1$, the central decrement, a prefix-1 decrement, a central
interface merge, a merge of two prefix 1s, or a merge of the last
prefix 1 with the 2 can each be answered by restoring the altered
increment or removing its new zero. The result is $E_c(p-1)$.
The remaining other options are:

- Decrement 2 to 1, giving $X_c(0,p+2)$, already proved not SG 2
  by Corollary 5.1.
- Merge 2 with the final 1, giving $(c,1^p,3)$, not SG 2 by (6.1).

At $p=0$, central decrement gives $(c-1,2,1)$. It has an SG-2
reply by dropping its final 1 to $(c-1,2)$. To check that value:
the latter position has two odd row lengths $c+1,c-1$; its two row
deletions give odd rows of SG 1, and its two column-deletion types
give P positions $(c-2,2)$ and $(c-1,1)$. Their automaton states
are both 2, or the latter follows from the odd-spike P lemma.
Thus its option-value set is $\{0,1\}$.

The additional $p=0$ interface merge gives $(c+2,1)$, already
excluded from SG 2 by Corollary 5.1. The other p=0 cases are the
same two exclusions above. This starts the p-induction and proves
the lemma.

### 6.3 Two zero gaps before the final 1

For odd $d\ge5$, define
$$
Z_d(p,q)=(d,1^p,0,1^q,0,1),\qquad p,q\ge0.
$$

**Lemma 6.3.** $G(Z_d(p,q))=2$ for all these parameters.

Dropping the final 1 gives an even-length word with initial EE
and terminal NN, hence SG 0. Decrementing the final 1 gives an
odd-length word with initial EEE and terminal NNN, hence SG 1.
Use strong induction on $L=p+q$ to exclude SG 2 for all other
children. At $L=0$, the position is $F_{d,2}(0)$.

For $L>0$, the complete repair list is:

| Other first-move type | SG-2 reply |
|---|---|
| Decrement $d$, with $p>0$ | Merge its first following 1, reaching $Z_d(p-1,q)$ |
| Decrement $d$, with $p=0$ | Merge its following zero, reaching $F_{d-1,1}(q)$ |
| Decrement an internal 1 | Merge away the new zero, reducing the corresponding one-count by one |
| Merge two adjacent 1s | Decrement the new 2 to 1, reducing that one-count by one |
| Merge $d$ with a following 1 | Decrement $d+1$ back to $d$, reaching $Z_d(p-1,q)$ |
| Merge away the first zero | From $(d,1^{p+q},0,1)$ decrement its last prefix 1, reaching $Z_d(L-1,0)$ |
| Merge away the second zero, with $q>0$ | From $(d,1^p,0,1^{q+1})$ decrement its penultimate tail 1, reaching $Z_d(p,q-1)$ |
| Merge away a zero when $q=0,p>0$ | Decrement the last prefix 1, reaching $Z_d(p-1,0)$ |

When a decremented internal 1 adjoins an old zero, merge the two
zeros; both displayed zero gaps, possibly adjacent, are retained.
For the second row, $d-1$ is even and at least 4, so Theorem 4
applies. Every other recursive reply has one-count $L-1$.
The list includes merging two adjacent zeros at $q=0$ and both
zero/positive interfaces. Hence all other children avoid 2,
proving the mex claim.

### 6.4 A 2-spike before a final zero and 1

For odd $d\ge5$, define
$$
J_d(p,s)=(d,1^p,2,1^s,0,1),\qquad p,s\ge0.
$$

**Lemma 6.4.** $G(J_d(p,s))=2$ for all these parameters.

The zero and one options are again obtained by dropping or
decrementing the final 1, using Lemma 1 and Corollary 1.1.
Use strong induction on $p+s$. The other-child replies are:

| Other first-move type | SG-2 reply |
|---|---|
| Decrement $d$, with $p>0$ | Merge its first following 1, reaching $J_d(p-1,s)$ |
| Decrement $d$, with $p=0$ | Merge $d-1$ with 2, reaching $F_{d+1,1}(s)$ |
| Decrement the distinguished 2 to 1 | In $(d,1^{p+s+1},0,1)$ decrement its last prefix 1, reaching $F_{d,2}(p+s)$ |
| Decrement another internal 1 | Merge away the new zero, reducing $p+s$ by one |
| Merge two 1s | Decrement the new 2 to 1, reducing $p+s$ by one |
| Merge a 1 with the distinguished 2 | Decrement the resulting 3 to 2, reducing $p+s$ by one |
| Merge $d$ with its first following 1, if $p>0$ | Decrement $d+1$ back to $d$, reaching $J_d(p-1,s)$ |
| Merge $d$ with 2, if $p=0$ | Decrement the new $d+2$, reaching $F_{d+1,1}(s)$ |
| Merge away the final zero, with $s>0$ | Decrement the penultimate tail 1, reaching $J_d(p,s-1)$ |
| Merge away the final zero, with $s=0$ | Decrement $d$ in $(d,1^p,2,1)$, reaching $E_{d-1}(p)$ |

All F and E targets are proved earlier. Since $d-1\ge4$ is even,
the final row is valid. At $p=s=0$, the applicable rows all use F
or E, so the same table supplies the base without an extra assumed
value. Every J target has smaller $p+s$. Thus no other child has
SG 2 and the induction closes.

## 7. The terminal-2 boundary base, proved without a table

For odd $d\ge5$, put
$$
D_d(t)=(d,1^t,2).
$$

**Lemma 7.** $G(D_d(1))=G(D_d(2))=1$.

First, $G(X_d(0,2))\ge2$: it has the P endpoint $X_d(0,1)$ and the
SG-1 option $Y_d(1)$ proved in Lemma 2.

The complete options of $D_d(1)=(d,1,2)$ are:

| Child | Proved information |
|---|---|
| $(d-1,1,2)$ | P |
| $(d,0,2)$ | P |
| $X_d(0,2)$ | SG at least 2 |
| $(d+1,2)$ | P |
| $(d,3)$ | P |
| $X_d(0,1)$ | P |

Each P entry ends in automaton state 2. For example, even initial
spikes give state 5 before the final $B_2$, which sends 5 to 2;
odd initial spikes give state 8, with $N B_2$ or $B_3$ again
sending it to 2. Therefore there is a zero option and no one
option, proving $G(D_d(1))=1$.

It follows that
$$
G(d,1,3)\ne1,
$$
because decrementing its final 3 reaches $D_d(1)$.

The complete options of $D_d(2)=(d,1,1,2)$ are:

| Child | Proved information |
|---|---|
| $(d-1,1,1,2)$ | P |
| $(d,0,1,2)$ | P |
| $(d,1,0,2)$ | P |
| $X_d(0,3)$ | P |
| $(d+1,1,2)$ | P |
| $(d,2,2)$ | P |
| $(d,1,3)$ | Not SG 1, by the preceding paragraph |
| $X_d(0,2)$ | SG at least 2 |

Again all P entries end in state 2 using the fixed transition
identities, and there is no SG-1 child. This proves
$G(D_d(2))=1$. These lists are symbolic in arbitrary odd $d\ge5$;
they are not a finite SG calculation or an extrapolation.

## 8. Exact X5 boundary equality and two proved Q strips

**Theorem 8.** For every odd $d\ge5$ and every even $n\ge4$,
$$
\boxed{G(X_d(0,n))=2.}
$$

**Proof.** The SG-0 endpoint and SG-1 terminal-zero option are
already proved. Induct on even $n$, simultaneously for all odd
$d\ge5$. The following list exhausts the other options of
$(d,1^n)$.

| Child type | Why its SG is not 2 |
|---|---|
| Central $X_{d-1}(0,n)$ | Corollary 5.1, since $d-1\ge4$ is even |
| Interface $X_{d+1}(0,n-1)$ | Corollary 5.1, since $d+1$ is even and $n-1\ge1$ |
| $(d,1^p,0)$, $p=n-1$ | Lemma 2 gives SG 1 |
| $(d,1^p,0,1)$ | Decrement $d$ to reach $F_{d-1,1}(p)$ of SG 2 |
| $(d,1^p,0,1^r)$, $r\ge2$ | Decrement the penultimate tail 1 to reach $Z_d(p,r-2)$ of SG 2 |
| $(d,1^p,2,1)$ | Decrement $d$ to reach $E_{d-1}(p)$ of SG 2 |
| $(d,1^p,2,1^r)$, $r\ge2$ | Decrement the penultimate tail 1 to reach $J_d(p,r-2)$ of SG 2 |
| $(d,1^{n-2},2)$ when $n=4$ | This is $D_d(2)$, of SG 1 by Lemma 7 |
| $(d,1^{n-2},2)$ when $n\ge6$ | Drop the final 2 to reach $X_d(0,n-2)$, of SG 2 by induction |

For zero-gap children $p+r=n-1$; for 2-spike children $p+r=n-2$.
All target parameters in the table are nonnegative. At $n=4$ the
terminal-2 row uses a proved infinite symbolic base, not a
tabulated exception. At larger n the only use of Theorem 8 is at
$n-2$. Thus every child avoids SG 2, and mex is 2. $\square$

Taking $d=5$ proves the requested X5 equality on its entire
$u=0$ boundary, with the stronger threshold $v\ge4$:
$$
\boxed{G(X_5(0,v))=2\quad(v\ge4\text{ even}).}
$$

Together with Corollary 5.1, this proves two infinite parts of
the original Q target:
$$
\boxed{
G(Q(0,b))\ne2\quad(b\ge1),
\qquad
G(Q(1,b))\ne2\quad(b\ge4\text{ even}).
}
$$
For the second statement, merge the left 1 with the central 4
to reach $X_5(0,b)$ of SG 2. In particular, both $a=0$ and $a=1$
strips are covered for every odd total at least five.

## 9. Remaining Q scope

The new proved results are exact positive-nimber lemmas, not
finite evidence:

- The even-even X5 one-witness is solved whenever $v\ge2$, by
  Corollary 3.1.
- The full X5 equality is solved for $u=0$, even $v\ge4$.
- Q is proved not to have value 2 on the two strips just stated.

**Subsequent proved progress:**
[CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md](CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md)
now proves $G(X_d(2,n))=2$ for odd $d\ge5$ and even $n\ge4$,
using separately proved restricted S2-prefix auxiliary lemmas.
It also proves $G(Q(2,b))\ne2$ for every $b\ge1$ and
$G(Q(3,b))\ne2$ for every even $b\ge4$.

Thus the remaining target domain is even $u\ge4,v\ge2$, where
zero and one witnesses are proved but the full no-SG-2 condition
is open, together with even $u\ge6,v=0$, where a one-witness is
still missing. Theorem 8 does not transfer automatically through
an arbitrary OAE prefix; the subsequent note treats S2 separately
and records why a general positive-value preservation claim fails.

General Q!=2 and exact Q=3 remain open. No exact Q=3 result follows
merely from excluding 2, and the axes are not interchangeable.

