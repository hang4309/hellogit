# Original M34: independent fresh-context mathematical verification

## 1. Verdict and the precise result

**APPROVE the scoped main mathematical manuscript.** No P0 or P1 defect was
found in the main manuscript whose SHA-256 is
`97e9566a142fbfbe0b6a63084ade6f4f23620addfff38b8cb3c9141b79632ff8`.

For every odd integer `d>=3`, the verified claims are

```
A_d = (1,2,1,1,d,1),       G(A_d)=1,
L_d = (1,1,2,1,1,d,1,1),   G(L_d)=1.
```

The literal original-parent move is

```
(1,1,1,1,1,1,d,1,1) --M34--> (1,1,2,1,1,d,1,1)=L_d.
```

Thus this original M34 child is excluded from value 2. This is the current
two-right-ones M34 tuple; it is not the older zero-right-boundary M34 tuple.
Only this one original-parent obligation is removed. The parent equality,
general Q exclusion, exact Q=3 and the staircase conclusion are not proved
or assumed.

The new supporting conclusions also checked in this pass are:

| Family | Exact tuple | Domain | Verified value |
|---|---|---|---:|
| H | `(4,1,c,0)` | even `c>=2` | 1 |
| H0 | `(4,1,0,0)` | actual fixed tuple | 1 by the exact accepted protected-end corollary |
| J | `(1,3,1,c,1)` | even `c>=0` | 1 |
| Eshort | `(3,1,1,c)` | even `c>=2` | 1 |
| B | `(2,2,d)` | odd `d>=1` | 1 |
| F | `(5,0,1)` | actual fixed tuple | 1 |
| P | `(3,2,d,1)` | odd `d>=1` | 1 |

The earlier independent support verdict for the exact Z/U/V tuples was
reused as a sealed dependency. Its mathematics was not rerun or reopened.

## 2. Independence and fixed inputs

The verifier received only the frozen main mathematics and the instruction
to continue its own previous auxiliary verification. It did not read the
main author's checker, checker output, provenance or a new Reviewer's
conclusion. The main manuscript's mathematical tables were treated as
claims to compare with independently generated legal moves. The verifier
wrote its own one-step, affine-equation, finite-state and contract checker.

All old sources were obtained by `git show` at the fixed accepted commit
`9b1535a18da79a7b65d1c0bd6d3033e035957f87`. The 13 source hashes in the
manuscript matched before those sources were inspected. The accepted
current Q ledger was separately bound to that same commit and hashed before
reading its current parent accounting. These old proofs were read statically.

| Source under `research/` | SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
| `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |
| `CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md` | `39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126` |
| `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `CRIM4_Q_FIVE_LEFT_ZERO_M45_SUPPORT.md` | `efbb3d31c5ada176213d2c65f53b73344b2cbe34c61ea1f6f4e44db640a584e4` |
| `CRIM4_Q_FIRST_LEFT_MERGE.md` | `8b5e83a54f9a343a70f56cdedcabc22eb7d27a097023e1c886658c52ea764617` |
| `CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md` | `94e6abc2f8eb45f484538650b0eaca199c52bd30a403733b144112be6e479a8d` |
| `CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md` | `1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973` |
| `CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md` | `0b17e2660d89c2273a60a7b4dcda1410dc9707442ef96568c3658e851c992583` |
| `CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md` | `48f1076cc5b0039f7f43799be9ffd748e30967f5743ca05295f28f015301f5ea` |
| `CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md` | `89f0e441bba2935dd9918ee396d9f893554895f968af07050fcbb0e32f3acc58` |
| `CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md`, current ledger §26.3 | `dfde2f687fef59ee8d46a16c017f90eafa68ec2dc4bd887b4b2a378d69935faf` |

The DFA data are reused from this verifier's earlier AST-only extraction,
with JSON hash
`a0e23e1d9d6d0a5cbf9fbe2bd1733de6fd9dc65e13369b2f9683ccfd70052108`.
No old Python program was imported or executed, and the extraction itself
was not rerun. Only the transition and accepting-set constants are used.
The accepting set is `{0,1,2,4,10,14,16}`. Rejection supplies no exact
positive nimber.

The earlier independent support report hash is
`35322647d39d08267d662fa5de92ebb3c6b2efcfeee40b464db76d16f09be53f`;
its manifest hash is
`70782a5fcdb6b50b3535602c7d1a159523ce9c8028231b3f43413a3ddbd5d6b9`.
Its entire original seal was checked for byte integrity and remains
unchanged. In the present proof the reused tuples are exactly

```
Z_d=(1,1,2,2,d,1,0),
U_d=(1,3,1,1,d,0,1),
V_d=(1,0,2,1,1,d,1,0),      odd d>=3, each of value 1.
```

## 3. Independent completeness and all-parameter verification

The independently written checker derives every legal positive-coordinate
decrement, every adjacent merge and final deletion from each explicitly
named parent. It trims only resulting leading zero increments. Internal
and trailing zeros remain unless the stated operation removes them.

Every coordinate is represented as an exact affine pair. For each pair
of distinct affine rows the checker solves the simultaneous coordinate
equalities, rejects different tuple lengths, and intersects any candidate
root with the full parity/lower-bound domain. Consequently the deduplication
includes endpoint collisions, rather than assuming a generic large
parameter. Identical affine tuples are grouped before these pair checks.

| Complete table | Domain | Raw operations | Distinct children | P | N | Pair obligations |
|---|---|---:|---:|---:|---:|---:|
| H | even `c>=2` | 7 | 6 | 6 | 0 | 15 |
| J0 | fixed | 9 | 8 | 4 | 4 | 28 |
| J | even `c>=2` | 10 | 10 | 5 | 5 | 45 |
| Eshort | even `c>=2` | 8 | 8 | 6 | 2 | 28 |
| B | odd `d>=1` | 6 | 6 | 1 | 5 | 15 |
| F | fixed | 5 | 4 | 2 | 2 | 6 |
| P | odd `d>=1` | 8 | 8 | 4 | 4 | 28 |
| A | odd `d>=3` | 12 | 12 | 4 | 8 | 66 |
| L | odd `d>=3` | 16 | 16 | 6 | 10 | 120 |
| Nine-table total | exact stated domains | 81 | 78 | 38 | 40 | 351 |
| Actual P1 base, separately expanded | fixed `(3,2,1,1)` | 8 | 8 | 4 | 4 | 28 |

All 379 pair obligations, including the actual P1 base, were checked.
The P1 expansion is the required actual induction base, not a sample used
to infer the variable theorem. The only duplicate groups in the nine main
tables are H `M34=drop`, J0 `M34=M45`, and F `M12=M23`. There is no
additional collision anywhere in the specified domains.

For a variable child the independent checker reads its prefix from the
actual tuple, computes the state after the least admitted E exponent,
verifies that two additional E letters fix that state, and then reads the
exact remaining tail. Thus `t=t0+2k` is covered for every integer `k>=0`.
There are 64 variable child profiles in the nine tables; all satisfy the
necessary EE identity. All 57 explicitly tabulated manuscript profiles
match, and Eshort's seven variable children are classified independently.
Fixed children are read as literal finite words. The eight J0 words also
match the manuscript verbatim as mathematical data.

No numerical parameter sequence is scanned, and no descendant tree is
generated. The only extra moves beyond the named complete tables are the
specified literal replies and the one original-parent M34 move. The
checker performs no SG evaluator or recursive mex calculation.

## 4. Exact accepted contracts and challenged boundaries

The source identities below were checked against their actual accepted
statements, not inferred from a family name. In the following table t is
the parameter actually substituted into the source contract.

| Exact target/value | Required source domain | Exact accepted location or application |
|---|---|---|
| `(3,1,0)=1`, `(5,1,0)=1` | first parameter 3 or 5 odd, tail length 1 odd | Old Lemma 2 |
| `(4,0,1)=2`, `(4,1,0,1)=2` | first parameter 4>=3, k=1, q=0 or 1, 4+1 odd | Old Theorem 4 |
| `(1,3,t,0)=3` | positive odd t, including 1 | Four III.3 corrected V formula |
| `(3,1,t)=1` | even t>=2, including 2 | Four III.4 |
| `(1,2,t)=2` | positive odd t | Four III.3 equation (3.1) |
| `(1,2,t)=1` | nonnegative even t, including actual t=0 | Four III.3 equation (3.1), explicit `Y0=(1,2,0)=1` |
| `(1,1,t)=1`, `(2,t)=3` | positive odd t | S2 §2.2 |
| `(4,t)=3` | positive odd t | Four I.3, explicit elementary two-row assertion |
| `(t,1)=0`, `(t,0)=2` | positive odd t | S2 §2.1, used at t=5 |
| `G(3,t,0)=G(5,t,0)=1` | odd t>=3 | Five-left zero M45 support §2 equation (3) |
| `(1,1,1,t,1)=1` | positive odd t | Three-left interface equation (1) |
| `(3,1,0,t,1)=1` | odd t>=3 | D6 odd support §4.3, Wp |
| `(3,1,1,t,0)=1` | odd t>=3 | Six-left first merge §7.2, its explicit local all-P proof |
| `(1,1,1,1,t)=1` | positive odd t | Four Part II |
| `(1,1,2,1,0,t,1,0)=1` | odd t>=3 | D6 terminal supports §10, T4 |
| `(1,1,2,1,1,t,0,0)=1` | odd t>=3 | D8 support §5, U, explicitly in this domain |
| `(2,2,1,1,t,1,0)=1` | odd t>=3, fixed prefix `(2,2,1,1)` | Six-left first merge §2 equation (3), P3 only |
| `(1,1,1,1,1,t,1)=1` | even t>=4 | Five-left even interface equation (1), used only at t=d+1 |

The title of the older D8 note restricts its main K theorem to odd d>=5;
the exact U support actually called here is separately proved for all odd
d>=3 in §5. Using this U at d=3 therefore does not extrapolate the older K
theorem. This domain distinction was checked explicitly.

The OAE-prefix application is also exact. The prefix `(1,1,3,1)` has rows
`(6,5,2,1)` from the top and columns `(4,3,2,2,2,1)` from the left. All
odd-indexed entries are even, and its literal word factors as
`ENEN | EE | ENEN`. Old Theorem 3 is applied only with the suffix
`Y_d(1)=(d,1,0)`, odd d>=3 and odd tail length n=1. It gives exactly
`(1,1,3,1,d,1,0)=1`. No arbitrary positive-value OAE preservation principle
is assumed.

The source calls with t=0, t=1, t=2 and t=4 are materially different and
were kept separate. In particular J2 uses the newly proved H2 and J0;
P1 uses the actual F base and Y5; and the five-left even-interface theorem
is used at t=d+1>=4. No c>=4 theorem is invoked at c=2.

## 5. H, the actual J0 base, and the full even J induction

For even c>=2 the complete H children are

```
D1 (3,1,c,0)       D2 (4,0,c,0)       D3 (4,1,c-1,0)
M12 (5,c,0)        M23 (4,c+1,0)      M34=drop (4,1,c).
```

All six have final state 2, uniformly by their own seed/EE identities.
The option-value set is `{0}`, so H has value 1. At c=0 the separate
actual tuple H0=(4,1,0,0) has length 9, at least EEE initially and NNN
terminally, so Old Corollary 1.1 gives value 1 directly. The H2 proof
does not depend on a c>=4 source.

The actual J0=(1,3,1,0,1) base has these complete distinct children:

| Operation(s) | Child | Reason it is not 1 |
|---|---|---|
| D1 | `(3,1,0,1)` | drop -> `(3,1,0)=1` |
| D2 | `(1,2,1,0,1)` | P, state 14 |
| D3 | `(1,3,0,0,1)` | P, state 14 |
| D5 | `(1,3,1,0,0)` | M12 -> H0=1 |
| M12 | `(4,1,0,1)` | exact 2 by Old Theorem 4 |
| M23 | `(1,4,0,1)` | P, state 14 |
| M34=M45 | `(1,3,1,1)` | P, state 14 |
| drop | `(1,3,1,0)` | exact 3 by Four V at t=1 |

The actual zero at coordinate 4 is retained. There is no D4 operation in
this base. Its two adjacent merges are the sole duplicate. Zero occurs and
one is absent, proving J0=1 without an assumed numerical base value.

For even c>=2 the complete ten-child J table is:

| Operation | Child | Exclusion of 1 |
|---|---|---|
| D1 | `(3,1,c,1)` | drop -> accepted `(3,1,c)=1` |
| D2 | `(1,2,1,c,1)` | P, state 14 |
| D3 | `(1,3,0,c,1)` | P, state 14 |
| D4 | `(1,3,1,c-1,1)` | D4 -> J_(c-2)=1 by strict induction |
| D5 | `(1,3,1,c,0)` | M12 -> H_c=1 |
| M12 | `(4,1,c,1)` | D4 -> H_c=1 |
| M23 | `(1,4,c,1)` | P, state 14 |
| M34 | `(1,3,c+1,1)` | P, state 14 |
| M45 | `(1,3,1,c+1)` | P, state 14 |
| drop | `(1,3,1,c)` | D1 and trim -> accepted `(3,1,c)=1` |

In the only induction edge the child's coordinate c-1 is at least 1,
so the reply is legal. Its target is exactly `(1,3,1,c-2,1)` with even
c-2>=0. The rank c/2 decreases by exactly one. At c=2 the target is
the actual J0 tuple, including its internal zero. The complete table has
five zeros and no value-one child, completing induction for every even
c>=0. There is no dependency from H or J0 back to J.

## 6. Eshort and the B/F/P chain with its actual P1 base

### Eshort

For even c>=2, Eshort=(3,1,1,c) has exactly these eight children:

| Operation | Child | Exclusion of 1 |
|---|---|---|
| D1 | `(2,1,1,c)` | P, state 2 |
| D2 | `(3,0,1,c)` | P, state 2 |
| D3 | `(3,1,0,c)` | P, state 2 |
| D4 | `(3,1,1,c-1)` | P, state 2 |
| M12 | `(4,1,c)` | P, state 2 |
| M23 | `(3,2,c)` | P, state 2 |
| M34 | `(3,1,c+1)` | D3 -> accepted `(3,1,c)=1` |
| drop | `(3,1,1)` | D3 -> `(3,1,0)=1` |

All c>=2 endpoints and the fixed drop child are included. Six zero options
and the two actual replies give mex 1. In A its use is at c=d+1>=4, inside
this proved domain.

### B and F

For all odd d>=1, the six B=(2,2,d) children are:

| Operation | Child | Exclusion of 1 |
|---|---|---|
| D1 | `(1,2,d)` | exact 2 by Four III.3 |
| D2 | `(2,1,d)` | D1 -> `(1,1,d)=1` by S2 |
| D3 | `(2,2,d-1)` | D1 -> `(1,2,d-1)=1`, including actual d-1=0 |
| M12 | `(4,d)` | exact 3 by Four I.3 |
| M23 | `(2,d+2)` | exact 3 by S2 |
| drop | `(2,2)` | P, state 2 |

The final row supplies zero, and all others avoid one. B1 is included in
this direct whole-domain argument. No larger candidate is assumed.

The actual F=(5,0,1) children are D1 `(4,0,1)=2`, D3 `(5,0,0)=0`,
M12=M23 `(5,1)=0`, and drop `(5,0)=2`. Thus its exact option-value set
is `{0,2}`, and F=1. The middle zero has no decrement and the two merges
are the only duplicate.

### Actual P1 and the strict odd induction

The verifier separately reconstructs the actual base P1=(3,2,1,1):

| Operation | Actual child | Exclusion of 1 |
|---|---|---|
| D1 | `(2,2,1,1)` | P, state 2 |
| D2 | `(3,1,1,1)` | P, state 2 |
| D3 | `(3,2,0,1)` | M12 -> F=(5,0,1)=1 |
| D4 | `(3,2,1,0)` | P, state 2 |
| M12 | `(5,1,1)` | D3 -> `(5,1,0)=Y5(1)=1` |
| M23 | `(3,3,1)` | D3 -> `(3,3,0)=1` by Bare at t=3 |
| M34 | `(3,2,2)` | P, state 2 |
| drop | `(3,2,1)` | D1 -> B1=(2,2,1)=1 |

This actual base has eight distinct children, including the displayed
internal-zero child. It proves P1=1 by complete mex. It is not inferred
from an old theorem at a nonpositive odd parameter.

For the whole odd domain d>=1 the P=(3,2,d,1) table is:

| Operation | Child | Exclusion of 1 |
|---|---|---|
| D1 | `(2,2,d,1)` | P, state 2 |
| D2 | `(3,1,d,1)` | P, state 2 |
| D3 | `(3,2,d-1,1)` | d=1: M12 -> F; odd d>=3: D3 -> P_(d-2) |
| D4 | `(3,2,d,0)` | P, state 2 |
| M12 | `(5,d,1)` | D3 -> `(5,d,0)=1`; d=1 uses Old Y5, odd d>=3 uses Bare |
| M23 | `(3,d+2,1)` | D3 -> `(3,d+2,0)=1`, with odd d+2>=3 |
| M34 | `(3,2,d+1)` | P, state 2 |
| drop | `(3,2,d)` | D1 -> B_d=1 |

In the induction step d>=3, the D3 child's coordinate d-1 is at least 2
and can legally decrement. The target is exactly `(3,2,d-2,1)` with odd
d-2>=1. The rank `(d-1)/2` decreases by exactly one, with P3 reaching the
actual P1. The d=1 case and odd d>=3 case exhaust the domain. In particular
the Bare theorem, whose lower bound is 3, is never called at t=1: the
M12 base target is separately covered by Old Lemma 2.

## 7. Complete interface A mex

For odd d>=3 the twelve legal operations of A=(1,2,1,1,d,1) give twelve
different children throughout the full domain:

| Operation | Child | State | Exclusion of 1 |
|---|---|---:|---|
| D1 | `(2,1,1,d,1)` | 5 | D1 -> accepted `(1,1,1,d,1)=1` |
| D2 | `(1,1,1,1,d,1)` | 2 | SG0 |
| D3 | `(1,2,0,1,d,1)` | 14 | SG0 |
| D4 | `(1,2,1,0,d,1)` | 9 | M12 -> D6 Wp `(3,1,0,d,1)=1` |
| D5 | `(1,2,1,1,d-1,1)` | 14 | SG0 |
| D6 | `(1,2,1,1,d,0)` | 9 | M12 -> accepted `(3,1,1,d,0)=1` |
| M12 | `(3,1,1,d,1)` | 8 | D5 -> accepted `(3,1,1,d,0)=1` |
| M23 | `(1,3,1,d,1)` | 9 | D4 -> J_(d-1)=1 |
| M34 | `(1,2,2,d,1)` | 9 | M12 -> P_d=1 |
| M45 | `(1,2,1,d+1,1)` | 14 | SG0 |
| M56 | `(1,2,1,1,d+1)` | 9 | M12 -> Eshort_(d+1)=1 |
| drop | `(1,2,1,1,d)` | 12 | D2 -> accepted `(1,1,1,1,d)=1` |

Every reply index is local to the displayed child. Four options are zero
and the other eight have actual value-one options. Therefore all twelve
avoid value one and zero occurs, proving G(A_d)=1. There is no inference
that all eight non-P children have the same positive value.

At d=3 the three newly required reply chains are J2 with its actual J0
base, P3 with its actual P1 base, and Eshort4. Every old odd call remains
in its accepted domain. No value of A is used by its supports.

## 8. Complete original L mex

For odd d>=3 the complete sixteen-child table of
L=(1,1,2,1,1,d,1,1) is:

| Operation | Child | State | Exclusion of 1 |
|---|---|---:|---|
| D1 | `(1,2,1,1,d,1,1)` | 12 | drop -> A_d=1 |
| D2 | `(1,0,2,1,1,d,1,1)` | 8 | D8 -> sealed V_d=1 |
| D3 | `(1,1,1,1,1,d,1,1)` | 14 | SG0 |
| D4 | `(1,1,2,0,1,d,1,1)` | 2 | SG0 |
| D5 | `(1,1,2,1,0,d,1,1)` | 8 | D8 -> accepted D6 T4 `(1,1,2,1,0,d,1,0)=1` |
| D6 | `(1,1,2,1,1,d-1,1,1)` | 2 | SG0 |
| D7 | `(1,1,2,1,1,d,0,1)` | 8 | D8 -> accepted D8 U `(1,1,2,1,1,d,0,0)=1` |
| D8 | `(1,1,2,1,1,d,1,0)` | 2 | SG0 |
| M12 | `(2,2,1,1,d,1,1)` | 8 | D7 -> accepted fixed-prefix `(2,2,1,1,d,1,0)=1` |
| M23 | `(1,3,1,1,d,1,1)` | 9 | D6 -> sealed U_d=1 |
| M34 | `(1,1,3,1,d,1,1)` | 8 | D7 -> exact OAE target `(1,1,3,1,d,1,0)=1` |
| M45 | `(1,1,2,2,d,1,1)` | 8 | D7 -> sealed Z_d=1 |
| M56 | `(1,1,2,1,d+1,1,1)` | 2 | SG0 |
| M67 | `(1,1,2,1,1,d+1,1)` | 8 | D3 -> accepted `(1,1,1,1,1,d+1,1)=1`, even d+1>=4 |
| M78 | `(1,1,2,1,1,d,2)` | 2 | SG0 |
| drop | `(1,1,2,1,1,d,1)` | 5 | D1 and trim -> A_d=1 |

The six SG0 rows are D3,D4,D6,D8,M56,M78. Each of the other ten rows has
the stated literal SG1 reply. In particular the M23 reply decrements the
penultimate 1 at coordinate 6, not the final 1. The two endpoint replies
both reach the already proved exact A tuple by different legal moves.

All 120 distinct-row comparisons have no allowed collision, including at
d=3. Hence the complete option set contains zero and excludes one, so
G(L_d)=1. The accepting/rejecting DFA information is never used to assign
an exact positive value to a child.

## 9. Well-foundedness and exact parent-accounting consequence

The dependency order checked is:

1. Fixed accepted contracts and the independently sealed auxiliary Z/U/V
   verdict.
2. H0 and the full H theorem, then the actual J0 base and the even J
   induction with strict rank c/2.
3. Eshort, B and F; then the actual P1 base and the odd P induction with
   strict rank `(d-1)/2`.
4. The complete A mex.
5. The complete L mex, using A, the exact old targets, the OAE application
   and the independently proved terminal supports.
6. Only the original parent's M34 exclusion from SG2.

The only self-family dependencies strictly decrease their nonnegative
integer rank. All other new calls point to an already established family.
There is no circular dependency through A, L, the original parent, or an
unresolved original-parent row. The former auxiliary R used by Z is part
of the separate sealed proof and does not call any present family.

The fixed accepted parent ledger §26.3 has six remaining rows for odd
d>=5. Removing M34 alone gives:

| Domain | Before this proof | After this proof |
|---|---|---|
| odd d>=5, including d=5 | `D3,D4,D5,M23,M34,M45` | `D3,D4,D5,M23,M45` |
| d=3 | the preceding six plus original D7 | `D3,D4,D5,D7,M23,M45` |

Equivalently the accepted closed-row count rises from 12 to 13 for odd
d>=5, and from 11 to 12 at d=3. The d=3 original D7 remains
`(1,1,1,1,1,1,2,1,1)`, and it is not any of the present terminal-zero
supports. No other row is removed and no parent equality follows yet.

## 10. Execution, retained evidence and limitations

The main verifier source and recorder were hashed and made read-only
before execution. The main checker was executed **once**, with no failure
or rerun. Its actual result was exit code 0. The transcript contains the
complete per-row observed operations, states and exact certificates, not
only a bare PASS.

| Field | Recorded value |
|---|---|
| Run | `run_001_main` |
| Start UTC | `2026-11-30T12:15:09.277692+00:00` |
| End UTC | `2026-11-30T12:15:09.356086+00:00` |
| Duration | `0.07837856200058013` seconds |
| Exit code | 0 |
| Main checker source SHA-256 before and after | `0e94f8035093e05ef3081902475b7a3433105acd6fab20ccef529c86810d5c17` |
| Recorder SHA-256 | `b1447a78b91065561afbb4dc1b1afcd6876b70a93d2d54baa9fe9f4583403592` |
| Raw stdout SHA-256 | `8bbd38b26ad4fdeef7ea8930f83706b3d13134ec799213c052b165dddf0a1c72` |
| Raw stderr SHA-256 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (empty) |

The machine ledger records 47 exact contract invocations, all complete
tables, all affine collision decisions, all finite DFA profiles, the two
actual induction endpoints, and the scope-limited parent accounting. These
numbers are counts of explicit symbolic obligations, not finite parameter
trials, hidden-test scores, or evidence of an SG sweep.

The earlier failed AST-extractor attempt remains in the unchanged separate
support seal. Nothing from that earlier execution history was deleted or
rewritten. The present main proof needs no new constant-extractor execution.

This is independent model verification of symbolic mathematics with a
narrow verifier, conditional on the explicitly fixed accepted input
theorems. It is not Lean formalization. No SG evaluator, recursion, game
tree, parameter scan, old mathematical program/test/certificate or CI
execution was used. The repository was not edited and nothing was
published or sent by this verifier. A later publication check must be a
separate byte/scope binding step, without rerunning this mathematics.
