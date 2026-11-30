# Independent review: even K closes two local O exclusions

## Verdict

**Approve the frozen theorem `G(K_c)=2` for every even c>=4 and
its two actual local O exclusions. P0: none. P1: none.**

The seven direct exact results are E=2, T=2, F=2, J=2, N=2,
M=1 and K=2, all on the manuscript's even c>=4 domain. The four
three-option lower bounds are valid. The actual single-step replies
then establish that O's local D6 child U and local M78 child V78
both avoid two, for every odd d>=3.

The noncentral O residual list therefore truly decreases from eight
to six:

**D2, D8, M12, M23, M67, M89.**

**P2, acknowledged scope limitation:** at an arbitrary fixed d the
separate central condition remains. At d=3 it is covered by the accepted
actual O1=2 base; at larger d its smaller-O reply requires that smaller
O equality to have been proved. O=2 and original D4 are not established.
The original-parent counts remain 13/18 for odd d>=5 and 12/18 at d=3.
The draft accurately states these limitations and makes no c=2 claim.

This is an independent Reviewer judgment, relative to the pinned old
theorems and the separately reviewed odd-K companion. It is not a
separate fresh-context verification judgment or a formal proof certificate.

## Frozen identity and source acceptance

The manuscript was hash-verified before reading:

`draft_od6_even/CRIM4_Q_O_EVEN_GAP_REPLY.md`

SHA-256:
`c62f4451e8ac4c433fd30b945264b3b877ffc04c55fd32c23f17a481606dcd15`.

Repository HEAD was
`72d33fcc7e748547fafff40c010b604be76cd7a2`.
All nine stated source files matched that commit byte-for-byte and
matched the draft's source hashes. Three additional pinned sources
were checked for the already accepted short-K support status and
the exact O/original-parent frontier.

The companion is exactly the odd-K manuscript with SHA-256
`55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c`.
It had already been independently reconstructed and approved in
`REVIEW.md`, before being used here. Only its even support
`G(3,0,0,0,c,0)=1` and odd family
`G(1,2,0,0,0,t,1)=2` are imported. Its proofs do not depend on
the new even K theorem. The other new obstruction manuscripts are
not premises of this proof.

The short-K source preserves an author-draft header. This is not an
unaccepted hidden premise: the pinned
`audit/CRIM4_Q_O_D3_RECOVERY_REVIEW.md` explicitly records independent
review and separate verification of that frozen file, including its
positive supports and actual endpoints. Its accepted V ranges are
even c>=2 and odd t>=3; V1 is only known at least three.

## Independent executed evidence

The independently written script did not read author code or observations.
It imports no repository code and extracts only literal DFA data by AST.
No SG solver, recursive game tree, parameter sweep, old checker or
certificate, or CI was run. No repository, manuscript or remote mutation
was made, and no repair draft was written.

The actual explicit-argument command was:

```sh
python /workspace/scratch/41e6a1a96562/reviewer_od6/even_reply_review.py --repo /workspace/scratch/41e6a1a96562/open-math-research --manuscript /workspace/scratch/41e6a1a96562/draft_od6_even/CRIM4_Q_O_EVEN_GAP_REPLY.md --companion /workspace/scratch/41e6a1a96562/draft_od6/CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md --output-dir /workspace/scratch/41e6a1a96562/reviewer_od6
```

Observed exit code: **0**.

| Complete family | Raw operations | Distinct rows | All affine pair comparisons |
|---|---:|---:|---:|
| E | 10 | 6 | 15 |
| T | 7 | 6 | 15 |
| F | 7 | 4 | 6 |
| J | 10 | 8 | 28 |
| N | 10 | 6 | 15 |
| M | 11 | 8 | 28 |
| K | 13 | 10 | 45 |
| **Total** | **68** | **48** | **152** |

The three legal composition rules independently generated every raw
operation, full resulting tuple and duplicate group. All matched the
frozen tables. Each pair of distinct rows was compared through exact
simultaneous affine coordinate equations and intersection with even
c>=4. All 152 intersections were empty, including at c=4.

The independent canonical-word constructor verified **46** variable
seed/EE/suffix profiles and **two** literal fixed words in the complete
tables. It also verified the four lower-bound zero profiles. For each
variable row the seed was c=4, the EE run state was a genuine fixed
point, and the suffix state matched. Thus the identities cover every
c=4+2n; they are not a finite parameter sweep. Rejecting states did
not supply exact positive values.

## Four lower bounds are genuine, local and sufficient

Each source below has three independently checked one-step options
of exact values zero, one and two. Consequently its value is at least
three. The proof needs no exact assignment or complete table for these
four source tuples.

| Source | Value-zero edge | Value-one edge | Value-two edge |
|---|---|---|---|
| AJ = `(2,1,0,0,c+1)` | D5 to the DFA-P even row | D1 to C-row(c+1) | M12 to `(3,0,0,c+1)` |
| AN = `(1,1,0,0,0,c,0)` | M12 to the DFA-P even rectangle | D2 to R4(c) | D1 with trim to R3(c) |
| BN = `(1,2,0,0,0,c)` | D6 to the DFA-P odd predecessor | D2 to even short L(c) | D1 with trim to even short R(c) |
| AK = `(1,1,1,0,0,0,c+1)` | D7 to the DFA-P even row | M12 to Short V(c+1) | D1 with trim to Old L(c+1) |

All **12** edges were generated afresh. Each zero has its own verified
DFA profile. Every odd c+1 parameter is at least five. These lower
bounds use only old contracts, so they precede the new J/N/K conclusions
without a cycle.

## Direct mex chain and all replies

E has zero children and the even short L child of value one. Its
only remaining central child makes M12 to Old L(c-1)=2, so every
child avoids two and E=2.

T has exact option set `{0,1}`: N-row and Old T(c-1) supply one,
and the remaining rows are zero. The old odd T call has c-1>=3.
F likewise has exact set `{0,1}`, with R2(c)=1 and three P rows.
Neither proof requires c=2 or an induction on the new family.

J has a P drop, one-valued Wj(c-1) and Ej(c), four legal value-two
replies for the other ordinary rows, and the AJ>=3 child. Its
complete mex is two. The value-two replies are to C-row(c), even
short R(c), `(3,0,0,c+1)`, and the already proved new T(c).

N has a P D1 child and the companion C1 child of value one. The
AN and BN children are at least three. Its central child replies
to the old odd terminal rectangle K(c-1)=2; its zero-merge child
replies to new F(c)=2. Thus N=2.

M has zero children, the companion's odd M(c-1)=2, and new N(c)=2.
Its other four row groups have actual one-step replies to value-one
F3(c), C1(c), EvenL(c), or even short L(c). Hence every child
avoids one and M=1. The c-1 companion call is an already proved odd
theorem, not an assumed parity recurrence for new M. EvenL's actual
lower bound c>=4 is preserved.

K has two zero rows, D1 and drop, and its M23 child is the new
M(c)=1. Its M78 child is AK>=3. The six remaining groups have
the following literal value-two replies:

| K child | One reply | Exact value-two target |
|---|---|---|
| D2 | drop | new E(c) |
| D3 | D1 with leading trim | F4(c) |
| D7 | M23 | companion odd M(c-1) |
| D8 | M23 | new N(c) |
| M12 | drop | Short V_even(c) |
| M34/M45/M56/M67 | M12 | new J(c) |

All **17** ordinary support/reply edges in the seven-family proof were
checked independently, in addition to the 12 lower-bound edges. Every
row is covered. Zero and one occur and two is excluded from every K
child, so its mex is exactly two. The dependency order is acyclic:
old inputs and companion, then E/T/F and the lower bounds, then J/N,
then M, then K.

## Exact domains and the c=4 endpoint

Nineteen explicit parameter checks cover the imported uses. The exact
old contracts were read directly:

- Hooks allow k>=0 and positive t; k=3,5 and even c make their
  values zero.
- N-row, M-row, C-row and R2 have the stated positive-parameter
  parity domains.
- Old T requires odd t>=3 and is used only at c-1>=3.
- F3/F4/R3/R4 hold for every positive parameter; the required even
  values are used at c>=4.
- Old L holds for positive odd t; old rectangle K requires odd t>=3.
  Their c-1 and c+1 substitutions satisfy those distinct domains.
- Even short R/L and Short V_even start at two. Short V_odd starts
  at three; it is used at c+1>=5, never at one.
- Wj starts at odd three; Ej starts at even two. J's least-parameter
  call is Wj(3), which is valid.
- The three-two-zero row theorem covers all positive odd t; its
  uses are c+1>=5.
- EvenL is exactly restricted to even c>=4. No value at two is
  inferred from its DFA profiles.
- Companion C1 is even c>=2, via its original odd parameter c+1.
  Companion C2 is positive odd t and is used at c-1>=3.

At c=4 the relevant parameter values are exactly 3, 4 and 5.
All old and companion applications are within their stated domains.
There is no missing K2 base: this theorem is direct at every c>=4
and contains no same-family recurrence.

## Actual O closure and unchanged larger frontier

The four exact source/reply edges were independently checked:

`O_d --D6--> U_d --M78--> K_(d+1)`,

`O_d --M78--> V78_d --D6--> K_(d+1)`.

Both second edges originate in the correct child and are one legal
move. The first merges the d and next 1 in U; the second changes
V78's sixth coordinate from one to zero. At d=3 both targets were
checked literally to be K4. Therefore both U and V78 avoid two.
These are genuine additional O exclusions, unlike the failed-candidate
obstructions in the other new notes.

The pinned O-D3 result already leaves the eight noncentral rows
`D2,D6,D8,M12,M23,M67,M78,M89`. Removing exactly D6 and M78 leaves
the six rows in this report's verdict. The central D7 reply still
goes to O(d-2); its accepted actual endpoint is O1, and larger calls
are conditional on the smaller equality. The original-parent counts
were checked against that pinned accepted frontier and remain unchanged.

The earlier odd-K obstruction is consistent: it excludes odd K from
two, while the present theorem proves even K equal to two. No parity-
neutral positive-value claim is made.

## Evidence

| File | SHA-256 |
|---|---|
| `even_reply_review.py` | `7641853b29c1d5c1646b492316adb061463613a472c1a2b2a7b34a01ec0c778f` |
| `even_reply_review.json` | `64fbbce9109bfdd5492b6925f2bbc81ee5417bff73327aa063383bd5c903edd4` |

All rows, collision equations, DFA profiles, lower-bound witnesses,
reply tuples, domain checks, source hashes and frontier records are in
the observations under `/workspace/scratch/41e6a1a96562/reviewer_od6/`.

## Portable I/O revision and recorded rerun

The final script accepts explicit repository, manuscript and output-directory arguments; companion arguments are available where needed. Only I/O location handling was changed. All 53 assertion ASTs and all 19 function definitions are identical to the pre-portability script. The exact diff and comparison records are retained.

The script was then actually executed with every required path supplied explicitly. Its real return code is 0. Its new observations are byte-for-byte identical to the pre-portability observations, so the mathematical records and their hashes above remain unchanged. The exact argv, timestamps and hashes are in `portable_runs/even/execution.json`; the unedited captured streams and exit code are `stdout.txt`, `stderr.txt` and `exit_code.txt` in the same directory.

The pre-portability script and report bytes remain under `historical_before_portable/` with their original hashes. `PORTABILITY.md` documents use from another filesystem location. The fixed accepted-source commit requirement remains unchanged. This report grades only its named frozen manuscript; the later even-K review records the combined frontier after the two genuine O exclusions.
