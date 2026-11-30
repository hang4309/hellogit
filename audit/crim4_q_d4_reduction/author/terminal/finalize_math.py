"""Bind already recorded inventories; check only five specified replies."""
import json,hashlib
from pathlib import Path
ROOT=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
HERE=Path(__file__).parent
first=json.loads((HERE/'run_01/stdout.txt').read_text())
short=json.loads((HERE/'run_02/stdout.txt').read_text())
tables={name:src[name] for name,src in [('V2',short),('F2',short),('T2',first),('T56',first)]}
def enc(x):return tuple((1,0) if v=='d' else (0,v) for v in x)
def literal_reply(x,label):
    y=list(map(tuple,x))
    if label.startswith('D'):
        i=int(label[1:])-1;a,b=y[i];assert a*3+b>0;y[i]=(a,b-1)
        while y and y[0]==(0,0):y.pop(0)
    else:
        assert label.startswith('M') and len(label)==3
        i=int(label[1])-1;j=int(label[2])-1;assert j==i+1
        y[i]=(y[i][0]+y[j][0],y[i][1]+y[j][1]);y.pop(j)
    return tuple(y)
targets={
 'OldS2':enc((1,1,'d',1,0)),
 'OldS4':enc((1,1,1,1,'d',1,0)),
 'V2':enc((1,0,2,'d',1,0)),
 'F2':enc((3,0,2,'d',1,0))}
replies={('V2','M12'):('D2','OldS2'),('T2','M12'):('M23','OldS4'),('T56','D1'):('D1','V2'),('T56','M23'):('M12','F2'),('T56','M34'):('D4','OldS4')}
checked=[]
for name,t in tables.items():
    for r in t['rows']:
        label=r['operations'][0]
        if not r['P']:
            op,target=replies[(name,label)]
            got=literal_reply(r['affine'],op)
            assert got==targets[target],(name,label,got,target)
            checked.append({'table':name,'child_operations':r['operations'],'reply_operation':op,'target_name':target,'target':got})
            r['reply']=f'{op} to {target}'
        else:r['reply']='P, hence value 0'
assert len(checked)==5
for prefix in [(1,1),(1,1,1,1)]:
    rows=list(reversed([sum(prefix[:i+1]) for i in range(len(prefix))]))
    columns=[sum(r>=i+1 for r in rows) for i in range(max(rows))]
    assert all(x%2==0 for x in rows[::2]+columns[::2])
sources={}
for rel in ['research/CRIM4_COMPOSITION_GAME.md','research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md','research/crim4_family_automaton_check.py']:
    data=(ROOT/rel).read_bytes();sources[rel]=hashlib.sha256(data).hexdigest()
lines=[r'''# Q: three terminal replies and their shorter supports for original D4

**Status:** author proof, pending independent mathematical review.

**Fixed accepted input:** `b7084d4cd0c3bdc12126109f3278a7b51a7d896c`.
All parameters in this note are arbitrary odd integers d>=3. Define

$$V_d=(1,0,2,d,1,0),\quad F_d=(3,0,2,d,1,0),$$
$$T^{(2)}_d=(1,0,1,0,1,1,d,1,0),\quad
T^{(56)}_d=(1,1,1,0,2,d,1,0).$$

We prove that each of these four exact families has SG 1. The names
V2,F2,T2,T56 in the tables denote these four families in the same order.
Only T2 and T56 are principal replies: they are reached by decrementing
the final 1 of the local D2 and M56 children of
H_d=(1,1,1,0,1,1,d,1,1), respectively. V2 and F2 are shorter supports.
No value of H_d, its candidate short endpoint, the original parent
X_d(6,2), general Q, or a staircase is assumed or concluded.

## 1. Exact accepted inputs and inference rule

[Game](CRIM4_COMPOSITION_GAME.md), Sections 1-2, supplies positive
coordinate decrement, leading-zero trimming only, adjacent merge and
final-coordinate deletion. Internal and terminal zeros remain.
Operation labels in replies are local to the displayed child.

The only accepted positive theorem used is
[Old Theorem 3](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md#33-the-sg-1-lifting-theorem),
with the exact suffix Y_d(1)=(d,1,0) and OAE prefix S2=(1,1)
or S4=(1,1,1,1). These yield

$$G(1,1,d,1,0)=G(1,1,1,1,d,1,0)=1\qquad(d\ge3\text{ odd}).$$

Their words are ENEN and ENEN|ENEN; their top-to-bottom rows and
left-to-right column heights are (2,1) and (4,3,2,1), respectively.
Odd-indexed entries are even. This verifies exactly the OAE condition;
no arbitrary positive-value prefix lift is used.

The fixed DFA has transition columns (E,N), initial state 0 and
accepting states {0,1,2,4,10,14,16}. It is used only to establish P
(value zero). A rejecting state gives no positive nimber. A child
with a displayed SG-1 option cannot have value 1. Thus a complete
table containing a P child and no SG-1 child has mex 1.

## 2. Complete domains, profiles, and collision proof

Each variable tuple has word u E^(d+b) v, with u and v fixed by
that tuple. Its table records q=delta(0,u), r=delta(q,E^(3+b)),
delta(r,EE)=r and the final state delta(r,v). Writing d=3+2k,
for arbitrary integer k>=0, the EE identity proves the state for
the full domain; this is not a parameter sample. The smallest
exponent is 2 at a d-1 coordinate.

The listed operations consist of every positive decrement, every
adjacent merge and final deletion. Grouped labels are identical
affine tuples. For different rows the complete affine equality
equations (a_i-a'_i)d+(b_i-b'_i)=0 have no common odd solution
d>=3. This was solved for all 188 distinct-row pairs: 28 for
V2, 28 for F2, 66 for T2 and 66 for T56. In T56 the potential
same-prefix coincidence M56=M67 would require d=0, outside the domain.
No additional collision occurs at d=3.

The dependency order is OldS2/OldS4, then V2 and F2, then T2 and
T56. No induction is needed. Each row's actual one-move reply is
checked below, before any larger family uses its value.
''']
for sec,(name,t) in enumerate(tables.items(),3):
    lines += [f'## {sec}. {name}: `{t["parent"]}`\n',f'{t["raw"]} raw operations, {t["distinct"]} distinct children: {t["P"]} P and {t["distinct"]-t["P"]} N.\n',
      '| Operation(s) | Exact child | State | Exact SG-1 reply / value |\n|---|---|---:|---|']
    for r in t['rows']:lines.append(f'| {", ".join(r["operations"])} | `{r["child"]}` | {r["state"]} | {r["reply"]} |')
    lines+=['\nThe complete table contains a zero option and excludes value one from every option. Its mex is one.\n']
    lines+=['| Operation(s) | Fixed prefix u | q | 3+b | r and delta(r,EE) | Tail v | Final state |\n|---|---|---:|---:|---:|---|---:|']
    for r in t['rows']:lines.append(f'| {", ".join(r["operations"])} | `{r["prefix"]}` | {r["q"]} | {r["base_exponent"]} | {r["r"]} | `{r["tail"]}` | {r["state"]} |')
    lines.append('')
lines += [r'''## 7. Legal reply details and boundary

For V2 the sole N child is (1,2,d,1,0); decrementing its 2 reaches
OldS2. All eight F2 children are P, including the common last merge
and drop child (3,0,2,d,1); the final-N exceptions are therefore
explicitly covered.

For T2 its sole N child is (1,1,0,1,1,d,1,0). M23 merges its
second 1 and the following zero, giving exactly OldS4. In its D1
row both newly leading zeros are trimmed, leaving (1,0,1,1,d,1,0).

T56 has exactly three N children. Its D1 child
(1,1,0,2,d,1,0) decrements its first 1 and trims the leading zero,
reaching V2. Its M23 child (1,2,0,2,d,1,0) merges the initial
1+2 to F2. Its common M34/M45 child (1,1,1,2,d,1,0)
decrements the 2 to reach OldS4. Every reply is one legal operation.

All Old calls use the same odd d>=3, including d=3. No old
c>=4 theorem is invoked at c=2. The central d-1 children are
proved P by their own full-domain DFA identities. No positive value
for an even family is needed in this proof.

The four tables contain 49 raw operations and 40 distinct successors,
with 35 P rows and exactly five specified SG-1 reply rows. This proves
the four stated SG-1 equalities and only the corresponding two H-row
exclusions of value one. It does not close original D4's exclusion of
value two; that would require a separate complete proof about H.

## 8. Scope of author evidence and unpromoted exploration

The author first inspected T2, T5=(1,1,1,0,0,1,d,1,0), and T56.
T5's table has four N rows and was not proved. A subsequent named
one-step inspection considered V0=(1,0,0,1,d,1,0),
F0=(2,0,0,0,1,d,1,0), F1=(3,0,0,1,d,1,0), and
E=(2,1,0,0,d+1,1,0), as well as the used V2 and F2.
No positive value is asserted for V0,F0,F1,E or T5. They are not
dependencies of any theorem in this manuscript. The initial idea
that these candidate short supports might all be all-P was rejected
by their actual non-P terminal or merge rows.

The recorded scripts enumerate only explicitly named one-step tables,
solve affine collisions, and verify literal finite-state identities.
The final author assembly reuses those archived inventories and
checks only the five specified replies and the two OAE prefixes.
It is not an independent grade. There is no SG evaluation, SG
recursion, game-tree expansion, parameter sweep, old program/test
execution or CI run. Every actual execution, including any failure,
is retained. Independent mathematical review is required before
publication promotes any of the four equalities.

### Accepted source hashes

| Path | SHA-256 |
|---|---|
''']
for rel,h in sources.items():lines.append(f'| `{rel}` | `{h}` |')
proof='\n'.join(lines)+'\n'
name='CRIM4_Q_D4_TERMINAL_SUPPORTS.md'
(HERE/name).write_text(proof)
frozen=HERE/'frozen';frozen.mkdir(exist_ok=True);(frozen/name).write_text(proof)
result={'math_sha256':hashlib.sha256(proof.encode()).hexdigest(),'name':name,'reply_checks':checked,'sources':sources,'counts':{n:{k:t[k] for k in ('raw','distinct','P')} for n,t in tables.items()}}
(HERE/'MATH_BINDING.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
