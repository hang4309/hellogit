# Narayanan round 28: fixed-endpoint deletion lemma and target-wise proportional I rescaling

Date: 2026-12-02 (UTC+8). Research branch only. The arbitrary-n symmetric 0/1 Narayanan inequality remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 change, no issue comment, and no external contact.

## 1. Remote baseline and issue check

Round-28 started from verified remote HEAD
`215addcc237f30359e4dca5722ebe5697d27a533`.
Read HANDOFF, ROUND27, ROUND26, ROUND25, ROUND21, ROUND24 and the original I inverse formulas. Direct issue reads/search show no related issue after #24. Issues #20–#24 remain open with zero comments. PR #5 remains open, Draft, unmerged. main and CRIM untouched.

## 2. Strict fixed-endpoint deletion lemma

Let \(M\) be a set of \(2m\) vertices. Suppose \(p_1,p_2,p_3\) are three pairwise-disjoint two-element subsets of M. Suppose there are two fixed distinct vertices \(u,w\in M\setminus(p_1\cup p_2\cup p_3)\) such that, for each i,
\[
F[M\setminus p_i]
\]
is an induced path with endpoints u,w. This is impossible.

### Proof

If \(m=3\), the three disjoint pairs partition M, so there are no vertices u,w outside their union. Thus the hypotheses are already impossible. Assume \(m\ge4\).

Let \(d_u=\deg_{F[M]}(u)\). Since u is an endpoint of each induced path,
\[
d_u-|N_F(u)\cap p_i|=1\qquad(i=1,2,3).
\]
The p_i are disjoint, so the three deleted neighbor sets are disjoint subsets of \(N_F(u)\). Therefore
\[
3(d_u-1)
=\sum_{i=1}^3|N_F(u)\cap p_i|
\le d_u.
\]
Since \(d_u\ge1\), this forces \(d_u=1\). Its unique neighbor x is outside all three p_i: if x belonged to p_i, u would have degree zero in \(F[M\setminus p_i]\), contradicting that u is a path endpoint.

Now propagate along the three paths simultaneously. Suppose x is an internal vertex common to the three paths, and its predecessor x^- on the already common initial segment is outside \(p_1\cup p_2\cup p_3\). Let \(d_x=\deg_{F[M]}(x)\). Since x is internal in every path,
\[
d_x-|N_F(x)\cap p_i|=2
\qquad(i=1,2,3).
\]
The three sets \(N_F(x)\cap p_i\) are pairwise disjoint. Also x^- is a neighbor of x outside their union. Consequently
\[
3(d_x-2)
=\sum_{i=1}^3|N_F(x)\cap p_i|
\le d_x-1.
\]
Thus \(2d_x\le5\). As x has at least two neighbors in each path, \(d_x\ge2\), and integrality gives \(d_x=2\).

The two neighbors of x in F[M] are therefore exactly its predecessor x^- and one unique successor x^+, and x^+ lies outside all three p_i. The successor is the same in all three paths. Starting at u and repeating this argument, the three paths must follow the same simple vertex sequence. They cannot loop or revisit a vertex, because each is a simple path. Since their terminal endpoint is the same w, the common sequence reaches w.

But each path \(F[M\setminus p_i]\) contains every vertex of \(M\setminus p_i\), including the vertices of \(p_j\) for \(j\ne i\). The common sequence just proved avoids all three pairs. This is a contradiction. \(\square\)

This argument uses only endpoint/internal degrees in three induced spanning paths and pairwise disjointness of the deleted pairs. It does not assume that the paths have the same internal order in advance; the common order is forced by degree propagation.

## 3. Application to the d_F(v,M)=2 collision candidates

For a fixed I source, root v, and matching M, a true zero-domino collision requires that after deleting the borrowed matching pair p:
- \(F[M\setminus p]\) is an induced path;
- its endpoints are exactly the two F-neighbors u,w of v in M;
- the remaining matching alternates along that path;
- the actual I cross-pairing and canonical selector tests pass.

If \(d_F(v,M)=2\), the endpoints u,w are fixed independently of p, and p must avoid both u,w. If there were three distinct candidate pairs, they would be pairwise disjoint because they belong to the matching M, and each deletion would leave an induced u-w path. The lemma rules this out.

Therefore
\[
\boxed{\#\{p:\ p\text{ can pass the necessary path/root test at }v\}\le2
\quad\text{when }d_F(v,M)=2.}
\]
The statement also covers the m=3 boundary: two fixed endpoints and three disjoint matching pairs cannot coexist on six vertices, so the hypothesized three candidates are impossible.

Combining with the already proved degree filters:
- d<2 or d>4: zero candidates;
- d=2: at most 2;
- d=3: at most 3;
- d=4: at most 2.

These are prefilter bounds. Actual candidates must still pass the alternating matching, selector and I cross-edge tests. In particular, the lemma does not assert that either of the at-most-two d=2 candidates is an actual I output.

## 4. Target-wise proportional rescaling using actual I column load

Let \(H_I(t)\) be the actual current I load at target t, before adding zero-domino traffic. The ROUND21 I table has \(H_I(t)\le1\). Let \(h_0(t)\) be the exact zero-domino load from ROUND27:
\[
h_0(t)=
\begin{cases}
2/(2m_t+1),&\text{if the complete inverse test holds},\\
0,&\text{otherwise}.
\end{cases}
\]

Use the target-specific multiplier
\[
\boxed{
\alpha_t=
\begin{cases}
1,&H_I(t)=0,\\[2mm]
\min\left(1,\dfrac{1-h_0(t)}{H_I(t)}\right),&H_I(t)>0.
\end{cases}}
\]
Multiply every old I edge entering t by \(\alpha_t\).

Then
\[
\alpha_t H_I(t)+h_0(t)\le1
\]
for every target. No scaling is performed if \(H_I(t)\le1-h_0(t)\). If \(H_I(t)>1-h_0(t)\), the column is exactly filled after rescaling and adding the zero-domino load.

Because \(H_I(t)\le1\),
\[
1-\alpha_t\le h_0(t).
\]
Thus the row loss of a source is at most the sum of its original edge weights into genuine collision targets, each multiplied by the corresponding \(h_0(t)\). This is the precise proportional version of ROUND27's exact target reservation; it does not reserve capacity on false induced-cycle candidates.

## 5. Source-row loss bound from the fixed-endpoint lemma

Fix a source \(s=(Q_1,\ldots,Q_k,E,M)\), with \(|M|=m\ge3\), and put
\[
A_i=\Phi(E)+\frac{L_i+1}{2L_i}>\frac12.
\]
For each root v in \(Q_i\), let \(c_i(v)\) be the number of borrowed matching pairs p that pass the necessary zero-domino collision tests. The d-degree classification gives
\[
c_i(v)\le
\begin{cases}
0,&d_F(v,M)<2\text{ or }d_F(v,M)>4,\\
2,&d_F(v,M)=2,\\
3,&d_F(v,M)=3,\\
2,&d_F(v,M)=4.
\end{cases}
\]
Hence \(c_i(v)\le3\) uniformly.

For each candidate pair, the actual I output count is at most four, so its original edge weight is at most
\[
\frac4{4L_iA_i}=\frac1{L_iA_i}.
\]
Every genuine collision target has \(m_t=m-1\), hence
\[
h_0(t)=\frac2{2m-1}.
\]
Since the proportional reduction factor is at most \(h_0(t)\), the loss from one root is at most
\[
\frac{2c_i(v)}{(2m-1)L_iA_i}
\le\frac6{(2m-1)L_iA_i}.
\]
Summing over all \(L_i\) roots and then all odd-cycle channels gives
\[
\boxed{
\operatorname{Loss}(s)
\le\frac6{2m-1}\sum_{i=1}^k\frac1{A_i}
<\frac{12k}{2m-1}.
}
\]
This is a strict unbounded analytic estimate, not a finite sample.

The actual I row mass is \(W_I(s)\), not \(K_k(s)\). Therefore a sufficient condition for preserving the row after proportional target scaling is
\[
\boxed{
W_I(s)\ge1+\frac6{2m-1}\sum_i\frac1{A_i}.
}
\]
A simpler sufficient condition, using only the valid lower bound \(W_I(s)\ge K_k(s)\), is
\[
\boxed{
K_k(s)\ge1+\frac{12k}{2m-1}.
}
\]
The K-only condition is not a new source domain: for every \(m\ge3,k\ge5\),
\[
\frac{12k}{2m-1}\ge\frac2{2m-3},
\]
because \(6k(2m-3)\ge2m-1\). Thus \(K_k\ge1+12k/(2m-1)\) is strictly stronger than ROUND25's already covered \(K_k\ge(2m-1)/(2m-3)=1+2/(2m-3)\). The example \(m=31,k=5\) has thresholds \(1+60/61\) versus \(61/59\), respectively. This K-only bound is subsumed by ROUND25 and is not claimed as new coverage.

The \(W_I\)-based condition can be better than applying the ROUND25 uniform factor directly to actual row mass. Uniform scaling preserves a row whenever \(W_I\ge1+2/(2m-3)\). The ROUND28 bound is weaker (hence potentially stronger as a sufficient criterion) exactly when
\[
\sum_i A_i^{-1}<\frac{2m-1}{3(2m-3)}.
\]
This parameter region is nonempty: take \(k=5,m=3\), all \(L_i=5\), and thirteen disjoint retained 4-cycles. Then \(\Phi(E)=26/3\), \(A_i=139/15\), and
\[
\sum_i A_i^{-1}=\frac{75}{139}<\frac59.
\]
The ROUND28 surplus threshold is \(90/139\approx0.6475\), below the uniform \(2/3\). This proves a strict improvement between the two *row-mass sufficient inequalities* on a nonempty parameter region; no actual source row in the gap has been exhibited, so no additional source-domain coverage is claimed.

## 6. Saturation / real-overload audit

A target with a genuine zero-domino inverse has \(h_0(t)>0\). If its old I load is \(H_I(t)=1\), the old I column is exactly saturated and the combined column is genuinely overloaded by \(h_0(t)\). The proportional rule then has \(\alpha_t=1-h_0(t)\).

However, a saturated column alone is not a counterexample to the joint Hall problem. One must also exhibit its qualified I predecessor rows and show that after their exact losses, at least one source row has insufficient remaining mass, with no legal alternate positive target flow. The fixed-endpoint lemma bounds the number of candidate borrowed pairs per root, but it does not by itself prove a positive lower bound on the actual row slack \(W_I(s)-1\).

No actual unbounded graph family was established in which:
1. \(H_I(t)=1\) for a true zero-domino collision target;
2. all contributing old I rows are original-\(\Gamma\)-qualified;
3. at least one such row has insufficient post-scaling mass; and
4. the full residual positive-target network has a genuine deficient cut.

Conversely, no theorem was established that such a family is impossible. The proportional formula is an exact capacity repair at the column level, not a complete row/column matching proof.

## 7. First remaining obligation

The d=2 candidate-count problem is closed. The next obligation is no longer “how many p can pass the path test?” but:
\[
\boxed{
\operatorname{Loss}(s)\le W_I(s)-1
}
\]
for every original-\(\Gamma\)-qualified ROUND25 boundary I source, or a universal alternate-target flow for the exact deficit.

The current proved range is:
- all sources with no genuine collision candidates and \(W_I(s)\ge1\);
- more sharply, all sources with \(W_I(s)\ge1+\frac6{2m-1}\sum_i A_i^{-1}\).

The unproved range consists of sources with actual row mass near one and one or more genuine collision candidates, especially where d=3/4 candidates coexist across different roots/channels. The d=2 count itself no longer blocks progress.

## 8. Evidence status

Strict analytic:
- the three-disjoint-pair fixed-endpoint induced-path lemma;
- at most two d=2 borrowed-pair candidates per root;
- d=2/3/4 candidate bounds;
- target-wise proportional I rescaling by actual \(H_I(t)\);
- the source-row loss bound \(6(2m-1)^{-1}\sum_i A_i^{-1}\);
- the \(W_I\)-based row-sufficient inequality; it is strictly better than the uniform \(W_I\) threshold when the displayed sum condition holds, although no actual source row in the gap has been exhibited;

Not proved:
- universal row-slack domination for every qualified boundary source;
- a real unbounded family with saturated collision columns and an actual deficient global cut;
- a theorem ruling out all such families;
- universal alternate-target flow for all deficient rows;
- k=3 shared short-cycle columns, arbitrary nonempty residual paths, arbitrary high-z K5 fibers, and the arbitrary-n Narayanan inequality.

No finite graph-order enumeration was used. No Lean, Lake, or CI was run.

## 9. Round-29 aggregate group rerouting

ROUND29 derives the indexed-arc inverse-load bound
\[
H_I(t_v)\le\sum_{R\in E}\frac{b_R(v)}{2(|R|-1)\Phi(E)}
\]
and the structural residual gate
\[
\sum_{v\in Q}(1-H_I(t_v))
\ge\sum_{R\in E}\frac{n_R(Q)}{(|R|-1)\Phi(E)}.
\]
If this is at least two, the two orientations of the zero-domino source can be routed over the root targets without changing any old-I edge. ROUND29 gives an unbounded C5/C4/four-odd-cycle family with zero E-safe roots, one saturated old-I column, and an explicit rerouting to the other four roots.

This is a new no-reduction flow guarantee, not a new source-domain inclusion beyond ROUND27: the example's exact row loss is at most \(1/5\) against \(W_I\ge3/2\), so ROUND27 already covers it after reweighting. Full details and the first remaining obligation are in [NARAYANAN_01_ROUND29.md](NARAYANAN_01_ROUND29.md).


## 10. Post-publication Issue #25 audit

Issue #25 was created after the initial ROUND28 publication and was read directly. It remains open with zero comments and was not commented on or closed.

Its comparison is correct and is now reflected in §5, §7 and HANDOFF:
- the K-only condition \(K_k\ge1+12k/(2m-1)\) is subsumed by ROUND25's \(K_k\ge1+2/(2m-3)\) for all \(m\ge3,k\ge5\), so it is not new coverage;
- the \(W_I\)-based condition improves on uniform scaling of actual \(W_I\) only when \(\sum_iA_i^{-1}<(2m-1)/[3(2m-3)]\). The parameter region is nonempty (k=5,m=3,L_i=5 and 13 copies of C4 give \(\sum_iA_i^{-1}=75/139<5/9\)), but no actual source row in the numerical gap has been exhibited, so no source-domain coverage is claimed;
- ROUND25 §6's \(W_I\), \(K_k\), and \(\ell_{\rm exact}\) expressions have corrected math delimiters.

No Lean, Lake, or CI was run.


## 11. Historical ROUND33 closure claim — withdrawn; residual copy corrected in ROUND39

**The former claim in this section is withdrawn.** ROUND33 incorrectly
read the absence of triangle cycles in the selected ROUND25 source cover
as ambient triangle-freeness of F. Ambient triangles are allowed. In
particular the C4 complete-F-join examples in ROUND29–32 are not excluded
for that reason; ROUND35 independently rechecks their actual inverse and
joint-flow statements.

The inequality \(W_I-K_k\ge B_s\) requires the extra local hypothesis
that no F-triangle consists of an odd-cycle vertex and a matching pair.
Under that hypothesis each odd-cycle vertex misses at least one endpoint
of every matching pair, so \(r_i\ge L_i m\) and \(K_k=0\). The resulting
qualified-row statement adds no original-\(K_k\ge1\) coverage. See
ROUND33–35 and the ROUND39 issue audit for this scope correction.

ROUND35 exhibits original-qualified rows with \(W_I=K_k=1\) and genuine
collision mass \(B_s>0\); thus the proposed universal deletion-only
row condition is false. General actual replacement remains open. The
five-C5, three-domino example in Issue #26 is an old ROUND21 I row;
each of its collision targets recovers a different zero-domino ROUND25
row. It is not itself a ROUND25 source.
