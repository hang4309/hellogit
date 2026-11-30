# Independent review: even left reply for O-D8

## Verdict and scope

**ACCEPT. P0: none. P1: none. P2: the already-respected domain and local-index guards below.** No mathematical repair was requested or written.

Frozen manuscript: `CRIM4_Q_O_D8_EVEN_LEFT_REPLY.md`, SHA256
`a9c49488915c42e3d66319e1fc3bff1be0420aa71d73347bc853daf48eb0cbb4`.
Old accepted pin: `e223fab2ac62853f5fba48fcc040e4f5ea14294a`.
Hash verification preceded mathematical reading.

The accepted new theorem is

\[
G(R_c)=2,\qquad R_c=(2,0,0,0,c,0,1),\quad c\ge4\text{ even}.
\]

The actual M56 reply from B_d=(2,0,0,0,1,d,0,1) reaches R_(d+1), proving B_d!=2 for odd d>=3. The manuscript makes no R2 assertion and does not alone close E or O-D8.

## Complete independent table and domain check

`review_initial_supports.py` independently generated all 10 raw operations, recovered the 6 distinct children, and compared every operation group and full tuple with the manuscript. It solved all 15 simultaneous affine row-pair equations over even c>=4. The only duplicates are the four zero-block merges and M56=M67.

Each of the six canonical-word profiles was regenerated from its tuple. The actual least exponents are 4 except for the central c-1 child, whose exponent is 3. All seed states are EE-fixed. The five non-drop states are 5; drop has accepting state 2. This is a full-domain transition argument, not sampling.

The exact positive contracts used are:

| Source and domain | Actual use |
|---|---|
| Positive Theorem 4: (a,1^q,0^k,1)=2, a>=3, k>=1, q>=0, a+k odd | (a,q,k)=(c,0,1), even c>=4 |
| Cgap Section 4 (7): (2,0,0,0,t,0)=2, odd t>=3 | t=c-1>=3 |
| Old O-M67 Section 2 (2): (2,0,0,0,c,0,0)=1, even c>=4 | Exact R D7 row |
| Old Even-Gap Section 2.3 (5): (2,0,0,c,0)=2, even c>=4 | Drop from the zero-block merge child |
| Old O-D6 Terminal Section 2 (2): (2,0,0,0,t+1)=2, odd t>=3 | t=c-1, giving (2,0,0,0,c)=2 |

The source location and its global c>=4 restriction were both read; no historical local letter was treated as an unrestricted theorem.

Four proof replies were checked literally. D1 of `(1,0,0,0,c,0,1)` removes its initial 1 and all four newly leading zeros, reaching `(c,0,1)` while retaining the later zero. The other three replies are final-coordinate deletions, with every internal zero retained. The complete option certificates are `!=2, !=2, 1, !=2, !=2, 0`, hence mex 2.

The E D2 and B M56 orientation edges were independently checked. The substitution c=d+1 has least value 4 at d=3 and remains even. A two-edge chain from E was not counted as a direct value-two option of E.

## Execution evidence

This manuscript and the odd-middle note were checked in one actual run, `commands/initial_supports_01/`, exit 0, empty stderr, with UTC interval
`2026-11-30T21:55:29.972543+00:00` to `2026-11-30T21:55:30.055715+00:00`.

Exact pre-execution snapshots, raw streams and hashes are retained. The script SHA256 is
`233bde92d9e32d628363e37ae760adc2e5684814198bd1bd45f9718cf6c55270`.
Its shared helper hashes are recorded in `REVIEW_ODD_MIDDLE.md` and the actual execution record.

Full row equations, DFA traces, four proof replies, five contract applications and the E/B orientation edges are in `initial_supports/observations.json`. No author checker, observations, unused L=1 exploration, old program, SG evaluator, game tree or parameter sweep was read or run.

P2 guards: the accepted new range is even c>=4; the later fixed R2 theorem is separate; the only consequence here is one E-child exclusion; local O indices and original-parent indices remain distinct.
