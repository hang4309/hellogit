# Independent review of the all-core-matching short inverse draft

## Verdict

**APPROVE the exact pool-specific no-withdrawal statement. No P0, P1 or
P2 defect was found in the reviewed mathematical draft.** This approval
does not certify the whole two-/three-core C4 source union, arbitrary
graphs, a Lean implementation, or the Narayanan conjecture.

The handoff SHA256 was checked before reading:
`db0601f87265468e25236fd784db3eaa79933bf59eec1b27daf88a54dc15702c`.
The immutable reviewed bytes are in `reviewed_draft.md`; the receipt is
`hash_gate.json`. The reviewer did not edit the drafter's manuscript.

## Independent mathematical checks

The fixed core has only two degree-five vertices, 0 and 5, and they are
nonadjacent. For adjacent triangle core vertices u,v, the six or more
matching endpoints therefore have a+b at most seven. The exact original
gate for even e at least six is the integer inequality a+b at least m+4.
It forces m=3 and a+b=7. The manuscript's seven candidate core edges and
six actual matchings follow from these degree and matching constraints.

The independent checker enumerates every matching of sizes three through
five in the complement of each actual core edge. It does not import a
drafter checker, sample graph order, or assume the expected candidate
list as its enumeration boundary. Exactly six gate-passing matchings
remain. Their 36 core-root/borrowed-pair reconstructions have exactly one
induced-cycle survivor: Q core edge 57, M={49,68,10x}, root 5, borrow 68.
Every one of the manuscript's 35 non-cycle degree witnesses was checked
as the stated vertex and stated degree, rather than replacing it with a
different witness. The survivor's alternating matching and original
least-support selector also pass.

The complete source has 18 outputs with root/borrow counts
4,2,0; 2,4,2; 2,2,0. Only two are R25 pools. The two actual old directions
remain distinct. The complete short-column reconstruction checks all
eight actual directed inverse identities, their original gates and
their actual complete W values. Only the original 57+ordinary triangle
directions qualify, each with normalized entry 1/18. The short baseline
is consequently 1/9, while all long inverse directions are retained in
the same ledger.

For the symbolic bound, normalized long load is at most its complete
raw slot budget 3e/(7e-4), because every counted direction satisfies its
own original K at least one and W at least K. The new support contains x,
so its prescribed aggregate root allocation is 2/5. The exact margin is
(19e-88)/(45(7e-4)), positive for every even e at least six. Its difference
from the e=6 margin is 6(e-6)/(19(7e-4)), so 13/855 is a valid uniform
lower bound. This is an occupied-column, zero-withdrawal result; no old
baseline is removed by the argument.

## Executed named controls

Two literal members of the displayed family were checked to audit the
boundary and the current e=28 interface. These are fixed controls, not
the reason the arbitrary-e statement holds.

| Quantity | e=6 | e=28 |
| --- | ---: | ---: |
| Graph order | 35 | 57 |
| Original K of the occupied short source | 20/19 | 9/8 |
| Complete W of that source | 45/38 | 81/64 |
| Complete short baseline | 1/9 | 1/9 |
| Complete long baseline | 0 | 1448/9453 |
| Complete old H | 1/9 | 7495/28359 |
| H plus aggregate new allocation | 23/45 | 94193/141795 |
| Actual withdrawal coefficient | 0 | 0 |

The checks enumerate all legal outputs of the named source and every
actual short/long inverse into the selected physical pool. They apply
the original positive-part K gate and calculate all five channel masses;
the satellite degrees and masses are zero. They verify
H+S0+SK+SW=1 exactly using rational arithmetic.

`execution001/execution.json` records the command, actual timestamps,
exit zero and hashes. Stderr is empty. The independent checker SHA256 is
`ca45273fe0e47914a556c9c09bfb416afe929c50f82f4442e7c8bdd856ddb90a`;
the complete scientific stdout SHA256 is
`1b26df0c347f48fdc30d7f45f4b31e9839a71ce12eeffcd0ce29518151998b55`.
Its only imported helper is the same reviewer's newly written R54 literal
operation engine, whose exact hash is checked before import. No prior
round or drafter implementation is imported or accepted as proof.
