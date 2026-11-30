# Q: exact conditional reduction for the third-decrement witness

**Updated checkpoint:** the [even-row theorem](CRIM4_Q_SIX_LEFT_EVEN_ROW.md)
provides X4(6,0)=1 directly. Its necessary V helper also gives V6=1
and hence B6>=3, settling U6(5) of this route. The other five Y5
conditions remain open, but this route is no longer required for the
parent's one-witness. The conditional theorem below remains valid.

**Status:** independently reviewed conditional reduction only; no SG-1 witness is proved.
This object uses only accepted source blobs at commit
`223f5a5a4ff4dbba708f4b3ad8f09a4ca261e899`. It does not use the current
central-candidate work, the new short-endpoint work, or another author's
unreviewed mathematical claims.

## 1. Statement and precise remaining obligations

For every odd integer $d\ge3$, put

$$Y_d=(1,1,0,1,1,1,d).$$

Define its following six children:

$$
\begin{aligned}
U_1(d)&=(1,0,0,1,1,1,d),\\
U_2(d)&=(1,1,0,0,1,1,d),\\
U_3(d)&=(1,1,0,1,0,1,d),\\
U_4(d)&=(1,1,0,1,1,1,d-1),\\
U_5(d)&=(1,1,0,2,1,d),\\
U_6(d)&=(1,1,0,1,1,d+1).
\end{aligned}
$$

Then the exact remaining test for this candidate is

$$
\boxed{G(Y_d)=1\quad\Longleftrightarrow\quad
G(U_i(d))\ne1\text{ for all }1\le i\le6.}
\tag{1}
$$

Moreover, if at least one of these six children has SG 1, then
$G(Y_d)\ge3$. In particular $G(Y_d)$ cannot be 0 or 2. No assertion
about which side of (1) holds is made, including at $d=5$.

For the selected parent $X_5(6,0)=(1^6,5)$, decrementing its third
increment reaches $Y_5$. Thus six concrete exclusions, obtained by
putting $d=5$ in (1), are necessary and sufficient for this particular
child to provide the parent's missing SG-1 witness. The statement
does not exclude or settle other witness candidates.

## 2. Complete immediate-child table

Indices refer to the seven increments of $Y_d$. Write $D_i$ for
decrementing positive increment $i$, $M_{i,i+1}$ for merging adjacent
increments, and `drop` for deleting the last increment. Leading zeros
are trimmed exactly as required by the composition encoding.

There are six decrement types, six merge types, and one final-deletion
type. These 13 composition operations give exactly 12 distinct
children. The only duplicate is $M_{2,3}=M_{3,4}$; no additional
collision occurs anywhere in the domain $d\ge3$ odd.

| Operation(s) | Child | Fixed DFA final state | Established information relevant to SG 1 |
|---|---|---:|---|
| $D_1$ | $(1,0,1,1,1,d)$ | 5 | Has a legal reply to $(1^4,d)$ of SG 1; hence not SG 1 |
| $D_2$ | $(1,0,0,1,1,1,d)$ | 8 | **OPEN:** $G(U_1(d))\ne1$ |
| $D_4$ | $(1,1,0,0,1,1,d)$ | 8 | **OPEN:** $G(U_2(d))\ne1$ |
| $D_5$ | $(1,1,0,1,0,1,d)$ | 9 | **OPEN:** $G(U_3(d))\ne1$ |
| $D_6$ | $(1,1,0,1,1,0,d)$ | 14 | SG 0 |
| $D_7$ | $(1,1,0,1,1,1,d-1)$ | 9 | **OPEN:** $G(U_4(d))\ne1$ |
| $M_{1,2}$ | $(2,0,1,1,1,d)$ | 2 | SG 0 |
| $M_{2,3},M_{3,4}$ | $(1,1,1,1,1,d)$ | 14 | SG 0 |
| $M_{4,5}$ | $(1,1,0,2,1,d)$ | 9 | **OPEN:** $G(U_5(d))\ne1$ |
| $M_{5,6}$ | $(1,1,0,1,2,d)$ | 14 | SG 0 |
| $M_{6,7}$ | $(1,1,0,1,1,d+1)$ | 9 | **OPEN:** $G(U_6(d))\ne1$ |
| `drop` | $(1,1,0,1,1,1)$ | 12 | SG 2 by conjugation and the fixed interface theorem |

There is no $D_3$, since the third increment is zero. The even terminal
parameters in $D_7$ and $M_{6,7}$ are respectively $d-1\ge2$ and
$d+1\ge4$. Their rejecting DFA state supplies no positive SG value.

## 3. The two fixed positive-value inputs

The $D_1$ child has the literal legal merge

$$
(1,0,1,1,1,d)\longrightarrow(1,1,1,1,d).
$$

The fixed **Four**, Part II statement, proves
$G(1,1,1,1,c)=1$ for every positive odd $c$. Here $c=d\ge3$ satisfies
that domain. An option of SG 1 prevents the $D_1$ child from having
SG 1. No exact positive value for the $D_1$ child is needed.

The fixed drop child $(1,1,0,1,1,1)$ is conjugate to
$(1,1,1,2,1)$. For example, its row lengths from bottom to top are
$(1,2,2,3,4,5)$, whose conjugate has bottom-to-top row lengths
$(1,2,3,5,6)$ and therefore increments $(1,1,1,2,1)$.
The fixed **Interface**, equation (1), proves
$G(1,1,1,c,1)=2$ for every positive even $c$; applying it at $c=2$
and using conjugation invariance gives the claimed SG 2.

These inputs both have their full source-domain checks above. Neither
is a numerical lookup or an inference from DFA rejection.

## 4. Exact all-parameter zero checks and mex conclusion

Use the accepted 17-state P/N automaton with initial state 0,
transition columns ordered $(E,N)$, and accepting states
$\{0,1,2,4,10,14,16\}$:

```text
((1,0),(2,3),(4,5),(6,7),(2,8),(8,2),(9,10),(8,3),(5,5),
 (11,12),(1,13),(9,14),(15,9),(15,10),(16,12),(12,12),(14,9))
```

Each increment tuple $(c_1,\ldots,c_r)$ is read as the canonical word
$E^{c_1}N\cdots E^{c_r}N$. Write $d=3+2h$ with arbitrary integer
$h\ge0$. Each child in the table contains at most one variable block.
The [audit](../audit/CRIM4_Q_SIX_LEFT_BOUNDARY_REVIEW.md) records two
independent implementations: the fresh Verifier follows the finite orbit of
$EE$ after the fixed initial part of that block, while the Reviewer uses an
equivalent global transition-function identity. Both compute its exact set of
possible states for all $h\ge0$, without sampling parameters or
assuming independence between repeated occurrences of a parameter.
Every row's resulting set is the singleton displayed in the table.

The fixed DFA theorem therefore gives the four asserted SG-0
children. It is used only for zero/nonzero status. The checker also
enumerates only the immediate composition operations, compares them
with the displayed symbolic list, and solves affine equalities to
exclude parameter-dependent collisions. It is not an SG evaluator
and does not traverse any game tree.

The complete option set now contains 0, contains 2, and has only the
six listed unresolved opportunities to contain 1. If all six avoid
1, the mex is exactly 1. If one equals 1, the option set contains
$\{0,1,2\}$, so the mex is at least 3. This proves (1) and the
additional claim.

## 5. Fixed sources and artifact scope

Every source below is read from the exact commit stated at the top,
not from a moving branch. The checker binds these SHA-256 hashes:

| Fixed source path | SHA-256 | Use |
|---|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` | Sections 1–2: encoding, leading-zero normalization, all legal operation types |
| `research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` | Part II statement: $(1^4,d)$ has SG 1 for positive odd $d$ |
| `research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md` | `39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126` | Equation (1), $c=2$: $(1,1,1,2,1)$ has SG 2 |
| `research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md` | `95923c94eec4b12ee0b6699c8e36f939c32d91bf173b136dc2b846e79d1343e6` | Accepted use of the exact P/N DFA, with the fixed R07 Theorem 1 source |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` | Literal transition table only; old program is neither imported nor executed |

The separate Reviewer and fresh-context Verifier each read the fixed
source statements and executed their own new checks; the
[audit](../audit/CRIM4_Q_SIX_LEFT_BOUNDARY_REVIEW.md) preserves that evidence
and the unchanged author draft. These checks do not prove a missing no-one
obligation or turn this conditional reduction into a completed witness.
No SG recursion, game-tree expansion, parameter sweep, old test/certificate
execution, CI run, or broad auxiliary classification is used.

At d=5, the U6 child has the further
[B6 conditional reduction](CRIM4_Q_SIX_LEFT_B6_REDUCTION.md); its remaining
position is not assigned a value here.
