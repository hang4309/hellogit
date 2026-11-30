# Independent review: O-M67 terminal candidate obstructions

## Decision and binding

**Accepted relative to the fixed accepted sources and independently
reviewed T2 companion. P0: none. P1: none. P2: scope guard only;
the manuscript already states it correctly.**

Manuscript: `CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md`.
SHA-256, checked before reading:
`ddb094e50841ac84e5438e7b5b6831f7afdec4f5c57c2919f15314f6ccb873f3`.
Accepted source pin: `40ef6b9aef3663d4e1efbb1dd70541d7291ef0de`.

The exact new conclusions are:

- A(t)=(1,0,1,0,0,t,1) has value 2 for every positive odd t.
- A(c) differs from 2 for every even c>=2, by its own D6 option A(c-1)=2.
- B(c)=(1,0,1,0,0,c,2) has value 2 for every even c>=2.
- For even c>=4, V's local M67 candidate `(1,1,1,0,0,c+1,1)`
  and local M78 candidate `(1,1,1,0,0,c,2)` both differ from 2.

The last two statements follow from each candidate's own local D2
reply to A(c+1) and B(c), respectively. These are two-edge paths
from V. This manuscript alone does not prove V!=2 or close an O row.

## Genuine independent reconstruction and execution

The Reviewer wrote and ran `terminal_candidates_review.py`, using
the legal moves and exact affine identities. No author checker or
observations were read, imported or executed. The pinned automaton
was parsed only for its literal data; no old program was run. There
was no SG evaluator, recursive game tree, numerical parameter sweep,
old mathematics check or CI.

The explicit portable execution exited **0**, with empty stderr:

```bash
python /workspace/scratch/41e6a1a96562/reviewer_om67/terminal_candidates_review.py \
  --repo /workspace/scratch/41e6a1a96562/open-math-research \
  --proof-dir /workspace/scratch/41e6a1a96562/om67_frozen_inputs \
  --output-dir /workspace/scratch/41e6a1a96562/reviewer_om67/terminal_candidates_run
```

`--manuscript` and `--companion` can override individual input paths.
Actual argv, stdout/stderr, exit code and script hash are retained in
`terminal_candidates_run/run01.*`; detailed observations are in
`terminal_candidates_run/terminal_candidates_observations.json`.
Script SHA-256:
`917e2752e57b397ad113617d650e463e5b6978e09ed4dd06c825763d6e391d5c`.

## Complete coverage and full-domain identities

Both A at odd t>=3 and B at even c>=2 have 11 raw operations:
four positive-coordinate decrements, six adjacent merges and drop.
Each has eight distinct child rows. The exact duplicate groups are
M12=M23 and M34=M45=M56. The independent generator matches every
manuscript row and operation label.

All 28 distinct-row pair equalities per table were solved by exact
affine coordinate equations, giving **56** all-domain collision
exclusions. No additional collision occurs at t=3 or c=2.

All **16** canonical-word profiles were independently reconstructed
and compared to the manuscript: prefix state, least E exponent, run
state, EE fixed point and suffix state all agree. The least exponent
is 2 in A's induction table and 1 in B's table. Every profile is
already EE-stationary at its genuine endpoint. In particular B's
central child at c=2 has parameter 1 and is zero directly; no c>=4
stability statement was silently extended to that endpoint.

The script uses one affine variable c even>=2 and the exact alias
t=c+1 for the A table. This is a bijective parametrization of all
odd t>=3, not a numerical parameter sample.

## Actual bases and strict induction

The Reviewer verified both fixed identities by two independent
representations: reverse-and-swap canonical words, and Ferrers
row/column transposition:

| Actual source | Exact conjugate | Fixed source call |
|---|---|---|
| A1=(1,0,1,0,0,1,1) | (1,1,3,2) | S2 §2.4, odd parameter 3, value 2 |
| Q*=(1,0,1,0,0) | (3,2) | S2 §2.4, odd parameter 3, value 2 |

The word pairs agree exactly with those printed in the manuscript.
These are actual positive-parameter source calls, not guessed values
or aliases for a degenerate parameter-zero position.

The central A child has parameter t-1>=2. Its legal local D6 reply
reaches A(t-2), whose odd parameter is at least 1. Rank (t-1)/2
decreases by exactly one; the first t=3 step reaches exactly the
accepted A1. The even central child's own value is never assumed.
The last A child drops its final parameter to the literal Q*=2.
These two replies cover every otherwise unknown A child.

For B's terminal decrement child, the checked D6 reply reaches
A(c-1). Its least case c=2 reaches the same real A1. This also
justifies the separately stated even-A exclusion. There is no
dependency from A back to B or to a value of V.

## Positive contracts and complete mex

The accepted F2 and F4 odd formulas hold for every positive odd
parameter. They are used in A's table only at t>=3. The old four-zero
terminal-two support has value 1 for every even c>=2, including its
actual c=2 proof. Its pinned bytes match the separately accepted
old manuscript hash `dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d`.

The new T2(c)=1 companion has independently passed Reviewer scrutiny
before this review applies it. Its exact hash is
`e5a45d2d15167d7a0f9f2c43b22585b1f406eca9427b7a6f0f4a8c87ab70789e`.
No claim of author self-verification is used as evidence.

In A's full row order the certificates are
`1,1,!=2,0,0,0,0,!=2`. Both inequalities have the checked replies
described above. Zero and one occur, and no option is two, so the
inductive complete mex proves A=2 over all positive odd parameters.

In B's full row order the certificates are
`1,1,0,!=2,0,0,0,0`. The inequality has the checked reply A(c-1)=2.
Again zero and one occur and every option avoids two, so the complete
direct mex proves B=2 for all even c>=2.

## Candidate coordinates and severity

All four chain edges are literal and correctly indexed:

- V M67 -> `(1,1,1,0,0,c+1,1)` D2 -> A(c+1).
- V M78 -> `(1,1,1,0,0,c,2)` D2 -> B(c).

The D2 decrement creates an internal zero, which remains in the
tuple. On the relevant c>=4 domain, A is called at odd c+1>=5 and
B at even c>=4. Each source candidate therefore differs from 2.
There is no inference that their common parent V has a direct
value-two option along either two-edge path.

- **P0: none.** No false formula or inflated closure found.
- **P1: none.** Bases, source domains, complete tables, exact collisions,
  full-domain DFA, induction legality and rank, mex coverage, and local
  candidate replies all check.
- **P2: informational scope guard.** These obstructions are additional
  facts about two candidate options. The independent Y proof may
  close V by another direct edge, but that conclusion must remain
  attributed to its own proof. This manuscript alone removes no O row.

