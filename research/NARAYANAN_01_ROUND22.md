# Narayanan round 22: triangle-splitting Hall layer and a disjoint union with the k-odd I layer

Date: 2026-12-02 (UTC+8). Research branch only. The arbitrary-n symmetric 0/1 Narayanan inequality remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 change, no issue comment, and no external contact.

## 1. Remote baseline

Round-22 started from verified HEAD
`03f4b1d1ee936ddb92b7e4e2711fd0413c9d8e63`.
HANDOFF, ROUND21, the one-odd S/C/P and I-layer manuscripts, the round-9 actual transfer record, and issues #20/#21 were checked. Both issues remain open; no new related issue was returned. PR #5 remains open, Draft, and unmerged.

## 2. A second positive operation: split one triangle

Fix one graph F and restrict to a family of full-cover negative sources with:
- an odd number k>=5 of vertex-disjoint directed odd cycles \(Q_1,\ldots,Q_k\);
- no long even cycles (E empty);
- a matching M of m>=0 2-cycles;
- at least one triangle among the odd cycles.

Let \(\tau\) be the number of triangle components among the actual odd cycles. The odd cycles are unlabelled; \(\tau\) is an intrinsic statistic of the source.

For any triangle \(T\) and any one of its three vertices v, replace T by:
- singleton residual path [v];
- the 2-cycle on the other two triangle vertices.

All other odd cycles and all old 2-cycles are retained. This is a legal positive target: the retained 2-cycle is an existing F edge of T, and no new edge is required. Each fixed source has exactly \(3\tau\) distinct outputs. Different triangles give different retained odd-cycle supports; different roots give different singleton paths. The two orientations of the source triangle are distinct negative sources but map to the same split target.

## 3. Exact inverse count and common column load

Fix a target produced by this operation. It has:
- one singleton root v;
- k-1 actual unlabelled odd cycles;
- exactly m+1 2-cycles;
- no long even cycle.

To recover a source, choose which of the m+1 target 2-cycles was created by splitting the triangle, and choose one of the two orientations of the reconstructed triangle on v and that pair. Thus there are at most
\[
2(m+1)
\]
inverse source identities. The number of triangles in the recovered source is determined intrinsically as
\[
\tau=1+\#\{\text{triangles among the target's retained odd cycles}\}.
\]
There is no extra factor k: no retained odd cycle is selected or labelled in the inverse. All other retained odd cycles are exactly the source's unchanged components.

Give each forward edge weight \(1/(3\tau)\). Each source row has total weight exactly one, and each target column has load at most
\[
\frac{2(m+1)}{3\tau}.
\]
Therefore, whenever
\[
\boxed{3\tau\ge2(m+1),}
\]
every target column has load at most one. For any mixed source subset X,
\[
|X|\le\sum_{s\in X,t}w(s,t)\le|N(X)|,
\]
so Hall gives a common injection of the entire selected source family.

This is a strict unbounded Hall theorem for the **triangle-splitting relation by itself**, for any fixed F: all odd cycle lengths and vertex counts are unrestricted, subject to the stated source conditions and the displayed inequality. Combining this layer with the already admitted component-extension rows additionally requires F connected, or a direct proof that the component-extension rule has no target in this layer. It includes m=0, which the I operation of round 21 could not handle.

## 4. Disjoint union with the round-21 I layer

The triangle-splitting targets have no long even cycle: they contain only k-1 odd cycles, one singleton and m+1 2-cycles.

Every round-21 I target has at least one long even cycle, of length \(L_i+1\ge4\), and m-1 remaining 2-cycles. Hence the two target spectra are disjoint. Their source families may therefore be combined in the same F without reserving any column twice.

For a fixed F with no independent odd component eligible for the old component-extension rule (in particular, F connected), the following union is covered jointly:

**Triangle-split domain:** E empty, k odd >=5, \(\tau\ge1\), \(3\tau\ge2(m+1)\), arbitrary edges between different odd supports.

**Round-21 I domain:** E empty, k odd >=5, m>=1, all odd-cycle/matching cross pairs are F-edges. No restriction is imposed on edges between different odd supports.

For the second domain, the round-21 row bound gives
\[
K_k(s)\ge\frac32km>1,
\]
and its common I target load is at most one. Since its targets have a long even cycle, they are disjoint from all triangle-split targets. The union of the two relations is therefore one genuine block-diagonal weighted Hall certificate, not two independently booked copies of a shared column.

If a source satisfies both domain conditions, assign it to the triangle-split relation by a fixed deterministic priority; do not include its row twice. This preserves the row and column bounds.

The connectivity hypothesis excludes the old independent-odd-component extension from both target layers. More generally, the same union is valid whenever a direct spectrum check proves that the component-extension rule has no target in either layer; connectivity is a simple sufficient condition, not a necessary one.

## 5. What this does and does not cover

Strictly proved:
- a triangle-splitting operation with exactly \(3\tau\) outputs per fixed source;
- at most \(2(m+1)\) inverse identities per target;
- the intrinsic recovery of \(\tau\), with no artificial odd-cycle labels or factor k;
- the Hall condition \(3\tau\ge2(m+1)\);
- disjoint target spectra between triangle splitting and the round-21 I operation;
- a joint unbounded source domain for a fixed connected F, including zero 2-cycles and short triangles.

Not proved:
- the k=3 cross-edge short-cycle source domain;
- sources with E nonempty under triangle splitting (the inverse target may then contain old even cycles and needs a new spectrum/column audit);
- k>=5, E empty, m>0, \(\tau\ge1\), but \(3\tau<2(m+1)\), unless the round-21 I condition separately applies;
- sources with no triangle and m=0;
- nonempty residual paths;
- the arbitrary-n Narayanan inequality.

The k=3 candidate from the user prompt is not promoted: the proposed P lower bound alone does not yet certify the full original-q, round-9 current edge weights, modern rows and component-extension exclusions in one common target ledger. The first missing item remains the exact mixed target inverse/current-table audit for k=3.

No finite graph-order enumeration was used. No Lean, Lake, or CI was run.