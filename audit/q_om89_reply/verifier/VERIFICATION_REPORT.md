# O-M89 proof package — independent fresh verification

## Verdict and exact acceptance boundary

**PASS for the mathematical statements below, relative to the accepted old
theorems and P/N automaton at commit
`714b1451054e5e84dd2c3aa5712091d54ca929b8`.**

No P0, P1, or P2 mathematical defect was found in the three frozen manuscripts.
This is a fresh verifier's conclusion from an independently written symbolic
checker and direct reading of the required old mathematical contracts. It is
not derived from author self-tests or Reviewer reports. None of those programs,
records, or reports was an input. The verifier did not modify any manuscript or
the repository.

The accepted new claims are exactly:

1. `G(2,0,0,2,2)=2` and `G(2,0,0,0,1,2)=2`.
2. For even `c>=2`, `G(3,0,0,0,c,2)=1` and
   `G(1,2,0,0,0,c,2)=2`.
3. For odd `d>=3`, `G(3,0,0,1,d,2)=1` and
   `G(1,2,0,0,1,d,2)=2`.
4. For odd `d>=3`, `V_d=(1,1,1,0,0,1,d,2)` has the actual
   `M23` option `W_d=(1,2,0,0,1,d,2)=2`, hence `G(V_d)!=2`.
   The complete displayed V table has precisely one value-two child, W.
5. The old O criterion, the old actual `O_1=2`, and the displayed strictly
   decreasing reply establish `G(O_d)=2` for every odd `d>=3`, where
   `O_d=(1,1,1,0,0,1,d,1,1)`.
6. The two different original-parent children D4 and D5 each have one legal
   reply to this O. Their exclusions update the old ledger to `15/18` at odd
   `d>=5` and `14/18` at `d=3`.

No exact value of V, no value of the original parent, no general Q formula,
no staircase formula, and no Lean formalization is certified. Old accepted
theorems and the theorem identifying the DFA accepting language with P positions
are inputs; this verification does not reprove that prior body of work.

## Frozen objects

Each supplied digest was recomputed **before its manuscript was read**.

| Manuscript | SHA-256 |
|---|---|
| CRIM4_Q_O_M89_FIXED_ENDPOINTS.md | `e9950546eed561a6ff9838c2d78a4953838003666ec15dc7029f351d50e3ae8b` |
| CRIM4_Q_O_M89_EVEN_SUPPORT.md | `c8a7961843868d179741bf0babf7267cf0da5e8b30c50125defb3a97b8918be0` |
| CRIM4_Q_O_M89_REPLY_TWO.md | `e1226d68188656651ff6f6c11dfb147c45410340b1533a86d041a72cecfe210c` |

The independent script is `verify_om89.py`, SHA-256
`a311aa5924810684c0e59ecfb55a564c92c9f79aec085b43892c290f4a933757`.
The authoritative final execution is `run_02`: exit code 0, empty stderr.
Its exact arguments are retained in `run_02.status.json`, with raw stdout in
`run_02.stdout`. `verification.json` binds the script hash to the observations.
The exact final result SHA-256 is
`27a8f31131357c1c81029fd2fd6fdce67229ece5e551dd2dc02d60ac1066b8c1`;
the final raw stdout SHA-256 is
`b9d1fa5a20ef3e8177802218b5a287eaf9d3e78d8962595895132814a2530f26`.
`input_hashes.json` records the three new files and sixteen fixed old source
files; all twenty-three tabulated source-hash occurrences in the new drafts
were checked. Repeated occurrences do not increase the number of unique inputs.

There were two local executions, both with exit code 0. `run_01` checked the
seven new tables, profiles, replies, mex arguments, inherited tables, and ledger.
Before `run_02`, the verifier instrumentation was strengthened to explicitly
record the ninth even-domain inclusion `C_even -> L`, derive profile totals
from the reconstructed rows, compare the published residual full tuples,
specialize the d=3 residual output, and check the rank decrease by affine
coefficients. No manuscript was changed. The first script's byte version was
**not retained**. Its stdout/stderr/status are retained as execution history
only; neither the final script hash nor the current `verification.json` is
claimed to describe the first execution's exact code. The reproducible final
acceptance evidence is `run_02` with the final script and result hashes above.

No filesystem AGENTS.md was found along either working-directory ancestry or
in the fixed repository file inventory. The supplied project instruction
identifies the 数学攻克 context. The `adversarial-spec-verification` skill was
applied for role separation, frozen-hash checks, independent execution, and an
explicitly limited verdict. All output was confined to `om89_fresh/`.

## What the independent code actually checks

The implementation uses only Python's standard library. It reads old source
bytes using `git show <fixed-commit>:research/<named-file>`. It neither imports
nor executes repository Python. The DFA transition tuple and accepting set are
located and decoded as literals; the transition function itself is newly written.

Each coordinate is represented as an exact affine pair `(a,b)` for `a*x+b`.
For each named source it reconstructs every positive-coordinate decrement,
every adjacent merge, and final deletion. Only newly leading zeros are removed.
The generated tuples and the exact grouping of operations are compared with the
manuscript's Markdown table, not merely with manuscript row counts.

For any two distinct displayed rows, the code solves simultaneous affine
coordinate equalities over the stated parity domain. Length mismatch,
inconsistent coordinate equations, or a unique candidate outside the domain
discharges the pair. No unlisted collision occurs, including at `c=2` or `d=3`.

For a variable child, its complete tuple independently determines the prefix u,
single affine E run, and suffix v. The code checks the published u, q, least
exponent, r, EE(r), v, and final state. Every one of the forty-four seeds is
already EE-fixed. Thus these are proofs over `x=m+2n`, `n>=0`, not sampled
parameter observations. All twelve fixed endpoint words and states also match.

Positive values are separate contracts. Their full tuples, lower bounds,
parities, source sections and formulas were read from the fixed old mathematics.
Each actual reply is reconstructed from its source child, and its exact target
is compared with the contract after affine substitution. The image of the entire
source progression is checked against the target domain. DFA rejection supplies
no positive nimber.

The checker records complete mex obligations, rather than evaluating SG values:
every row excludes the proposed mex, and each lower value has an exact witness.
There is no SG evaluator, recursive game tree, parameter sweep, old checker run,
CI invocation, or copying of an old verification algorithm.

## Proof-object accounting

| Newly inventoried table | Raw legal operations | Distinct rows within table | Row pairs | DFA evidence | New direct mex |
|---|---:|---:|---:|---|---|
| Q2 | 8 | 6 | 15 | 6 fixed words | 2 |
| R1 | 9 | 6 | 15 | 6 fixed words | 2 |
| H, even c>=2 | 9 | 6 | 15 | 6 EE profiles | 1 |
| L, even c>=2 | 11 | 8 | 28 | 8 EE profiles | 2 |
| S, odd d>=3 | 10 | 8 | 28 | 8 EE profiles | 1 |
| W, odd d>=3 | 12 | 10 | 45 | 10 EE profiles | 2 |
| V, odd d>=3 | 14 | 12 | 66 | 12 EE profiles | No exact V value |
| **Total** | **73** | **56** | **212** | **44 variable + 12 fixed** | **6 direct mex arguments** |

The variable-table pair counts are exactly 43 for H/L and 139 for S/W/V.
The other thirty comparisons belong to the two fixed tables. The twenty-nine
specified legal reply/application edges split as eight in the even companion
and twenty-one in the main manuscript. All nine even-companion full-domain
inclusions are checked, including `C_even -> L`. The JSON includes twenty-eight
non-fixed positive-contract domain applications overall; repeated applications
are evidence obligations, not distinct theorems.

For independent confirmation of the inherited criterion and parent accounting,
the verifier separately reconstructs the old O table (16 operations, 14 rows)
and original-parent table (18 operations, 18 rows). These are **not** counted
among the seven new tables, 73 operations, 56 new-table rows, or six new mexes.
The row totals are sums within tables and do not claim global distinctness.

## Endpoint and domain audit

The endpoint companion proves Q2 from the exact option-value set `{0,1}`.
Its two positive rows use old T2 at actual `c=2` and the separately proved old
fixed `(2,0,0,2,1)=1`. The other four rows are DFA-zero rows. R1 likewise has
exact option-value set `{0,1}`; its two positive rows use the old positive-odd
`(2,0,0,0,t)=1` theorem at `t=3` and its actual `t=1` base.

Only after these fixed proofs is the Q domain assembled as `c=2` or even
`c>=4`, and the terminal-two R domain as `t=1` or odd `t>=3`. The old lower
bounds remain unchanged. Both assemblies are disjoint and cover the required
progressions without a gap.

The actual L2 obligations are as follows.

| L2 row | Exact target or witness | Justification |
|---|---|---|
| D1 | `(2,0,0,0,2,2)=0` | DFA state 2 |
| D2, then D1 | `(1,0,0,0,2,2)=2` | Old T3 includes even c=2 |
| D6, then D1 | `(2,0,0,0,1,2)=2` | New actual R1 proof |
| D7, then D6 | `(1,2,0,0,0,1,1)=2` | Old odd-M theorem includes its actual M1 base |
| M12 | `(3,0,0,0,2,2)=1` | New H2 proof |
| Grouped zero merge, then D1 | `(2,0,0,2,2)=2` | New actual Q2 proof |
| M67, then D1 | `(2,0,0,0,4)=2` | Old short-even-R at e=4 |
| drop, then D1 | `(2,0,0,0,2)=2` | Old short-even-R includes e=2 |

H2's sole non-P row has a legal final decrement to the old
`(3,0,0,0,2,0)=1` theorem. That theorem's reparameterization `c=d-1`
really includes c=2. No H0, H1, W1, or omitted positive endpoint is assumed.

For W, the central reply uses `c=d-1`, whose minimum is 2, while its old-Q
reply uses `c=d+1`, whose minimum is 4. These are different calls with different
justifications. At d=3 the central target is exactly the L2 above. S3's central
decrement is handled by its own zero profile. All unshifted odd old calls have
d>=3; upward calls `d+2` have minimum 5.

## Mex chain, O induction, and original-parent result

The six direct mex arguments form an acyclic chain. Q2 and R1 establish the
two missing endpoints. H has five zero children and one child with a legal
value-one option, so H=1. L has zero at D1 and one at M12=H; each of its other
six children has a value-two reply, so L=2. S has seven zero children and a
terminal child with a value-one reply, so S=1. W has zero at D1 and one at
M12=S; its other eight rows each have a value-two reply, so W=2.

V has six DFA-zero rows, five other rows with their own value-two replies, and
the exact value-two row M23=W. Thus W is its unique value-two child and V!=2.
The two-edge path `O -> V -> W` is never treated as a single O option.

The fixed source's Q §36.3 supplies the exact pointwise criterion
`O_d=2 iff B_d!=2 and V_d!=2`. The independently reconstructed old O table has
the asserted central B and M89=V rows. The old actual base is
`O_1=(1,1,1,0,0,1,1,1,1)`, whose reversed/exchanged word is exactly the word
of `(1,1,1,1,3,1,1)=X_3(4,2)`. Its value two is an old accepted theorem.

The literal B reply decrements its seventh coordinate `d-1>=2`, giving
`O_(d-2)`. Its parameter lies in the positive-odd domain, and the affine rank
difference is identically `(d-1)/2 - ((d-2)-1)/2 = 1`. At d=3 it reaches the
actual O1. Since the W/V argument has no O premise, this is a well-founded
induction, not a simultaneous assumption of the desired O values.

Finally, for `P_d=(1,1,1,1,1,1,d,1,1)`:

| Original child | Actual one-step reply |
|---|---|
| D4: `(1,1,1,0,1,1,d,1,1)` | Local D5 gives `O_d=2` |
| D5: `(1,1,1,1,0,1,d,1,1)` | Local D4 gives `O_d=2` |

These are distinct parent rows throughout the domain. Each reply decrements a
positive 1 and retains both resulting internal zeros. The inherited ledger
was 13/18 for odd d>=5 and 12/18 at d=3. Exactly these two additions give:

| Domain | Closed rows | Remaining exclusions |
|---|---:|---|
| Odd d>=5 | 15/18 | D3, M23, M45 |
| d=3 | 14/18 | D3, D7, M23, M45 |

The full remaining tuples match the main manuscript, including the isolated
original D7 boundary `(1,1,1,1,1,1,2,1,1)` at d=3. The original parent's
equality is therefore still outside the accepted scope.

## Reproduction

The final command is retained without shell interpolation in
`run_02.status.json`. Equivalently, from any working directory:

```bash
python /workspace/scratch/bd9537b63cd9/om89_fresh/verify_om89.py \
  --repo /workspace/scratch/41e6a1a96562/open-math-research \
  --proof-dir /workspace/scratch/bd9537b63cd9 \
  --output /workspace/scratch/bd9537b63cd9/om89_fresh/replay
```

`--proof-dir` may instead be a directory holding the three exact manuscript
basenames directly. `--repo` need only contain the fixed commit; all old-source
reads explicitly use that commit and do not trust mutable working-tree files.
The outputs record symbolic observations and exact input hashes. Reproduction
does not need any author or Reviewer file, external package, CI, or SG program.
