# ROUND45 independent structural and common-flow review

Reviewer: `/root/audit_issues`, independent reviewer seat. 2026-12-04 (UTC+8).
No repository or GitHub issue/PR mutation was made by this reviewer.

## Inputs and verdict

| Input | SHA256 |
| --- | --- |
| `r45_three_root_draft.md`, root's full candidate | `4e08bb2b0fe0945fb223aef3b434a0ca9559111236011aa481a8fac4135f32ce` |
| `r45_geometry_draft.md`, geometry author's candidate | `9f0bdb15eb0b05e695fc65f34aef4a5dd990cacd4c4bd1861ea9c6b29869f7e1` |
| Independent diagnostic `r45_independent_review_control.py` | `0d31be9327554f3e8f499fa9ace44e5edc9867a7c8e8fdb5aae1aa32112d36e9` |

The original R21 source/edge/weight definitions, R25 source and selector,
R36 group/normalization/network definitions, and R44 exact slot ledger were
read directly from R44 HEAD `eace4a2ad1882f496ea6b1943094408e17736841`.
No other reviewer's report or author implementation supplied this verdict.

**Mathematical verdict: the three-interior-root common-flow theorem passes
independent review on the exact stated carrier, for every even q>=2 and
every actual retained cover, tour and direction.** The proof keeps all
original-qualified R21 rows and their complete W. It changes the legal R25
allocation to one third per actual direction at roots 1,2,3. It does not
prove the old seven-root uniform allocation feasible, nor the unrestricted
permanent inequality. There is one nonessential formal-versus-actual wording
point below; it does not affect the conservative slot bound.

The geometry candidate §§1–6 also passes on its stated scope, including
the complete formal double-signature classification and the local twin-row
restoration. Its local restoration theorem does not certify shared capacity
for the old uniform seven-root allocation.

## 1. First strict checkpoint: supports, selector and residual covers

Deleting spine interiors 1,2,3 leaves the bipartition
`{0,5,7,9}/{4,6,8,10}`. A core odd cycle must therefore contain a spine
interior, and degree two forces all of 0-1-2-3-4. In the remainder the
induced 0-to-4 paths are exactly

`0-6-5-4`, `0-8-7-4`, `0-10-9-4`, `0-8-5-4`.

The remaining simple path through both 6 and 7 has chords 0-8 and 4-5.
An ordinary vertex gives a chord in any cycle of length at least four;
bridges cannot lie in a cycle. Thus the four listed C7s and the four
satellite C5s are the full induced long-odd-support list.

The satellites are forced in a zero-domino full cover. At most one core
C7 can occur because all four share the spine. Consequently R25 has exactly
one core C7 and all four satellites. The prescribed vertex order selects
that same C7 under the original lexicographic rule.

The residual core graphs are respectively 2K2, 2K2, the path 6-5-8-7,
and the edge 9-10 plus isolated 6,7. For UX with q=2 the isolated vertices
consume all four incidences of the two ordinary vertices, leaving no
allowed long cycle for 9,10. The other supports have the displayed legal
C6s at q=2. UX has a legal C8 at q=4, for example
`(6,o1,7,o2,9,10,o3,o4)`; inserting further ordinary vertices along an edge
incident to an ordinary vertex extends these examples for every even q.
This proves emptiness/nonemptiness without creating a fictitious q=2 UX
group or restricting the theorem to those example tours.

## 2. Active signatures and legal exits

Every old ancestor of an active R25 pool has m=4 and k=5, with the four
actual satellite cycles retained. Its operated Q contains the active root.
For each root 1,2,3 both of its core neighbors already belong to M. These
roots have no satellite neighbor. Their two actual cyclic Q neighbors must
therefore be ordinary vertices. Every formal active signature gives exactly
four distinct legal pool outputs, including the L=3/C4 case.

Two active roots cannot coexist: their deletion matchings conflict (and
each common root would also lie in the other support's matching). At roots
1 or 3 a second support would demand a different matched partner of 0 or 4.
At root 2 the matching is `{01,34,e,p}`; there are at most two support
signatures, and two require disjoint branch edges. This covers the additional
5-8 branch edge as well as the three original branches.

At root 1 borrowing 4a gives four legal exits and removes vertex 4 from
root plus matching support; at root 3 borrowing 0b similarly removes 0.
Every possible R25 core support contains both, so these exits are outside
all pools, including inactive ones.

At root 2 with a single signature, a wholly core p would necessarily be
another disjoint edge among 56,78,9-10,58 and would supply a second signature.
Thus p has an ordinary endpoint. Borrowing e gives four legal exits with
target matching `{01,34,p}`, which cannot be an R25 induced-C7 deletion
matching. Both endpoints of the selected block miss root 2.

At root 2 with two signatures, borrowing each of 01 and 34 gives four
exits, hence eight exits altogether for eight active pool outputs. The
two resulting matchings are distinct and omit common-spine vertices, so
both exit families are outside every pool. Each borrowed common pair has
one endpoint nonadjacent to root 2.

All selected exits operate the same actual Q as the row's active pool
edges, and retain the same actual even-length list. Therefore their raw
weight beta is identical. These are actual relation edges, not formal
matching descriptions being counted as edges.

## 3. One old-row account with complete normalization

Let h=2/3, `f_st=beta_st/W_s`, and H be the full original normalized old
load. Since original qualification gives `W_s>=K(s)>=1`, the complete old
table has unit rows and columns at most one. At an active pool,

`delta=(H+h-1)_+`, `lambda=delta/H` when H>0, and lambda=0 otherwise.

For H<=1, `0<=lambda<=h`. Sum all such withdrawals of one actual directed
old row once. It has d=4 or 8 active pool edges and equally many distinct
designated exits. The sum ell is at most `d*h*beta/W`; distributing ell
equally over the exits preserves the row exactly and adds at most
`h*beta/W<=h*w_R` on each selected inverse edge. No second `W-1` reserve
is spent. Inactive pool edges and every other original channel stay in the
same complete row; they are not removed from the baseline or replicated.

The two actual R25 directions in each group each send 1/3 to each of
roots 1,2,3, giving a legal unit row. R36 permits this allocation on its
unchanged legal set P_g; its unit edge ceiling follows from nonnegative
unit rows, rather than being assumed away.

## 4. One receiving-column account across every origin

Fix the complete actual target and each actual directed receiving circle R.
For roots 1 and 3 every selected block has two zero endpoints in the root
adjacency word. For root 2 a single-signature target has both common pairs
01,34 and an ordinary endpoint in its third pair, and every selected branch
block is again double zero.

The root-2 double-signature targets have exactly one common pair and two
branch pairs. Their missing other common pair uniquely specifies the selected
borrowed block. That pair can occupy at most one actual R in the target,
and its at most two old orientations are the only selected increased edges.
The target matching classes (two common pairs versus one) are disjoint.

For the all-double-zero class, collect selected starts from all actual old
rows and all support descriptions into one set for the same R. A block
start j reconstructs at most two actual old directions. The translation
`j -> j+1` is injective and its image is unusable because the image's left
outside endpoint j is a zero. Its two absent direction slots pay for both
possible increments, each at most h*w_R. Thus the total increment in this
R is at most h times that R's actual S0; summing different R preserves the
bound with their own original weights.

For the unique-common-block class at most two directions increase, and a
zero creates the distinct unusable starts `j+1` and `j-2` modulo every even
length at least four. Hence four absent direction slots give
`Delta<=2*h*w_R<=h*S0/2`. C4 is included.

Every receiving column has a created long even circle, so the raw inverse
slot sum is exactly one. The complete original identity is

`1-H = S0 + SK + SW`,

with every structurally usable direction, original K gate and individual
complete W included. All three terms are nonnegative. Consequently

`Delta <= (2/3) S0`,

`1-H-Delta >= (1/3) S0 + SK + SW >= 0`.

All selected repairs are outside every pool. Active pools obey
`H-delta+h<=1`; inactive pools retain H<=1; all other columns retain their
old load. This closes the simultaneous table on the stated auxiliary union.

## 5. Nonactive geometry and the formal/actual wording point

I independently checked the geometry draft's full signature table. Matching
compatibility gives same-root doubles only at 0,2,4 with two disjoint branch
edges, and different-root twins exactly `(UB,6)/(UX,8)` and
`(UC,7)/(UX,5)`. There is no third signature. Its weak-root table correctly
finds new double signatures with exactly two actual pool edges; the previous
zero-or-eight shortcut cannot be carried to this enlarged graph.

For each twin the guaranteed ordinary-neighbor root supplies four pool edges.
The flexible root supplies 0,2 or4. Releasing its weak neighbor and borrowing
the two specified common pairs gives the additional four outside exits when
needed. The matching p then has an ordinary endpoint; all these exits are
outside every pool. The construction gives 4,6 or8 pool edges and at least
as many exits with one row account. Its claim is local, not a shared-column
capacity certificate for uniform insertion.

**P2 wording correction requested:** geometry §7 says a fixed target can
have more than one selected borrowed block, for example 45 and 47 at root 1.
There can be two *formal candidates*. They cannot both be usable blocks of
the same actual directed R: they share vertex 4, and if both are adjacent
to 4, each one's other candidate endpoint is a zero outside it. Since 4
belongs to only one R, different circles do not supply a second realization.
The root draft's statement allowing multiple origins should likewise be
read as allowing formal candidates, without asserting their simultaneous
actual occurrence. The proof's all-origin set/injection is conservative
and remains correct. Also, “unique type-0 borrow” in geometry §7 should
refer to the deletion matching D; the original extra pair p can itself
have two nonneighbor endpoints. Neither wording point is used to reduce
a claimed capacity or to prove the common-flow theorem.

## 6. Actual diagnostic execution and its boundaries

Executed from `/workspace/scratch/b2c15bdc70ea`:

`python3 r45_independent_review_control.py`

Observed exit code: **0**. All assertions passed on the first execution.
The stdout recorded both draft hashes listed above. No q/order sweep or
Lean/CI compilation was run by this reviewer for this proof review.

The fixed-core check finds precisely the four induced odd supports. A
separate matching-only check on that core plus four ordinary placeholders
has 284 necessary active matching structures: 96 root-1 singles, 88 root-2
singles, four root-2 doubles, and 96 root-3 singles. It verifies the stated
active-root separation, outside matching supports, zero endpoints, and
disjoint receiving matching classes. These are necessary structures;
the script does not label every such matching a qualified full source.

The single named actual q=8 control independently reconstructs every I
output of every odd channel for

`Q=(6,11,8,12,13), M={01,23,45,(14,15)}, E={(7,16,9,10,17,18)}`.

It verifies a full legal 39-vertex cover, core-channel missing count 8,
per-root degrees `(16,4,16,8,8)`, total degree 52, four satellite channels
of degree zero and missing count 39, `Phi(E)=3/5`, original `K=2`, and
complete `W=13/6`. There are four actual pool edges at each of roots 6,8
and no active pool edge. Every old normalized edge has weight 1/52 and
the unchanged row sum is one. The eight local exits borrowing 23 are
also genuine outside edges. This control verifies retention of the named
different-root row; it does not claim positive overload for that row or
replace the arbitrary-q analytic proof.
