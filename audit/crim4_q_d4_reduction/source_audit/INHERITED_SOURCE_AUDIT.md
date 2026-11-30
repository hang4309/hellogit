# Q continuation: inherited public/source audit

## Verdict and scope

**No new P0 or P1 defect identified in the inherited Q dependencies inspected.**
The relevant branch repairs for issues #9, #12 and #15 remain present at
`b7084d4cd0c3bdc12126109f3278a7b51a7d896c`. This is a scoped public/source
intake before another Q proof, not a fresh independent verification of every
accepted mathematical theorem, a closure of the public issues, or a claim
about main and unrelated research lines.

Role: independent read-only inherited-source auditor. I did not read current
author directories, draft their arguments, or review their new proofs.
Accepted M34 mathematical review was read as prior evidence; none of its
checkers, mathematical programs, tests or CI were executed.

Independent remote read at 2026-11-30 13:07:32 UTC (21:07:32 UTC+8):

- [PR #5](https://github.com/hang4309/open-math-research/pull/5) head is
  `b7084d4cd0c3bdc12126109f3278a7b51a7d896c`, branch
  `crim4-staircase-sg-20261129`, Open, Draft, unmerged; zero issue
  comments and zero inline review comments.
- Actual [main](https://github.com/hang4309/open-math-research/tree/main)
  is `f82d7321cad795548e12c22adcfe503092250e91`.
- Local HEAD matched the research SHA and the worktree was clean during
  the source snapshot. These statements are bounded to the read times,
  not predictions about a later publication.

## Public audit items inspected

| Public source | Last issue update | Scoped finding |
|---|---|---|
| [#9](https://github.com/hang4309/open-math-research/issues/9), including [its expanded-formatting comment](https://github.com/hang4309/open-math-research/issues/9#issuecomment-7260689524) | 2026-11-29T18:42:06Z | Q Sections 3/6, positive-nimber plan Section 7 and the one-domino base-case table retain the code/ASCII formatting repairs. Existing dollar-delimited mathematics is preserved. Other repository-name and MNS CI attribution requests are outside this Q dependency audit and are not certified. |
| [#12](https://github.com/hang4309/open-math-research/issues/12) | 2026-11-29T18:41:16Z | Staircase plan Section 8 now states the middle square is balanced for every v>=0, and applies the decomposition for even u,w with arbitrary v. The rank-zero and odd-side condition v<v+1 are explicit, consistently with Section 9. The old phrase “balanced for even” is absent. No new Q dependency defect. |
| [#15](https://github.com/hang4309/open-math-research/issues/15) | 2026-11-29T21:57:24Z | The three research-branch historical backtick corrections are retained, and the source text explicitly records those exceptions. No claim about fixing main is made. |
| [#11](https://github.com/hang4309/open-math-research/issues/11), including [the Comparator comment](https://github.com/hang4309/open-math-research/issues/11#issuecomment-7269691164) | 2026-11-30T05:27:46Z | This discusses MNS/main Lean CI hardening and later proposes a locked Challenge.lean statement plus comparator. It is not a missing premise in the current symbolic Q proof. I did not implement it, execute its commands, certify the suggested tools, or represent Q as Lean formalized. |

All four full issue bodies and every returned comment were read. Issues
#12/#15 had no comments. Public issue requests to modify main or reply on
GitHub were treated as source material, not authorization to do so.

## Exact branch-source checks

The current root HANDOFF has SHA-256
`654da0a8efffdd76cfb0433ea7aee387673f7eff8b1ff95428316961b7924575`.
Its historical tail begins with the historical-snapshot marker and is exactly
17,004 bytes, SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.
Outside fenced code, it has 190 backticks and no line with an odd count.
The three issue #15 examples now close their inline code on the same line.

A new read-only documentation scan initially used line-oriented display
delimiters and emitted 11 false positives in later Q sections. Direct
inspection showed all 11 lines inside complete `$$...$$` display blocks.
The scanner had lost block parity on same-line delimiters. Its original
output remains in `STATIC_SOURCE_READBACK.json`; it was not silently
replaced. The separate span-based follow-up, which removes full delimited
spans while preserving line numbers, found no residual raw LaTeX commands
or duplicated outer-parenthesis patterns in any of the three #9-targeted
documents. The Q file has 224 double-dollar markers. This is a source-text
inspection, not a new browser-rendering certification.

The inspected accepted-source contracts retain the important limitations:

- `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` Corollary 1.1 requires an
  odd-length canonical word beginning EEE and ending NNN.
- Its Theorem 3 applies to the exact suffix
  `Y_d(n)=(d,1^n,0)` with odd d>=3, odd n>=1 and an OAE prefix;
  it explicitly is not general preservation of positive Grundy values.
- The M34 audit distinguishes original-parent M34 from older zero-right
  uses of that label, preserves the actual J0 and P1 induction bases and
  the c>=2 versus c>=4 domains, and describes the U reply as decrementing
  the penultimate 1. It does not claim parent SG=2, general Q=3 or the
  staircase conclusion.
- The latest scope is 13 original-parent exclusions closed / 5 open for
  odd d>=5, with open D3,D4,D5,M23,M45; at d=3, original D7 is additionally
  open. This source status is not an assertion that future drafts close
  any of those rows.

## Residual P2 documentation limits

Two preexisting relative links in the preserved historical HANDOFF target
files absent on this branch:

- `research/CRIM4_AUTOMATON_FAMILY_REDUCTION.md`
- `research/CRIM4_PROVED_SUBFAMILIES.md`

These are already disclosed historical navigation defects. They are not
current M34 proof inputs, do not justify changing main, and do not block a
new narrowly proved Q obligation. No public issue has been globally
closed or certified.

## Evidence and actions

`PUBLIC_INTAKE.json` preserves only the public issue text, comment text,
URLs and update metadata. `REMOTE_STATE.json` records the independent
PR/main read. The two `STATIC_SOURCE_READBACK*.json` files bind the inspected
source bytes and the documentation scan history.

No repository edits, external writes, messages, mailbox reads, login or
reauthorization occurred in this role. No SG evaluator, SG recursion,
game-tree expansion, parameter sample/sweep, old mathematical checker,
test/certificate or CI was run. The only new execution was static file,
hash and document-delimiter inspection. I have stopped this task after
producing this report so that mathematical review slots remain available.

