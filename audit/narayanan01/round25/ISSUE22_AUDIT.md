# Round-25 audit sidecar for GitHub Issue #22 (and linked #21 findings)

Date: 2026-12-02. Branch: \`narayanan-01-20261201\`. This is a read/repair audit only. Issue #22 remains open and was not commented on or closed.

## Item-by-item disposition

### A. Escaped backticks and control characters
- Fixed all literal backslash-backtick sequences in ROUND12–ROUND24 and HANDOFF.
- Verified those files have zero literal \`\\\`\` occurrences and zero U+0008/U+000C/U+000D control characters.
- Fixed the mutable research copy \`research/NARAYANAN_01_ETA_ZERO_D_COVERAGE.md\` at the reported old line 323.
- The four frozen author snapshots retain one original control character each, deliberately unchanged:
  - \`audit/narayanan01/round10/bridge/j/frozen-v1/ETA_ZERO_J_BOUND.author.md\` (old line 201, U+000C);
  - \`audit/narayanan01/round10/bridge/ETA_ZERO_D_COVERAGE.author.md\` (old line 323, U+000D);
  - \`audit/narayanan01/round10/bridge/frozen-v1/ETA_ZERO_D_COVERAGE.author.md\` (old line 317, U+000D);
  - \`audit/narayanan01/round10/bridge/frozen-v1/j/frozen-v1/ETA_ZERO_J_BOUND.author.md\` (old line 201, U+000C).
  These are frozen evidence, not the current research source. This sidecar is the adjacent annotation requested by Issue #21.

### B. False “#21 fixed” statement
Removed the blanket statement. HANDOFF now says only the mutable research copy is repaired and explicitly records the unchanged frozen snapshots. #21 remains open.

### C. Round-15 stale claims
HANDOFF §15.1 and §15.2 now each begin with a bold WITHDRAWN notice. §15.2 no longer labels the invalid count/flow “Strict analytic”. The corrected ROUND15 file itself records the invalid factor-three count and withdraws the 12-per-row / 1/12 flow. Historical text remains visible only as withdrawn history.

### D. ROUND16 V-column proof gap
ROUND16's supposed citation to ROUND14 was unsupported; ROUND14 contains no V-column proof. ROUND16 now labels zero V load unproved. ROUND17/18's later attempted calculation still does not justify \(K=0\) from \(r_s/L>1\); their dependent \(e\ge180\) and \(e\ge18\) local K5 completion claims are conditional. The formal V identity is not silently counted as non-qualified without a complete original-\(\Gamma\) derivation.

### E. ROUND19 and ROUND24 mathematics
- ROUND19 includes the old C4 in \(\Phi\): \(\Phi=2/3+e/[2(e-1)]=(7e-4)/[6(e-1)]\), \(w_I=3/[2(7e-4)]\). The corresponding \(H_V\) count bound is corrected. Its \(7d_B+5\) inverse count is an old S/C/P-only estimate; modern and cross-fiber rows must be included in a direct full-current-load hypothesis.
- ROUND24's “distance three” now means endpoints of an actual three-edge arc in the cyclic order. It explicitly handles C4 and C6, so it cannot be misread as shortest cyclic distance.

### Latest additions in Issue #22
- ROUND17's three C slots are described as formal inverse identities; qualification is not claimed based on the unverified K computation.
- ROUND19's “private” wording is replaced with “distinct within each row”; the shared target multiplicity is separately bounded.
- ROUND20–ROUND24 and HANDOFF escaped-backtick instances are removed.
- The later multi-fiber full-load hypothesis is now stated directly, rather than inferred from the old-only local degree bound.

## Verification and scope
- Re-read the reported mutable round files and HANDOFF after edits.
- Zero escaped-backtick and control-character counts for ROUND12–ROUND24 and HANDOFF.
- The four frozen author snapshots listed above intentionally retain their original single control character; do not edit or hash-replace them.
- Issue #20, #21, #22 remain open; no issue comments or closures.
- PR #5 remains Draft and unmerged. main and CRIM untouched.
- No Lean, Lake or CI was run. Documentation corrections do not certify the mathematics; the V-column local-completion claims remain conditional as stated.