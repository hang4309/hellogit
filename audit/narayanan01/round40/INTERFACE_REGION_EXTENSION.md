# Analytic extension: one chordal interface region of up to five blocks

This is an author analytic corollary of INTERFACE_REVIEW.md, without
additional graph enumeration. The concrete two-block diagnostic and
its hashes remain unchanged. The stronger all-seven-occupied-column
route, if established separately, is a different statement.

Let 2≤r≤5. In each of B0,…,B_(r−1) choose two ordinary interface
vertices. Make the union S of these 2r vertices a clique complete to
all vertices of those r blocks. This merely adds interface-to-block
edges; no two noninterface vertices in different original blocks are
joined. The remaining7−r original blocks stay separate. Keep U,
the marked U-neighborhoods, and the four singly bridged satellites.

The resulting block graph has c=8−r connected components. The
joined r-block region is a clique separator S joined to a disjoint
union of cliques, hence chordal. Each mark remains simplicial:
its neighbors are its own remaining block, all external interfaces
in the region, and its unique U neighbor; these form a clique.
Marks in different blocks are nonadjacent. All nonmarked block
vertices remain U-complete. The exact induced-support and selector
proof from the paired family therefore remains valid: the only
eligible odd supports are U and the four satellites, and selector=U.

Every R25 group uses an arbitrary actual even cover inside the c
block components. Its satellite channels have zero K and zero
actual I degree. As before, e≥8 forces Phi>4 and every actual I
inverse fails original K. Thus only e≤7 pools need withdrawal.

The paired-family ordinary-three-run argument used Phi>3 and is
not imported into this extension. The following root recipe works
without that inequality:

1. Prefer any ordinary block root whose two actual cyclic neighbors
   are ordinary. Borrow any D_v pair, obtaining both cross patterns
   and both output directions.
2. If no such root is selected and C contains a mark y not adjacent
   to v, release y. Its two neighbors are ordinary: different marks
   are nonadjacent and neither neighbor is v. Again any D_v pair
   gives two patterns and two directions.
3. If C has a mark y adjacent to v, release y. Its other neighbor
   is ordinary. The two U neighbors of v lie in distinct D_v pairs.
   On each of those pairs one cross pattern is legal, with two
   output directions, giving four distinct actual columns in total.
4. If C has no mark, release a block vertex adjacent to v. Its other
   neighbor is ordinary, and use the same two-pair construction.

Every case gives four actual legal columns outside all R25 pools,
because the released root is outside the unique selector U. Neither
a root-degree assumption nor a hypothetical missing-block increment
is used. The sources remain distinct under reversing C. A row has
at most four actual pool outputs, so its complete combined loss is
still at most4h w_C/W_s, restored equally on the chosen four edges.

At any such replacement target, let J be the root's block component.
All c−1=7−r other block components contain at least one retained
actual pure cycle and have zero inverse traffic: the root has no
neighbor in them. There are at most e−(c−1)≤r potentially active
actual inverse cycles, each with Phi contribution≤2/3. Therefore

\[
\Phi_A\le 2r/3,\qquad \Phi_0\ge(7-r)/2,
\quad\sum_{R\in A}B_R\le\frac{4r}{21+r}.
\]

All baseline and all simultaneous per-actual-edge increments h w_R
fit the one shared bound

\[
\boxed{H_{\rm final}\le(1+2/7)\frac{4r}{21+r}
 =\frac{36r}{7(21+r)}<1\quad(2\le r\le5).}
\]

The bounds at r=2,3,4,5 are72/161,9/14,144/175,90/91. The exact
same minimal-withdrawal flow of the paired proof now includes every
actual R25 group and every original-qualified R21 row, with all
mixed even covers and all directions, on every member of this family.

Pure seven-Cq pool ancestors have their C and matching cross edges
unchanged by the added interfaces. Thus their complete H(q), group
direct deficit<2, and genuine no-same-root-exit rows survive exactly.
At q28 the latter still have K=W=1.

There can be r genuinely occupied inverse channels in a chosen
repair column. Start with the paired witness in block0 and use its
least ordinary good root, borrowing its U pair. In each other joined
block choose a tour putting its two interfaces at cyclic distance3,
with two ordinary vertices between them. That pure cycle has one
usable inverse block. The inverse borrows those two ordinary vertices;
the retained source pair from block0 consists of interfaces and is
complete to every joined block. Its old cycle contains the new root
and q−2 vertices from the other block. Its root misses just the two
borrowed ordinary vertices, and its mark misses at most four U
matching endpoints. Hence r_C≤6 and

\[
K\ge\frac{8q-20}{7q}>1\qquad(q\ge28).
\]

Both actual old directions consequently contribute positive complete
normalized flow in each such channel. The original mixed channel
also has the modified qualified ancestors. Thus r=5 admits five
positive qualified channels, while the proof still includes all
unmodified competitors and arbitrary mixed covers. This last claim
is analytic; no separate r=5 finite graph run is claimed.

For r=6 the same coarse certificate gives8/7>1. This is only a
failure of this particular uniform active-region budget. It is not
an actual deficient column, a failed unrestricted Hall cut, or a
counterexample to the target inequality. Actual per-channel L_R,
common withdrawals, or an exchange/relay must supply the next
certificate in that more connected regime.
