# Independent mathematical review: the Q M12 support

## Decision and exact objects

**ACCEPT** both frozen manuscripts for their stated domains, relative to the
accepted source checkpoint `e3bf7bd655826ed87601ad3cf81e2b456bc33f2b`.

| Frozen manuscript | SHA-256 |
|---|---|
| CRIM4_Q_M12_EVEN_TERMINAL_SUPPORT.md | `6047b19b2715336034040bc99fff6516266c0dcef9e43e03f6d9119320d025c3` |
| CRIM4_Q_SIX_LEFT_M12_ODD_SUPPORT.md | `888f2966b824ba75629cf66b0891e5b708a7f8407c1066cfff0d95af8ab8c6d7` |

Each hash was checked before its manuscript was read. The author checker and
author output files were not read or executed. The independent review combines
mathematical inspection of complete mex arguments and source domains with a
newly written and actually executed narrow symbolic program.

**P0: none found. P1: none found. P2: no mathematical correction required.**
The earlier inherited root HANDOFF publication gap was reviewed separately;
it is not a defect of either mathematical manuscript.

Accepted new scope:

* `G(2,1,2,c)=G(2,1,1,2,c)=1` for all even `c>=0`.
* `G(2,1,0,1,1,c)=1` for all even `c>=0`.
* `G(W_d)=1`, where `W_d=(2,1^4,d)`, for all odd `d>=3`.
* `T_d=(2,1^4,d,1)` has an actual option `W_d`, and therefore `G(T_d)!=1`.
* By the accepted first-merge equivalence, `L_d=(2,1^4,d,1,1)` has value 1
  for all odd `d>=3`. This is the original parent M12 child and excludes 2.

No exact value of T, no parent equality `X_d(6,2)=2`, no general Q equality,
and no staircase theorem is included in the acceptance.

## 1. Source boundary and absence of a cycle

The independently recomputed hashes of the eight main-manuscript source
files match the quoted fixed e3 identities. The source manuscripts were read
for the exact domains actually invoked:

| Input | Accepted source and actual substitution |
|---|---|
| A0=(2,1,0,1,1,0)=1 | SIX_LEFT_EVEN_BASE equation (2), the fixed helper A |
| C0=(2,1,1,2,0)=1 | Same equation (2), fixed helper D |
| V_c=(2,0,1,1,c)=1 | SIX_LEFT_EVEN_ROW equation (2), even c>=0; used only at c>=2 |
| R_c=(3,1,1,1,c)=1 | Same equation (2), even c>=0; used at c=d-1>=2 |
| Gcal_c=(2,1,1,1,0,c)=1 | SIX_LEFT_G_RESPONSE equation (1), even c>=0; used at d-1>=2 |
| Ycal_d=(2,2,1,0,d)=1 | SIX_LEFT_MIDDLE_ONE_SUPPORT equation (1), odd d>=3; used at unchanged d |
| P0=(2,1,1,1,1)>=3 | SIX_LEFT_TERMINAL_OBSTRUCTION Section 4, actual 0/1/2 witnesses |
| L_d=1 iff T_d!=1 | SIX_LEFT_V2_FIRST_MERGE_REDUCTION equation (1), odd d>=3 |

These inputs precede the new families. In particular the old V/R/G even
proofs exclude their odd predecessors by a reply to the smaller even parameter;
they do not assume the new W equality. The old first-merge theorem proves its
equivalence from a full sixteen-child table. Its obsolete sufficient candidate
I_d=1 is not a premise of that equivalence.

The dependency order is acyclic: old fixed inputs; M_even; C_even; independently
A_even using old V_even; W_odd using C_even and A_even; T's actual deletion;
then the old equivalence gives L. The only new inductions decrease the even
parameter by two. W_odd is established directly and has no W1 premise.

## 2. Complete move coverage and all-domain collisions

The independent program represents each coordinate as an affine integer
expression in h>=0. It uses c=2+2h and d=3+2h, generates only the explicitly
named one-step tables, and compares every operation to the manuscripts.
For every pair of rows it solves the affine equality constraints over the
entire integer domain; it does not substitute sample parameter values.

| Parent | Raw operations | Distinct outcomes | Complete collision description |
|---|---:|---:|---|
| M0=(2,1,2,0) | 7 | 6 | final merge equals final deletion |
| M_even, c>=2 | 8 | 8 | none |
| C_even, c>=2 | 10 | 10 | none |
| A_even, c>=2 | 11 | 10 | M23=M34 across the internal zero |
| W_odd, d>=3 | 12 | 12 | none |

All counts and every tuple match. There are no additional endpoint collisions
at c=2 or d=3. Trailing zero coordinates are retained, including every c=0
induction target. The parent first coordinates remain positive in these tables,
so no missed leading-zero normalization occurs.

The counts are coverage diagnostics, not estimates of proof strength.

## 3. Uniform P/N calculations

The adopted 17-state DFA's transition constants were independently transcribed
and compared to the literal AST data in the fixed source. That source program
was never imported or executed. All state calculations here concern only the
new named rows; no positive SG value is assigned from DFA rejection.

For a variable exponent 2h+b, the checker calculates the constant-prefix state,
the result after E^b, and the exact identity that the resulting state is fixed
by EE. It then reads the final N. This is an all-h argument, not evidence from
a finite parameter range.

All six fixed M0 children end at accepting state 2. In M_even and C_even,
each claimed variable P row has prefix state 5, remains at 5 after the positive
even E block, and ends at 2. Their odd predecessors use 2 --E--> 4, with EE
fixing 4, and end at rejecting state 8. C_even D1 has seed 12, is fixed by EE,
and ends at 9; it is excluded from value 1 by its actual M_even reply.

For A_even, the same seed identities certify the manuscript. Its M56 row
has prefix state 8 and E exponent 3+2h, which reaches the EE-fixed state 5
and then accepting state 2. The two non-P rows have final states 9 and 8
but use actual value-one replies, not inferred nimbers.

For W_odd, the complete final-state sequence in manuscript row order is:

```text
D1 D2 D3 D4 D5 D6 M12 M23 M34 M45 M56 drop
14  2  8  2  8  2   8   8   2   8   2    5
```

D1's seed 3 reaches EE-fixed state 11 after E^3 and ends at accepting 14.
The other printed prefix/least-exponent/fixed-point identities also match
the independent observations. Thus precisely six W rows are P uniformly.

## 4. Mex logic, induction boundaries, and literal replies

### M_even and C_even

M0 has a nonempty complete option set consisting entirely of P children,
so its mex is 1. For positive even c, every M child except the final-coordinate
predecessor is P. That predecessor can decrement its final positive c-1
once more to M_(c-2), which has value 1 by the strictly smaller even induction.
At c=2 the target is the actual retained-zero M0. Hence no child is 1 and
zero occurs, proving M_c=1.

C0 is the exact accepted fixed helper D. C_even D1 merges its first two 1s
to the already proved M_c. Its final-coordinate predecessor decrements to
C_(c-2), with C0 at c=2. Every other child is P. These are distinct legal
replies in the correct domains, and the complete mex gives C_c=1.

### A_even

A0 is exactly the accepted helper A. A_even D1 merges its first two 1s to
old V_c=1, available throughout even c>=2. Its final-coordinate predecessor
decrements to A_(c-2), including the exact A0 at c=2. The eight other distinct
children are P. Zero occurs and one is absent, so the induction proves A_c=1.

### W_odd

The six P children supply zero. The following five non-P children have the
literal value-one replies claimed in the manuscript:

| W child | One reply | Target's justified domain |
|---|---|---|
| D3=(2,1,0,1,1,d) | final decrement to A_(d-1) | new even A, d-1>=2 |
| D5=(2,1,1,1,0,d) | final decrement to Gcal_(d-1) | old even Gcal, d-1>=2 |
| M12=(3,1,1,1,d) | final decrement to R_(d-1) | old even R, d-1>=2 |
| M23=(2,2,1,1,d) | decrement local coordinate 4 to Ycal_d | old odd Ycal, unchanged d>=3 |
| M45=(2,1,1,2,d) | final decrement to C_(d-1) | new even C, d-1>=2 |

Each reply changes one legal coordinate. The remaining terminal child is
the fixed P0 with value at least 3, so it also avoids 1. Complete move coverage
therefore gives mex 1 for all odd d>=3, without evaluating a game tree or
assuming an exact value of any rejected-state child.

### Original M12

The literal deletion T_d -> W_d excludes 1 from T_d. The accepted equivalence
has the same odd d>=3 domain and consequently gives L_d=1. Merging the first
two 1s of X_d(6,2) produces L_d exactly. Thus original M12 is closed for all
odd d>=3, including d=3.

For odd d>=5 the remaining parent exclusions are exactly
`D3,D4,D5,D6,D8,M23,M34,M45`. At d=3, D7 additionally remains open because
the old D7 theorem needs even central parameter at least 4. The manuscripts
do not extend that theorem to c=2 and do not assert a value for the parent.

## 5. Actual execution, reproducibility, and limits

The program `review_m12_symbolic.py` ran once for this mathematical review.
Its real process exit code was 0, with empty stderr. No failed mathematical
execution preceded it. Earlier inherited-document diagnostic failures are
separately preserved in `INHERITED_AUDIT_REPORT.md` and are not merged into
this mathematical run.

Execution artifacts:

* `mathematical_review_v1.jsonl`: actual row-level identities and move results.
* `mathematical_review_v1.stderr.txt`: actual empty stderr.
* `mathematical_review_v1.exit.txt`: actual process return code.
* `mathematical_review_v1.execution.json`: actual command, UTC start/end,
  program hash, stdout hash, and stderr hash.

The checker accepts `--repo`, `--main-proof`, and `--aux-proof` paths. After
archiving it can be run from a checkout by passing that checkout and the exact
frozen manuscript copies; it has no dependence on the original workspace's
absolute paths. The historical executed command is retained unchanged.

The program verifies transcription, complete named one-step coverage,
unbounded affine collision exclusions, literal replies, DFA fixed-point
identities, frozen identities, and the scoped label update. The logical mex,
induction, and source-dependency review is recorded above. This is independent
model review of a symbolic proof, not a Lean formalization or human endorsement.
No SG evaluation/recursion, game-tree expansion, parameter sampling/sweep,
old test/certificate execution, or CI is part of this review.
