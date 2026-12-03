# Narayanan round 16: retract round-15 flow, derive the 8-target good-cutoff repair, and isolate the remaining weight issue

Date: 2026-12-02 (UTC+8). Research branch only. The arbitrary-n symmetric 0/1 Narayanan inequality remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 change, no issue comment, and no external contact.

## 1. Remote baseline and correction

Round-16 started from verified branch HEAD
`83cedc166f5797bf99e2650321a5e06613cc0a46`.
Issues #20 and #21 remain open; PR #5 remains open, Draft, and unmerged.

The round-15 claim of 12 private P targets **per fixed D row** was wrong. A fixed D row has one fixed matching; the other two matchings are different source rows. The original ROUND15 and HANDOFF have been prominently corrected. The claimed \(1/12\) full-row flow and complete clearing conclusion are withdrawn. The round-14 Hamilton-path carrier and its post-round-8 local overload remain valid.

## 2. The 8-target construction for good cutoffs

Keep the round-14 graph:
\[
e=6k\ge18,\quad F[R]=C_e,\quad F[S]=K_5,
\]
with G-cross-edge endpoint set
\[
E_0=\{r_0,r_2,r_4,r_6,r_8,r_{10}\}.
\]
Every \(s\in S\) has exactly two G-neighbors in R, and they are the same six even-indexed endpoints collectively.

A D ancestor is specified by \(v\in S\), a valid removed consecutive pair \(\{r_j,r_{j+1}\}\), one of the three matchings on \(S\setminus\{v\}\), and one of the two orientations of its odd cycle. Validity requires the two closing edges from v to the ends of the remaining R path to be F-edges. For each v at least \(e-4\) of the e consecutive-pair slots are valid.

Call a valid cutoff good if its even endpoint is outside \(E_0\). The six exceptional even endpoints each belong to exactly two consecutive pairs, so at most 12 cutoffs per root are bad. Hence each root has at least
\[
(e-4)-12=e-16
\]
good valid cutoffs.

For a good cutoff, **both** endpoints of the removed pair are F-adjacent to every vertex of S: the odd endpoint is never in \(E_0\), and the even endpoint is good. Fix one D row, hence fix its matching. Choose either of its two S-S pairs, release either endpoint of the removed R pair, and use the other endpoint plus the chosen S-S pair as the new triangle. Both orientations are legal. Thus this one fixed row has exactly
\[
2\text{ S-pair choices}\times2\text{ released endpoints}
\times2\text{ orientations}=8
\]
candidate private mixed P targets.

The other S-S pair is retained. The target records the released endpoint as its singleton root, the other R endpoint in its triangle, the chosen S-S pair, the retained S-S pair, and the directed long odd cycle. These data recover the removed pair, the fixed matching, the root \(v\), and the old cycle orientation. Thus the eight targets are distinct, and target sets from different good D rows are disjoint. The factor 3 for the three possible matchings is not used inside a row.

This proves the **combinatorial private-target count** for good rows. It does not yet prove those columns have residual capacity at least \(1/8\) after every round-9 transfer.

## 3. Bad rows: a rigorous D-column load bound, subject to the stated current-table stage

There are at most
\[
5\cdot12\cdot3\cdot2=360
\]
bad D rows in the whole fiber.

For any such D source, \(L=e-1\), \(m=3\), and the round-14 qualification bound \(r_s\le2e+4\) gives the standard I-degree lower bound
\[
d_I\ge4Lm-4r_s
\ge12(e-1)-4(2e+4)=4e-28.
\]
For \(e\ge18\), \(4e-28\ge2e\). At the round-8 non-I-priority table, the I mass is \(1-\eta\le1\), so every I edge has weight at most
\[
\frac{1-\eta}{d_I}\le\frac1{2e}.
\]
If subsequent row operations only remove/replace these I edges and do not renormalize them upward, the total residual D-column load from all bad rows is therefore at most
\[
360\cdot\frac1{2e}=\frac{180}{e}.
\]
In particular it is at most one for \(e\ge180\).

This is a rigorous bound at the specified round-8 priority stage. Its use for the full later current table is conditional on checking that no later operation increases the surviving I edge weights of these bad rows. The actual current row ledger must decide this; the old round-8 formula alone cannot silently be carried across later normalization.

## 4. The proposed \(1/8\) flow and its exact missing premise

If every good row's eight private P targets satisfies
\[
c_{Z_{\rm good}}(t)
=1-\sum_{o\notin Z_{\rm good}}f(o,t)\ge\frac18,
\]
then assigning \(1/8\) to each of its eight private targets clears every good row. Pairwise disjointness means no target receives two selected good rows.

After that transfer, if the bad-row I weights remain bounded as in §3 and \(e\ge180\), the total external occupation of the 15 D columns is at most \(180/e\le1\). The V columns were asserted to have no qualified old I ancestors by a supposed round-14 spectrum/low-row exclusion. **That citation is unsupported: ROUND14 contains no such V-column proof. Treat zero external V occupation and the resulting local K5 completion as unproved here.** The fixed K5 fractional-flow theorem would apply only after this missing V-column premise is established.

However, the premise \(c_{Z_{\rm good}}(t)\ge1/8\) has **not** been established for the full post-round-9 table. The round-15 estimate used \(1/(7e-1)\) as a universal upper bound on every external S/C/P edge. That is not justified after round-9 T2 amplification: the amplification manuscript explicitly allows selected old non-I edges to exceed their original \(1/D_*\) weights, and requires all such rows to be included in the same current-table \(c_Z\). Thus the old count \(6(e-1)+3+2\) times \(1/(7e-1)\) is not a valid bound unless the exact current weights of all inverse sources are checked.

For a good target with root \(x\in R\), triangle A containing the other R endpoint and two S vertices, long odd cycle B containing the original root v, and retained S-S pair, the T2 inverse inventory must be checked by exact formulas:
\[
d_A=|N_F(x)\cap A|,\quad d_B=|N_F(x)\cap B|,
\]
\[
d_S\le2d_Ad_B,\quad
d_C=c_A+c_B,\quad
d_P=\mathbf1_{|A|=3}d_A+\mathbf1_{|B|=3}d_B.
\]
For the good endpoint, \(d_A=3\), \(d_B=2\), and \(c_A=3\); the \(c_B\) identity belongs to the globally low-row-excluded triangle + even e-cycle + one-2-cycle family. The remaining exact S and P identities must still be filtered first by original \(\Gamma\), then by the full current weight after all prior transfers. The two P identities outside \(Z_{\rm good}\) and all surviving S identities are the first live competitors. No \(1/D_*\) bound is assumed for a row that has undergone T2 amplification.

Therefore the \(1/8\) flow is a **conditional repair**, not a completed proof.

## 5. Structural criterion extracted from the attempt

For a K5 fiber with external old I rows divided into good and bad sets, the following is a valid sufficient criterion:

1. Every good row has eight pairwise private legal P targets.
2. Every such target has full current residual capacity at least \(1/8\), after all non-selected current rows are charged.
3. The total current I load of bad rows on the 15 D columns is at most one.
4. The 30 V columns have zero external current load.
5. All selected rows are replaced as complete unit rows; all other current rows remain unchanged.
6. The fixed 44-by-45 K5 relation is used only after the external allocation is genuinely fixed and compatible.

Then the good rows can be moved by the explicit \(1/8\) flow, and the K5 conditional completion theorem covers the local P/B pool. This criterion is structural and independent of graph-order enumeration. What remains is to prove its hypotheses from the actual post-round-9 table, or replace the private-target condition by a shared capacitated Hall condition on the good-row/target graph.

## 6. Evidence status and next obligation

Strictly proved:
- round-15's 12-per-fixed-row count and \(1/12\) full-row flow are invalid and withdrawn;
- a good fixed D row has eight distinct private mixed P targets;
- at most 12 bad cutoffs per root, hence at most 360 bad D rows;
- \(d_I\ge4e-28\ge2e\) for these D rows at the round-8 priority stage;
- the conditional bad-row bound \(180/e\), and the conditional K5 completion criterion.

Not proved:
- the full current post-round-9 external inverse weights for every one of the eight target orbits;
- \(c_{Z_{\rm good}}(t)\ge1/8\);
- the V-column zero-occupation assertion (the cited ROUND14 proof does not exist);
- that later operations preserve the stated \(1/(2e)\) cap on bad-row I edges;
- the resulting \(e\ge180\) clearing theorem, which also depends on the unproved V-column premise;
- a universal structural theorem for arbitrary high-degree K5 pools;
- the original arbitrary-n inequality.

No Lean, Lake, or CI was run.

## Round-17 resolution of the conditional T2-capacity premise

The previous section left \(c_{Z_{\rm good}}(t)\ge1/8\) open because it had not classified which inverse sources are actually selected by the round-9 T2 rule. Round 17 performs that selection audit for the present Hamilton carrier.

For a good mixed target \(t\), \(d_A=3\) and \(d_B=2\), so there are at most 12 S inverses. Their source cycle signature is one odd \((e+3)\)-cycle plus one 2-cycle, which is neither the V-I inverse signature \((e-1)\)-odd + 4-cycle + 2-cycle nor the D-I inverse signature \((e-1)\)-odd + three 2-cycles. They are not selected into the local V/D T2 transfer.

The C inverses split into three triangle-edge insertions, giving V-type sources whose odd-cycle chords all meet their unique S-root, hence S=0 and no T2 selection; and one long-cycle-edge insertion, giving triangle + even e-cycle + one 2-cycle, globally excluded by the old-row \(<1\) lemma. Of the three P inverse pairings, one is the selected good D row; the other two have S=0 for the same one-root chord reason and are not T2-selected.

Therefore all at most 17 external qualified inverse rows are unamplified in this T2 stage, and each current edge is at most \(1/(7e-1)\). The actual residual is now proved:
\[
c_{Z_{\rm good}}(t)\ge1-\frac{12+3+2}{7e-1}
=\frac{7e-18}{7e-1}>\frac18.
\]
This closes the missing premise in §4 and validates the \(1/8\) flow for good rows.

All D rows in this carrier have S=0, so the round-9 S/T2 transfer does not alter their round-8 I-edge weights. The bound \(d_I\ge2e\) and at most 360 bad rows therefore give \(H_{\rm bad}\le180/e\) in the current table. For \(e\ge180\), the K5 conditional completion theorem with \(\delta=0\) completes the full local P/B pool.

This proves local completion for the specified Hamilton-path carrier when \(e=6k\ge180\). It does not prove a universal high-degree K5-pool theorem or the arbitrary-n Narayanan inequality. No Lean/Lake/CI was run.


### Round-26 retrospective resolution of the V-column premise

The §5 criterion's item 4 is now verified for the **fixed round-14 Hamilton-path carrier**: ROUND18 §4.1 classifies both possible I-inverse choices for a V target (new cycle R or new cycle C4) and proves each source fails original \(\Gamma\ge1\). The round-26 audit also checks the non-I and modern spectra. Thus the V-zero-load premise is no longer an open condition for this fixed carrier. **ROUND37 status clarification:** the separate good-row residual and post-round-9 weight obligations described as open at the ROUND16 checkpoint were resolved for this carrier in ROUND17 (as recorded in the retrospective continuation immediately above); ROUND18's four-target proof supersedes that route. The ROUND26 V argument alone is not their proof, and no conclusion for arbitrary fibers is implied.


## Round-26 retrospective: full original-Gamma proof for the fixed R14 V columns

This supplies the full V-column calculation requested by the earlier documentation audit. It is specific to the R14 Hamilton-path carrier \(F[R]=C_e,F[S]=K_5,e=6k\ge18\); it is not a statement about arbitrary K5 fibers.

A V target is a singleton root \(v\in S\), a directed \(C_4\) on \(S\setminus\{v\}\), and a directed \(C_e=R\). An I inverse must designate R or C4 as the newly created even cycle.

1. **New cycle R.** The old source is \(Q_{e-1}+C_4+\{ab\}\), where ab is a consecutive R-pair and Q is v plus the remaining R-path. Each of a,b has \(e-3\) G-neighbors in that path, so \(r_s\ge2(e-3)>e-1=L\). With \(m=1\),
   \[
   A_s=\Phi(C_4)+\frac{e}{2(e-1)}
   =\frac23+\frac{e}{2(e-1)}
   =\frac{7e-4}{6(e-1)},
   \quad K=0.
   \]
   Every F-chord of Q meets v, so no two disjoint S-chords exist and \(S=0\). The retained C4 is fully contractible in K5, so \(C=4/(7e-1)\); \(P=0\). Thus \(\Gamma=4/(7e-1)<1\). For this fixed source only v can be released with the pair ab; the two R-wing reconnections give \(d_I=2\). Each I edge weighs \(1/[4(e-1)A_s]=3/[2(7e-4)]\), hence \(q\le3/(7e-4)+4/(7e-1)<1\).

2. **New cycle C4.** The old source is a triangle on three S vertices, retained \(C_e=R\), and one 2-cycle on the other two S vertices. Here \(L=3,m=1,r_s=0\), and
   \[
   A_s=\Phi(C_e)+\frac{4}{6}
   =\frac{e}{2(e-1)}+\frac23
   =\frac{7e-4}{6(e-1)}.
   \]
   Its I mass is at most \(1/A_s=6(e-1)/(7e-4)\); \(S=P=0\). Since \(F[R]=C_e\) has no distance-two chord, \(C=0\) (in particular \(C\le e/(7e-1)\)). Hence
   \[
   \Gamma\le q\le\frac{6(e-1)}{7e-4}+\frac e{7e-1}<1,
   \]
   with gap \((17e-2)/[(7e-4)(7e-1)]>0\). This remaining retrospective copy is corrected in ROUND37 to agree with the ROUND27 algebraic correction.

These exhaust the V-column I inverses because the target has exactly the two even-cycle candidates R and C4. Old one-odd S/C/P outputs have two odd cycles and cannot enter this T0 target; ROUND13 §2 excludes modern A/P/B; MAIN is unavailable since \(\Delta(G)\ge e-3\) while \(k=(e+4)/2<\Delta(G)+2\); F is connected, excluding independent-component extension; and R/S support identifies the fiber. Thus the 30 V columns have zero qualified external old-I load.

Together with the four-target D-row flow and \(h_Z(t)\le18/(7e-1)<1/4\), this restores the fixed-carrier local K5 completion for every \(e=6k\ge18\). The ROUND16 checkpoint's separate post-round-9 residual premise was subsequently resolved for this fixed carrier by ROUND17; ROUND18's four-target route is the superseding proof. The historical open-status sentence is not a current unresolved obligation.
