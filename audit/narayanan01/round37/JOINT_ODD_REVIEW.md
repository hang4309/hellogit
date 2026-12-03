# ROUND37 independent structural derivation: sparse actual-cycle reserve and joint restoration

Starting research HEAD: `5e092666c464e0a037bc4f7171c4aeac1610178e`.
This exploratory derivation is by the `joint_odd_bridge` agent. It is a
mathematical contribution for independent review, not a self-certification
of the final ROUND37 manuscript. No Lean/Lake/CI was run here.

The original target is unchanged, and remains open. This note concerns
only selected original ROUND21 rows and selected ROUND25 groups, in a
connected actual complement graph F. Actual directed cycles are retained;
reverse directions are distinct. It uses the exact inverse, qualification,
and selector definitions of ROUND21/25/27/32 and the residual interpretation
of ROUND36. It does not replace the original K gate by actual degree.

## 1. A column lemma that avoids demanding an exit from every induced C5

Fix an actual I target t, its singleton v, and one of its actual directed
even cycles R=(r_0,...,r_{q-1}), q even and at least four. Set

    eps_j = 1(v r_j in F),  a_j = eps_{j-1} eps_{j+2}.

The adjacent borrowed block b_j={r_j,r_{j+1}} is usable iff a_j=1.
Each usable block has at most two old odd-cycle directions. All these
inverse edges have the same original weight

    w_R = 1 / [4(q-1) Phi(E_t)].

Suppose one inverse reconstructs an **induced old odd cycle of length at
least five**, so q>=6. Rotate its borrowed block to positions q-2,q-1.
The actual root word must be

    (1, 0, ..., 0, 1, eta, theta),

where the first path has q-2 positions, including its two endpoint ones,
and eta,theta are arbitrary. This conclusion uses inducedness of the OLD
cycle; it is not the ROUND25 recovered-support condition.

A usable block is the same thing as an ordered pair of ones separated by
three positions in the actual cyclic word. Therefore:

* q=6: exactly two usable blocks, the borrowed block and the opposite
  internal block. This is independent of eta,theta.
* q>=8: exactly one usable block, the original borrowed block.

Proof: the certain ones occur at 0 and q-3. For q=6 their distance is three
in both directions; for q>=8 it is three in only the direction from q-3
to 0. Either optional one at q-2 or q-1 is not at cyclic distance three
from any other one. This checks q=6 separately and includes q=8.
Chords of R do not create further inverse blocks; only actual adjacent
blocks and the root word matter. Chords may exclude an induced inverse,
which only strengthens the estimates.

Now distinguish, **edge by edge**, among the current normalized I weights
through this R:

* U_R: weights whose removed old cycle is induced and has length >=5;
* H_R: all other I weights through R.

If U_R=0, H_R<=2q w_R by the original formal inverse bound. If U_R>0,
the preceding word classification gives

    H_R + U_R <= 4 w_R,    q=6,
    H_R + U_R <= 2 w_R,    q>=8.

Since U_R is nonnegative and bounded by the same total, it follows that

    H_R + 3 U_R <= 2q w_R.                       (J1)

For q=6, use H_R+3U_R <= 3(H_R+U_R)<=12w_R. For q>=8 use the bound
6w_R<=2q w_R. Every actual orientation is counted, and normalization only
decreases its original weight. Summing over ALL retained actual even
cycles, with the original identity sum_R 2q w_R=1, gives

    H_t + 3 U_t <= 1.                            (J2)

This is a simultaneous statement about the actual target, not a separate
budget for each pool or each old row. Some induced edges and some other
edges may belong to the SAME old row. No row-level classification is used.

### 1.1 Triangle edges with a missing borrowed endpoint

There is a second, different class of edges that can remain in place. If
q=4, the reconstructed old odd cycle is a triangle. If at least one
borrowed endpoint is not F-adjacent to the root, the actual C4 root word
has at least one zero. A zero at position j makes both blocks j+1 and
j-2 unusable; these are distinct modulo four. Thus there are at most two
usable blocks, and all formal I traffic through this R totals at most
4w_R, compared with its budget 8w_R.

Let T_R be the normalized weights of these triangle edges, L_R those of
the induced-long edges in Section 1, and H_R the remaining weights.
T_R can be nonzero only for q=4, and L_R only for q>=6. Combining the
triangle bound with (J1) gives the more useful simultaneous inequality

    H_R + 2 T_R + 3 L_R <= 2q w_R,
    H_t + 2 T_t + 3 L_t <= 1.                    (J2a)

The zero-domino collision test says the borrowed pair contains d-2 root
neighbors. Consequently ALL triangle collision edges with d=2 or d=3
belong to T; no matching-universal-neighbor hypothesis is needed there.
The only remaining triangle collision edges have d=4 and both borrowed
endpoints adjacent to the root. These have an all-ones C4 root word.
In particular the earlier m=3,d=3,c=3 cone exception requires no
withdrawal under (J2a), even with other allowed competing traffic.

## 2. Local restoration for the remaining edges, allowing long chorded cycles

For an actual old row s, let C_i be any selected odd cycle, v a root on it,
and x,y its two neighbors in the ACTUAL selected cyclic order. In this
section assume x and y are F-adjacent to every endpoint of the old
m-pair matching M. C_i need not be a triangle or induced. Then every pair
p in M gives two legal cross patterns and two directions per pattern:
exactly FOUR distinct actual output columns rooted at v.

Assume at least one such output is a true ROUND25 collision. Put
 d=d_F(v,V(M)); let n_j count matching pairs containing j neighbors of v.
The exact induced-path inverse implies d=2,3,4 and the two surviving root
neighbors lie in different matching pairs. Thus:

| d | Forced pair types | Max genuine collision pairs c | Outside choice |
|---|---|---:|---|
| 2 | n_1=2, n_0=m-2, n_2=0 | 2 | both type-1 pairs |
| 3 | n_1=3, n_0=m-3, n_2=0 | 3 | one type-0 pair |
| 4 | n_2=1, n_1=2, n_0=m-3 | 1 | both type-1 pairs |

For d=2 use the previously proved fixed-endpoint induced-path bound.
For d=4, two type-2 pairs would leave the surviving neighbors in one pair,
which is impossible; the unique type-2 pair is the only collision candidate.
These bounds also hold after restricting to a subfamily of selected groups.
Use the least available pair(s) under the fixed vertex order. For m>=4,
the d=3 choice exists.

Every chosen output lies outside **all** ROUND25 pools, because its root
has respectively 1,3,3 remaining matching-neighbors instead of exactly two.
This conclusion is independent of the recovered support, direction,
selector, and which group is selected. Other legal outputs of the same
row can still enter other pools; we have not excluded them.

Let

    w_i = 1/[4 L_i A_i],  h_m = 2/(2m-1),
    W_s = complete original I-row mass >= K(s) >= 1.

Normalize ONCE: f_st=beta_st/W_s, using every old channel. If at the chosen
root we withdraw at most fraction h_m of every selected collision weight,
the total root loss is

    ell_(s,i,v) <= 4 c h_m w_i/W_s.               (J3)

For d=2 or 4, spread this loss equally over the eight actual outputs of the
two type-1 pairs. Each selected borrowed pair has one root-missing endpoint.
The shared ROUND35 cap is at least w_i/2 per old orientation, since an
invalid block has at most two structural claimants. The required increments
are at most

    ell/8 <= c h_m w_i/(2 W_s)
            <= 2w_i/7      (d=2,m>=4),
            <=  w_i/7      (d=4,m>=4),          (J4)

which fit w_i/2. This argument does NOT assume the old cycle is induced;
chords can make the invalid-block claim shared, and the factor 1/2 protects
that case.

For d=3, use the four outputs of one type-0 pair. Both borrowed endpoints
are missing from the root, so the two missing-block claims are exclusive;
the available increment is 2w_i per old orientation. Here

    ell/4 <= c h_m w_i/W_s <= 6w_i/7 < 2w_i.     (J5)

For m=3 the same two-type-1-pair recipe also works when d=2 or d=4:
then c<=1, h_m=2/5, and every increment is at most w_i/5<w_i/2.
The d=3 recipe needs a type-0 pair, and is not asserted when m=3.
Remaining triangle H edges always have d=4 by Section 1.1, so they do
not suffer this m=3 exception.

These conservative bounds do not spend W_s-1 a second time. The original
K gate is maintained, and no part of the V-H correction is counted again.

Distinct roots have distinct singleton vertices. Distinct operated odd
cycles have distinct retained odd supports. Thus two restoration recipes
inside ONE actual old row never increase the same actual edge twice. Its
total loss is the sum over its affected roots and channels, and its total
restoration is exactly that sum.

At a fixed actual outside column, however, different rows may share a
borrowed block or claim the same invalid block. Use the fixed ROUND35
allocation for the actual triple (t,R,invalid block), across both old
orientations and every pool description: resource 2w_R, at most two
claimant blocks, each orientation gets w_R/c. Equations (J4)-(J5) stay
within those already shared caps. All unchanged original I baselines,
including both reserved classes T and L, are retained. Therefore the whole actual
column remains at most sum_R 2|R|w_R=1. No additional frozen non-I traffic
or previously spent cap is silently allowed.

## 3. Simultaneous theorem combining both mechanisms

Select any distinct original qualified ROUND21 actual rows, with their
complete original I weights beta, and normalize each once to f=beta/W.
Select full ROUND25 groups, with both actual source directions jointly
assigned once. The current baseline same-spectrum table consists exactly
of the normalized selected ROUND21 rows. An already admitted ROUND25 row
may be jointly recomputed as part of this full two-direction assignment,
but its prior traffic is then replaced in full; it is not silently omitted.
If previously admitted ROUND25 traffic is instead frozen, it must be
included as actual load in the general ROUND36 residual criterion. The
unadjusted sparse reserve below does not cover arbitrary such frozen load.

For each old edge entering a selected pool, mark it L if the removed old
cycle is induced of length >=5. Mark it T if the removed old cycle is a
triangle and at least one borrowed endpoint is not F-adjacent to the root.
Mark all other edges H. Assume:

1. For EVERY H collision root, its two actual cyclic neighbors are
   F-complete to its old matching.
2. At an H collision root with d=3, m>=4. (For d=2 or 4, m=3 is allowed.)

There is no matching-universal-neighbor assumption on T or L collision roots.
There is no requirement that a row have only one colliding root or only
one active odd-cycle channel. Other old rows need not obey a global cone
condition. These are structural hypotheses, not assumed residual cuts.

**Theorem.** The selected old rows and new groups have a common weighted
Hall certificate on their actual legal columns.

Proof. At a group column t in P_g let h_t=2/|U_g|. Hence h_t<=2/5,
and for any incident old row h_t<=h_m. Add new group mass h_t. Leave every
T and L edge unchanged. Multiply every H edge at this column by 1-h_t. Restore
the loss of each old row by Section 2, root by root, and add all its losses
only once. The restoration columns lie outside all ROUND25 pools and are
simultaneously safe by the actual-column cap ledger just proved.

At a selected pool column, equation (J2a) gives

    final = (1-h_t) H_t + T_t + L_t + h_t
          <= (1-h_t)(1-2T_t-3L_t) + T_t + L_t + h_t
           = 1 + (2h_t-1)T_t + (3h_t-2)L_t <= 1. (J6)

Equivalently this is an explicit residual flow: send h_t H_t through the
reverse arcs of H edges, and send h_t(1-H_t) directly to the sink. The
direct amount fits the ORIGINAL residual 1-H_t-T_t-L_t, since (J2a)
and h_t<=2/5 imply T_t+L_t <= (1-h_t)(1-H_t). Send the received row losses to the
chosen outside columns. There is no source-row surplus reservoir.

Each old row remains exactly one, and each group has total two. Split its
group flow equally between its two actual source-cycle directions, counting
each actual row once. Original ROUND21 and ROUND25 sources are disjoint by
m>=1 versus m=0. The group columns are
disjoint by the ROUND25 reconstruction, while all potentially shared
old rows and outside columns were kept single throughout. This constructs
one flow and verifies all the selected unrestricted joint Hall cuts
(36.4)/(36.5), without enumerating target subsets.

Groups of support five are allowed: all their T and L edges stay in
place, and their H roots with d=2 or 4 use the m=3 variant above. In
particular arbitrary triangle T traffic and matching-universal-neighbor
triangle H traffic are covered. The still excluded local type is m=3,
d=3 for a remaining chorded-long H root.

## 4. What this adds and what it does not settle

The theorem strictly extends the ROUND36 cone condition in two directions:

* An induced old C5 or any longer induced odd cycle may collide with
  arbitrary matching adjacency at its two neighbors. Its edge remains
  in place; a forced same-root escape is not required.
* Triangle collision roots with d=2 or d=3 require no matching-universal
  neighbors at all. The missing borrowed endpoint exposes a whole-column
  reserve that protects all their current weight, including m=3.
* The remaining handled old cycle may be chorded and arbitrarily long,
  and several roots/channels of one row may collide. It suffices that
  each such collision root have two matching-universal cyclic neighbors.
  A checkable stronger condition is that non-universal vertices form an
  independent set in the actual cyclic order; universal roots themselves
  have degree 2m>4 and cannot collide.

An induced-only table has easy direct spare capacity. That special case
is NOT the reason for claiming progress here: (J2)-(J6) allow arbitrary
simultaneous competition from the handled part, including columns it can
saturate before reserving new mass, and restore the combined losses through actual shared
columns. The proof is a mixed-column weighted reserve, not a collection
of independent per-pool assignments.

The global I relation can still send an old row into several different
pools; only the specific replacement choices in Section 2 are proved
outside all pools. A different pair satisfying the same-root cross-edge
test may still land in another pool, exactly as in ROUND36.

First remaining structural obligation: a true pool edge whose removed
old cycle is a triangle with d=4 and both borrowed endpoints seen, or a
chorded long odd cycle outside the proved reserves, with at least one
of the two cyclic neighbors NOT matching-universal. Also still excluded
is the m=3,d=3 remaining chorded-long case. Such an edge has no reserve
guaranteed by the displayed marked classes, and the four legal outputs
at our selected pair need not exist. The original K gate sums all channels
and does not currently force the missing root-local legality. One must
find shared escapes or real residual relays, or exhibit a genuine
all-legal-edge deficient cut. No such unrestricted failure cut is asserted
here. General F, k=3, remaining nonempty residual-path classes, and the
main permanent/Hamilton-ordering inequality remain open.


## 5. Strongest statement: an actual-cycle sparse-word theorem

The preceding explicit classes are sufficient conditions for a more
flexible actual-cycle reserve. At a pool column t let h=h_t, and let
b_R be the number of structurally usable adjacent blocks of its actual R.
If b_R <= q(1-h), all incoming I edges through R can be left unchanged:
their total is at most 2b_R w_R <= (1-h)2q w_R. Mark the entire R in this
way, keep every other R as handled, and sum to obtain

    H_t + U_t/(1-h) <= 1.

The same final calculation gives (1-h)H_t+U_t+h<=1. This is a local
cyclic-word condition, not an assumed global Hall inequality. Handled
root losses may again be bounded using 2/(2m-1) and restored as in
Section 2. Here full groups use h=h_m. A smaller demand for genuinely selected
actual directions would only improve the inequality, provided the current
baseline still contains all other traffic and no prior direction is
silently dropped.

A simple sufficient word condition is: R has any root-nonneighbor and
q<=2m-1. One zero eliminates at least two distinct blocks for every even
q>=4, so b_R<=q-2<=q(1-h_m). Since q is even and 2m-1 odd, this is
q<=2m-2. It covers some chorded long cycles too. The T/L theorem above is a transparent corollary. No arbitrary word
satisfying neither this test nor the exact sparse inequality is claimed
safe.


Here is the exact structural theorem in one statement. For each selected
actual pool column t, set h_t=2/|U_g| and classify each actual retained
R as sparse iff b_R<=|R|(1-h_t). Let every old edge through such an R
belong to U, and every remaining edge to H. Assume every root of any
actual H collision edge has its two actual old cyclic neighbors complete
to the matching, and that either m>=4 or (m=3 and d is 2 or 4).
The selected normalized old I rows and new groups have a simultaneous
flow. At every pool column its load is

    (1-h_t) H_t + U_t + h_t <= 1,

by the cycle-by-cycle sparse reserve, and at every changed outside
column it is at most one by the shared invalid-block restoration from
Section 2. Each actual old row loses and gains its full sum exactly once.
This is a joint full two-direction assignment, with both actual rows
counted once. A smaller demand can be used for a selected set of actual
directions only when no existing same-spectrum traffic has been omitted.
In particular, an already admitted direction cannot simply disappear from
the current load. Frozen prior ROUND25 traffic requires the general
ROUND36 residual ledger and is not covered by this unadjusted theorem.

Every old induced-long collision edge is sparse because q=6 gives
b_R=2<=q(1-2/5), and q>=8 gives b_R=1. Every triangle edge with one
missing borrowed endpoint is sparse because b_R<=2<=4(1-2/5).
Triangle dense edges must have all four root adjacencies and therefore
d=4; the m=3 restoration is available. The remaining dense edges can
still involve long chorded old cycles, and their replacement choice
must be justified at ALL colliding roots, not one representative root.

This theorem is structural and unbounded in the matching size, odd
cycle lengths, even skeleton, number of selected rows/groups and graph
order. It is not a proof that every original-qualified row satisfies
the dense-root hypothesis. The exact first remaining obligation is a
dense actual-cycle collision at a root without the two matching-complete
cyclic neighbors, or the m=3,d=3 dense long-cycle case. A universal K-based
exclusion or a common relay/escape for those cases is still missing.
