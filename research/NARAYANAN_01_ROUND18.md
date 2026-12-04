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
   all meet their unique S-root, so S=0. Their old 2-cycle lies in S;
   the separate V-R estimate \(r_s\ge2(e-3)\) is inapplicable.
   With \(m=1\) and the actual retained C4,
   \(A_s=(7e-4)/(6(e-1))\), so
   \(K\le6(e-1)/(7e-4)\), \(P=0\), and \(C\le4/(7e-1)\).
   Therefore
   \[
   \Gamma\le\frac{6(e-1)}{7e-4}+\frac4{7e-1}<1
   \quad(e\ge18),
   \]
   with positive gap
   \((7e^2-15e+14)/((7e-4)(7e-1))\).
   These are formal C inverse identities, not qualified old rows,
   by the original qualification bound in ROUND26 section 2.3.
   The former \(K=0\) argument was false: the independently
   reconstructed e=18 witness in
   [the R52 issue audit](../audit/narayanan01/round52/issue_review/independent_checks.stdout.json)
   has \(r_s=4\), \(K=39/61\), and \(\Gamma=5119/7625<1\).
   The nonqualification conclusion and conservative external count
   remain unchanged. The possible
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

## 4.1 V-column old-I audit: both possible new-even-cycle identities fail original Gamma

Fix one of the 30 local V targets: singleton root \(v\in S\), directed \(C_4\) on \(S\setminus\{v\}\), and directed \(C_e=R\), where \(F[R]=C_e\), \(F[S]=K_5\), and \(e=6k\ge18\). An I inverse must designate one of the two actual even cycles, \(R\) or \(C_4\), as the newly created cycle. These are the only two inverse types.

**Type V-R: the new I cycle is R.** The old source has an odd cycle of length \(L=e-1\), formed by \(v\) and the R-path left after deleting a consecutive pair \(ab\subset R\); its even skeleton contains the retained \(C_4\), and its matching has the single pair \(ab\). Each of a,b has exactly \(e-3\) G-neighbors among the remaining R-path vertices, because \(G[R]\) is the complement of the chordless cycle \(F[R]=C_e\). Hence
\[
r_s=e_G(V(Q),V(M))\ge2(e-3)>e-1=L
\quad(e\ge18).
\]
With \(m=1\) and \(A_s=\Phi(C_4)+e/[2(e-1)]=(7e-4)/[6(e-1)]\), the round-5 formula gives \(K(s)=0\). All F-chords of Q are incident with its unique S-root, so no two disjoint S-splitting chords exist and \(S(s)=0\). There is one retained \(C_4\), fully contractible in \(F[S]=K_5\), giving \(C(s)=4/(7e-1)\); \(P(s)=0\) because \(m=1\). Thus
\[
\Gamma(s)=\frac4{7e-1}<1.
\]
For the actual I row, legality is tested at the two Q-neighbors of the released vertex, because those are the endpoints of the Q-path that must reconnect to a and b. In the remaining R-path, only its two end vertices \(r_2,r_{e-1}\) are F-adjacent to an endpoint of the deleted pair \(ab\), and each is adjacent to only one of a,b (respectively b,a). For an internal R vertex, its two Q-neighbors cannot be assigned to a and b by F-edges: the only R-vertices adjacent to a or b are \(r_{e-1}\) and \(r_2\), and these are the two path ends. Releasing either path end leaves the other Q-neighbor as an internal R vertex, which is adjacent to neither a nor b. Thus only releasing v is legal; its two Q-neighbors are exactly \(r_2,r_{e-1}\), which reconnect to b,a in the unique cross-pairing, with the two orientations counted separately. Hence \(d_I(s)=2\). Each I edge has weight
\[
w_I=\frac1{4(e-1)A_s}=\frac3{2(7e-4)}.
\]
Consequently the actual row mass obeys
\[
q(s)\le 2w_I+C(s)
=\frac3{7e-4}+\frac4{7e-1}<1,
\]
since
\[
1-\left(\frac3{7e-4}+\frac4{7e-1}\right)
=\frac{49e^2-84e+23}{(7e-4)(7e-1)}>0.
\]
So no V-R inverse is an original-\(\Gamma\)-qualified old I row.

**Type V-C4: the new I cycle is the target's C4.** The old source has a triangle on three S-vertices, the retained \(C_e=R\), and one 2-cycle on the other two S-vertices. Here \(L=3,m=1,r_s=0\), and
\[
A_s=\Phi(C_e)+\frac{4}{6}
=\frac{e}{2(e-1)}+\frac23
=\frac{7e-4}{6(e-1)}.
\]
The exact I row mass is at most \(1/A_s=6(e-1)/(7e-4)\); \(S(s)=P(s)=0\). Since \(F[R]=C_e\) has no distance-two chord, \(h(R)=0\), so in this carrier \(C(s)=0\) (the weaker bound \(C(s)\le e/(7e-1)\) would also suffice). Thus
\[
\Gamma(s)\le q(s)\le
\frac{6(e-1)}{7e-4}+\frac e{7e-1}<1,
\]
because
\[
1-\left(\frac{6(e-1)}{7e-4}+\frac e{7e-1}\right)
=\frac{17e-2}{(7e-4)(7e-1)}>0.
\]
So no V-C4 inverse is an original-\(\Gamma\)-qualified old I row.

These two cases exhaust I inverses because the target has exactly two long-even-cycle candidates for the new I cycle. The singleton root and actual even-cycle supports recover which case is being considered; no additional retained-even-skeleton identity is omitted.

**Other current-row families.** Old one-odd S/C/P operations produce T2 targets with two odd cycles, not this root+\(C_4+C_e\) T0 target. The round-8 spectrum separation recorded in ROUND13 §2 excludes the modern A/P/B rows from these local V/D spectra. The MAIN T4/T6/T44 target families have no singleton-root \(C_4+C_e\) signature. The ten G-cross-edges leave F connected, so the independent-odd-component extension has no eligible component. The long cycle R and the remaining five-point support S are both recovered from the target support; a different K5 fiber cannot contribute the same V column.

Therefore every possible old-I inverse of a local V column fails original qualification, and every other already-recorded current source family is spectrum-excluded. The actual external old-I occupation of all 30 V columns is exactly zero.

Combining this with §2–§4: all selected D/I rows are removed as complete unit rows by the four-target \(1/4\) flow; their P targets have external current load \(<1/4\); all 30 V columns have no qualified old-I occupation; and the other current families do not enter the V/D pool. Hence the fixed 44-by-45 K5 fractional Hall relation has \(\delta=0,H=0\) and completes all 24 P and 20 B rows for the specified Hamilton-path carrier, for every \(e=6k\ge18\). This restores the round-18 local completion theorem for this carrier only. It is not a theorem for arbitrary K5 fibers or arbitrary Hamilton-path graphs.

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
- the two possible V-column I-inverse types are both excluded by the full original-\(\Gamma\) calculation in §4.1; together with the round-8 spectrum separation and F-connectedness, the local V/D external occupation is zero and the specified carrier's K5 local P/B pool is covered for \(e=6k\ge18\).

Conditional structural result:
- the multi-fiber four-output / three-P-inverse / external-load-\(1/4\)
  criterion in §5.

Inherited finite evidence:
- the fixed K5 1,440 forced min-cut checks verify only that fixed
  44-by-45 kernel.

Historical obligations subsequently resolved for the fixed R14 carrier: ROUND26 / §4.1 proves the original-\(\Gamma\) exclusion of both V inverse types and establishes the local K5 completion for \(e=6k\ge18\). The two items are no longer open for that carrier.

Not proved:
- a universal four-output and \(1/4\)-external-load theorem for
  arbitrary high-z K5 fibers;
- extension to arbitrary Hamilton-path graphs, non-K5 supports,
  multiple odd cycles, or nonempty residual paths;
- the arbitrary-n Narayanan inequality.

No Lean, Lake, or CI was run.
