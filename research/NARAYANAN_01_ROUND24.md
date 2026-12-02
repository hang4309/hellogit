# Narayanan round 24: zero-domino deletion with retained even skeleton and safe-root criterion

Date: 2026-12-02 (UTC+8). Research branch only. The arbitrary-n symmetric 0/1 Narayanan inequality remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 change, no issue comment, and no external contact.

## 1. Remote baseline

Round-24 started from verified HEAD
`fbe2c8ef169526f0805ab65a32161cb53f0363ee`.
HANDOFF, ROUND23, the one-odd even-skeleton I theorem, the round-9 actual T2 record, and issues #20/#21 were checked. Both issues remain open; no new related issue was returned. PR #5 remains open, Draft, and unmerged.

## 2. Zero-domino deletion with nonempty E: exact safe-root condition

Let F be connected. Consider a full-cover negative source
\[
s=(Q_1,\ldots,Q_k,E),\qquad k\ge5\text{ odd},
\]
with:
- no 2-cycles and no triangles;
- every \(Q_i\) an induced chordless F-cycle of odd length at least five;
- E an arbitrary family of directed even cycles of length at least four;
- arbitrary edges between distinct odd supports.

For a vertex v on a chosen Q, call v **E-safe** if, on every actual even cycle C in E, there is no consecutive three-edge arc \(x-u-w-y\) of C whose two endpoints satisfy \(vx,vy\in E(F)\). This means an arc of exactly three edges in the actual cycle order, not shortest cyclic distance. Both orientations of every three-edge arc are checked. In particular, on C4 the endpoints of a three-edge arc are adjacent by the complementary one-edge arc, but they are still an I-inverse pair and must be forbidden; on C6 the two length-three arcs may have the same unordered endpoints but different internal two-vertex blocks, and the condition forbids that endpoint pair if either arc has both root edges.

Assume at least two vertices of the chosen Q are E-safe. Choose Q deterministically from the unlabelled cycle family and choose two safe roots \(v_1,v_2\) deterministically. For each v:
1. delete v from Q;
2. pair the remaining vertices consecutively along the path Q-v;
3. replace Q by singleton [v] and these \((|Q|-1)/2\) new 2-cycles;
4. retain every other odd cycle and every old long even cycle in E unchanged.

All new 2-cycles are legal F-edges. Each selected source has two distinct outputs; assign \(1/2\) to each, so every source row has mass one.

## 3. Inverse reconstruction and all competing spectra

Fix one output. Let U consist of its singleton root v and the endpoints of all its 2-cycles. Since the source had no old 2-cycles, U is exactly V(Q). The induced subgraph F[U] is the chordless cycle Q, so its unique cycle edge set recovers Q. The target also recovers the fixed pairing Q-v and every retained odd/even component. Thus the only ambiguity is the two orientations of Q. Each target has at most two selected source predecessors, giving column load at most one.

The target contains k−1≥4 odd cycles, the new 2-cycles, and the old even skeleton E. Competing source families are checked as follows.

- **Round-21 I inverses:** an I inverse must choose an actual long even cycle C in the target as its newly created cycle. In the forward I construction, the borrowed 2-cycle is a consecutive two-vertex block on C. The complementary path has endpoints x,y, and the singleton root is joined in F to x and y; in the actual cyclic order, x and y are the endpoints of the complementary three-edge arc across the borrowed block. This remains true for C4 (where x,y are also adjacent along the other one-edge arc) and for C6 (where the two possible three-edge arcs can have the same unordered endpoints). E-safety excludes every such inverse for every retained C in E. The newly created 2-cycles have length two and cannot be the I-created long cycle. Hence there is no I inverse.
- **Round-22 triangle-split inverses:** these require the root to be F-adjacent to both endpoints of one output 2-cycle. Within U, the root's two F-neighbors on Q lie in two different pairs of Q-v, because |Q|≥5. Thus no such inverse exists. There is no triangle in the source.
- **Old one-odd S/C/P and modern A/P/B:** their outputs have at most two odd cycles; this target has at least four.
- **Independent-component extension:** F is connected, so no odd component of F is eligible.

Therefore the two-orientation inverse bound is the complete target-column load for this selected relation. Weighted Hall gives a common injection for every source satisfying the two-safe-root condition.

This is a strict unbounded theorem with arbitrary nonempty E and arbitrary inter-odd cross-edges, but only for m=0 and at least two E-safe roots. It does not silently reuse the E-empty theorem: the safe-root hypothesis is precisely what removes the new I inverse collision caused by retained even cycles.

## 4. Nonempty residual path

Let the source also have a directed residual G-path
\[
P=(p_1,\ldots,p_r),\quad r\ge1.
\]
The same operation is legal at v only if \(vp_1\in E(G)\), in which case prepend v:
\[
P'=(v,p_1,\ldots,p_r).
\]
For the same selected Q, require at least two vertices that are both E-safe and G-adjacent to p1. Choose two deterministically and assign \(1/2\) to each output.

The first vertex of P' recovers v; deleting it recovers P. Root plus all output 2-cycle endpoints recover U and the unique induced Q. The E-safe condition excludes I inverses; the chordless-cycle condition excludes triangle-split inverses. All other spectrum exclusions from §3 remain valid. Hence the same Hall proof applies.

The condition is explicit and is not implied by F-connectedness. No claim is made for paths with fewer than two eligible roots.

## 5. The proposed k=3 shared-column bound remains unproved

The candidate assumptions \(E=\varnothing\), three odd cycles of length at most \(\ell\), \(m\ge\Delta(G)+3\), and
\[
4(m-1)(m-2-\Delta)\ge2(14\ell+13)
\]
may provide a large raw P contribution for some one-odd inverse sources. They do not yet establish the actual common current-table bound \(h_{\rm old\,S/C/P}(t)\le1/2\).

The missing proof is not the arithmetic inequality alone. One must establish for every actual S/C/P inverse identity:
1. the precise old cycle and 2-cycle spectrum, including alternate even-skeleton inverses;
2. its original \(\Gamma\ge1\) qualification and full original q, not merely a P-channel lower bound;
3. its actual post-round-8 and post-round-9 edge weight, including whether it is selected into the recorded old-I-to-S T2 transfer;
4. all modern A/P/B and independent-component entries in the same target column;
5. that no old row or target capacity is counted twice when the three-odd I edges are added.

The \(D_*(3,3)=30\) boundary is compatible with the coarse denominator \(14\ell+13\), but this does not settle items 1–5. No \(k=3\) half-column theorem is claimed. The first concrete unresolved item is the complete original-\(\Gamma\)/current-weight ledger for the target with a triangle, a second short odd cycle, a singleton root and the retained 2-cycle skeleton.

## 6. Evidence status and first remaining obligation

Strict analytic:
- zero-domino deletion on one induced chordless odd cycle with arbitrary retained even skeleton E;
- unique source recovery from root plus all new 2-cycle endpoints when m=0;
- at most two orientation inverses;
- E-safe-root exclusion of all retained-even-cycle I inverses;
- exclusion of triangle-split, old one-odd, modern and component-extension traffic;
- the nonempty residual-path version under two roots that are both E-safe and G-adjacent to p1.

Conditional:
- at least two E-safe roots (and, for a nonempty path, at least two such roots adjacent to p1);
- F connected to exclude independent-component extension.

Not proved:
- m>0 in this zero-domino layer;
- sources with fewer than two safe roots;
- k=3 cross-edge/short-cycle shared S/C/P and I columns;
- the proposed \(1/2\) old-load bound for k=3;
- arbitrary-n Narayanan inequality.

No finite graph-order enumeration was used. No Lean, Lake, or CI was run.