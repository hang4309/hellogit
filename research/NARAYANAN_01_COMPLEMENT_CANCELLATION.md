# Complement-cycle cancellation: verified mathematical draft

Status: mathematical proposal, not an independent final audit and not Lean formalized. This is a partial result for arbitrary vertex count, not a solution for all simple graphs. Source provenance: the counting identity below is a direct consequence of Irving--Omar's existing Lemma 1 and MacMahon's squarefree-coefficient formula, and also has the elementary inclusion--exclusion proof given here. No claim of originality is made for the identity, or for the graph-class corollary pending literature verification.

Source read: John Irving and Mohamed Omar, *Revisiting The Rédei--Berge Symmetric Functions via Matrix Algebra*, arXiv:2412.10572v3, https://arxiv.org/html/2412.10572v3 , especially Lemma 1 and Equations (2), (6). The article's text search had no occurrences of “bipartite” or “Narayanan”; this is only a narrow search observation.

## 1. Conventions

Let G be a finite simple undirected graph with vertex set V, |V|=n. Let F be its simple complement. Write B=I+Adj(G), so F's adjacency matrix is J-B and has zero diagonal. Let H(G[U]) count **ordered** lists of the distinct vertices of U whose consecutive vertices are edges of G. Adopt H(G[empty])=1. For n=1 this gives H(G)=1.

A configuration is a pair (C,P), where C is a collection of pairwise vertex-disjoint directed cycles of F of length at least 2, and P is a Hamilton vertex list in G on V minus the cycle vertices. Directed cycles are taken up to rotation; reversal produces a distinct directed cycle for lengths at least 3. A 2-cycle is counted just once. Its sign is (-1) to the number of vertices covered by C.

## 2. Exact signed identity

For every such G, including n=0,

    per(B) = sum_{S subset V} (-1)^|S| per(Adj(F)[S]) H(G[V minus S])
           = sum_{configurations (C,P)} (-1)^|V(C)|.

The S=empty term is H(G). Consequently, if P_+ denotes configurations with a nonempty, even-size covered vertex set and P_- those with an odd-size covered vertex set, then

    per(B) - H(G) = |P_+| - |P_-|.

### Inclusion--exclusion proof

Start with all n! permutations sigma of V and exclude every event sigma(u)=v for an oriented F-edge u->v. An intersection of chosen events is empty if a row or column is used twice. Every nonempty intersection therefore corresponds to a directed graph with indegree and outdegree at most 1. Such a graph is the disjoint union of directed cycles and directed paths. (Isolated vertices need not be recorded.) If k directed edges were selected, the intersection contains (n-k)! permutations and contributes (-1)^k(n-k)!.

Fix the directed cycle collection C on S. The remaining selected edges form oriented vertex-disjoint paths in F[V minus S]. Ignoring orientation, they form a linear forest L. Each nontrivial path component of L has exactly two orientations, so its total contribution is

    (-1)^|S| sum_L (-1)^|E(L)| 2^{number of nontrivial components of L}
                       (n-|S|-|E(L)|)!.

The inner sum is precisely inclusion--exclusion for Hamilton lists of G[V minus S]: for each F-edge, forbid its two endpoints from being consecutive in either order. A simultaneous adjacency constraint has a solution exactly when the selected edges form a linear forest; contracting its path components yields the displayed factorial, and each path may be oriented independently. Therefore the inner sum is H(G[V minus S]). Summing over C proves the identity. Empty vertex sets and empty forests contribute 0!=1, so the n=0 boundary is included.

### Algebraic provenance check

Apply Irving--Omar's Lemma 1 to the looped digraph with adjacency B. Its walk series satisfies

    W = det(I+X Adj(F)) / det(I-XB).

Thus det(I-XB)^(-1) = W det(I+X Adj(F))^(-1). Extracting the squarefree coefficient x_V gives the identity above, since the squarefree coefficient on S in the second factor is per(-Adj(F)[S])=(-1)^|S|per(Adj(F)[S]), while the squarefree coefficient in W on a set T is H(G[T]). Loops do not affect Hamilton lists with distinct vertices.

## 3. Immediate arbitrary-n subclass: complement bipartite

If F is bipartite, a cycle cover on an odd number of vertices is impossible. Hence all odd-|S| terms vanish and the signed identity is nonnegative term by term after subtracting H(G). Therefore per(I+Adj(G)) >= H(G) for every co-bipartite graph G.

In this subclass, if F is nonempty the inequality is strict. Take any maximal matching M of F. Its unmatched vertices form an independent set in F, and hence a clique in G. The collection of 2-cycles corresponding to M contributes H(G[unmatched])=(n-2|M|)! > 0 to the difference. Thus equality in this subclass occurs exactly for complete G.

## 4. Stronger arbitrary-n subclass: all odd cycles of F are pairwise vertex-disjoint

### Theorem (partial result)

If any two distinct undirected simple odd cycles of F have disjoint vertex sets, then

    per(I+Adj(G)) >= H(G).

This allows F to have several odd cycles and arbitrary bipartite pieces, subject to the stated odd-cycle condition. It includes the preceding bipartite case. The condition concerns **all** simple odd cycles, not merely a chosen cycle basis.

### Structural fact

For every simple odd cycle Q of F and every vertex r outside Q, r has at most one neighbor on Q in F. Otherwise, choose two distinct neighbors a,b on Q. The two a-to-b arcs of the odd cycle have opposite length parity. The odd-length arc together with edges a-r and r-b is another simple odd cycle sharing vertices with Q, contradicting the hypothesis.

In particular, if Q has length at least 3, then at least two of its vertices are G-neighbors of r.

### Fixed conventions

Fix a total order on V. Each undirected odd cycle has two possible orientations. To label them 0 and 1, start at its smallest vertex; orientation 0 takes the smaller of its two Q-neighbors as its next vertex, and orientation 1 is the reverse. Order all odd cycles by their smallest vertex; this is a strict order since their vertex sets are disjoint.

### Injection from negative to nonempty positive configurations

Take a negative configuration (C,P). Its covered vertex count is odd, so C contains at least one odd cycle. Let Q be its first odd cycle in the fixed order. Let its length be 2k+1, k>=1, and let epsilon in {0,1} be its orientation label.

If P is nonempty, let r be its first vertex and define E to be the vertices v of Q with {v,r} an edge of G. If P is empty, let E=V(Q). In either case |E|>=2. Let v_0 < v_1 be the first two vertices of E and set v=v_epsilon.

Delete the directed cycle Q from C. Removing v from Q leaves an even-vertex path along Q; pair its vertices consecutively along that path to form its unique perfect matching. Replace Q by the k directed 2-cycles associated with these matching edges. All these edges belong to F. Finally prepend v to P.

Denote the output by (C',P'). The list P' is valid in G: its only new adjacency is v-r, chosen to be an edge of G, or P' is a singleton if P was empty. The covered vertex set loses exactly v, so its cardinality changes from odd to even. It remains nonempty because the k>=1 new 2-cycles cover at least two vertices. The output is therefore in P_+.

### Explicit recovery algorithm and injectivity

Given an output in the image, its path P' is nonempty. Let v be its first vertex. By the hypothesis, v lies on at most one undirected simple odd cycle of F; for an actual image it lies on exactly one, which identifies Q uniquely.

Remove v from the front of P', obtaining P. Recompute E from Q and the first vertex of P, using E=V(Q) if P is empty. The rank of v among the first two vertices of E determines epsilon and hence the orientation of Q.

Remove the matching 2-cycles lying on Q from C', and restore Q with the recovered orientation. Leave all other cycles unchanged. This recovers exactly the original (C,P). Therefore distinct negative configurations have distinct positive images, proving |P_-|<=|P_+|. The exact signed identity now proves the stated inequality.

The empty and singleton cases contain no negative configurations and satisfy equality. No finite bound on n is used anywhere.

## 5. First unclosed condition for extending this cancellation

This construction does not prove the general case. Two properties currently used fail when odd cycles overlap:

1. A path endpoint may have too many F-neighbors on Q, leaving fewer than two possible vertices to prepend in G.
2. The first vertex of the output path may lie on several odd cycles, so it no longer identifies which cycle was removed.

A concrete obstruction to extending this exact rule is F=K4. Take a directed triangle Q and let P consist of the fourth vertex r. This is a negative configuration. Every vertex of Q is adjacent to r in F, so E is empty and the rule cannot make a move. The target inequality is nevertheless true here (G has no edges: per(I)=1, H(G)=0). Thus this is a counterexample to the **proposed extension**, not a counterexample to the conjecture.

A possible new operation is to insert r into Q between two consecutive F-neighbors, producing an even cycle and shortening P. This has the correct sign change, but an output even cycle does not identify r, Q, the insertion edge, or the lost path order without an additional invariant. No inverse or global collision-free combination of the two operations has been established.

## 6. Separate no-go lemma for path-edge-only injections

There cannot be a graph-independent injection whose output permutation only uses edges of the input Hamilton path. Every nontrivial cycle in such an output would be a graph cycle in a simple path, so only 2-cycles are possible; all outputs are involutions. On K3 there are 6 input vertex lists but only 4 involutions on three labels. Therefore any successful full injection must exploit information beyond the path's own edges, such as G's chords, or use a different counting framework.

## 7. Purposeful executable checks, not proof or exhaustive evidence

`complement_cycles.py` independently enumerates legal permutations and signed configurations for seven specifically selected small graphs, executes the proposed negative-to-positive map, checks membership, checks collisions, executes the explicit inverse, and checks the exact count identity. It is meant to detect orientation, empty-set, and 2-cycle convention bugs. It does not establish the theorem.

Observed outputs:

| F | n | per(B) | H(G) | positive nonempty | negative |
|---|---:|---:|---:|---:|---:|
| empty | 0 | 1 | 1 | 0 | 0 |
| empty | 1 | 1 | 1 | 0 | 0 |
| triangle | 3 | 1 | 0 | 3 | 2 |
| C5 | 5 | 13 | 10 | 5 | 2 |
| two triangles joined by a bridge | 6 | 49 | 32 | 29 | 12 |
| triangle and C4 sharing one vertex | 6 | 48 | 16 | 36 | 4 |
| K2,3 | 5 | 12 | 0 | 12 | 0 |

No Lean compilation was performed by this subagent.
