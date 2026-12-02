# Independent review of the joined dense-complement proof

Date: 2026-12-02 (UTC)

Role: independent adversarial mathematical reviewer. This reviewer did not author or modify either input manuscript and did not import or execute either author's diagnostic code.

## 1. Verdict and exact scope

**SCOPED ACCEPTANCE.** The two frozen manuscripts, read together with the cited Lu-Szekely theorem, establish the following statement:

Let G be a finite simple undirected graph on n vertices, let F be its complement, let d=Delta(F)>=1, and let m=|E(F)|. Let H(G) count ordered linear Hamilton vertex lists, with H(empty)=1, and let C(G)=per(I+Adj(G)). If n>=24d+4, then

\[
C(G)-H(G)\ge \frac{1265}{39936}e^{-4d}m(n-2)!>0.
\]

No P0, P1, or P2 mathematical defect was found in the reviewed joined chain. In particular, the external dependency called Lemma L in the combinatorial manuscript is supplied by the probability manuscript with the same quantifiers and conventions.

This acceptance is for the exact two hashes below, interpreted as a joined proof. The combinatorial manuscript by itself remains conditional, as it explicitly says. A later integrated manuscript is a different artifact and needs a preservation check; this report does not silently certify unreviewed edits.

The arbitrary-graph symmetric 0/1 Narayanan problem remains open within the scope of this work. This report establishes no theorem for graphs outside the displayed range, apart from the complete-graph equality observation already in the drafts. It makes no claim of originality, optimal constants, Lean formalization, or independent verification of the previous nine rounds.

### Severity record

| Severity | Findings | Disposition |
|---|---:|---|
| P0: a reviewed mathematical claim is false or its proof has a load-bearing gap | 0 | No blocker found |
| P1: a concrete material defect within the requested review scope | 0 | No correction required by this review |
| P2: an advisory mathematical defect or acknowledged residual issue needing tracking | 0 | Scope limits are stated above; they are not defects |

## 2. Frozen inputs and source verification

The manuscript hashes were computed and matched before their contents were read.

| Input relative to /workspace/scratch/narayanan-round10-20261202 | SHA-256 |
|---|---|
| dense/DENSE_COMPLEMENT_COMBINATORIAL_DRAFT.md | 1adf607d9f5d39efc3d9fa85401cdc812eb495c7e537167b197f48f71e32f8ab |
| lll/LLL_TECHNICAL_REVIEW.md | 0ade0d20ec9e9b5b59345e4ed98b2c14fa48acb5bf9fc66f9dd02022e639f17d |
| lll/randinj_source.pdf | 6eeeb99cf58024be35706e63dc5afa617f9d09a283c100fa5df5e98b56331c59 |

The PDF hash was likewise verified before inspecting it. The original source URL was opened independently:

Linyuan Lu and Laszlo Szekely, *Using Lovasz Local Lemma in the Space of Random Injections*, author PDF, <https://people.math.sc.edu/lu/papers/randinj.pdf>.

I independently rendered and visually inspected PDF pages 2 and 4. Page 2, Lemma 3 and equations (1)-(4), states the avoidance-conditioned negative-dependency hypothesis and the product lower bound. Page 4 defines conflict using inconsistent images **or** inconsistent preimages, and Theorem 1 supplies a negative dependency graph for canonical events. The complement bars are visible in the rendered page; text extraction alone was not used to infer their presence. I also read the extracted proof on pages 4-6 to check the meaning of the canonical-event statement.

These source pages support the exact external theorem used. They do not themselves state the new dense-complement inequality; its derivation is in the reviewed manuscripts. Source renders and extracted text are local inspection evidence, not new authored material for publication.

## 3. Exact signed identity

**Accepted: combinatorial manuscript Section 2, equations (4)-(6).**

The permanent inclusion-exclusion begins with all permutations and excludes precisely the off-diagonal assignments belonging to F. A nonempty intersection is a partial injection, so each selected-assignment component is either a consistently directed path or a directed cycle. The selected cycle components are uniquely determined. Removing a cycle collection of support k removes exactly k selected assignments, which supplies the factor (-1)^k.

After fixing those cycles, the remaining selected assignments are directed paths. Their underlying edges form a linear forest in the residual complement graph. Conversely, every such linear forest has exactly two orientations per nontrivial path component. Its contribution is the inclusion-exclusion contribution for forbidding unordered adjacent pairs in a linear list. The factorial is (|R|-|E(L_0)|)!, including isolated residual vertices as blocks. This is exactly the ordered-list count H(G[R]).

There is no unaccounted rotation factor. Directed cycles are already considered up to rotation. Reversal supplies a different cycle at length at least three. A 2-cycle is the single partial permutation a->b, b->a, so it is counted once. The permanent of Adj(F)[S] has precisely those conventions because its permutations have no fixed points and decompose uniquely into directed cycles.

The proof correctly retains the empty residual list. Its forest sum is 0!=1. This is essential at full support, and it also gives the correct identity when the whole vertex set is empty.

## 4. Cycle counts and the positive baseline

**Accepted: Sections 3-4, equations (7)-(12).**

Each forbidden undirected edge contributes exactly one positive singleton 2-cycle term H(G-{a,b}) to the signed identity. These terms are distinct, and they form T after division by n!. All remaining even-support contributions are nonnegative. Therefore discarding them yields the stated lower bound by T minus the two odd-support sums.

For a directed cycle of length ell>=3 through an undirected edge e, fixing one of the two directions through e fixes the rotational representation. There are at most d choices for each of its ell-2 remaining vertices. Closing the cycle and requiring distinct vertices only remove choices. Hence A_ell(e)<=2d^(ell-2). Such a cycle has ell distinct underlying edges, yielding ell*N_ell<=2m*d^(ell-2).

The separate length-two calculation N_2=m is necessary and is present. The manuscript does not apply the ell-edge incidence identity to a 2-cycle, whose underlying undirected edge set has only one element. The resulting numerical bound N_ell<=2m*d^(ell-2)/ell is valid for every ell>=2.

## 5. Insertion lemma and recovery

**Accepted: Section 5, equations (13)-(15).**

For each fixed U and two fixed distinct anchor vertices a,b in U, the insertion order on U minus {a,b} is deterministic. A list of length r has r+1 available positions. A nonneighbor of the inserted vertex invalidates at most the two positions adjacent to it; the endpoint case invalidates only its incident endpoint position and possibly the neighboring internal position. Thus at least r+1-2d slots are legal.

Since k<=n/2 and r>=n-k, this count is at least L+1 and hence at least L, where L=n/2-2d>0. The final theorem's range gives L>=10d+2. Odd n causes no problem: these are inequalities involving an integer slot count and a real lower bound.

The history-to-final-list map is injective for the fixed insertion order. From a final list in its image, delete the prescribed inserted vertices in reverse order. The position of each deletion is the preceding insertion slot, and the remaining list is exactly the preceding state. This recovers both the seed list and every slot. It is not necessary to claim that deleting an arbitrary vertex from an arbitrary Hamilton list preserves a Hamilton list, and the proof does not make that claim.

The injection is only needed for each fixed U,a,b. The proof never relies on injectivity between different supports U. Empty seed lists are outside this lemma's range and are instead handled in the tail.

## 6. Small-support upper bound

**Accepted: Section 6, equations (16)-(24).**

An odd support size forces at least one odd-length cycle. The fixed cycle order and edge order assign each original negative collection a unique odd cycle Q and a unique undirected edge e in Q. For this assignment, the insertion lemma compares its residual H count with the baseline count associated with that same edge.

For an original disjoint collection, the exponent factorizes as

\[
L^{-(k-2)}=L^{-(|Q|-2)}\prod_{\gamma\in\mathfrak R}L^{-|\gamma|}.
\]

After this step, allowing arbitrary remaining cycle subsets and overlaps is a valid enlargement of a nonnegative sum. The relaxed weights use the sum of lengths. They do not replace it with the cardinality of an overlapping union. Every original term is therefore retained with its correct weight. Allowing Q again in the relaxed remainder only adds terms.

The anchored cycle factor is at most 2q/(1-q), with q=d/L. The remaining-cycle factor is at most exp(m/[L^2(1-q)]). Summing the edge-indexed baseline weights produces T, so an additional factor m outside these factors would be erroneous; the manuscript has no such factor.

The uniform arithmetic is correct:

\[
q\le\frac1{10},\qquad
\frac{m}{L(L-d)}\le
\frac{2nd}{(n-4d)(n-6d)}\le
\frac{16d}{5n}\le\frac2{15}.
\]

Using exp(x)<=1/(1-x) for 0<=x<1 then yields

\[
\mathcal N_s\le\frac29\frac{15}{13}T=\frac{10}{39}T.
\]

This part of the proof requires no probabilistic lower bound.

## 7. Large-support tail and full covers

**Accepted: Section 7, equations (25)-(32).**

The trivial bound H(G-U)<=(n-k)! remains valid at k=n because H(empty)=1. For all 1<=k<=n, the average of the first k entries of the decreasing sequence log n,...,log 1 is at least its full average. The integral bound for log(n!) therefore gives (n)_k>=(n/e)^k>(n/3)^k. This does not rely on k being bounded away from n.

For k>n/2, taking t=6/n yields (3/n)^k<=2^(-n/2)t^k. The original collections in this tail are nonempty, so the relaxed product correctly subtracts one. As in the small-support bound, formal subset weights are sums of cycle lengths, which preserves the original disjoint terms.

The cycle count and dt<=1/4 imply S(t)<=48m/n^2. The degree bound gives 48m/n^2<=24d/n<1. Hence exp(S)-1<=3S and

\[
\mathcal N_t\le144\frac{m}{n^2}2^{-n/2}.
\]

Every full-cover configuration is included; there is no missing residual-empty exception.

## 8. Lemma L, exact conflict graph, and product probability

**Accepted: probability manuscript Sections 2-6.**

The probability space is the uniform bijection from N positions to N vertices, so each outcome is one ordered linear Hamilton candidate. There are N-1 adjacent position pairs, and each undirected forbidden edge supplies two oriented canonical events. Thus

\[
p=\frac1{N(N-1)},\qquad
M=2|E(F')|(N-1)\le N(N-1)d.
\]

Avoidance of all these events is exactly the Hamilton-list condition. No first-last adjacency, rotation quotient, or reversal quotient is introduced.

The manuscript uses the true canonical-event conflict condition from the source, checking both domain and image consistency. Sharing an identical assignment is not by itself a conflict; a shared image assigned elsewhere can still cause a conflict despite agreement on the shared domain. The degree upper bound is safely obtained by counting all overlaps: at most 3Nd for intersecting position pairs and 4d(N-1) for forbidden ordered edges incident to either prescribed image. This gives D=7Nd as an upper bound, not an asserted exact degree. Including the event itself or compatible overlaps in this upper count only makes it more conservative.

With x=3/[N(N-1)] and N>=24d+2>=26, one has 0<x<1/4. Moreover,

\[
\frac{Dx}{1-x}=\frac{21d}{N-1-3/N}<\frac78.
\]

The logarithm bound log(1-x)>=-x/(1-x) then gives (1-x)^D>e^(-7/8)>1/3. Consequently p<x(1-x)^D, which is sufficient for every true conflict degree at most D. The inequalities are uniform for all allowed integers N,d.

As a separate algebra check, writing N=24d+2+s and d=1+r reduces the positive numerator needed for Dx/(1-x)<7/8 to

\[
N(N-1-24d)-3=23+24r+27s+24rs+s^2>0.
\]

The source's product conclusion gives avoidance probability at least (1-x)^M. Since Mx<=3d and x<=1/4,

\[
\log (1-x)^M\ge-\frac{Mx}{1-x}\ge-\frac{3d}{1-x}\ge-4d.
\]

Thus H(overline(F'))>=e^(-4d)N!, exactly Lemma L. If F' has no edges, the event family is empty and the probability is one; this case is explicitly handled.

For each deleted forbidden edge of the original graph, N=n-2>=24d+2 and the residual forbidden graph has maximum degree at most the original d. The lemma does not require equality of that residual degree with d. Therefore

\[
T\ge e^{-4d}\frac{m}{n(n-1)}>0.
\]

## 9. Final constants and strictness

**Accepted: combinatorial manuscript Section 8, equations (33)-(35).**

The tail-to-baseline ratio satisfies

\[
\frac{\mathcal N_t}{T}
\le144e^{4d}2^{-n/2}
\le36\left(\frac{e^4}{4096}\right)^d
\le36\left(\frac{81}{4096}\right)^d
\le\frac{729}{1024}.
\]

The first step merely drops the factor (n-1)/n<=1. The next uses n>=24d+4. The last two use e<3 and integer d>=1. The upper bound remains valid at the smallest admissible d and for all larger n,d.

The exact remaining coefficient is

\[
1-\frac{10}{39}-\frac{729}{1024}=\frac{1265}{39936}>0.
\]

Multiplication by n! and the lower bound on T yield the claimed explicit difference. Since d>=1 forces m>=1, strict positivity follows. When d=0, the graph is complete, I+Adj(G) is the all-ones matrix, and both counts are n!. Thus the equality statement within the stated dense range is also correct.

## 10. Independent targeted diagnostics

The accompanying reviewer_diagnostics.py was written for this review and run successfully. Its JSON output records actual values, not a single self-reported success label. Its finite checks are subordinate to the analytic arguments above.

| Target | Independent observed result |
|---|---|
| Signed identity, cycle orientation, support grouping | Seven fixed constructions: empty vertex set, one forbidden edge, triangle, triangle plus edge, two triangles, five-cycle plus edge, and four-clique plus edge. Direct permanent counts equal signed cycle sums; support counts agree with independently calculated complement submatrix permanents. |
| Empty residual list | For a forbidden triangle plus an independent edge, C=19, H=12, and the signed sum is 19. Changing H(empty) to zero would give 21. For two triangles it would give 78 instead of 82. |
| Insertion histories | One fixed ten-cycle forbidden graph, U={0,1,3,5,7}, anchor {0,1}, insertion order 3,5,7: 72 seed lists, 2,390 histories, 2,390 distinct outputs, and exact recovery of every seed and slot sequence. Minimum legal slots by stage were 2,3,4, meeting the r+1-2d bounds. |
| Canonical events | One fixed five-vertex forbidden triangle plus edge: 32 events on 120 permutations; all 496 event pairs agree with the two-sided conflict test; 17,216 nonzero true-nonneighbor avoidance conditions satisfy the required inequality. Avoiding all events gives exactly 12 Hamilton lists. |
| Adversarial omitted-image-conflict witness | A={(0,0),(1,1)} and B={(1,1),(2,0)} agree on the common domain assignment but have an image conflict. P(A)=1/20 while P(A given not B)=1/19. A domain-only conflict graph would fail the claimed negative-dependency condition. The manuscript correctly includes this conflict. |
| Rational constants | Independent exact-fraction calculations give 10/39, 729/1024, and the positive remainder 1265/39936. At N=26,d=1, Dx/(1-x)=546/647<7/8 and 3/(1-x)=1950/647<4. |

These are fixed constructions, not graph-order enumeration. The insertion construction tests the mechanism at k=n/2 outside the final theorem's range; it is not presented as a numerical verification of the final theorem. No finite diagnostic is used to infer a universal claim.

## 11. Actions and preservation record

Only the new joined theorem and its cited source were reviewed. No previous round was rerun. No repository file, remote service, Lean file, CI configuration, or original input was modified. All authored review artifacts are confined to /workspace/scratch/narayanan-round10-20261202/reviews/dense.

The two original manuscript hashes were checked again by the diagnostic run and again when freezing this report. The review report, diagnostic script, diagnostic output, and source-inspection evidence are sealed in the accompanying SHA256SUMS.txt. The source evidence should remain inspection material; publication can cite its URL and hash instead of copying the PDF or extracted pages.

Final disposition: accept the mathematical joined chain for the exact scoped theorem, subject only to preserving this reviewed content in any later integrated artifact.
