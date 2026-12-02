# Narayanan round 15: exact shared-capacity lower bound and a full clearing flow for the Hamilton carrier

Date: 2026-12-02 (UTC+8). Research branch only. The arbitrary-n conjecture remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 change, no issue comment, and no external contact.

## 1. Remote baseline

Round-15 started from verified branch HEAD
\`4d1c3e5e6cdfd2f9ba945d2a2ee685e88effd5c5\`.
The current HANDOFF, round-14 record, and Narayanan issues #20/#21
were read. Both issues remain open; #21's reported formatting defects
are repaired in the branch. PR #5 remains open, Draft, and unmerged.

## 2. Carrier and old D rows

Use the round-14 graph with \(e=6k\ge18\),
\(F[R]=C_e\), \(F[S]=K_5\), and the ten G-cross-edges
\[
s_jr_{2j-2},\ s_jr_{2j}\quad (j=1,\ldots,5),
\]
with no other S-R edges. It has the explicit Hamilton path already
recorded in round 14, and every \(s\in S\) has \(z_s\ge e-4\).

Let \(Z\) be the set of all original-\(\Gamma\)-qualified D ancestors
of the local K5 D columns: an ancestor is specified by a root
\(v\in S\), a consecutive removed pair in R for which the two
closing edges at v are in F, one of the three matchings on
\(S\setminus\{v\}\), and the orientation of its odd cycle.

For each such D source, its odd cycle Q has length \(e-1\), with
three 2-cycles (two S-S pairs and the removed R pair). Every chord
of Q is incident with its unique S vertex v, so \(S(Q)=0\);
there is no long even cycle, so \(C=0\). The original qualification
counts satisfy
\[
r_s\le2(e-3)+8+2=2e+4,\quad u_s\le8,\quad
A_s=\frac{e}{2(e-1)}.
\]
Consequently
\[
K\ge\frac{3-(2e+4)/(e-1)}{e/[2(e-1)]}
=2-\frac{14}{e}>1.
\]
Thus every member of Z passes the original \(\Gamma\ge1\) filter.
Its non-I mass is only P, with
\[
\eta\le\frac{24}{7e-1}<1.
\]
After round-8 non-I priority its complete current row still has
mass one, with positive I mass \(1-\eta\). There are at least
\(30(e-4)\) such source identities in the fiber, as in round 14.

## 3. Twelve private mixed P targets per D row

Write the removed R pair as \(\{r_{\rm even},r_{\rm odd}\}\).
Only even-indexed R vertices have G-cross-edges to S; hence
\(r_{\rm odd}\) has no G-cross-edge to any S vertex.

For each of the three matchings of \(S\setminus\{v\}\), choose either
of its two S-S pairs and use it together with the removed R pair in
the P operation. Release \(r_{\rm even}\), form the new triangle on
\(\{r_{\rm odd},s_a,s_b\}\), and retain the other S-S pair. This
triangle is always an F-triangle: \(r_{\rm odd}s_a\),
\(r_{\rm odd}s_b\), and \(s_as_b\) are all F-edges. Both triangle
orientations are legal.

There are exactly
\[
3\cdot2\cdot2=12
\]
such distinct targets for each D source. Each target has:
- singleton root \(r_{\rm even}\);
- one triangle containing \(r_{\rm odd}\) and the selected S-S pair;
- the retained S-S pair;
- the original directed \((e-1)\)-cycle Q.

A target of this form has exactly one predecessor in Z. Indeed,
the root and \(r_{\rm odd}\) recover the removed R pair; the
triangle S-pair and retained S-pair recover the matching; the
long directed cycle recovers v and its orientation. Thus the
12-target sets are pairwise disjoint over all D rows in Z.

## 4. A sufficient lower bound on the true shared residual \(c_Z(t)\)

Fix one of the 12 private mixed targets t. Its odd cycles have
lengths 3 and \(e-1\), and it retains one S-S 2-cycle. Put
\[
D_*(3,e-1)=7e-1.
\]
After deleting the complete rows of Z, all remaining old sources
that can enter t are of the three old S/C/P inverse types.

1. **S inverses.** The two-odd inverse-slot formula gives at most
   \(2d_A d_B\le2\cdot3\cdot(e-1)=6(e-1)\) sources.
2. **C inverses.** At most three sources can arise by inserting the
   root into an edge of the triangle, making a 4-cycle and then
   contracting it. The alternative in which the triangle is the old
   odd cycle and the \((e-1)\)-cycle is obtained from an even
   e-cycle is the source family triangle + even e-cycle + one
   2-cycle. Its entire old row is globally \(<1\), by the existing
   all-graph low-row lemma, so it is not in O.
3. **P inverses.** There are three ways to pair the singleton root
   with a triangle vertex and pair the other two triangle vertices.
   Exactly one is the D source in Z; the other two are outside Z.

No modern A/P/B row enters this target spectrum: the target is
root + two odd cycles + one 2-cycle, distinct from their actual
D/C/M/J spectra. The fourth-round MAIN certificate is also unavailable
on this graph: \(\Delta(G)\ge e-3\), while \(k=(n-1)/2=(e+4)/2<\Delta(G)+2\)
for \(e\ge18\). The independent-component extension does not apply
because F is connected. No other fiber can enter because the retained
long cycle and the complementary five-point support identify
\((S,R)\).

Every old S/C/P edge into this target has current weight at most
\(1/D_*(3,e-1)=1/(7e-1)\): the original common edge weight is
\(1/D_*\), and actual row normalization or non-I priority never
increases it. Therefore the full external load satisfies
\[
\sum_{o\notin Z}f(o,t)
\le\frac{6(e-1)+3+2}{7e-1}
=\frac{6e-1}{7e-1}.
\]
In particular the **actual** residual capacity, not a \(\kappa\)
surrogate, satisfies
\[
\boxed{c_Z(t)=1-\sum_{o\notin Z}f(o,t)
\ge\frac{e}{7e-1}>\frac1{12}.}
\]
This is a sufficient analytic lower bound; an exact equality formula
for each individual \(c_Z(t)\) is not needed for the flow.

## 5. Explicit full-row common flow

For every \(o\in Z\), assign weight \(1/12\) to each of its twelve
private mixed P targets, and zero to its other targets:
\[
g(o,t)=
\begin{cases}
1/12,&t\in T(o),\\
0,&t\notin T(o).
\end{cases}
\]
Each row sums to one. Since the \(T(o)\) are pairwise disjoint,
each target receives exactly \(1/12\) from Z and no other selected
D row. Section 4 gives \(1/12<c_Z(t)\). Hence every column remains
within capacity after the entire rows of Z are removed and replaced.
This is a genuine common feasible flow on the actual P relation,
not the round-9 sufficient \(W_{\rm cert}\) estimate.

It follows that all old I occupation of the local D columns can be
removed while preserving every old row in Z as a unit row. The
remaining local D columns have no external old S/C/P occupation:
their only old inverse type is the D/I family Z. The local V columns
also have no external old I occupation:
- treating the 4-cycle as the I-created even cycle gives the globally
  excluded triangle + e-cycle + one-2-cycle source;
- treating the e-cycle as the I-created even cycle gives the
  \(e-1\)-odd + 4-cycle + one-2-cycle source, whose
  \(K=S=P=0\) and \(C=4/(7e-1)<1\).

The other old S/C/P spectra do not enter the local V/D columns.
Modern P/B sources of this same \((S,R)\) fiber are the 44 local
rows themselves and are inserted jointly, not counted as external
occupation. Other fibers cannot share these columns. Thus after
the Z transfer the local external occupation is \(h(t)=0\) on all
45 K5 columns.

The established fixed 44-row/45-column K5 relation then covers all
24 P and 20 B rows by its existing Hall certificate. This closes
the local matching-method obstruction for this Hamilton-path
high-z carrier. It does not prove the arbitrary-graph inequality.

## 6. Evidence status and remaining scope

Strict analytic results:
- every selected D ancestor passes original Gamma;
- every such row has twelve private legal mixed P targets;
- the actual shared residual has the lower bound
  \(c_Z(t)\ge e/(7e-1)>1/12\);
- the explicit \(1/12\)-per-target flow clears the complete Z rows;
- the local K5 P/B pool is then covered with zero external V/D
  occupation.

Inherited finite evidence:
- the fixed K5 44-by-45 incidence certificate, including its
  1,440 forced min-cut checks and reproducible checker, is a finite
  check of that fixed kernel only.

Not proved:
- the exact numerical value of each \(c_Z(t)\); only a sufficient
  lower bound is proved and used;
- a universal theorem for every high-degree K5 pool outside the
  stated cycle/cross-edge structure;
- the complete-join carrier's shared residual (it is method-only,
  with \(H(G)=0\));
- the original arbitrary-n Narayanan inequality.

No Lean, Lake, or CI was run. The new flow has not been formalized.
PR #5 remains Draft; main and CRIM are untouched.
