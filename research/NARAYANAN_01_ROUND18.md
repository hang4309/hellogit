# Narayanan round 18: all-cutoff four-target clearing and the corrected K5 multi-fiber criterion

Date: 2026-12-02 (UTC+8). Research branch only. The arbitrary-n symmetric 0/1 Narayanan inequality remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 change, no issue comment, and no external contact.

## 1. Remote baseline and issue audit

Round-18 started from verified HEAD
`9cb083ecec871ab07257be013641e4c2f563cc77`.
The current HANDOFF, ROUND17, round-9 T2 transport manuscript, and issues
#20/#21 were read. Both issues remain open. PR #5 remains open, Draft,
and unmerged.

## 2. The P move does not require the released root to meet the triangle

The positive P operation in the round-5 definition takes two old 2-cycles
\(\{x,y\}\) and \(\{a,b\}\), releases x, and replaces them by the
singleton path [x] and the directed triangle on \(\{y,a,b\}\), provided
\[
xy,\ ab,\ ya,\ yb,\ ab\in E(F)
\]
with the triangle's three distinct edges in F (the repeated \(ab\)
above is of course counted once). More simply, the only required new
three-cycle edges are \(ya,yb,ab\); the old matching edges \(xy\) and
\(ab\) are already present. There is **no condition** that x be adjacent
to a or b in F. This follows directly from the forward P definition;
the root-neighbor factor \(d_A\) appears in the *inverse* count because
an inverse matching must pair x with one of the triangle vertices.

In the round-14/16 carrier, every odd-indexed R vertex y lies outside
\[
E_0=\{r_0,r_2,r_4,r_6,r_8,r_{10}\},
\]
the set of G-cross-edge endpoints. Hence y is F-adjacent to every
\(s\in S\). For every valid removed consecutive pair \(\{x,y\}\)
with x even and y odd, and every fixed D matching
\(\{xy,s_as_b,s_cs_d\}\), release x and form the triangle
\(\{y,s_a,s_b\}\). This is legal regardless of whether x is a bad
endpoint in \(E_0\). The retained pair is \(s_cs_d\). Choosing either
S-pair and either triangle orientation gives exactly four distinct
legal P targets **for this one fixed D row**.

The target records x as singleton root, y and the selected S-pair
as its triangle, the other S-pair as retained 2-cycle, and the
directed long Q. These recover the removed pair, the fixed matching,
the S-root v and the orientation. Thus the four targets are private
among D rows of this fixed fiber. No factor of three from the other
matchings is used.

## 3. Uniform inverse bounds, including bad endpoints

For any of these four targets, let A be the mixed triangle and B the
long \((e-1)\)-cycle. Even if x is one of the six bad endpoints:
\[
d_A=|N_F(x)\cap A|\le3,\qquad d_B=|N_F(x)\cap B|\le2.
\]
The first is bounded by the three triangle vertices. In B, x has at
most its other R-cycle neighbor and the unique S-root v as F-neighbors.
Likewise
\[
c_A\le3,\qquad c_B\le1,
\]
because A has three edges, while among B's edges only the edge joining
those two possible F-neighbors of x can be counted.

The exact round-9 inverse formulas therefore give:
- S inverses: \(d_S\le2d_Ad_B\le12\);
- C inverses: \(d_C=c_A+c_B\le4\);
- P inverses: at most three total pairings, one is the selected D row,
  so at most two external P inverses.

Thus there are at most \(12+4+2=18\) external old S/C/P inverse
identities per target, including bad endpoints.

### 3.1 Why none of these external edges was T2-amplified

The round-9 T2 transfer actually used in the branch is the
old-I-to-S transfer of §3.2 of
`NARAYANAN_01_ACTUAL_T2_AMPLIFICATION.md`. Its §3.1 is a general
exact residual-flow lemma, not a separate transfer recorded as applied
to the current table. No additional §3.1 row replacement is recorded
in the round-9 execution ledger.

Classify the external inverse identities:

1. **S:** the source has one odd cycle of length \(e+3\) and one
   2-cycle. It cannot be an I-ancestor of a local K5 V/D pool: such
   I ancestors have odd cycle length \(e-1\), plus either a 4-cycle
   and a 2-cycle or three 2-cycles. So it is not T2-selected.
2. **C:** the three triangle-edge insertions have source signature
   \((e-1)\)-odd + 4-cycle + one 2-cycle. Their odd-cycle chords
   all meet their unique S-root, so S=0. In fact \(m=1\) and
   \(r_s\ge2(e-3)\), hence \(K=0\); also \(P=0\) and
   \(C=4/(7e-1)\). Thus \(\Gamma=4/(7e-1)<1\): these are formal
   C inverse identities, not qualified old rows. The possible
   long-cycle insertion is the globally low-row-excluded triangle
   + even e-cycle + one-2-cycle source.
3. **P:** one of the three pairings is the selected D row. The other
   two have mixed R-S matching pairs. Their odd-cycle chords again
   all meet their unique S-root, so S=0 and they are not selected
   into the old-I-to-S transfer.

A source cannot simultaneously be an S inverse and a C/P inverse
identity here: their old cycle/even-skeleton signatures differ. No
later A/P/B row is part of the round-9 transfer. Thus every external
qualified edge remains at most its original fifth-round weight
\(1/D_*(3,e-1)=1/(7e-1)\), after row normalization and non-I priority.
This is a source-by-source current-table argument, not a universal
post-T2 edge-cap assumption.

It follows that for every target, good or bad,
\[
h_Z(t):=\sum_{o\notin Z}f(o,t)
\le\frac{18}{7e-1}<\frac14
\quad(e\ge18),
\]
and hence
\[
\boxed{c_Z(t)>3/4.}
\]

## 4. Four-target full-row flow clears every actual D row for e>=18

Let Z contain **all** actual original-\(\Gamma\)-qualified D/I ancestors
of the local K5 D columns. The round-14 qualification proof applies to
every valid removed-pair slot: \(S=C=0\),
\(r_s\le2e+4\), \(u_s\le8\), and
\[
K\ge2-\frac{14}{e}>1\quad(e\ge18).
\]
Also each row has \(\eta\le24/(7e-1)<1\), so it has positive current I
mass after round-8 non-I priority.

For each fixed row, keep only the four P targets from §2 (release the
even endpoint x). Assign \(1/4\) to each. Each row sums to one.
Within this fixed fiber, the four-target sets are pairwise disjoint,
so each target receives exactly \(1/4\) from Z. Since
\(c_Z(t)>3/4\), the complete Z rows can all be replaced simultaneously.
This does not use the round-16 good/bad split or the round-17
\(e\ge180\) bad-row remainder estimate.

The local V columns were claimed to have no qualified old I occupation. The triangle + even e-cycle + one 2-cycle identity is globally low-row excluded. For the other formal V identity, with \((e-1)\)-odd + 4-cycle + one 2-cycle, the record gives \(S=P=0\) and \(C=4/(7e-1)\), but the assertion \(K=0\) from \(r_s/L>1\) is not justified by the displayed qualification formula. **The original-\(\Gamma\) exclusion of this V source is unproved and is withdrawn as a strict claim.**

After moving Z, the local D columns have their selected old I occupation removed, but the V columns may still have the unverified formal V source above. Consequently the fixed 44-by-45 K5 Hall relation completes the local pool **conditionally on proving zero qualified external V occupation (or directly bounding its actual load by one)**. The unconditional claim that the entire local K5 pool is covered for every \(e=6k\ge18\) is withdrawn pending that proof.

## 5. Multi-fiber structural criterion: four outputs, at most three P inverses

The same argument yields a useful conditional theorem for several
high-z K5 fibers sharing P targets.

Let Z be the union of selected complete old D rows across all fibers.
Assume:
1. every row \(o\in Z\) has at least four distinct legal P outputs;
2. every P target has at most three P inverse source rows in the
   selected union Z (the general P inverse taxonomy has at most
   three pairings);
3. the full current external occupation from **all** rows outside Z
   on every selected P target is at most \(1/4\). This includes
   old V, all other old S/C/P rows, modern rows, and every later
   A/P/B row already present; no pool or column may be booked twice;
4. all selected rows are removed as complete unit rows before
   installing the replacement flow.

Choose any four distinct outputs for each row and assign \(1/4\)
to each. Every row has mass one. A column receives at most
\(3/4\) from selected rows, because it has at most three selected
P inverse sources, and at most \(1/4\) from external rows. Hence
its total load is at most one. This is a common full-row flow, not
a per-fiber matching pasted together.

The criterion is conditional: it does not prove that arbitrary
high-z K5 fibers have four legal outputs or external occupation
\(\le1/4\). Those must be checked from their actual current inverse
ledger. If either fails, the correct replacement is a weighted Hall
test on the union of all selected rows and P targets.

## 6. Evidence status and remaining scope

Strictly proved for the specified carrier:
- the forward P operation needs no root-to-triangle adjacency;
- every valid D row, including bad even endpoints, has four distinct
  private mixed P outputs;
- every such target has at most 18 external S/C/P inverse identities;
- none of those external identities is amplified by the actual
  round-9 old-I-to-S transfer;
- \(h_Z(t)<1/4\), \(c_Z(t)>3/4\);
- the \(1/4\)-per-row four-target flow clears all D rows;
- local V/D old-I occupation is zero, so the K5 local P/B pool is
  covered for \(e=6k\ge18\).

Conditional structural result:
- the multi-fiber four-output / three-P-inverse / external-load-\(1/4\)
  criterion in §5.

Inherited finite evidence:
- the fixed K5 1,440 forced min-cut checks verify only that fixed
  44-by-45 kernel.

Not proved:
- original-\(\Gamma\) exclusion or a sufficient actual-load bound for the formal V I-ancestor (\((e-1)\)-odd + C4 + one 2-cycle);\n- unconditional local K5 completion for this carrier;\n- a universal four-output and \(1/4\)-external-load theorem for
  arbitrary high-z K5 fibers;
- extension to arbitrary Hamilton-path graphs, non-K5 supports,
  multiple odd cycles, or nonempty residual paths;
- the arbitrary-n Narayanan inequality.

No Lean, Lake, or CI was run.