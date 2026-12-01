# Narayanan 0/1: recovering intersecting odd-cycle blocks

Status: complete partial mathematical proof for arbitrary vertex count, with an explicit inverse. A fresh-context reviewer found no P0/P1 defect within the stated scope; see the [round-2 audit](../audit/narayanan01/round2/README.md). This is not a proof for all graphs and is not Lean formalized. No originality claim.

Continuation from `narayanan-01-20261201@62f27e2956b7d030751cbc0ae9c78a2b880706aa`. The signed identity is reused from the [first-round complement note](NARAYANAN_01_COMPLEMENT_CANCELLATION.md), not re-derived here.

## Result

Let G be a finite simple undirected graph, and let F be its complement. Suppose that every block of F is either bipartite or a single simple odd cycle. Bridges count as two-vertex blocks. Then

    per(I + Adj(G)) >= H(G),

where H counts ordered Hamilton vertex lists, with H(empty)=1. In particular, the inequality holds whenever F is any cactus, with no bound on the number of cycles, their lengths, or the number of odd cycles meeting at a cut vertex.

The hypothesis permits arbitrary bipartite blocks, not only even cycles. One can equivalently state it as: every simple odd cycle of F is itself a block. Every cycle is contained in a block, and a bipartite block has no odd cycle; conversely, a nonbipartite block has an odd cycle, and if that cycle is a block it must be the whole block.

The previous hypothesis that all odd cycles are pairwise vertex-disjoint is a subclass of this result. Indeed, if a block contains an odd cycle Q and additional edges or vertices, it contains either a chord of Q or a Q-path with distinct endpoints on Q and all internal vertices outside Q. Of the two Q-arcs between these endpoints, exactly one has parity making its union with that path an odd cycle. This produces a different odd cycle sharing vertices with Q. For an external component, a Q-path exists because a component of the block minus V(Q) cannot attach to Q at just one vertex in a two-connected block. Thus pairwise vertex-disjoint odd cycles force every odd cycle to be an entire block.

## Signed configurations

Use the established identity

    per(I + Adj(G)) - H(G) = |P_+| - |P_-|.

A configuration (C,P) consists of vertex-disjoint directed F-cycles of lengths at least two, together with a Hamilton vertex list P in G on all uncovered vertices. Two-cycle reversal is counted only once; cycles of length at least three have two distinct orientations. Its sign is (-1)^(number of covered vertices). The positive set P_+ uses a nonempty even covered set; the negative set P_- uses an odd covered set.

For any negative configuration, C contains a directed odd cycle. Under the block hypothesis, the underlying undirected cycle is exactly an odd-cycle block of F.

## Fixed data and rooted block forest

Fix a total order on V(F). Fix an order on the odd-cycle blocks, for example lexicographic order of their sorted vertex lists. For each odd-cycle block Q, label its two orientations 0 and 1: start at its smallest vertex, and call the direction proceeding to the smaller of its two cycle-neighbors orientation 0.

Form the full vertex-block incidence forest T of F. Its nodes are all graph vertices together with one node for each block; a block-node is joined to each of its graph vertices. This is the usual block-cut tree with each non-cut graph vertex added as a leaf. Each nontrivial connected component of F gives a tree; an isolated vertex gives an isolated node.

The root rule depends only on P, not on C:

* If P is nonempty with first vertex r, root the component containing r at r.
* Root every other component at its smallest graph vertex.
* If P is empty, root every component at its smallest graph vertex.

For any block Q, write a_P(Q) for the unique vertex-node that is the parent of the block-node Q in the resulting rooted forest. Every other graph vertex of Q is a child of Q. In particular, each v in V(Q) minus {a_P(Q)} has Q as its unique parent block.

### Endpoint eligibility lemma

Suppose Q is an odd-cycle block covered by C. Put

    D_P(Q) = V(Q) minus {a_P(Q)}.

Then |D_P(Q)| = |Q|-1 >= 2. If P is nonempty with first vertex r, every v in D_P(Q) is adjacent to r in G.

Proof. Since Q is covered, r is outside Q. If r and Q lie in different F-components, no F-edge joins them. Suppose they lie in the same component. If rv were an F-edge for some v in Q, let B be its block. B differs from Q, because r is outside Q. The incidence forest contains the path r--B--v--Q. It is the unique path from its root r to Q. Thus v is the parent vertex of Q, namely a_P(Q), and is excluded from D_P(Q). Therefore no v in D_P(Q) is an F-neighbor of r. Since v differs from r, it is a G-neighbor. QED.

The root rule is the key improvement: excluding one fixed attachment independently of P would not suffice when the path endpoint is attached on the opposite side. Rooting at r excludes precisely the only possible endpoint obstruction and simultaneously makes the released vertex identify Q.

## Forward map

Given a negative configuration (C,P):

1. Select the first directed odd cycle in C according to the fixed order of its underlying odd-cycle block. Call that block Q, let |Q|=2k+1, and let epsilon in {0,1} be its direction label.
2. Build the rooted incidence forest from P using the root rule. Let v_0 < v_1 be the first two vertices of D_P(Q), and set v=v_epsilon.
3. Remove Q from C. The graph formed by deleting v from the cycle Q is a path on 2k vertices. Replace Q by the k directed two-cycles corresponding to the unique perfect matching of that path.
4. Prepend v to P, giving P'=(v,P). Leave all other cycles unchanged, giving C'.

The matching uses only F-edges and preserves disjointness. The endpoint eligibility lemma proves that P' is a G-Hamilton list on the new uncovered set. Exactly one vertex leaves the covered set, so the covered count becomes even. The matching covers 2k>=2 vertices, so the covered set is nonempty. Thus the output lies in P_+.

## Explicit inverse on the image

Given an output (C',P') in the image:

1. Its path is nonempty. Let v be its first vertex and remove v to obtain the tail P.
2. Rebuild the rooted incidence forest using this tail P. This recovers exactly the roots used by the forward map, including the case where P is empty.
3. Find the unique parent block of the vertex-node v. This is Q: the forward rule selected v from V(Q) minus {a_P(Q)}, whose vertices are precisely the children of Q. Hence Q is determined from the output alone.
4. Recompute D_P(Q), with first two vertices v_0<v_1. The equality v=v_epsilon identifies epsilon uniquely.
5. Remove the k matching two-cycles on Q minus {v} from C' and restore the directed cycle Q in orientation epsilon. Leave the other cycles unchanged.

For a genuine image, the asserted parent exists and is the removed odd-cycle block; the required two-cycles are present because the forward operation put them there. No other original cycle could intersect Q, since the input contained all of Q as one cycle. Thus the reconstruction returns exactly the input (C,P).

Equivalently, if two inputs had the same output, their tails P and released vertices v would agree, so their roots, unique parent block Q, orientation epsilon, and remaining cycles would all agree. This proves injectivity. Combining the injection P_- -> P_+ with the signed identity proves the theorem.

The selection of the first odd cycle is only needed to make the forward operation a function. The inverse does not need to infer that selection from the remaining cycles; it identifies the selected block directly from v and P.

## The butterfly collision is eliminated

Let F have triangles 012 and 034 sharing vertex 0, and use the order 0<1<2<3<4. For empty P, the component root is 0. The block 012 has attachment 0 and candidates 1,2; the block 034 also has attachment 0 and candidates 3,4.

For orientation 0, the negative input with triangle 012 and two-cycle 34 maps to two-cycles 02 and 34 with path [1]. Its reverse orientation maps to two-cycles 01 and 34 with path [2]. The negative input with triangle 034 and two-cycle 12 maps to path [3] or [4], with the corresponding matching in that triangle. In particular, neither can release 0, so the old shared output with two-cycles 12 and 34 and path [0] is not an image of this map.

This handles arbitrarily many odd-cycle blocks sharing any cut vertex, because a non-root vertex-node has just one parent block regardless of how many child blocks meet there.

## First unclosed structural condition

The proof stops when a nonbipartite two-connected block is not itself a simple odd cycle. In that setting, an odd cycle chosen from a configuration need not be a block. The unique parent block of the released vertex then identifies only a larger block and need not identify the selected cycle; moreover, deleting a single rootward attachment no longer certifies two G-neighbors of the path endpoint.

The diamond (two triangles sharing an edge) already lies outside the theorem. If Q is one triangle and the fourth vertex r is the remaining singleton path, r is an F-neighbor of two vertices of Q; only one vertex of Q can be prepended, so this particular two-choice orientation encoding is insufficient.

K4 is also excluded. A triangle Q with the fourth vertex r as P has zero possible released vertices. The block-tree construction does not repair this independent obstruction, and nothing here claims to solve it.

The theorem therefore closes overlap at articulation vertices for arbitrary block trees, including all cactus complements, while leaving overlap inside a single nonbipartite block open.

## Targeted checks and boundary review

The [companion script](../audit/narayanan01/round2/author_block/targeted_checks.py) tests 14 deliberately selected configurations from six graph constructions; it does not enumerate all configurations or graph orders. For each selected input, it derives the block decomposition, constructs the rooted forest, checks both output validity and exact recovery, and checks that the selected inputs for the same graph have different outputs. The checked constructions are: the four directed butterfly inputs with empty path; a triangle with an endpoint attached at a vertex different from its fixed minimum root; an endpoint in another F-component; a triangle with child triangles attached at all three vertices, for both empty and nonempty paths; and a triangle attached to a K2,3 bipartite block. The observed output is in [targeted_results.txt](../audit/narayanan01/round2/author_block/targeted_results.txt).

The requested boundary conditions are covered by the proof as follows:

* Empty P: the output is a singleton path; removing its first vertex recovers empty P, so the inverse uses the same fixed component roots. A released vertex cannot be a component root, since it is a child of Q.
* Endpoint r in another component: every vertex of Q is a G-neighbor of r; the fixed root in Q's component is unchanged by reconstruction.
* A fixed component root lies on Q: it is exactly a_P(Q) and is excluded, leaving at least two candidates.
* The released vertex v is a cut vertex: Q is its unique parent block, while arbitrarily many other blocks may be its children. These child blocks do not affect recovery.
* All three vertices of a triangular Q have attached blocks: one vertex is the parent attachment; the other two remain child vertices of Q even if each has many child blocks. Both candidates remain available.

These checks are error detection, not independent review and not a substitute for the general proof above.
