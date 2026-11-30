# Independent review: first-decrement T/Y obstruction

## Verdict

**Approve the exact frozen T/Y proof and its stated support domains.
P0: none. P1: none.** The complete argument establishes `T_d=2`,
`Y_d!=2`, and `A4,d!=2` for odd `d>=3`, together with the fixed
k support formulas and the actual diagnostic `A4,1=2`.

**P2, acknowledged scope limitation:** this manuscript does not establish
`U^{O6}_d!=2` or remove an O noncentral obligation. The two-step
path `U -> Y -> T` cannot supply a one-step value-two option of U.
No general formula over unbounded k is proved or accepted. The manuscript
states these boundaries correctly; no blocking revision is requested.

The review is relative to the pinned accepted rules, DFA theorem and
old positive lemmas. It is not a separate fresh-context verification
judgment or a formal proof assistant certificate.

## Frozen input and independent method

The manuscript was hash-verified before reading:

`draft_od6_second/CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md`

SHA-256:
`c7e6df9c3f4b0cd2e80b2ffaea771cc7c443b62d37c3ff83205c4b7b66237055`.

Observed repository HEAD:
`72d33fcc7e748547fafff40c010b604be76cd7a2`.
All seven listed accepted source files were compared byte-for-byte with
that commit and their SHA-256 values matched the frozen source table.

The independent script was written from the legal rules and manuscript
claims without reading author code or observations. Only the literal DFA
transition and accepting data were extracted by AST; no repository module
was executed. No SG evaluator, recursive game tree, parameter sweep,
old checker/certificate, or CI was run. No repository, draft or remote
file was changed and no repair draft was written.

## Executed reconstruction

Command:

```sh
python /workspace/scratch/41e6a1a96562/reviewer_od6/first_decrement_review.py
```

Observed exit code: **0**.

| Item | Independent observations |
|---|---:|
| Complete symbolic or actual-base tables | 11 |
| Raw legal operations | 96 |
| Distinct successor rows | 48 |
| All affine row-pair comparisons | 92 |
| Variable seed/EE/suffix profiles | 40 |
| Literal constant base-row words | 8 |
| Additional direct-zero family profiles | 3 |
| Fixed conjugations, checked by words and partition transpose | 4 |
| Symbolic unbounded D0 block conjugation | 1 |
| Exact OAE prefixes checked by their definition | 2 |
| Literal reply/source-identification edges | 9 |
| Strict same-family recurrence families | 2 |

The eleven tables are H even>=4; D1 odd; D2 actual2, odd and
even>=4; D3 odd; D4 actual2, odd and even>=4; A3 even>=2;
and T odd. Their raw operation sets and grouping were independently
generated. All displayed tuples and local move labels matched.

The generic Dk move description was separately expanded for exactly
`k=1,2,3,4`. It gives H(c), Dk(c-1), D(k-1)(c), and Rk(c),
with k+6 raw operations and four distinct children. The group producing
D(k-1) retains both terminal zeros; the final merge/drop group retains
one. No right-hand zero was trimmed.

Every pair of distinct table rows was compared by exact simultaneous
affine coordinate equations and intersection with odd `d>=3`, after
the draft's substitutions `c=d+1` or `c=d-1`. Constant rows were
compared literally. All 92 intersections were empty. No endpoint
collision was omitted.

## The genuine boundaries

H(c) is zero at every odd `c>=3`, with exact DFA chain beginning
at `EEE -> 4`, fixed by EE, and ending after NNN in state 2.
For even `c>=4`, its complete two-child value set is `{0}`, giving
H(c)=1. The actual `H(2)=(2,0,0)` is conjugate to `(3,0)` and
has value two from the old odd two-row rectangle theorem. It is not
silently folded into the stable even value one.

The other three fixed conjugations were also verified from both the
exact words and actual Ferrers row/column lists:

| Actual position | Exact conjugate | Accepted information |
|---|---|---|
| D2(1) = `(1,0,0,1,0,0)` | `(3,3)` | Source word ends in accepting state 10, so value 0 |
| D4(1) = `(1,0,0,0,0,1,0,0)` | `(3,5)` | Source word ends in accepting state 10, so value 0 |
| A4,1 = `(1,0,0,0,0,1,1,0)` | `(2,1,5)` | Four Part II (4.2), exactly value 2 at t=5 |

The diagnostic A4,1 value is not used to prove T. Its later odd
family has a value-two D7 option and therefore cannot equal two.

The actual c=2 tables for D2 and D4 have the ordered value vector
`(2,0,0,1)`, not a vector obtained by extrapolating the stable even
H formula. Their complete mex is three. The source of the one-valued
last child is the old R2(2) or R4(2) theorem, whose domain includes
two.

## Symbolic D0 proof and fixed-k dependency order

The independent word calculation kept d symbolic. For D0(d), the
source blocks are

`E N E^d N^3`.

Reversal and exchange give exactly `E^3 N^d E N`. The target
tuple `(3,0^(d-1),1)` has that same block word because its initial
N and `d-1` zero-coordinate Ns combine to `N^d`.

The old Bare F theorem applies with `a=3`, `q=0`, and
`k=d-1>=2`: a>=3, k>=1, q>=0, and a+k=d+2 is odd.
Thus D0(d)=2 for odd d>=3. This is a symbolic block identity, not
a collection of checked values of d.

D1 and D3 at even c>=2 are proved directly P by their own full-domain
profiles; no induction hypothesis is needed there. The four complete
child values of odd D1 are `(0,0,2,0)`, giving one. D2 is then
proved before odd D3, whose four values are again `(0,0,2,0)`.
D4 is proved only after D3 is available. This order is acyclic and
does not assert an unrestricted result in k.

For D2 and D4, the only same-family call is from parameter c to c-1.
Rank c-2 decreases exactly one. Their ordered complete value vectors are:

| Domain | Child values | Conclusion |
|---|---|---:|
| Actual c=2 | `(2,0,0,1)` | 3 |
| Odd c>=3 | `(0,3,1,3)` | 2 |
| Even c>=4 | `(1,2,0,1)` | 3 |

The actual c=3 central move was checked to reach the actual c=2
position. The c=2 central move reaches the accepting c=1 base.
No formula assigning odd value two is applied at one.

## Even A3 and the T mex

The A3 table has six distinct rows. D1, D5, D6 and M56 are
P; the D5 endpoint uses an exponent-one seed and is valid when
c-1=1. The M67/drop group is F3(c)=1 for positive even c.
The remaining zero-merge child drops its final zero in one legal
step to F2(c)=2. Hence zero and one occur and every child avoids
two: A3(c)=2 for every even c>=2.

T has eight distinct rows. Its D1 child is P. Each of the five
other non-witness groups has the claimed literal one-step value-two
reply:

| T child | Reply | Target |
|---|---|---|
| D2 | D7 | B(d)=D4(d)=2 |
| D6 | D1 with leading trimming | A3(d-1)=2, even d-1>=2 |
| D7 | D2 | B(d)=2 |
| M67 | D1 with leading trimming | R3(d+1)=2, even d+1>=4 |
| M78/drop | D1 with leading trimming | F3(d)=2, odd d>=3 |

The two remaining groups M12 and M23/M34/M45/M56 have value one
by exactly the old OAE Y theorem, using suffix `(d,1,0)` with
odd d>=3 and n=1. Their prefix hypotheses were verified directly:

| Prefix | Top-to-bottom row lengths | Left-to-right column heights |
|---|---|---|
| `(2,0,0,0)` | `(2,2,2,2)` | `(4,4)` |
| `(1,1,0,0)` | `(2,2,2,1)` | `(4,3)` |

Every odd-indexed row length and column height is even. The word
decompositions `EE NN NN` and `ENEN NN` also match, but the proof
does not assume the converse of the old tile lemma. Prefix/suffix
concatenation was checked to equal the exact T children. No arbitrary
positive-nimber OAE lifting principle was invoked.

T therefore has zero and one among its options and excludes two from
every option. Its complete mex is two, with no recursion on T or
assumed T1. Y's literal D8 move reaches T, proving Y!=2.

## Imported positive domains

The source statements were inspected directly at the pinned commit.

- Rectangle: S2 Section 2.1 gives `(c,0)=2` for positive odd c;
  the only positive use is c=3.
- Bare F: Old Theorem 4 has precisely a>=3, k>=1, q>=0,
  and a+k odd; the symbolic D0 use meets all four conditions.
- OAE Y: Old Theorem 3 is restricted to OAE mu, odd d>=3 and
  odd n>=1; both uses have the verified exact prefix and n=1.
- R1 and R2: Four Part III Section 2 supplies their parity formulas
  for all positive c, including the R2(2) base call.
- R3 and R4: U1 Section 3 (2)-(3) supplies both parity formulas
  for all positive c, including R4(2).
- F3: U1 Section 4 (4) supplies positive even value one and
  positive odd value two, including c=2.
- F2: Terminal-two-support Section 2 (6) supplies value two for
  every positive even c, including c=2.
- Diagnostic `(2,1,t)=2`: Four Part II Section 4 (4.2) applies
  for odd t>=3; t=5 is inside the source domain.

No source was extended outside its parameter domain and no current
candidate theorem was imported.

## Evidence

| File | SHA-256 |
|---|---|
| `first_decrement_review.py` | `9e5c69b01def18165134236b0d127ee31a51470f007b2a372dde1336ac02a6c9` |
| `first_decrement_review.json` | `d4df8a79d44167347a52f81b56da930acea6575f80838cf1b692713c674da880` |

The observations retain all successor tuples, operation groups, affine
equations, DFA identities, exact conjugations, OAE rows/columns,
literal edges and dependency/rank records.
Directory: `/workspace/scratch/41e6a1a96562/reviewer_od6/`.

## Portable I/O revision and recorded rerun

The final script accepts explicit repository, manuscript and output-directory arguments; companion arguments are available where needed. Only I/O location handling was changed. All 50 assertion ASTs and all 22 function definitions are identical to the pre-portability script. The exact diff and comparison records are retained.

The script was then actually executed with every required path supplied explicitly. Its real return code is 0. Its new observations are byte-for-byte identical to the pre-portability observations, so the mathematical records and their hashes above remain unchanged. The exact argv, timestamps and hashes are in `portable_runs/first_decrement/execution.json`; the unedited captured streams and exit code are `stdout.txt`, `stderr.txt` and `exit_code.txt` in the same directory.

The pre-portability script and report bytes remain under `historical_before_portable/` with their original hashes. `PORTABILITY.md` documents use from another filesystem location. The fixed accepted-source commit requirement remains unchanged. This report grades only its named frozen manuscript; the later even-K review records the combined frontier after the two genuine O exclusions.
