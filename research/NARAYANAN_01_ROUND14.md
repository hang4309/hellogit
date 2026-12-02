# Narayanan round 14: Hamilton-path high-z carrier and conditional K5 flow theorem

Date: 2026-12-02 (UTC+8). Research branch only. The arbitrary-graph inequality remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 change, no issue comment, and no external contact.

## 1. Remote baseline and issue audit

Round-14 started from branch HEAD
`7292908bdc2cd239924956c0974a1f0823a12f61`.
The current HANDOFF, round-13 record and related issues were read.
Issue #21 remains open. The mutable ROUND12/HANDOFF formatting defects have since been repaired, but the frozen author snapshots listed by #21 still retain their original control characters; see the Round-25 audit sidecar. Do not describe #21 as fully resolved. Issue #20
(the Narayanan Lean target/CI evidence gap) is still open. PR #5 remains
open, Draft, unmerged. No issue was commented on or closed.

## 2. Complete S-R join: exact orbit information, but not a useful hard graph

For the round-13 complete join \(F[R]=C_e\), \(F[S]=K_5\),
\(E_F(S,R)=S\times R\), the complementary graph \(G\) has all five
vertices of S isolated. Hence \(H(G)=0\) for \(n>1\), and the original
inequality is trivial on this graph. This carrier tests the auxiliary
matching method, not the difficult positive-Hamilton-path regime.

The 24 P outputs of a fixed D ancestor split into three actual orbits:
- 8 with root in R and triangle containing two S vertices and one R vertex;
- 8 with root in S and an all-S triangle;
- 8 with root in S and a triangle containing one S and two R vertices.

For the complete join, the round-9 all-old-source inverse-degree bounds
are \(\kappa_R=19\) for the R-root orbit and
\(\kappa_S=7e-1\) for either S-root orbit. These are upper bounds for
all formal S/C/P inverses, not exact counts of original-\(\Gamma\)-qualified
positive-current rows.

Within the selected D-ancestor set Z, a P target with an all-S triangle
has three D-ancestor matching choices; either mixed-triangle orbit has
one. This gives the exact selected-set inverse multiplicities
\(d_Z(t)=3,1,1\), respectively, when all those D ancestors are
present. It does not determine
\[
c_Z(t)=1-\sum_{o\notin Z}f(o,t),
\]
because the remaining qualified S/C ancestors and their current
post-transfer weights still have to be counted. The complete shared
\(c_Z\) flow for the isolated-S graph is therefore not claimed solved.
No local \(W_{\rm cert}<1\) calculation is promoted to a global cut.

## 3. A Hamilton-path high-z replacement carrier

The isolated-S defect can be repaired without destroying the high-z
structure. Let \(e=6k\ge18\), \(F[R]=C_e\), \(F[S]=K_5\). In G, put
exactly ten cross edges, two for each \(s_j\in S\):
\[
s_jr_{2j-2},\quad s_jr_{2j}\qquad(j=1,\ldots,5),
\]
and no other S-R edges. Equivalently, all other S-R pairs are F-edges.

The sequence
\[
r_0,r_2,r_4,\ldots,r_{e-2},r_1,r_3,\ldots,r_{e-1}
\]
is a Hamilton path in \(G[R]\): consecutive indices differ by two,
except the transition \(e-2\) to \(1\), whose cyclic distance is three.
Subdivide its first five edges
\((r_0,r_2),(r_2,r_4),\ldots,(r_8,r_{10})\)
by \(s_1,\ldots,s_5\). This gives an explicit Hamilton path of G.
Thus \(H(G)>0\).

Each \(s\in S\) has exactly two G-neighbors in R, so at most four
three-step slots \(i\) can fail the condition
\(sr_i,sr_{i+3}\in E(F)\). Consequently
\[
z_s\ge e-4
\]
for all five roots. The carrier remains genuinely high-z.

A genuine B source is any directed triangle on three S vertices,
a 2-cycle on the other two S vertices, and the retained R cycle.
Its J degree is zero: the exact J inverse requires an R-internal
chord of cyclic distance two or three, and \(F[R]=C_e\) has neither.
Hence \(\Xi=0\); this B is outside \(B^*\).

## 4. Original-Gamma-qualified D ancestors and a real post-priority local overload

Fix \(v\in S\), a consecutive removed pair \(\{r_{i+1},r_{i+2}\}\),
and one of the three perfect matchings on \(S\setminus\{v\}\).
Let Q be the cycle consisting of v and the remaining \(e-2\) R vertices,
and let the matching consist of the two S-S pairs and the removed R pair.
Use both orientations of Q.

Only chords of Q are incident with v: \(F[R]\) is chordless, and
the only S-R nonedges of F are the two G-neighbors of v. Thus no two
disjoint S-splitting chords exist and \(S(Q)=0\). There is no long even
cycle, so \(C=0\).

For the original qualification, the G-edge count between Q and the
six matching vertices satisfies
\[
r_s\le 2(e-3)+8+2=2e+4,
\]
where \(2(e-3)\) counts the R-to-removed-pair edges in G, at most
eight further cross edges meet the four S matching vertices, and at
most two meet v and the removed R pair. Also the internal matching
edge count satisfies \(u_s\le8\). With \(L=e-1\) and
\(A_s=e/[2(e-1)]\), the original K term is at least
\[
K\ge
\frac{3-(2e+4)/(e-1)}{e/[2(e-1)]}
=2-\frac{14}{e}\ge\frac{10}{9}>1
\quad(e\ge18).
\]
The P term is nonnegative, so every such D ancestor passes the
original \(\Gamma\ge1\) filter. The actual row has no S or C mass.

Each D ancestor has at most \(24\) P outputs, each with old P edge
weight \(1/(7e-1)\), hence
\[
\eta\le\frac{24}{7e-1}<1.
\]
At least the eight outputs obtained by choosing the two S-S pairs
are legal, since \(F[S]=K_5\). The actual I degree is at most its
complete-join value \(8e-6\), because this F is a subgraph of the
complete-join F. Releasing v and using the removed consecutive R pair
still gives its designated D output: this reconstruction uses only
the original R-cycle edges.

For each v, at least \(e-4\) removed-pair slots are valid, since each
of the two G-neighbors of v can spoil at most two slots. There are
therefore at least \(5(e-4)\cdot3\cdot2=30(e-4)\) distinct
original-qualified D ancestors. After round-8 non-I priority, each
has I mass at least \(1-24/(7e-1)\), distributed over at most \(8e-6\)
I outputs. Each has one edge into its designated local D column.
The resulting external D occupation obeys
\[
\mathcal H_D\ge
\frac{30(e-4)}{8e-6}
\left(1-\frac{24}{7e-1}\right)>1
\quad(e\ge18).
\]
The strict inequality is equivalent to
\(154e^2-1540e+2994>0\), which holds for \(e\ge18\).

This is a Hamilton-path graph with a genuine original-\(\Gamma\)-qualified
post-round-8 local D overload and a B source outside \(B^*\). It is not
yet a post-round-9/global residual obstruction: the exact shared
\(c_Z(t)\) and all nonlocal alternatives still have to be computed.

## 5. K5 fractional diversion theorem: the \(H\le1+\delta\) criterion is sufficient

Fix the 44-row/45-column K5 local relation. Assume the fixed relation
has the round-13 deleted-column expansion property: after deleting any
one column and its 12 incident rows, the remaining 32 rows and 44
columns satisfy
\[
|N(X)|\ge |X|+9
\]
for every nonempty row subset X. The 1,440 fixed min-cut checks and
reproducible script are recorded in
`audit/narayanan01/round13/k5_expansion_check.py`; this is finite
verification of the fixed kernel, not a Lean/CI result.

Now assume, as an external hypothesis, that a **real legal nonlocal flow
has already been fixed**: row s diverts \(\delta_s\in[0,1]\),
\(\delta=\sum_s\delta_s\le8\). Also fix actual external column
occupations \(h(t)\in[0,1]\), with \(H=\sum_t h(t)\). The remaining
local row demands are \(1-\delta_s\), and local column capacities are
\(1-h(t)\).

For any row subset X:
- If \(N(X)\) is all 45 columns, its demand is at most the total demand
  \(44-\delta\), while its capacity is \(45-H\). Thus it is feasible
  whenever \(H\le1+\delta\).
- If \(N(X)\) omits a column t, then X is contained in the 32 rows
  nonincident to t. The expansion certificate gives
  \(|N(X)|\ge|X|+9\). Hence its capacity is at least
  \(|N(X)|-H\ge|X|+9-H\ge|X|\), since
  \(H\le1+\delta\le9\). Its demand is at most \(|X|\).

The capacitated Hall theorem (equivalently max-flow/min-cut, with source
to row capacities \(1-\delta_s\), legal row-to-column edges of capacity
44, and column-to-sink capacities \(1-h(t)\)) therefore gives a
compatible fractional local flow whenever \(H\le1+\delta\). Necessity
also follows from the all-rows cut: \(44-\delta\le45-H\).
Thus, **conditional on the specified real nonlocal flow and the
deleted-column expansion property**, local completion is possible iff
\[
\boxed{H\le1+\delta.}
\]

This theorem does not construct the nonlocal flow, prove \(\delta\le8\)
for an actual graph, or establish that different fibers' external
allocations are mutually compatible. Those remain separate global
obligations. The K5 local fractional completion itself is now closed
under the stated hypotheses.

## 6. Evidence status and next obligation

Strict analytic results in this round:
- explicit Hamilton path for the modified high-z carrier;
- \(z_s\ge e-4\), original \(\Gamma_D>1\), and the post-round-8
  external D-occupation lower bound above;
- the conditional K5 fractional-flow iff criterion, using the fixed
  deleted-column expansion certificate.

Finite evidence only:
- the 1,440 fixed-K5 min-cut checks from round 13. They are not graph
  enumeration, Lean, or CI.

Still open:
- exact \(c_Z(t)\) for the complete-join carrier;
- exact \(c_Z(t)\), all shared old S/C ancestors and current weights,
  and a full residual flow/cut for the Hamilton-path carrier;
- a real globally compatible nonlocal diversion with \(\delta\le8\);
- all remaining graph classes needed for the arbitrary-n theorem.

No Lean, Lake, or CI was run. PR #5 remains Draft; main and CRIM
were untouched.
