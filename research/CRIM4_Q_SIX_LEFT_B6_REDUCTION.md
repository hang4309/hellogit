# Q: the immediate B6 child reduces to one new obligation

**Updated checkpoint:** the [even-row proof](CRIM4_Q_SIX_LEFT_EVEN_ROW.md)
now proves V=(2,0,1,1,6)=1 through its necessary even-row helper, so
the conditional theorem below gives B6>=3. This closes U6 of the
older direct-D3 route only. X4(6,0)=1 already supplies the parent's
one-witness; the current six no-two obligations are in Q Section 20.
The following text preserves the original conditional checkpoint.

**Status:** independently reviewed conditional supplement; no positive SG value
is assigned to the open candidate. Sources are fixed at commit
`223f5a5a4ff4dbba708f4b3ad8f09a4ca261e899`.

This object is separate from the [frozen D3 draft](../audit/crim4_q_six_left_boundary/frozen/d3_author.md), SHA-256
`a758a75a5ba8894ee8f73f0480b902773afec5db73399dfdae6326063d17e058`.
No changes to that object, and no inspection of moves from the
unresolved position V below, are part of this supplement.

## 1. Exact statement

Put

$$B_6=(1,1,0,1,1,6),\qquad V=(2,0,1,1,6).$$

Then

$$\boxed{G(B_6)=1\quad\Longleftrightarrow\quad G(V)\ne1.}\tag{1}$$

If instead $G(V)=1$, then $G(B_6)\ge3$. The value or exclusion
$G(V)\ne1$ is **OPEN**. The purpose of this supplement is to isolate
that exact next obligation, not to assume or resolve it.

## 2. Complete immediate-child table and fixed replies

Indices refer to the six increments of $B_6$. As in the composition
encoding, $D_i$ decreases increment $i$, $M_{i,i+1}$ merges the
indicated adjacent increments, and `drop` removes the final increment.
There are five positive decrement types, five merge types and one
drop: 11 composition operations, giving the following 10 distinct
children. Only $M_{2,3}$ and $M_{3,4}$ duplicate a child.

All citations to **Four** in this table mean the fixed
`research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` source.

| Operation(s) | Child | DFA state | Fixed information or literal reply |
|---|---|---:|---|
| $D_1$ | $(1,0,1,1,6)$ | 2 | SG 0 by the fixed DFA |
| $D_2$ | $(1,0,0,1,1,6)$ | 12 | Merge its last $1+6$ to $(1,0,0,1,7)$ of SG 1: Four II.2, (2.2) |
| $D_4$ | $(1,1,0,0,1,6)$ | 12 | Merge its last $1+6$ to $(1,1,0,0,7)$ of SG 1: Four II, (0.1) |
| $D_5$ | $(1,1,0,1,0,6)$ | 12 | Merge its fourth and fifth increments $1+0$ to $(1,1,0,1,6)$ of SG 1: Four II.2, (2.1) |
| $D_6$ | $(1,1,0,1,1,5)$ | 12 | Merge its second and third increments $1+0$ to $(1^4,5)$ of SG 1: Four II statement |
| $M_{1,2}$ | $V=(2,0,1,1,6)$ | 5 | **OPEN:** $G(V)\ne1$ |
| $M_{2,3},M_{3,4}$ | $(1^4,6)$ | 5 | SG 2: Four II statement |
| $M_{4,5}$ | $(1,1,0,2,6)$ | 12 | Decrement its fourth increment $2$ to $(1,1,0,1,6)$ of SG 1: Four II.2, (2.1) |
| $M_{5,6}$ | $(1,1,0,1,7)$ | 12 | Decrement its fourth increment $1$ to $(1,1,0,0,7)$ of SG 1: Four II, (0.1) |
| `drop` | $(1,1,0,1,1)$ | 12 | Conjugate to $(1,1,2,1)$, an internal row child of $S_5$ with SG at least 3: Four II.1 |

Every listed reply is one legal composition move. The six replies
shown have SG 1, so the corresponding children cannot have SG 1.
The three other resolved rows have respectively SG 0, SG 2 and
SG at least 3. The only unclassified no-one obligation is V.

The exact source domains are:

| Used fixed family | Fixed domain and value | Parameter here |
|---|---|---|
| $H_c=(1,0,0,1,c)$, Four II.2, (2.2) | Positive odd $c$ gives SG 1 | $c=7$ |
| $C_c=(1,1,0,0,c)$, Four II, (0.1) | Positive odd $c$ gives SG 1 | $c=7$ |
| $Z_c=(1,1,0,1,c)$, Four II.2, (2.1) | Even $c\ge2$ gives SG 1 | $c=6$ |
| $A_c=(1,1,1,1,c)$, Four II statement | Positive odd $c$ gives SG 1; positive even $c$ gives SG 2 | $c=5$ and $c=6$ |
| $(1,1,2,1)$, Four II.1 | The displayed internal $S_5$ row child has SG-0, SG-1 and SG-2 options | The fixed position itself |

For the final row, the bottom-to-top row lengths of the drop child
are $(1,2,2,3,4)$. Its conjugate has bottom-to-top row lengths
$(1,2,4,5)$, hence increments $(1,1,2,1)$. Conjugation invariance
therefore applies exactly, without an additional auxiliary formula.

The DFA states are obtained by reading
$E^{c_1}N\cdots E^{c_r}N$ in the accepted fixed automaton, whose
accepting states are $\{0,1,2,4,10,14,16\}$. State 2 gives the
asserted zero; rejecting states 5 and 12 are used only for nonzeroness,
never as a positive-nimber classification.

The option set of $B_6$ contains 0 and 2. If $G(V)\ne1$, every
child avoids 1 and the mex is 1. If $G(V)=1$, the option set contains
$\{0,1,2\}$ and the mex is at least 3. This proves (1).

## 3. Consequence for the selected D3 candidate

The frozen candidate is $Y_5=(1,1,0,1,1,1,5)$. Merging its final
adjacent $1+5$ reaches $B_6$, so the next implication is

$$
G(V)\ne1\ \Longrightarrow\ G(B_6)=1\
\Longrightarrow\ G(Y_5)\ge3.
$$

The final inequality uses the already-displayed SG-0 and SG-2
children of $Y_5$ in the separate D3 reduction. It would eliminate
this one SG-1 witness candidate for $X_5(6,0)$.

If instead $G(V)=1$, this particular B6 obstruction disappears:
$G(B_6)\ge3$. The other five no-one obligations of the D3 reduction
would still require their own proofs. Neither direction asserts a
value for $Y_5$ without the stated premise, nor settles the SG-1
witness problem for $X_5(6,0)$.

## 4. Artifact and source bindings

The independent checkers in the [audit](../audit/CRIM4_Q_SIX_LEFT_BOUNDARY_REVIEW.md)
verify the immediate children of B6, the listed literal replies, fixed-position
DFA states, duplicate and conjugation. No move list for V is expanded.
The unchanged author draft is archived separately.

The checker reads the following exact source blobs using their
fixed commit and verifies SHA-256. The old automaton program is
parsed for its transition literal only, never imported or executed.

| Fixed source path | SHA-256 |
|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md` | `95923c94eec4b12ee0b6699c8e36f939c32d91bf173b136dc2b846e79d1343e6` |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |

Separate Reviewer and fresh-context Verifier evidence is recorded in the
[audit](../audit/CRIM4_Q_SIX_LEFT_BOUNDARY_REVIEW.md). Their checks support
this conditional reduction and do not prove its open premise. No SG evaluator,
recursive computation, game-tree expansion, parameter sweep, old test/certificate
execution, CI run, or unrelated helper theorem is included.
