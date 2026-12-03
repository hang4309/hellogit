# Narayanan round 33: restricted matching-triangle surplus lemma; unrestricted closure withdrawn

Date: 2026-12-03 (UTC+8). Every write in this round explicitly targets `narayanan-01-20261201`. The arbitrary-n symmetric 0/1 Narayanan inequality remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 write, no issue comment, and no external contact.

## 1. Remote baseline, issue audit, and protected refs

Starting research HEAD was verified as `4b01c20c79965120b3f6e299de3e5dc9a62f2c07`. Read HANDOFF, ROUND32, ROUND31, ROUND30, ROUND29, ROUND28, ROUND27 and ROUND21. Issues #20–#25 were fetched directly, including full bodies and all available comments; all remain open with zero comments. Issue #26 does not exist. No new comment or appended audit material was present. PR #5 remains open, Draft, unmerged. main was read-only checked at `f82d7321cad795548e12c22adcfe503092250e91`. CRIM untouched. All writes explicitly target the research branch. No reset, force-push, ref update, PR edit, issue comment/closure, or external contact.

## 2. Historical source-domain error corrected by ROUND34

ROUND33 originally read ROUND25's “no triangles” as a ban on ambient F-triangles and withdrew the C4 examples in ROUND29, ROUND31 and ROUND32. That reading and those withdrawals were incorrect. ROUND25 restricts the selected source cycle cover: no selected 3-cycle and no selected 2-cycle. Arbitrary cross-edges can create ambient triangles without violating it.

The examples are therefore restored as admissible source constructions: ROUND29's C5/C4 graph has four specified missing F cross-edges; ROUND31 and ROUND32 use complete F-joins to induced C4 blocks. Their source/target counts and coverage must be assessed from their actual formulas. The proposed chorded-C4 modification is also not invalid merely because an ambient triangle appears. No conclusion about its row deficit or replacement follows from admissibility alone.

ROUND29's aggregate allocation, ROUND31's conditional gate and ROUND32's row-to-group criterion retain their stated network hypotheses. Their validity does not depend on the withdrawn graph-wide reading.

## 3. Surplus lemma under an additional local no-matching-triangle hypothesis

For this section only, impose the additional hypothesis that F has no triangle \(x-a-b-x\) with \(x\in V(Q_i)\) and \(ab\in M\), for every operated odd-cycle channel i. Ambient triangle-freeness is sufficient, but this local hypothesis is already stronger than the original source-cover assumptions. Let s be any ROUND21 k-odd I source row with matching M of size m, and let \(W_I(s)\) be its actual total I row mass. Let \(B_s\) be the total weight of its actual I edges whose targets also admit a ROUND25 zero-domino inverse (the genuine collision edges). Let \(K_k(s)\) be the ROUND21 lower bound.

Then
\[
\boxed{W_I(s)-K_k(s)\ge B_s.}
\tag{33.1}
\]

### 3.1 Count patterns in one operated odd-cycle channel

Fix a channel \(Q_i\) of length \(L_i\), and write \(r_i=e_G(V(Q_i),V(M))\). For each root v of \(Q_i\) and matching pair \(p=\{a,b\}\), there are two possible cross-pairing patterns between the two Q_i-neighbors x,y of v and a,b:
\[
(xa,yb),\qquad(xb,ya).
\]
Each legal pattern produces two distinct orientations of the resulting even cycle. Let \(z_i\) be the number of illegal patterns among the \(2L_im\) possible patterns, and let \(u_i\) be the number of illegal patterns whose two cross edges are both G-edges.

Every G edge \(xa\) between \(Q_i\) and M occurs in exactly two pattern incidences: x is a cycle-neighbor of exactly two distinct roots of \(Q_i\), and for each such root the edge xa belongs to exactly one of the two patterns for the unique matching pair containing a. Therefore the total number of G-edge incidences among all patterns is exactly \(2r_i\). Every illegal pattern has either one or two G edges, so
\[
2r_i=z_i+u_i.
\tag{33.2}
\]
The actual number of I outputs in channel i is
\[
d_i=2(2L_im-z_i)=4L_im-2z_i.
\tag{33.3}
\]
The ROUND21 lower-bound count is
\[
\ell_i=\max(0,4L_im-4r_i)
=\max(0,4L_im-2z_i-2u_i).
\tag{33.4}
\]

### 3.2 Every genuine collision pattern forces a double-G opposite pattern

Suppose a legal pattern is \((xa,yb)\), so \(xa,yb\in E(F)\). The matching pair itself is an F-edge \(ab\).

If \(xb\) were also an F-edge, then \(x-a-b-x\) would be a triangle in F. If \(ya\) were an F-edge, then \(y-b-a-y\) would be a triangle. By the additional local no-matching-triangle hypothesis,
\[
xb,ya\notin E(F).
\]
Thus the opposite pattern \((xb,ya)\) is an illegal pattern with **both** cross edges in G.

In particular, every legal pattern that produces a genuine zero-domino collision has a distinct opposite double-G illegal pattern. Distinct collision patterns have distinct (root, matching-pair, cross-pattern) indices, so if \(c_i\) is the number of genuine collision patterns in channel i,
\[
c_i\le u_i.
\tag{33.5}
\]
Each collision pattern contributes exactly two oriented I edges, each of weight
\[
w_i=\frac1{4L_iA_i},
\qquad A_i=\Phi(E)+\frac{L_i+1}{2L_i}.
\]
Hence the channel collision mass is
\[
B_i=2c_iw_i.
\tag{33.6}
\]

If \(4L_im-4r_i\ge0\), equations (33.3)–(33.4) give
\[
d_i-\ell_i=2u_i\ge2c_i,
\]
and therefore \(W_i-K_i=(d_i-\ell_i)w_i\ge B_i\).

If \(4L_im-4r_i<0\), then \(K_i=0\), and the genuine collision edges are a subset of all actual I outputs, so \(W_i\ge B_i\) directly.

Thus \(W_i-K_i\ge B_i\) in every channel. Summing over all odd-cycle channels proves (33.1).

## 4. Qualified-row consequence is vacuous under this extra hypothesis

The algebraic implication used in the original round is valid with §3's added hypothesis: if \(K_k(s)\ge1\), \(m\ge3\), and \(h_0=2/(2m-1)<1\), then
\[
W_I(s)-h_0B_s\ge W_I(s)-B_s\ge K_k(s)\ge1.
\tag{33.7}
\]
However, this does not extend the qualified I coverage. For each \(x\in Q_i\) and matching pair \(ab\in M\), the local hypothesis permits at most one of \(xa,xb\) in F. Among the \(2L_i m\) cross pairs there are therefore at least \(L_i m\) G-edges. Thus
\[
r_i\ge L_i m,\qquad
K_i=\frac{\max(0,m-r_i/L_i)}{A_i}=0,
\qquad K_k=0.
\]
There are no \(K_k\ge1\) old rows satisfying the added hypothesis. Equation (33.7) is a vacuous qualified-row corollary, not a strengthening of ROUND27 on its original domain. In fact (33.1) is immediate here from \(K_k=0\) and \(B_s\le W_I(s)\); the pattern proof records the local counting identity but supplies no new boundary-row coverage.

## 5. The C4 modification was not rejected on a valid ground

A complete F-join to C4, or an added chord inside a retained even cycle, may create ambient F-triangles. Neither operation violates ROUND25 merely for that reason. The previous rejection of the proposed modification is withdrawn. Its original qualification, actual output degree, true collision mass and all increased columns must instead be checked directly. The original-domain row condition does not follow from the restricted lemma in §3.

## 6. Corrections to prior round records

The following explicit examples are restored as **admissible ROUND25 source constructions**. ROUND35 independently re-audits their all-root inverse calculations and simultaneous directed-group allocations:
- ROUND29 §4: C5/C4 family with four specified missing F cross-edges;
- ROUND31 §5: C189/45-C4 complete-F-join family;
- ROUND32 §3: \(C_{4b-5}\)/b-C4 complete-F-join family.

Their cross-edges create ambient triangles, which ROUND25 permits. Source admissibility alone does not certify coverage; the three examples are restored as coverage witnesses on the separate mathematical re-audits in ROUND35. ROUND30's general one-R argument is not withdrawn. The claim that a C4 target has no I inverse and is automatically aggregate-successful is valid only under the additional ambient-triangle-free hypothesis; it is not available on the original ROUND25 domain.

## 7. Evidence status after the source-domain correction

Strict analytic:
- the general pattern identities \(2r_i=z_i+u_i\), \(d_i=4L_i m-2z_i\), and the ROUND21 lower-bound comparison;
- \(W_I-K_k\ge B_s\) under the additional local no-matching-triangle hypothesis in §3;
- that extra hypothesis forces \(K_k=0\), so its qualified-row corollary adds no source coverage;
- the Issue #26 example below disproves (33.1) for an old ROUND21 row with genuine ROUND25 collision inverses;
- the source-cover admissibility objection to the ROUND29/31/32 C4 constructions was incorrect.

Withdrawn:
- universal satisfaction of the ROUND27 exact row condition on the original domain;
- the withdrawal of the C4 graph families merely because they contain ambient triangles.

Remaining after ROUND34:
- an actual qualified boundary row failing ROUND27, and a simultaneous alternate-target replacement or a genuine obstruction to that replacement;
- a general joint allocation theorem, including k=3 shared short-cycle columns and the arbitrary-n Narayanan inequality.

ROUND35 completes the concrete B-family task: its \(W_I=K_5=1,\ B_s>0\) rows fail the universal ROUND27 test and the deletion-only cut, while two explicit simultaneous replacements succeed. General replacement remains open. The historical ROUND34 checkpoint below records what had not yet been verified then. No finite graph-order enumeration, Lean, Lake, or CI run is claimed by ROUND33.

## ROUND34 correction — original ROUND25 source-domain audit (2026-12-04)

**Supersedes any contrary wording above or below.** ROUND25 §2's “no triangles” is a condition on the selected source cycle cover: the listed cycle family contains no 3-cycle. It is NOT the graph-wide assertion that the ambient graph F is triangle-free. ROUND25 allows arbitrary edges between distinct odd supports; ROUND21 explicitly admits triangle cycles among its odd-cycle channels and unrestricted cross-edges between distinct odd supports. “No 2-cycles” is likewise about the source cycle-cover data. Thus an ambient F-triangle created by a K4 or a complete F-join does not by itself invalidate a ROUND25 source.

The ROUND33 argument that uses “if xb were in F then x-a-b-x is a triangle in F” requires the additional local no-matching-triangle hypothesis of §3. Global triangle-freeness is sufficient but is not a ROUND25 assumption. It does not prove (33.1) on the original domain. The claim that ROUND27's exact row condition is automatic for every qualified ROUND21 row on the whole ROUND25 domain is withdrawn. The original-domain row-surplus and replacement-flow obligations were not closed. The candidate-count bounds d=2: at most two, d=3: at most three, d=4: at most two are already established; they do not imply the required surplus. The restricted statement must name its extra hypothesis and the resulting K_k=0 qualification limitation.

### Explicit counterexample to (33.1) in the original domain

Take Q1=C5 on 0,1,2,3,4 with root 0 and M={(5,6),(7,8),(9,10)}. Put every Q1–V(M) cross-edge in F except 0–8 and 0–9, and add 8–9; in particular 7–9, 7–10, 8–10 are absent. Add four vertex-disjoint induced C5 cycles, each F-complete to V(M), with no cross-edges to the first support beyond those stated. Set E empty and k=5. This is an old ROUND21 I source with five odd C5 cycles and three 2-cycles; it is not a ROUND25 zero-domino source. For each genuine collision target below, the ROUND25 inverse is a different source row: it replaces the singleton and remaining two dominoes by the recovered induced C5, retains the four other C5s and the actual newly created directed C6, and has no 2-cycles. Ambient F does contain a triangle, e.g. 1–5–6–1.

For channel Q1, r1=2, z1=4, u1=0, and d1=ell1=52. Thus its actual I degree equals the ROUND21 lower-bound degree, so W1−K1=0. The other four odd-cycle channels have rj=0 and no surplus contribution; each has degree 60 and weight 1/12, so \(W_I=K_k=(52+4\cdot60)/12=73/3\ge1\). Yet for root 0 and borrowed pair {5,6}, both cross-pairing patterns are legal. The resulting target support {0,7,8,9,10} induces the chordless C5 0–7–8–9–10–0, which is the selected lexicographically least odd support; it is a valid zero-domino inverse target. The two legal patterns, each with two orientations, give four genuine collision edges, each of weight 1/12, so B_s=1/3>0. Hence W_I(s)−K_k(s)=0<B_s, disproving (33.1) on the original ROUND21/ROUND25 collision domain.

This counterexample does NOT itself violate the actual ROUND27 row condition h0 B_s≤W_I(s)−1: here m=3, h0=2/5, so h0B_s=2/15, while W_I(s)−1 is much larger. It only disproves the proposed surplus domination used to deduce that condition universally. The universal row condition was unresolved at the end of ROUND34; ROUND35 subsequently refutes it with a different K4 family and supplies two legal replacements. A reproducible check of the present Issue #26 example is retained in the round-35 audit directory.

### C4 example status at the end of ROUND34 (historical)

The complete F-join of an odd cycle Q to a C4 or K4 creates ambient triangles, but that is allowed by the original ROUND25 source-cover definition provided Q is an induced chordless odd cycle and the selected source cover itself has no 3-cycle. Therefore ROUND29/31/32 C4 complete-F-join examples are NOT inadmissible for the reason asserted in ROUND33. Their previous “withdrawn as inadmissible” status is revoked. This restores them as admissible candidate source constructions only; it does not certify their inverse counts, all-target spectra, row qualification, or max-flow calculations. In particular ROUND32's complete-F-join flow calculation must be re-audited before any coverage conclusion is reused.

### B-family status at the end of ROUND34 (historical; continued in ROUND35)

The newly proposed family with B≥4, M=2B−5, U=C_(2M+1), B disjoint K4 blocks F-complete to U, and four induced C5 supports each attached by one bridge to the same fixed U-vertex is admissible as a ROUND25 zero-domino source at the level of source-cover hypotheses: the cover uses U and the four C5s as odd cycles, the K4 blocks contribute long even 4-cycles, the residual path is empty, and no 3-cycle is listed in the cover. Ambient F-triangles are permitted. This is only an admissibility check. The asserted 8B inverse identities, their distinctness and exact target coverage, the old-row count D=8B, the collision-edge subtraction, all protected columns, and the all-groups common-cut inequalities have NOT yet been independently verified. Do not label this a strict counterexample or theorem until those checks are complete.

### First remaining obligation recorded at the end of ROUND34

Independently reconstruct the complete source/target identities for the B-family, beginning with each directed 4-cycle identity inside each K4 and each of its adjacent pairs. Verify exact inverse legality, orientation multiplicities, no duplicate target identities, and the old I row's full degree across the triangle and all four C5 channels. Then enumerate symbolically (not by graph-order brute force) every affected target column, including all protected columns and every actual directed group. Only after this may the proposed row deletion/reallocation be tested against the full union of cuts or an explicit feasible flow. Separately, find the first genuine qualified ROUND21 row in the original ROUND25 domain for which h0B_s>W_I(s)−1, or prove that none exists by a new argument that does not assume ambient F triangle-free.

No Lean/Lake/CI run is claimed for this round. Issues #20–#26 were read; #26 is a new, substantively valid audit issue. Issues #20–#26 have no comments in the fetched comment collections. Do not reply to or close them. PR #5 remains open, Draft, unmerged. No main/CRIM/PR #5 changes, no external contact.
