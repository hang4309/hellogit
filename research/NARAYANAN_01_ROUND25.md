# Narayanan round 25: issue-22 audit and a joint zero-domino / high-margin I flow

Date: 2026-12-02 (UTC+8). Research branch only. The arbitrary-n symmetric 0/1 Narayanan inequality remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 change, no issue comment, and no external contact.

## 1. Remote baseline and issue audit

Round-25 started from verified HEAD
`81031270b9d9fa85b73e4c60402482e434aa3a47`.
HANDOFF, ROUND24, and issues #20/#21/#22 were read. All three issues remain open; no comments were posted. PR #5 remains open, Draft, unmerged.

### 1.1 Issue #22 items A–E, independently checked against branch files

**A — escaped backticks and control characters.**
- Removed literal backslash-backtick sequences from the reported ROUND12–ROUND24 research notes and HANDOFF.
- Repaired the control character in the mutable research copy `research/NARAYANAN_01_ETA_ZERO_D_COVERAGE.md` at its former line 323.
- Re-read the reported round files and HANDOFF: no literal ``` sequence and no U+0008/U+000C/U+000D remains in those files.
- The four frozen audit-author snapshots listed by #21/#22 still contain their original single control character each. They were not edited because they are frozen evidence. This sidecar is the adjacent audit annotation; the mutable research copy is the corrected readable source.

**B — false statement that #21 was fully fixed.**
- Removed the blanket claim that all #21 formatting defects were repaired.
- HANDOFF now distinguishes the repaired mutable research copy from the intentionally unchanged frozen snapshots. Issue #21 remains open.

**C — round-15 withdrawal not local to the old HANDOFF sections.**
- Added an explicit **WITHDRAWN** notice immediately under HANDOFF §15.1 and §15.2.
- Replaced §15.2's old “Strict analytic” wording with an explicit withdrawal.
- The corrected ROUND15 note already retracts the 12-target-per-fixed-row and 1/12 flow. The historical HANDOFF text is retained only as an explicitly withdrawn record, not as a live theorem.

**D — unsupported V-column zero-load assertion.**
- ROUND16's claim “by the round-14 spectrum/low-row exclusions” was downgraded to unproved; ROUND14 contains no such V-column proof.
- ROUND17/18 attempted to exclude the formal \((e-1)\)-odd + C4 + one-2-cycle V inverse using \(K=0\), \(S=P=0\), \(C=4/(7e-1)\). The displayed inference \(K=0\) from \(r_s/L>1\) is not justified by the recorded original-\(\Gamma\) formula. This V exclusion is therefore also withdrawn as a strict claim.
- The dependent unconditional local-completion claims \(e\ge180\) and \(e\ge18\) are now explicitly conditional on proving zero qualified V occupation or directly bounding its actual surviving load by one.
- The three C inverse slots in ROUND17 are described as formal identities; no qualification count is asserted on the basis of the unverified K calculation.

**E — ROUND19 normalization and ROUND24 “distance three”.**
- ROUND19 now includes the retained C4 in the even-skeleton normalization:
  \[
  \Phi=\frac23+\frac{e}{2(e-1)}=\frac{7e-4}{6(e-1)},\qquad
  w_I=\frac{1}{4(e-1)\Phi}=\frac{3}{2(7e-4)}.
  \]
  Hence \(H_V\le3N_V^{\rm surv}/[2(7e-4)]\), and a sufficient count condition is \(N_V^{\rm surv}\le2(7e-4)/3\). The old \(1/(2e)\) statement was incorrect as an equality, though the corrected weight is at most \(1/(2e)\) for \(e\ge1\).
- ROUND19's \((7d_B+5)/(7e-1)\) estimate is explicitly labelled an old S/C/P-only sub-bound. It does not count modern or cross-fiber current rows. The multi-fiber theorem assumes the full actual external current load \(\le1/4\) directly. The contradictory “private outputs” / “up to three selected inverses” wording is corrected to outputs distinct within a row, with a separate shared-column multiplicity condition.
- ROUND24 now defines E-safety using endpoints of an **actual three-edge arc** \(x-u-w-y\) in the cycle order, not shortest cyclic distance. The explanation explicitly handles C4 (endpoints also adjacent on the complementary one-edge arc) and C6 (the two length-three arcs can share an unordered endpoint pair but correspond to different internal blocks).

The remaining frozen control characters are not silently claimed fixed. All reported mutable files were checked after edits.

## 2. Zero-domino deletion with arbitrary retained E: all roots, not just safe roots

This section extends ROUND23/24. Let F be connected. A source has:
- odd \(k\ge5\) vertex-disjoint induced chordless F-cycles \(Q_i\), each of odd length \(L_i\ge5\);
- no triangle cycle in the selected source cover (ambient F-triangles are allowed);
- no 2-cycles;
- an arbitrary family E of long even cycles;
- arbitrary edges between distinct odd supports;
- empty residual path.

Fix the graph's vertex order once and for all, and choose the odd cycle whose sorted vertex-support tuple is lexicographically least among the actual odd-cycle supports. This is a deterministic function of the unlabelled family; it adds no cycle labels or orientation choice. In an inverse target, the recovered support U must be lexicographically least among U and all retained odd-cycle supports. For **every** \(v\in Q\), delete v and pair the remaining path \(Q-v\) consecutively. Replace Q by singleton [v] and \((L-1)/2\) new 2-cycles, retaining E and all other odd cycles. Give each output edge weight \(1/L\). Each source row has exactly L outputs and total weight one.

For a target, let U be the singleton root plus all endpoints of its 2-cycles. Since the source has no old 2-cycles, U is exactly V(Q). The induced graph \(F[U]=C_L\) uniquely recovers the deleted cycle and the deterministic source choice; only the two orientations remain. Thus zero-domino load at a target with \(m_t\) two-cycles is at most
\[
\frac{2}{L}=\frac{2}{2m_t+1}.
\]
No E-safe-root hypothesis is needed if the overlapping I traffic is budgeted below.

Triangle-split inverse traffic is zero: it would require the singleton root to be F-adjacent to both endpoints of one output 2-cycle. In the induced chordless Q, the root's two F-neighbors lie in two different pairs of Q-v. Old one-odd S/C/P and modern A/P/B sources have at most two odd cycles, whereas the target has \(k-1\ge4\). F connected excludes independent-component extension.

## 3. The exact overlap with the k-odd I layer

A round-21 I target contains the \(m-1\) unconsumed old 2-cycles and one or more long even cycles. It can coincide with a zero-domino target only if its retained even skeleton is interpreted as E and the number of target 2-cycles is \(m_t=m-1\). A zero-domino source then has
\[
L=2m_t+1=2m-1.
\]
Thus all I inverse sources entering a fixed zero-domino target have the same old matching size m. The round-21 inverse-column bound sums all actual even cycles once and gives unscaled I load at most one.

For \(m\ge3\), scale every I edge from an m-domino source by
\[
\alpha_m=1-\frac{2}{2m-1}=\frac{2m-3}{2m-1}.
\]
Then the I load at the target is at most \(\alpha_m\), while the zero-domino load is at most \(2/(2m-1)\). Their sum is at most one.

For \(m=1\), an I target has zero remaining 2-cycles; for \(m=2\), it has one. A zero-domino target from a selected induced odd cycle of length at least five has at least two 2-cycles. Hence these two cases have disjoint target spectra and require no I downweighting. Set \(\alpha_1=\alpha_2=1\).

The I source row lower bound from ROUND21 is \(K_k(s)\). After this scaling, its row remains at least one provided
\[
\boxed{
K_k(s)\ge\frac{1}{\alpha_m}
=\frac{2m-1}{2m-3}\quad(m\ge3).
}
\]
For m=1,2 the old condition \(K_k(s)\ge1\) is unchanged. The zero-domino rows have mass one. All selected source rows are disjoint by m=0 versus m>=1.

Consequently, for a fixed connected F, the union of:
1. the zero-domino family of §2 (E arbitrary, all roots used, no E-safe-root condition); and
2. the ROUND21 k-odd I family restricted to the high-margin subdomain \(K_k(s)\ge(2m-1)/(2m-3)\) for m>=3 (and \(K_k\ge1\) for m=1,2),
has a common weighted Hall injection. Every target column is charged once: zero-domino plus scaled I load is at most one. No old one-odd, modern, triangle-split, or independent-component traffic enters.

This is an unbounded analytic joint theorem. It does not claim to retain the entire ROUND21 boundary domain \(K_k\ge1\): for m>=3 and
\[
1\le K_k(s)<\frac{2m-1}{2m-3},
\]
the downweighted I row may fall below one. Those boundary I rows are not included in this combined certificate. This is the exact first row-side gap, not a hidden assumption. A possible improvement is to route the lost \(2/(2m-1)\) mass of each such row to a disjoint positive target layer or prove a source-specific surplus from its actual I degree.

## 4. Evidence status and first remaining obligation

Strict analytic:
- issue-22 corrections A–E above, except frozen audit snapshots are intentionally unchanged and annotated;
- all-root zero-domino row and inverse-column counts for m=0, E arbitrary;
- exact zero-domino/I target overlap parameter \(m_t=m-1\);
- the scaling \(\alpha_m\) and the combined Hall theorem on the stated high-margin I domain;
- exclusion of triangle-split, old one-odd, modern and component-extension traffic.

Conditional / restricted:
- F must be connected for the component-extension exclusion;
- the I family is restricted to the high-margin row domain after scaling.

Not proved:
- preservation of the ROUND21 boundary I sources with \(1\le K_k<(2m-1)/(2m-3)\);
- m>0 zero-domino sources;
- k=3 shared short-cycle columns;
- nonempty residual paths in the presence of arbitrary E;
- arbitrary-n Narayanan inequality.

No finite graph-order enumeration was used. No Lean, Lake, or CI was run.

## 5. Post-publication issue audit

Issues #23 and #24 appeared after the initial Round-25 commit and were audited in [ISSUE23_24_AUDIT.md](../audit/narayanan01/round25/ISSUE23_24_AUDIT.md). The ROUND23 I-output minimum is now correctly \(L_i+1\ge4\), not six; the zero-domino spectrum has no even cycle of length at least four, so disjointness remains valid. HANDOFF §23.1 is synchronized.

The HANDOFF E-safe definition now matches ROUND24's actual three-edge-arc condition, including C4/C6. ROUND19's special-carrier \(N_V^{\rm surv}=0\) claim is withdrawn, HANDOFF §18's heading/body are conditional, and literal backslash-n bullet text in ROUND16/18 is repaired. Issues #20–#24 remain open; no comments or closures. No Lean/Lake/CI was run.


## 6. Round-26 follow-up

ROUND26 proves the fixed R14 Hamilton-path carrier's V-column old-I load is zero by exhausting both possible new-even-cycle inverse types; see [NARAYANAN_01_ROUND26.md](NARAYANAN_01_ROUND26.md). The \(e\ge18\) local K5 completion from ROUND18 is therefore strict for that carrier. ROUND27 sharpens the boundary-I analysis: the conservative induced-cycle flag is replaced by the exact induced-path + alternating matching + root-endpoint + deterministic-selector test, and the actual I row mass \(W_I\) replaces \(K_k\) as the row-mass quantity. The remaining universal obligation is \(\ell_{\rm exact}(s)\le W_I(s)-1\); see ROUND27 §5–6.

The fixed-carrier proof and direct issue-status check are recorded in [ISSUE22_24_V_CLOSURE.md](../audit/narayanan01/round26/ISSUE22_24_V_CLOSURE.md). Issues #20–#24 remain open with zero comments; PR #5 remains Draft. No Lean/Lake/CI was run.


## 7. Round-27 refinement

The zero-domino selector is now explicitly the lexicographically least sorted odd-cycle support under the fixed vertex order. ROUND27 gives the exact inverse test and exact row-loss formula, superseding ROUND26's conservative induced-cycle-only flag. The fixed R14 V-column result is unchanged.


## 8. ROUND33 claim corrected in ROUND34–35: no universal boundary-row closure

ROUND33 originally treated the source-cover restriction in §2 as an ambient-triangle-free hypothesis. That inference was incorrect. Its surplus lemma requires the extra local hypothesis that F contains no triangle \(x-a-b-x\) with \(x\in V(Q_i)\) and \(ab\in M\). Ambient triangle-freeness is sufficient for that extra hypothesis, but it is not required by ROUND25.

Under that additional local hypothesis, each x has at most one F-neighbor in each matching pair, so \(r_i\ge L_i m\) and every ROUND21 channel lower bound is zero. Thus \(K_k=0\): the resulting implication for \(K_k\ge1\) rows is vacuous and adds no qualified source coverage.

The original high-margin joint theorem in §3 and the exact conditional theorem in ROUND27 §5 remain valid. ROUND33 does not remove their row conditions. ROUND34 records an original-domain counterexample to \(W_I-K_k\ge B_s\). ROUND35 then gives an unbounded K4 family with \(W_I=K_5=1\) and \(B_s>0\), disproving the proposed universal row-surplus condition and supplying two explicit joint replacements outside the collision pools. The universal obligation posed historically in §6 is therefore false; the general replacement cut remains open. See [ROUND33](NARAYANAN_01_ROUND33.md), [ROUND34](NARAYANAN_01_ROUND34.md), and [ROUND35](NARAYANAN_01_ROUND35.md).
