# Q: two value-one supports for the original-D3 terminal route

**Author mathematical manuscript. Independent review and fresh verification are separate.**
All old mathematical inputs are read from the fixed repository commit
`afde3ffa4f9a7a2ece4b8443ca409950665c5148`.

For every odd integer d>=3, define these complete local tuples:

\[
B_d=(2,0,1,1,1,d,0),\qquad
T_d=(2,0,1,1,1,d,1,0).
\]

The two results are

\[
\boxed{G(B_d)=G(T_d)=1\qquad(d\ge3\text{ odd}).}\tag{1}
\]

Their precise application is to the proposed terminal reply

\[
Y_d=(1,1,0,1,1,1,d,1,1)
\xrightarrow{D9}
R_d=(1,1,0,1,1,1,d,1,0)
\xrightarrow{M12} T_d.
\tag{2}
\]

Thus R has a proved one-valued option at its M12 row. The first arrow
does not yet close original D3: this manuscript proves no exact value
for R or Y, and does not assert R=2. Its complete proof scope consists
of the two B/T tables below, not any exploratory table for a different
candidate. All names in this manuscript refer only to their full tuples.

## 1. Exact mathematical inputs and domain

The legal operations from `CRIM4_COMPOSITION_GAME.md`, Sections 1-2,
are a positive-coordinate decrement, trimming only any newly leading
zeros; the merge of adjacent coordinates; and deletion of the final
coordinate. Internal and final zeros stay in the tuple unless an actual
listed operation removes them. Every reply index is local to its source.

The only classification input is the accepted 17-state P/N automaton:
initial state 0, transition columns E,N, and accepting states
`{0,1,2,4,10,14,16}`. Its transition rows are

```text
((1,0),(2,3),(4,5),(6,7),(2,8),(8,2),(9,10),(8,3),(5,5),
 (11,12),(1,13),(9,14),(15,9),(15,10),(16,12),(12,12),(14,9))
```

The old checker file supplies only the literal `TRANSITIONS` assignment
and the literal set inside `ACCEPTING`; none of its functions is imported
or executed. An accepting state proves value zero. A rejecting state
does not provide any exact positive value.

No old exact positive-value contract is needed. B is proved first by
its complete all-zero option table; T then uses the literal reply to B.
There is no induction, no assumed B1 or T1 base, and no dependency on R,
Y, the invalid A=2 route, or an original-parent equality. The actual
least central decrement is d-1=2 and is classified directly as zero.

## 2. Complete B table: every child is zero

B has five positive coordinates, six adjacent pairs and drop, hence
twelve raw operations. Its only duplicate groups are M12=M23 and
M67=drop, leaving ten distinct children.

| B operation(s) | Complete child | Exact value |
|---|---|---:|
| D1 | (1,0,1,1,1,d,0) | 0 |
| D3 | (2,0,0,1,1,d,0) | 0 |
| D4 | (2,0,1,0,1,d,0) | 0 |
| D5 | (2,0,1,1,0,d,0) | 0 |
| D6 | (2,0,1,1,1,d-1,0) | 0 |
| M12,M23 | (2,1,1,1,d,0) | 0 |
| M34 | (2,0,2,1,d,0) | 0 |
| M45 | (2,0,1,2,d,0) | 0 |
| M56 | (2,0,1,1,d+1,0) | 0 |
| M67,drop | (2,0,1,1,1,d) | 0 |

Section 4 supplies the whole-domain accepting-state identities for
every row, including the D1 child whose first increment is only 1 and
the final-zero deletion whose word no longer ends in NN. Neither is
omitted from the zero proof. Consequently the complete option-value
set is {0}, and its mex is 1. This proves G(B_d)=1 for every odd d>=3.

## 3. Complete T table and the single nonzero-child response

T has six positive coordinates, seven adjacent pairs and drop, hence
fourteen raw operations. Its only duplicate groups are M12=M23 and
M78=drop, leaving twelve distinct children.

| T operation(s) | Complete child | Exclusion of value one |
|---|---|---|
| D1 | (1,0,1,1,1,d,1,0) | Value 0 |
| D3 | (2,0,0,1,1,d,1,0) | Value 0 |
| D4 | (2,0,1,0,1,d,1,0) | Value 0 |
| D5 | (2,0,1,1,0,d,1,0) | Value 0 |
| D6 | (2,0,1,1,1,d-1,1,0) | Value 0 |
| D7 | (2,0,1,1,1,d,0,0) | Value 0 |
| M12,M23 | (2,1,1,1,d,1,0) | Value 0 |
| M34 | (2,0,2,1,d,1,0) | Value 0 |
| M45 | (2,0,1,2,d,1,0) | Value 0 |
| M56 | (2,0,1,1,d+1,1,0) | Value 0 |
| M67 | (2,0,1,1,1,d+1,0) | Value 0 |
| M78,drop | H_d=(2,0,1,1,1,d,1) | D7 reaches B_d=1 |

The last arrow is the actual single legal operation

\[
(2,0,1,1,1,d,1)\xrightarrow{D7}(2,0,1,1,1,d,0)=B_d.
\tag{3}
\]

The last coordinate of H is 1, so the move is legal and its resulting
final zero remains. Since H has an option of value one, H cannot itself
have value one. No exact value of H is asserted. All eleven other rows
are zero by Section 4. Thus a zero option exists and every option avoids
one; the complete mex is one. This proves G(T_d)=1 and completes (1).

## 4. Exact finite-state identities for the entire domain

Each row has canonical word u E^(d+b) v. Write d=3+2n, where n is an
arbitrary nonnegative integer. The tables record q=delta(0,u), the
least exponent e=3+b, r=delta(q,E^e), and final s=delta(r,v).
Every displayed r satisfies delta(r,EE)=r. Therefore the same s holds
for all n>=0, with no sampling of d. All s=2 rows are accepting.
The sole s=8 row of T is used only as a nonzero record and is handled
by the actual value-one reply (3).

### B profiles

| Operation(s) | u | q | e | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | ENNENENEN | 5 | 3 | 8 | NN | 2 |
| D3 | EENNNENEN | 5 | 3 | 8 | NN | 2 |
| D4 | EENNENNEN | 5 | 3 | 8 | NN | 2 |
| D5 | EENNENENN | 5 | 3 | 8 | NN | 2 |
| D6 | EENNENENEN | 8 | 2 | 8 | NN | 2 |
| M12,M23 | EENENENEN | 5 | 3 | 8 | NN | 2 |
| M34 | EENNEENEN | 5 | 3 | 8 | NN | 2 |
| M45 | EENNENEEN | 5 | 3 | 8 | NN | 2 |
| M56 | EENNENEN | 2 | 4 | 2 | NN | 2 |
| M67,drop | EENNENENEN | 8 | 3 | 5 | N | 2 |

### T profiles

| Operation(s) | u | q | e | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | ENNENENEN | 5 | 3 | 8 | NENN | 2 |
| D3 | EENNNENEN | 5 | 3 | 8 | NENN | 2 |
| D4 | EENNENNEN | 5 | 3 | 8 | NENN | 2 |
| D5 | EENNENENN | 5 | 3 | 8 | NENN | 2 |
| D6 | EENNENENEN | 8 | 2 | 8 | NENN | 2 |
| D7 | EENNENENEN | 8 | 3 | 5 | NNN | 2 |
| M12,M23 | EENENENEN | 5 | 3 | 8 | NENN | 2 |
| M34 | EENNEENEN | 5 | 3 | 8 | NENN | 2 |
| M45 | EENNENEEN | 5 | 3 | 8 | NENN | 2 |
| M56 | EENNENEN | 2 | 4 | 2 | NENN | 2 |
| M67 | EENNENENEN | 8 | 4 | 8 | NN | 2 |
| M78,drop | EENNENENEN | 8 | 3 | 5 | NEN | 8 |

## 5. Completeness, collisions and actual endpoint

The first coordinate is 2 in both parents; D1 changes it to 1, so
neither table involves leading-zero trimming. Neither coordinate 2
nor a final zero has a decrement. All remaining positive coordinates,
all adjacent pairs and drop appear in Sections 2-3.

Each displayed child is affine in d. Children of different lengths
cannot coincide. For equal lengths, equality is exactly the simultaneous
system (a_i-a'_i)d+(b_i-b'_i)=0 over every coordinate. Solving these
systems gives no odd integer d>=3 for any pair of different displayed
rows: 45 pairs in B and 66 in T. This proves that the listed duplicate
groups are exhaustive, including at d=3. The author ledger records the
equation outcome for every pair; it does not test finitely many d's.

The least central decrements use the actual exponent d-1=2. Their
seed state is already EE-fixed and their final state is 2. The value-one
reply from H uses the unchanged odd d>=3. Consequently no old theorem
is used outside its domain and no unproved parameter-1 value is needed.

## 6. Application and precise boundary of the advance

In (2), Y is the original parent's D3 child. R is its literal D9 option,
and R's M12 merges its first two ones into T. The value T=1 excludes
two from that specific R option, and supplies a one witness for R.
This is a genuine local result, separate from proving R=2. Other R
options must still be excluded from two before R can become a
value-two response that closes original D3. No value is assigned to
Y from this result and no original-parent row count is increased.

## 7. Author execution and replay boundary

The new author implementation `check_bt_supports.py` checks exactly
these two named one-layer tables, their exhaustive affine collision
systems, 22 least-seed/EE/suffix identities, the reply (3), and the two
orientation edges in (2). Its proof-object counts are:

| Object | Count |
|---|---:|
| Complete new tables / complete mex arguments | 2 / 2 |
| Raw operations | 26 |
| Rows summed within their tables | 22 |
| Full-domain affine row-pair comparisons | 111 |
| EE profiles | 22 |
| Support reply edges | 1 |
| Application/orientation edges | 2 |

There is no SG evaluator, recursive game tree, numerical parameter
sweep, execution of an old checker/certificate, or CI run. The numerical
state labels above are automaton states, not positive Grundy values.
The author program is only transcription evidence, not an independent
review or formalization.

The actual run was recorded in
`runs/20261201T013439.065248Z/` with a pre-execution program snapshot,
runner snapshot, exact argv, UTC times, exit code, stdout, stderr and
their hashes. It exited 0. Its normalized mathematical payload has
SHA-256 `2322b89fef558f605a48d76ce4eb3c560ea6085e13243d22d60a8d7ba18559cc`.
This semantic digest excludes file paths, timestamps and execution
metadata. It is not a digest of a path-dependent execution JSON and is
not itself a proof of independent replay agreement. Any Reviewer or
fresh Verifier must form their own mathematical judgment.

### Fixed source identities

| Path at the fixed pin | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/crim4_family_automaton_check.py | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |
