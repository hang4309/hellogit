# Independent mathematical review — original M34 at two right ones

## Verdict and exact conclusion

**ACCEPT the frozen main mathematical manuscript for its stated original
M34 scope.** No P0 or P1 mathematical defect was found. This is the
independent Reviewer's judgment, separate from author self-checks and
the fresh-context verifier's judgment.

The reviewed manuscript is
`frozen/CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md`, SHA-256
`97e9566a142fbfbe0b6a63084ade6f4f23620addfff38b8cb3c9141b79632ff8`.
The supplied hash was matched before semantic reading and the exact
bytes were copied into the reviewer's frozen directory. The accepted
source commit is `9b1535a18da79a7b65d1c0bd6d3033e035957f87`.

For every odd integer d>=3, the main conclusions are

`G(A_d)=G(1,2,1,1,d,1)=1`,

`G(L_d)=G(1,1,2,1,1,d,1,1)=1`.

The original parent `X_d(6,2)=(1,1,1,1,1,1,d,1,1)` has the actual
M34 move to this exact L_d. Therefore this original-parent child is
excluded from value two. The proof gives no exact value for the
original parent and does not close another open original-parent row,
general Q exclusion, exact Q=3, or the staircase conjecture.

The separately accepted auxiliary package retains its original
judgment and seal. Its mathematics was not rerun in this main review.
The main proof uses exactly its Z, U and V value-one contracts, all
for odd d>=3; its T exclusion is accurately recalled without using
a nonexistent reverse edge from T to the longer Z.

## 1. Inputs, independence, and the actual execution record

Before receiving this main manuscript, the reviewer had already read
the fixed root HANDOFF, Q Section 26, the original eighteen-child
ledger and relevant source contracts. That separate inherited review
is retained unchanged. Additional old source texts required by this
main proof were copied using `git show` at the fixed accepted commit:
the ThreeLeftInterface, FourLeftReduction and FiveLeftZeroM45 notes.
Their hashes were matched before content reading; the exact acquisition
record is `MAIN_ADDITIONAL_INPUT.json`.

All thirteen hashes in the main manuscript's Appendix B agree with
the fixed accepted copies. The old sources were read for their exact
tuple statements and domains. Their old programs, tests, certificates
and CI were not run. Only the literal DFA transition tuple and accepting
set were extracted from the accepted Python file using AST literal
parsing; that old file was never imported or executed.

The reviewer independently wrote `review_main.py` and
`review_main_core.py`, without accessing author checkers, author
outputs, author machine ledgers, other author-directory files or
fresh-verifier reports. Before each actual execution, source bytes
were frozen in the corresponding `runs/main_v*/source/` directory.

There were exactly **two** main mathematical checker executions:

| Run | Actual result | Scope reached and reason |
|---|---|---|
| v1 | Exit 1 | Completed H, J0, J, Eshort, B and F. It stopped during the P M12 row at a strict prose-token comparison: the manuscript used LaTeX `d\ge3`, while the checker expected ASCII `d>=3`. P was not completed, its final collision/base stage was not reached, and A and L were not reached. This run is not recorded as mathematical acceptance. |
| v2 | Exit 0, empty stderr | Completed all nine tables, the literal required P1 base, all source-domain calls, strict induction replies, collision obligations and finite DFA identities. |

The sole correction between the two checker versions was in the
reviewer's formatting normalizer: `\ge` is mapped to its equivalent
ASCII `>=`. No mathematical condition, theorem, source value, target,
domain, manuscript byte or accepted auxiliary artifact was changed.
Both exact source versions and their actual stdout/stderr are preserved.
`MAIN_CHECKER_REVISION_LOG.md` records the failure and correction.

The actual commands, executable paths, working directory, UTC times,
exit codes and source/output hashes are in each run's `execution.json`.
The successful complete ledger is `runs/main_v2/observations.json`.
It records every generated tuple, operation grouping, profile,
prescribed reply, parameter-range calculation and collision decision.
Later JSON inspection only summarized this retained evidence; no third
mathematical execution or auxiliary mathematics rerun occurred.

The checker builds exactly the nine named one-step tables below.
It also verifies the required P1 base by literal specialization of
its eight already complete universal operation rows and their stated
replies. This is the actual induction base, not a parameter sample.
It never computes an SG value, implements a mex evaluator, recursively
expands a game tree, searches for a reply, samples or sweeps parameters.
The only original-parent operation checked is the displayed M34 edge.

## 2. Complete successor inventories and affine collisions

Legal operations were independently generated from the accepted game
rules: decrement each positive coordinate, merge every adjacent pair,
and delete the last coordinate. The resulting tuples and operation
groups match the manuscript exactly. Leading-zero trimming is applied
only when the first-coordinate decrement creates leading zeros;
internal and final zeros remain until an actual displayed move removes
them.

| Table | Domain | Raw legal operations | Distinct successors | P successors | Other successors | Reply rows | Exact old non-one rows | Collision pairs |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| H | even c>=2 | 7 | 6 | 6 | 0 | 0 | 0 | 15 |
| J0 | literal c=0 base | 9 | 8 | 4 | 4 | 2 | 2 | 28 |
| J | even c>=2 induction step | 10 | 10 | 5 | 5 | 5 | 0 | 45 |
| Eshort | even c>=2 | 8 | 8 | 6 | 2 | 2 | 0 | 28 |
| B | odd d>=1 | 6 | 6 | 1 | 5 | 2 | 3 | 15 |
| F | literal `(5,0,1)` | 5 | 4 | 2 | 2 | 0 | 2 | 6 |
| P | odd d>=1 | 8 | 8 | 4 | 4 | 4 | 0 | 28 |
| A | odd d>=3 | 12 | 12 | 4 | 8 | 8 | 0 | 66 |
| L | odd d>=3 | 16 | 16 | 6 | 10 | 10 | 0 | 120 |
| Total | stated domains above | 81 | 78 | 38 | 40 | 33 | 7 | 351 |

Reply-row counts refer to different table rows. P's central row has
separate actual-base and induction-step replies, and its M12 row has
two different source-contract branches. Those are explicitly retained
in the ledger and are not silently combined into a broader source
theorem.

Only three operation coincidences occur: H M34=drop, J0 M34=M45,
and F M12=M23. All are exact tuple identities. Every pair of distinct
rows was checked by solving its simultaneous affine coordinate
equations and intersecting the solution set with the full stated
domain. The actual 351 decisions consist of 191 different-length
exclusions, 148 constant contradictions, five inconsistent affine-root
systems and seven unique roots outside their domains. Each of those
seven roots is the parameter zero. Thus no hidden collision occurs
at c=2, d=1, d=3 or elsewhere in the admitted parity class.

The c=0 J base is a separate fixed table because its central zero
has no decrement and its neighboring merges coincide. The universal
P table includes d=1 directly: a child may then have an internal
zero, but its positive initial coordinate remains 3. This causes no
extra canonical trimming or change in the child's tuple length.

## 3. Exact DFA evidence and what it establishes

For every successor with a variable coordinate, the reviewer formed
its canonical word directly from the generated tuple as
`u E^(t+b) v`. Its own fixed prefix u determines q. At the admitted
seed t0 (2 for even H/J/Eshort, 1 for odd B/P, 3 for A/L), the
finite identities checked are

`q=delta(0,u)`, `r=delta(q,E^(t0+b))`,
`delta(r,EE)=r`, and `s=delta(r,v)`.

Since t=t0+2k with k>=0 throughout each specified domain, these
identities prove the displayed final state uniformly. Exponent zero
is explicitly allowed for the B/P central children at the odd seed
d=1; the internal zero is retained and the EE identity is checked.

There are 64 variable profiles and 14 literal fixed words in the
successful ledger. All 76 certificate records displayed in the
manuscript's profile tables or explicit fixed/prose certificates
match the independently generated data. The remaining two Eshort
rows have literal SG-1 replies; their independently obtained DFA
states are also recorded, although their exclusion of one needs
only those replies.

Accepting states are exactly `{0,1,2,4,10,14,16}`. Therefore the
38 accepting successor rows have value zero. Rejecting states are
used only as N classifications. The 40 other successor exclusions
come from 33 checked reply rows and seven exact accepted values
2 or 3. No positive value is inferred from a rejecting DFA state.

## 4. The even support and its actual zero base

### H and H0

For every even c>=2, `H_c=(4,1,c,0)` has the complete six-child
all-P table. Its option set is nonempty and consists entirely of
zero, so H has value one. This proof itself includes c=2; it is
not an extension by assumption of the old c>=4 interface.

The separate literal `H_0=(4,1,0,0)` has word length 9, begins
EEEE and ends NNN. It therefore satisfies Old Corollary 1.1
exactly and has value one. The checker reconstructs that literal
word and verifies all three hypotheses.

### J0

The actual base is `J_0=(1,3,1,0,1)`, retaining its internal zero.
Its eight distinct children consist of four P children and these
four exclusions:

| J0 row | Actual child | Justification of avoiding one |
|---|---|---|
| D1 | `(3,1,0,1)` | Final deletion reaches `(3,1,0)=Y_3(1)=1`. |
| D5 | `(1,3,1,0,0)` | M12 reaches literal `H_0=1`. |
| M12 | `(4,1,0,1)` | Exact old value 2, with a=4, k=1, q=1. |
| drop | `(1,3,1,0)` | Exact old V value 3 at its explicitly admitted positive odd parameter 1. |

Old Theorem 4 requires a>=3, k>=1, q>=0 and a+k odd, all met
by (4,1,1). Old Lemma 2 is used at a=3 and n=1. Four III.3's
V theorem explicitly includes parameter 1. Thus the complete J0
option set contains zero and excludes one, proving its value one
without a missing zero-parameter call.

### Strict even induction

For c>=2 even, `J_c=(1,3,1,c,1)` has ten distinct children.
Five are P. Its five other exclusions are:

| J row | Literal reply target |
|---|---|
| D1 `(3,1,c,1)` | drop to old `(3,1,c)=1`, even c>=2 |
| D4 `(1,3,1,c-1,1)` | D4 to `J_(c-2)` |
| D5 `(1,3,1,c,0)` | M12 to `H_c` |
| M12 `(4,1,c,1)` | D4 to `H_c` |
| drop `(1,3,1,c)` | D1 and leading trim to old `(3,1,c)=1` |

The central reply is legal because c-1>=1. Its target parameter
c-2 is nonnegative even and strictly smaller; the nonnegative
integer rank c/2 decreases by one. At c=2 this is the exact edge
`(1,3,1,1,1) -> (1,3,1,0,1)=J_0`. Its zero remains internal.
All other targets were established earlier or are old contracts
valid already at c=2. The complete mex therefore proves J=1 for
every even c>=0.

## 5. Eshort, B, F, and the actual odd induction base

`Eshort_c=(3,1,1,c)` for even c>=2 has six P successors. Its
M34 child `(3,1,c+1)` decrements the final coordinate to old
`(3,1,c)=1`, and its fixed drop child `(3,1,1)` decrements the
final coordinate to `(3,1,0)=1`. Hence its complete eight-child
mex is one. The later A application uses c=d+1>=4, inside this
new theorem's even c>=2 domain.

For odd d>=1, `B_d=(2,2,d)` has six distinct children. The drop
child `(2,2)` is P. D1 is old value 2; M12 and M23 have old value
3. The D2 child has D1 to old `(1,1,d)=1`. The D3 child has D1
to old `(1,2,d-1)=1`, where d-1 is nonnegative even. At d=1,
this calls the actual explicitly stated old base `(1,2,0)=1`.
Thus B=1 is proved on the whole odd domain, including B1.

The literal support `F=(5,0,1)` has four distinct children with
values 2,0,0,2. Its D1 child is `(4,0,1)=2` by Old Theorem 4
at a=4,k=1,q=0. Its D3 child is `(5,0,0)`, an even-length
protected-end P word of length 8. Its two coincident merges give
`(5,1)=0`, and its drop child is the old odd-width two-row
rectangle `(5,0)=2`. Therefore its complete mex is one.

The actual odd base is `P_1=(3,2,1,1)`. The reviewer checked the
eight universal operation rows as literal moves at this base:

| P1 row | Actual child | Exclusion of one |
|---|---|---|
| D1 | `(2,2,1,1)` | P |
| D2 | `(3,1,1,1)` | P |
| D3 | `(3,2,0,1)` | M12 reaches fixed F=1 |
| D4 | `(3,2,1,0)` | P |
| M12 | `(5,1,1)` | D3 reaches old `(5,1,0)=Y_5(1)=1` |
| M23 | `(3,3,1)` | D3 reaches old Bare `(3,3,0)=1`, at its admitted odd parameter 3 |
| M34 | `(3,2,2)` | P |
| drop | `(3,2,1)` | D1 reaches newly proved `B_1=1` |

This gives four zero options and excludes one from every option,
so P1 has value one. No odd parameter zero or negative parameter
is used. In particular the central reply is M12 at the base, not
an illegal decrement of its internal zero.

For odd d>=3, the central P child `(3,2,d-1,1)` legally decrements
its positive third coordinate to `P_(d-2)`, whose parameter is
odd and at least 1. The rank `(d-1)/2` decreases by one. The M12
row's target `(5,d,0)` is handled by Old Lemma 2 only at d=1,
and by Bare's odd d>=3 theorem for the induction range. The M23
row's target `(3,d+2,0)` always has odd parameter at least 3.
The drop reply reaches B_d, which was proved independently before
P. The other four rows remain P by the seed-1/EE identities.
This proves `G(P_d)=1` for every odd d>=1, with no circular use
of A, L, or the original parent.

## 6. Exact old-source and new-source scope checks

The old positive-value calls, including those directly used in A
and L, were matched against the accepted source text. The checker
also solves each concrete target's parameter and verifies its
minimum and parity over the entire caller domain.

| Contract used | Exact source and allowed range | Actual application |
|---|---|---|
| `(3,1,0)`, `(5,1,0)` have value 1 | Old Lemma 2; odd a>=3, odd n>=1 | Fixed a=3 or 5 and n=1 |
| `(4,0,1)`, `(4,1,0,1)` have value 2 | Old Theorem 4 | Fixed a=4,k=1,q=0 or 1 |
| `(1,3,1,0)` has value 3 | Four III.3 V formula; positive odd t | t=1 |
| `(3,1,c)` has value 1 | Four III.4; even c>=2 | Exact J/Eshort caller parameter, including c=2 |
| `(1,2,t)` has odd value 2 and even value 1 | Four III.3 (3.1); even zero base is explicit | t=d>=1 odd or t=d-1>=0 even |
| `(4,t)` has value 3 | Four I.3; positive odd t | t=d>=1 |
| `(2,t)` has value 3; `(1,1,t)` has value 1 | S2 2.2; positive odd t | t=d or d+2 |
| `(5,1)=0`, `(5,0)=2` | S2 2.1; positive odd width | Width exactly 5 |
| `(3,t,0)`, `(5,t,0)` have value 1 | FiveLeftZeroM45 Section 2 (3); odd t>=3 | t=d>=3, d+2>=3, or fixed 3; never t=1 |
| `(1,1,1,d,1)` has value 1 | ThreeLeftInterface (1); positive odd d | d>=3 |
| `(1,1,1,1,d)` has value 1 | Four Part II; positive odd d | d>=3 |
| `(3,1,1,d,0)` has value 1 | SixLeftV2FirstMerge 7.2; odd d>=3 | Unchanged d |
| `(2,2,1,1,d,1,0)` has value 1 | SixLeftV2FirstMerge 2 (3), exact fixed prefix P3 | Unchanged odd d>=3; no arbitrary-prefix rule |
| `(3,1,0,d,1)` has value 1 | D6 main 4.3, exact Wp | Unchanged odd d>=3 |
| `(1,1,2,1,0,d,1,0)` has value 1 | D6 terminal 10, exact T4 | Unchanged odd d>=3 |
| `(1,1,2,1,1,d,0,0)` has value 1 | D8 support 5, exact U and its own stated support domain | Odd d>=3, despite the older D8 main body's separate narrower domain |
| `(1^5,c,1)` has value 1 | FiveLeftEven (1); even c>=4 | Only c=d+1>=4 |
| `(1,1,3,1,d,1,0)` has value 1 | Old Theorem 3; OAE prefix and exact suffix Y_d(1) | Checked prefix below, unchanged odd d>=3, n=1 |
| New Z/U/V have value 1 | Previously sealed auxiliary review, exact frozen hash | Unchanged odd d>=3; no auxiliary rerun |

For the additional OAE call, the prefix `(1,1,3,1)` has top rows
`(6,5,2,1)` and left column heights `(4,3,2,2,2,1)`. Its
odd-indexed rows and columns are all even. Its boundary word is
`ENEN | EE | ENEN`, and its suffix is literally `(d,1,0)`.
These geometric and tuple assertions were independently reconstructed.
No general preservation of arbitrary positive Grundy values is used.

## 7. Complete A and L mex arguments

A has twelve distinct legal successors. Its P rows are exactly
D2, D3, D5 and M45. The other eight rows use these one-move replies:

| A row | Actual reply | Exact earlier target |
|---|---|---|
| D1 | D1 | `(1,1,1,d,1)` by ThreeLeftInterface |
| D4 | M12 | `(3,1,0,d,1)` by accepted D6 Wp |
| D6 | M12 | `(3,1,1,d,0)` by accepted OldH |
| M12 | D5 | The same OldH tuple |
| M23 | D4 | New `J_(d-1)` |
| M34 | M12 | New `P_d` |
| M56 | M12 | New `Eshort_(d+1)` |
| drop | D2 | `(1,1,1,1,d)` by Four Part II |

Each displayed operation was applied to its actual generated child
and matched to the literal target and source domain. Every non-P
child thus has an option of value one and cannot itself have value
one. Together with four zero children and completeness, this proves
`G(A_d)=1` for every odd d>=3.

L has sixteen distinct legal successors. Its P rows are exactly
D3, D4, D6, D8, M56 and M78. Its remaining ten replies are:

| L row | Actual reply | Exact earlier target |
|---|---|---|
| D1 | drop | A_d |
| D2 | D8 | Sealed new V_d |
| D5 | D8 | Accepted D6 T4_d |
| D7 | D8 | Accepted D8 U_d |
| M12 | D7 | Accepted exact prefix P3 before `(d,1,0)` |
| M23 | D6 | Sealed new U_d |
| M34 | D7 | Exact OAE-prefix target `(1,1,3,1,d,1,0)` |
| M45 | D7 | Sealed new Z_d |
| M67 | D3 | Accepted `(1^5,d+1,1)` at even d+1>=4 |
| drop | D1 and leading trim | A_d |

The D1 child of L is `(1,2,1,1,d,1,1)`, so its final deletion
reaches A. The final-deletion child of L is
`(1,1,2,1,1,d,1)`, so its first decrement and required leading
trim reach A. These are two separate single replies from two
different children, not a combined two-move reply or an assumed
equality of differently named candidates.

For the M23 child, D6 decrements its penultimate 1 to give new U;
the final coordinate is not decremented in that reply. All internal
and terminal zeros in the remaining targets have their literal
locations preserved. Every positive target was established before
L, with no backward dependency on L or its original parent.

Consequently the complete L option set contains zero and excludes
one, giving `G(L_d)=1` on the full odd d>=3 domain.

## 8. Endpoints, dependency order, and the original-parent boundary

At d=3, A M23 uses J2 and its checked D4 response reaches actual
J0. H2 is covered by the new all-P proof. A M34 uses P3, whose
strict induction reaches the actual P1 table and fixed F. A M56
uses Eshort4. L M67 uses the old five-left even interface at c=4,
inside its original c>=4 domain. Every other old odd target retains
an admitted parameter or has its explicit small base stated above.
No c>=4 theorem is applied at c=2.

Dependencies are acyclic apart from the two explicitly decreasing
induction edges: old sources establish H/H0 and J0, then J;
old sources establish Eshort; old sources establish B and F, then
actual P1 and the odd P induction; these feed A. Independently,
the previously sealed auxiliary package supplies Z/U/V. Finally
these sources and A feed L. The induction ranks are nonnegative
integers and decrease strictly, so neither is a circular
same-parameter assumption.

The old M34 theorem for X_d(6,0) is not used as a theorem for the
present two-right-one tuple. The main proof does not use an
unproved D5/D6 common-candidate value. It closes exactly original
M34, not a newly relabeled different parent row.

Relative to the fixed inherited parent ledger, removing only M34
leaves five open rows for odd d>=5: D3,D4,D5,M23,M45. At d=3,
original D7 also remains open. Thus a faithful publication update
would record thirteen closed/five open for odd d>=5 and twelve
closed/six open at d=3. These bookkeeping consequences do not
constitute a proof of parent SG=2 or any broader Q statement.

## 9. Exposure, preserved scope, and seal

Before sealing, the reviewer read only the exact frozen main
mathematical manuscript, fixed accepted source texts, its own
previously sealed auxiliary decision, its own new review evidence,
and coordination messages about paths, hashes, scope and public
state. The main manuscript includes the proof contributions in
full, but no author execution log or machine pass result is
embedded in it. Its Appendix C provenance references were read
as manuscript text; the referenced author/root directories were
not visited. No author script, author execution report, author
provenance file or fresh-verifier report was read.

The reviewer made no mathematical edits or author fixes. The
reviewer's only correction was to its own LaTeX/ASCII comparison,
with the failed version preserved. No repository file was edited,
no commit or publication was performed, and no external service
or mailbox was accessed. Public audit and publication checks are
handled separately by the coordinator.

`MAIN_REVIEW_SEAL.json` binds this judgment, the exact frozen main
input, intake/source records, both checker source versions and
actual runs, successful complete observations, and the unchanged
auxiliary review/seal. This main seal is separate from and does
not replace the auxiliary seal. A later publication review should
check byte identity and scope only, without rerunning mathematics.
