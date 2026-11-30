"""Two new complete mex arguments; eight specified reply identities."""
from pathlib import Path
import json,hashlib
HERE=Path(__file__).parent
ROOT=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
GAP=Path('/workspace/scratch/ed9e1de5dec9/q_d4_gap_author/frozen/CRIM4_Q_D4_GAP_S_SUPPORT.md')
assert hashlib.sha256(GAP.read_bytes()).hexdigest()=='d07d2a06fa4c053b164677d5bb51c3ca5d9579a18d6ac504b446891f5f8b063c'
tables=json.loads((HERE/'run_01/stdout.txt').read_text())
def e(x):
    return tuple((1,int(v[1:] or '0')) if isinstance(v,str) else (0,v) for v in x)
def move(x,op):
    y=list(x)
    if op=='drop':return tuple(y[:-1])
    if op.startswith('D'):
        i=int(op[1:])-1;a,b=y[i];assert a*3+b>0;y[i]=(a,b-1)
        while y and y[0]==(0,0):y.pop(0)
    else:
        i=int(op[1])-1;j=int(op[2])-1;assert j==i+1
        y[i]=(y[i][0]+y[j][0],y[i][1]+y[j][1]);y.pop(j)
    return tuple(y)
checks=[
 ('J D4',(1,0,2,'d-1'),'M12',(1,2,'d-1')),
 ('W D4',(1,0,0,1,'d',0),'drop',(1,0,0,1,'d')),
 ('W D5',(1,0,0,2,'d-1',0),'drop',(1,0,0,2,'d-1')),
 ('W zero merge',(1,0,2,'d',0),'drop',(1,0,2,'d')),
 ('W M56/drop',(1,0,0,2,'d'),'D5',(1,0,0,2,'d-1')),
 ('B U3',(1,0,0,1,1,'d',0),'M45',(1,0,0,2,'d',0)),
 ('B U4',(1,0,1,1,'d',1),'M12',(1,1,1,'d',1)),
 ('B U5',(1,0,0,1,'d+1',1),'M56',(1,0,0,1,'d+2')),
]
for label,child,op,target in checks:
    assert move(e(child),op)==e(target),label
info={
 ('J','D1'):'3 by S2 Section 2.2: (2,d), positive odd d',
 ('J','D3'):'2 by Four II.2: (1,0,1,d), positive odd d',
 ('J','D4'):'M12 to old (1,2,d-1)=1, even d-1>=2',
 ('J','M12'):'2 by Four III.3 (3.1): (1,2,d), positive odd d',
 ('J','M34'):'3 by S2 Section 2.2: (1,0,d+2), positive odd d+2',
 ('J','drop'):'P, value 0',
 ('W','D1'):'P, value 0',
 ('W','D4'):'drop to old H_d=(1,0,0,1,d)=1',
 ('W','D5'):'drop to companion S_(d-1)=1',
 ('W','M12'):'drop to new J_d=1',
 ('W','M45'):'3 by Four III.2 (2.3), parameter d+2 odd',
 ('W','M56'):'D5 to companion S_(d-1)=1',
}
lines=[r'''# Q: an odd terminal support reduces the D4 short gap to two conditions

**Status:** author proof awaiting independent mathematical review.
**Fixed accepted input:** `b7084d4cd0c3bdc12126109f3278a7b51a7d896c`.

For arbitrary odd integers d>=3, define

$$J_d=(1,0,2,d),\qquad W_d=(1,0,0,2,d,0).$$

We prove

$$\boxed{G(J_d)=G(W_d)=1\qquad(d\ge3\text{ odd}).}\tag{1}$$

Then the actual M45 reply from U3=(1,0,0,1,1,d,0) reaches W_d,
proving G(U3)!=1. Together with two old-value replies below, this
reduces the companion's five-condition B test to exactly two
unsettled exclusions. No value of B, the larger endpoint A,
original D4 H, the original parent, or general Q is assigned here.

## 1. Source contracts and the separately frozen dependency

[Game](CRIM4_COMPOSITION_GAME.md), Sections 1-2, gives positive
decrement with leading-zero trimming, adjacent merge, and final
deletion. Internal and final zeros remain. Every reply index below
belongs to its displayed child.

The companion [even short support](CRIM4_Q_D4_GAP_S_SUPPORT.md)
has frozen SHA-256
`d07d2a06fa4c053b164677d5bb51c3ca5d9579a18d6ac504b446891f5f8b063c`.
It proves S_c=(1,0,0,2,c)=1 for all even c>=0, with the actual S0
base. Its complete ten-child B table and five-condition equivalence
are reused unchanged. That manuscript uses no J,W or any theorem
in this supplement. The present proof is conditional only on its
separate mathematical acceptance and the accepted inputs below.

| Abbreviation | Exact accepted value | Source and domain used |
|---|---|---|
| S2Rows | G(2,t)=G(1,0,t)=3 | [S2](CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md), Section 2.2; positive odd t=d or d+2 |
| Pold | G(1,0,1,d)=2 | [Four](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md), Part II Section 2; positive odd d |
| Yold | G(1,2,t)=2 for odd t>=1, 1 for even t>=0 | Four Part III Section 3, equation (3.1); t=d and t=d-1>=2 |
| Hold | G(1,0,0,1,t)=1 for positive odd t | Four Part II Section 2, equation (2.2); t=d and d+2 |
| Brect | G(1,0,0,t,0)=3 for positive odd t | Four Part III Section 2, equation (2.3); t=d+2>=5 |
| Three | G(1,1,1,d,1)=1 for positive odd d | [Three-left interface](CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md), equation (1); same d>=3 |

The accepted 17-state DFA is used solely for P/N. It starts at 0,
has transition columns E,N and accepting states {0,1,2,4,10,14,16}.
The literal data are read by AST, not by executing the old program.
A rejecting state gives no positive nimber. Every non-P row below
has either an exact accepted value other than 1, or a specified
legal move to value 1. Both full tables therefore have a zero
option and omit 1, which proves their mex is 1.

## 2. All-parameter profile and collision convention

Each variable tuple has word u E^(d+b) v. The table records
q=delta(0,u), r=delta(q,E^(3+b)), delta(r,EE)=r and final state
delta(r,v). Since d=3+2k for arbitrary k>=0, this proves each
listed state for the entire domain. The fixed drop word of J is
read directly. No parameter is sampled or extrapolated.

For distinct displayed rows, equality is tested by all affine
coordinate equations with equal tuple length, intersected with
odd d>=3. All 15 pairs for each table are unequal throughout that
domain. The grouped zero merges and final merge/drop are exactly
the duplicate groups shown; no additional endpoint collision occurs.
''']
for sec,(name,t) in enumerate(tables.items(),3):
    lines += [f'## {sec}. Complete {name} table: `{t["parent"]}`\n',f'{t["raw"]} raw operations, {t["distinct"]} distinct children: {t["P"]} P and {t["distinct"]-t["P"]} N.\n','| Operation(s) | Exact child | DFA state | Complete exclusion of one |\n|---|---|---:|---|']
    for r in t['rows']:
        lines.append(f'| {", ".join(r["operations"])} | `{r["child"]}` | {r["state"]} | {info[(name,r["operations"][0])]} |')
    lines.append('\nAll legal positive decrements, adjacent merges, and final deletion are listed. The full option set contains zero and omits one, so this family has SG 1.\n')
    lines.append('| Operation(s) | Prefix u | q | 3+b | r=delta(r,EE) | Tail v | Final state |\n|---|---|---:|---:|---:|---|---:|')
    for r in t['rows']:
        if 'word' in r:lines.append(f'| {", ".join(r["operations"])} | fixed `{r["word"]}` | - | - | - | - | {r["state"]} |')
        else:lines.append(f'| {", ".join(r["operations"])} | `{r["prefix"]}` | {r["q"]} | {r["base_exponent"]} | {r["r"]} | `{r["tail"]}` | {r["state"]} |')
    lines.append('')
lines += [r'''## 5. Actual moves, least parameter, and dependency direction

In J's D1 operation both the new first zero and the following old
zero are trimmed. In W's D1 operation all three leading zeros are
trimmed, leaving (2,d,0). Only leading zeros are removed this way.

The J central child has even parameter d-1>=2. M12 merges 1+0,
reaching (1,2,d-1), within Yold's full even domain. This proves J
without an induction or a value at J1. W then uses the already
proved J as a reply from its common zero-merge child.

W's D5 child is (1,0,0,2,d-1,0); deleting its final zero gives
exactly S_(d-1). Its common M56/drop child is S_d at an odd
parameter; decrementing that child's fifth coordinate reaches the
same S_(d-1). No value for odd S_d is asserted. The companion S
theorem is only called at even d-1>=2, including S2 when d=3.
The other new supports use old odd-domain values at d>=3 or d+2>=5.
No theorem restricted to even c>=4 is applied at c=2.

The dependency graph is accepted old inputs -> J, and accepted
inputs plus the independent even S theorem plus J -> W. Then W
feeds the U3 exclusion below. There is no backward dependence on
B, A, H, or a later positive-value assertion.

## 6. The remaining B test has two unresolved children

Write B_d=(1,0,0,1,1,d,1). Its full 12-operation/10-child table
in the frozen companion has two P rows; three other rows already
avoid 1; and five unresolved rows U1,...,U5. The following three
literal replies settle U3,U4,U5:

| B child | One legal reply | Proven value of target |
|---|---|---|
| U3=(1,0,0,1,1,d,0) | M45 -> W_d=(1,0,0,2,d,0) | 1, equation (1) |
| U4=(1,0,1,1,d,1) | M12 -> (1,1,1,d,1) | 1, Three at odd d>=3 |
| U5=(1,0,0,1,d+1,1) | M56 -> (1,0,0,1,d+2) | 1, Hold at odd d+2>=5 |

Each of these three children therefore differs from 1. Reusing
the companion's complete table gives the sharpened exact theorem

$$\boxed{G(B_d)=1\quad\Longleftrightarrow\quad
G(1,0,0,1,0,d,1)\ne1\ \text{and}\
G(1,0,0,1,1,d-1,1)\ne1.}\tag{2}$$

Equivalently, B_d differs from 1 exactly when at least one of these
two remaining children has value 1. Neither alternative is proved
here. The earlier five-condition and three-condition formulations
remain logically valid stages of the reduction; equation (2) is
the current sharper statement. This supplement does not turn a
child's having an SG-1 reply into any exclusion of value 2 or 3.

## 7. Evidence boundary

The new mathematical checks concern exactly two named one-step
tables (16 raw operations, 12 distinct successors, 30 pair
comparisons) and the eight specified reply identities above.
There is no SG evaluator, recursive game expansion, parameter
sampling/sweep, execution of old programs/tests/certificates, or CI.
This author object requires separate Reviewer and fresh-context
Verifier acceptance. The full earlier frozen manuscripts are not
edited to erase their intermediate states or prior unsuccessful
candidate routes.

### Accepted source hashes

| Source | SHA-256 |
|---|---|
''']
sources={}
for rel in ['research/CRIM4_COMPOSITION_GAME.md','research/crim4_family_automaton_check.py','research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md','research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md','research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md']:
    h=hashlib.sha256((ROOT/rel).read_bytes()).hexdigest();sources[rel]=h;lines.append(f'| `{rel}` | `{h}` |')
proof='\n'.join(lines)+'\n';name='CRIM4_Q_D4_ODD_GAP_REPLIES.md'
(HERE/name).write_text(proof);(HERE/'frozen').mkdir(exist_ok=True);(HERE/'frozen'/name).write_text(proof)
result={'math_sha256':hashlib.sha256(proof.encode()).hexdigest(),'math_path':'frozen/'+name,'companion_sha256':hashlib.sha256(GAP.read_bytes()).hexdigest(),'source_hashes':sources,'reply_checks':[{'label':l,'child':c,'operation':o,'target':t} for l,c,o,t in checks]}
(HERE/'MATH_BINDING.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
