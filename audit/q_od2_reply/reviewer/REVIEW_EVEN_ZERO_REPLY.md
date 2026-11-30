# Independent review: the even zero-gap reply

**Decision: ACCEPT for the exact frozen statements and domains below.**

- Manuscript: `CRIM4_Q_O_D2_EVEN_ZERO_REPLY.md`.
- SHA-256 verified before reading: `9372f88dfb1516cec7349852c307e02362d61035a25fa73fbd771ee4819d8622`.
- Accepted old-source pin: `ad41ccec394051a4014da064dd8f3180041d728f`.
- Findings: **P0: none; P1: none; P2: none**.
- Independent mathematical execution: `runs/right_001/execution.json`, exit 0.

## Mathematical decision

The three exact formulas hold on even c>=4:

\[
G(1,0,1,0,c)=2,\qquad
G(1,0,1,0,c,0,0)=1,\qquad
G(1,0,1,0,c,0,1)=2.
\]

All three complete tables and their mex arguments are valid. N has
zeros and the exact even row-pair value one; its central child's M12
reaches the accepted odd row pair at c-1>=3. T has five zero rows and
one row with a direct value-one option. P has a zero, its T child of
value one, and six remaining rows each with the displayed direct
value-two option. The exclusion arguments start at those children,
not at their parent P. No induction or c=2 extension is used.

The potentially delicate T dependency is an exact accepted contract.
The old S2 manuscript defines the hat as the complete prefix `(1,1)`.
Its Section 3 explicitly gives the final-decrement child
`hat(d,1^q,0^(k+1))` value one in the stated restricted F domains.
With q=0, k=1 and even c>=4 this is precisely `(1,1,c,0,0)`.
The new T exceptional child `(1,1,0,c,0,0)` reaches that tuple by
M23, retaining both terminal zeros. This does not invoke a general
principle of preserving positive values under a prefix. The accepted
S2 F value two is likewise used only at q=0 and c>=4.

The four other old positive contracts were matched to their full
tuples and domains: row pair at c and c-1, first zero rectangle at c,
three-zero rectangle at c, and odd gap rectangle at c-1. Their actual
minimum odd call is 3 and every new even call is at least 4.

For odd d>=3, the displayed G position `(1,0,1,0,1,d,0,1)` has M56
to P at c=d+1>=4. Hence that G position avoids two. The three stated
zero-block merges from the full C tuple all reach this same G tuple.
No exact G or C value follows from this support alone.

## Independent proof objects

| Table | Raw moves | Distinct rows | All affine pairs | EE profiles | Fixed words |
|---|---:|---:|---:|---:|---:|
| N, even c>=4 | 8 | 6 | 15 | 5 | 1 |
| T, even c>=4 | 10 | 6 | 15 | 6 | 0 |
| P, even c>=4 | 11 | 8 | 28 | 8 | 0 |
| Sum within tables | 29 | 20 | 58 | 19 | 1 |

The duplicate groups agree exactly with the frozen manuscript.
All same-length row pairs were compared through every affine
coordinate equation, including isolated candidate parameters.
There is no extra collision at c=4 or elsewhere in even c>=4.
The 19 variable profiles use their actual minimum exponents 4+b
and EE-fixed seeds; all prefixes, suffixes and final states agree.
The fixed N drop word `ENNENN` ends at accepting state 2 and is
counted separately. Rejecting states never supply positive values.

All nine stated reply/application edges were independently checked.
The three contextual C zero-merge edges were additionally checked
and remain separate from the manuscript's nine-edge count.

## Evidence and limits

The full observations are in
`runs/right_001/results/independent_observations.json`. The same run
directory retains the preexecution script, UTC timestamps, actual
command, exit code and raw streams. Source hashes and exact excerpts
bind the accepted contracts to fixed-pin `git show` reads. Only
literal old DFA data are parsed; no old program is executed.

Author code/output and other-agent reports were not read. This
acceptance does not certify unseen author execution claims. No SG
evaluator, recursive game tree, parameter sweep, old checker,
certificate, or CI was run. The accepted scope is the three formulas
and the G exclusion above, with no C, O-local D2, O, original-parent,
general-Q, or staircase equality and no larger parent-count change.
