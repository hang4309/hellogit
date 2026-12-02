# Round-26 follow-up to Issues #22 and #24: fixed-carrier V-column proof

Date: 2026-12-02. Branch: narayanan-01-20261201. No issue comments or closures.

## #22 item D and #24 V-column follow-up

The previously missing fixed-R14-carrier V-column proof is now written in full in:
- research/NARAYANAN_01_ROUND16.md, “Round-26 retrospective”;
- research/NARAYANAN_01_ROUND18.md §4.1;
- research/NARAYANAN_01_ROUND26.md §2.

It exhausts both I inverse types for a V target:
1. new even cycle R: \(r_s\ge2(e-3)>e-1\), so \(K=0\); \(S=P=0\), \(C=4/(7e-1)\), hence \(\Gamma<1\). The actual I degree is two, so \(q\le3/(7e-4)+4/(7e-1)<1\).
2. new even cycle C4: \(K\le6(e-1)/(7e-4)\), \(S=P=0\), \(C\le e/(7e-1)\), hence \(\Gamma\le q<1\).

The three formal C inverse identities into mixed P targets are a different case: their old domino lies in S. ROUND17 §2.2 now uses \(K\le6(e-1)/(7e-4)\), \(C\le4/(7e-1)\), \(S=P=0\), giving \(\Gamma\le q<1\); it does not reuse the R-pair \(r_s\) estimate.

The round-8 modern A/P/B spectrum separation, the old S/C/P T2 spectrum, MAIN ineligibility for this carrier, F-connectedness, and unique R/S support are checked. Therefore the 30 local V columns have zero qualified external old-I load. Together with the unchanged ROUND18 four-target D flow and \(h_Z(t)<1/4\), the fixed 44-by-45 K5 pool is fully covered for the R14 carrier for every \(e=6k\ge18\).

This closes the fixed-carrier mathematical/documentation gap reported by #22/#24. It does **not** prove a V-column theorem for arbitrary K5 fibers.

## Current issue and verification state

Issues #20, #21, #22, #23, and #24 were queried directly after the Round-26 edits. All five are **open**, each with zero comments. No issue was commented on or closed.

- #20 remains an infrastructure gap: Narayanan01.lean was not added to a Lake target, and no branch-specific CI was run.
- #21: mutable research copies are repaired; frozen audit snapshots retain original control characters and are documented.
- #22: the round-15 withdrawal is local in HANDOFF; escaped-backtick/control-character repairs are recorded; the fixed R14 V proof is now supplied.
- #23: the I-created even cycle minimum is corrected to \(L_i+1\ge4\).
- #24: E-safe means endpoints of an actual three-edge arc, including C4/C6; ROUND19 normalization and V-survivor status are corrected; ROUND16/18 literal backslash-n list strings are fixed.

No Lean, Lake, or CI was run. PR #5 remains open, Draft, unmerged. main and CRIM untouched.