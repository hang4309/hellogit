"""Assemble the draft from the new symbolic ledger; performs no mathematics."""
import json
from pathlib import Path

ROOT=Path(__file__).parent
data=json.loads((ROOT/'d6_terminal_supports_ledger.json').read_text())
ledger=data['ledger']

def atom(x):
    a,b=x
    if a == 0:
        return str(b)
    assert a == 1
    return 'd'+('+'+str(b) if b > 0 else str(b) if b < 0 else '')

def tup(xs):
    return '('+','.join(atom(x) for x in xs)+')'

profiles={}
for family in ledger.values():
    for row in family['rows']:
        p=row['profile']
        key=(p['q'],p['seed'],p['r'],p['ee'],p['tail'],p['state'])
        profiles.setdefault(key,'p'+str(len(profiles)+1))

lines=[r'''# Q: eight terminal-zero supports for the original D6 child

**Status:** frozen auxiliary author draft, awaiting independent review.
The author execution records are provenance, not an independent verdict.
The fixed accepted repository source is
`6eacee8f915d56d170e84354bb65e81f395f6e90`.

Every parameter below is an arbitrary odd integer d>=3. Define

\[
\begin{aligned}
V_d&=(1,0,1,0,d,1,0),&J_d&=(2,1,0,d,1,0),\\
P3_d&=(3,0,1,0,d,1,0),&P4_d&=(4,1,0,d,1,0),\\
T1_d&=(1,0,1,1,1,0,d,1,0),\\
T2_d&=(1,1,1,0,1,0,d,1,0),\\
T3_d&=(2,1,1,1,0,d,1,0),\\
T4_d&=(1,1,2,1,0,d,1,0).
\end{aligned}
\]

This note proves the eight unconditional statements

\[
\boxed{G(V_d)=G(J_d)=G(P3_d)=G(P4_d)
=G(T1_d)=G(T2_d)=G(T3_d)=G(T4_d)=1
\quad(d\ge3\text{ odd}).}
\tag{1}
\]

The labels P3 and P4 are local support names. They are not claims
about original-parent move numbers or about any older family bearing
a similar name. T1,T2,T3,T4 supply respectively the final-decrement
replies for the local D2,D4,M12,M34 rows of
H_d=(1^5,0,d,1,1). The complete H theorem is outside this auxiliary
note; no value of H, of X_d(6,2), of general Q, or of a staircase is
assumed here.

## 1. Accepted inputs and exact positive-value calls

The accepted [composition rules](CRIM4_COMPOSITION_GAME.md), Sections
1-2, give all moves: decrement any positive increment, trimming only
leading zeros; merge adjacent increments; delete the final increment.
Internal and trailing zeros remain. Every move label in a reply is
local to the displayed child.

The accepted 17-state P/N DFA is read from the literal `TRANSITIONS`
and the literal set inside `ACCEPTING` in
`crim4_family_automaton_check.py`, through Python AST parsing only.
Its accepting states are {0,1,2,4,10,14,16}. Accepting means SG 0;
a rejecting state alone supplies no exact positive value.

The sole accepted positive-value theorem invoked is
[Old Theorem 3](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md#33-the-sg-1-lifting-theorem):

\[
G\bigl(\mu\diamond(d,1^n,0)\bigr)=1
\quad(\mu\text{ OAE},\ d\ge3\text{ odd},\ n\ge1\text{ odd}).
\]

Only n=1 and the following two fixed OAE prefixes are used:

| Name | Exact target | Prefix word | Prefix top-to-bottom rows | Prefix left-to-right column heights |
|---|---|---|---|---|
| OldRect | `(2,0,d,1,0)` | `EE NN` | `(2,2)` | `(2,2)` |
| OldS4 | `(1,1,1,1,d,1,0)` | `ENEN ENEN` | `(4,3,2,1)` | `(4,3,2,1)` |

Spaces separate OAE tiles and are not letters. In each prefix every
odd-indexed row length and odd-indexed column height is even, directly
verifying the OAE definition. The suffix in both calls is exactly
Y_d(1)=(d,1,0), with its original odd d>=3. Therefore both targets
have value one, including at d=3. No assertion that an OAE prefix
preserves arbitrary positive values is used.

## 2. Uniform classification and complete-table proof rule

For any child tuple x, write its canonical word as
u E^(d+b) v, where u is the fixed word before its unique variable
increment and v includes the N immediately after that increment.
The profile attached to its row records

\[
q=\delta(0,u),\qquad r=\delta(q,E^{3+b}),\qquad
\delta(r,EE)=r,\qquad s=\delta(r,v).
\]

Since every allowed d is 3+2k with k>=0, the displayed EE fixed point
proves the final state s on the whole domain. Seed exponents are
2,3,4; all are nonnegative. This is an exact finite transition
identity, not parameter sampling.

Each table below lists every positive decrement, every adjacent
merge, and the final deletion. Several operation labels in one row
mean identical affine child tuples. For different rows, equality
would require matching lengths and all coordinate equations
(a_i-a'_i)d+(b_i-b'_i)=0. The new checker solves these equations
exactly: every pair is unequal throughout odd d>=3. Thus the listed
collisions are exhaustive, including at d=3.

The complete mex rule used for each family is the following. A P row
is an option of value zero. Every N row has the displayed single
legal move to a position already known to have value one, so that N
child cannot itself have value one. A zero option exists and no option
has value one; hence the parent has value one.

The dependency order is

\[
\text{OldRect,OldS4};\quad V,J,P3,P4;\quad T1,T2,T3,T4.
\]

There is no induction in d and no dependency on any additional
same-task draft.
''']

for index,(name,family) in enumerate(ledger.items(),start=3):
    rows=family['rows']
    pcount=sum(row['profile']['status']=='P' for row in rows)
    ncount=len(rows)-pcount
    lines.append(f"\n## {index}. {name}: `{tup(family['parent'])}`\n\n")
    lines.append(f"Domain: odd d>=3. There are {family['raw_count']} raw operations and {len(rows)} distinct children: {pcount} P and {ncount} N.\n\n")
    lines.append('| Operation(s) | Exact child | State / profile | Exclusion of SG 1 |\n|---|---|---|---|\n')
    for row in rows:
        p=row['profile']
        key=(p['q'],p['seed'],p['r'],p['ee'],p['tail'],p['state'])
        if p['status']=='P':
            why='P, hence SG 0'
        else:
            r=row['reply']
            why=f"{r['move']} to `{tup(r['target'])}` = 1 ({r['target_name']})"
        lines.append(f"| {', '.join(row['ops'])} | `{tup(row['child'])}` | {p['state']} / {profiles[key]} | {why} |\n")
    lines.append(f"\nThe table contains a P option, and every N option has the stated value-one reply. Thus G({name}_d)=1 for every odd d>=3.\n")

lines.append(r'''
## 11. The shared long-support reply and endpoint accounting

The common N child in the four T tables is

\[
X_d=(1,1,1,1,0,d,1,0).
\]

Its local M45 merges the fourth 1 with the fifth 0 and gives exactly
(1,1,1,1,d,1,0)=OldS4. This is one legal move; its zero is internal
and is removed by that merge. It is not deleted by a normalization
rule. The local M56 would give the same target, but only M45 is used
as the prescribed reply.

Every central decrement row has variable increment d-1>=2 and is
classified P by its displayed seed/EE profile. No positive-value
theorem is called at parameter d-1. All accepted positive-value calls
retain d>=3 odd. Therefore (1) has its full advertised domain,
including d=3, without an endpoint exception.

## Appendix A. Exact DFA profiles

For each row the q value is the state after its own fixed prefix u,
recoverable from the complete child tuple. The machine-readable
ledger additionally records that prefix string for every row.
All profiles have seed parameter m=3.

| Profile | q | Seed E exponent 3+b | r | delta(r,EE) | Exact tail v | Last state |
|---|---:|---:|---:|---:|---|---:|
''')
for key,label in profiles.items():
    q,seed,r,ee,tail,state=key
    lines.append(f'| {label} | {q} | {seed} | {r} | {ee} | `{tail}` | {state} |\n')

lines.append(r'''
## Appendix B. Provenance and fixed source binding

The new `check_d6_terminal_supports.py` constructs only the complete
one-step tables of the eight named parents above. It applies each
prescribed reply directly, without constructing a child table or
searching for a reply. It checks all listed affine collisions,
row-specific seed/EE identities, reply equalities, earlier-support
dependencies, and the exact two fixed OAE prefixes. It reads the old
DFA only as AST literal data. It contains no SG evaluator, SG
recursion, game-tree expansion, parameter sampling or sweep, and
does not execute any old checker, certificate, test, or CI.

The actual author run exited with code 0 and reported:

```text
{"distinct_children": 80, "families": 8, "literal_nonP_replies": 10, "raw_operations": 100}
Author provenance only: stated symbolic table, collision, DFA, and literal-reply obligations hold. No independent-review conclusion is asserted.
```

The JSON ledger retains every tuple, grouped operation, fixed prefix,
DFA profile, and prescribed reply. Earlier drafting runs and the
rejected OAE-prefix candidate are preserved separately in the author
provenance directory. These author checks guard transcription; the
infinite inference is the EE fixed-point proof and complete mex
argument stated above. Independent review is still required.

Accepted source files at the fixed commit are bound by these SHA-256
digests:

| Accepted source | SHA-256 |
|---|---|
''')
for name,digest in data['sources'].items():
    lines.append(f'| `{name}` | `{digest}` |\n')

(ROOT/'CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md').write_text(''.join(lines))
