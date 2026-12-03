# ROUND37 independent derivation: rootwise escape and an exact C5 obstruction to forcing it

Starting research HEAD: `5e092666c464e0a037bc4f7171c4aeac1610178e`.
Scope: the original ROUND21/25 actual rows and directed columns, symmetric
0/1 only. This is an exploratory analytic derivation, not a Lean result or
an independent certification of the final ROUND37 manuscript. No Lean,
Lake or CI was run. No graph-order search was used.

## 1. A rootwise extension of the ROUND36 cone argument

Consider any selected qualified ROUND21 actual row s, with complete row
mass W_s >= 1, and normalize its whole row once by f = beta / W_s.
For a channel C, root v, write x,y for its actual cyclic neighbors, and
w = 1/[4 |C| A_C]. Let c be the number of borrowed matching pairs which
produce at least one selected ROUND25 collision at this root. Suppose
x and y are F-complete to the actual matching M. This is imposed separately
at **every** collision root of **every** operated cycle, not just at a
chosen representative root.

Put m=|M| >= 4, d=deg_F(v,M), h=2/(2m-1). The whole loss attributed to
this one channel/root when withdrawing fraction h at all selected pool
edges is at most

    ell_(C,v) <= 4 c h w / W_s.

Each of the two cross patterns has two actual directed outputs. The
matching type is the number of v-neighbors in that pair. A genuine
collision leaves two neighbors in different matching pairs. Therefore:

| d | Necessary matching types | Collision-pair bound | Chosen escapes |
|---|---|---:|---|
| 2 | two type-1 pairs, all other pairs type 0 | c <= 2 | both type-1 pairs |
| 3 | three type-1 pairs, all other pairs type 0 | c <= 3 | one type-0 pair |
| 4 | one type-2 pair and two type-1 pairs, all other pairs type 0 | c <= 1 | either or both type-1 pairs |

The d=2 bound is the fixed-endpoint induced-path lemma of ROUND28.
For d=3, a type-2 pair would remain after deleting a type-1 pair, contrary
to the different-pair endpoint condition. For d=4, a successful type-2
deletion must leave two type-1 pairs, so there is exactly one candidate
type-2 pair, not two.

All chosen escape pairs are legal since x,y are matching-complete.
They are outside **all** ROUND25 pools: after borrowing them, the root
has one or three remaining matching neighbors instead of two. This
exclusion is independent of the new even tour, its direction, retained
cycle directions and canonical selector.

For d=2 the two pairs give eight different actual outputs. Assign ell/8
to each. The increment is at most

    (c h / (2 W_s)) w <= 2w/7 < w/2.

For d=3 the chosen type-0 pair exists because m >= 4. Its four outputs
receive ell/4 each, at most 3hw/W_s <= 6w/7 < 2w.
For d=4 one chosen type-1 pair gives four outputs, each receiving at most
hw/W_s <= 2w/7 < w/2. Choosing both is also valid.

These are the actual-target caps from ROUND35 §7: a single missing
borrowed endpoint has a shared cap at least w/2 per old direction; two
missing endpoints have two exclusive missing-block resources, for a cap
2w per old direction. No inducedness of C is required for these generic
bounds. If C is induced and |C| >= 5, the single-missing resource is in
fact exclusive: the other potential claimant would need an F-edge from
v to an internal vertex of C-v, which does not exist. Its cap is then w.

Sum ell_(C,v) over every altered channel/root **once per actual row**.
Different roots have different singleton columns; different channels
retain different odd families. The inverse data (actual target, new even
cycle, borrowed block, old direction) identify one actual old edge.
Thus these choices never add two copies of the same row-edge claim.
Across different rows and pools the ROUND35 claimant division is made
once on each actual output column. Every unchanged baseline from every
other retained even cycle is still charged. Since normalized baselines
are at most beta, the original complete baseline-plus-shared-cap bound
continues to be at most one.

This extends the cone-triangle mechanism to arbitrary odd length and
multiple collision roots/channels. Its hypothesis still does not follow
from K >= 1. Section 2 gives an exact obstruction to that inference.
The primary ROUND37 manuscript may use the stronger mixed edge-level
argument, which leaves induced-long-cycle traffic unchanged and uses
this rootwise construction only for the remaining traffic.

## 2. Original K=1 does not force any same-root escape

The following is an unbounded family of genuine induced-C5 old rows with
K=W=1, positive genuine collision mass, and **no legal root-v output**
using a matching pair other than the collision pair.

### 2.1 Exact graph and source

Fix an integer e >= 2 and put m=3e-1. Take:

* an induced C5 in the displayed cyclic order
  C=(v,c1,c2,c3,c4);
* a matching M consisting of p={a,b} and the alternating pairs of an
  induced path D=(z1,...,z_(2m-2));
* e disjoint induced C6 cycles E_1,...,E_e;
* four disjoint induced odd cycles S_1,...,S_4 of arbitrary odd lengths
  at least five.

In F[M], the path D and the edge ab are separate components. In addition
to the cycle/path/matching edges, set:

* v is F-adjacent among M exactly to z1 and z_(2m-2);
* c1,c2,c3 are F-complete to M;
* c4 is F-adjacent among M exactly to a,b;
* each E_j and each S_i has one bridge from a chosen vertex to v.

There are no other edges. In particular F[C]=C5 is induced. Ambient
triangles are allowed by ROUND25 and are present here. F is connected.
Order v before every spectator vertex, so the recovered odd support
U={v} union V(D) is selected before the S_i supports.

The old full-cover row has the five actual odd cycles C,S_1,...,S_4,
the e retained even cycles E_j, and the m dominoes M. Every direction
of C, each S_i, and each E_j is an actual independent choice. The graph
has

    n = 5 + 2m + 6e + sum_i |S_i|
      = 12e + 3 + sum_i |S_i|,

so this is unbounded in both e and spectator lengths. The smallest
listed choice has e=2,m=5,n=47.

### 2.2 Qualification and the complete row, not just root v

The S_i channels have no F-edge to M, hence zero actual I operations and
zero positive-part K contribution. For C,

    Phi(E)=3e/5,
    A_C=3(e+1)/5,
    r_C=(2m-2)+(2m-2)=4m-4,
    K_5(s)=(m-r_C/5)/A_C=(m+4)/(3(e+1))=1.

Here r_C counts **G edges**, equivalently missing F cross edges. The
complete actual I-degree is:

| Root | Legal borrowed pairs | Actual directed outputs |
|---|---|---:|
| v | p only, both cross patterns | 4 |
| c1 | the two distinct endpoint dominoes of D, one pattern each | 4 |
| c2 | every pair of M, both patterns | 4m |
| c3 | p only, both patterns | 4 |
| c4 | the two distinct endpoint dominoes of D, one pattern each | 4 |

Therefore

    D_C=4m+16=12(e+1),
    w=1/(4*5*A_C)=1/[12(e+1)],
    W_I(s)=D_C*w=1.

The V-H correction is exactly zero: at every cyclic root, at least one
of its two old-cycle neighbors is one of c1,c2,c3 and is matching-complete.
Thus no double-G reconnection pattern occurs. This confirms W=K, but
also shows why the V-H identity supplies no extra unused row budget.

### 2.3 All collisions and all failed same-root escapes

At root v, borrowing p leaves the induced path D, with v joined exactly
to its two endpoints and with the target matching alternating along D.
Thus U is an induced C_(2m-1). The four S_i are retained induced long
odd cycles and the selector chooses U. Both legal cross patterns and
both new even directions are genuine ROUND25 collisions.

If root v borrows another pair q in D, the isolated matching edge p
remains as a separate component of the recovered matching support.
The exact induced-path test fails. In fact the operation is not legal
in the first place: c4 has **no** F-neighbor in q, so neither
(c1,q1),(c4,q2) nor (c1,q2),(c4,q1) can be an F cross pattern.

The roots c1,c2,c3 have matching degree 2m>4, hence no collision. The
root c4 has two matching neighbors, but they are the endpoints of the
**same** pair p. Borrowing p leaves no neighbor; borrowing another pair
leaves two neighbors in one alternating matching pair. Neither can give
the two ends of an induced even path of length at least four. Thus c4
has no collision, including in all its legal channels.

Consequently the entire row has exactly four collision edges, not just
four at a chosen representative root:

    B_s=4w=1/[3(e+1)] > 0.

Since W=K=1, the ROUND27 deletion test W-hB_s >= 1 fails strictly. Yet
there is no q at all supporting the requested same-root escape. This
refutes the universal implication

    original K >= 1  =>  a legal missing-endpoint escape pair at every collision root,

even at zero surplus, even for induced C5, and even with H_GG=0.
All displayed counts hold for every old direction and all visible
spectator directions; no reversal is identified.

### 2.4 What this does and does not establish

This is an obstruction to a proposed **local forcing inference**, not a
deficient joint Hall cut. The other roots have genuine legal outputs,
and current capacity there would have to be counted before excluding
whole-row or multi-row augmentation.

Moreover, this graph is deliberately not offered as a new saturated
competition witness. At a displayed root-v collision target, every
retained E_j has only one root neighbor and contributes no I inverse.
The new C6 has root word 100100 in its actual cyclic order. Its two
usable inverse blocks are p and {c2,c3}. The latter gives

    r'=8m-6,
    K'=(6-3m)_+/(5A_C)=0,

whereas p gives exactly the two original C directions. The complete
qualified I load there is only 2w. At the other U roots the same new C6
has three consecutive root-neighbor entries and no usable inverse block;
the E_j still have none. Therefore these particular new groups already
have direct slack. The family is included only to disprove the claimed
K-forces-q bridge and to explain why the induced-long edge-level bound
is useful. It is not the main ROUND37 mathematical endpoint.

Adding chords inside C leaves the original row's D,K,W and same-root
nonexistence unchanged, since they depend on the displayed cycle order
and C-to-M adjacencies. That observation alone does not create a hard
counterexample: it can still leave thin inverse words and ample direct
capacity. It must not be advertised as an unrestricted-u=1 min-cut
failure.

### 2.5 A dense noninduced variant, independently checked

A subsequent suggestion from the primary agent removes even the sparse
formal-inverse-word explanation at the bad root. Keep the same displayed
C5 cycle order, but add the old chords v-c2 and v-c3, and add v-a and v-b.
Use e >= 3 and **m=3e-3**. All other edges and source data are as above.
The old C5 is now noninduced, while the recovered U is still induced.
The graph order is 12e-1+sum_i |S_i|, with smallest listed order 55.

The only two non-universal matching vertices of C are still v,c4.
Now their degrees are 4 and 2, respectively. The complete row calculation is

    r_C=(2m-4)+(2m-2)=4m-6,
    A_C=3(e+1)/5,
    K=(m+6)/(3(e+1))=1,
    D_C=4 + 8 + 4m + 4 + 8=4m+24=12(e+1),
    w=1/[12(e+1)],  W=D_C*w=1.

Every root still has at least one matching-complete cyclic neighbor, so
H_GG=0. Exactly v,p collides: p contains two v-neighbors, and deleting it
leaves the two ends of D; any other deletion leaves three or four
v-neighbors. The c4 neighbors are still the two endpoints of one matching
pair, and the other three roots have degree 2m>4. Hence B_s=4w and there
is still **no legal root-v escape** because c4 sees no q other than p.

The collision output has actual new-cycle order

    R=(c1,c2,c3,c4,a,b)

or the order with a,b interchanged, together with either direction.
All six vertices of R are now F-adjacent to v, so its root word is
111111 and all six inverse blocks are structurally usable. Thus this
example does not satisfy a sparse-word condition at that root.

Original qualification remains decisive. For the six consecutive borrowed
blocks of the displayed R, the K numerators (common denominator m+6)
are as follows; each numerator is truncated at zero, and each block has
two actual old directions.

| Borrowed block | K numerator before positive part |
|---|---:|
| c1,c2 | 7-3m |
| c2,c3 | 8-3m |
| c3,c4 | 5-m |
| c4,a | m+4 |
| a,b | m+6 |
| b,c1 | 6-m |

For m>=6, only the original p block has K>=1. The c4,a block has
K=(m+4)/(m+6)<1, and the other four blocks have K=0. Every retained E_j
still has only one root neighbor. Thus the actual qualified old load is
again exactly 2w, although the formal inverse word is dense. At the other
U roots the original R word is 111000 and has no usable block. This
variant still has direct new-group slack and is **not** a Hall obstruction.

There are 4m+20 legal outside outputs at the other four roots; their
existence does not by itself assign actual residual capacity to them. The
example proves that original K=1 cannot force the stipulated same-root
escape even at a dense noninduced collision. It does not settle dense
non-universal collisions with genuinely occupied competing columns.

### 2.6 Focused exact-rational diagnostics

`C5_ESCAPE_check.py` independently constructs the displayed graph and
enumerates both actual directions of the operated C5, every actual legal
I output of those rows, every actual inverse block of their four collision
columns, and each inverse's original K qualification. The two named runs
were:

    python audit/narayanan01/round37/C5_ESCAPE_check.py
    python audit/narayanan01/round37/C5_ESCAPE_check.py --e 3 --dense

Their raw JSON files are `C5_ESCAPE_check.json` and
`C5_ESCAPE_dense_check.json`. The induced run has e=2,m=5,n=47,
D=36,K=W=1,B=1/9 and zero same-root outside edges; every collision column
has four formal inverses and two qualified inverses, load 1/18. The dense
run has e=3,m=6,n=55,D=48,K=W=1,B=1/12, again zero same-root outside edges;
every collision column has twelve formal inverses and two qualified
inverses, load 1/24. The retained spectator orientations were not swept:
the analytic proof explains why their independent directions only change
actual labels and not these counts. These finite diagnostics check named
identities and are not proofs of the unbounded statements.

## 3. Independent check of the mixed theorem's word count

If an actual usable inverse block on an even R of length q produces an
induced old odd cycle of length q-1 >= 5, write R in the actual order

    (x, internal vertices of C-v, y, borrowed endpoint, borrowed endpoint).

The root adjacency word has the form

    (1, 0^(q-4), 1, a, b),  a,b in {0,1}.

For q=6 the only fully occupied antipodal pair is x,y. Thus there are
exactly two structurally usable borrowed blocks, at most four old
orientation identities, and total formal baseline at most 4w_R.
If U_R denotes the induced-long contribution and H_R the remainder,

    H_R + 3U_R <= 3(H_R+U_R) <= 12w_R = 2q w_R.

For q>=8, among possible ones at positions 0,q-3,q-2,q-1 there is only
one ordered distance-three pair: q-3 to 0 across the wrap. It gives
exactly one usable block, at most two old orientation identities. Hence

    H_R + 3U_R <= 6w_R <= 2q w_R.

If U_R=0 the ordinary complete baseline bound already suffices. These
are actual cyclic-order counts, not shortest-distance counts. They
remain valid after original K filtering and whole-row normalization,
both of which only decrease baselines. Thus the mixed edge-level
inequality proposed independently by the joint-bridge agent survives
this check.

## 4. First remaining mathematical obligation after these observations

Original K counts the whole row and does not force the specified local
exit. The C5 example above is an exact boundary obstruction to that
inference; it does not obstruct the mixed induced-long theorem.

Beyond that theorem the unsolved cases include collision traffic from
noninduced long old cycles (or triangles) whose actual cyclic neighbors
are not both matching-complete, when the actual inverse columns are
not thin enough for the mixed bound. One must either locate legal
whole-row/multi-row exits and count their current capacities jointly,
or exhibit a true deficient cut with all legal I edges u=1. Neither the
V-H identity nor failure of the root-v exit search proves such a cut.
