# Independent mathematical review of the proposed long-cover extension

## Provisional mathematical verdict and scope

The proposal communicated by the root agent is mathematically sound under
the explicit conditions below. This note reviews the proposed mechanism;
it does not yet bind an unpublished manuscript revision. A final manuscript
review must identify that revision by hash.

Use the exact 12-core R50+x graph from the local checkpoint. Include every
original-K-qualified R21 old row, normalized once by its complete actual W.
Add exactly the original R25 rows whose full retained even cover has between
one and five actual circles, each of length at least lambda>=128. New row
allocations must themselves have unit mass and aggregate physical-column
loads h<=1. The specified old-eight-support allocations from R50 and uniform
1/L allocation on each direction of any new support satisfy this requirement.
The baseline includes the stated R21 table, not an unspecified additional
frozen same-spectrum table.

This is a profile-wide statement: the even circles may have different
lengths, arbitrary actual tours, and arbitrary directions. It is not
restricted to five equal circles. Shorter-cover new R25 sources are outside
this new-source domain; all originally qualified R21 old rows are retained.

## 1. Complete source structure without a new support list

Satellite bridges cannot be used by a cycle. A complete R25 cover therefore
uses each of the four satellite C5s as its own odd cycle. Every other cycle
lies in the main graph consisting of twelve core vertices and the universal
ordinary clique. An induced main-graph cycle of length at least five cannot
contain an ordinary vertex, because that vertex would have more than two
neighbors within the cycle support. Every main R25 odd support is thus
contained in the twelve core vertices.

There can be at most two disjoint such core supports, since each has at least
five vertices. The R25 odd count is odd and at least five; subtracting the
four forced satellites leaves a positive odd number. It must therefore be
exactly one. Every new row has one selected induced core odd support and
the four satellites, and the original selector chooses the core support.
This argument does not assume the R50 eight-support list remains exhaustive
after adding x.

Let an old row enter one of the selected R25 pools. Its target matching D
is the consecutive deletion matching of that one core support. Thus

    m = |D|+1 = (L_support+1)/2 >=3,

and D already matches at least four core vertices. The extra borrowed pair
lies on an actual even circle of the pool cover, hence in the main graph.
The old matching is entirely in the main graph. The retained four satellite
cycles have zero I degree: each has at most one edge to that matching, while
a legal pattern needs two distinct such cross edges. Their K terms are also
zero. The only operative odd channel is the reconstructed main-graph Q.

Its support has at most 12-4=8 core vertices. Its length L_Q is at least
lambda-1. Its old even skeleton consists of the other pool circles; every
one of them has length at least lambda, and there are at most four.
These conclusions apply to **every** affected old row, not merely a named
matching or an equal-length example.

## 2. One complete loss and actual ordinary-root exits

An R25 pool root cannot be ordinary: it would be adjacent to all
2m-2>=4 remaining matching endpoints and could not be the degree-two root
of an induced odd cycle. The four satellites have no legal I outputs.
Therefore all active pool edges of an affected old row release one of its
at most eight core vertices on Q. Each release and each of the m pairs has
at most four actual directed outputs. All such outputs have one common
normalized weight c=beta_Q/W, so the actual union P_s has

    |P_s|<=32m,       ell_s<=32m c.

This counts the union of physical edges once, even when a row meets several
new support families. The complete loss is not recomputed separately by type.

Remove from the cyclic positions of Q the core positions and their two
neighboring position sets. At most 24 positions are removed. Thus at least

    g >= L_Q-24 >= lambda-25 >0

positions are ordinary vertices with both cyclic neighbors ordinary. At each
such root, every matching pair has both attachment patterns legal because
the neighbors are ordinary and the matching lies in the main graph. Both
actual output directions occur. The 4mg outputs are distinct physical I
edges: root, retained matching, actual created tour and direction distinguish
the operations. Every such output has ordinary root, so none is any R25 pool.

Restoring the single loss uniformly among all these exits gives, at every
selected exit edge,

    increment <= (8/g)c <= [8/(lambda-25)]c.

All withdrawals and restorations remain in one complete old-row equation.
Rows with zero loss remain unchanged. No W-1 normalization surplus is added
again. A local x-root restoration must not be applied a second time to the
same loss when this ordinary-root table is used.

## 3. Full receiving-column bound, including unchanged inverses

Fix an actual receiving column of the ordinary-root policy. Its retained
odd cycles are exactly the four satellites. Its matching has m-1>=2 pairs
entirely in the main graph. Its complete even family has one to five actual
circles, each of length at least lambda: rerouting on the same Q preserves
that complete length profile.

For **every** literal R21 inverse into this column, not only a selected
changed row, the reconstructed Q and matching are both in the main graph.
All their missing cross edges lie between disjoint core vertex sets. If
those sets have sizes a and b, a+b<=12, so

    r <= ab <=36.

It is not necessary, and need not be true for every receiving inverse, that
four core vertices are still matched. The universal product bound r<=36
is what justifies this complete-column estimate. Every inverse has m>=3,
L_Q>=lambda-1 and

    A_Q=Phi(E_target)<=5 lambda/[2(lambda-1)].

Its original positive-part K term therefore satisfies

    K >= (3-36/(lambda-1)) / [5 lambda/(2(lambda-1))]
      = kappa(lambda)=(6 lambda-78)/(5 lambda)>1.

All satellite terms vanish independently. Thus every literal inverse is
originally qualified, and its complete W>=K>=kappa. R21's actual inverse-slot
sum gives sum beta<=1 even when the physical circle weights differ. Hence
the complete normalized old load obeys

    H=sum beta/W <=1/kappa.

The same pointwise restoration bound applies to each selected inverse edge;
give the other inverse edges zero increment. With alpha=8/(lambda-25),

    Delta<=alpha H,
    H+Delta<=(1+alpha)/kappa.

This automatically includes every selected row, every actual circle and all
unchanged baseline old traffic at the physical receiver. It does not split
columns by support or presume a common W. New R25 traffic is zero at these
ordinary-root receivers. Pools are handled separately by the exact
proportional-withdrawal identity, using their complete old H.

## 4. The threshold and its exact residual

For real lambda>=128, direct algebra gives

    1-(1+alpha)/kappa
      = [lambda^2-143 lambda+1950]/[(6 lambda-78)(lambda-25)]
      = [(lambda-128)(lambda-15)+30]/[(6 lambda-78)(lambda-25)] >0.

At lambda=128, the constants are exactly

    kappa=69/64, alpha=8/103,
    (1+alpha)/kappa=2368/2369,
    residual >=1/2369.

These constants were checked independently with exact Fraction arithmetic.
The argument, not a finite graph sweep, covers every admitted actual length
profile. The local N=60 diagnostic is below this length threshold and must
not be described as a finite verification of the long-cover theorem. The
analytic witness with any even N>=128 does lie in this long-cover domain.

## 5. Conditions that must remain visible in the final theorem

- The graph is the exact twelve-core R50+x graph, with four bridge-attached
  satellites and ordinary vertices adjacent to every main-graph vertex.
- The new source set has full residual even-cover size between one and five,
  and every such circle has length at least lambda>=128. No restriction is
  imposed on actual tour/direction beyond legality.
- Old admission uses original K>=1, and all old row normalizations and all
  column loads use complete W on the current graph.
- Each new source row is assigned unit mass and the resulting unique actual
  pool loads satisfy h<=1. Arbitrary scalar h bounds alone do not create new
  unit rows.
- One combined loss is restored once per old row. The entire original R21
  load remains at receivers; no unaccounted additional same-spectrum frozen
  traffic is included in this certificate.

Subject to those conditions, the proposal gives a complete unit-row,
column-at-most-one table for the stated union. It does not settle all short
new R25 covers on the modified graph or the arbitrary-n permanent inequality.
