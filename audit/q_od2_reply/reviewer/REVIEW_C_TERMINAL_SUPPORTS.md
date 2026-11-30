# Independent review: the terminal supports for C

**Decision: ACCEPT for the exact frozen statements and domains below.**

- Manuscript: `CRIM4_Q_O_D2_C_TERMINAL_SUPPORTS.md`.
- SHA-256 verified before reading: `ed8c80556cfb3ccb4a1163ad4457cb6c964fc349ec29ea0469248e17d1b96d15`.
- Accepted old-source pin: `ad41ccec394051a4014da064dd8f3180041d728f`.
- Findings: **P0: none; P1: none; P2: none**.
- Independent execution: `runs/terminal_001/execution.json`, exit 0.

## Mathematical decision and dependency

The manuscript proves, for odd d>=3,

\[
G(1,0,1,0,0,1,d,0,0)=1,
\]

\[
G(1,0,0,1,d,0)=G(1,0,0,0,0,1,d,0)=2.
\]

The first support T1 has seven zero rows and one exceptional row.
The latter is the complete tuple `(1,1,0,0,1,d,0,0)`; its M12 reaches
the accepted `(2,0,0,1,d,0,0)=1` without removing either terminal zero.
Thus every child avoids one and a zero occurs. The rejecting final
state 9 of that exceptional row is retained and is not treated as a
positive-value certificate.

The two drop-target supports J0 and J4 each have complete exact
option-value set `{0,1,3}`. Their positive claims match the old Odd L,
Short H and even-rectangle contracts, and J4's single new-companion
contract. Their central d-1 decrement coordinates start at 2 and
their zero values follow from the actual minimum-seed identities.
There is no J0_1 or J4_1 premise, induction, or extension of an old
positive theorem to an excluded endpoint.

J4 alone uses `(1,0,0,0,0,1,d)=1` from the separately frozen
`CRIM4_Q_O_D2_SHORT_SUPPORT.md`, SHA-256
`010a6b0f083f142b83b39054c09d0133a617c84b51c1d75964efdbf08ade5255`.
That exact manuscript has been independently accepted in this review
assignment. Its bytes were rechecked before the companion contract
was read here. The argument remains the unchanged odd d>=3; the
source theorem includes every positive odd d. Its proof depends on
an old actual base and old contracts, not on any of these three
supports or C, so the dependency is acyclic. T1 and J0 need no new
companion premise.

For C=`(1,0,1,0,0,1,d,0,1)`, D9 reaches T1 and supplies a genuine
value-one option. C's D1 and D3 children respectively drop to J0 and
J4. These are value-two options of the children, excluding the
children from two. They are not direct moves from C to J0 or J4.
The support manuscript itself makes no C mex claim.

## Independent proof objects

| Table | Raw moves | Distinct rows | All affine pairs | EE profiles |
|---|---:|---:|---:|---:|
| T1, odd d>=3 | 13 | 8 | 28 | 8 |
| J0, odd d>=3 | 9 | 6 | 15 | 6 |
| J4, odd d>=3 | 11 | 6 | 15 | 6 |
| Sum within tables | 33 | 20 | 58 | 20 |

All duplicate groups, every affine coordinate comparison, and every
actual prefix/minimum seed/EE/suffix identity match the frozen
manuscript. All 20 children are variable, so no fixed word is counted
as an EE profile. There are exactly three complete mex arguments.
All four stated reply/application edges were checked; the two
contextual C-to-child identifications were additionally checked and
are not added to the stated four-edge count.

## Evidence and limits

`runs/terminal_001/results/independent_observations.json` contains
the detailed independent data, exact old-source byte ledger and
contract excerpts, companion binding, domains, edges and mex
arguments. The run directory retains its preexecution script,
actual command, UTC start/end, exit code and raw streams.

All old sources were obtained by fixed-pin `git show`, and the old
DFA was parsed only as literal data. Author code/output and
other-agent reports were not read. No SG evaluator, recursive game
tree, parameter sweep, old checker/certificate or CI was executed.
This decision accepts the stated mathematics, not unseen author
execution claims.

No C equality, O-local D2 closure, O equality, original-parent
equality, general Q=3, or staircase formula follows from these
supports alone. Any later main manuscript requires its own review.
