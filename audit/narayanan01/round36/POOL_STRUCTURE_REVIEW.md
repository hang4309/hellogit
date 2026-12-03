# ROUND36 structural exploration: two real pools, one shared old row, and a relay

Date: 2026-12-04 (UTC+8). Parent baseline: `a97010718ab3c9b8600b41ffe8529f49418384ef`.
Role: independent exploratory drafter. This is not a certification of the parent's manuscript.
Read ROUND21, ROUND25, ROUND27, ROUND28, and ROUND35 §§7–9. No Git mutation,
Lean, Lake, CI, or graph-order sweep was performed for this report.

## A. A structural replacement theorem, valid for every matching size m >= 5

Consider a ROUND21-qualified old row s with exactly one selected triangle
C=(v,a,b), with all other selected odd cycles induced of length at least five.
Suppose a and b are F-adjacent to every endpoint of the old matching M,
where |M|=m>=5. Let the retained even family E be arbitrary. Assume the
original ROUND21 gate K_k(s)>=1, without replacing it by an actual-degree test.
Put A=Phi(E)+2/3 and w=1/(12A), the original weight of each triangle-channel edge.

All possible ROUND25 collisions of this old row must consume C: consuming
any other odd cycle would retain a triangle, which ROUND25 forbids in its
source cover. The roots a,b each have matching degree 2m>4, so neither can
give a collision. Thus only root v can collide.

Write d=d_F(v,V(M)). A true collision requires d in {2,3,4}; if d lies
outside this set there is nothing to repair. ROUND27/28 bound the numbers
of collision pairs by c<=2,3,2 respectively. All four actual I outputs
at (v,p) are legal for every p in M, since a,b are adjacent to both endpoints
of p. Consequently the complete collision mass of this row is at most
4cw, before any normalization.

A matching pair q having no F-neighbor of v among its endpoints is called
double-missing here. There are at least m-d such pairs. Its four root-v
outputs are actual legal directed C4 targets. In each of those actual C4s,
v is adjacent to a,b and to neither endpoint of q. Hence q is the unique
structurally usable inverse block of that C4. It has at most the two old
triangle orientations as ancestors. The ROUND35 double-missing cap gives
an increment of 2w to each of these two old orientations, **per actual
target**, with the same two missing inverse blocks paid once.

Choose outside replacements as follows.

| d | collision-pair bound | double-missing pairs outside every ROUND25 pool | available increment |
|---|---:|---:|---:|
| 2 | 2 | at least m-2-2=m-4>=1 | four outputs from one pair, each capped by 2w: 8w >= 4cw |
| 3 | 3 | at least m-3>=2 | four outputs from each of two pairs: 16w >= 4cw |
| 4 | 2 | at least m-4>=1 | four outputs from one pair: 8w >= 4cw |

For d=2 discard the at-most-two pairs satisfying even the necessary fixed-endpoint
induced-path test, not merely the pairs entering a currently selected group.
The remaining pairs cannot enter any ROUND25 pool. For d=3,4 a double-missing
borrow leaves respectively three or four root neighbors in the remaining
matching, so its output is outside every ROUND25 pool immediately.

Normalize the complete actual old row once, f(s,t)=w_I(s,t)/W_I(s), with
W_I(s)>=K_k(s)>=1. Deleting all its genuine collision edges costs at most
4cw; partially withdrawing them costs less. The displayed outside increments
therefore restore the exact withdrawn mass. A deterministic allocation can
fill the chosen outside edge caps in fixed target order until that loss is
restored. No surplus W_I-1 is counted again after normalization.

This works simultaneously for all such rows: at one actual target and one
actual new C4, only the two old triangle orientations can claim that C4's
double-missing slots. Both claimants together use at most 4w of increments
in addition to at most 2w of baseline. Every other retained even cycle's
unchanged baseline remains charged in ROUND21's full column budget. Summing
the actual-cycle budgets gives at most one, as in ROUND35 (35.18).

The statement is an unbounded sufficient structural theorem, not a general
Hall theorem. It applies to a selected old-source domain consisting of
these rows together with arbitrary qualified rows having no collision in
the chosen pool union. More generally it applies whenever every old row
that needs alteration has this property. If another admitted layer enters
one of the replacement columns, its actual load must also be reserved;
this proof does not spend the same residual twice. The usual k>=5 I/zero-domino
joint domain excludes the recorded one-odd/modern/component channels by
the existing spectrum/connectivity hypotheses.

## B. A genuine two-pool theta graph: complete definition

Fix any integer b>=3, put m=2b, h=m-2, and N=2m-1. The core vertices are

    v, a, b0; p0,p1; q0,q1; x_j,y_j (1<=j<=h).

The name b0 denotes a vertex; b is the integer parameter. The old matching is

    M = {p0p1, q0q1} union {x_j y_j:1<=j<=h}.

Use p={p0,p1}, q={q0,q1}, r_j={x_j,y_j}. On {v} union V(M), place exactly:

- all matching edges;
- v-x_1 and v-y_h;
- y_j-x_(j+1) for 2<=j<h;
- y_1-p0, p1-x_2, y_1-q0, q1-x_2.

There is no direct edge y_1-x_2 and no other edge within this theta support.
Add the edge a-b0 and join each of a,b0 to every vertex in {v} union V(M).
Thus C=(v,a,b0) is a triangle, and a,b0 are universal in the core.

Add b disjoint induced C4s E_1,...,E_b, and four disjoint induced C5s
S_1,...,S_4. Attach each of these b+4 satellites to v by exactly one
bridge to one fixed satellite vertex, with no other cross-edges. F is
connected. Put all core labels before satellite labels in the fixed order.

This is a real simple undirected graph F; set G to its complement. Its
order is (2m+3)+4b+20=8b+23, which is unbounded. The b C4 satellites are
induced and have no complete joins to the core; this is not ROUND35's
B-K4 complete-join construction.

Two induced odd supports are

    U_p = {v} union (V(M) minus p),
    U_q = {v} union (V(M) minus q).

Their directed cycle orders, up to reversal, are respectively

    (v,x1,y1,q0,q1,x2,y2,...,xh,yh),
    (v,x1,y1,p0,p1,x2,y2,...,xh,yh).

Both have length N. At root v their alternating matchings are M minus p
and M minus q. The canonical ROUND25 selector chooses either recovered
support over all four S_h, because all its vertices precede satellite labels.

Any induced odd cycle of length at least five in the core avoids a,b0,
since each is universal there. The theta graph has exactly three simple
cycles: U_p, U_q, and the even C6 using both three-edge detours between
y1 and x2. Thus U_p,U_q are the only eligible core odd supports. Bridge
edges cannot belong to any cycle.

It follows that every ROUND25 zero-domino source on F has exactly the five
odd supports U_p or U_q and S_1,...,S_4. The leftover core vertices are
{a,b0,p0,p1} or {a,b0,q0,q1}, each inducing K4; a zero-domino source must
use one of its six actual directed Hamilton C4 tours. It also retains
one of the two directions of every satellite C4. Hence the orientation
groups number

    2 support choices * 6 actual K4 tours * 2^b even-satellite directions * 2^4 odd-satellite directions.

Each group consists of precisely the two orientations of its chosen
induced N-cycle, and has N distinct root columns. Distinct groups have
disjoint actual target sets by the exact ROUND25 inverse; they may share
old I ancestors and outside replacement targets.

## C. Every qualified old inverse into every pool, including all tours

Fix any actual pool column belonging to U_p (the U_q case is symmetric),
root u in U_p, actual directed C4 R on {a,b0,p0,p1}, and arbitrary retained
satellite directions. A retained satellite C4 supplies no I inverse:
u sees at most one of its vertices. The only possible newly-created even
cycle is the displayed actual R.

For an inverse using adjacent block p in R, the reconstructed triangle is
(u,a,b0), and its old matching is D_u(U_p) union {p}. Such an inverse exists
exactly when p is adjacent in the actual R; four of the six directed K4 tours
have this property. Both old triangle orientations occur. The root matching
degree is d=2, except d=3 at u=y1 or u=x2. The two other triangle vertices
are universal to all 2m matching endpoints. Thus

    r = 6m-(4m+d) = 2m-d,
    A = Phi(E_1,...,E_b)+2/3 = (2b+2)/3 = (m+2)/3,
    K_5 = (m-r/3)/A = (m+d)/(m+2) >= 1.

The C5-channel lower bounds vanish: each satellite has at most one edge
to the old matching. Its actual I channel also has no legal cross-pairing.
The triangle has 4m outputs at root u and 2d outputs at each of a,b0;
therefore

    D=4m+4d,
    w=1/[4(m+2)],
    W_I=(m+d)/(m+2)=K_5.

This counts actual directed outputs; the two cross patterns at root u have
different edge sets, and each has two different directions. Other roots
have different singleton paths, so no duplicate outputs were added.

An inverse borrowing {a,b0} would require u adjacent to both p0 and p1;
no u in U_p is. For any cross block, the retained triangle has form
(u,p_j,a) or (u,p_j,b0). This is possible only at u=y1 or u=x2, where
u is adjacent to that p_j. In the reconstructed matching, the matching
degrees of the triangle's vertices are respectively 3,2,2m. Consequently

    r_cross=6m-(2m+5)=4m-5,
    K_cross=max(0,5-m)/(m+2)=0, since m>=6.

The four C5 lower bounds again vanish. These structural inverse identities
are excluded by the original K gate, not by discarding an inconvenient
actual row. This covers every adjacent block of every actual R, including
the two tours where p is not adjacent. Those two tours have no qualified
I inverse at all.

Thus every qualified old inverse into any zero-domino pool is a triangle
row covered by theorem A, and every other qualified ROUND21 row has no
edge into any such pool. For fixed u and an actual R containing p, its
normalized I load is exactly

    2w/W_I = 1/[2(m+d)].

For an R not containing p, it is zero. These are all qualified old I
ancestors, not a selected representative. The spectator directions never
change the legality, gate, weight, or actual-target reconstruction.

This family therefore has an explicit joint certificate for all its
ROUND21-qualified old rows and all its ROUND25 zero-domino rows. It does
not cover every negative full-cover source on this F, nor prove the main
inequality even for this graph family.

There is substantial direct column slack in this example: after normalization,
uniform new load 2/N plus old load at most 1/[2(m+2)] is less than one.
Therefore the example is **not** a separation from the earlier exact
current-column slack criterion, and does not show that augmenting is
necessary. The new unbounded theorem A supplies the simultaneous structural
repair beyond this convenient witness; the witness makes the cross-pool
identities and relay literal, without fake pool accounts.

## D. Same old row, two genuine pools, and one actual shared replacement

Fix every satellite direction. Let s+ and s- be the two orientations of
the triangle (v,a,b0), with matching M and even family E_1,...,E_b. They are
two distinct actual old rows, each with K=W=1. At root v, borrowing p gives
four actual targets across four U_p tour groups; borrowing q gives four
actual targets across four U_q tour groups. Each one of s+,s- therefore
meets eight actual groups, while its row budget remains one.

Take r=r2. Since h=m-2>=4, neither endpoint x2,y2 is a neighbor of v;
the pair is double-missing. The theta-cycle classification proves that its
support {v} union (M minus r) is neither U_p nor U_q and is not an induced
odd cycle. It is outside the
entire union of ROUND25 pools.

For each of the four actual r-output tours, both s+ and s- are ancestors.
Their original weights are w each. The mixed C4 has a,b0 as its only
F-neighbors of v; hence r is its only usable inverse block and these are
its exactly two qualified I ancestors. No satellite C4 inverse exists.
Its normalized current load is 2w. It can receive increments of 2w from
each of s+,s- simultaneously, total 4w, and remains at load 6w<1.

In particular, full clearing would delete 8w from each actual row s+/s-
over the two pool supports, and the four r-output targets, each incremented
by 2w, restore exactly 8w per row. An analysis separately charging the
U_p and U_q pool origins would count the same actual row and the same
four replacement columns twice; the stated construction does not.

## E. A literal short residual chain through a second pool

Choose one actual root-v target t_p from borrowing p, one t_q from borrowing
q, and one t_r from borrowing r2. Let g_p and g_q be their actual U_p and U_q
orientation groups. For every 0<epsilon<=w, the directed residual chain is

    new group g_p -> t_p -> s+ -> t_q -> s- -> t_r -> sink.

The arrows t_p->s+ and t_q->s- withdraw epsilon of existing weight. The
arrows s+->t_q and s-->t_r add epsilon along actual legal I edges. The
increment caps are 2w and the reverse capacities are w. The endpoint t_r
has residual 1-2w>=epsilon. At t_q the added and withdrawn amounts cancel;
it is genuinely a column of the *other* selected zero-domino pool, not a
newly named copy of that column. Each of s+ and s- has net row change zero.

To embed this chain in a full table with every new group at demand two,
start with the normalized I table and uniform new weight 2/N at all pool
columns (already safe by C). Choose another root column z in T_(g_p),
decrease g_p's weight there by epsilon, and send the same amount along
the displayed chain. Take epsilon=w; since w<2/N, nonnegativity holds.
All other group supplies remain two; g_p also remains two. Split its
aggregate weight equally between its two actual old-cycle orientations:
each has the same legal root set and total one. Column z loses weight;
t_p's new addition replaces the withdrawn old weight; t_q has net zero
change; and t_r uses actual residual. No capacity is counted per pool.

This is a fully specified real-graph intermediate-pool relay. It proves
that a universal assertion that replacement targets can never land in
another ROUND25 pool is false. It does not prove that a relay is necessary
in this graph, nor that every arbitrary-F residual cut is feasible.

## F. Failed routes and first boundary

1. Universal nonlanding fails: both p and q are double-missing at v, yet
   borrowing either lies in a different legitimate pool. The fixed-endpoint
   lemma permits two such pairs, and the theta support attains two.
2. Replacing the whole general problem by this witness's direct slack would
   be inadequate. Its sparse satellite joins make actual I loads small.
3. The cone theorem uses the two universal triangle vertices critically:
   they make every double-missing pair produce four legal outputs. In a
   general old odd cycle, a root may have double-missing pairs with no
   legal cross-pairing, and no proved lower bound on outside replacement
   supply follows from the candidate count alone.
4. The theorem requires m>=5. It neither silently adds m=3,4 nor replaces
   the original qualification gate K>=1 by W>=1. Higher odd-cycle channels,
   other qualified inverse configurations, shared k=3 targets, nonempty
   residual paths, and the main conjecture remain open.

These are analytic constructions. Any separate finite implementation
can check identities but cannot establish the all-b or all-m statements
by extrapolation.
