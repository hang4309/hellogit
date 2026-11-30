"""Render the authored mathematical manuscript from its explicit new ledger.
This formatter performs no mathematical evaluation.
"""
from pathlib import Path
import json

ROOT=Path(__file__).parent
data=json.loads((ROOT/'m34_supports_ledger.json').read_text())
profiles=[];ids={}
for table in data['tables'].values():
    for row in table['rows']:
        p=row['profile'];key=tuple(p[k] for k in ['q','seed_exponent','r','EE','v','state'])
        if key not in ids:ids[key]='p'+str(len(profiles)+1);profiles.append((ids[key],p))
        row['profile_id']=ids[key]
start=r'''# Q: three terminal replies and one short support for original M34

**Status:** frozen auxiliary author manuscript, awaiting independent
mathematical review and fresh-context verification. The author does
not certify its own work as independently accepted.

**Fixed accepted input:**
`9b1535a18da79a7b65d1c0bd6d3033e035957f87`.
All source statements below refer to their bytes at that commit.

For every odd integer d>=3 define the local families

\[
\begin{aligned}
R_d&=(4,2,d,1,0),\\
Z_d&=(1,1,2,2,d,1,0),\\
U_d&=(1,3,1,1,d,0,1),\\
V_d&=(1,0,2,1,1,d,1,0).
\end{aligned}
\]

This note proves

\[
\boxed{G(R_d)=G(Z_d)=G(U_d)=G(V_d)=1
\qquad(d\ge3\text{ odd}).}                              \tag{1}
\]

The local family names are determined by these exact tuples; they
do not identify older families carrying the same letters. None of
the four claims assumes the value of original M34, its parent, or
the separately investigated interface (1,2,1,1,d,1).

## 1. Exact accepted contracts

The accepted [composition rules](CRIM4_COMPOSITION_GAME.md),
Sections 1-2, give every move: decrement one positive increment,
trimming only resulting leading zeros; merge adjacent increments;
or delete the final increment. Internal and trailing zeros remain
unless removed by the actual displayed move. Every reply index is
local to the displayed child.

The accepted 17-state P/N automaton has accepting states
{0,1,2,4,10,14,16}. Only the literal transitions and accepting set
in `crim4_family_automaton_check.py` are used. An accepting state
means value zero. A rejecting state supplies no exact positive value.

The four positive-value contracts used are:

| Local name | Exact target of value one | Accepted statement and domain |
|---|---|---|
| OldB2 | `(2,2,d,1,0)` | [First left merge](CRIM4_Q_FIRST_LEFT_MERGE.md), Section 2 equation (3), the specified prefix B2=(2,2), every odd d>=3 |
| OldS4 | `(1,1,1,1,d,1,0)` | [Old Theorem 3](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md#33-the-sg-1-lifting-theorem), exact OAE prefix S4 and suffix Y_d(1)=(d,1,0), odd d>=3 |
| OldH | `(3,1,1,d,0)` | [Six-left first-merge note](CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md), Section 7.2, its explicit nine-operation/eight-child all-P proof, every odd d>=3 |
| OldCor | `(4,1,1,d,0,0)` | [Old Corollary 1.1](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md#1-a-pn-lemma-for-words-with-doubled-ends), odd canonical length with initial EEE and terminal NNN |

The OldB2 contract is a specifically proved prefix, not an arbitrary
prefix rule. For OldS4, the prefix word is ENENENEN, with top rows
(4,3,2,1) and left column heights (4,3,2,1). Every odd-indexed row
length and column height is even, so this prefix is OAE. The suffix
is exactly Y_d(1), with n=1 and the unchanged odd d>=3.

OldCor has canonical length d+12, which is odd. Its first increment
4 supplies at least EEE, and its final two zero increments supply
NNN. Thus the exact hypotheses of Old Corollary 1.1 hold for every
odd d>=3. No lifting theorem for arbitrary positive SG values is used.

## 2. The short endpoint exclusion and proof method

Put T_d=(1,2,2,d,1,0). Decrementing its first 1 and trimming the
resulting leading zero gives the actual single move

\[
T_d\xrightarrow{D_1\text{ and trim}}(2,2,d,1,0)=\mathrm{OldB2}_d.
\]

The target has value one by the exact accepted contract. Therefore

\[
\boxed{G(1,2,2,d,1,0)\ne1\qquad(d\ge3\text{ odd}).}      \tag{2}
\]

No exact value of T_d is asserted. In particular, the move above
goes from the shorter T tuple to an even shorter accepted target;
there is no move from T_d to the longer Z_d. Instead, Z_d's own
D1 child is T_d, and (2) excludes that child from value one.

Every table below is complete. Each positive-coordinate decrement,
each adjacent merge and final deletion appears. Several operation
labels in a row denote exactly the same affine tuple. Any further
collision would require equal tuple lengths and simultaneous
coordinate equations (a_i-a'_i)d+(b_i-b'_i)=0. Their exact solutions
have empty intersection with odd d>=3 for all different table rows.
There are 226 such within-table pair obligations across these four
tables, including the endpoint d=3 in their domain.

For each child write its word as u E^(d+b) v. The cited DFA profile
records q=delta(0,u), r=delta(q,E^(3+b)), delta(r,EE)=r, and
s=delta(r,v). The fixed prefix u is determined by that child's
displayed tuple. Since d=3+2k for arbitrary integer k>=0, the exact
EE fixed point proves the displayed state throughout the domain.
This is a finite transition identity, not parameter sampling.

The mex inference is always the same: a P child has value zero;
every N child has the displayed literal one-move option of value
one and therefore cannot itself have value one. A zero option
exists and one is absent from the complete option set. The parent's
value is consequently one. The dependency order is accepted
contracts, then R, then Z/U/V; U and V use only accepted contracts.

## 3. R: the new all-P short support

The following complete table proves G(R_d)=1. Its word begins with
four E letters and ends NN. Every deletion except one of the final
two N letters leaves initial EE, terminal NN and even length, so
is P by Old Lemma 1. Those last two deletions coincide at
(4,2,d,1). The prefix (4,2) reaches state 2, and an odd E block
followed by NEN returns to accepting state 2. Thus that final
child is P as well. The full table also checks its exact profile.
'''

sections={
 'R':('3.1','R'), 'Z':('4.1','Z'), 'U':('5.1','U'), 'V':('6.1','V')
}
reply_sources={
 'OldB2':'OldB2, Section 1', 'OldS4':'OldS4, exact OAE suffix call',
 'OldH':'OldH, accepted first-merge Section 7.2',
 'OldCor':'OldCor, exact EEE/NNN call', 'R':'R, already proved in Section 3'
}
pieces=[start]
for name,table in data['tables'].items():
    if name=='Z':pieces.append(r'''
## 4. Z: the terminal-zero reply after merging the two middle ones

There are three N children. The first is T_d and uses (2).
The D3 child decrements its fourth coordinate, the 2, to OldS4.
The M23 child merges its initial 1 and 3, reaching the already
proved R_d. Every other child is P.
''')
    if name=='U':pieces.append(r'''
## 5. U: the penultimate-zero reply after the 1+2 merge

There are four N children. The first-decrement child drops its
last 1 to OldH. The final-deletion child decrements its first 1
and trims, reaching the same OldH. The D7 and M12 children reach
OldCor by M12 and D6 respectively. These are separate literal
one-move replies; no common positive value for the N children
themselves is assumed.
''')
    if name=='V':pieces.append(r'''
## 6. V: the first internal-zero terminal reply

Only M12=M23 is N. Its child (1,2,1,1,d,1,0) decrements the 2
at coordinate 2 to OldS4. All other children are P. In D1, decrementing the initial 1
creates two leading zeros, both removed by the required leading
trim. In M12=M23 the original zero is removed by an actual
adjacent merge. Other internal zeros are retained.
''')
    sec,_=sections[name]
    countp=sum(x['is_P'] for x in table['rows']);countn=len(table['rows'])-countp
    pieces.append(f'\n### {sec} Complete {name} table: `{table["parent_tuple"]}`\n\n')
    pieces.append(f'Domain: odd d>=3. {table["raw_operations"]} raw operations, {table["distinct_children"]} distinct children: {countp} P and {countn} N.\n\n')
    pieces.append('| Operation(s) | Exact child | State / profile | Exclusion of SG 1 |\n|---|---|---|---|\n')
    for row in table['rows']:
        if row['is_P']:claim='P, hence SG 0'
        else:
            rp=row['reply'];claim=f'{rp["operation"]} to `{rp["tuple"]}` = 1 ({reply_sources[rp["target_name"]]})'
        pieces.append(f'| {", ".join(row["ops"])} | `{row["tuple"]}` | {row["profile"]["state"]} / {row["profile_id"]} | {claim} |\n')
    pieces.append(f'\nThe table contains a P option of value zero. Every N option, if\nany, has the stated value-one reply and cannot itself have value\none. Hence G({name}_d)=1 for every odd d>=3.\n')

pieces.append(r'''
## 7. Exact application to the original M34 children

Let L_d=(1,1,2,1,1,d,1,1), the original M34 child of X_d(6,2).
The three support values proved here give these actual replies:

| Local L move | Resulting L child | Actual reply to this note's SG-1 support |
|---|---|---|
| D2 | `(1,0,2,1,1,d,1,1)` | D8, decrement the final 1, to V_d |
| M23 | `(1,3,1,1,d,1,1)` | D6, decrement the penultimate 1, to U_d |
| M45 | `(1,1,2,2,d,1,1)` | D7, decrement the final 1, to Z_d |

In particular, the U reply decrements the penultimate 1, not the
final 1. These three L children are excluded from value one.
No complete value of L follows from this auxiliary note alone;
its remaining children and endpoint interface are separate obligations.

## 8. Endpoint and scope audit

At d=3 all accepted positive targets retain their unchanged odd
parameter 3, inside every stated domain. The only shifted parameter
in the new complete tables is d-1 in a central-decrement child, or
d+1/d+2 in a merge child. Those rows are classified directly by
their own exact DFA profiles; no positive theorem is invoked at
d-1=2 or outside an accepted range. Seed E exponents are 2,3,4,5.
The internal and final zeros are retained exactly as the game rules
require, and the affine collision accounting covers d=3.

R has only P children. Z uses R and exact accepted contracts.
U and V use accepted contracts only. No dependency points back
to L_d, its original parent, the separate interface candidate,
or another unresolved original-parent row. There is no induction
in d and no exact positive value assumed for T_d.

This note closes exactly the four support values (1) and the
endpoint exclusion (2). It does not prove the original-parent
SG=2, general Q exclusion, exact Q=3 or a staircase conclusion.

## Appendix A. Exact finite DFA profiles

Each row's own prefix u is recovered from its displayed tuple,
and q=delta(0,u). Different prefixes can share a profile when they
reach the same q. The seed is d=3; all d=3+2k follow from the
displayed EE fixed point.

| Profile | q | Seed E exponent 3+b | r | delta(r,EE) | Tail v | Final state |
|---|---:|---:|---:|---:|---|---:|
''')
for name,p in profiles:
    pieces.append(f'| {name} | {p["q"]} | {p["seed_exponent"]} | {p["r"]} | {p["EE"]} | `{p["v"]}` | {p["state"]} |\n')
pieces.append(r'''
## Appendix B. Exact accepted-source hashes

These are immutable accepted sources at the fixed commit stated
above. The old automaton program is never imported or executed.
Only its literal transition data are read. Author execution logs
and machine ledgers are separate provenance artifacts and are
not embedded in this mathematical manuscript.

| Accepted source | SHA-256 |
|---|---|
''')
for path,h in data['source_sha256'].items():pieces.append(f'| `{path}` | `{h}` |\n')
(ROOT/'CRIM4_Q_M34_TERMINAL_SUPPORTS.md').write_text(''.join(pieces))
print('Wrote mathematical manuscript; author execution statements remain separate.')
