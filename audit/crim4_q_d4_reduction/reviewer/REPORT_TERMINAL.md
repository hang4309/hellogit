# Independent review: four D4 terminal-support families

## Verdict and scope

**APPROVE the four exact SG-1 claims for every odd integer d >= 3, and the
two stated H-child exclusions from SG 1.** This is a mathematical approval
of the frozen input identified below. It does not assert a value for H,
the short endpoint, the original D4 child, X_d(6,2), general Q, or a
staircase.

Severity grading:

- **P0: none found.** No claimed equality, option table, state profile,
  reply, or parameter domain was contradicted by the independent check.
- **P1: none found.** The complete legal move inventories and whole-domain
  collision solutions leave no uncovered option type or boundary case.
- **P2: scope limitation only.** The manuscript's statements about its
  author's execution history and preserved archives have not been checked.
  They are not mathematical premises and were deliberately excluded from
  this review. A later byte/provenance review must remain separate.

The reviewer wrote the checker from the game rules and literal accepted DFA
data. No current author code, output, certificate, binding, provenance, or
other author/reviewer directory was opened. The only current author input
was the mathematical text. The next frozen mathematical handoff had been
announced, but its file had not been opened when this report was sealed.

## Frozen inputs

Author mathematical text:

- Path: `q_d4_terminal_author/frozen/CRIM4_Q_D4_TERMINAL_SUPPORTS.md`.
- SHA-256: `77f95920555b5e28e3b6d96ff79df5062a8610664595d820c680720df5aca7df`.
- The expected SHA-256 was verified before the first content read.
- The byte-identical reviewer snapshot is `terminal_input.md`.

Accepted baseline: `b7084d4cd0c3bdc12126109f3278a7b51a7d896c`.

| Accepted path | SHA-256 |
|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |

The source blobs were obtained with `git show` at exactly that commit. The
Python source was parsed with `ast`; only the literal TRANSITIONS tuple and
the literal set argument of ACCEPTING were extracted. It was not imported,
compiled, or executed. Its functions, finite sweeps, and executable main
were not used. The accepted source itself identifies the adopted complete
P/N automaton; this review is relative to that accepted mathematical input.

## Independent legal-move reconstruction

The checker starts from the four defining affine tuples, with d represented
as the coefficient pair (1,0) and each constant n as (0,n). It enumerates
exactly one decrement for every coordinate proved positive over the whole
domain, one merge for each adjacent pair, and the final-coordinate deletion.
Leading zeros alone are removed. Internal and terminal zero coordinates are
retained. No game descendants are enumerated except the five explicitly
named replies and the two specifically claimed H links.

All coordinate positivity decisions are domain proofs: slopes are
nonnegative and a nonzero coordinate a*d+b has 3*a+b > 0. Thus no
parameter-dependent legality or canonicalization is hidden. In particular,
d-1 >= 2 throughout the domain.

| Family | Raw legal operations | Distinct children | P children | Non-P children |
|---|---:|---:|---:|---:|
| V2 = (1,0,2,d,1,0) | 10 | 8 | 7 | 1 |
| F2 = (3,0,2,d,1,0) | 10 | 8 | 8 | 0 |
| T2 = (1,0,1,0,1,1,d,1,0) | 15 | 12 | 11 | 1 |
| T56 = (1,1,1,0,2,d,1,0) | 14 | 12 | 9 | 3 |
| Total | 49 | 40 | 35 | 5 |

Every independently generated operation, child tuple, grouping, fixed word
prefix, DFA seed, EE identity, tail, and final state equals its manuscript
counterpart. The complete derived 40-row table is recorded in
`terminal_derived.json` and the execution's `ROW` lines. The complete
operation sets and grouping comparisons are assertions in the preserved
checker source, so an absent or extra operation would fail before the
proof claims are graded.

The delicate leading-zero cases were reconstructed as follows:

- V2 D1: (0,0,2,d,1,0) canonicalizes to (2,d,1,0).
- T2 D1: (0,0,1,0,1,1,d,1,0) canonicalizes to
  (1,0,1,1,d,1,0).
- T56 D1: (0,1,1,0,2,d,1,0) canonicalizes to
  (1,1,0,2,d,1,0).

The final merge/drop coincidences retain the final 1, and each final-1 word
receives its own DFA calculation. They were not inferred from a lemma that
requires a terminal zero.

## All affine collisions, over the infinite domain

Each possible equality between two distinct rows is solved by comparing
lengths and then the affine coordinate equations
(a_i-a'_i)*d+(b_i-b'_i)=0. A nonzero constant equation proves impossibility;
otherwise exact rational roots must agree and meet d >= 3 with odd integer
parity. This is not a parameter test or a bound on d.

All 188 row pairs were checked: 28 for V2, 28 for F2, 66 for T2, and 66 for
T56. The exhaustive result is:

| Reason distinct rows cannot collide in the domain | Number |
|---|---:|
| Different tuple lengths | 111 |
| A contradictory constant-coordinate equation | 73 |
| Unique candidate root d=0, outside the domain | 4 |

The four excluded roots are V2 M34=M45, F2 M34=M45, T2 M67=M78,
and T56 M56=M67. Each would require d=0. No other nonidentical
row pair can coincide, and the declared grouped operations are affine
identities. This also proves there is no additional collision at d=3.

All 188 results, including the concrete contradictory equations or root,
are preserved in `terminal_derived.json` and the execution's `COLLISION`
lines. For an impossible pair, a single recorded contradictory equation
already resolves the whole equality system.

## Finite DFA identities prove the whole odd domain

Every child has a uniquely reconstructed word u E^(d+b) v. For d=3+2k
with k >= 0, the independently calculated finite profile is

    q = delta(0,u), r = delta(q,E^(3+b)), delta(r,EE)=r,
    final = delta(r,v).

The minimum seed exponent is 2. The recurrence here is the literal
two-letter DFA identity; it is not SG recursion. Repeated concatenation
of EE therefore leaves r unchanged for every k, proving each final state
on the entire domain. The k=0 case is exactly d=3, so that boundary is
included in the proof rather than extrapolated from other parameters.

The relevant EE identities independently reduce to these literal paths:

| r | First E | Second E |
|---:|---:|---:|
| 2 | 4 | 2 |
| 4 | 2 | 4 |
| 8 | 5 | 8 |
| 11 | 9 | 11 |
| 15 | 12 | 15 |

All P rows finish in accepting state 2. The five remaining rows finish in
rejecting states 9 or 12. No exact positive nimber is inferred from those
rejecting states; their exclusion from value 1 is obtained only from the
legal SG-1 replies below. The arbitrary even coordinates d-1 are controlled
directly by these profiles, without importing a positive theorem at an
invalid even parameter.

## Accepted positive inputs and actual reply edges

The only accepted positive theorem used is old Theorem 3, with exactly the
suffix Y_d(1)=(d,1,0). Its requirements are satisfied: d is odd and >=3,
and n=1 is positive odd. The prefix has increments (1,1) or (1,1,1,1).

Independently reconstructing the partition from these prefix increments
gives top-to-bottom row lengths and left-to-right column heights (2,1)
or (4,3,2,1). Every odd-indexed entry is even. Both prefixes therefore
are OAE in the accepted definition, and their canonical words are ENEN
and ENENENEN. Consequently the exact accepted targets are

    OldS2 = (1,1,d,1,0),       SG = 1,
    OldS4 = (1,1,1,1,d,1,0),   SG = 1.

This applies the accepted restricted suffix theorem; it does not presume
arbitrary positive-nimber preservation by an OAE prefix.

The checker independently applied the local operation to each non-P
child and obtained these exact identities:

| Family/first operation(s) | Actual child | Actual reply | Exact SG-1 target |
|---|---|---|---|
| V2 M12/M23 | (1,2,d,1,0) | D2 | OldS2 |
| T2 M12/M23 | (1,1,0,1,1,d,1,0) | M23 | OldS4 |
| T56 D1 | (1,1,0,2,d,1,0) | D1, trim its leading zero | V2 |
| T56 M23 | (1,2,0,2,d,1,0) | M12 | F2 |
| T56 M34/M45 | (1,1,1,2,d,1,0) | D4 | OldS4 |

Every decremented coordinate is a fixed positive 1 or 2, and each merge
uses adjacent coordinates in the displayed child. The T2 local M23 merges
the second 1 with its following zero. No reply is a sequence disguised as
one move and no operation index is inherited incorrectly from its parent.

## Mex completeness and dependency direction

Assign rank 0 to OldS2/OldS4, rank 1 to V2/F2, and rank 2 to T2/T56.
Every displayed positive-value dependency strictly decreases rank.
Thus neither T2 nor T56 is used in proving its own support. There is no
circular assumption and no induction over unknown SG values.

For V2, seven options have value 0, and its sole remaining option has
the accepted SG-1 reply OldS2. Therefore no option has value 1, while
there is an option of value 0, so mex is 1. For F2 every option has
value 0, so its mex is also 1. These conclusions are established before
T56 uses V2/F2. For T2 and T56, all options outside their listed one or
three reply rows have value 0, and each reply row has an already proved
SG-1 option. Every option therefore avoids 1, and each family has at
least one zero option. Their mex is 1.

The independent check also verifies the precise two links back to H:

    H D2 = (1,0,1,0,1,1,d,1,1) --local D9--> T2,
    H M56 = (1,1,1,0,2,d,1,1)  --local D8--> T56.

Hence those two H children are not SG 1. This alone is not a complete
option proof about H and gives no original D4 exclusion from value 2.
The manuscript states this restriction correctly.

## Execution evidence and sealing

Actual reviewer execution records are preserved in `runs/` with the
exact command, frozen script source, script SHA-256, stdout, stderr, and
exit status. The fixed-commit reads also retain each underlying git
command, stderr, and exit status. Initial hash/read invocations are
recorded in `initial_read_records.json`; the initial full read output
is the byte-identical `terminal_input.md`.

The accepted-source capture and the symbolic checker each completed with
exit code 0 and empty stderr. There were no failed mathematical checker
executions before this seal. The checker output is evidence supporting
the manual reasoning above, not a substitute for that reasoning.

Prohibited methods were not used: no SG evaluator or SG recursion, no
game-tree expansion, no parameter sweep or parameter sample, and no old
executable/test/certificate/CI execution. The finite DFA seed is a base of
a stated symbolic identity, not empirical SG evidence. No author material
other than the one frozen mathematical text was read.

This report and its evidence are sealed by `TERMINAL_SHA256SUMS.txt` and
`TERMINAL_SHA256SUMS.sha256.txt` before the next mathematical handoff is
opened. Later checks may compare bytes to these sealed artifacts; they
must not retroactively change this review or treat an author report as
independent mathematical evidence.
