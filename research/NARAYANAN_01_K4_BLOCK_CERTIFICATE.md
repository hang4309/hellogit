# A single K4 block with arbitrary bipartite attachments

Status: a complete grouped signed-count proof for the stated arbitrary-size subclass; a separate fresh-context mathematical review found no P0/P1 defect within this scope. This is not a proof of the full Narayanan inequality. It does **not** supply a local reversible map that composes over an arbitrary tree of nonbipartite blocks. No novelty claim or new literature search is made.

The signed configuration identity and cycle conventions are those in the [first-round complement note](NARAYANAN_01_COMPLEMENT_CANCELLATION.md). Publication/review scope is recorded in the [round-2 audit](../audit/narayanan01/round2/README.md).

## 1. Theorem and scope

Let F be a finite simple graph and G its complement. Suppose F has a distinguished block B which is K3 or K4, and every other block of F is bipartite. Then

\[
\operatorname{per}(I+\operatorname{Adj}G)\ge H(G),
\]

where H counts ordered Hamilton vertex lists and H(empty)=1.

Here bridges and isolated vertices may be regarded as degenerate bipartite blocks. There is no bound on the number, size, or structure of the bipartite blocks, or on the number of cut vertices of B. Several different bipartite branches may attach at each vertex of B. F may also have additional bipartite connected components.

The case with no nonbipartite block follows from the earlier bipartite-complement result. The K3 case is included in the odd-cycle-block theorem; K4 is the new local case addressed here.

The proof uses two elementary block facts:

1. Every simple cycle lies within one block. A directed cycle of length at least three therefore lies within one block; a directed 2-cycle is assigned to its underlying edge's block.
2. A vertex x outside a clique block B has at most one F-neighbor in B. If x were adjacent to two distinct vertices a,b of B, the triangle xab would enlarge the 2-connected block containing B.

Consequently, every cycle not contained in B has even length.

## 2. Group configurations without assuming the outside word is a path

A configuration is a vertex-disjoint collection C of directed F-cycles of length at least two together with a G-Hamilton list P on the remaining vertices. A 2-cycle is counted once; longer cycles have the two distinct orientations. Its sign is (-1) to the number of covered vertices.

Fix an outside cycle family D consisting of all cycles of C not contained in B. The cycles in D may cover vertices of B at cut vertices, but they all have even length. Thus D has positive sign.

Put

\[
A=V(B)\setminus V(D),\qquad t=|A|\le4,
\]

and

\[
T=V(F)\setminus(V(B)\cup V(D)).
\]

Also fix a word

\[
\sigma=(x_1,\ldots,x_\ell)
\]

listing T in some order. It is the subsequence of P obtained by deleting the vertices in B. **The word sigma need not itself be a G-path.** Any F-edge x_i x_{i+1} is a bad gap that must be separated by an inserted B-vertex in P.

Because B is a clique in F, no two B-vertices can be consecutive in a G-path. Thus a completion of sigma is determined by assigning a subset of A injectively to distinct slots

\[
0,1,\ldots,\ell,
\]

where slot 0 is before x_1, slot ell is after x_ell, and an internal slot i is between x_i and x_{i+1}. At most one B-vertex occupies each slot.

For ell=0 there is one slot, with all vertices of A eligible. For ell>=1, an endpoint slot excludes at most one vertex of A, by the second block fact. An internal slot excludes at most two. An occupied slot is valid exactly when its assigned vertex is G-adjacent to each neighboring outside vertex.

Every bad gap is a **mandatory** slot. A valid completion must occupy every mandatory slot. There are no mandatory endpoint slots.

Let R_j be the number of assignments of j distinct vertices of A to j distinct eligible slots which occupy all mandatory slots. Thus R_0 is 1 if there are no mandatory slots, and 0 otherwise. This definition incorporates all possible failures of sigma to be a path.

After such an assignment, the remaining t-j vertices of A must be covered by directed cycles inside B. Since B is complete, their number of possible cycle covers is the derangement number d_{t-j}, with

\[
d_0=1,\quad d_1=0,\quad d_2=1,\quad d_3=2,\quad d_4=9.
\]

The value d_4=9 consists of six directed 4-cycles and three pairs of 2-cycles. These three matching states are needed: the six directed 4-cycles alone cannot absorb all eight triangle-plus-singleton states.

## 3. The precise local certificate

Within a fixed pair (D,sigma), first count only configurations with **at least one cycle inside B**. Their signed excess is

\[
L_t=\sum_{j=0}^{t-2}(-1)^{t-j}d_{t-j}R_j.
\]

For t=0 or 1 this sum is zero. For the other cases,

\[
L_2=R_0,\qquad L_3=R_1-2R_0,\qquad
L_4=9R_0+R_2-2R_1.
\]

We prove L_t>=0 for every outside cycle family and every outside word.

### t=2

There are no negative local states, and L_2=R_0>=0.

### t=3

If R_0=0, there is again no negative local term. If R_0=1 and ell=0, then R_1=3. If R_0=1 and ell>=1, each of the two endpoint slots admits at least two vertices of A, so R_1>=4. Hence R_1>=2R_0 in every case.

### t=4: at least two mandatory slots

Then R_0=R_1=0, and L_4=R_2>=0.

### t=4: exactly one mandatory slot

The mandatory slot is internal, and R_0=0. A one-vertex placement counted by R_1 must occupy this slot. Add a second vertex in the initial endpoint slot. The endpoint slot admits at least three vertices of A; at most one is already used at the mandatory slot. Hence every placement counted by R_1 extends in at least two distinct ways to a placement counted by R_2.

The extensions are distinct: the mandatory-slot placement and the initial-slot placement can be read separately from the resulting assignment. Therefore

\[
R_2\ge2R_1,
\]

and L_4>=0.

### t=4: no mandatory slots

Now R_0=1. If ell=0, then R_1=4 and R_2=0, giving

\[
L_4=9-8=1.
\]

Suppose ell>=1. Let E_0,E_ell be the eligible sets at the endpoint slots, and put

\[
a=|E_0|,\quad b=|E_\ell|,\quad
q=\sum_{i=1}^{\ell-1}|E_i|.
\]

Here a,b are each 3 or 4, and R_1=a+b+q. The number of assignments using exactly the two endpoint slots is

\[
ab-|E_0\cap E_\ell|\ge ab-\min(a,b).
\]

For a,b in {3,4},

\[
ab-\min(a,b)+9\ge2(a+b).
\]

For completeness, if a<=b, the left side minus 2(a+b) is b when a=3, and is 5 when a=b=4; in particular it is nonnegative.

Each one-vertex assignment to an internal slot extends to at least two assignments using the initial endpoint slot and at least two using the final endpoint slot. These are four distinct two-slot assignments. They are also disjoint from the assignments using both endpoint slots, and assignments arising from different internal slots are distinct. Ignoring any additional assignments using two internal slots gives

\[
R_2\ge ab-\min(a,b)+4q.
\]

It follows that

\[
9R_0+R_2-2R_1
\ge 9+ab-\min(a,b)-2(a+b)+2q\ge0.
\]

This proves the certificate in all cases.

## 4. Finish the global inequality

The groups (D,sigma) partition the configurations uniquely: D is read from the cycles outside B, and sigma is read by deleting B-vertices from the path. Every D has even covered size, so its sign does not reverse the local inequality L_t>=0.

Every negative configuration has an odd cycle. All cycles outside B are even, so a negative configuration necessarily has a cycle inside B and is included in L_t. Every positive configuration counted on the positive side of L_t has nonempty cycle coverage, since it has a cycle inside B. Thus the positive states used here all belong to the permitted nonempty positive class.

Configurations with no cycle inside B have the sign of D, which is positive. If D is nonempty, these are additional permitted positive configurations, which the proof simply discards. If D is empty, they are precisely the empty-cycle configurations contributing H(G), and the proof does not use them as targets.

Summing L_t>=0 over all D and sigma therefore gives

\[
|\mathcal P_+|\ge|\mathcal P_-|.
\]

The exact signed configuration identity proves the theorem.

This is a finite set of block-size certificates valid for arbitrary outside words and arbitrary-size bipartite attachments. It is not finite verification over graph orders. The argument is a count comparison; it does not claim an explicit reversible local encoding.

## 5. A hereditary extension using the existing join closure

The class of graphs F whose connected components each have at most one nonbipartite block, and whose nonbipartite block if present is K3 or K4, is hereditary under vertex deletion. Indeed, every cycle in an induced subgraph remains in an original block. An induced subgraph of a bipartite block stays bipartite, and an induced subgraph of K3 or K4 is a smaller clique; at most one nonbipartite block can survive inside each original connected component. Deleting vertices may split components, but cannot create a new cycle across original blocks.

The theorem above and the earlier bipartite-complement result prove the inequality on every induced subgraph of each connected component's complement. Distinct connected components of F correspond to a graph join in G. The previously proved hereditary join closure therefore yields the inequality for this whole class, with no bound on the number of components.

This conclusion uses the exact join closure in [the first-round join note](NARAYANAN_01_JOIN_CLOSURE.md). It does **not** allow several K4 blocks in the same connected component merely from the present certificate.

## 6. Why the certificate does not automatically compose over a block tree

Take F to be two K4 blocks sharing a single vertex c. Denote one block by B, and let the three non-cut vertices of the other block form a fixed directed triangle D. There are seven vertices in total. Fix either of the two orientations of D, and fix the outside word sigma to be empty.

All four vertices of B are available. The local B count is the ell=0 case:

* Nine even covers of all four B-vertices, with empty path.
* Eight odd triangle covers of three B-vertices, with the omitted B-vertex as the singleton path.

Locally this is the surplus 9-8=1. But D covers three vertices, so its sign is negative. Globally the first nine states cover seven vertices and are negative; the other eight cover six vertices and are positive. This fixed group therefore has

\[
8\text{ positive states}\quad\hbox{and}\quad9\text{ negative states}.
\]

Its signed contribution is -1. Thus a proof which applies a nonnegative local K4 certificate independently to each block, without remembering the parity and boundary information of the other blocks, fails on this seven-vertex configuration family.

This is a counterexample to the proposed composition rule, not to the Narayanan inequality. It explains the precise missing condition: an arbitrary-block-tree lift needs a signed boundary certificate or a reversible global operation which also accounts for the outside odd cycle family. The unsigned local inequalities L_t>=0 do not provide that information.

## 7. Relation to the shared-root odd-cycle repair

The separate odd-cycle-block theorem repairs the butterfly collision by rooting the block-cut tree at the old path's first vertex (or at a fixed component root), releasing a non-entry vertex of the selected odd cycle, and recovering its block as the first block from the released vertex toward that root. The present proof handles the K4 obstruction by grouping the six 4-cycle states together with the three matching states.

No collision-free combination of those two methods has been proved here. In particular, a connected graph with multiple nonbipartite blocks, one of which is K4, is outside the present theorem unless it falls under some separately established class.
