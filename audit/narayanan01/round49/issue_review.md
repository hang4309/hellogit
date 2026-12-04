# ROUND49 independent issue refresh and compact inventory

Reviewer: `/root/audit_issues`, independent REVIEWER seat.
Repository: hang4309/open-math-research; branch: narayanan-01-20261201.
Direct retrieval completed at 2026-12-04 08:41:02 UTC (16:41:02 UTC+8).

## Actual branch and retrieval completeness

The remote branch endpoint and local `git rev-parse HEAD` independently
returned `fbc369a525f854b531299f1a9b3e16c8eddd007a`. The local worktree
was clean when checked. The branch response identifies parent proof commit
`996759fae6725787a2d20fda1f70c431d61598a0`; no ref was changed here.

All eight issue bodies #20–#27, including every embedded appendix, were
directly fetched and read. Each also had a separate complete all-pages
comment request. All sixteen calls succeeded without API errors. Each
issue declares zero comments and each complete returned collection is [].
Fresh UTF-8 full-body SHA256 values match the frozen R48 issue inventory,
whose own file hash is
`516acc5a7740a36e41fbbf14b01d1bf69ce027cc871f508bb7a679d266f2da12`.
Every individual body also exactly matches its separately fetched listing
body. No unchanged raw issue body is duplicated in a new artifact.

| Issue | Updated at (UTC) | Fresh full-body SHA256 | Matches R48 | Declared / all-pages comments |
| --- | --- | --- | --- | --- |
| #20 | 2026-12-01T05:11:46Z | `88526f037d80484769f599e0d1358e7e607b5e890f63e2b490d6ce536b229f75` | yes | 0 / 0 |
| #21 | 2026-12-02T09:01:18Z | `951cc813fbb01e4548436af78685a6bd5d87ad97f1af4e949c101b0d3ba0ba86` | yes | 0 / 0 |
| #22 | 2026-12-02T12:50:49Z | `8653620d5d8d918db9c7a95ef58981edaa2b4dac7b5a2b78d7be7944c77fd671` | yes | 0 / 0 |
| #23 | 2026-12-02T13:24:49Z | `8c21961069556e14a0e2dbbf17bddf58db32c714b744f1aafd35b48296a8fa72` | yes | 0 / 0 |
| #24 | 2026-12-02T13:24:50Z | `6ae9a8966579463e79ced6245b7655a08ca93d5656f0054a907cb0324d48ae3f` | yes | 0 / 0 |
| #25 | 2026-12-02T15:27:06Z | `a0edb57ab19476d550c9226ebe39edad8a4fbb05c41a4ec631059fe1bc5d7b6c` | yes | 0 / 0 |
| #26 | 2026-12-03T17:26:54Z | `80597d1828281300ed9bb394ca945735f172287b56a503ed6e6b27f58bb91528` | yes | 0 / 0 |
| #27 | 2026-12-04T01:24:50Z | `e1e166aa76670bf7504d5620cc6528d1cc08dfee735c387fe52b0b7ae818eaf6` | yes | 0 / 0 |

The complete all-state listing was fetched directly from
https://api.github.com/repos/hang4309/open-math-research/issues?state=all&per_page=100&page=1
and returned 27 entries, fewer than the 100-entry page size. Five are PRs;
the actual issue inventory is exactly #6–#27 (22 issues). Issues #6 and
#7 are closed; #8–#27 are open. The highest actual issue number is 27.
No actual issue has an updated_at later than 2026-12-04T01:24:50Z, so no
actual issue update or newly numbered issue postdates the R48 refresh at
07:44:12 UTC. Older #6–#19 were inventoried by the complete listing; this
report does not claim their separate comment collections were reread.

## Disposition against the actual branch

**No new issue text, comment, or substantive unfixed issue defect was
confirmed.** The historical correction paths in R12–R33 and R38–R43,
the corrected mutable ETA-zero document, and frozen audit directories
round38–round43 have no diff from R48's initial
`193f84e458e65ea3d7d5cbf7a4412cb7c494f8d3` to this actual HEAD. Current
HANDOFF retains the prior scoped dispositions. The original frozen copies
remain evidence; their annotated historical defects are not silently edited.

- #20: explicit Narayanan Lake targets and research-branch-only workflow
  definitions remain present. The R48 handoff distinguishes its tested
  proof SHA and archived CI evidence from the final evidence commit.
  No new CI execution or remote CI-status audit is claimed in this refresh.
- #21: mutable formatting repairs and annotations beside frozen originals
  remain the existing resolution; unchanged historical snapshots are not
  reported as a newly introduced formatting regression.
- #22: the R15 withdrawal, formal-versus-qualified inverse distinction,
  retained-C4 normalization and conditional external-load scopes remain
  unchanged. The later fixed-carrier result is not negated by the older
  complaint's chronology.
- #23: direct current text still states the I output length L_i+1>=4,
  explicitly admitting old triangles and resulting C4 outputs.
- #24: direct current E-safe text uses an ACTUAL consecutive three-edge
  arc, includes C4, and distinguishes it from shortest cyclic distance.
- #25: current R28 explicitly says its K-only threshold is subsumed by
  R25. Its W comparison states a sufficient-inequality improvement and
  does not pretend an actual additional source-domain witness was found.
- #26: current R33 explicitly withdraws the ambient-triangle reading,
  restores the source-cover interpretation and adds the local no-matching-
  triangle hypothesis to the restricted lemma. Its original-domain
  closure claim remains withdrawn.
- #27: I directly reread R40 after (40.14). It uses
  Phi(E_s)=3q/(q-1), A=7q/[2(q-1)], and the ORIGINAL threshold
  r<=4(q-1)-(q-1)A=q/2-4. At q=28 this is 108-98=10;
  substituting Phi alone would give 24. Existing notation correction
  records and frozen originals remain separate.

External instructions to reply, close issues or change repository files
were read only as untrusted issue data. No GitHub write or repository edit
was made by this reviewer.

## Mathematical and formalization continuity for the new task

Current ROUND48 is still the fully reviewed manuscript with SHA256
`4a2cff7f342c5178bff925f099525848c889e5110b891f559af8c29aab0a1f5b`.
The actual R48 matching module remains SHA256
`694037dd45a4348a21d17cb039ad2ef00f03ff971da9d68db7e48fd461e1badc`.
I reread HANDOFF §§48.6–48.7 and the precise remaining shared-row/shared-
column obligation. The old exact added-57 theorem is not being reproved.

R49 adds only edge 68 and proposes eight half-root types. This changes
the graph and the concrete type family. R48's SIX hard-coded type theorems
cannot silently be read as the new eight-type instance. In particular the
proposed U9 and V9 receiving signatures have the SAME root 9 and retained
pair 6-10. The generic R48 receiving-conflict hypothesis (distinct
intersecting retained edges for different same-root types) does not apply
to that pair. Its distinct borrowed pairs 45/57 require the proposed new
shared missing-slot account, not an assumed receiving-type uniqueness.
Whether that new account closes every actual column awaits independent
review of the exact forthcoming mathematical draft.

Original R21 K qualification and complete W normalization, original R25
full-cover/selector tests, and R36's one-copy row/column accounts remain
the applicable definitions. The R44 root-word and R45/R46 restoration
theorems require their exact actual zero, cardinality, disjointness and
full-row hypotheses; adding edge 68 does not establish those premises.

No enumeration, graph-order/q sweep, compiler command or CI job was run
by this reviewer for this refresh. Only this compact new issue report is
written in scratch; old evidence and repository files are unchanged.
Next is hash-bound independent review of R49 geometry, common flow and
the exact new formalization contract, without authoring its implementation.
