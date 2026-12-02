# Round-25 follow-up audit: GitHub Issues #23 and #24

Date: 2026-12-02. Research branch only. No comments or issue closures.

## Issue #23 — ROUND23 I-output minimum length

Confirmed: ROUND21 allows odd source cycles with \(L_i\ge3\), so an I operation creates an even cycle of length \(L_i+1\ge4\), not necessarily at least six. Patched:
- ROUND23 §4: now states \(L_i+1\ge4\) and that the zero-domino target has only 2-cycles, so the spectra remain disjoint;
- HANDOFF §23.1: synchronized to the same minimum-length statement.
The disjointness conclusion is unchanged.

## Issue #24 — four requested corrections

1. **E-safe/C4:** HANDOFF §24.1 and the following inverse explanation now use endpoints of an actual consecutive three-edge arc \(x-u-w-y\), not shortest cyclic distance. Both orientations are checked; C4 is explicitly included (endpoints may also be adjacent along the complementary one-edge arc), and C6's two arcs are distinguished by their internal blocks. ROUND24 uses the same definition.
2. **ROUND19 V claim:** removed the assertion that the special round-14 carrier has \(N_V^{\rm surv}=0\). It is now explicitly unproved; the ROUND18 local completion remains conditional.
3. **HANDOFF §18:** changed the heading to “four-target D-row flow; V-column completion conditional”. The formal V identity is marked unproved, and the local K5 completion is explicitly conditional on a valid original-\(\Gamma\) exclusion or an actual V-load bound.
4. **Literal newline list text:** replaced literal backslash-n sequences with actual newlines in ROUND16 and ROUND18.

Issue #24 also acknowledges the ROUND19 C4 normalization correction and the V-column qualification downgrades made in the preceding Round-25 audit.

## Verification
- ROUND16/ROUND18 no longer contain literal backslash-n bullet sequences.
- HANDOFF has no “cyclic distance three” E-safe definition.
- ROUND19 no longer claims \(N_V^{\rm surv}=0\) for the special carrier.
- HANDOFF §18 no longer states unconditional V-column zero load or unconditional local K5 completion.
- Issues #20–#24 remain open; no comments/closures.
- PR #5 remains Draft/unmerged; main and CRIM untouched.
- No Lean, Lake, or CI was run.