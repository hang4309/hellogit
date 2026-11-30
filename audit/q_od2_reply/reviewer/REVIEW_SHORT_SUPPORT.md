# Independent review: short supports for the O-D2 terminal candidates

**Decision: ACCEPT for the exact frozen statements and domains below.**

- Manuscript: `CRIM4_Q_O_D2_SHORT_SUPPORT.md`.
- SHA-256 verified before reading: `010a6b0f083f142b83b39054c09d0133a617c84b51c1d75964efdbf08ade5255`.
- Accepted old-source pin: `ad41ccec394051a4014da064dd8f3180041d728f`.
- Findings: **P0: none; P1: none; P2: none**.
- Actual independent execution: `runs/short_001/execution.json`, exit 0.

## Mathematical decision

The proof establishes exactly

\[
G(1,0,0,0,0,1,d)=1\quad(d\ge1\text{ odd}),
\]

\[
G(1,0,1,0,0,1,d)=2\quad(d\ge3\text{ odd}).
\]

The first induction uses the actual fixed position
`(1,0,0,0,0,1,1)`, identified explicitly as F4(1)=1 in the accepted
U1 manuscript. The independent literal word conjugation gives `(1,1,5)`;
the accepted positive-odd row theorem includes its parameter 5. This
check confirms the premise's exact identity; it is not counted as a new
conjugation theorem. At every new induction step, the central even child
has seventh coordinate d-1>=2 and its D7 reaches the complete tuple at
parameter d-2. The first step reaches exactly the actual base with its
final 1 retained. The rank `(d-1)/2` drops by one. There is no omitted
endpoint, substituted drop position, or assumed positive value for the
central even child.

The six L rows contain a zero and exclude one. The eight K rows contain
zero and one and exclude two. In K's two exclusion rows the displayed
replies start at the child: M12 reaches the accepted `(1,1,0,0,0,d)=2`,
and the fixed drop child drops to the actual Q-star `(1,0,1,0,0)=2`.
Neither is misrepresented as a value-two option of K itself. All Short E,
Old H, Old row L, hook, fixed-base, and Q-star substitutions match their
complete source tuples and accepted domains.

Consequently the manuscript's terminal positions
`(1,0,1,0,0,1,d,1)` for odd d>=3 and
`(1,0,1,0,0,1,c,1)` for even c>=2 avoid two by their actual drop and M78
moves, respectively. The c=2 endpoint reaches K3. The stated candidate
and terminal-zero merge identifications are literal legal edges. The
two-edge paths do not establish a single move from O's D2 child to K.

## Independently reconstructed proof objects

| Object | Raw moves | Distinct rows | All affine row pairs | EE profiles | Fixed words |
|---|---:|---:|---:|---:|---:|
| L, odd d>=3 | 10 | 6 | 15 | 5 | 1 |
| K, odd d>=3 | 11 | 8 | 28 | 7 | 1 |
| Sum within tables | 21 | 14 | 43 | 12 | 2 |

These are proof-object counts, not sampled parameter cases or claims
that 14 positions are globally distinct. Every same-length pair was
compared using all affine coordinate equations, including possible
isolated collision parameters. No additional collision lies in odd
d>=3. Every variable child was encoded independently into its actual
prefix, affine E exponent and suffix; prefix state, minimum exponent,
seed, EE fixation and final state agree with the frozen ledger. Both
fixed words were evaluated separately. The rejecting DFA states were
never used to assign a positive nimber.

The implementation additionally checks nine displayed reply/application
edges and the separate contextual edge O --D2--> A. This edge count is
not substituted for the manuscript's table counts.

## Evidence and boundaries

`runs/short_001/results/independent_observations.json` retains the full
affine comparisons, profiles, fixed identities, domain checks, exact old
source excerpts and byte hashes, legal edges, and mex justification.
The run directory retains the script snapshot taken before execution,
UTC start/end, exact command, real exit code and raw output/error streams.
All old sources are obtained with `git show` at the fixed pin. Only the
old DFA's literal transition and accepting data are parsed; no old code
is executed.

The reviewer has not read author code, author output, or other agents'
reports. No SG evaluator, recursive game tree, parameter sweep, old
checker/certificate or CI was run. The reviewer does not certify unseen
author bookkeeping by accepting this mathematical manuscript.

This acceptance supplies no exact H, J, C, A, O, or original-parent
value and no original D4 closure, general Q result, or staircase formula.
It gives no acceptance to any later manuscript or modified bytes.
