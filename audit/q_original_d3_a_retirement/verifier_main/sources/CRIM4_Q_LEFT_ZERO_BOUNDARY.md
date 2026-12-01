# Q module: a failed left-zero reply and its remaining mex conditions

**Status update:** the proposed last-deletion reply remains rigorously
excluded. The later [internal-zero proof](CRIM4_Q_LEFT_ZERO_C_REPLY.md)
now establishes G(Z_d)!=2 for every odd d>=3. Sections 1--6 preserve
the preceding proof checkpoint; Section 7 records the resolution.
No SG recursion or parameter sweep is used.

**Proof inputs:** the Q notes at
[2bda035](https://github.com/hang4309/open-math-research/commit/2bda03505c880ad7cfcc0e0cf4c1bf97a17bdfbc),
together with the new
[Interface](CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md) and
[Support](CRIM4_Q_TERMINAL_TWO_SUPPORT.md) notes.
The old inputs are
[Old](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md),
[S2](CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md), and
[Four](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md).
All values refer to normal-play Sprague–Grundy values.

## 1. Scope and result

For odd d>=3 write
$$
 Z_d=(1,1,1,0,d,1,1),\qquad
 K_d=(1,1,1,0,d,1),\qquad
 M_d=(1,2,0,d,1).
$$
The proposed last-increment reply from Z_d is $Z_d\to K_d$.
This note proves
$$
 \boxed{G(M_d)=2,\qquad G(K_d)\ge3\quad(d\ge3\text{ odd}).}
\tag{1}
$$
Thus that proposed reply cannot supply SG 2, including at d=5.
This is a uniform failure certificate for the reply, not a proof or
refutation of $G(Z_d)\ne2$.

Section 6 narrows the possible SG-2 replies from Z_d to four explicit
children using existing independent lemmas. At that checkpoint their
values were unresolved. Section 7 links the subsequent proof of C_d^*=2.

## 2. A short odd-parameter SG-1 helper

Let
$$
 T_d=(3,0,d,1)\qquad(d\ge3\text{ odd}).
$$
Then
$$
 \boxed{G(T_d)=1.}
\tag{2}
$$
Its complete distinct options are
$$
 (2,0,d,1),\quad(3,0,d-1,1),\quad(3,0,d,0),\quad
 (3,d,1),\quad(3,0,d+1),\quad(3,0,d).
\tag{3}
$$
They are treated as follows:

| Child | Information excluding SG 1 |
|---|---|
| $(2,0,d,1)$ | P: the prefix (2,0) is OAE and the EE-initial suffix (d,1) is P |
| $(3,0,d-1,1)$ | SG 2 by Four I.4.1, since d-1>=2 is even |
| $(3,0,d,0)$ | Even-length protected-ends P |
| $(3,d,1)$ | Decrement its final 1 to $(3,d,0)$, SG 1 as justified below |
| $(3,0,d+1)$ | P by the established short row formula at even d+1 |
| $(3,0,d)$ | SG 3 by Four II.4 / III short-row formulas |

For $(3,d,0)$, all deletions except its last two Ns retain EE and NN
and make the boundary length even, hence give P. Either last-N deletion
gives $(3,d)$, also P for positive odd d. Thus every option is P and
$G(3,d,0)=1$.

The list (3) contains a zero option and no one option, proving (2).
This extends the isolated d=3 helper used in the four-left-one base proof;
it does not assume a general OAE positive-value preservation principle.

## 3. Complete mex proof that M_d has value 2

For odd d>=3, every distinct child of $M_d=(1,2,0,d,1)$ appears in
this table:

| Child | Information / legal SG-2 reply |
|---|---|
| $(2,0,d,1)$ | P, as in Section 2 |
| $(1,1,0,d,1)$ | Decrement its first 1 and trim to $(1,0,d,1)$, SG 2 by the terminal-support U_d formula |
| $(1,2,0,d-1,1)$ | Merge its first 1 and 2 to $(3,0,d-1,1)$, SG 2 by Four I.4.1 |
| $(1,2,0,d,0)$ | At least 3 by Four III.4, the old W_d witness family |
| $(3,0,d,1)$ | SG 1 by (2) |
| $(1,2,d,1)$ | Decrement its first 1 and trim to $(2,d,1)$, SG 2 by interface Section 2 for odd d |
| $(1,2,0,d+1)$ | Decrement its first 1 and trim to $(2,0,d+1)$, SG 2 by the existing even-parameter D-row formula |
| $(1,2,0,d)$ | P, by the fixed DFA chain below |

The first four are all positive-increment decrements. Merging the first
1 and 2 gives the fifth. Merging on either side of the internal zero
gives the sixth. Merging d with its final 1 gives the seventh. The final
deletion gives the eighth. Thus the option list is complete.

For the last P claim, the boundary prefix EN EEN N takes the existing
DFA to state 9. Every positive odd E-run takes 9 to 11, and the last N
takes 11 to accepting state 14. Hence $(1,2,0,d)$ is P for odd d.

There are options of values 0 and 1, and every option avoids SG 2.
Therefore
$$
 \boxed{G(1,2,0,d,1)=2\quad(d\ge3\text{ odd}).}
\tag{4}
$$
The central predecessor in the table is not assumed to have a particular
value: its explicit SG-2 reply excludes 2. No induction on M_d is used.

## 4. The proposed reply K_d is at least 3

For odd d>=3, K_d has the following explicit 0,1,2 options:

| Move | Child | Value |
|---|---|---:|
| Decrement final 1 | $(1,1,1,0,d,0)$ | 0 |
| Merge away the zero | $(1,1,1,d,1)$ | 1 by the interface E_d theorem |
| Merge the second and third left 1s | $(1,2,0,d,1)=M_d$ | 2 by (4) |

For the zero assertion, $(EN)^3N$ takes the fixed DFA to state 7.
An odd E-run takes 7 to 8, and the final NN takes 8 through 5 to accepting
state 2. Thus the asserted child is P.

Consequently
$$
 \boxed{G(K_d)\ge3\quad(d\ge3\text{ odd}).}
\tag{5}
$$
The last-deletion reply $Z_d\to K_d$ therefore fails. In particular,
viewing K_d as S2 meld $(1,0,d,1)$ does not justify a value-2 lift:
the bare suffix has value 2, but raising its first increment by 2 gives
$(3,0,d,1)=T_d$, whose value is 1 by (2).

## 5. A recalled independent prefix lemma for the boundary table

The boundary table uses the following independent prefix value
$$
 G(1,1,0,0,d,2)=2\qquad(d\ge3\text{ odd}).
\tag{6}
$$
For completeness, its short dependency argument is included here so the
remaining-child classification does not rely on Z_d or its exclusion.

Let P=(1,1,0,0), W=(d,2). The paired-prefix contractions from Four I.1
have targets bare W, S2 meld W, or (2,0) meld W, all of value 2:
these are S2 Section 2.4 and terminal-support Section 4. Hence all prefix
children avoid 2. The two decrement suffix children are P by OAE-prefix
preservation of the EE-initial P suffixes $(d-1,2)$ and $(d,1)$.
The other two suffix children are $P\diamond(d+2)$ and
$P\diamond(d)$, both SG 1 by Four I.6's odd-row formula.
This gives 0 and 1 and excludes 2, establishing (6) independently.

## 6. Exact remaining boundary for Z_d itself

Here d>=3 is odd. The complete distinct child list of
$Z_d=(1,1,1,0,d,1,1)$ is as follows.

| Label | Child | Current information |
|---|---|---|
| A_d | $(1,1,0,d,1,1)$ | SG-2 status unresolved here |
| B_d | $(1,0,1,0,d,1,1)$ | SG-2 status unresolved here |
| — | $(1,1,0,0,d,1,1)$ | Not SG 2: merge its final two 1s to the SG-2 position (6) |
| — | $(1,1,1,0,d-1,1,1)$ | P |
| C_d^* | $(1,1,1,0,d,0,1)$ | SG-2 status unresolved here |
| — | $(1,1,1,0,d,1,0)$ | P |
| D_d^* | $(2,1,0,d,1,1)$ | SG-2 status unresolved here |
| — | $(1,2,0,d,1,1)$ | Not SG 2: drop final 1 to M_d, of value 2 by (4) |
| — | $(1,1,1,d,1,1)$ | Odd-spike, odd-outer-total P |
| — | $(1,1,1,0,d+1,1)$ | Not SG 2: merge away its zero to E_(d+1), SG 2 by the interface theorem |
| — | $(1,1,1,0,d,2)$ | Not SG 2: decrement its third left 1 to the SG-2 position (6) |
| — | $K_d=(1,1,1,0,d,1)$ | At least 3 by (5) |

The first six rows are the six positive-increment decrements. The next
five are the distinct adjacent merges: the two edges incident to the
internal zero give the same odd-spike position. The last row is the
final-increment deletion.

The two additional P claims follow directly from the same fixed DFA.
After $(EN)^3N$, the state is 7. In the central-decrement child,
the positive even E-run $E^{d-1}$ takes 7 to 5, its following N gives
2, and (EN)^2 returns to 2. In the last-tail-decrement child, the odd
E-run takes 7 to 8, and the following N EN N gives
$8\to5\to5\to2$. Thus both end in accepting state 2.

Define the four-child set
$$
 \mathcal U_d=\{A_d,B_d,C_d^*,D_d^*\},
$$
and let $\mathcal O_d$ be the full twelve-child option set above.
The exact conclusions presently justified are:

1. Every option outside $\mathcal U_d$ is known not to have value 2.
2. A zero option of Z_d is known.
3. Therefore the existence of a one-move SG-2 reply from Z_d is equivalent to
   $$
   \exists Y\in\mathcal U_d:\ G(Y)=2.
   \tag{7}
   $$
4. The full mex boundary is
   $$
   G(Z_d)=2
   \quad\Longleftrightarrow\quad
   \bigl[\exists Y\in\mathcal O_d:\ G(Y)=1\bigr]
   \ \land\
   \bigl[\forall Y\in\mathcal U_d:\ G(Y)\ne2\bigr].
   \tag{8}
   $$
   Equivalently,
   $$
   G(Z_d)\ne2
   \quad\Longleftrightarrow\quad
   \bigl[\forall Y\in\mathcal O_d:\ G(Y)\ne1\bigr]
   \ \lor\
   \bigl[\exists Y\in\mathcal U_d:\ G(Y)=2\bigr].
   \tag{9}
   $$

No exact value for the four unresolved children is claimed. In particular,
(7) must not be called unconditionally equivalent to $G(Z_d)\ne2$:
the latter could also follow from absence of an SG-1 option. That separate
no-one condition is not proved here either.

This note establishes the failed-reply certificate (4)--(5) and the
explicit boundary (7)--(9). The selected outstanding statement remains
$G(1,1,1,0,5,1,1)\ne2$, and more generally the same exclusion at odd d>=3.

## 7. Subsequent resolution by the internal-zero reply

Sections 1--6 record the preceding checkpoint; their failed-reply
certificate and complete option table remain valid. The later
[internal-zero reply proof](CRIM4_Q_LEFT_ZERO_C_REPLY.md) now establishes
$$
G(C_d^*)=G(1,1,1,0,d,0,1)=2
\qquad(d\ge3\text{ odd}).
$$
The penultimate-1 decrement Z_d -> C_d^* is therefore a legal SG-2
reply, proving G(Z_d)!=2, in particular at d=5.

This supplies the second disjunct of (9). It neither requires an
SG-1 option of Z_d nor proves an exact value for Z_d. The other three
members of the former unresolved set U_d are not assigned values here.
K_d remains at least 3, so the failed last-deletion reply is unchanged.

The new proof uses only the already-established lower bound for K_d
from Section 4, as fixed at input commit 515f55d; it does not use
this later resolution as an input. The proof dependency is acyclic.
At that checkpoint, three child exclusions remained at X5(4,2).
They are now closed by the separate terminal-reply proofs: see
[Q Section 17](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#17-the-four-left-one-v4-theorem-is-closed-30-november-2026)
for the d=3 endpoint of v=2 and the completed v=4 theorem
G(X_d(4,4))=2 for odd d>=5. The next selected parent is X5(4,6).
