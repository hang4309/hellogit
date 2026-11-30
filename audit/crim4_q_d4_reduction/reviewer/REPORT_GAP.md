# Independent review: even S support and five-condition B reduction

## Verdict and severity

**APPROVE** G(1,0,0,2,c)=1 for every even c >= 0, the actual-edge
exclusion G(1,0,0,2,d,1) != 1 for every odd d >= 3, and the exact
five-condition equivalence for B_d stated in the frozen manuscript.
No unconditional value or exclusion is established for B or A.

- **P0: none found.** The full tables, source values, induction base,
  local replies, and two directions of the equivalence are sound.
- **P1: none found.** There is no hidden boundary collision, omitted legal
  move, or unverified positive-value premise in the reviewed result.
- **P2: scope limitation only.** The author's execution/provenance history,
  including the reported failed even-B exploration, was not opened and
  is not certified by this mathematical review. No even-B result is
  asserted or relied on by the manuscript.

The earlier terminal-family review was sealed before this file was read.
The current main note and later odd-gap supplement were announced but
have not been opened at this seal. No other current author material was
read. The only current input for this pass is the frozen gap-support math.

## Inputs and exact accepted contracts

The expected hash was verified before the first content read:

- `CRIM4_Q_D4_GAP_S_SUPPORT.md`:
  `d07d2a06fa4c053b164677d5bb51c3ca5d9579a18d6ac504b446891f5f8b063c`.
- Accepted commit: `b7084d4cd0c3bdc12126109f3278a7b51a7d896c`.

The game and literal DFA bytes retain the hashes sealed in the first
review. The newly read fixed-commit source hashes are:

| Source | SHA-256 |
|---|---|
| `CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md` | `ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9` |
| `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |

I read the exact positive-value statements, not just their names:

| Source location | Accepted contract used | Domain in this proof |
|---|---|---|
| Base closure Section 1 item 6; Four III.2 | (1,0,0,2,0) has SG 1 | Exact S_0 |
| Four II.2, (2.2) | (1,0,0,1,t) has SG 1 for positive odd t and SG 2 for positive even t | t=c >=2 even; t=d+2 >=5 odd |
| Four III.3, (3.1) | (1,2,c) has SG 1 for even c >=0 | c>=2 even |
| Four III inputs, published hook contract | (1,0^k,t) has SG 3 when k+t is even, for k>=0 and t>=1 | k=2, t=c+2 >=4 or t=2 |
| S2 Section 2.1, (2.1) | (1,d,1) has SG 1 for positive odd d | d>=3 odd |

The hook width and height are both at least two in every used instance.
No theorem with central parameter >=4 is applied at a central 2.
The fixed accepted source also explicitly supplies H_0=(1,0,0,1,0)=3
and (1,0,2,0)=2, which independently check the genuine S_0 base below.

## Independent symbolic tables and boundary reconstruction

The new reviewer checker uses its own affine coordinate implementation.
It reconstructs every positive-coordinate decrement, every adjacent merge,
and final deletion, trimming leading zeros only. The manuscript's table
is parsed as a claim and compared to the generated inventory. The same
comparison checks each listed DFA prefix, state, seed exponent, tail, and
final state. Old source code is used only through literal AST data
extraction of TRANSITIONS and ACCEPTING.

| Family/domain | Raw operations | Distinct children | P rows |
|---|---:|---:|---:|
| S_c, even c>=2 | 8 | 6 | 1 |
| B_d, odd d>=3 | 12 | 10 | 2 |
| Actual fixed S_0 | 7 | 4 | 1 |

For positive even c, the only collision group in S is M12=M23=M34.
Its six rows are (2,c), (1,0,0,1,c), (1,0,0,2,c-1), (1,0,2,c),
(1,0,0,c+2), and (1,0,0,2). Their operation associations and order
agree with the manuscript. The complete B table also agrees exactly;
its sole grouping is M12=M23=M34.

The actual S_0 is not obtained by dropping the final coordinate. Its
independently rebuilt fixed table is:

| Operation(s) | Exact child | Accepted value |
|---|---|---:|
| D1, trimming three leading zeros | (2,0) | 0 |
| D4 | (1,0,0,1,0) | 3 |
| M12/M23/M34 | (1,0,2,0) | 2 |
| M45/drop | (1,0,0,2) | 3 |

Thus the accepted S_0 value is also confirmed from its complete option
set {0,2,3}. No numerical SG lookup is needed. This boundary has the
additional M45=drop coincidence, so simply extending the six-row positive
even table to c=0 would be wrong; the manuscript correctly uses the
separate accepted base instead.

The c=2 induction reply is literal and legal:

    (1,0,0,2,1) --D5--> (1,0,0,2,0).

The last zero is retained. It is not the hook (1,0,0,2). The general
reply coordinate c-1 is >=1, and the target c-2 is nonnegative even.

## Exact whole-domain collisions

Every pair of displayed affine rows was solved over its exact domain,
without parameter sampling. Full coordinate equations are in
`gap_derived.json` and the preserved stdout.

| Pair result | S (15 pairs) | B (45 pairs) | Total |
|---|---:|---:|---:|
| Different lengths | 11 | 29 | 40 |
| Constant-coordinate contradiction | 3 | 14 | 17 |
| Sole possible root 0, outside domain | 1 | 1 | 2 |
| Inconsistent required roots 0 and 1 | 0 | 1 | 1 |

The excluded S root is M45=drop at c=0, outside c>=2 and handled
separately above. The excluded B root is M56=M67 at d=0. B M56=drop
would require both d=0 and d=1. Consequently there is no extra
collision at c=2 or d=3.

## Uniform P/N proofs

For each variable row, the checker independently decomposes its word as
u E^(p+b) v and proves

    q=delta(0,u), r=delta(q,E^(m+b)), delta(r,EE)=r,
    final=delta(r,v),

with m=2 for positive even S and m=3 for odd B. Since p=m+2h for
arbitrary integer h>=0, the EE fixed point proves the final state for
the entire domain. This includes the least parameter itself.

The S final states are, in table order, 2,5,12,5,12,12. The B states
are 2,5,12,12,12,5,12,5,12,14. Therefore S D1 is a zero option, and
B D1/drop are zero options. These are states of the accepted full DFA,
not inferred SG values for rejecting rows. Each needed positive value
comes from the exact accepted contract or the S induction.

The transient prefix in S D4 is handled correctly: delta(0,ENNNEN)=10,
but after the positive-even seed EE it is 2, an EE fixed point, and
the final N gives 5. At c=0 the fixed word instead gives state 13.
The separate base avoids extending a positive-even profile through that
change. The S D5 seed has exponent 1 and state 15, also an EE fixed
point. No unsupported constancy at a zero exponent is assumed.

## Complete mex induction and six actual edges

Induct on c/2. At positive even c the six S rows have, respectively:

1. value 0 by the DFA;
2. value 2 by the accepted H formula;
3. an SG-1 D5 reply to S_(c-2), whose induction rank drops by one;
4. an SG-1 M12 reply to accepted Y_c=(1,2,c);
5. value 3 by the valid hook formula;
6. value 3 by the valid hook formula.

Thus 0 occurs and 1 occurs in no option, giving mex 1. Only the third
row uses induction. All other positive premises are old accepted values.
This proves the new S equality acyclically, starting with the genuine
S_0.

The checker verifies these six literal one-step identities:

| Source | Operation | Exact target / status |
|---|---|---|
| S D5 child (1,0,0,2,c-1) | D5 | S_(c-2), SG 1 by induction |
| S zero-merge child (1,0,2,c) | M12 | (1,2,c), accepted SG 1 |
| Z_d=(1,0,0,2,d,1) | M56 | S_(d+1), proved SG 1 |
| B D4 child (1,0,0,0,1,d,1) | D1, trim all new leading zeros | (1,d,1), accepted SG 1 |
| B M67 child (1,0,0,1,1,d+1) | M56 | (1,0,0,1,d+2), accepted SG 1 |
| A_d=(1,1,0,1,1,d,1) | D2 | B_d; no value supplied |

The Z edge uses even d+1>=4 and therefore excludes Z from 1. It does
not assign Z an exact value. It applies to B's M45 child because that
child equals Z exactly.

## The B equivalence is necessary and sufficient

B has two zero rows and three additional rows that have proved SG-1
replies: D4, M45, M67. The five remaining exact distinct children are:

    U1=(1,0,0,1,0,d,1),
    U2=(1,0,0,1,1,d-1,1),
    U3=(1,0,0,1,1,d,0),
    U4=(1,0,1,1,d,1),
    U5=(1,0,0,1,d+1,1).

These are precisely D5, D6, D7, M12/M23/M34, and M56. The checker
verifies that the known-zero, known-not-one, and unresolved operation
sets are disjoint and together cover all twelve legal operations.

If B has value 1, no option has value 1, so every Ui avoids 1.
Conversely, if all Ui avoid 1, the other five rows already avoid 1;
the zero row then makes mex exactly 1. Hence the displayed equivalence
is correct. Negating it gives that B avoids 1 exactly when at least
one Ui has value 1. This is a logical alternative, not a claim that
either alternative has been settled. Rejecting DFA states for Ui do
not settle their SG values.

The A D2 edge merely identifies the unresolved dependency. The proof
does not use A or B to prove S, does not use a reversed move, and does
not close the original D4 target.

## Evidence and seal

`gap_review.py` and the reviewer-owned `symbolic_core.py` are the new
checker source. Full generated rows, all 60 collision solutions, the
fixed base table, and the six actual reply identities are in
`gap_derived.json` and `runs/gap-symbolic-review-r1/stdout.txt`.
The run has exit code 0 and empty stderr. No failed mathematical
checker execution occurred in this pass. Every source read and checker
execution has its command, stdout, stderr, and exit status retained;
script runs additionally retain the exact executed source bytes.

No SG evaluator/recursion, game-tree expansion, parameter sweep/sample,
old executable/test/certificate/CI execution, or current author
executable was used. Fixed DFA seeds are paired with proven EE
identities; the separate S_0 is a named theorem boundary, not a sample.

This report and its evidence are sealed by `GAP_SHA256SUMS.txt` and
`GAP_SHA256SUMS.sha256.txt` before opening the next frozen math file.
