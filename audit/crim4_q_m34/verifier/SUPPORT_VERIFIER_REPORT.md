# M34 auxiliary supports: fresh-context independent verification

## Verdict and exact boundary

**APPROVE for the auxiliary claims below.** No P0 or P1 defect was found in
the frozen manuscript of SHA-256
`4d3af4d27a7f18ecbb632c6c2f7a086b8b71aaf1418ff1814d097e94d971bd25`.

For every odd integer `d >= 3`, the verified conclusions are

```
G(4,2,d,1,0)       = 1       [local R]
G(1,1,2,2,d,1,0)   = 1       [local Z]
G(1,3,1,1,d,0,1)   = 1       [local U]
G(1,0,2,1,1,d,1,0) = 1       [local V]
G(1,2,2,d,1,0)    != 1       [local T]
```

This verdict does **not** close the original M34 position
`L=(1,1,2,1,1,d,1,1)`. Only three specifically displayed L-child exclusions
are consequences of this note. It does not establish the original parent
`X_d(6,2)=2`, general Q exclusion, exact Q=3, or the staircase conjecture.

The verifier received the auxiliary mathematics and the fixed accepted
commit, not the author's checker, execution outputs, provenance, or a new
reviewer's conclusions. The independent computation did not use any such
material. This is a new verifier analysis, not an endorsement of an
author-provided PASS.

## Accepted source boundary

All accepted inputs were acquired by `git show` at commit
`9b1535a18da79a7b65d1c0bd6d3033e035957f87`; each source hash was checked before
its mathematical content was read. The four Markdown inputs were read
statically. The old Python program was never imported or executed: its AST
was used only to extract the `TRANSITIONS` and `ACCEPTING` data assignments.

| Accepted source under `research/` | SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
| `CRIM4_Q_FIRST_LEFT_MERGE.md` | `8b5e83a54f9a343a70f56cdedcabc22eb7d27a097023e1c886658c52ea764617` |
| `CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md` | `94e6abc2f8eb45f484538650b0eaca199c52bd30a403733b144112be6e479a8d` |

The accepted automaton is used only for zero/nonzero classification.
Rejecting states are never assigned an exact positive nimber. The accepting
set is exactly `{0,1,2,4,10,14,16}`.

### Positive contracts and endpoint challenge

| Contract | Exact target | Accepted statement and applicability |
|---|---|---|
| OldB2 | `(2,2,d,1,0)` | `CRIM4_Q_FIRST_LEFT_MERGE.md`, §2 equation (3), specifically `B2=(2,2)` followed by `Y_d=(d,1,0)`, odd `d>=3`. No general prefix claim is used. |
| OldS4 | `(1,1,1,1,d,1,0)` | `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, Theorem 3, exact OAE prefix `S4` and suffix `Y_d(1)=(d,1,0)`, odd `d>=3` and odd `n=1`. |
| OldH | `(3,1,1,d,0)` | `CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md`, §7.2, its explicit nine-operation/eight-child all-P proof, odd `d>=3`. This local accepted proof is independent of that older note's other unresolved interface discussion. |
| OldCor | `(4,1,1,d,0,0)` | `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, Corollary 1.1: canonical odd length, initial EEE and terminal NNN. Here length is `d+12`, the first increment is 4, and the final two zero increments guarantee the three final N letters. |

For OldS4 the top-to-bottom row lengths are `(4,3,2,1)` and the left-to-right
column heights are also `(4,3,2,1)`. Their odd-indexed entries are 4 and 2,
so the prefix is OAE under the accepted definition. It is exactly the
permitted suffix theorem, not a rule about arbitrary positive-value suffixes.

Every positive contract above retains the original parameter `d`. At `d=3`
the actual parameter is 3 and all hypotheses still hold. None of the four
support proofs invokes the older even-spike theorem requiring `c>=4` at
`c=2`. Rows containing `d-1`, `d+1`, or `d+2` are instead classified directly
by their own finite automaton identities. In particular the `d-1=2` endpoint
is included without a positive-value extrapolation.

## Method: complete moves, exact collisions, unbounded DFA identities

The checker was written independently from the accepted move definition:
decrement each positive increment; trim only resulting leading zeros;
merge each adjacent pair; drop the final increment. No recursive call to
the move generator occurs. The generator is called only on the four named
support parents. Eight specified child replies, the one T reply and the
three specified L applications are direct single-move applications.

Coordinates are exact affine pairs `(a,b)` representing `a*d+b`. Distinct
rows were compared by solving all coordinate equations over the rationals,
then intersecting any solution with the exact domain `d=3+2k`, `k>=0`.
Different tuple lengths cannot collide. Identical affine tuples are grouped
before this pair check. Thus the check is not a finite sample of d values.

| Family | Raw operations | Distinct children | P children | N children | Pair obligations |
|---|---:|---:|---:|---:|---:|
| R | 9 | 8 | 8 | 0 | 28 |
| Z | 13 | 12 | 9 | 3 | 66 |
| U | 13 | 12 | 8 | 4 | 66 |
| V | 14 | 12 | 11 | 1 | 66 |
| Total | 49 | 44 | 36 | 8 | 226 |

The sole identity groups are R `M45=drop`, Z `M67=drop`, U `M56=M67`, and
V `M12=M23` plus `M78=drop`. The 226 remaining pair obligations have no
solution in the allowed domain, including its endpoint d=3. All raw legal
operation labels occur exactly once in the manuscript's grouped tables.

For every distinct child, the verifier independently constructs its word
as `u E^(d+b) v` from the exact increment tuple. It computes
`q=delta(0,u)`, `r=delta(q,E^(3+b))`, verifies `delta(r,EE)=r`, and computes
`s=delta(r,v)`. Since every legal parameter is `d=3+2k`, that fixed-point
identity proves the claimed terminal state for every parameter in the
domain. All 44 independently recovered profiles agree with the manuscript;
the 17 named shared profiles also match. The finite seed exponents are
2, 3, 4 and 5. These are finite identities over accepted transition data,
not sampled game positions or SG computations.

## Complete independently reconstructed child lists

Each state below is the final state obtained by the exact identity above.
`P` means accepted and hence SG0. Every other row receives a specific SG1
reply in the next section; no exact SG is inferred for that N child.

### R = `(4,2,d,1,0)`

| Operation(s) | Child | DFA state |
|---|---|---:|
| D1 | `(3,2,d,1,0)` | 2, P |
| D2 | `(4,1,d,1,0)` | 2, P |
| D3 | `(4,2,d-1,1,0)` | 2, P |
| D4 | `(4,2,d,0,0)` | 2, P |
| M12 | `(6,d,1,0)` | 2, P |
| M23 | `(4,d+2,1,0)` | 2, P |
| M34 | `(4,2,d+1,0)` | 2, P |
| M45, drop | `(4,2,d,1)` | 2, P |

All eight options have value zero. The option-value set is exactly `{0}`;
its mex is 1. This proves the new support R before it is used in Z.

### Z = `(1,1,2,2,d,1,0)`

| Operation(s) | Child | DFA state |
|---|---|---:|
| D1 | `(1,2,2,d,1,0)` | 12, N |
| D2 | `(1,0,2,2,d,1,0)` | 2, P |
| D3 | `(1,1,1,2,d,1,0)` | 9, N |
| D4 | `(1,1,2,1,d,1,0)` | 2, P |
| D5 | `(1,1,2,2,d-1,1,0)` | 2, P |
| D6 | `(1,1,2,2,d,0,0)` | 2, P |
| M12 | `(2,2,2,d,1,0)` | 2, P |
| M23 | `(1,3,2,d,1,0)` | 9, N |
| M34 | `(1,1,4,d,1,0)` | 2, P |
| M45 | `(1,1,2,d+2,1,0)` | 2, P |
| M56 | `(1,1,2,2,d+1,0)` | 2, P |
| M67, drop | `(1,1,2,2,d,1)` | 2, P |

### U = `(1,3,1,1,d,0,1)`

| Operation(s) | Child | DFA state |
|---|---|---:|
| D1 | `(3,1,1,d,0,1)` | 5, N |
| D2 | `(1,2,1,1,d,0,1)` | 14, P |
| D3 | `(1,3,0,1,d,0,1)` | 14, P |
| D4 | `(1,3,1,0,d,0,1)` | 14, P |
| D5 | `(1,3,1,1,d-1,0,1)` | 14, P |
| D7 | `(1,3,1,1,d,0,0)` | 9, N |
| M12 | `(4,1,1,d,0,1)` | 8, N |
| M23 | `(1,4,1,d,0,1)` | 14, P |
| M34 | `(1,3,2,d,0,1)` | 14, P |
| M45 | `(1,3,1,d+1,0,1)` | 14, P |
| M56, M67 | `(1,3,1,1,d,1)` | 14, P |
| drop | `(1,3,1,1,d,0)` | 12, N |

### V = `(1,0,2,1,1,d,1,0)`

| Operation(s) | Child | DFA state |
|---|---|---:|
| D1 | `(2,1,1,d,1,0)` | 2, P |
| D3 | `(1,0,1,1,1,d,1,0)` | 2, P |
| D4 | `(1,0,2,0,1,d,1,0)` | 2, P |
| D5 | `(1,0,2,1,0,d,1,0)` | 2, P |
| D6 | `(1,0,2,1,1,d-1,1,0)` | 2, P |
| D7 | `(1,0,2,1,1,d,0,0)` | 2, P |
| M12, M23 | `(1,2,1,1,d,1,0)` | 9, N |
| M34 | `(1,0,3,1,d,1,0)` | 2, P |
| M45 | `(1,0,2,2,d,1,0)` | 2, P |
| M56 | `(1,0,2,1,d+1,1,0)` | 2, P |
| M67 | `(1,0,2,1,1,d+1,0)` | 2, P |
| M78, drop | `(1,0,2,1,1,d,1)` | 2, P |

V's D1 removes both newly leading zeros. In all other locations internal
and trailing zeros remain unless the indicated merge or final deletion
actually removes one. In particular the two equal merge operations next
to V's old internal zero are real row deletions, not a normalization rule.

## Every N-child reply and the local mex proof

Indices below are local to the displayed child, not inherited from its
parent. Every target is exactly the cited accepted tuple or the already
proved R. Each displayed operation has been applied symbolically and
matched coordinate by coordinate.

| Parent row | Actual child | Reply | Exact SG1 target | Contract |
|---|---|---|---|---|
| Z D1 | `(1,2,2,d,1,0)` | D1, leading trim | `(2,2,d,1,0)` | OldB2 |
| Z D3 | `(1,1,1,2,d,1,0)` | D4 | `(1,1,1,1,d,1,0)` | OldS4 |
| Z M23 | `(1,3,2,d,1,0)` | M12 | `(4,2,d,1,0)` | R, already proved |
| U D1 | `(3,1,1,d,0,1)` | drop | `(3,1,1,d,0)` | OldH |
| U D7 | `(1,3,1,1,d,0,0)` | M12 | `(4,1,1,d,0,0)` | OldCor |
| U M12 | `(4,1,1,d,0,1)` | D6 | `(4,1,1,d,0,0)` | OldCor |
| U drop | `(1,3,1,1,d,0)` | D1, leading trim | `(3,1,1,d,0)` | OldH |
| V M12=M23 | `(1,2,1,1,d,1,0)` | D2 | `(1,1,1,1,d,1,0)` | OldS4 |

The first row is independently also the full proof of T!=1. It goes from
T to the shorter accepted OldB2 tuple. No reversed move to the longer Z
tuple is used, and no exact value of T is asserted.

Every N child has an option of value 1, so its own value differs from 1 by
the definition of mex. The P children have value 0. Thus the complete
option set for Z, U and V contains 0 and excludes 1. Values greater than 1
need not be determined; the mex is exactly 1. This is complete for all
four supports because the entire legal move set, with duplicates removed
exactly over the domain, has been accounted for.

The dependency order is accepted facts -> R -> Z; U and V depend only on
accepted facts. T exclusion depends only on OldB2. There is no edge to
original L, its parent, the separate interface `(1,2,1,1,d,1)`, or any
unresolved original-parent row. There is no new induction in d.

## Three consequences for original L, without closing it

For `L=(1,1,2,1,1,d,1,1)`, all of the following operations are literal:

| First L operation | L child | Child's reply | Support |
|---|---|---|---|
| D2 | `(1,0,2,1,1,d,1,1)` | D8 | V |
| M23 | `(1,3,1,1,d,1,1)` | D6 | U |
| M45 | `(1,1,2,2,d,1,1)` | D7 | Z |

The U reply decrements the penultimate 1 at child coordinate 6; decrementing
the final 1 would give a different position. These three child values are
not 1. Remaining L children and the endpoint interface are separate
obligations and were not silently accepted here.

## Execution record, failure retention and severity

All verifier programs were hashed and made read-only before their first
execution. The recorder stores separate stdout, stderr and JSON metadata
for each attempt, including UTC start/end, elapsed duration, return code,
the source hash before and after execution, and output hashes. No failed
attempt was discarded.

| Run | Frozen source hash | Exit | Meaning |
|---|---|---:|---|
| `run_001_constants` | `51e720ecbda6e0088cf118a16def262e3a838f5152d4627f6eda94c49dfb7420` | 1 | First AST extractor rejected the `frozenset` syntax around ACCEPTING. It produced no data file or mathematical result; failure output is preserved. |
| `run_002_constants` | `614ecc976ce2f65a8945f111b9a9414aa22dd7da80565197ed8b0632e8f25783` | 0 | Revised extractor interprets only the single literal argument of that specific data wrapper. It executes no AST call and no old code. |
| `run_003_support` | `c908b4dbe52e74e1b3eb6ad94e4c6c8e6c092a670e50cc83ca3043f3e2f8429e` | 0 | Independent complete affine tables, all pair obligations, 44 DFA identities, eight N replies, exact T and specified L applications. |

The recorder's SHA-256 is
`4d9adc61f83acd8d06675cedebb704a88b0634dbdc2e9753a7a306cdd040d0e4`.
The extracted data JSON has SHA-256
`a0e23e1d9d6d0a5cbf9fbe2bd1733de6fd9dc65e13369b2f9683ccfd70052108`.

The initial AST parsing failure is a verifier-tool implementation error,
fully visible in the retained record. It is not a defect in the mathematical
manuscript and generated no false acceptance. There are no open P0/P1
mathematical findings for this scoped manuscript. Its stated refusal to
promote the auxiliary result to original M34 or the overall conjecture is
correct and is retained in this verdict.

The machine-readable `support_ledger_v1.json` records all 44 prefixes and
profiles, all 226 exact collision obligations, all eight reply tuples, and
the remaining explicit checks. The sealed manifest covers this report,
the exposure record, source snapshots, frozen verifier programs, that
ledger, and all three execution attempts.

No SG evaluator, recursive SG computation, game-tree expansion, numerical
parameter sampling or scanning, old mathematical program/test/certificate,
or CI job was executed. All repository files were left untouched.
