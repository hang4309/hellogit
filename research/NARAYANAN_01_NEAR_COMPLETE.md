# Narayanan 0/1: a strict inequality for near-complete graphs

Date: 2026-12-02 (UTC+8). Research continuation baseline:
3364154a936ea237b5edb4309e5bc7293f2cc3a7.

## Status and scope

This manuscript integrates the frozen combinatorial proof and the separately
derived quantitative random-injection lemma. It proves only the stated
near-complete range. The arbitrary-size, arbitrary-simple-undirected-graph
Narayanan inequality remains unfinished. No real-weight, directed-matrix,
diagonal-zero or Hamilton-cycle variant is asserted.

The exact original Hamilton-list convention is retained throughout. The
source definitions and signed identity are compatible with the unchanged
earlier research files. The two component drafts, their hashes, targeted
diagnostics and separate-context review are preserved in round-10 evidence.
This is a paper proof, not a Lean or CI result, external peer review,
independent-model certification or priority claim.

## 1. Statement and definitions

Let \(G\) be a finite simple undirected graph on a totally ordered vertex set \(V\), with \(|V|=n\). Write

\[
 F=\overline G,\qquad d=\Delta(F),\qquad m=|E(F)|.
\]

For every induced subgraph, \(H\) counts ordered lists of all its vertices such that consecutive vertices are adjacent in \(G\). Reversal is a different list when the order changes. There is no requirement that the last vertex be adjacent to the first. Set

\[
 H(G[\varnothing])=1,\qquad
 C(G)=\operatorname{per}(I+\operatorname{Adj}(G)).
\]

For \(U\subseteq V\), write \(G-U=G[V\setminus U]\), and let

\[
 (n)_k=n(n-1)\cdots(n-k+1),\qquad (n)_0=1.
\]

**Uniform Hamilton-list lemma L.** If \(d\ge1\), \(N\ge24d+2\), and \(F_0\) is any simple undirected graph on \(N\) vertices with maximum degree at most \(d\), then

\[
 \frac{H(\overline{F_0})}{N!}\ge \exp(-4d).
 \tag{L}
\]

Lemma L is proved in Section 1.1 below, by a quantitative application of the Lu–Székely random-injection theorem.

**Near-complete graph theorem.** If

\[
 d\ge1,\qquad n\ge24d+4,
 \tag{1}
\]

then

\[
 \boxed{\quad C(G)>H(G).\quad}
 \tag{2}
\]

More quantitatively,

\[
 C(G)-H(G)\ge
 \frac{1265}{39936}\exp(-4d)\,m\,(n-2)!>0.
 \tag{3}
\]

If \(G\) is complete, then \(C(G)=H(G)=n!\), independently of (1). Thus, in the near-complete graph range \(n\ge24\Delta(\overline G)+4\), equality occurs exactly for complete graphs.

The empty-graph convention is needed for induced residual graphs, even though (1) itself implies \(n\ge28\).


### 1.1 Proof of Lemma L: random injections and the product bound

We use Lu and Székely, *Using Lovász Local Lemma in the Space of Random
Injections*, Electronic Journal of Combinatorics 14(1), R63 (2007),
[author PDF](https://people.math.sc.edu/lu/papers/randinj.pdf),
[DOI](https://doi.org/10.37236/981). The precise external ingredients are
Theorem 1 (PDF p.4) and Lemma 3 (PDF p.2).
Theorem 1 makes the conflict graph of canonical partial-injection events
a negative dependency graph. Lemma 3 then gives the quantitative conclusion
\[
 \Pr\!\left(\bigcap_i\overline{A_i}\right)\ge\prod_i(1-x_i)
\]
whenever
\[
 \Pr(A_i)\le x_i\prod_{j\sim i}(1-x_j),\qquad 0\le x_i<1.
\]
The conditioning in negative dependency is on avoidance of an arbitrary
set of nonneighbor events. Ordinary independence is not being assumed.

Let \(K=\overline{F_0}\), \(|V(K)|=N\), \(q_0=|E(F_0)|\), and
\(\Delta(F_0)\le d\). Choose a uniform random bijection
\(\sigma:[N]\to V(K)\). For each position \(1\le i<N\) and each oriented
forbidden edge \((u,v)\) of \(F_0\), put
\[
 A_{i;u,v}=\{\sigma(i)=u,\ \sigma(i+1)=v\}.
\]
These are canonical events of probability
\[
 p=\frac1{N(N-1)},\qquad
 M=2q_0(N-1)\le N(N-1)d.
\]
Avoidance of every event is exactly a valid ordered Hamilton list in \(K\).
If \(q_0=0\), avoidance has probability one, so the conclusion is immediate.

Two canonical events conflict exactly when their partial injections
cannot coexist: either a common domain point has two different prescribed
images, or a common image point has two different prescribed preimages.
Consistently sharing a mapping is not automatically a conflict.
For a fixed event, domain overlap allows at most three starting positions,
each with at most \(2q_0\le Nd\) events, and thus at most \(3Nd\) events.
Image overlap involves its two image endpoints, with at most \(4d\)
oriented forbidden edges in total at each of the \(N-1\) positions.
Consequently the true conflict degree is bounded by
\[
 D_{\rm true}\le 3Nd+4d(N-1)\le 7Nd=:D.
\]
This union bound may count the event itself, compatible overlaps and
duplicates; all of them only enlarge the bound. Both types of conflict
have been included.

Take \(x=3p\). As \(N\ge24d+2\ge26\),
\[
 \frac{Dx}{1-x}
 =\frac{21d}{N-1-3/N}
 <\frac{21d}{N-2}\le\frac78.
\]
The inequality \(\log(1-x)\ge-x/(1-x)\), together with
\(\exp(1)<3\), yields
\[
 (1-x)^D>\exp(-7/8)>\frac13,
 \qquad p<x(1-x)^D\le x(1-x)^{D_{\rm true}}.
\]
The product-form local lemma therefore applies. Since \(Mx\le3d\)
and \(x<1/4\),
\[
 \frac{H(K)}{N!}
 \ge(1-x)^M
 \ge\exp\!\left(-\frac{Mx}{1-x}\right)
 \ge\exp\!\left(-\frac{3d}{1-x}\right)
 \ge\exp(-4d).
\]
This proves Lemma L for every parameter in its stated range.

The graph-packing construction in Section 4 of the cited paper already
uses these edge-to-forbidden-edge canonical events. Taking the first
graph to be the position path gives the present event family.
Thus this is an explicit finite-parameter application of an existing
method, not a claim of a new local lemma or a new probability space.

## 2. Exact signed cycle identity

A directed cycle in \(F\) has length at least two and is considered up to rotation. For length at least three, the two orientations are different cycles. A directed 2-cycle on an undirected edge is a single object.

Let \(\mathfrak C\) range over collections of pairwise vertex-disjoint such cycles. Write

\[
 U(\mathfrak C)=\bigcup_{\gamma\in\mathfrak C}V(\gamma),
 \qquad k(\mathfrak C)=|U(\mathfrak C)|.
\]

The empty collection has support zero. The following identity is valid for all finite \(G\), including \(n=0\):

\[
 \boxed{
 C(G)=
 \sum_{\mathfrak C}
 (-1)^{k(\mathfrak C)}
 H(G-U(\mathfrak C)).
 }
 \tag{4}
\]

Equivalently,

\[
 C(G)=
 \sum_{S\subseteq V}
 (-1)^{|S|}
 \operatorname{per}(\operatorname{Adj}(F)[S])
 H(G-S).
 \tag{5}
\]

### 2.1 Inclusion-exclusion for the permanent

Start with all \(n!\) permutations \(\sigma\) of \(V\). The forbidden matrix entries are exactly the ordered pairs \(u\to v\) such that \(\{u,v\}\in E(F)\). Thus \(C(G)\) is obtained by excluding the events \(\sigma(u)=v\) for these ordered pairs.

For a chosen collection of forbidden assignments, the intersection is empty if two assignments use the same row with different images, or the same column with different preimages. Otherwise the chosen directed graph has indegree and outdegree at most one. Its nontrivial components are directed cycles and consistently oriented directed paths. If \(q\) assignments have been chosen, there are \((n-q)!\) completions to a permutation.

Fix the directed cycle collection \(\mathfrak C\), with support \(S\) of size \(k\). Each of its cycle vertices contributes exactly one chosen assignment, so the cycles contribute \(k\) assignments and the sign \((-1)^k\). On the residual vertex set \(R=V\setminus S\), the remaining chosen assignments form vertex-disjoint directed paths, without directed cycles. Their undirected edges form a linear forest \(L_0\) in \(F[R]\).

If \(L_0\) has \(e\) edges and \(c\) nontrivial path components, there are exactly \(2^c\) consistent orientations. The combined contribution of these oriented forests is therefore

\[
 (-1)^k
 \sum_{\substack{L_0\subseteq F[R]\\ L_0\text{ a linear forest}}}
 (-1)^{|E(L_0)|}
 2^{c(L_0)}
 (|R|-|E(L_0)|)!.
 \tag{6}
\]

### 2.2 Inclusion-exclusion for ordered Hamilton lists

Now start with all \(|R|!\) ordered lists of \(R\). For each undirected edge of \(F[R]\), exclude the event that its endpoints are consecutive in either order.

A simultaneous set of these adjacency requirements can occur in a linear list if and only if the selected edges form a linear forest. Every nontrivial component can be oriented in two ways; contracting all its components leaves \(|R|-|E(L_0)|\) blocks. The intersection size is consequently

\[
 2^{c(L_0)}(|R|-|E(L_0)|)!.
\]

The sum in (6) is precisely \(H(G[R])\). Summing over \(\mathfrak C\) proves (4). Grouping collections by their support gives (5), because the permanent of \(\operatorname{Adj}(F)[S]\) counts exactly the directed cycle covers of \(S\), with the stated conventions for orientation and 2-cycles.

For \(R=\varnothing\), the only forest is empty and its contribution is \(0!=1\). Thus the empty residual list is included exactly once.

## 3. Positive baseline and the two negative parts

From now on assume (1), and set

\[
 T=\frac1{n!}
 \sum_{\{a,b\}\in E(F)}H(G-\{a,b\}).
 \tag{7}
\]

Every summand in (7) is a positive term of (4): its cycle collection consists of the unique directed 2-cycle on \(\{a,b\}\). These are distinct configurations for distinct edges.

Define

\[
 \mathcal N_{\mathrm s}=
 \frac1{n!}
 \sum_{\substack{\mathfrak C:\ k(\mathfrak C)\text{ odd}\\
                         k(\mathfrak C)\le n/2}}
 H(G-U(\mathfrak C)),
 \tag{8}
\]

and

\[
 \mathcal N_{\mathrm t}=
 \frac1{n!}
 \sum_{\substack{\mathfrak C:\ k(\mathfrak C)\text{ odd}\\
                         k(\mathfrak C)>n/2}}
 H(G-U(\mathfrak C)).
 \tag{9}
\]

All other positive terms may be discarded for a lower bound. Therefore

\[
 \frac{C(G)-H(G)}{n!}
 \ge T-\mathcal N_{\mathrm s}-\mathcal N_{\mathrm t}.
 \tag{10}
\]

The estimates below first prove \(\mathcal N_{\mathrm s}\le(10/39)T\) without Lemma L. Lemma L is used only when the tail bound is compared with \(T\).

## 4. Counts of directed complement cycles

Let \(\Gamma_\ell\) denote the set of directed cycles of length \(\ell\) in \(F\), with the conventions of Section 2, and put \(N_\ell=|\Gamma_\ell|\).

For a fixed undirected edge \(e=\{a,b\}\) and \(\ell\ge3\), let \(A_\ell(e)\) count the directed \(\ell\)-cycles containing \(e\). Then

\[
 A_\ell(e)\le 2d^{\ell-2}.
 \tag{11}
\]

To see this, first choose which of \(a\to b\) and \(b\to a\) is used. Starting with that directed edge, choose the remaining \(\ell-2\) vertices in cyclic order. Each choice has at most \(d\) possibilities. The requirements that all vertices be distinct and that the last chosen vertex be adjacent to the start can only reduce the count. Rotation does not create extra representations after the starting directed edge is fixed.

For \(\ell\ge3\), each directed cycle has exactly \(\ell\) underlying undirected edges. Consequently

\[
 \ell N_\ell=\sum_{e\in E(F)}A_\ell(e)
 \le 2m d^{\ell-2}.
\]

For \(\ell=2\), one has \(N_2=m\), which agrees exactly with the same numerical upper bound. Thus, for every \(\ell\ge2\),

\[
 \boxed{\quad N_\ell\le\frac{2m d^{\ell-2}}{\ell}.\quad}
 \tag{12}
\]

The proof for \(\ell=2\) is separate: a 2-cycle has one underlying undirected edge, so the edge-incidence identity for \(\ell\ge3\) must not be applied to it.

## 5. Reinsertions with a recoverable history

Set

\[
 L=\frac n2-2d.
 \tag{13}
\]

Under (1), \(L\ge10d+2>0\).

**Insertion lemma.** If \(\{a,b\}\subseteq U\subseteq V\), \(k=|U|\le n/2\), then

\[
 \boxed{
 H(G-U)\le H(G-\{a,b\})\,L^{-(k-2)}.
 }
 \tag{14}
\]

This lemma does not require \(\{a,b\}\in E(F)\); that condition will be used only for the baseline.

**Proof.** Order the \(k-2\) vertices of \(U\setminus\{a,b\}\) by the fixed total order. Start from any Hamilton list of \(G-U\), and insert them in that order.

At a given stage let the current list have \(r\) vertices. It has \(r+1\) insertion slots: one before the first vertex, one after the last, and the \(r-1\) gaps between consecutive vertices. The vertex being inserted has at most \(d\) nonneighbors in the current list. Each such nonneighbor can forbid at most two slots, namely the slots immediately before and after it. A union bound therefore leaves at least

\[
 r+1-2d\ge n-k+1-2d\ge L+1\ge L
 \tag{15}
\]

legal slots. This count includes the endpoint slots correctly: an endpoint insertion requires only the one new adjacency. Also \(r\ge n-k\ge n/2\ge14\), so there is no empty-list boundary in this lemma.

Each initial list has at least \(L^{k-2}\) insertion histories. Distinct histories, including those arising from different initial lists, yield distinct final lists on \(V\setminus\{a,b\}\). Indeed, from a final list in the image, delete the inserted vertices in the reverse of their prescribed order. At each deletion, its position recovers its unique preceding insertion slot; the remaining ordered list is exactly the preceding stage. At the end this recovers the initial list. Thus the final list determines the entire history.

This is an injection for each fixed triple \((U,a,b)\); no assertion of injectivity between different sets \(U\) is needed. Counting its outputs proves (14). If there are no initial lists, the inequality is immediate. \(\square\)

## 6. Small-support negatives

Fix once and for all a total order on the finite set of directed cycles of \(F\), and a total order on its undirected edges.

Every negative collection has odd total support. It therefore contains an odd cycle, whose length is at least three. Choose its first odd cycle \(Q\), and choose the first undirected edge \(e=\{a,b\}\) on \(Q\). This assigns each negative collection to exactly one edge and one anchored directed odd cycle.

For a negative collection of support \(U\) with \(k=|U|\le n/2\), (14) gives

\[
 \frac{H(G-U)}{n!}
 \le \frac{H(G-\{a,b\})}{n!}\,L^{-(k-2)}.
 \tag{16}
\]

For a fixed edge \(e\), write the chosen collection as \(\{Q\}\cup\mathfrak R\). Originally, all cycles in this expression are mutually vertex-disjoint. After applying (16), enlarge the sum as follows:

1. permit every odd directed cycle \(Q\) containing \(e\);
2. permit \(\mathfrak R\) to be an arbitrary subset of all directed cycles of \(F\);
3. discard the parity condition, the support cutoff, and all disjointness restrictions.

All weights are nonnegative. In this enlarged family, the exponent attached to a subset is the sum of its cycle lengths, even when cycles overlap; it is not the size of its union. Each original summand is present with its original weight. Including \(Q\) also among the permitted members of \(\mathfrak R\) only adds terms.

Let \(q=d/L<1\). By (11),

\[
 \sum_{\substack{\ell\ge3\\ \ell\text{ odd}}}
 A_\ell(e)L^{-(\ell-2)}
 \le 2\sum_{\ell\ge3}q^{\ell-2}
 =\frac{2q}{1-q}.
 \tag{17}
\]

The remaining-cycle factor is at most

\[
 \prod_{\gamma\in\bigcup_{\ell\ge2}\Gamma_\ell}
 (1+L^{-|\gamma|})
 \le
 \exp\!\left(\sum_{\ell\ge2}N_\ell L^{-\ell}\right).
 \tag{18}
\]

Using \(2/\ell\le1\) in (12),

\[
 \sum_{\ell\ge2}N_\ell L^{-\ell}
 \le \frac{m}{L^2}
       \sum_{\ell\ge2}q^{\ell-2}
 =\frac{m}{L^2(1-q)}.
 \tag{19}
\]

Summing (16) over all assigned collections and then over \(e\) proves

\[
 \mathcal N_{\mathrm s}\le
 T\frac{2q}{1-q}
 \exp\!\left(\frac{m}{L^2(1-q)}\right).
 \tag{20}
\]

The count is anchored to one undirected edge. There is no factor \(m\) in front of the first factor in (20): summing those anchored baseline weights already gives \(T\). There is also no extra orientation factor outside (11).

### 6.1 Evaluation of the uniform constant

Since \(n\ge24d+4\), one has \(L\ge10d+2\), so \(q\le1/10\) and

\[
 \frac{2q}{1-q}\le\frac29.
 \tag{21}
\]

Also \(m\le nd/2\), and

\[
 \begin{aligned}
 \frac{m}{L^2(1-q)}
 &=\frac{m}{L(L-d)}\\
 &\le\frac{2nd}{(n-4d)(n-6d)}\\
 &\le\frac{16d}{5n}\\
 &\le\frac2{15}.
 \end{aligned}
 \tag{22}
\]

For the penultimate inequality, \(n\ge24d\) gives
\(n-4d\ge5n/6\) and \(n-6d\ge3n/4\).

For \(0\le x<1\), the power series gives \(\exp(x)\le(1-x)^{-1}\). Hence

\[
 \exp(2/15)\le\frac{15}{13}.
 \tag{23}
\]

Combining (20)--(23),

\[
 \boxed{\quad
 \mathcal N_{\mathrm s}\le
 \frac29\frac{15}{13}T=\frac{10}{39}T.
 \quad}
 \tag{24}
\]

## 7. Large-support tail

For \(0\le k\le n\), the trivial list bound gives

\[
 \frac{H(G-U)}{n!}
 \le\frac{(n-k)!}{n!}
 =\frac1{(n)_k}.
 \tag{25}
\]

This includes \(k=n\) because \(H(\varnothing)=0!=1\).

We will use

\[
 \frac1{(n)_k}\le(3/n)^k.
 \tag{26}
\]

For \(k=0\), this is equality. For \(1\le k\le n\), the average of the first \(k\) terms of the decreasing list
\(\log n,\log(n-1),\ldots,\log1\) is at least the average of the entire list. Since

\[
 \log(n!)\ge\int_1^n\log x\,dx=n\log n-n+1,
\]

one gets \((n)_k\ge(n/\exp(1))^k>(n/3)^k\). Here \(\exp(1)<3\), for example directly from its power series. This proves (26) without a restriction on how close \(k\) is to \(n\).

Put

\[
 t=6/n.
 \tag{27}
\]

If \(k>n/2\), then

\[
 (3/n)^k=2^{-k}t^k\le2^{-n/2}t^k.
 \tag{28}
\]

After (25)--(28), discard the parity and support restrictions and enlarge the vertex-disjoint cycle collections to arbitrary nonempty subsets of directed cycles. Therefore

\[
 \mathcal N_{\mathrm t}\le
 2^{-n/2}
 \left[
 \prod_{\gamma}(1+t^{|\gamma|})-1
 \right]
 \le
 2^{-n/2}\left[\exp(S(t))-1\right],
 \tag{29}
\]

where

\[
 S(t)=\sum_{\ell\ge2}N_\ell t^\ell.
\]

The subtraction of one removes the empty collection. As in Section 6, the relaxed subset weights use the sum of cycle lengths.

From (12) and \(dt=6d/n\le1/4\),

\[
 S(t)\le
 \frac{mt^2}{1-dt}
 \le48\frac{m}{n^2}.
 \tag{30}
\]

Furthermore,

\[
 48m/n^2\le24d/n<1.
 \tag{31}
\]

For \(0\le s\le1\), one has
\(\exp(s)-1\le s\exp(s)\le\exp(1)s<3s\).
Using the non-strict bound \(3s\) with (29)--(31) yields

\[
 \boxed{\quad
 \mathcal N_{\mathrm t}\le
 144\frac{m}{n^2}\,2^{-n/2}.
 \quad}
 \tag{32}
\]

This bound includes every full-cover configuration, so empty residual lists require no separate exception.

## 8. Use of Lemma L and completion of the proof

For each \(e=\{a,b\}\in E(F)\), the induced complement \(F-\{a,b\}\) has \(N=n-2\ge24d+2\) vertices and maximum degree at most \(d\). Lemma L therefore implies

\[
 H(G-\{a,b\})\ge \exp(-4d)(n-2)!.
\]

Summing over edges,

\[
 \boxed{\quad
 T\ge \exp(-4d)\frac{m}{(n)_2}>0.
 \quad}
 \tag{33}
\]

This is the first line of the positive-versus-negative comparison that uses Lemma L.

Combining (32) and (33),

\[
 \begin{aligned}
 \frac{\mathcal N_{\mathrm t}}T
 &\le
 144\exp(4d)\frac{n(n-1)}{n^2}\,2^{-n/2}\\
 &\le144\exp(4d)\,2^{-(12d+2)}\\
 &=36\left(\frac{\exp(4)}{4096}\right)^d\\
 &\le36\left(\frac{81}{4096}\right)^d\\
 &\le\frac{729}{1024}.
 \end{aligned}
 \tag{34}
\]

The second line uses \(n/2\ge12d+2\). The fourth uses \(\exp(1)<3\), and the last uses the integer \(d\ge1\) and \(81/4096<1\).

By (10), (24), and (34),

\[
 \begin{aligned}
 \frac{C(G)-H(G)}{n!}
 &\ge
 \left(1-\frac{10}{39}-\frac{729}{1024}\right)T\\
 &=\frac{1265}{39936}T>0.
 \end{aligned}
 \tag{35}
\]

Substitution of (33) gives (3).

When \(G\) is complete, \(I+\operatorname{Adj}(G)=J\), so its permanent is \(n!\); every ordered list is a Hamilton list, so \(H(G)=n!\). This proves the complete-graph equality statement without Lemma L.

## 9. Boundary, multiplicity, and scope record

The following points are part of the proof rather than numerical evidence.

- **Hamilton lists versus cycles.** \(H\) counts linear ordered lists; the cycles used in the expansion belong to \(F\).
- **Length two.** A directed 2-cycle is counted once. Its global bound is verified separately in Section 4.
- **Long-cycle orientation.** Opposite orientations are distinct and are already included in the factor two in (11).
- **Anchor multiplicity.** Every original negative collection is assigned one odd cycle and one undirected edge. Further choices are introduced only in an upper-bound relaxation.
- **Repeated vertices after relaxation.** Formal weights use sums of lengths, not union cardinalities. The original disjoint collections retain exactly their original weight.
- **Insertion recovery.** A fixed insertion order and reverse deletions recover every slot and the initial list. Injectivity between different supports is not asserted or needed.
- **Empty residual lists.** They are excluded from the small-support insertion lemma by \(k\le n/2\); they are included in the tail through \(0!=1\).
- **Strictness.** It comes from the positive margin \(1265/39936\) and \(T>0\), the latter supplied by Lemma L.
- **All vertex counts.** The proof is uniform for every \(n,d\) satisfying (1); no finite graph-order table enters it.
- **Original conjecture.** Graphs outside (1), apart from the complete-graph equality observation, are not settled by this theorem.

## 10. Evidence, attribution and remaining scope

The original combinatorial draft was explicitly conditional on Lemma L;
its frozen hash is
1adf607d9f5d39efc3d9fa85401cdc812eb495c7e537167b197f48f71e32f8ab.
The separate probability manuscript supplying that lemma has frozen hash
0ade0d20ec9e9b5b59345e4ed98b2c14fa48acb5bf9fc66f9dd02022e639f17d.
All numbered combinatorial formulas and their proofs are retained here.
Section 1.1 supplies the missing proof rather than merely dropping the
conditional hypothesis. The source-mapping record and the exact integrated
hash are in [round-10 evidence](../audit/narayanan01/round10/README.md).

The [targeted prior-art record](../audit/narayanan01/round10/lll/TARGETED_PRIOR_ART.md)
lists the exact Web and GitHub queries and actual reading scope.
Lu–Székely's method is explicit prior art. No exact published instance of the
near-complete comparison was located within those bounded searches; this
does not establish originality, absence of a solution, or the current
worldwide status of the full problem. Complete third-party PDFs and page
images were inspected locally; their URLs, versions and hashes are recorded,
without republishing the full papers in this repository.

The author arithmetic diagnostics and independent targeted diagnostics
check transcription, orientation, empty-residual and conflict-count risks.
They are not graph-order tables or substitutes for the uniform proofs.
No new Lean/Lake compilation or CI execution is claimed.

The theorem covers all cycle lengths, all numbers of odd cycles and all
residual-path sizes for graphs satisfying its near-complete hypothesis.
What remains open is the unrestricted mixed residual-capacity problem
outside that range, including general low-Psi/Theta rows and the global
recovery questions for other odd lengths, arbitrary odd layers and
nonempty residual paths. In particular no claim is made to solve the
K4–bridge–triangle auxiliary recovery benchmark.
