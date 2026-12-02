# Narayanan round 23: zero-domino odd-cycle deletion and a residual-path extension

Date: 2026-12-02 (UTC+8). Research branch only. The arbitrary-n symmetric 0/1 Narayanan inequality remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 change, no issue comment, and no external contact.

## 1. Remote baseline

Round-23 started from verified branch HEAD
`579b9eda0eb8584a779189037886d192a5d0d473`.
HANDOFF, ROUND22, ROUND21, the sign/cycle identity records and issues #20/#21 were checked. Both issues remain open; no new related issue was returned. PR #5 remains open, Draft, and unmerged.

## 2. A zero-domino operation on a chordless odd cycle

Let F be connected. Consider a full-cover negative source with an odd number \(k\ge5\) of vertex-disjoint odd cycles, no triangles, no long even cycles, and no 2-cycles. Require each odd support Q to be an induced chordless cycle \(F[Q]=C_{|Q|}\), with \(|Q|\ge5\). Edges between different odd supports may be arbitrary.

Fix a source. Choose one actual odd cycle Q by a deterministic order on its vertex support (for example lexicographic order under the fixed graph vertex order). This does not label all cycles or multiply the source. For any \(v\in Q\), delete v and pair the remaining \(L-1\) vertices consecutively along the path \(Q-v\):
\[
(v_1,v_2),(v_3,v_4),\ldots,(v_{L-2},v_{L-1}).
\]
Every pair is an F-edge. Replace Q by singleton path [v] and these \((L-1)/2\) 2-cycles; retain the other k−1 odd cycles. The number of odd cycles drops from odd k to even k−1, so this is a positive target in the signed cycle/path identity.

There are at least two distinct legal choices of v (indeed every v is legal when the residual path is empty). Choose two deterministically and assign weight \(1/2\) to each output. The row has total weight one.

## 3. Exact inverse: the source cycle is recovered without a factor k

Fix an output target. It contains a singleton root v, the \((L-1)/2\) new 2-cycles, and the k−1 retained odd cycles. Let U consist of v and all endpoints of those new 2-cycles. Since the source had no old 2-cycles, U is exactly the vertex support of the deleted Q.

The induced subgraph \(F[U]\) is \(C_L\), so it has exactly one cycle edge set, namely Q. Thus the target recovers:
- the deleted odd support Q;
- its unique undirected cycle;
- the fixed consecutive pairing \(Q-v\);
- all retained odd cycles and hence the original source.

The directed cycle Q has exactly two orientations. Both orientations produce the same undirected pairing, so a target has at most two inverse source identities. No factor k occurs: Q is recovered from the root plus all output-pair endpoints, rather than selected among the retained cycles. The deterministic source-side choice of Q is then checked against the recovered full source.

With edge weight \(1/2\), every target column has load at most \(2\cdot(1/2)=1\). Weighted Hall gives a common injection of this entire unbounded source family into the positive target layer.

The no-old-domino hypothesis is essential to this recovery: if old matching pairs were present, the target would not identify which pair endpoints belong to U. No claim is made for m>0.

## 4. Why existing target traffic does not collide

The target has k−1≥4 odd cycles, no long even cycle, and at least two 2-cycles (because L≥5).

1. **Round-21 I layer:** every I output contains a newly created even cycle of length \(L_i+1\ge4\), since ROUND21 allows \(L_i\ge3\). Our target has no even cycle of length at least four (only 2-cycles).
2. **Round-22 triangle-split layer:** an inverse triangle split would require the root v to be F-adjacent to both endpoints of one output 2-cycle. In the chordless cycle Q, the only F-neighbors of v within U are its two cycle neighbors. They are the endpoints of two different consecutive pairs in \(Q-v\), since L≥5. Therefore no output pair has both endpoints adjacent to v; triangle-split inverse degree is zero.
3. **Old one-odd S/C/P rows:** their outputs have at most two odd cycles, whereas this target has at least four.
4. **Modern A/P/B rows:** their recorded spectra likewise have at most two odd cycles; they cannot enter.
5. **Independent-component extension:** F is connected, so no independent odd component is available.

Thus the target column has no competing row from the already admitted one-odd, modern, I, triangle-split, or component-extension families. The only inverse identities are the at-most-two orientations of Q described in §3.

This is a strict target-spectrum and reconstruction argument, not an assumed empty column.

## 5. Extension to a nonempty residual path

Now allow the source to have a nonempty directed residual G-path
\[
P=(p_1,p_2,\ldots,p_r),\quad r\ge1,
\]
alongside the k odd cycles, still with no old 2-cycles, no long even cycles, no triangles, and each odd support an induced chordless F-cycle of length at least five.

Choose the canonical odd cycle Q among those having at least two vertices v with \(vp_1\in E(G)\). If such a Q exists, choose two such roots deterministically. For each selected v, perform exactly the same deletion and pairing on \(Q-v\), but replace the residual path by
\[
P'=(v,p_1,p_2,\ldots,p_r).
\]
This is a legal directed G-path because \(vp_1\) is an actual G-edge. Its direction is fixed by the old path; no reversal is silently added.

For an output target, the first vertex of P' recovers v. Deleting it recovers the original P. The endpoints of all new 2-cycles together with v recover U and hence the unique induced cycle Q. The other odd cycles are retained. Again there are at most two inverse source orientations, so assigning \(1/2\) to each of the two selected roots gives row mass one and column load at most one.

The condition “there exists a cycle Q with at least two G-neighbors of p1” is necessary for this two-output construction and is explicit. It is automatic when the residual path is empty, but is not implied by F-connectedness for a nonempty path. No theorem is claimed for sources failing this condition.

The sign change is correct: the number of odd cycles drops by one, while the residual path grows by one vertex at its beginning. The operation uses F-edges only for the new 2-cycles and a G-edge \(vp_1\) for the path extension.

## 6. Unbounded theorem and its exact domain

For any fixed connected F, the following source domain is covered by a common Hall injection:
- k odd and k≥5;
- E empty, M empty;
- each odd cycle is an induced chordless F-cycle of length at least five;
- no triangles;
- arbitrary F-edges between different odd supports;
- residual path empty, or nonempty with at least one selected odd cycle having at least two G-neighbors of its first vertex.

This is an unbounded analytic family: k, cycle lengths, and residual path length are unrestricted. It adds a zero-domino layer not covered by round 21's I operation and is disjoint from round 21's long-even target spectrum. It is not the arbitrary-n theorem.

## 7. General E and mixed I/triangle budget: not closed

The suggested mixed row bound
\[
K_k(s)/3+\tau/(m+1)\ge1
\]
for nonempty E is not proved here. The two target families can overlap once an old long even cycle is retained: a zero-domino target can then also be interpreted through an I inverse by choosing one of those even cycles. The simple spectrum separation of §§2–4 disappears. A valid proof would need a single shared column ledger for I and zero-domino/triangle outputs, including all actual old rows and their current weights. No separate reservations are made.

Likewise the k=3 short-cycle/cross-edge S/C/P problem from round 21 remains open; this round does not use its unverified q≥2 shortcut.

## 8. Evidence status and first remaining obligation

Strict analytic:
- zero-domino deletion/pairing on an induced chordless odd cycle;
- deterministic choice of two legal roots per source;
- unique recovery of the deleted support from root plus all new 2-cycle endpoints when m=0;
- inverse multiplicity at most two orientations;
- exclusion of round-21 I, round-22 triangle-split, old one-odd S/C/P, modern A/P/B, and component-extension traffic;
- the nonempty residual-path extension under the explicit two-G-neighbor condition.

Conditional:
- nonempty residual path requires an eligible induced odd cycle with at least two G-neighbors of \(p_1\);
- arbitrary E or m>0 requires a new shared I/zero-domino inverse ledger.

Not proved:
- sources with m>0 in this zero-domino layer;
- sources with E nonempty;
- nonempty residual paths with fewer than two eligible roots;
- k=3 short-cycle/cross-edge sources;
- arbitrary-n Narayanan inequality.

No finite graph-order enumeration was used. No Lean, Lake, or CI was run.