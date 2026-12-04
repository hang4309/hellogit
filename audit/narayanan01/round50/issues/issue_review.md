# ROUND50 independent issue audit

Reviewer seat: `/root/issues_audit`.
Repository: `hang4309/open-math-research`; read baseline:
`75b792cf370599aab8a231ac56c29f1f6371277c`.
Direct retrieval completed 2026-12-04 09:36:18 UTC (17:36:18 UTC+8).
Local checks completed 09:37:29 UTC. This seat changed only files in this
issue-audit directory and made no remote mutations.

## Result and complete direct retrieval

**No new issue, appended body, comment, or newly unfixed substantive
issue defect was found.** Every issue from #20 through #27 was directly
retrieved in full, with an independent all-pages comment request. All
sixteen requests succeeded. The complete bodies include the appendices
within #22 and #27. Each issue reports zero comments; each returned full
comment collection is empty. The body SHA256 values all match the R49
review and the independently retrieved all-state repository listing.

| Issue | Updated at (UTC) | UTF-8 body SHA256 | Declared / returned comments |
| --- | --- | --- | --- |
| [#20](https://github.com/hang4309/open-math-research/issues/20) | 2026-12-01T05:11:46Z | `88526f037d80484769f599e0d1358e7e607b5e890f63e2b490d6ce536b229f75` | 0 / 0 |
| [#21](https://github.com/hang4309/open-math-research/issues/21) | 2026-12-02T09:01:18Z | `951cc813fbb01e4548436af78685a6bd5d87ad97f1af4e949c101b0d3ba0ba86` | 0 / 0 |
| [#22](https://github.com/hang4309/open-math-research/issues/22) | 2026-12-02T12:50:49Z | `8653620d5d8d918db9c7a95ef58981edaa2b4dac7b5a2b78d7be7944c77fd671` | 0 / 0 |
| [#23](https://github.com/hang4309/open-math-research/issues/23) | 2026-12-02T13:24:49Z | `8c21961069556e14a0e2dbbf17bddf58db32c714b744f1aafd35b48296a8fa72` | 0 / 0 |
| [#24](https://github.com/hang4309/open-math-research/issues/24) | 2026-12-02T13:24:50Z | `6ae9a8966579463e79ced6245b7655a08ca93d5656f0054a907cb0324d48ae3f` | 0 / 0 |
| [#25](https://github.com/hang4309/open-math-research/issues/25) | 2026-12-02T15:27:06Z | `a0edb57ab19476d550c9226ebe39edad8a4fbb05c41a4ec631059fe1bc5d7b6c` | 0 / 0 |
| [#26](https://github.com/hang4309/open-math-research/issues/26) | 2026-12-03T17:26:54Z | `80597d1828281300ed9bb394ca945735f172287b56a503ed6e6b27f58bb91528` | 0 / 0 |
| [#27](https://github.com/hang4309/open-math-research/issues/27) | 2026-12-04T01:24:50Z | `e1e166aa76670bf7504d5620cc6528d1cc08dfee735c387fe52b0b7ae818eaf6` | 0 / 0 |

The all-state endpoint
`https://api.github.com/repos/hang4309/open-math-research/issues?state=all&per_page=100&page=1`
returned 27 entries, fewer than its page size. Five are pull requests,
leaving exactly 22 actual issues, numbered #6 through #27. The newest
actual-issue update remains #27 at 01:24:50 UTC. There is no #28 or later
issue and no newly updated older issue. The older #6–#19 listing entries
were inventoried; their separate comment collections were not reread,
and no such claim is made.

## Independent disposition of the substantive claims

The following checks reread current primary research text and exact
definitions. They do not infer correctness merely from unchanged issue hashes.

### #20: explicit formalization targets and evidence scope

`lakefile.lean` explicitly declares `lean_lib Narayanan01` and the
local modules through R49. The research workflow triggers on the named
research branch, has the branch guard, explicitly builds Narayanan01
and R44, prints source hashes and checks actual compiler axiom output.
R49 has a separate explicit local-union target and workflow. Therefore
the original missing-target complaint does not describe the current tree.
This reviewer did not compile Lean or independently execute a CI job.
Actual remote CI status is a separate root task and must remain tied to
its exact tested commit.

### #21 and the formatting items of #22/#24/#25

The specific mutable R12 and ETA-zero documents contain no backspace,
form-feed or carriage-return bytes. R12–R25 contain no escaped inline
backticks or literal backslash-n bullet separators. Frozen historical
author copies were not edited.

The current inherited notation gate was actually executed. It scanned
111 files, found 103 candidate lines, matched all 103 to reviewed exact
exceptions, and reported no unresolved or stale exceptions, exit 0.
Its stdout/stderr are retained here. Passing that lexical gate does not
verify all mathematical statements. The R44 account correctly says the
historical generation step that removed spaces/equality signs is unknown;
this audit does not invent a root cause.

### #22: scope, qualification and the retained C4

The R15 twelve-target-per-fixed-row claim is explicitly withdrawn; current
R16 distinguishes its original conditional checkpoint from later R17 and
R26 repairs. R17 distinguishes formal C slots from originally qualified
old rows. Current R19 uses the retained C4 contribution
\[
A=\frac23+\frac{e}{2(e-1)}=\frac{7e-4}{6(e-1)},
\qquad w=\frac{3}{2(7e-4)}\le\frac1{2e}\quad(e\ge1).
\]
The inequality follows from \(3e\le7e-4\). Omitting C4 is invalid, but the
current formula does not omit it.

For the fixed R14 V target, the current retrospective audit checks BOTH
choices of the newly created I cycle. Choosing R yields
\(\Gamma=4/(7e-1)<1\). Choosing C4 has the bound
\[
\Gamma\le\frac{6(e-1)}{7e-4}+\frac e{7e-1}<1,
\]
whose gap numerator is \(17e-2>0\) over the positive denominator
\((7e-4)(7e-1)\). This verifies the numerical exclusion used by the
fixed-carrier correction. It does not assert zero V load for arbitrary
fibers. The external current-load hypothesis remains explicit in the
general multi-fiber statement. R22's standalone Hall relation and its
compatibility with the existing table are still separate assertions.

### #23/#24: C4 and actual three-edge arcs

Original R21 has \(L_i\ge3\); deleting one odd-cycle vertex and inserting
a borrowed pair gives new even length \(L_i-1+2=L_i+1\ge4\).
Current R23 uses this exact bound. The competing zero-even target
spectrum has no even cycle of length at least four, so its separation
argument survives.

Current R24 defines E-safe using actual consecutive three-edge arcs in
the specified even tour, explicitly including C4 and C6. On a C4, the
endpoints of such an arc are also adjacent along the complementary
one-edge arc. Thus a shortest-distance-three definition would miss
actual inverse blocks; the present definition does not. The old
unproved V-zero-load citation is no longer used as the proof of the
later fixed-carrier result.

### #25: comparison is not new source coverage

For \(m\ge3,k\ge5\),
\[
6k(2m-3)-(2m-1)
=(12k-2)(m-3)+18k-5>0.
\]
Hence the R28 K-only threshold is stricter than R25's already covered
threshold. Current R28 explicitly says it adds no source domain.

The W-based comparison requires
\(\sum_i A_i^{-1}<(2m-1)/(3(2m-3))\). The stated parameter example
\(k=5,m=3,L_i=5\), thirteen retained C4s gives
\(\Phi=26/3,\ A=139/15,\ \sum_iA_i^{-1}=75/139<5/9\).
The loss-cap threshold is \(90/139<2/3\). Current text restricts its
claim to improvement of sufficient inequalities; it does not claim an
actual newly covered source row in that numerical gap.

### #26: source-cover triangles versus ambient triangles

Original R25 restricts the selected cycle cover, not all triangles of F.
Current R33 explicitly withdraws the ambient-triangle reading and restores
the C4 constructions as admissible. Its restricted surplus lemma imposes
the local no-matching-triangle premise separately.

That added premise permits at most one F-edge from an odd-cycle vertex
to the endpoints of each matching pair. Consequently
\(r_i\ge L_i m\), every R21 lower-bound term vanishes, and \(K_k=0\).
Its originally qualified-row corollary therefore supplies no coverage.

The issue's named example has channel degrees 52,60,60,60,60, all
edge weights \(1/12\), so \(W_I=K_k=73/3\). Root 0 borrowing 56 gives
the induced collision cycle \(0-7-8-9-10-0\); four actual directed
collision edges give \(B_s=1/3>0\). Thus \(W_I-K_k=0<B_s\), confirming
the original-domain surplus claim fails. Its weaker row condition is
not refuted by this example: \(h_0B_s=2/15< W_I-1\). Current R33
makes precisely this distinction and identifies the later R35 boundary
witness separately. No graph enumeration was rerun.

### #27: original K uses A, not Phi alone

After (40.14), current R40 explicitly states
\[
\Phi(E_s)=\frac{3q}{q-1},\qquad
A=\Phi(E_s)+\frac q{2(q-1)}=\frac{7q}{2(q-1)}.
\]
With \(L=q-1,m=4\), original qualification requires
\[
r_J\le4(q-1)-(q-1)A=\frac q2-4.
\]
The opposite lower bound \(r_J\ge q-10\) exceeds it for \(q\ge28\).
At the named control \(q=28\), \(\Phi=28/9\), \(A=98/27\), the correct
threshold is \(108-98=10\); the mistaken Phi-only expression is 24.
The source text and exact Fraction check agree. The former notation
defect was real, but the intended exclusion and its numerical conclusion
are unchanged.

## Exact local-contract boundary for R50

R45's finite-row theorem requires disjoint actual pool/repair sets with
equal positive cardinality. R46 relaxes cardinality to
\(|P|\le2|A|\) and derives the factor-two increment bound. Both preserve
the complete old-row sum and require nonnegative actual initial weights,
the actual pool weight identity, and withdrawal coefficients in [0,1].
They do not establish graph-level legality or qualification.

R49's union theorem uses a finite set of physical slots, not one labelled
copy per support. Its cluster-slot unions must be pairwise disjoint;
within one cluster its explicit sum-of-caps bound must be verified.
Its two-block theorem assumes every actual direction increment is at
most w. An R50 coupled increment bounded only by \(3w/2\) cannot be
silently substituted into that per-direction hypothesis.

For the proposed coupled T10/V10 row, a bound \(3c/2\) requires combining
the actual two losses using their separate coefficient bounds (1 and
1/2) and their literal edge sets, then restoring the one total. It does
not follow by treating two types as two old rows. Whether the actual
carrier supplies all these premises is a separate R50 graph proof.
The original R21 K gate, whole W normalization and the R36 one-row /
one-column accounts remain the controlling definitions.

## Evidence retained here

- `raw_retrieval.json`: complete tool responses for eight bodies,
  eight complete comment collections and the all-state listing.
- `issue_20.md` through `issue_27.md`: exact UTF-8 body bytes extracted
  without added newline or textual edits.
- `inventory.json`: independent listing/body comparison, issue metadata,
  comment counts and body hashes.
- `audit_checks.py`, `check_result.json`: reproducible named rational
  controls, source hashes, mutable-document checks and actual lint status.
- `notation_lint.stdout.json`, `notation_lint.stderr.txt`: actual output
  of the inherited lexical gate.

No source-file correction was necessary for these unchanged issues.
No issue instruction was treated as authorization to reply, close,
change scope, modify a protected branch, or relax a mathematical contract.
The arbitrary-n permanent conjecture remains open.

