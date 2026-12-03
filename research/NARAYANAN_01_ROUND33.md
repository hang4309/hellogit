# Narayanan round 33: conditional ambient-triangle-free surplus lemma (full ROUND25 row obstruction unresolved)

Date: 2026-12-03 (UTC+8). Every write in this round explicitly targets `narayanan-01-20261201`. The arbitrary-n symmetric 0/1 Narayanan inequality remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 write, no issue comment, and no external contact.

## 1. Remote baseline, issue audit, and protected refs

Starting research HEAD was verified as `4b01c20c79965120b3f6e299de3e5dc9a62f2c07`. Read HANDOFF, ROUND32, ROUND31, ROUND30, ROUND29, ROUND28, ROUND27 and ROUND21. Issues #20–#25 were fetched directly, including full bodies and all available comments; all remain open with zero comments. Issue #26 does not exist. No new comment or appended audit material was present. PR #5 remains open, Draft, unmerged. main was read-only checked at `f82d7321cad795548e12c22adcfe503092250e91`. CRIM untouched. All writes explicitly target the research branch. No reset, force-push, ref update, PR edit, issue comment/closure, or external contact.

## 2. [WITHDRAWN by ROUND34] Earlier incorrect claim that C4 complete-join examples are not ROUND25 sources

ROUND25 §2 requires the zero-domino source graph F to have **no triangles**. The explicit complete-F-join constructions in ROUND29, ROUND31 and ROUND32 violate this requirement: if Q is any odd cycle and R contains an F-edge ab, making every Q-R pair an F-edge gives a triangle v-a-b-v for every v in Q. In particular:
- ROUND29's C5 plus C4 complete F-join;
- ROUND31's C189 plus 45 C4 complete F-join;
- ROUND32's \(C_{4b-5}\) plus b C4 complete F-join
are not admissible ROUND25 zero-domino source families. Their displayed formal inverse counts and flow calculations may describe the auxiliary unrestricted graph, but they do not establish Narayanan source coverage under ROUND25's hypotheses.

The proposed ROUND33 local modification has the same defect, and its extra chord a-d in a C4 creates an additional triangle a-c-d-a. It is therefore not a valid strict ROUND27 obstruction. No source-domain conclusion is drawn from that candidate.

The general abstract allocation lemmas (ROUND29's aggregate residual flow, ROUND31's conditional per-E gate, and ROUND32's row-to-group max-flow criterion) remain conditional network statements. ROUND34 restores the cited C4 complete-join constructions as admissible source candidates under the original source-cover definition; their detailed coverage remains to be checked.

## 3. Triangle-free collision-surplus lemma

For this section only, impose the additional hypothesis that the ambient graph F is triangle-free; this is a strict subdomain of ROUND25. Let s be any ROUND21 k-odd I source row with matching M of size m, and let \(W_I(s)\) be its actual total I row mass. Let \(B_s\) be the total weight of its actual I edges whose targets also admit a ROUND25 zero-domino inverse (the genuine collision edges). Let \(K_k(s)\) be the ROUND21 lower bound.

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

If \(xb\) were also an F-edge, then \(x-a-b-x\) would be a triangle in F. If \(ya\) were an F-edge, then \(y-b-a-y\) would be a triangle. Since F is triangle-free,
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

## 4. ROUND27's exact row condition is automatic only in the ambient-triangle-free subdomain

For a zero-domino target with \(m_t=m-1\) remaining dominoes, the ROUND25 zero-domino load is at most
\[
h_0=\frac2{2m-1}.
\]
Since the source odd cycle has length at least five, \(m\ge3\), so \(0<h_0<1\).

ROUND27 scales only genuine collision edges by at most the factor \(h_0\). Thus the total loss from old-I row s is at most \(h_0B_s\). By (33.1), if s is ROUND21-qualified, \(K_k(s)\ge1\), then
\[
W_I(s)-h_0B_s
\ge W_I(s)-B_s
\ge K_k(s)
\ge1.
\]
Therefore
\[
\boxed{h_0B_s\le W_I(s)-1}
\tag{33.7}
\]
for every qualified old-I row in the ROUND25 triangle-free source setting.

For m=1,2 the target spectra are disjoint, as already recorded in ROUND25. Hence no special case is needed there.

**Conclusion:** the ROUND27 exact target-local joint certificate automatically includes the entire ROUND21 qualified I layer \(K_k(s)\ge1\) when paired with a valid ROUND25 zero-domino source on triangle-free F. The row-side “ROUND27 obstruction” sought in ROUND32/33 cannot occur under these hypotheses. The ROUND32 group-cut network remains a valid more general allocation framework, but it is not needed to repair a row deficit in this triangle-free setting.

This is a strict strengthening of ROUND27's documented theorem statement: the former condition \(W_I-\ell_{\rm exact}\ge1\) is now proved automatically from original qualification.

## 5. Why the proposed C4 modification fails

The suggested family has Q and each C4 R joined completely in F. For any \(v\in Q\) and any F-edge ab of R, the three edges va, vb, ab form a triangle. Thus the base family violates ROUND25 before any local change. Adding a chord to R creates another triangle. Consequently its row calculations cannot be used as a genuine counterexample or strict source-domain witness.

More generally, in a triangle-free F, if one I cross-pairing is legal for a borrowed pair ab, the opposite pairing must have both cross edges in G. This is exactly the double-G surplus counted in §3. A proposed strict violation \(h_0B_s>W_I(s)-1\) is therefore impossible for a ROUND21-qualified row.

## 6. Corrections to prior round records

The following explicit examples are restored as **admissible ROUND25 source candidates**; their detailed coverage remains unverified:
- ROUND29 §4: C5/C4 complete-F-join family;
- ROUND31 §5: C189/45-C4 complete-F-join family;
- ROUND32 §3: \(C_{4b-5}\)/b-C4 complete-F-join family.

Their complete-F-join creates ambient triangles, which are permitted by ROUND25. The conditional algebraic/network statements are retained, but their exact source/target identities and coverage must be re-audited before any theorem-example claim relies on them. ROUND30's general one-R argument is not withdrawn. The claim that a C4 target has no I inverse and is automatically aggregate-successful is valid only under the additional ambient-triangle-free hypothesis; it is not available on the original ROUND25 domain.

## 7. Evidence status and first remaining obligation

Strict analytic:
- \(W_I(s)-K_k(s)\ge B_s\) for every ROUND21 I source row in a triangle-free F;
- \(h_0B_s\le W_I(s)-1\) for every ROUND21-qualified row;
- ROUND27's exact row condition is automatic for the full qualified I layer paired with a valid ROUND25 zero-domino source;
- complete-F-join C4 examples are source-cover-admissible; their flow/coverage calculations remain under re-audit.

Withdrawn as admissible graph witnesses:
- the C4 complete-F-join examples in ROUND29, ROUND31 and ROUND32.

Not proved:
- the arbitrary-n Narayanan inequality;
- k=3 shared short-cycle columns;
- the original-domain mixed source coverage beyond the restricted ambient-triangle-free subdomain;
- whether ROUND32's row-to-group flow yields additional coverage in a broader, non-triangle-free source setting.

No finite graph-order enumeration was used. No Lean, Lake, or CI was run.

## ROUND34 correction — original ROUND25 source-domain audit (2026-12-04)

**Supersedes any contrary wording above or below.** ROUND25 §2's “no triangles” is a condition on the selected source cycle cover: the listed cycle family contains no 3-cycle. It is NOT the graph-wide assertion that the ambient graph F is triangle-free. ROUND25 allows arbitrary edges between distinct odd supports; ROUND21 explicitly admits triangle cycles among its odd-cycle channels and unrestricted cross-edges between distinct odd supports. “No 2-cycles” is likewise about the source cycle-cover data. Thus an ambient F-triangle created by a K4 or a complete F-join does not by itself invalidate a ROUND25 source.

The ROUND33 argument that uses “if xb were in F then x-a-b-x is a triangle in F” therefore requires an additional graph-wide triangle-free hypothesis. It proves only the restricted subdomain where F has no triangles; it does not prove (33.1) for the original ROUND25 domain. The claim that ROUND27's exact row condition is automatic for every qualified ROUND21 row on the whole ROUND25 domain is withdrawn. The d=2/3/4 boundary and a possible replacement-flow argument remain open on the original domain. The restricted triangle-free-F statement may be retained only with that extra hypothesis stated at the point of use.

### Explicit counterexample to (33.1) in the original domain

Take Q1=C5 on 0,1,2,3,4 with root 0 and M={(5,6),(7,8),(9,10)}. Put every Q1–V(M) cross-edge in F except 0–8 and 0–9, and add 8–9; in particular 7–9, 7–10, 8–10 are absent. Add four vertex-disjoint induced C5 cycles, each F-complete to V(M), with no cross-edges to the first support beyond those stated. Set E empty and k=5. The selected source cover consists of five odd C5 cycles and three 2-cycles, so it has no triangle cycle and is admissible under ROUND25; ambient F does contain a triangle, e.g. 1–5–6–1.

For channel Q1, r1=2, z1=4, u1=0, and d1=ell1=52. Thus its actual I degree equals the ROUND21 lower-bound degree, so W1−K1=0. The other four odd-cycle channels have rj=0 and no surplus contribution. Yet for root 0 and borrowed pair {5,6}, both cross-pairing patterns are legal. The resulting target support {0,7,8,9,10} induces the chordless C5 0–7–8–9–10–0, which is the selected lexicographically least odd support; it is a valid zero-domino inverse target. The two legal patterns, each with two orientations, give four genuine collision edges, each of weight 1/12, so B_s=1/3>0. Hence W_I(s)−K_k(s)=0<B_s, disproving (33.1) on the original ROUND25 source domain.

This counterexample does NOT itself violate the actual ROUND27 row condition h0 B_s≤W_I(s)−1: here m=3, h0=2/5, so h0B_s=2/15, while W_I(s)−1 is much larger. It only disproves the proposed surplus domination used to deduce that condition universally. The actual condition remains unproved in the original domain, not refuted by this example.

### C4 complete-F-join examples: admissibility restored, coverage not assumed

The complete F-join of an odd cycle Q to a C4 or K4 creates ambient triangles, but that is allowed by the original ROUND25 source-cover definition provided Q is an induced chordless odd cycle and the selected source cover itself has no 3-cycle. Therefore ROUND29/31/32 C4 complete-F-join examples are NOT inadmissible for the reason asserted in ROUND33. Their previous “withdrawn as inadmissible” status is revoked. This restores them as admissible candidate source constructions only; it does not certify their inverse counts, all-target spectra, row qualification, or max-flow calculations. In particular ROUND32's complete-F-join flow calculation must be re-audited before any coverage conclusion is reused.

### Current proposed B-family (not yet verified)

The newly proposed family with B≥4, M=2B−5, U=C_(2M+1), B disjoint K4 blocks F-complete to U, and four induced C5 supports each attached by one bridge to the same fixed U-vertex is admissible as a ROUND25 zero-domino source at the level of source-cover hypotheses: the cover uses U and the four C5s as odd cycles, the K4 blocks contribute long even 4-cycles, the residual path is empty, and no 3-cycle is listed in the cover. Ambient F-triangles are permitted. This is only an admissibility check. The asserted 8B inverse identities, their distinctness and exact target coverage, the old-row count D=8B, the collision-edge subtraction, all protected columns, and the all-groups common-cut inequalities have NOT yet been independently verified. Do not label this a strict counterexample or theorem until those checks are complete.

### First remaining obligation

Independently reconstruct the complete source/target identities for the B-family, beginning with each directed 4-cycle identity inside each K4 and each of its adjacent pairs. Verify exact inverse legality, orientation multiplicities, no duplicate target identities, and the old I row's full degree across the triangle and all four C5 channels. Then enumerate symbolically (not by graph-order brute force) every affected target column, including all protected columns and every actual directed group. Only after this may the proposed row deletion/reallocation be tested against the full union of cuts or an explicit feasible flow. Separately, find the first genuine qualified ROUND21 row in the original ROUND25 domain for which h0B_s>W_I(s)−1, or prove that none exists by a new argument that does not assume ambient F triangle-free.

No Lean/Lake/CI run is claimed for this round. Issues #20–#26 were read; #26 is a new, substantively valid audit issue. Issues #20–#26 have no comments in the fetched comment collections. Do not reply to or close them. PR #5 remains open, Draft, unmerged. No main/CRIM/PR #5 changes, no external contact.
