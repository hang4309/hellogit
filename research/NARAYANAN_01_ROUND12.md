# Narayanan round 12: high-z carrier candidate and near-complete side estimate

Date: 2026-12-02 (UTC+8). Research only. The arbitrary-graph conjecture remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 change, no issue comment, and no external contact.

## 1. Remote baseline

At round-12 start, the branch head was exactly
\`26f19e6674171fdc42bc3301c52000016b836506\`, the requested round-11 SHA.
Its only change was a one-line attribution clarification in
\`NARAYANAN_01_TWO_REPRESENTATIVE_CANCELLATION.md\`; no round-11 mathematical
publication was missing. PR #5 remained open, Draft, and unmerged. Issue #20
remained open with zero comments.

The primary source is MFO, *Oberwolfach Report 1/2022*, Problem 12,
printed pp. 69–70 / PDF pp. 65–66, as pinned in
\`audit/priority/NARAYANAN_01_PRIOR_ART.md\`. A separate open-problem
compilation numbers the same statement 13; this is a numbering difference,
not a different conjecture.

## 2. A real unbounded high-z, J-uncovered carrier

Let \(e=6k\), \(k\ge2\). Let \(R=(r_0,\ldots,r_{e-1})\) induce the chordless
cycle \(C_e\) in \(F=\overline G\). Let \(S\) be five further vertices
inducing \(K_5\) in \(F\). Put
\[
Z=\{r_0,r_3,r_6,\ldots,r_{e-3}\}
\]
and add every \(F\)-edge from \(S\) to \(Z\), with no other \(S\)-\(R\)
edges. Then \(F\) is connected.

For every \(v\in S\), exactly \(e/3\) slots \(i\) satisfy
\(vr_i,vr_{i+3}\in E(F)\). Hence \(z_v=e/3\) and \(z=e/3\). This passes
the round-11 necessary high-z screen
\[
\frac e3>\frac{e(7e-4)}{39e-12}.
\]

A genuine source \(B(S,R)\) is obtained from any directed triangle on
three vertices of \(S\), a matching on the other two, and the retained
directed cycle \(R\). Every cross-edge from \(S\) to \(R\) ends in \(Z\);
distinct vertices of \(Z\) have cyclic distance at least three. The
round-8 J/M inverse condition requires two distinct \(R\)-side endpoints
at cyclic distance one or two. Thus this source has actual J-degree zero,
so \(\Xi=0\). The connected graph has no independent odd component that
could trigger the old independent-component extension.

This is a real unbounded B source outside \(B^*\), but it is not yet
proved uncovered after I/D. It is a candidate carrier, not a counterexample.

## 3. Formal ancestor inventory

For each root \(v\in S\) and each slot \(i\in Z\), the formal D ancestors
are the three perfect matchings on \(S\setminus\{v\}\), with both
orientations of \(Q_{v,i}\): six candidates per \((v,i)\). The formal V
ancestors are the three undirected 4-cycles on \(S\setminus\{v\}\), both
orientations of that 4-cycle, and both orientations of \(Q_{v,i}\):
twelve candidates per \((v,i)\).

Before original-\(\Gamma\) filtering this gives \(10e\) D identities and
\(20e\) V identities. These are formal inverse identities only. Each must
pass original \(\Gamma\ge1\) and have positive current I weight after
every previous transfer. No lower bound proving \(\mathcal H>1\) was
obtained in round 12.

The exact charge remains
\[
\mathcal H(S,R)=\frac1{2e}\sum_{v,i}A_D(v,i)
+\frac3{2(7e-4)}\sum_{v,i}A_V(v,i),
\]
where \(A_D,A_V\) include only original-\(\Gamma\)-qualified ancestors
with positive current I weight, including all matching and orientation
identities. The complete-current-table definition of \(h(t)\) must be
used. If \(\mathcal H\le1\), the round-10 leave-one-column construction
covers the full local fiber. If \(\mathcal H>1\), full \(c_Z\), shared
ancestor accounting, and a residual cut/flow are still required.

## 4. Near-complete side branch: proved small-support refinement only

Write \(d=\Delta(F)\), \(m=|E(F)|\), \(L=n/2-2d\), \(q=d/L\), and \(T\)
for the single-transposition positive baseline. The insertion-history
argument gives the small-support estimate
\[
\frac{\mathcal N_s}{T}
\le \frac{2q}{1-q^2}
\exp\!\left(\frac{m}{L(L-d)}\right).
\]
The factor \(2q/(1-q^2)\) keeps the anchored odd-cycle lengths odd.

For \(n\ge12d+16\), one has \(L\ge4d+8\), \(q<1/4\), and
\[
\frac{m}{L(L-d)}
\le \frac{6d^2+8d}{12d^2+56d+64}<\frac12.
\]
Thus the small-support contribution is strictly below \(8/9\) of \(T\).
This is a proved improvement for that part only.

It does not prove \(n\ge12d+16\). The positive baseline still needs a
stronger permutation-avoidance lemma; the round-10 Lu–Székely application
only supplies \(H(K)\ge e^{-4d}N!\) for \(N\ge24d+2\). The tempting
\(5Nd\) conflict estimate is invalid: events at overlapping positions
that share the same assignment can be compatible. No improved coupling
or negative-dependency bound was proved in round 12.

Status: small-support refinement proved; no improved all-graph positive
baseline; no \(n\ge12d+16\) theorem.

## 5. Exact remaining obligations

1. Finish the original-\(\Gamma\)/current-multiplier ledger for the
   \(e=6k\), \(S=K_5\), \(R=C_e\), \(S\)-to-\(Z\) carrier. Do not count
   formal ancestors as occupied rows.
2. If its exact \(\mathcal H\) exceeds one, use full \(c_Z\) and shared
   ancestor accounting to release at least \(\mathcal H-1\), or move
   genuine modern mass to legal nonlocal columns, then certify the
   complete residual cut/flow.
3. If its exact \(\mathcal H\) does not exceed one, record the structural
   exclusion and move to a different high-z carrier.
4. Keep the fixed K5 44-row/45-column local criterion; do not expand
   graph-order tables.
5. Keep PR #5 Draft. Do not modify main, CRIM, issues, email, or Lean/CI.
