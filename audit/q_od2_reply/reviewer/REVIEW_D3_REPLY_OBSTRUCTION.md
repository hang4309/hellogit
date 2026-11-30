# Independent review: obstruction at the O-D2 third-decrement candidate

**Decision: ACCEPT for the exact frozen statements and domains below.**

- Manuscript: `CRIM4_Q_O_D2_D3_REPLY_OBSTRUCTION.md`.
- SHA-256 verified before reading: `559f9a6d2c9c91f379cb48b38581c58a8b1b7b63e0e8e6128012b3601ffe0391`.
- Accepted old-source pin: `ad41ccec394051a4014da064dd8f3180041d728f`.
- Findings: **P0: none; P1: none; P2: none**.
- Actual independent execution: `runs/left_001/execution.json`, exit 0.

## Mathematical decision

For every odd d>=3, the manuscript establishes

\[
G(1,0,0,0,0,1,d,2)=2,
\qquad G(1,0,0,0,0,1,d,1,1)\ne2.
\]

The complete first table contains four independently certified zero
rows, the exact one-valued EvenA(d+1) row, and three other rows with
literal moves to value two. Each of these three moves starts at the
displayed child. They are D1 from `(1,d,2)` to `(d,2)` and M12 from each
of `(1,0,0,0,0,1,d+2)` and `(1,0,0,0,0,1,d)` to the accepted Short E
tuple with three zeros before its isolated 1. No resemblance-based
transfer between zero blocks is used. Thus every option avoids two,
while zero and one occur, giving the asserted direct mex of two.

The exact old contracts were checked against their definitions and
domain statements at the accepted pin. Their minimum substitutions are
BareTwo(3), EvenA(4), OldE(3), and OldE(5). In particular, EvenA(2) is
outside the new proof's actual calls, and the central D7 zero row uses
its real minimum E exponent 2. There is no induction, J1 premise, or
dependency on another new manuscript.

The two application edges are literal:
`(1,0,1,0,0,1,d,1,1)` --D3-->
`(1,0,0,0,0,1,d,1,1)` --M89-->
`(1,0,0,0,0,1,d,2)`.
The last target has the proved value two, so the middle position avoids
two. This excludes that middle position as a value-two reply from the
first position. It does not provide a single move from the first
position to the last target or determine the first position's value.

## Independently reconstructed proof objects

| Object | Role | Raw moves | Distinct rows | All affine pairs | EE profiles |
|---|---|---:|---:|---:|---:|
| J=(1,0,0,0,0,1,d,2) | Complete mex proof | 12 | 8 | 28 | 8 |
| C=(1,0,0,0,0,1,d,1,1) | Complete inventory | 14 | 10 | 45 | 10 |
| Sum within tables | One mex total | 26 | 18 | 73 | 18 |

All 73 pair comparisons use tuple length and all affine coordinate
equations over the full odd domain. They include the real d=3 endpoint;
no numerical parameter sampling is substituted for this argument.
All 18 literal DFA profiles were regenerated from the complete tuples,
checking actual prefix state, minimum seed exponent, seed, EE action,
suffix and final state. The C inventory's separate state column was
also compared against these values. Rejecting states do not supply
positive values or a C mex.

All five stated reply/application edges were independently checked;
the contextual O --D2--> A identification was checked separately and
does not inflate the stated five-edge proof count.

## Evidence and boundaries

`runs/left_001/results/independent_observations.json` contains the
affine equations, profiles, exact source byte ledger and contract
excerpts, domain minima, legal edges, and complete J mex reasoning.
The run directory contains the preexecution script snapshot, UTC
timestamps, exact command, real exit code and raw streams. Every old
source was read by fixed-pin `git show`; the DFA was parsed as literal
data only. Author code/output and other-agent reports were not read.

There was no SG evaluator, recursive game tree, parameter sweep, old
checker/certificate or CI execution. The previously explored B and W
routes are not counted as new objects or relied on in this decision.

This acceptance proves neither A=2 nor A!=2. It closes no O no-two row,
original-parent row, general-Q obligation, or staircase formula, and
does not certify unseen author bookkeeping or later modified bytes.
