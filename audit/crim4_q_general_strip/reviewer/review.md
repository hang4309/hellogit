# Independent mathematical review of the L/R/C3/A continuation

## Verdict and exact byte binding

**APPROVE the four frozen drafts on their stated theorem domains.**
There are **no P0, P1, or P2 findings**. Approval is for the mathematical
content of these exact bytes and the accepted fixed inputs below;
publication edits still require their separate byte/diff binding.

| Reviewed object | SHA-256 |
|---|---|
| L/V replacement draft | `66ca70e33b3f8827f0c1a1bd68ac12c246e71de670360a294f78ce3744b2b36b` |
| Full R strip draft | `c72cee21773b4e985ebb0dda19e3b12c5d081607a9ef3f2a6fe6faf21d43c8eb` |
| C3 replacement draft | `17188c28dc388f320249b8ab850ddef6279e0afbafc788582a5f6a8093ee41d8` |
| Full A strip draft | `64e67336cd400a1a92a5cc72fe11aa547d2c510b3412484b1dec62429db469b5` |
| Independent combined checker `review_v6.py` | `450426e93327776b6f028b6ac9e0800a699dd4ce0a9887df056d25cb2c4217dc` |
| Combined `observations.json` | `24b84fecd06a61f19fe0ceb3d8143ef0fcc6b07893933489623c7939962af302` |

Each new author artifact was hashed before its contents were read.
The fixed source checkpoint is
`51e8d15167099ac50de40762d6ab717c0592960a`. All source blobs in the
draft manifests were SHA-256 checked at that exact Git object. The
review used those fixed statements at their actual domains. It did not
execute or import an old checker, rerun an old certificate, re-prove an
old n=2/n=4 base, or execute CI. No repository files were edited.

The Reviewer did not author or repair any of the four mathematical
drafts and did not read any author checker or author observations.
The separate L/R review was frozen before the A continuation was
added; its report and execution artifacts remain available as a
historical checkpoint. The combined checker is self-contained and
does not import that historical checker.

## Independent execution method and its limits

The new checker uses integer affine expressions with variables ranging
over all nonnegative integers. It executes complete one-step
composition operations, leading-zero trimming, and the stated single
reply. For short families it generates every raw legal operation,
deduplicates the resulting compositions, compares the generated set
against the claimed complete table, and solves possible affine
collisions over every integer h>=0. It then verifies the finite mex
inference from the table's explicit input values or exclusions.
It never computes SG recursively.

Variable-run identities use arbitrary left/right splits `i+1+j` for a
chosen one and `i+2+j` for a chosen pair. The R and A suffix checks
include the zero/nonzero run boundaries, not a bounded list of run
lengths. The eight A-prefix operations are separately executed,
including the leading-zero trims and the prefix/suffix interface.
Twenty-three shared suffix identities are executed again after
replacing R by A and applying the stronger even-central lower bound
where required; both the first move and reply must be legal in the
new composition. The changed A boundary rows have separate checks.

For automaton statements, the program computes exact closure in the
fixed finite state set under arbitrary repetitions. For L/R it uses
the fixed four-state fragment. For C3/A it extracts only the literal
transition constant from the fixed 17-state source file using Python
AST; it neither imports nor executes that file. Accepting states are
used only for SG 0. All positive values come from accepted inputs or
the reviewed complete mex/induction arguments.

The 446 observations are proof obligations, operation identities,
domain bounds, and provenance records. They are not 446 sampled
positions or a statistical pass rate. The checker is not a formal
proof assistant and does not re-establish the adopted DFA theorem or
the accepted old positive-value inputs. This review combines the
executed identities with independent mathematical inspection of the
complete induction and dependency structure.

No hidden holdout is required for this mathematical review. The
reviewer's program is evidence for the proof review; it is not being
presented as a separately verified implementation.

## L/V and R review

For V and L, the generator finds exactly eight raw operations and six
distinct children for every d=3+2h. Only the two pairs of merges beside
the two zeros duplicate. No additional collision occurs at d=3 or
elsewhere. V's five claimed P children all finish in DFA state 2;
the remaining child is the fixed W=2 input. Thus V has the complete
option-value set {0,2} and value 1. L has actual zero/one children,
and each other child has the stated legal reply to an SG-2 input.
Its K call includes even c=d-1=2 at d=3, while its bare M call uses
even c=d+3>=6. The L proof uses bare M, not the downstream R-M
theorem.

The R-prefix table contains all four operations, including its right
interface. Each reaches a fixed S/D/bare theorem in its exact domain.
The B suffix P identities and the NN theorem are independently
checked by finite DFA closure. R-M(0) uses L and K at its actual
c=4 boundary; the arbitrary q induction includes q=1 and merging
the new zero with the old zero. R-E uses the fixed p=0 base and the
correct even-spike/terminal-three exclusions. R-J covers p=0, s=0,
s=1, arbitrary run positions, and every zero-adjacent merge; its
recursive targets reduce p+s by one. The R-X induction partitions
all decrements/merges by the remaining tail count and calls R-X only
at n-2. At n=6 that call is the fixed n=4 theorem.

These checks approve R-B=1 and R-M/R-E=2 for even c>=4 and all
displayed nonnegative runs; the NN witness; R-J=2 for odd d>=5;
and R-X=2 for odd d>=5 and even n>=6, extended to n>=4 by its
fixed input. They do not require an R n=2 equality or either false
R row/rectangle SG-2 helper.

## C3 replacement review

The new short-chain tables were generated independently from the move
rules. Their raw/distinct counts and mex conclusions are:

| Family | Domain used in its new argument | Raw / distinct operations | Value |
|---|---|---:|---:|
| (c,3) | even c>=2 | 4 / 4 | 3 |
| I_c=(1,c,3), even step | even c>=2 | 6 / 6 | 2 |
| I_d, odd step | odd d>=3, with fixed I_1=1 | 6 / 6 | 1 |
| U_d=(1,0,d,3) | odd d>=3 | 7 / 6 | 2 |
| V_d=(2,d,3) | odd d>=3 | 6 / 6 | 2 |
| K_d^o=(3,0,d,3) | odd d>=3 | 7 / 6 | 1 |
| M_d=(1,2,0,d,3) | odd d>=3 | 9 / 8 | 2 |
| P_d=(2,1,d,0,2) | odd d>=3 | 9 / 8 | 1 |
| C_d^(2)=(1,1,1,0,d,0,2) | odd d>=3 | 12 / 10 | 1 |
| C_d^(3)=(1,1,1,0,d,0,3) | odd d>=5 | 12 / 10 | 2 |

All claimed new P rows and the stated prefix/run transition identities
were independently executed against the fixed 17-state transition
table. The even/odd I induction uses the genuine fixed I_1 base and
no I_0 value. Leading-zero trimming is handled explicitly in U and
M. The intermediate First-source input `(2,1,d,0,0)=1` was found
in the exact fixed source's Section 3.1, rather than inferred from
the longer similarly named family.

For C2, every non-P child is excluded from one by a fixed value-two
input or a legal reply to a value-one input. The external V^L input
is exactly the independently reviewed `(3,0,d,0,2)=1`. For C3, the
ten-child table has actual zero/one children and complete exclusions
from two. Its two external L replies are legal merges and use the
reviewed `(3,0,d,0,3)=2` theorem.

The lower bound on the final C3 theorem is essential and respected:
the C-prefixed M reply uses even c=d-1>=4. Thus d=5 is covered;
d=3 is not asserted. The S-prefixed M reply has c=d+1>=6. The
new C3 chain uses fixed inputs plus L/V only; it uses neither the
new general R chain nor any downstream A-M/E/J/X value.

## Full A-strip review

The eight prefix operations have legal one-move replies to fixed S,
fixed C, reviewed R, or fixed S with an even spill of two. This is
an explicit finite-prefix argument. The proof does not promote
OAE preservation of P positions into preservation of positive SG
values.

The A-M base is complete on **even c>=6**. Its central-decrement
child reaches C3_(c-1), whose minimum parameter is five. Its
zero-removal child deletes the final three to the fixed even A row
of value two. The q induction is valid, including the q=1 and
double-zero boundaries. A-M at c=4 is not an input or conclusion.
The A-NN proof applies P preservation to suffix children and uses
the separately proved S/C/R W=1 values for prefix replies; it does
not misuse an NNN-only theorem on an NN suffix.

A-E is extended to arbitrary p only for **even c>=6**. Its fixed
p=0 input still permits c=4. The changed J and X replies respect
this separation:

| Critical child class | Independently checked reply and domain |
|---|---|
| J, zero removed, s=0,p=0 | Decrement d to fixed E_(d-1)(0); d-1 even>=4 |
| J, zero removed, s=0,p>0 | Merge d with first following one to E_(d+1)(p-1); d+1 even>=6 |
| J, zero removed, s>0 | Decrement penultimate tail one; includes s=1 and reduces p+s |
| X, tail pair at p=0 | Merge d with the new two to X_(d+2)(4,n-2) |
| X, tail pair with r=1 | Merge d with first following one to E_(d+1)(n-4); c>=6 |
| X, tail pair with p>=1,r>=2 | Decrement penultimate tail one to J_d(p,r-2) |
| X, tail pair with r=0 | Delete final two to X_d(4,n-2) |

Consequently no `E_4(p>0)` value is required at d=5. J's p=s=0
base is closed by fixed F/E(0) replies, while all recursive J calls
strictly lower p+s. The value-one J witness satisfies the actual
EEE/NNN suffix hypotheses of the fixed restricted A lift.

For X, the zero-child classes partition r=0, r=1, and r>=2.
The two-spike classes partition p=0, r=0, r=1, and p>=1/r>=2,
subject to p+r=n-2>=4. They are disjoint under that constraint.
Together with the central decrement/interface and final deletion,
there are `2n+2` suffix operations and eight prefix operations,
or `2n+10` distinct immediate children. At n=6 this is 22, without
enumerating a numerical parameter grid or reusing an old ledger.

Both A-X induction replies decrease n by two. At n=6 they use only
the fixed n=4 theorem, at odd parameters d or d+2. All lower-prefix
same-n calls belong to independently proved S/C/R strips. Hence
there is no same-n A-X cycle.

## Approved conclusion and remaining boundary

The new A theorem is

`G(X_d(4,n))=2` for odd d>=5 and even n>=6.

Combining it with the accepted fixed n=2 and n=4 theorems gives the
same value for every positive even n, with odd d>=5. The displayed
single merge from X_c(5,n) reaches X_(c+1)(4,n), so the corresponding
exclusion `G(X_c(5,n))!=2` holds for even c>=4 and positive even n.
This includes Q(5,n)!=2 for those n. It gives no exact value for Q.

No larger-n d=3 extension, general even-even X5 theorem, missing
v=0 one-witness, general Q exclusion, exact Q=3, or staircase theorem
is asserted by this approval.

## Reproduction and actual command output

The checker has explicit path arguments and no transient absolute-path
dependency. For the reviewed workspace it was run as follows:

```sh
python /workspace/scratch/261f044369bd/v6_independent_review/review_v6.py \
  --repo /workspace/scratch/261f044369bd/open-math-research \
  --l-proof /workspace/scratch/261f044369bd/q_v6_l_replacement_draft.md \
  --proof /workspace/scratch/261f044369bd/v6_r_strip_author/CRIM4_Q_R_GENERAL_STRIP.md \
  --a-short /workspace/scratch/261f044369bd/v6_a_merge_author/CRIM4_Q_A_ZERO_THREE_REPLACEMENT.md \
  --a-proof /workspace/scratch/261f044369bd/q_v6_a_strip_draft.md \
  --out /workspace/scratch/261f044369bd/v6_independent_review
```

Exit code: **0**. Actual output:

```text
APPROVE: L odd d>=3 and R strip odd d>=5, even n>=6 (fixed n=4 input).
Observations: 446; P0=0 P1=0 P2=0.
V/L: 8 raw operations, 6 distinct children, exact all-h collision and DFA checks.
R: universal run-split replies, finite DFA closures, zero boundaries, exact domain bounds, acyclic order.
APPROVE C3 odd d>=5 and full A strip odd d>=5, even n>=6; fixed n2/n4 give all positive even n.
C3: complete affine one-step mex tables, legal trimming, all-h collisions, fixed 17-state DFA closure.
A: eight prefix operations, c>=6 M/E, altered J s=0 and X boundary replies, n6 -> fixed n4.
No SG recursion, game tree, parameter grid, old checker/certificate, n=4 reproof, or CI executed.
checker_sha256=450426e93327776b6f028b6ac9e0800a699dd4ce0a9887df056d25cb2c4217dc
observations_sha256=24b84fecd06a61f19fe0ceb3d8143ef0fcc6b07893933489623c7939962af302
```
