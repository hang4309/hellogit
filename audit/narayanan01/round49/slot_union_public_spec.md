# R49 public specification: unions of actual missing direction slots

DRAFTER: root. This is the public specification for independent review.
No implementation is authorized by this artifact until the independent reviewer
approves its exact hash. No graph-level or main-conjecture theorem is specified.

## 1. Analytical statement and application boundary

Fix ONE actual receiving column and ONE actual even circle R. Its actual root
adjacency word is epsilon on ZMod n, n>=4. A block starting at j uses j,j+1;
its inverse is structurally usable exactly when epsilon(j-1)=epsilon(j+2)=1.
There are two old directed-cycle slots per block. The complete R21 weight on
this circle is w_R=1/[4(n-1)Phi(E_t)], where E_t is the WHOLE actual even cover.
The original gate remains K(s)>=1, and every W_s is the COMPLETE source mass.

For a missing root neighbor z define the actual witness set

    Z(z)={z+1,z-2} x {0,1}.

This is a SET UNION of direction slots, not a labelled copy per support.
It is contained in the R44 unavailableDirections(epsilon) and has cardinality
four when n>=4. The two actual adjacent blocks incident to z start at z-1,z.
Any subset of their two direction slots each has at most four elements. If
each such actual increment is between zero and w_R, their combined increase
is at most |Z(z)|w_R, hence at most the actual structural reserve S0_R.
Qualification can remove candidates; it cannot create a third direction for
an actual block. Graph legality and this embedding of actual inverse rows
must be supplied by the analytical proof, not hidden as a formal capacity.

R49 applies this to U9/V9 at the SAME physical root9, with borrowed blocks45/57
and common missed vertex5. The graph proof gives d<=a=4, so each selected
old direction adds at most beta_s/W_s<=w_R. All four directions together use
ONE Z(5). The old rows for45 and57 have different matchings and are distinct.
No old row is copied, and no full old H_t is dropped.

## 2. General union-slot sufficient condition

Within one actual circle, let B be the actual selected adjacent blocks,
identified once. Let x_b>=0 be the TOTAL increment from every actually selected
old direction of block b. Suppose x_b<=c_b w_R, with c_b>=0 derived from the
actual net row restorations and complete W. For example, at most two directions
of bound rho_b w_R give c_b=2 rho_b. These bounds are not independent accounts
for different type labels on the same incoming old edge.

For each b give a witness set Z_b of actual unavailable direction slots.
Partition B into finite clusters C. Within a cluster the sets Z_b MAY overlap;
write Z_C=UNION_(b in C) Z_b, counting each physical direction once. The sets
Z_C of distinct clusters must be disjoint, and require the explicit local
condition

    sum_(b in C) c_b <= |Z_C|.

Then

    sum_(b in B) x_b <= |UNION_C Z_C| w_R <= |Missing(R)| w_R = S0_R.

This follows by summing the pointwise bounds over the block partition, using
the per-cluster UNION cardinality, and using the disjoint cluster-slot unions.
An explicit accounting assigns a cluster's total increase equally to all slots
in Z_C; an empty Z_C has total increase zero. This is an accounting certificate
for the already specified legal row restoration, not a max-flow existence claim.
Different actual circles have their own weights and disjoint slot identities;
sum their proven inequalities once to get Delta_t<=S0(t).

One can obtain disjoint cluster-slot unions by merging any two clusters whose
slot unions intersect, until no such pair remains. This finite merging procedure
does NOT prove the local cardinality condition after merging; that condition
must be checked structurally on the resulting union. It is precisely the place
where separate per-block proofs may be insufficient.

When all receiving columns have zero new traffic (outside pools OR inactive
pools), the whole current ledger 1-H_t=S0+SK+SW pays Delta_t. Active new pools
must be cleared/reserved separately and may not silently receive these repairs.
Every actual old direction's total loss must be restored once, before deriving
the x_b. If one old row has several active types, separate per-type d/a bounds
do not establish the required combined x_b bound. This theorem does not solve
that missing row-level step or general cross-pool residual chains.

## 3. Why unions are necessary: an unbounded word-level limitation

For n=6r, r>=1, let the zero positions be the residue class0 modulo3.
Then unavailable starts are exactly residue class1 modulo3, while all blocks
incident to a zero have starts in classes0 and2 and are structurally usable.
There are 4r such blocks and only4r unavailable DIRECTION slots. If both
directions of every selected block were assigned the upper cap w_R, the
total proposed cap would be8r w_R, twice this structural reserve. The per-zero
two-block argument cannot be summed: zeros three positions apart share witnesses.

This is an exact cyclic-word limitation on that sufficient cap certificate.
It is NOT an actual R21/R25 graph realization of all selected traffic, does not
prove any actual overload, and says nothing about SK/SW or a full-I deficient cut.
It also makes no assertion that every choice of two roots/fixed borrows fails.

## 4. Exact new Lean public interface

Implement a NEW module Narayanan49MissingSlotUnion.lean and namespace
Narayanan49MissingSlotUnion. Existing source modules are unchanged. Import the
public R44 root-word definitions/lemmas; use standard mathlib finite-set and real
sum lemmas. No axiom, sorry, private graph-capacity assumption or changed original
conjecture statement is allowed. The formalization contains FOUR public theorems
specified below; private helpers are permitted. The definitions and all public
types must be printed by the public checker, along with all four axiom closures.

### Definition: zeroWitnessDirections

For arbitrary natural n with NeZero n and z:ZMod n,

    zeroWitnessDirections z : Finset (ZMod n x Fin 2)
      = ({z+1,z-2} : Finset (ZMod n)) product Finset.univ.

This definition has no epsilon parameter and does not replace set union by a
multiset. The direction type has exactly two inhabitants.

### Theorem: zero_witness_subset

Parameters n with NeZero n, epsilon:ZMod n -> Bool, z:ZMod n.
Hypothesis epsilon z=false. Conclusion

    zeroWitnessDirections z subset
      Narayanan44RootWord.unavailableDirections epsilon.

No n>=4 assumption is needed for this subset implication.

### Theorem: zero_witness_card

Parameters n with NeZero n, z:ZMod n. Hypothesis 4<=n.
Conclusion (zeroWitnessDirections z).card=4.
It must be derived using actual ZMod arithmetic / the R44 distinct-start lemma,
not by assuming the two invalid starts distinct as a caller hypothesis.

### Theorem: two_blocks_shared_zero_budget

Parameters n with NeZero n, epsilon:ZMod n -> Bool, z:ZMod n,
claims:Finset (ZMod n x Fin 2), delta:(ZMod n x Fin 2)->Real, w:Real.
Hypotheses:

    4<=n;
    epsilon z=false;
    0<=w;
    for all alpha in claims, alpha.first=z-1 OR alpha.first=z;
    for all alpha in claims, 0<=delta alpha AND delta alpha<=w.

Conclusion is the conjunction:

    claims.card<=4;
    0<=sum_(alpha in claims) delta alpha;
    sum_(alpha in claims) delta alpha
      <= ((zeroWitnessDirections z).card : Real)*w;
    ((zeroWitnessDirections z).card : Real)*w
      <= ((Narayanan44RootWord.unavailableDirections epsilon).card : Real)*w.

The theorem derives the at-most-four count from the TWO actual incident starts
and Fin2; it must not take claims.card<=4 or the final sum inequality as inputs.
It intentionally bounds all such direction slots, so it needs no extra formal
usability or K assumption: the graph application proves the selected increments
embed into these slots and satisfy the displayed pointwise cap. Original K and
complete W are not formalized or redefined by this lemma.

### Definition: clusterSlots

For arbitrary types B,C,S with DecidableEq for each, a map blocks:C->Finset B
and witnesses:B->Finset S, define

    clusterSlots blocks witnesses c = (blocks c).biUnion witnesses.

Use finite clusters:Finset C and missing:Finset S; no ambient Fintype requirement.
Selected blocks are clusters.biUnion blocks, and selected witness slots are
clusters.biUnion (clusterSlots blocks witnesses).

### Theorem: cluster_union_budget

Parameters as above, mass cap:B->Real and w:Real. Hypotheses:

    0<=w;
    blocks of distinct c,d in clusters are Disjoint;
    clusterSlots blocks witnesses c and clusterSlots blocks witnesses d
      are Disjoint for distinct c,d in clusters;
    for every c in clusters and b in blocks c, witnesses b subset missing;
    for every selected b, 0<=cap b;
    for every selected b, 0<=mass b AND mass b<=cap b*w;
    for every c in clusters,
      sum_(b in blocks c) cap b <= ((clusterSlots blocks witnesses c).card : Real).

Conclusion is the conjunction:

    0<=sum_(b in clusters.biUnion blocks) mass b;
    sum_(b in clusters.biUnion blocks) mass b
      <= ((clusters.biUnion (clusterSlots blocks witnesses)).card : Real)*w;
    ((clusters.biUnion (clusterSlots blocks witnesses)).card : Real)*w
      <= (missing.card : Real)*w.

The two disjointness hypotheses must concern respectively the ACTUAL block
partition and the CLUSTER SLOT UNIONS; do not silently replace the latter by
disjointness of individual witnesses within a cluster. Overlap within a cluster
is allowed and essential. Use actual finite biUnion cardinalities, not the sum
of individual witness cardinalities. The local per-cluster condition is an
explicit sufficient condition, not a theorem that arbitrary graphs satisfy it.

## 5. Execution and independent checking boundary

After independent approval, the implementer compiles this exact public
interface with the pinned Lean4.36.0, preserving actual commands, exits and
complete stdout/stderr. A separate fresh-context verifier checks definitions,
types and a self-written interface wrapper using independently compiled objects.
Research-branch CI must build the new target and print/check all FOUR actual
public closures using only propext,Classical.choice,Quot.sound. The full graph
classification, current K/W, actual I legality and complete common flow remain
analytical unless explicitly formalized separately; no such further scope is
requested by this implementation order.
