# Independent review: four-zero terminal-two obstruction

## Verdict and severity

**Approved for the exact frozen mathematical claims. P0: none. P1: none.**
The four proved families are `R_d=2`, `A_c=1`, `L_d=1`, `B_d=2`,
with odd `d>=3` and even `c>=2` as stated. The direct consequences
`G(Z_d)!=2` and `G(2,0,0,0,d,1,1)!=2` also follow.

**P2, acknowledged scope limitation:** this does not prove `G(U_d)!=2`
and removes no remaining noncentral O obligation. It only rules out
U's local D3 child Z as a value-two direct reply. The draft states this
correctly and does not confuse `U -> Z -> B` with a one-step U option.
There is no blocking revision request.

This approval is relative to the pinned accepted rules, P/N theorem and
old positive contracts. It is a Reviewer judgment, not a separate
fresh-context Verifier judgment or a Lean formalization.

## Input identity and independence

The draft was hash-verified before being read:

`draft_od6_root/CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md`

SHA-256:
`dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d`.

Repository HEAD was
`72d33fcc7e748547fafff40c010b604be76cd7a2`.
All seven source files in its hash table were compared byte-for-byte
against that commit, and their computed SHA-256 values matched.

The independently written `four_zero_review.py` did not read the author's
checker or observations. It imports no repository code. The old
automaton contributes only AST-extracted literal transition and accepting
data. No SG evaluator, recursive game tree, parameter sweep, old checker,
certificate executable, or CI was run. No repository, frozen draft, or
remote file was changed, and this reviewer wrote no repair manuscript.

## Complete successor and collision reconstruction

The independent command was:

```sh
python /workspace/scratch/41e6a1a96562/reviewer_od6/four_zero_review.py
```

Observed exit code: **0**.

| Family | Raw moves | Distinct rows | All affine pair comparisons |
|---|---:|---:|---:|
| R | 9 | 6 | 15 |
| A | 10 | 6 | 15 |
| L | 11 | 8 | 28 |
| B | 12 | 8 | 28 |
| **Total** | **42** | **28** | **86** |

Each row was reconstructed from the three legal composition rules,
including all positive decrements, every adjacent merge, and final
deletion. Leading zeros were trimmed only when actually leading;
internal and terminal zeros were preserved. Every operation label and
literal resulting tuple matched the manuscript. Equal symbolic tuples
gave exactly the displayed merge groups.

Every pair of distinct displayed rows was compared using simultaneous
affine coordinate equations. Exact rational solutions were intersected
with odd integers at least three or even integers at least two, as
appropriate. All **86** intersections were empty. Thus the table sizes
and duplicate groups hold on their entire domains, including `d=3`
and `c=2`.

## DFA: 28 whole-domain profiles and the actual transient

For every successor, the independent word constructor produced
`u E^(x+b) v` from its exact increment tuple. It computed the prefix
state, least exponent, finite `EE` state orbit, periodic state, and
suffix state. All **28** printed periodic profiles agreed.

The program discovered the transient from the finite map
`q -> delta(q,EE)`, without sampling game parameters. Its only
nonempty transient is the A-D6 child

`(1,0,0,0,0,c-1,2)`.

Its prefix is `ENNNNN`, with state 3; its suffix is `NEEN`.

| Case | E exponent | State after E run | State after suffix |
|---|---:|---:|---:|
| Actual endpoint `c=2` | 1 | 6 | 5 |
| Periodic start `c=4` | 3 | 11 | 12 |

The independent state identities are `delta(6,EE)=11` and
`delta(11,EE)=11`. Thus the `c>=4` state is proved by periodicity,
while the actual endpoint is evaluated separately. This precisely
matches the draft. Both final states reject; neither is used to infer a
positive nimber. The proof excludes one using a legal F4 reply instead.

All zero claims in the four tables end in an accepting state on their
complete domains. No positive value was inferred from a rejecting state.

## Direct complete mex arguments

### R equals two

R's D1, D5, D6 and zero-merge rows are P. Its M56 and drop rows
are exactly Old J at odd parameters `d+2>=5` and `d>=3`.
Therefore the complete option-value set is `{0,1}` and `R_d=2`.
No parameter induction is needed.

### A equals one, including c=2

A's leading decrement gives the P tuple `(c,2)`.
Its D6 child makes a legal D7 reply to F4(c-1), value one because
`c-1>=1` is odd. At `c=2` the actual reply is

`(1,0,0,0,0,1,2) --D7--> (1,0,0,0,0,1,1)`.

The old F4 proof explicitly supplies this F4(1) base by conjugating it
to `(1,1,5)`; it is not an assumed new base. A's D7 child is F4(c),
value two. Its zero-merge child makes a D6 reply to F3(c), value one
for every positive even c, including two. The M67 and drop children
are hooks `(1,0^4,c+2)` and `(1,0^4,c)`, both of value three.

Thus a zero occurs and every child avoids one. This proves `A_c=1`
directly on all even `c>=2`.

### L equals one

The D1 row is P. The D2 row replies by D7 to odd F4(d)=1. The
D6 row replies by D2 to the exact tuple A(d-1), whose even parameter
is at least two. The D7 row replies by D7 to Old N(d)=1, preserving
the final zero. All three replies were reconstructed literally.

The remaining four rows have value two: M12 is the already proved
R; the zero-merge group is the accepted C-terminal-two formula;
M67 and drop are Old L at parameters `d+2` and `d`. Consequently
zero occurs and one does not, giving the new terminal-two `L_d=1`.
This new L is not the shorter old L contract.

### B equals two

B has four P rows, and its zero-merge group is the new L of value
one. Its D1 child replies by D1 with all resulting leading zeros
trimmed to the bare tuple `(d,2)=2`. Its M78 and drop children
reply by M23 to Old L(d+2)=2 and Old L(d)=2. These M23 operations
merge the second 1 with the following zero, removing exactly one zero.

Every child avoids two, and zero and one occur. This gives `B_d=2`.
The proof only uses R and A before L, and L before B. There is no
new induction, circular positive assumption, use of U/Z/O, or new
`d=1` extension.

## Literal edges and exact domains

The execution checked **12** whole-domain edges: eight secondary
support replies, the R-merge secondary obstruction, the Z-to-B
decisive edge, U-to-Z, and O-to-U. In particular:

`(2,0,0,0,d,1,1) --M67--> R_d`,

`U_d --D3--> Z_d --M89--> B_d`.

The script additionally checked **14** parameter/domain mappings.
The source statements were read directly, including their actual
parameter bounds and independent proof premises:

| Imported contract | Exact accepted domain | Uses checked |
|---|---|---|
| Bare `(t,2)=2`, S2 Section 2.4 | Odd `t>=3` | `t=d` |
| Hook, Four Part III input | `k>=0,t>=1`; value 3 when `k+t` even | `k=4,t=c,c+2`, both positive even |
| F3, U1 (4), even half | Every positive even t | `t=c>=2` |
| F4, U1 (5) | Positive odd t gives 1; positive even t gives 2 | `t=c-1>=1`, `c>=2`, `d>=3` |
| Old J, Cgap (5) | Every positive odd t | `d,d+2` |
| Old L, Cgap (6) | Every positive odd t | `d,d+2` |
| Old N, Cgap (8) | Odd `t>=3` | `t=d` |
| C-terminal-two, Left-zero-boundary (6) | Odd `t>=3` | `t=d` |

The C-terminal-two source includes a separate complete prefix argument
and explicitly does not depend on its then-unresolved boundary family.
Old N is proved from its short supports before the later Cgap conclusion.
No circular dependency on the new four-zero families was found.

## Evidence

The complete raw observations, all affine equations, all profiles,
all literal edges, and the proof-coverage ledger are saved in
`four_zero_review.json`.

| File | SHA-256 |
|---|---|
| `four_zero_review.py` | `f56878b1cc7288e27cfb8d83d6df7ef50cf6503aeeb12357887362670805eba8` |
| `four_zero_review.json` | `1248623d065d7475adb6d4b2d4af96a4f9ef9f0e13ab7fb462b7f8dd3587607c` |

Directory: `/workspace/scratch/41e6a1a96562/reviewer_od6/`.

## Portable I/O revision and recorded rerun

The final script accepts explicit repository, manuscript and output-directory arguments; companion arguments are available where needed. Only I/O location handling was changed. All 45 assertion ASTs and all 17 function definitions are identical to the pre-portability script. The exact diff and comparison records are retained.

The script was then actually executed with every required path supplied explicitly. Its real return code is 0. Its new observations are byte-for-byte identical to the pre-portability observations, so the mathematical records and their hashes above remain unchanged. The exact argv, timestamps and hashes are in `portable_runs/four_zero/execution.json`; the unedited captured streams and exit code are `stdout.txt`, `stderr.txt` and `exit_code.txt` in the same directory.

The pre-portability script and report bytes remain under `historical_before_portable/` with their original hashes. `PORTABILITY.md` documents use from another filesystem location. The fixed accepted-source commit requirement remains unchanged. This report grades only its named frozen manuscript; the later even-K review records the combined frontier after the two genuine O exclusions.
