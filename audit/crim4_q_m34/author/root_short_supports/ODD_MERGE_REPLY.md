# Author contribution: the remaining short merge reply

Fixed accepted input: `9b1535a18da79a7b65d1c0bd6d3033e035957f87`.
This is mathematical author material requiring independent review.

Let

$$R_d=(2,2,d),\qquad P_d=(3,2,d,1),\qquad d\ge1\text{ odd},$$

and let $F=(5,0,1)$. We prove $G(R_d)=G(F)=G(P_d)=1$.
Consequently the required child $(1,2,2,d,1)$, for odd $d\ge3$,
has the single legal reply M12 to $P_d$ and cannot have SG 1.

## 1. Exact accepted contracts

- **S2:** `research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md`.
  Section 2.1 proves $G(c,0)=2$ for positive odd $c$, and
  $G(c,1)=0$ for positive odd $c$. Section 2.2 proves
  $G(2,c)=3$ for positive odd $c$ and $G(1,1,c)=1$ for positive
  odd $c$; the even/odd row formula includes $c=1$.
- **Four:** `research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`.
  Part I, Section 3 proves $G(4,c)=3$ for every positive odd $c$
  as an elementary two-row mex. Part III, Section 3 proves
  $G(1,2,c)=2$ for positive odd $c$ and $=1$ for positive even
  $c$, with the explicit actual base $G(1,2,0)=1$.
- **Old:** `research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`.
  Lemma 1 is the protected EE/NN even-length zero theorem.
  Lemma 2 gives $G(5,1,0)=1$ (parameters 5 and 1).
  Theorem 4 gives $G(4,0,1)=2$, with $(d,k,q)=(4,1,0)$.
- **Bare:** `research/CRIM4_Q_FIVE_LEFT_ZERO_M45_SUPPORT.md`,
  Section 2, proves $G(3,e,0)=G(5,e,0)=1$ for every odd $e\ge3$.
  Together with Old Lemma 2 at $e=1$ for the first coordinate 5,
  this gives precisely the $G(5,d,0)=1$ calls below, including $d=1$.
- P/N statements use only the accepted 17-state DFA literal data in
  `research/crim4_family_automaton_check.py`. Composition operations
  use `research/CRIM4_COMPOSITION_GAME.md`, Sections 1-2.

No claim about an unproved A-interface, M34, or arbitrary suffix lift
is an input to these contracts.

## 2. The six-child direct mex for R_d

All three coordinates are positive. The three decrements, two merges
and final deletion give exactly six distinct children throughout the
odd domain $d\ge1$:

| Move | Child | Exclusion of value one |
|---|---|---|
| D1 | $(1,2,d)$ | SG 2 by Four III.3 |
| D2 | $(2,1,d)$ | D1 reaches $(1,1,d)$ of SG 1 by S2 2.2 |
| D3 | $(2,2,d-1)$ | D1 reaches $(1,2,d-1)$ of SG 1 by Four III.3, including its explicit $d-1=0$ base |
| M12 | $(4,d)$ | SG 3 by Four I.3 |
| M23 | $(2,d+2)$ | SG 3 by S2 2.2 |
| drop | $(2,2)$ | P, DFA state 2 |

The length-three children are distinguished by initial 1, middle 1,
or the unchanged initial pair $(2,2)$ with the decreased final
coordinate. Among the length-two children, the first has initial 4;
the other two end in $d+2\ge3$ and 2. Thus no additional collision
occurs, including at $d=1$.

The final row supplies zero. Each other row is an exact old value
different from one or has the displayed legal SG-1 option. Hence
$G(R_d)=1$ directly, without induction or a larger candidate's value.

## 3. The actual four-child base support F

For $F=(5,0,1)$, the middle coordinate has no decrement. The five
legal operations have four distinct children:

| Move(s) | Child | Exact value |
|---|---|---|
| D1 | $(4,0,1)$ | 2 by Old Theorem 4 at $(4,1,0)$ |
| D3 | $(5,0,0)$ | 0 by Old Lemma 1: length 8, initial EE, terminal NN |
| M12, M23 | $(5,1)$ | 0 by S2 2.1 at odd parameter 5 |
| drop | $(5,0)$ | 2 by the S2 2.1 rectangle formula |

Only the two merges coincide; all other children have different
lengths or coordinate lists. The option-value set is exactly
$\{0,2\}$, and $G(F)=1$.

## 4. Complete odd induction for P_d

All four coordinates of $P_d$ are positive for every odd $d\ge1$.
There are exactly eight different children:

| Move | Child | Exclusion of value one |
|---|---|---|
| D1 | $(2,2,d,1)$ | P, state 2 |
| D2 | $(3,1,d,1)$ | P, state 2 |
| D3 | $(3,2,d-1,1)$ | At $d=1$, M12 reaches $F$; at odd $d\ge3$, D3 reaches $P_{d-2}$ |
| D4 | $(3,2,d,0)$ | P, state 2 |
| M12 | $(5,d,1)$ | D3 reaches $(5,d,0)=1$: Old at $d=1$, Bare at odd $d\ge3$ |
| M23 | $(3,d+2,1)$ | D3 reaches $(3,d+2,0)=1$ by Bare, since $d+2\ge3$ is odd |
| M34 | $(3,2,d+1)$ | P, state 2 |
| drop | $(3,2,d)$ | D1 reaches $R_d=1$ from Section 2 |

At $d=1$, the D3 child is the actual tuple $(3,2,0,1)$; its
first merge yields $(5,0,1)=F$. This is not a call to a negative
or zero odd-spike parameter. The other three positive replies are
already established at their displayed endpoints. Thus all eight
children avoid one and four supply zero, proving $G(P_1)=1$.

For odd $d\ge3$, the D3 child has positive third coordinate
$d-1\ge2$. Its D3 reply reaches $(3,2,d-2,1)=P_{d-2}$, with
$d-2\ge1$ odd. Induction on $(d-1)/2$, using the actual base just
proved, therefore establishes $G(P_d)=1$ for the whole odd domain.
In particular $P_3$ uses $P_1$, not a theorem restricted to
even parameters at least four.

The four length-four children differ by first coordinate 2, second
coordinate 1, decreased third coordinate, or final zero. The
length-three children have first coordinate 5, second coordinate
$d+2\ge3$, or the pair $(3,2)$ followed by $d+1$ and $d$.
These descriptions separate all pairs throughout $d\ge1$ odd.

## 5. Full-domain DFA certificates

For a tuple with one affine coordinate $d+b$, write its word as
$uE^{d+b}v$, where $u$ is the fixed prefix before that coordinate
and $v$ begins with its following N. In the table below $q$ is
the state after $u$, $s=\delta(q,E^{1+b})$, and each displayed
$s$ satisfies $\delta(s,EE)=s$. Since $d=1+2h$, these identities
prove the final state for every $h\ge0$, with no parameter sample.

| Family row | $q$ | $b$ | $s$ | $v$ | Final state |
|---|---:|---:|---:|---|---:|
| R D1 | 12 | 0 | 15 | N | 12 |
| R D2 | 5 | 0 | 8 | N | 5 |
| R D3 | 2 | -1 | 2 | N | 5 |
| R M12 | 5 | 0 | 8 | N | 5 |
| R M23 | 5 | 2 | 8 | N | 5 |
| P D1 | 2 | 0 | 4 | NEN | 2 |
| P D2 | 2 | 0 | 4 | NEN | 2 |
| P D3 | 5 | -1 | 5 | NEN | 8 |
| P D4 | 5 | 0 | 8 | NN | 2 |
| P M12 | 8 | 0 | 5 | NEN | 8 |
| P M23 | 8 | 2 | 5 | NEN | 8 |
| P M34 | 5 | 1 | 5 | N | 2 |
| P drop | 5 | 0 | 8 | N | 5 |

The fixed R drop word ends in accepting state 2. The four distinct
F children have final states 8, 2, 2 and 5 respectively. Hence
the P/N annotations and all non-P labels in the complete tables
agree with the adopted DFA. P/N data supply only zero information;
the positive values and exclusions are justified separately above.

## 6. The literal reply needed by the short M34 interface

For every odd $d\ge3$, the adjacent first coordinates of
$(1,2,2,d,1)$ merge as

$$ (1,2,2,d,1)\xrightarrow{M12}(3,2,d,1)=P_d. $$

The target has SG 1 by Section 4. Therefore the child on the left
cannot have SG 1. Dependencies proceed only from accepted sources
to R and F, then to the actual P base and odd induction, then this
one-step exclusion. None points back to the A-interface or original M34.

Only these explicitly named one-step tables, specified replies,
exact affine collision identities and DFA seed/EE identities are
checked. No SG evaluator, game-tree expansion, parameter scan,
old mathematical program, test/certificate rerun or CI is used.
