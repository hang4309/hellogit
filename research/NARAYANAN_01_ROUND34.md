# Narayanan round 34 — source-domain correction and B-family audit

Date: 2026-12-04 (UTC+8). Research branch only.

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
