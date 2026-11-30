# Independent auxiliary mathematical judgment

## Verdict and exact scope

**Accepted for its advertised mathematical scope.** The frozen auxiliary
proof establishes, for every odd integer d >= 3, the exact value one of
V, J, P3, P4, T1, T2, T3 and T4 as defined in that proof. I found no P0,
P1 or P2 mathematical defect in those eight claims. This judgment does
not yet certify the original D6 parent or any publication changes.

Frozen input: `CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md`, SHA-256
`45b163fbb4c7951a0822659eb09737f31e5b6044fcd5147b267747a67b3e21de`.
Its hash was checked before its contents were read. Fixed accepted
source commit: `6eacee8f915d56d170e84354bb65e81f395f6e90`.

## Independent checks and observations

I wrote and actually executed `verify_auxiliary.py`. It constructs the
complete one-step move tables of only the eight explicitly named parents.
It compares each generated child and every operation label directly with
the frozen mathematical table, including leading-zero trimming and the
retention of internal and trailing zeros. It applies each prescribed
reply directly; it never constructs a second-generation move table.

| Family | Raw operations | Distinct children | P children | N children with a checked reply |
|---|---:|---:|---:|---:|
| V | 11 | 8 | 7 | 1 |
| J | 10 | 8 | 7 | 1 |
| P3 | 11 | 8 | 8 | 0 |
| P4 | 10 | 8 | 8 | 0 |
| T1 | 15 | 12 | 11 | 1 |
| T2 | 15 | 12 | 9 | 3 |
| T3 | 14 | 12 | 11 | 1 |
| T4 | 14 | 12 | 9 | 3 |
| Total | 100 | 80 | 70 | 10 |

For each family, all pairs of different listed affine child tuples were
checked by solving their coordinate equality equations exactly. The
376 pairwise obligations have no solution in odd d >= 3. This checks
the endpoint d = 3 as part of the full domain, without sampling it or
any other parameter.

For every row I derived its own fixed prefix u, offset b, and fixed
tail v from the actual child tuple. The script independently verified
q = delta(0,u), r = delta(q,E^(3+b)), delta(r,EE) = r and
s = delta(r,v), comparing all fields with the displayed profile.
The equation d = 3 + 2k then proves the asserted state for arbitrary
integer k >= 0. Exactly 70 rows terminate in accepting states and
therefore have value zero. No positive value was inferred from a
rejecting state.

The 10 rejecting rows each have the stated single legal reply to an
exact value-one target. The targets are the two accepted OAE calls or
an earlier auxiliary family. The order
OldRect, OldS4; V, J, P3, P4; T1, T2, T3, T4 is acyclic. In particular,
none of the new supports assumes H_d or an original-parent candidate.

## Positive-value source hypotheses

The only external exact positive-value theorem used is accepted Old
Theorem 3 in `research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, section 3.3.
Both calls have the exact suffix (d,1,0), so n = 1 is odd and positive
and the original d remains odd and at least three.

I independently reconstructed the two prefixes geometrically:

| Target | Prefix word | Rows from top | Columns from left |
|---|---|---|---|
| OldRect = (2,0,d,1,0) | EENN | (2,2) | (2,2) |
| OldS4 = (1,1,1,1,d,1,0) | ENENENEN | (4,3,2,1) | (4,3,2,1) |

Every odd-indexed row length and column height is even. Concatenating
the canonical prefix word with the exact suffix reproduces the stated
increment tuple. This invokes the restricted suffix theorem within its
actual domain, rather than a general positive-value preservation claim.

The central decrement children contain d-1 >= 2, but all these children
are P by their own DFA identities. No exact positive-value theorem is
called at d-1, so the endpoint d = 3 creates no c = 2 domain extension.

## Mathematical inference

Every one of the eight complete tables contains at least one P child.
All its other children have a legal option of value one; by the mex
definition those children cannot themselves have value one. Hence zero
occurs among the options and one does not, establishing value one for
the parent. Applying this argument in the displayed finite dependency
order proves all eight claims without induction in d or a circular
same-task hypothesis.

## Actual execution and role separation

Run `runs/AUX_01` exited 0 and had empty stderr. Its checker SHA-256 is
`bf3cc84e50b49a4fb0293fc5ddb6e51bdf829511fbf57938dc9cdea1bb204d32`;
its actual stdout SHA-256 is
`5480254298007bafb8b51a351f7049648fc5bd300037f658491611475ce7d77e`.
The frozen executed script, stdout, stderr, exit status and execution
receipt are retained. There were no failed checker runs or revisions
before this auxiliary judgment.

Accepted source bytes were retrieved only with git show at the fixed
commit and are bound in `INPUT_HASH_MANIFEST.json`. The old DFA file was
read through AST literal extraction only; no old program was executed
or imported. No SG solver, SG recursion, game-tree expansion, parameter
sampling, old test, old certificate or CI was run.

Before this judgment I read no author checker, machine ledger or
execution artifact, no reviewer artifact or report, and no root
publication summary. Author-quoted output inside the permitted proof
was treated only as a claim, never as verification evidence. The main
author folder remains unread pending its frozen hash handoff.
