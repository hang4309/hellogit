## 2. Make the ROUND25 selector genuinely deterministic

ROUND25 previously said “choose one actual Q deterministically” without specifying the rule. It now fixes the graph's vertex order and selects the odd cycle whose sorted vertex-support tuple is lexicographically least among the actual odd-cycle supports. This is a deterministic function of the unlabelled family; it introduces no artificial cycle label and does not select an orientation.

For an inverse target, the recovered support U must be lexicographically least among U and all retained odd-cycle supports. This selector rule is necessary to make the zero-domino inverse test exact rather than merely a necessary induced-cycle test.

## 3. Exact zero-domino inverse test for an I target

Let t be an I target with singleton root v and \(m_t\) remaining dominoes. Let \(M_t\) be the set of their \(2m_t\) endpoints and \(U_t=\{v\}\cup M_t\).

A source from the ROUND25 zero-domino family maps to t if and only if:

1. \(m_t\ge2\), and \(F[M_t]\) is an induced path \(P_{2m_t}\);
2. the target domino pairs are exactly the alternating consecutive pairs along that path;
3. v has exactly two F-neighbors in \(M_t\), and they are the path endpoints. Equivalently, \(F[U_t]\) is an induced chordless cycle \(C_{2m_t+1}\);
4. every other odd cycle retained in t is an induced odd cycle of length at least five; the reconstructed source cover has no selected triangle cycle; F is connected;
5. U_t is lexicographically least among U_t and the retained odd-cycle supports under the fixed selector of §2.

The target's full even-cycle family, including the even cycle created by I, is retained as the zero-domino source's E. Thus these conditions are sufficient and necessary. The source is uniquely recovered except for the two orientations of \(C_{2m_t+1}\). Its exact column load is
\[
h_0(t)=
\begin{cases}
2/(2m_t+1),&\text{if all five tests hold},\\
0,&\text{otherwise}.
\end{cases}
\]
There is no factor k: the recovered support U_t is the unique selected odd cycle by the deterministic selector.

This replaces ROUND26's conservative “induced cycle only” flag. The previous flag was safe but could reserve capacity for targets whose matching did not alternate or whose recovered cycle would not be selected.

## 4. Source-side exact candidate test and degree split

Fix an I source \(s=(Q_1,\ldots,Q_k,E,M)\), with m matching pairs. For channel i, root v in Q_i, and borrowed pair p={a,b}, let x,y be the two Q_i-neighbors of v. The I operation is legal exactly when at least one of
\[
xa,yb\in E(F),\qquad xb,ya\in E(F)
\]
holds. Let \(\nu_i(v,p)\in\{0,2,4\}\) be the actual number of legal outputs, including the two orientations for each legal cross-pairing.

The target zero-domino source would have odd support
\[
U_{v,p}=\{v\}\cup(V(M)\setminus V(p)).
\]
It is a true collision precisely when:
- \(F[V(M)\setminus V(p)]\) is an induced path on \(2m-2\) vertices;
- the matching \(M\setminus\{p\}\) alternates along that path;
- v has exactly two F-neighbors in the remaining matching vertices, namely the path endpoints;
- all retained odd cycles satisfy the zero-domino source restrictions and the deterministic selector chooses \(U_{v,p}\).

Put \(d=d_F(v,M)\). Since p deletes exactly two vertices and the remaining support must retain exactly two F-neighbors of v, a collision requires \(2\le d\le4\), and p must contain exactly \(d-2\) of these F-neighbors:
- \(d<2\) or \(d>4\): no collision;
- \(d=3\): p must delete exactly one of the three F-neighbors, so at most three matching pairs survive this first filter;
- \(d=4\): p must be a matching pair contained in the four F-neighbors, so at most two pairs survive;
- \(d=2\): p must avoid both F-neighbors. The induced-path, alternating-pair, selector, and actual I cross-edge tests are then decisive. ROUND28 subsequently proves at most two such candidates, by its fixed-endpoint induced-path lemma.

The d=3/4 bounds are only prefilters. They do not count a candidate as an actual output until all the remaining tests pass. For d=2, compare the exact legal I outputs and the source's actual row margin; do not estimate by taking a union over all G-nonedges.

For a fixed (i,v,p), all legal I outputs have the same collision flag: their singleton root, remaining matching, retained odd cycles, and selector test are identical; only the new even-cycle direction/cross-pairing differs. Let \(\chi_i(v,p)\in\{0,1\}\) be this exact flag.

