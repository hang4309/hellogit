# Independent supplement: arbitrary finite short-branch extension

Input: /workspace/scratch/b2c15bdc70ea/r44_general_extension.md
SHA-256: 12ca4bfe3d6d1c4f9a49eab31703250d27fc5f034e24bac44015d68c155618ea.

Prerequisite: the independently approved ROUND44 sections 2–8 at input
b9da15a2029beab758242e76ac6636adda43f7a8aef988a5974e5fb85c607f51.
This supplement does not rewrite the original review or execution records.

## Verdict and scope

APPROVE the arbitrary finite b>=3 auxiliary-union theorem and the stronger
bound Delta_t <= h S0(t), with h=2/7. No P0/P1 gap was found in the matching
classification, shared injection, row conservation or complete column ledger.

One P2 scope clarification is requested: "All proofs in sections 2–5 extend
unchanged" should name the structural arguments of sections 2–3 and 5.
The specific b=3 full-cover witness in section 4, with E_s empty and q=L-3,
does not itself cover the extra vertices when b>3. That witness is not used
in the general capacity proof, so this does not affect the theorem.

This is an analytic review. No new graph-size sweep, positive-overload
computation, Lean execution or full-permanent theorem is certified here.

## Structural premises

The core still has only the common path of length four and b disjoint
endpoint paths of length three. Every induced odd core cycle of length at
least five is one of the b C7 supports. Ordinary vertices cannot occur in
such induced cycles, and satellite bridges lie on no cycle. The overlapping
C7 supports cannot be used together in a source cover, so an R25 source
uses one C7 and all four satellites.

A pool inverse has m=4 independently of b. The two-signature matching proof
depends only on a pair of supports, and a third signature still requires
five matching pairs. Additional weak branch vertices do not create new
weak-neighbor adjacencies: a weak vertex can meet only its endpoint, its
partner and ordinary vertices. Thus the live-signature and A/B/C arguments
retain their exact pool/exit counts, including mixed C's two/two case.

The nonvacuity assertion is also valid: q>=b-1 supplies one ordinary
separator per residual branch pair. Any surplus ordinary vertices can be
inserted consecutively in the ordinary part of the tour. Its total length
2(b-1)+q is even because q is even.

## Independent check of every table row

Write P_i={u_i,v_i} for 4-u_i-v_i-0.

| Root and recipe | Independent matching check |
| --- | --- |
| 0, A | D_i0={12,34,P_i}. A single borrows 34; a double borrows 12 or 34. The other common pair remains and the borrowed pair is absent, so fixed N determines one missing pair for the entire target. |
| 4, A | Reflection gives D_i4={01,23,P_i} and one missing common pair. |
| 1, A | D_i1={23,4u_i,0v_i}. The type-0 pair is 4u_i, so N retains 23 and 0v_i. A matching cannot contain two different edges at 0; i and the selected block are unique. |
| 3, A | D_i3={12,4u_i,0v_i}; the type-0 pair is 0v_i. The retained edge at 4 fixes i. |
| 2, A single | D_i2={01,34,P_i}. The type-0 pair is P_i. A wholly theta p would be a different whole P_j and create a second signature, so p has an ordinary endpoint. N={01,34,p}; all candidate P_i have two root-word zeros. |
| 2, A double | N has only one common pair and both selected branch pairs. It is disjoint from the preceding matching class, and the missing common pair is unique across the entire target. |
| u_i, A | D_i,u_i={0v_i,12,34}. The type-0 pair is 12, so N retains 0v_i and 34. The selected block is unique and has two zeros. |
| u_i, B | The old root is 4, with selected support j!=i. Its two eligible D_j4 borrows are 23 and P_j, and N always retains 01. Both endpoints of either borrowed pair are nonneighbors of u_i. |
| u_i, C | The old root is 0, the chain is 0-v_i-u_i, and N=D_j0={12,34,P_j}. This fixes j. The retained actual edge 0-v_i lies in one actual circle and fixes the unique next two-vertex block away from 0. |

The v_i statements follow under the stated reflection. Repair recipes
never release an ordinary root, so these rows cover every repair target.

For a fixed u_i target, A's edge 0v_i conflicts with B's 01; A contains
v_i whereas C does not; B's 01 conflicts with C's 12. Thus different A/B/C
classes do not deliver competing exceptional blocks at the same target.
At root 2 the single and double matching classes are likewise disjoint.
At the remaining common roots the entire target has at most one selected
block. A block can meet both descriptions as a logical property (a unique
block may also have two zeros), but the proof applies a single bound and
does not spend its slots twice.

## One injection for all actual origins

At an actual target, a selected adjacent block in an actual directed
circle determines its old matching and restored odd cycle. Only the two
old orientations remain. Two support descriptions of the same old
direction are not additional sources or additional increments.

In the all-zero-endpoint case, put ALL selected blocks from all origins
in one set B_R for each actual circle R. The translation j -> j+1 is
injective on cyclic positions. The image block is unavailable because
its left outside endpoint is the zero at j. Different actual circles
have distinct slot identities. Therefore, with each actual old direction
bounded by h w_R,

Delta_t <= sum_R 2h |B_R| w_R
        <= h sum_R 2(|R|-b_R) w_R
        = h S0(t).

In the other matching class, the entire target has at most one block,
hence at most two actual old directions. Its actual circle has a zero
and therefore at least four missing direction slots. Thus
Delta_t <= 2h w_R <= h S0(t)/2.

All nonselected qualified ancestors retain their complete normalized
weights in H_t. The approved one-account-per-row withdrawal/restoration
is unchanged. Substitution in the exact ledger gives

1-H_t-Delta_t >= (1-h)S0(t)+SK(t)+SW(t)
              = (5/7)S0(t)+SK(t)+SW(t).

This establishes the claimed common capacity for every finite b, without
a bound on the number of support descriptions entering a column.

## Check of the proposed first boundary after adding edge 5–8

On the b=3, q=8 graph add only the core edge 5–8. Besides U_B, the set
U_*={0,1,2,3,4,5,8} induces the C7
0-1-2-3-4-5-8-0. It has no extra chord.

The proposed full-cover row is actual:
Q=(6,11,8,12,13),
M={01,23,45,(14,15)},
E={(7,16,9,10,17,18)}, plus all four satellites.

Deleting root 6 from U_B or root 8 from U_* gives the same consecutive
matching {01,23,45}. Both roots are in Q, and each has two ordinary cyclic
neighbors. Borrowing (14,15) therefore gives four legal pool outputs at
each root, eight distinct columns in the one actual old row.

Roots 6 and 8 each miss four of the eight matching endpoints; the other
Q vertices miss none. Thus r=8. Releasing 6, 11, 8, 12 and 13 gives,
respectively, 16, 4, 16, 8 and 8 legal outputs, for complete D=52.
The satellite channels have zero K and zero actual degree. Hence

A = 6/(2*5) + 6/(2*5) = 6/5,
K = (4-8/5)/(6/5) = 2,
W = 52/(4*5*(6/5)) = 13/6.

This is a genuine originally qualified counterconfiguration to the
same-root signature lemma after adding a cross-branch edge. The two
supports intersect in six vertices, so the former seven-endpoint parity
argument does not apply. It is not a deficient Hall cut, a positive
overload, or a counterexample to the permanent inequality.

