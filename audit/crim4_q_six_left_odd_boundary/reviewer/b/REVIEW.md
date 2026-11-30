# Independent Reviewer: odd B row and the D4 exclusion

## Verdict and bindings

**PASS for the frozen mathematical proof, relative to the accepted fixed
positive-SG theorem inputs. No blocking finding or citation correction was
identified.** This verdict covers Lambda_even, B_odd and the resulting D4
exclusion only. It does not cover the other five parent obligations.

The draft `CRIM4_Q_SIX_LEFT_D4_ODD_B.md` was hashed before reading:

- SHA-256: `754350906ad96d9d38f176ac2b0eaaabe920c1acf3d8937c4abfee8508ef43f8`
- Length: 9,810 bytes.
- Fixed accepted-source commit: `f03275461ca53370cce7fc7686566c8dbeb6a59d`.

This role did not read the author's checker or results, any unfrozen author
supplement, or the sibling Verifier's mathematical evidence. No repository
edit, external action, SG evaluator, SG recursion, game-tree expansion,
parameter sweep, old program/test/certificate execution or CI run occurred.

## Exact source boundary

The proposed target `(2,0,1,c_even)` was **not** previously available as an
exact SG-2 theorem. Fixed Four II.2 only used its merge to the SG-1 D row
to exclude value 1. The frozen draft recognizes that limitation and supplies
a new complete proof for Lambda_c rather than importing the stronger claim.

The other positive inputs were checked in the actual fixed Four text:

| Input used | Exact accepted domain |
|---|---|
| `G(2,0,c+1)=1` | Four I.2 / II (0.1), positive odd c+1; new use has c+1>=3 |
| `G(2,0,1)=1` | Four II.1, the displayed short analytic base |
| `G(1,0,1,1)=2` | Four II.2, P_c odd-positive formula includes c=1 |
| `G(1,1,0,1)=2` | Four II.2, explicit B-star proof with option values {0,1,3} |
| `G(A_d)=1` | Four II statement, positive odd d; new use d>=3 |
| `G(A_(d-1))=2` | Four II statement, positive even d-1; new use d-1>=2 |
| `G(Z_(d+1))=1` | Four II.2 (2.1), even argument >=2; new use d+1>=4 |

P1 and B-star are established exact symbolic values, not numerical table
lookups. The old proofs are independent of the new Lambda/B statements.
The existing Q Section 20 supplies the parent one-witness and the six-row
no-two ledger; it is not a premise for either new positive SG calculation.

## Lambda_even: complete direct mex

For every even c>=2, Lambda_c=(2,0,1,c) has seven operations and six distinct
children. The sole duplicate pair is M12=M23. Its D1,D3,D4 and merged
M12/M23 children are P. The other two distinct children are the fixed
positive-odd D row `(2,0,c+1)=1` and short drop `(2,0,1)=1`.

I independently checked the complete affine operation map, all collision
conditions and every declared finite-state identity. In particular the
central predecessor `(2,0,1,c-1)` is in DFA state 2 for the whole domain,
including the actual c=2 position `(2,0,1,1)`. Therefore the option values
are exactly 0 and 1, and the mex is 2.

This argument has no Lambda induction and no assumed value for an odd
Lambda family. It makes no Lambda0 call and does not rely on turning a
rejecting DFA state into a positive nimber.

## B_odd: complete ten-child proof

For B_d=(1,1,0,1,1,d), odd d>=3, the complete operation map contains eleven
operations and ten distinct children. Only M23=M34 duplicate. Exact affine
collision equations rule out any extra coincidence at d=3 or larger odd d.

The four P children are D2,D4,D5,M45, all in state 14. The two distinct
fixed SG-1 children are A_d from M23/M34 and Z_(d+1) from M56. The remaining
four children have the following literal single-move SG-2 replies:

| B child | Legal reply | Why its target is exactly 2 |
|---|---|---|
| D1 `(1,0,1,1,d)` | Delete d to `(1,0,1,1)` | Old P1 |
| D6 `(1,1,0,1,1,d-1)` | Merge local coordinates 2 and 3 to `(1^4,d-1)` | Old positive-even A row |
| M12 `(2,0,1,1,d)` | Merge local coordinates 4 and 5 to `(2,0,1,d+1)` | Newly proved Lambda_even |
| Drop `(1,1,0,1,1)` | Delete last 1 to `(1,1,0,1)` | Old B-star |

These replies exclude value 2 from each of those four children. Combined
with the four zeros and two ones, the complete option set has 0 and 1 but
not 2, proving G(B_d)=2. No value for B_(d-1) is assumed or computed.

At d=3, the variable target parameters are d-1=2 and d+1=4. All target
values are inside their proved domains. The odd A argument starts at 3;
the fixed P1 and B-star targets have their own accepted proofs. No call
requires parameter 0 or a source theorem restricted to odd parameters
at least 5. No extension to d=1 is claimed by this review.

## Consequence, remaining scope and dependencies

The child D4(d)=(1,1,1,0,1,1,d) legally decrements its first 1 and trims the
leading zero to B_d. Hence D4(d) cannot have value 2 for every odd d>=3.
At d=5 this removes exactly D4 from the fixed six-obligation parent ledger.
The remaining set after this proof alone is

**D5,D6,M12,M23,M34.**

The dependency order is fixed inputs -> Lambda_even -> B_odd -> D4
exclusion. There is no induction, circular use of the parent, or unresolved
positive-value premise. The existing SG-0 and SG-1 options of X5(6,0)
remain available, but this note does not establish its full no-two condition
or exact value. General Q and the staircase conclusion remain open.

## Executed independent checker

`check_odd_b.py` was written independently for these new claims. It binds the
frozen proof and fixed source blobs by hash. The old automaton file is parsed
only for its literal transition and accepting-set data, not imported or run.

The program constructs all immediate coordinate moves for the two named
families, checks leading-zero trimming, solves affine collision equations
over all integer h>=0, and checks each required reply literally. For the
DFA it parameterizes c=2+2h and d=3+2h and closes the exact finite EE orbit
starting from the actual prefix/base-exponent state. Every declared orbit
is the claimed fixed point. This covers all parameters; it is not a finite
parameter sample or an SG calculation.

The checker was actually executed once from `/tmp` with explicit repository,
proof and output paths on 2026-11-30 UTC. It exited 0. `execution.txt`
records the command, timestamps, stdout and empty stderr. The output records
69 diagnostic assertions; their count is bookkeeping, not proof strength.
The substantive finite-state and table evidence is in `observations.json`.
The exact source hashes are in `source_manifest.json`.

The checker verifies transcription, equality and finite-state claims.
The mathematical source reading and complete mex argument above establish
why the cited exact values apply. Old proofs were reused, not re-proved.
This is model role-separated review, not human peer review or formal
proof-assistant certification. A separate fresh-context Verifier and later
publication byte/diff binding remain independent protocol steps.
