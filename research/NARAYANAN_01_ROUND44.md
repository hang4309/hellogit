# Narayanan ROUND44: three supports, live signatures and common capacity

Date: 2026-12-04 (UTC+8). Research branch: `narayanan-01-20261201`.
Actual initial remote/local HEAD: `9a88bb9d8c14d08493346e685a6ac658bc4db934`.

The fixed target is, for every n>=1 and simple undirected G,
\[
\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G),\qquad F=\overline G.
\]
H counts directed Hamilton vertex orderings, reversal separately, without
requiring a last-to-first edge. **The main conjecture remains OPEN.**
This initial checkpoint establishes §§1–4. The full common-flow extension
is still under review at this checkpoint; it is not asserted by these lemmas.

## 1. Independent issue review and minimal mathematical erratum

The actual branch head, HANDOFF, ROUND43 §§3–6 and 11, original
ROUND21/25 definitions and ROUND36 common residual network were read.
Issues [20](https://github.com/hang4309/open-math-research/issues/20)
through [27](https://github.com/hang4309/open-math-research/issues/27)
were read directly, including all body appendices and all comment pages.
All eight comment collections are empty. Issues 20–26 have unchanged
bodies relative to R43's publication snapshot; issue 27 is new.

### 1.1 ROUND40 after (40.14): A is not Phi(E_s)

For the actual J inverse, L=q-1, m=4 and six length-q even circles remain.
Consequently
\[
\Phi(E_s)=\frac{3q}{q-1},\qquad
A=\Phi(E_s)+\frac{L+1}{2L}=\frac{7q}{2(q-1)}.
\]
All satellite K terms are zero. The original qualification is therefore
\[
K\ge1\iff r_J\le4L-LA=\frac q2-4.
\tag{44.1}
\]
At q=28 this is 108-98=10. Substituting Phi(E_s) for A instead gives
24, so the former literal equality was false. The corrected threshold
still excludes r_J>=q-10 for q>=28, and agrees with
k_0(q)=(8q-16)/(7q) in (40.12). The numeric bounds and the proved
exclusion conclusion are unchanged. The mutable R40 manuscript is
corrected in place; old frozen evidence and SHA256SUMS are not rewritten.

### 1.2 Other reviewed issues and notation

- Issue 20 remains an execution gap at this checkpoint: the existing
  default Lake target and workflow do not compile Narayanan01 on this branch.
- Issues 21–25: the existing control-character/escaping corrections,
  local R15 withdrawal, actual-three-edge-arc E-safe definition, C4
  normalization, conditional complete external-load hypotheses and R28
  scope comparison remain in force. No new mathematical change is needed.
- Issue 26: the local no-matching-triangle hypothesis is additional and
  forces every K term to zero; it does not close the original qualified
  domain. The actual five-C5/three-pair old row has
  K=W=73/3, B=1/3 and h_0 B=2/15 < W-1=70/3. It refutes W-K>=B,
  not its own R27 row condition. Its R25 inverse is a different row.
- Issue 27's glued scalars are present in the Git bytes. Mutable
  HANDOFF/STATUS/research text is being restored against the displayed
  equations and actual graph counts, with values unchanged. Frozen
  audit README and author/review snapshots retain their original bytes;
  the round44 notation record supplies the adjacent correction instead.

The exact generation step that lost equals signs/spaces cannot be
reconstructed from the retained evidence. The verified process defect
is that the earlier integrity gates did not test scalar/word gluing.
A dedicated precommit check is being added; no speculative root cause
is presented as established fact.

## 2. The three-support carrier and its actual residual graph

Let A=(0,1,2,3,4), with only its four path edges, and attach closures
\[
4-b_1-b_2-0,\qquad4-c_1-c_2-0,\qquad4-d_1-d_2-0.
\tag{44.2}
\]
There are eleven theta vertices. Join an ordinary clique O of any even
size q>=2 completely to the theta core. Add four disjoint induced C5
satellites, each attached by one bridge to 0, with no other satellite
cross edges. Thus F is connected and has q+31 vertices. Order theta
vertices before satellites for the original R25 selector.

The only induced long odd supports are the three C7s U_B,U_C,U_D and
the four satellites. Indeed an induced core cycle of length at least
four cannot contain an ordinary universal vertex. A theta cycle uses
two internally disjoint endpoint paths, of lengths 4,3,3,3; a short-path
pair gives an even C6, and a long/short pair gives one of the three C7s.
Bridges are in no cycle. Every R25 source therefore uses exactly one C7
and all four satellites, and the C7 is its original selected support.

For any selected support the residual core is O joined to TWO disjoint
branch edges. The endpoints of different branch edges are nonadjacent.
It is not R43's residual clique. Only actual even covers and actual
cyclic tours are admissible. All such covers and both directions must
be kept in any eventual common theorem; no cover enumeration is used.

Every old inverse of a pool has m=4, matching
\[
M=D^\sigma_v\cup\{p\},\qquad v\in Q,
\tag{44.3}
\]
where D is the unique consecutive matching of U_sigma-v and p is an
actual edge disjoint from U_sigma. Its other four odd circles are the
satellites. Their missing counts are at least 39>20, so their original
K terms vanish. Their actual I degrees also vanish independently:
a single bridge cannot supply two required cross edges. Thus, with
L=|Q| and the complete resulting even normalization Phi,
\[
K(s)=\frac{(4-r_Q/L)_+}{\Phi},\quad
W_s=\frac{D(s)}{4L\Phi},\quad f_{st}=\frac{\beta_{st}}{W_s}.
\tag{44.4}
\]
D(s) sums every root, matching pair, legal pattern and output direction.
No substitution of K for complete W is permitted.

## 3. Strict signature lemma: formal containment versus live pool edges

A **formal signature** (sigma,v) means v belongs to the actual Q and
D^sigma_v is contained in the actual matching M. It is **live** if a
legal actual I operation from this row reaches a pool of that support.
These two definitions are different on the three-support carrier.

### 3.1 At most two formal signatures, with an exact double list

A support has at most one root: all its other vertices already lie in
D and cannot lie on Q. For two supports, different roots would have to
be in their respective exclusive branches, since a root in the other
support would lie in the other D. In that case the union of the two D
endpoint sets has seven vertices. It cannot be a compatible union of
matching edges, whose endpoint count is even. The roots must therefore
agree at a vertex v of A.

For a shared root, each support's branch pair must be matched internally:
matching a branch endpoint to A conflicts with the other D on that A
vertex. The remaining path A-v has a matching exactly for v=0,2,4.
For distinct branches sigma,tau the full matching is consequently
\[
\begin{array}{c|c}
v&M\\\hline
0&\{12,34,\sigma_1\sigma_2,\tau_1\tau_2\}\\
2&\{01,34,\sigma_1\sigma_2,\tau_1\tau_2\}\\
4&\{01,23,\sigma_1\sigma_2,\tau_1\tau_2\}.
\end{array}
\tag{44.5}
\]
Here ij denotes the unordered edge {i,j}. Three signatures would require
two common-path pairs and all three branch pairs: five pairs, while
m=4. This proves the exact formal classification without graph sampling.

### 3.2 A formal double row has zero or eight pool edges

For the sigma pool the borrowed pair p is the tau branch pair, and
conversely. Q contains only v, ordinary vertices and possibly vertices
of the third branch. If a cyclic neighbor x of v is nonordinary, x is
on that third branch and misses both endpoints of both candidate p
pairs. Neither pattern at v can be legal for either support.

If both cyclic neighbors of v are ordinary, both see both endpoints
of either p; two patterns and two new directions give four pool outputs
per support. The eight outputs are distinct because the retained D
matchings differ. Thus every formal double row has exactly zero or
eight actual pool edges. A live double row necessarily has two ordinary
root neighbors. Its actual old direction is ONE row, not two copies.

### 3.3 A live weak-neighbor row must borrow an ordinary endpoint

A single formal signature with a nonordinary cyclic neighbor x must
have root v=0 or 4, and x is on another branch. If p had two theta
endpoints, the residual graph forces p to be an entire branch pair.
It cannot be x's own pair since x is on Q and p is in M. The different
branch pair has no F edge to x, so a pool operation would be impossible.
Thus a live weak-neighbor row has at least one ordinary endpoint in p.
There may be only one legal pattern, so a single live row has two or
four actual pool edges. The R43 four-edge count is not imported unchanged.

## 4. Strict completion of the named double-weak-neighbor row

Retain the actual row (43.28), for every odd L>=9:
\[
Q=(0,c_2,c_1,o_1,\ldots,o_{L-5},d_1,d_2),\qquad
M=\{12,34,b_1b_2,p_{\mathrm{OO}}\},\quad E_s=\varnothing.
\tag{44.6}
\]
There are q=L-3 ordinary vertices, the last two forming p. The five
theta vertices have missing counts 4,6,5,5,6, giving r_Q=26.
All ordinary Q vertices see every matching endpoint. The complete
operation count, including both output directions, is:

| Actual released roots | Number of roots | Legal outputs per root |
| --- | ---: | ---: |
| 0,c_2,c_1,d_1,d_2 | 5 | 4 |
| o_1,o_(L-5) | 2 | 6 |
| Interior ordinary vertices | L-7 | 16 |

At each theta root only p supplies a pattern, and both patterns are
legal. An end ordinary root has one weak cyclic neighbor seeing exactly
one D endpoint, giving two outputs there, and four from p. Interior
ordinary roots have ordinary neighbors, giving four outputs for each
of the four matching pairs. Satellite operations are zero. Hence
\[
D=5\cdot4+2\cdot6+(L-7)16=16L-80,
\]
\[
\Phi=\frac{L+1}{2L},\quad
K=\frac{8L-52}{L+1}\ge1,\quad
W=\frac{8L-40}{L+1},\quad W-K=\frac{12}{L+1}>0.
\tag{44.7}
\]
There is one live B signature and four actual pool outputs. A same-root
D borrow is blocked; neither weak root neighbor has an ordinary other
neighbor, so recipe B is unavailable. Recipe C releases c_1 and borrows
p: its old neighbors c_2 and o_1 both see both ordinary p endpoints.
Both patterns and both directions yield four distinct legal exits.
The resulting matching is D^B_0, and its root c_1 plus matching endpoints
misses the common vertex 0. It is no selected C7, so all exits are outside
every pool. The new even circle retains the ACTUAL edge 0-c_2, and its
released root c_1 misses 0. The same statements hold if d_1 is selected
instead; choose one canonically, not both as separate loss accounts.

If a normalized row loses total ell_s across its four actual pool
edges at rates at most h=2/7, restore ell_s/4 on these four exits.
Since all operated edges use the same Q channel and even length multiset,
\[
\ell_s/4\le h\beta_s/W_s.
\tag{44.8}
\]
This is a legal single-row restoration with full W. It is not by itself
a common-column theorem. At the named L=9 instance, the exact values
are r=26, D=64, K=2 and W=16/5; no positive overload is asserted here.

## 5. Checkpoint boundary and next obligation

Strict analytic at this checkpoint: the original R40 qualification
correction; the three-support formal/live signature classification;
the ordinary-endpoint necessity for weak pool rows; and the complete
K/W computation and C exits for every row (44.6).

Still to verify: exhaustive A/B/C exits for all live rows, including
mixed p with only two pool edges, selected inverse counts from all
supports at one actual target, and one shared complete ledger
\[
Y_t-X_t+h_t\le S_0(t)+S_K(t)+S_W(t),\quad
\sum_tY_{st}=\sum_tX_{st},\quad0\le X_{st}\le f_{st}.
\]
All unchanged qualified ancestors must remain in H. Formal inverse
blocks cannot be counted as chosen increments or deleted from baseline.

Lean/Lake/CI have not yet run for this checkpoint. A matching toolchain
is being prepared; no formal proof or successful CI is claimed until
an actual execution is recorded. Main, CRIM and Draft PR5 are unchanged.
No issue comment/closure, reset, force push, merge or promotion occurs.
