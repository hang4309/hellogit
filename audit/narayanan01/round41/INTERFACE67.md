# ROUND41 author derivation: nonport deficits and the sixth/seventh interface blocks

Date: 2026-12-04 (UTC+8). Author work, not an independent review.
Starting research HEAD: `3cbca09c21ce742ef0540a15e6acd5af7a3f8cb2`.
Inputs read: ROUND40 §§2–6 and ROUND21/25 original qualification and
inverse rules. No Lean, Lake, CI, or graph enumeration was run here.

The original arbitrary-n symmetric 0/1 permanent/Hamilton inequality is
not proved by this note. Every theorem below concerns the specified
R21-qualified/R25 source union and retains reversal as a separate direction.

## 1. Why the old coarse bound can be replaced

ROUND40 §6 assigned an increment cap h w_R to every inverse slot of every
active even cycle, where h=2/7. That gave a sufficient complete-column bound
36r/[7(21+r)] for r joined blocks. The bounds 8/7 and 9/7 at r=6 and r=7
were failures of that sufficient estimate, not deficient Hall cuts.

At a changed actual column, the number of slots which can actually be
increased is much smaller. The following reconstruction establishes that
fact without assuming a pure retained cycle or a pure new source group.

All R25 groups in these graphs select U=C7. A pool inverse has one operated
old odd cycle C containing exactly one U vertex v, matching M=D_v union {p},
four satellite C5s, and an even skeleton containing no U vertex. Here p is
a core edge and D_v is the three-pair matching on U minus v. Every satellite
has zero original K contribution and zero actual I degree. Thus

    K(s) = (4 - r_C/|C|)_+ / Phi(E_t).

In particular e>=8 at a pool implies Phi>4 and no qualified old inverse.
For a qualified pool inverse, r_C>=4 because v misses four endpoints of
D_v; hence Phi<=4-4/|C|<4.

To repair a row, suppose we release a core vertex z of C different from v
and borrow a pair a in D_v. The resulting column has:

- singleton z outside U;
- matching (D_v minus {a}) union {p}, containing four U vertices;
- one actual even cycle R* containing three U vertices;
- all other actual even cycles containing no U vertices;
- the unchanged four satellites.

Any old row whose flow this simultaneous recipe increases at this column
must itself have a U-pool output. Its matching has six U endpoints.
Its inverse borrowed block must therefore consist of two U vertices in R*.
Three vertices of the induced C7 span at most two edges, so there are at
most two such adjacent blocks. Each has at most two actual old directions.
Consequently there are at most FOUR marked actual incoming directions,
all in the single actual R*, regardless of how many pools, mixed covers,
or old source rows can reach this target.

If z's two old cyclic neighbors are ordinary core vertices, the inserted
pair is separated from the old v and there is exactly one U-U block, but
the general proof below only needs the valid upper bound four.

## 2. Four legal exits with a nonport root

Call the designated complete-to-core interface vertices ports. Marks y_i
are nonports. Distinct marks are nonadjacent, and every ordinary core vertex
is adjacent to all U vertices.

If C contains any nonport vertex, choose a nonport released root as follows.

1. If C contains a mark y not adjacent in the actual cycle to v, release y.
   Its two cyclic neighbors are ordinary. One fixed D_v pair, both cross
   patterns and both even-cycle directions give four different columns.
2. If a mark y is adjacent to v, release y. Its other cyclic neighbor is
   ordinary. The two U-neighbors of v lie in different D_v pairs. Each of
   those two pairs supplies one legal cross pattern and both directions,
   again four different columns.
3. If C contains no mark, choose any ordinary nonport z. If it is not
   adjacent to v, both neighbors are ordinary and case 1 applies. If it is
   adjacent to v, its other neighbor is ordinary and case 2 applies.

Fix deterministic choices within each case. These statements include
|C|=3. Four distinct columns arise from distinct pair choices or distinct
actual even tours/directions, never from artificial labels. Every root is
outside U, hence every output is outside all R25 pools.

## 3. A complete column deficit from actual root nonneighbors

Let t be a column produced by §2, and let Phi=Phi(E_t). For every actual
even cycle R=(x_0,...,x_(N-1)), let Z_R be the indices where z x_i is missing
from F, and put d_R=|Z_R|. The inverse block (x_i,x_(i+1)) requires the two
remaining-path endpoints x_(i-1),x_(i+2) to be adjacent to z.

Thus the unusable block starts form

    (Z_R+1) union (Z_R-2),

and their number b_R is at least d_R. Every unusable block eliminates both
old directions. With w_R=1/[4(N-1)Phi], B_R=2N w_R, and L_R the COMPLETE
normalized qualified old load in that channel, original W_s>=1 implies

    B_R-L_R >= 2 b_R w_R >= d_R/[2(N-1)Phi].                (I41.1)

This is structural missing-slot capacity of this exact actual column.
Every qualified unchanged competitor is included in L_R. The estimate
does not assign private residuals to different source rows.

All actual even cycles together contain exactly 7q vertices at every
pool and at every replacement: three core vertices (z and p's endpoints)
are replaced in the even skeleton by three U vertices. Hence N-1<=7q-1.
If D=sum_R d_R, summing actual channels in (I41.1) gives

    sum_R(B_R-L_R) >= D/[2(7q-1)Phi].                     (I41.2)

This bound also applies when the entire even cover consists of mixed
cycles and no pure donor circle exists.

### 3.1 The full global seven-ports-per-block graph

Each nonport root misses every nonport in each of the other six blocks,
giving 6(q-7) nonneighbors among core vertices. At most two of these are
removed into p. Thus D>=6q-44 and

    sum_R(B_R-L_R) >= (6q-44)/[2(7q-1)Phi].               (I41.3)

Let L=|R*|-1>=3. There are at most four marked directions from §1. The
full-row withdrawal and four-exit split in §5 give each a cap h w_R*, so

    total increment <=4h w_R* = h/(L Phi) <=2/(21 Phi).

For every q>=28,

    (6q-44)/[2(7q-1)] - 2/21
      = (98q-920)/[42(7q-1)]
      >=304/1365 >0.                                    (I41.4)

The coefficient is increasing in q, as follows by cross multiplication.
At any genuinely altered column Phi<4. Its complete final load is
therefore strictly less than

    1 - 76/1365 = 1289/1365.                             (I41.5)

This proves the nonport-root part of the full global problem. On its own
it already simultaneously inserts all pure groups and every mixed group
whose each actual even cycle contains at least three nonports: deleting
an inverse borrowed pair leaves at least one nonport in every old C.
Groups with e>=8 can also be included without that condition, since their
pool old load is zero. This is a joint source domain, not two separately
proved tables. The remaining port-only old cycles are handled in §6.

### 3.2 The r=7 two-ports-per-block interface graph

For r=7 there are only two ports per block. A nonport root misses 6(q-2)
core vertices, and at most two are in p. Thus D>=6q-14. The same joint
increment argument has larger coefficient margin

    (6q-14)/[2(7q-1)] -2/21
      = (98q-290)/[42(7q-1)]
      >=409/1365 >0                                     (I41.6)

for q>=28. Consequently a modified nonport-root column has complete
final load strictly below 1-409/5460=5051/5460. No assumption that any
active inverse channel is empty enters this proof.

## 4. A shorter separate r=6 proof

On the six-block interface graph there are two core components after U
is removed: the joined six-block region and the untouched seventh block.
C minus v is a path in one component. The four-exit recipe of ROUND40
§6.1 releases a vertex in that component. Every other component retains
at least one actual even cycle invisible to the released root. Such a
cycle has entire unused budget at least 1/(2Phi).

The actual marked count from §1 remains at most four, whether the root is
a port or a nonport. Therefore full old baseline plus all increments is

    <=1-1/(2Phi)+h/(L Phi)
    <=1-17/(42Phi)
    <151/168,                                          (I41.7)

because L>=3 and Phi<4 at a changed column.

This covers all R25 groups on the r=6 interface graph, including all
mixed covers, simultaneously with every original-qualified R21 row.
The graph is new relative to ROUND40's r<=5 theorem. The proof no longer
uses the excessive cap on every active inverse slot. The entire original
baseline is present; only actually marked slots receive increments.

Six actual occupied channels can occur in a repair column: keep one pure
C_q per original block, use p as the two interfaces of B_0, release an
ordinary B_0 root, and in each of the other five joined blocks place its
two interface vertices at actual cyclic distance three with ordinary
vertices between them. Borrowing those two intervening ordinary vertices
gives an actual inverse with r_C<=6 and

    K>= (8q-20)/(7q) >1  for q>=28.

Together with the modified mixed channel these are six positive channels;
the untouched seventh block provides the complete unused channel budget.
This is an analytic existence specification, not a claim of a finite run.

## 5. One common flow and one withdrawal per actual old row

Start with every original-K-qualified R21 row fully normalized once.
At every actual R25 pool column use h=2/7, split as 1/7 for each of the
two actual new directions. Let H_t be its entire current old load and set

    delta_t=(H_t+h-1)_+,
    lambda_t=delta_t/H_t when H_t>0, else zero.

Because H_t<=1, lambda_t<=h. Withdraw lambda_t f_st from every actual old
edge into these pools. An incident old row has exactly one possible
consumed U-containing odd cycle and one non-U matching pair p, and at most
four actual pool outputs. Mixed covers can reduce four to two; no equality
is assumed. The row's combined loss, counted once across all pools, is
at most 4h w_C/W_s. Divide that loss equally among its four designated
outside outputs. At each output its consumed-cycle weight is exactly the
same w_R*=w_C, because the actual even skeleton normalization is preserved.
Hence each marked increase is at most h w_R*/W_s<=h w_R*.

The slot or channel deficits above were established before withdrawing
anything. They accommodate all marked directions reaching the same actual
column jointly; there is no circular assumption of safe withdrawal.
Old rows retain mass one; each new actual direction has mass one; pool
columns end at min(H_t+h,1); every modified outside column satisfies its
displayed complete-column bound. Pools for different actual groups are
disjoint under the original selector. No current row or column is copied.

## 6. Port-only cycles: the same-root type-0 exit

This completes the dichotomy for r=7 and also supplies the missing part
of §3.1 on the full global-port graph. The main agent separately derived
this construction; it is included here with its assumptions explicit.

Suppose C consists of the unique U vertex v and ports only. The two
U-neighbors of v lie in different pairs of D_v, leaving exactly one pair
a whose BOTH endpoints are nonneighbors of v. Release v itself and borrow
a. The two cyclic neighbors of v in C are ports and are complete to U;
both cross patterns and both resulting even directions are legal. Thus
there are four different outside outputs.

Their singleton is v in U, but the recovered seven-vertex potential R25
support consists of v, four U vertices and the two endpoints of p. It is
not U. Since every original R25 selector is U on this graph, these columns
are outside every pool. No induced-support rule is changed.

The created actual R* contains exactly the two U vertices of a, adjacent
in its actual tour; all other vertices of R* are ports. Its root word has
two adjacent zeros and every other position one. At N=4 the forbidden
block-start union has size three; at even N>=6 it has size four. In all
cases at least three adjacent blocks are unusable, hence

    B_R*-L_R* >=6w_R*.                                  (I41.8)

Any actual row that this port-only recipe can increase at that column
must recover six U endpoints in its matching. Its inverse borrowed block
must be the unique adjacent U-U block a in R*. Thus there are at most two
marked actual directions, across all groups. All other even cycles have
no U vertices and contribute no marked direction. Their FULL unchanged
qualified baseline remains in the column. The total increase is at most

    2h w_R* =4w_R*/7 <6w_R*,                            (I41.9)

strictly within the actual missing-slot reserve.

The port-only recipe has singleton in U, whereas the nonport recipe has
singleton outside U. Their outside target sets are therefore disjoint.
The two capacities can be used in the SAME common flow of §5, with no
unproved compatibility assumption. Each old row is assigned to exactly
one of the two cases by whether C contains a nonport.

## 7. The resulting scope and the remaining scope boundary

Combining §§1–3,5–6 gives a simultaneous legal unit-row table for ALL
original-qualified R21 rows and ALL R25 rows on the full global
seven-ports-per-block graph, for every even q>=28. Pure and arbitrary
mixed/split covers are included in one table. This author derivation must
still receive independent review before any final manuscript claim.

The same dichotomy, using (I41.6), proves the r=7 two-interface-per-block
case. Section 4 independently proves r=6. Thus neither r=6 nor r=7 remains
an obstruction of this particular interface source union.

The surviving original-group direct-residual and no-same-root phenomena
are the actual R40 identities, unchanged because interblock additions do
not alter those pool ancestors' cross tests. At q=28 the named old rows
still have K=W=1. The new all-group proof does not rely on direct slack.

What is NOT obtained is a theorem for arbitrary F. The proof uses the
unique U=C7 selector, m=4, zero satellite channels, core-port adjacency,
the global count of root nonneighbors, and separation of two repair root
classes. An arbitrary graph may have multiple selected odd supports,
additional U vertices in retained cycles, active satellite channels, or
no large forced missing-slot reserve. The general actual residual
criterion remains (36.4)/(40.26); no deficient u=1 cut is constructed here.
No main-conjecture, k=3, or general residual-path completion is asserted.

All statements here are symbolic arguments. There is no finite graph-size
scan, no independent-verification label, and no Lean/CI result in this file.
