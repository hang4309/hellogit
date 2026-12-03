# Narayanan round 27: exact zero-domino collision test and actual I-row slack

Date: 2026-12-02 (UTC+8). Research branch only. The arbitrary-n symmetric 0/1 Narayanan inequality remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 change, no issue comment, and no external contact.

## 1. Remote baseline, quick corrections, and issue audit

Round-27 started from verified remote HEAD
`7be4e985f6e13b442eefe65586cd64eabb9e2ce7`.
The active branch was read together with HANDOFF, ROUND26, ROUND25, ROUND21, ROUND18, ROUND17, and the original round-5 I inverse formulas.

### 1.1 Corrected ROUND26 arithmetic

For
\[
1-\left(\frac{6(e-1)}{7e-4}+\frac e{7e-1}\right),
\]
the common-denominator numerator is
\[
\boxed{17e-2},
\]
not \(47e-2\).

For
\[
1-\left(\frac{6(e-1)}{7e-4}+\frac4{7e-1}\right),
\]
the numerator is
\[
\boxed{7e^2-15e+14},
\]
not \(19e+14\). It is positive for every real e because its discriminant is \(225-392<0\) and its leading coefficient is positive.

Both corrections were made in ROUND26 and synchronized to ROUND18 §4.1, ROUND17 §2.2, and HANDOFF.

### 1.2 Corrected the \(d_I=2\) argument

For the V-R inverse, the I operation's legality is determined by the two Q-neighbors of the released vertex: they are the endpoints of the Q-path that must reconnect to the borrowed pair ab. It is not determined by whether the released vertex itself is adjacent to a or b.

Write the remaining R-path as \(r_2,\ldots,r_{e-1}\), with deleted consecutive pair \(a,b\). Since \(F[R]=C_e\), among the remaining R vertices only \(r_2\) is F-adjacent to b and only \(r_{e-1}\) is F-adjacent to a. These are the two path ends. Releasing an internal R vertex leaves two Q-neighbors that cannot be matched to a,b; releasing either path end leaves the other Q-neighbor internal and unable to reconnect. Only releasing v leaves Q-neighbors \(r_2,r_{e-1}\), which reconnect to b,a in the unique cross-pairing. The two orientations are distinct, so \(d_I=2\).

This is a supplementary actual-row check. The original-\(\Gamma\) exclusion \(\Gamma=4/(7e-1)<1\) does not depend on this degree argument.

The explanation is corrected in ROUND26 and ROUND18. Frozen audit snapshots were not modified.

### 1.3 Latest related issues

Direct GitHub reads and a fresh repository issue search found no issue later than #24. Issues #20–#24 remain open, each with zero comments. No comments or closures were made.
- #20: Lean/Lake/CI evidence gap remains.
- #21–#24: their mutable-document fixes and fixed-carrier V proof remain recorded; frozen audit snapshots retain original control characters.
PR #5 remains open, Draft, unmerged. main and CRIM untouched.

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

## 5. Actual I row mass, exact loss, and the joint theorem

Keep ROUND21's edge weight \(1/(4L_iA_i)\) on every legal I output before the target reservation. The actual I row mass is
\[
\boxed{
W_I(s)=\sum_{i=1}^k\sum_{v\in Q_i}\sum_{p\in M}
\frac{\nu_i(v,p)}{4L_iA_i},
\qquad
A_i=\Phi(E)+\frac{L_i+1}{2L_i}.
}
\]
Do not identify this with \(K_k(s)\): ROUND21's \(K_k(s)\) is only a lower bound for \(W_I(s)\).

For m>=3, the exact loss caused by reserving the zero-domino load in flagged columns is
\[
\boxed{
\ell_{\rm exact}(s)=
\frac{2}{2m-1}\sum_{i,v,p}
\frac{\chi_i(v,p)\nu_i(v,p)}{4L_iA_i}.
}
\]
For an I target t with \(m_t=m-1\), scale every I edge entering it by
\[
w'_I(s,t)=
\left(1-\frac{2\chi(t)}{2m-1}\right)w_I(s,t),
\]
where \(\chi(t)\) is the exact five-part target test in §3. The original I column load is at most one, so the scaled I load plus the exact zero-domino load is at most one. For m=1,2 the target has at most one remaining domino and the zero-domino source has at least two, so there is no overlap.

Therefore the union of:
- all ROUND25 zero-domino sources; and
- every ROUND21 I source satisfying
\[
\boxed{W_I(s)-\ell_{\rm exact}(s)\ge1}
\]
has a common weighted Hall injection. This is a strict unbounded joint theorem for the stated source classes. The earlier sufficient condition \(K_k(s)\ge1+\ell_{\rm exact}(s)\) remains valid because \(W_I\ge K_k\), but K is not the actual row mass.

In particular, if no \((i,v,p)\) passes the exact test, then \(\ell_{\rm exact}=0\), and every source with \(K_k(s)\ge1\) keeps its full row. The degree filter gives an immediate no-collision certificate whenever every root has \(d_F(v,M)<2\) or \(d_F(v,M)>4\).

## 6. ROUND33 restricted surplus lemma and its qualification limitation

ROUND33's inequality
\[
W_I(s)-K_k(s)\ge B_s
\]
requires an additional local hypothesis: F has no triangle \(x-a-b-x\) for \(x\in V(Q_i)\), \(ab\in M\). Here \(B_s\) is the actual mass of genuine zero-domino collision edges. The opposite-pairing argument is valid under this extra hypothesis, which is not part of ROUND25. Ambient triangle-freeness suffices, but is stronger than necessary for the argument.

This hypothesis also forces \(r_i\ge L_i m\), because each \(x\in Q_i\) has at most one F-neighbor in each matching pair. Consequently \(K_i=0\) for every i and \(K_k=0\). There are no ROUND21-qualified rows in this restricted class. Its conditional implication \(W_I-h_0B_s\ge K_k\ge1\) therefore gives no additional qualified-row coverage.

ROUND34's counterexample shows that the surplus inequality fails on the original domain. It does not establish the actual ROUND27 row inequality there. The exact conditional theorem in §5 is retained; its row condition cannot be removed by citing ROUND33.

## 7. Original-domain row deficits and alternate-target obligation

For any old row define its exact post-reservation deficit by
\[
\delta_s=\bigl(1-W_I(s)+h_0B_s\bigr)_+,
\qquad h_0=\frac2{2m-1}\quad(m\ge3).
\]
The established candidate bounds are \(d=2:\le2\), \(d=3:\le3\), and \(d=4:\le2\); all require the remaining induced-path, alternating-pair, selector and legality tests. The d=2 bound is proved in ROUND28. These bounds alone do not show that row surplus pays the collision loss.

After fixing the complete post-reservation table, let \(c(t)\ge0\) be each actual alternate target's residual capacity, with every existing row and all zero-domino traffic included. If new mass can be placed freely on a specified legal alternate relation \(N_{\rm alt}\), the deficit rows can be repaired exactly when
\[
\sum_{s\in X}\delta_s
\le \sum_{t\in N_{\rm alt}(X)}c(t)
\qquad\text{for every deficient-row subset }X.
\]
This is a conditional capacitated Hall criterion, not a proof that the inequalities hold. If individual added edges have caps, the full capped-network cuts must be used instead. A target shared across rows is counted once, and a shared old row has one budget across all pools. Any further deletion or replacement requires recomputing these actual capacities and row deficits.

The first substantive task after ROUND34 was an actual graph family with positive deficit and a verified simultaneous replacement. ROUND35 completes that task for \(B\ge4,\ M=2B-5\), with \(W_I=K_5=1\), \(B_s=1/(2B)\), and deficit \(h_0B_s=1/[B(4B-9)]>0\). Its two simultaneous replacements preserve all qualified I rows and all zero-domino rows of that graph. Thus the universal row condition is false; §5 remains a valid conditional certificate. General simultaneous replacement beyond that family is still open, with the capped-network obligation stated in ROUND35 (35.22).

## 8. Backup route: nonempty residual path is already covered conditionally

The requested nonempty-path check is recorded in ROUND24 §4 and was re-read this round. It is a separate conditional unbounded source family, not a consequence of the exact m>0 collision analysis above.

Let the source have a directed residual G-path \(P=(p_1,\ldots,p_r)\), \(r\ge1\), alongside the m=0 odd-cycle family. For a deterministically selected induced chordless odd cycle Q, require at least two roots \(v\in Q\) that are both E-safe (the actual-three-edge-arc condition of ROUND24, including C4/C6) and satisfy \(vp_1\in E(G)\). Delete v, pair Q-v consecutively, and prepend v to P:
\[
P'=(v,p_1,\ldots,p_r).
\]
The output path has at least two vertices. The first vertex recovers v; deleting it recovers P. The singleton/root plus all domino endpoints recover the induced cycle Q and its two orientations.

The full same-spectrum inventory is:
- **I:** any I inverse must use a retained even cycle C and have the singleton root adjacent in F to the endpoints of an actual consecutive three-edge arc of C (the borrowed domino is the middle two vertices). E-safety excludes every such inverse, including C4 and C6.
- **Triangle split:** it would require the root F-adjacent to both endpoints of one output domino. The root's two F-neighbors in the induced Q lie in different pairs of Q-v, so this is impossible.
- **Old one-odd S/C/P and modern A/P/B:** their outputs have at most two odd cycles, while this target has \(k-1\ge4\).
- **Independent-component extension:** F connected excludes it.

Thus the nonempty-path operation has a common Hall injection under the explicit two-E-safe-and-G-adjacent-roots hypothesis. It does not cover paths with fewer than two eligible roots and does not address m>0 sources. This is the verified backup result; no additional finite enumeration was used.


## 9. Round-28 continuation

ROUND28 proves that for a fixed root with \(d_F(v,M)=2\), at most two matching pairs can pass the necessary common-endpoint induced-path test. It then replaces the previous blanket column reservation with proportional scaling by the actual old I column load \(H_I(t)\), and derives
\[
\operatorname{Loss}(s)\le\frac6{2m-1}\sum_i A_i^{-1}
<\frac{12k}{2m-1}.
\]
The exact row-mass obligation remains \(W_I(s)-\operatorname{Loss}(s)\ge1\); the d=2 candidate count is no longer open. See [NARAYANAN_01_ROUND28.md](NARAYANAN_01_ROUND28.md). No Lean/Lake/CI was run.


## 10. ROUND33 scope and restored C4 examples

The ROUND33 surplus proof has the extra local no-matching-triangle hypothesis stated in §6; its qualified-row consequence is vacuous. ROUND34 revokes the withdrawal of the C4 complete-F-join examples, since ambient F-triangles do not violate ROUND25's selected-source-cover condition. Source admissibility and the independent verification of their coverage calculations are separate claims.

## ROUND34 correction
The ROUND33 §6 claim that the exact row condition is automatic for every qualified ROUND21 row over the full ROUND25 domain is withdrawn. The proof uses ambient graph triangle-freeness, whereas ROUND25's “no triangles” restricts the source cycle cover only. See [ROUND34](NARAYANAN_01_ROUND34.md) for the explicit counterexample to (33.1), the restricted-domain statement, and the restored open obligations.
