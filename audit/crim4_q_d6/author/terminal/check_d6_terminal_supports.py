"""New named one-step symbolic tables only; no SG evaluation or game trees."""
import ast
import json
import hashlib
from fractions import Fraction
from pathlib import Path

ROOT = Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
OUT = Path(__file__).parent
tree = ast.parse((ROOT / 'research/crim4_family_automaton_check.py').read_text())
TRANSITIONS = None
ACCEPT = None
for node in tree.body:
    if isinstance(node, ast.Assign):
        names=[t.id for t in node.targets if isinstance(t, ast.Name)]
        if 'TRANSITIONS' in names:
            TRANSITIONS = ast.literal_eval(node.value)
        if 'ACCEPTING' in names:
            call=node.value
            assert isinstance(call,ast.Call) and isinstance(call.func,ast.Name) and call.func.id == 'frozenset'
            assert len(call.args) == 1 and not call.keywords
            ACCEPT=set(ast.literal_eval(call.args[0]))
assert TRANSITIONS is not None
assert ACCEPT == {0, 1, 2, 4, 10, 14, 16}

def C(n):
    return (0, n)

D = (1, 0)

def named(*parts):
    return tuple(D if x == 'd' else C(x) for x in parts)

FAMILIES = {
    'V': named(1, 0, 1, 0, 'd', 1, 0),
    'J': named(2, 1, 0, 'd', 1, 0),
    'P3': named(3, 0, 1, 0, 'd', 1, 0),
    'P4': named(4, 1, 0, 'd', 1, 0),
    'T1': named(1, 0, 1, 1, 1, 0, 'd', 1, 0),
    'T2': named(1, 1, 1, 0, 1, 0, 'd', 1, 0),
    'T3': named(2, 1, 1, 1, 0, 'd', 1, 0),
    'T4': named(1, 1, 2, 1, 0, 'd', 1, 0),
}

OLD_TARGETS = {
    'OldRect': named(2, 0, 'd', 1, 0),
    'OldS4': named(1, 1, 1, 1, 'd', 1, 0),
}

# Each entry is a literal prescribed reply, not a search through successors.
# The first key is a representative operation in a complete table row.
REPLIES = {
    'V': {'M12': ('M12', 'OldRect')},
    'J': {'D1': ('M12', 'OldRect')},
    'P3': {},
    'P4': {},
    'T1': {'M12': ('M45', 'OldS4')},
    'T2': {'D1': ('D1', 'V'), 'M23': ('M12', 'P3'), 'M34': ('M45', 'OldS4')},
    'T3': {'D1': ('M45', 'OldS4')},
    'T4': {'D1': ('D1', 'J'), 'D3': ('M45', 'OldS4'), 'M23': ('M12', 'P4')},
}

def fmt(x):
    if x[0] == 0:
        return str(x[1])
    assert x[0] == 1
    return 'd' + (('+' + str(x[1])) if x[1] > 0 else str(x[1]) if x[1] < 0 else '')

def word(x):
    return '(' + ','.join(map(fmt, x)) + ')'

def trim(x):
    while x and x[0] == C(0):
        x = x[1:]
    return x

def one_step(parent):
    result = []
    for i, (a, b) in enumerate(parent):
        if 3*a+b > 0:
            result.append((f'D{i+1}', trim(parent[:i]+((a,b-1),)+parent[i+1:])))
    for i in range(len(parent)-1):
        x, y = parent[i:i+2]
        result.append((f'M{i+1}{i+2}', parent[:i]+((x[0]+y[0],x[1]+y[1]),)+parent[i+2:]))
    result.append(('drop', parent[:-1]))
    return result

def prescribed_move(parent, op):
    if op == 'drop':
        assert parent
        return parent[:-1]
    if op.startswith('D'):
        i=int(op[1:])-1
        a,b=parent[i]
        assert 3*a+b > 0
        return trim(parent[:i]+((a,b-1),)+parent[i+1:])
    assert op.startswith('M') and len(op) == 3
    i,j=int(op[1])-1,int(op[2])-1
    assert j == i+1
    x,y=parent[i:j+1]
    return parent[:i]+((x[0]+y[0],x[1]+y[1]),)+parent[j+1:]

def assert_oae(prefix):
    # Exact definition on only the two named fixed prefixes used in Old.
    bottom=[]
    total=0
    for value in prefix:
        total+=value
        bottom.append(total)
    rows=bottom[::-1]
    columns=[sum(n >= col for n in rows) for col in range(1,total+1)]
    assert all(n%2 == 0 for n in rows[::2])
    assert all(n%2 == 0 for n in columns[::2])
    return dict(prefix=prefix,top_rows=rows,left_columns=columns)

old_provenance = {
    'OldRect': assert_oae([2,0]),
    'OldS4': assert_oae([1,1,1,1]),
}
for key,target in OLD_TARGETS.items():
    prefix=tuple(C(n) for n in old_provenance[key]['prefix'])
    assert target == prefix + named('d',1,0)

def delta(q, letters):
    for ch in letters:
        q = TRANSITIONS[q][0 if ch == 'E' else 1]
    return q

def profile(x):
    var = [i for i,(a,b) in enumerate(x) if a]
    assert len(var) == 1
    i = var[0]
    assert x[i][0] == 1
    prefix = ''.join('E'*b+'N' for a,b in x[:i])
    suffix = 'N' + ''.join('E'*b+'N' for a,b in x[i+1:])
    q = delta(0,prefix)
    e = 3+x[i][1]
    assert e >= 0
    r = delta(q,'E'*e)
    ee = delta(r,'EE')
    assert ee == r, (word(x), q,e,r,ee)
    s = delta(r,suffix)
    return dict(prefix=prefix,q=q,seed=e,r=r,ee=ee,tail=suffix,state=s,status='P' if s in ACCEPT else 'N')

def exceptional_collision(x,y):
    if len(x) != len(y):
        return None
    required = None
    for (a,b),(c,e) in zip(x,y):
        da,db=a-c,b-e
        if da == 0:
            if db != 0:
                return None
        else:
            value=Fraction(-db,da)
            if required is not None and required != value:
                return None
            required=value
    if required is None:
        return 'all'
    if required.denominator == 1 and required >= 3 and required.numerator % 2:
        return required.numerator
    return None

ledger = {}
earlier = set()
total_raw = total_distinct = total_replies = 0
for name,parent in FAMILIES.items():
    raw = one_step(parent)
    groups = {}
    for op,child in raw:
        groups.setdefault(child,[]).append(op)
    children=list(groups)
    for i,x in enumerate(children):
        for y in children[i+1:]:
            assert exceptional_collision(x,y) is None, (name,word(x),word(y))
    rows=[]
    print(name,word(parent),'raw',len(raw),'distinct',len(groups))
    for child,ops in groups.items():
        p=profile(child)
        entry=dict(ops=ops,child=child,profile=p)
        reply=REPLIES[name].get(ops[0])
        if p['status'] == 'N':
            assert reply is not None, (name,ops)
            move,target_name=reply
            target=OLD_TARGETS[target_name] if target_name in OLD_TARGETS else FAMILIES[target_name]
            assert target_name in OLD_TARGETS or target_name in earlier
            assert prescribed_move(child,move) == target, (name,ops,reply)
            entry['reply']=dict(move=move,target_name=target_name,target=target)
            total_replies+=1
        else:
            assert reply is None, (name,ops)
        rows.append(entry)
        print(','.join(ops),word(child),p['status'],p['state'],f"profile q={p['q']}; seed={p['seed']}; r={p['r']}; tail={p['tail']}",'' if reply is None else f'reply {reply[0]} -> {reply[1]}')
    assert sum(row['profile']['status'] == 'P' for row in rows) > 0
    assert len(REPLIES[name]) == sum(row['profile']['status'] == 'N' for row in rows)
    ledger[name]=dict(parent=parent,raw_count=len(raw),rows=rows)
    earlier.add(name)
    total_raw+=len(raw)
    total_distinct+=len(rows)

source_names = [
    'research/CRIM4_COMPOSITION_GAME.md',
    'research/crim4_family_automaton_check.py',
    'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md',
]
sources={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in source_names}
stats=dict(families=len(ledger),raw_operations=total_raw,distinct_children=total_distinct,literal_nonP_replies=total_replies)
payload=dict(fixed_commit='6eacee8f915d56d170e84354bb65e81f395f6e90',domain='all odd d >= 3',stats=stats,old_targets=old_provenance,sources=sources,ledger=ledger)
(OUT/'d6_terminal_supports_ledger.json').write_text(json.dumps(payload,indent=2)+'\n')
print(json.dumps(stats,sort_keys=True))
print('Author provenance only: stated symbolic table, collision, DFA, and literal-reply obligations hold. No independent-review conclusion is asserted.')
print('Only the eight named parents have complete one-step tables. Prescribed replies are applied directly, without child tables or search.')
print('No SG evaluation, recursion, game-tree expansion, parameter sampling/sweep, old checker/certificate or CI was executed.')
