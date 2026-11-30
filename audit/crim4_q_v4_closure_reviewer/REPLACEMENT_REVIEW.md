# Independent review: K/H replacement proof

## Verdict and immutable scope

**APPROVE**, with one nonblocking P2 notation issue.

Approval applies only to draft SHA-256
`95c478316907b8741ecbb61469797549ae59ab86b692cec53825460513e2e668`,
read from `/workspace/scratch/261f044369bd/q_r_replacement_draft.md`,
against fixed repository commit
`064d7b7d2f1e389a07e329b8e4357ba1e5895bed`.
The hash was recomputed before the draft was read. The repository was at
that HEAD and clean at entry. No repository file was edited.

The approved mathematical conclusions are exactly

- `G(3,0,c,3)=2` for every even `c>=2`;
- `G(3,0,d,2,1)=2` for every odd `d>=3`.

This review does not approve a subsequent R- or A-prefix theorem, the
general Q conjecture, or the staircase conjecture.

## Role and method

The reviewer did not author this proof or modify it. The established
source theorem statements were read using `git show` at the fixed commit.
An additional independent reviewer checked exact source domains and
dependency logic, also hashing before reading, and found no blocking issue.

The reviewer independently wrote and executed `check_replacement.py`.
It implements the three composition move operators directly from
`CRIM4_COMPOSITION_GAME.md`, uses affine increments in an arbitrary integer
`h>=0`, and uses the four-state transition fragment stated in Old Lemma 1.
The script never imports old test code or evaluates an SG recursion. It
does not iterate over parameter values. Equality collisions among distinct
symbolic children are solved as exact affine equations, so special boundary
collisions cannot be hidden by a generic child count.

The executed command was:

```text
python3 /workspace/scratch/261f044369bd/r_reviewer_bM4Cvl/check_replacement.py
```

It exited with status 0 and produced `replacement_observations.json`, which
records observed child expressions, operation aliases, state results,
reply identities, source hashes, and domain substitutions. This result is
evidence for the finite symbolic obligations; mathematical induction and
the accepted old theorems supply the unbounded conclusion.

## Observed checks

| Family | Raw legal operation types | Distinct children |
|---|---:|---:|
| `V_c=(3,0,c,2)`, even `c>=2` | 7 | 6 |
| `T=(3,0,0,2)` | 6 | 4 |
| `L=(3,0,3)` | 5 | 4 |
| `B=(3,0,0,3)` | 6 | 4 |
| `K_c=(3,0,c,3)`, even `c>=2` | 7 | 6 |
| `H_d=(3,0,d,2,1)`, odd `d>=3` | 9 | 8 |
| `N_d=(3,0,d,2,0)`, odd `d>=3` | 8 | 6 |

Every displayed child set equals the independently generated one-step
set. Both merges beside a single zero coincide as stated. In T and B,
all three adjacent merges coincide. In the NN witness, the final merge
and final deletion coincide as required. There are no further collisions
for nonnegative integer h.

The fixed DFA fragment is closed on `{2,4,5,8}` and EE acts as the identity
on all four states. This was checked as an exact finite transformation,
then used to handle each arbitrary even run `2h+b`. All five P-child
families in V end at state 2. The short bases' new P assertions and H's
zero witness also end at state 2. These are P certificates, not assertions
that automaton state 2 means SG 2.

The script checked eleven claimed replies by applying exactly the stated
single composition operation and comparing the resulting affine tuples.
It also checked eight affine source-domain obligations and the fixed bare
F base's parameters. It computed no new position's SG value by recursion.

## Short bases and induction

The complete fixed option-value sets are:

- V: `{0,2}`, using old U for its unique non-P child;
- T: `{0,2}`, using old `M_2=0` and bare `F_(3,2)(0)=2`;
- L: `{0,1,2}`, using old `(2,0,3)=1`, the fixed odd-width rectangle,
  and the two P children;
- B: `{0,1,3}`, using old `M_3=3` and the preceding T and L.

Thus the displayed mex conclusions V=1, T=1, L=3, and B=2 follow from
complete sets of established facts. These bases are not assumed finite
values or values recovered from an SG program.

At K_2, the central-decrement child `(3,0,1,3)` decrements its 1 to B.
For every even c>=4, the corresponding reply reaches K_(c-2), whose
parameter remains even and at least 2. The rank decreases by exactly 2.
The other no-two replies are legal and use fixed results in scope. The
V child supplies value 1 and final deletion supplies value 0. This is a
well-founded complete mex induction.

## NN value-one witness

For `N_d=(3,0,d,2,0)`, the whole word begins EEE, ends exactly NN,
and has odd length `d+10`. The five distinct nonexceptional children
retain EE/NN and have even length. The two exceptional terminal-N
operations both yield `(3,0,d,2)`. The independent DFA computation
returns accepting state 2 for all six distinct children.

This validates the claimed all-options-P argument. It does not apply the
NNN-only corollary to an NN word, and does not require any positive-value
prefix-preservation assertion. Hence the SG-1 witness used in H is sound.

## Exact source boundaries

All source statements were checked at the fixed commit:

| Use | Actual source and domain | Smallest relevant target |
|---|---|---|
| `(2,0,c)=2` | Four I.2, positive even c | c=2 |
| `(3,c)=2` | Four I.3, positive even c | c=2 |
| `U_c=2` | Four I.4.1, even c>=2 | c=2 in V; c=4 in H |
| `W_d=2` | Four I.4.3, odd d>=3 | d=3 |
| `(2,0,d,2)=2` | Support Section 4, odd d>=3 | d=3 |
| `F_(3,2)(0)=2` | Old Theorem 4, d>=3, k>=1, q>=0, d+k odd | (3,2,0) |
| bare `E_(d+3)(0)=2` | Old Lemma 6.2, even parameter>=4 | E_6(0) |

At H_3 the targets are Support at 3, U_4, W_3, bare E_6(0), and K_2.
All are in their exact domains. In particular `(d+3,2,1)` is a bare
old E-family position; it has no R prefix and does not import the new
R-prefixed E theorem that this proof will later support.

The dependency order is fixed inputs, then V/T/L/B, then K induction,
then H. There is no backward dependence on R E/J/X or A E/X.

## Findings by severity

- **P0: none found.** No false mathematical claim or proof-breaking
  completeness/domain/induction defect was observed.
- **P1: none found.** No scoped bypass or blocking evidence defect was
  observed.
- **P2: notation only.** The input table describes Old Theorem 4's final
  parameter as `t=0`; that source names it `q`. The displayed
  `F_(3,2)(0)` and `(3,0,0,1)` are unambiguous. This does not affect any
  proof step or the approval of this hash.

No hidden holdout is applicable: the artifact is a mathematical proof,
not a learned detector or benchmark. No old tests, CI, SG evaluator,
recursive game-tree expansion, parameter sweep, or old-lemma reproof was
performed.
