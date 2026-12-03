# ROUND36 independent derivation: one joint residual network

Role: independent mathematical derivation/reviewer, not a verifier of an
implementation or a proof of the general Narayanan conjecture. Input read:
ROUND21, ROUND25, and ROUND35 §9 at parent commit
`a97010718ab3c9b8600b41ffe8529f49418384ef`.
No graph enumeration, Lean, Lake, CI, or Git mutation was performed for
this report. The formulas below are proved finite-network statements;
their feasibility on arbitrary actual graphs remains a separate task.

## 1. Actual identities, normalization, and capacities

Let S be a finite set of **distinct actual previously admitted source
rows**, each counted once. For a ROUND21 row its admission remains the
original condition K_k(s)>=1. An unexpectedly large actual I degree does
not replace that qualification rule.

If its original current weights are b(s,t)>=0 with total W_s>=1, set

    f(s,t)=b(s,t)/W_s.

Then each actual old row has total exactly one. Normalize only once,
after row identity deduplication, and include all of its current outgoing
edges in W_s. The removed mass W_s-1 is already reflected in the new
column loads. It is **not** a second budget that may subsequently be
added to reverse-flow capacity.

Let h_t be the total fixed traffic of every unmodified row, including
all other admitted mechanisms capable of entering t. Set

    c_t=1-h_t,
    r_t=c_t-sum_{s in S} f(s,t).

Assume the initial table is feasible, so 0<=c_t<=1 and r_t>=0.
The same actual target is a single vertex even when it is described by
several inverse channels, pool incidences, or prior constructions.

Choose one legal relation for each old actual row. A qualified I row
uses its actual legal I outputs. If a row belongs to several admitted
mechanisms and the proposed strategy permits their union, use that union
once; do not make separate copies of the row. Let u_st>=f(s,t) be chosen
final edge ceilings, zero on illegal edges. The unrestricted legal-edge
problem can use u_st=1 on each legal edge: row total one and target
capacity at most one make larger values unnecessary.

The result with prescribed ceilings is exact **for those ceilings**.
Failure with small chosen u_st is not failure of unrestricted joint Hall.

## 2. The exact ROUND25 group and its possible overlap with current rows

A ROUND25 group fixes the selected induced odd support Q, every other
actual directed odd cycle, and every actual directed retained even
cycle. Its two members differ only in the direction of Q. They are
different actual rows because |Q|>=5 and reversal is not identified.

For each root v in Q, both directions produce the same target:
singleton v, the unique alternating matching of the path Q-v, and all
spectator cycles unchanged. Thus the two rows have exactly the same
actual legal target set P_g, of size |Q|.

Conversely, an actual target determines U as its singleton root plus
**all** endpoints of its 2-cycles. The source has no old 2-cycles, so
U is the recovered odd support. If F[U] is not the required induced odd
cycle, or the lexicographic selector fails, the target is not in any
ROUND25 pool. If it passes, the actual induced cycle has exactly two
directions; the retained actual cycles reconstruct all remaining source
data. Therefore the group is unique. In particular,

    g!=g' implies P_g intersect P_g' is empty.

This does not make old-row budgets private: a single old I row can have
edges into several distinct P_g, and replacement edges from different
pool incidences can meet the same actual target.

Before adding rows, remove every candidate already present in the
current source set. Let d_g be the number of missing directions in a
group: 0, 1, or 2. Existing members keep their one existing unit row,
either in S or in h. The ROUND21 I family itself has m>=1 and ROUND25
has m=0, so these two original families have no common row. Overlap can
arise only when the current table already includes a ROUND25 direction
through previous work or another genuinely coincident admitted family.

For d_g=2, if an aggregate assignment x_gt has sum_t x_gt=2, give
x_gt/2 to each actual direction. Each resulting row has total one,
uses only legal targets, and their combined column load is x_gt.
For d_g=1, give the aggregate assignment to the unique missing row.
This proves grouping introduces no artificial source or orientation
multiplicity. The two-case statement presumes no asymmetric additional
per-orientation ceilings; such ceilings must instead be kept separately
or aggregated only when the same splitting argument respects them.

## 3. Exact joint residual network

Ignore groups with d_g=0. The vertices are a source sigma, the remaining
groups g, old rows s, actual targets t, and a sink tau. The arcs are:

| Arc | Capacity |
| --- | ---: |
| sigma -> g | d_g |
| g -> t, t in P_g | d_g |
| s -> t | u_st-f(s,t) |
| t -> s | f(s,t) |
| t -> tau | r_t |

The group-to-target capacity d_g is no restriction beyond the group's
total demand. One may equivalently use infinity on those arcs.
Every old row is a conservation vertex. Withdrawal from several pools
is routed through this same row vertex and must be offset by its total
forward flow. There is no separate row-surplus arc.

**Theorem.** There exists an assignment of one unit to every old actual
row and every missing new actual row, respecting the legal relations,
the ceilings u_st on old edges, and full column capacities c_t, if and
only if this residual network has flow value D=sum_g d_g.

For the forward implication from residual flow, let a_st and z_ts be
its forward and reverse amounts. Set

    f'(s,t)=f(s,t)+a_st-z_ts.

Since z_ts<=f(s,t) and a_st<=u_st-f(s,t), one has 0<=f'<=u.
Old-row conservation preserves total one. Target conservation says
that the aggregate increase of old plus new traffic is its flow to
tau, hence at most r_t. Saturation of all sigma->g arcs and the split
in §2 supply the new actual unit rows.

For the converse, do **not** naively equate signed column differences
with t->tau flows: a feasible final table may decrease some columns.
Instead form the original full assignment network, with sigma->s
capacity one, sigma->g capacity d_g, s->t capacity u_st, g->t capacity
d_g on P_g, and t->tau capacity c_t. The initial normalized table is
a feasible flow of value |S|. A final feasible assignment is a flow
of value |S|+D. Their difference in the standard residual graph
decomposes into sigma-to-tau paths of total value D plus cycles.
Cycles can be discarded. Choose simple paths: they never use an arc
entering sigma or leaving tau. Consequently the reverse old-row
source arcs s->sigma and reverse column-sink arcs tau->t are not
needed. What remains is exactly the displayed network. This proves
necessity without assuming columnwise monotonicity of the originally
proposed final table. It also proves that some feasible final table
can be chosen with every column's total old-plus-new load at least its
initial old load, although the old share at that column may decrease.

## 4. Exact cuts, with both kinds of shared budget visible

For any old-row subset Y and actual target subset Z, and group subset
X whose complete pools lie in Z, the cut inequality is

    sum_{g in X} d_g
      <= r(Z) + sum_{s notin Y} f(s,Z)
                + sum_{s in Y, t notin Z} (u_st-f(s,t)).          (R1)

Using infinity for g->t makes the premise P_g subset Z compulsory
for finite cuts. With the finite capacities d_g, minimizing each
group's side of the cut gives exactly the same conclusion: if any
target of P_g lies outside Z, leaving g on the sink side costs d_g
and is no worse; if P_g subset Z, putting g on the source side saves
d_g. Hence the strongest group subset for fixed Z consists of all
groups whose whole pools lie in Z.

For a fixed Z, minimize independently over the side of each old row.
The two possible costs are f(s,Z) and the total forward capacity of
that row leaving Z. Therefore the exact criterion is

    sum_{g: P_g subset Z} d_g
      <= r(Z) + sum_{s in S}
          min { f(s,Z), sum_{t notin Z}(u_st-f(s,t)) }
      for every actual target subset Z.                         (R2)

There is no allocation to individual pools on the right. Each old
row contributes one minimum, with its total mass in Z and all its
outgoing replacement capacities counted together. The actual target
residual r_t is also counted once.

More generally, if aggregate new edges have independent capacities
a_gt and the splitting argument remains valid, the exact left side
becomes

    sum_g max(0, d_g - sum_{t notin Z} a_gt).                     (R3)

The right side stays unchanged. This follows by choosing each
group's side independently in the same cut.

These formulas describe a common residual-flow problem; they do not
assert that all their cuts hold on arbitrary F.

## 5. The unrestricted criterion is joint Hall, not the preclear cut

Let N(s) be every permitted actual target of old row s, and use
u_st=1 for t in N(s). If N(s) subset Z, the forward capacity out of
Z is zero. Otherwise there is at least one legal edge outside Z and

    sum_{t notin Z}(u_st-f(s,t)) >= 1-f(s,T\Z)=f(s,Z).

Thus (R2) reduces exactly to

    #{s in S: N(s) subset Z} + sum_{g: P_g subset Z}d_g
      <= sum_{t in Z} c_t                                      (R4)

for all target subsets Z. Equivalently, for every old-row subset Y
and group subset X,

    |Y| + sum_{g in X}d_g
      <= sum_{t in N(Y) union (union_{g in X}P_g)} c_t.           (R5)

Partial choices of the two new directions need no separate stronger
inequality: they have the same neighborhood, so including all
missing directions of a chosen group only strengthens its demand.
For zero fixed load c_t=1 this is ordinary Hall for the deduplicated
actual source union. If c_t is fractional, it is the corresponding
exact fractional assignment condition with the frozen traffic held
fixed. A successful full weighted table still supplies the usual
cardinality Hall proof for the combined admitted rows; failure while
holding h fixed does not rule out rerouting those frozen rows.

## 6. Missing-block resources are actual-column resources

ROUND35 §7 assigns at most 2 w_R to each invalid adjacent block of
one fixed actual target cycle R. A resource is identified by the
triple (actual target t, actual R in t, actual adjacent block b_k).
It is not identified by an originating group or by an old row.

One rigorous implementation first divides this single resource
among its structural claimants as in ROUND35: each claimant's each
old orientation receives at most w_R/c_k, where c_k<=2 is the total
number of structural claimants in this actual column. Only after
this division may those independent edge increment caps be used to
define u_st. If b_st is the original unnormalized I weight and f is
its row normalization, a permitted ceiling has the form

    u_st=b_st+(sum of the allocated caps for this actual edge).

Both b_st-f_st and the allocated cap are then in the *forward edge
ceiling*. The actual residual r_t is still enforced independently;
it is not a second additive resource. Any already admitted non-I
traffic must be present in h_t or in the other modified actual rows.

If flexible sharing of a missing-block resource is desired rather
than the fixed c_k split, use one resource vertex with capacity
2 w_R to its actual target and legal claimant-to-resource arcs.
Do not collapse this coupled resource into several independent
edge ceilings of size 2 w_R. For such an expanded resource network
the general min-cut theorem is still exact, but the compressed
formula (R2) applies only after a justified fixed allocation or
an explicit elimination of the resource vertices. Existing loans
also require their own current-flow decomposition and reverse arcs.

## 7. Relation to (35.22), and the first graph-theoretic gap

Equation (35.22) is exact for its **restricted** strategy: first
delete all prescribed old traffic into a fixed union C, then restore
row losses only through increments to targets outside C, leaving
the remaining current traffic fixed. With an unnormalized row,
its restoration demand is max(0,L_s-(W_s-1)); the excess is spent
there once. After the unit normalization of §1, a mandatory deletion
of old mass L_s instead has demand L_s. Neither version permits
counting that same excess again as additional reverse capacity.

The joint residual network prescribes no such deletion and lets a
target in another candidate pool be an internal relay:

    new group -> pool column -> old row -> another pool column
              -> another old row -> ... -> a column residual.

All backward steps withdraw actual current weight and all forward
steps use actual legal edges. A replacement reaching another pool
does not by itself create a contradiction; that target need not be
precleared at all. Therefore failure of (35.22), or failure under
chosen finite increment ceilings, cannot be labelled failure of the
unrestricted common Hall condition (R4)/(R5).

The remaining mathematical task is structural: prove enough actual
legal paths to residual columns, or exhibit an actual F and an
explicit violating target cut Z with all its true inverse rows,
their original K qualification, their actual outgoing edges, all
spectator directions, and full existing loads accounted for. This
report does not supply that graph theorem. It supplies the exact
criterion such a theorem must satisfy, and removes neither the
arbitrary-F obstruction nor k=3/nonempty-residual-path obligations.
