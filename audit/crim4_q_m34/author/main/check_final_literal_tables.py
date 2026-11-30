"""Author-only exact affine tables and prescribed-edge checks for M34.

No SG evaluator, mex computation, recursion, game-tree expansion,
parameter sampling, old-program execution, test/certificate rerun or CI.
Only the explicitly named new parents receive full one-step tables.
Replies are applied once by their specified operation, never searched.
"""
from pathlib import Path
from fractions import Fraction
import ast
import hashlib
import itertools
import json

HERE = Path(__file__).resolve().parent
REPO = Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
DFA = REPO / 'research/crim4_family_automaton_check.py'
source = ast.parse(DFA.read_text())
for node in source.body:
    if isinstance(node, ast.Assign):
        names = [x.id for x in node.targets if isinstance(x, ast.Name)]
        if 'TRANSITIONS' in names:
            transitions = ast.literal_eval(node.value)
        if 'ACCEPTING' in names:
            accepting = set(ast.literal_eval(node.value.args[0]))

t = (1, 0)

def tup(*entries):
    return tuple(x if isinstance(x, tuple) else (0, x) for x in entries)

def shift(k):
    return (1, k)

def trim(position):
    position = tuple(position)
    while position and position[0] == (0, 0):
        position = position[1:]
    return position

def apply(position, operation, least):
    if operation == 'drop':
        assert position
        return position[:-1]
    if operation[0] == 'D':
        i = int(operation[1:]) - 1
        a, b = position[i]
        assert a >= 0 and a * least + b > 0, (position, operation, least)
        changed = list(position)
        changed[i] = (a, b - 1)
        return trim(changed)
    assert operation[0] == 'M' and len(operation) == 3
    i, j = int(operation[1]) - 1, int(operation[2]) - 1
    assert j == i + 1 and 0 <= i < j < len(position)
    a, b = position[i]
    c, e = position[j]
    return position[:i] + ((a + c, b + e),) + position[j + 1:]

def table(position, least):
    rows = []
    for i, (a, b) in enumerate(position):
        assert a >= 0 and a * least + b >= 0
        if a * least + b > 0:
            op = f'D{i+1}'
            rows.append((op, apply(position, op, least)))
        else:
            assert a == b == 0, 'No parameter-dependent legality branches here.'
    for i in range(len(position) - 1):
        op = f'M{i+1}{i+2}'
        rows.append((op, apply(position, op, least)))
    rows.append(('drop', apply(position, 'drop', least)))
    return rows

def state(q, word):
    for letter in word:
        q = transitions[q][letter == 'N']
    return q

def word(position):
    assert all(a == 0 and b >= 0 for a, b in position)
    return ''.join('E' * b + 'N' for a, b in position)

def profile(position, least):
    variable = [i for i, (a, b) in enumerate(position) if a]
    if not variable:
        w = word(position)
        return dict(word=w, final=state(0, w))
    assert len(variable) == 1
    i = variable[0]
    a, b = position[i]
    assert a == 1 and least + b >= 0
    u = word(position[:i])
    v = 'N' + word(position[i + 1:])
    q = state(0, u)
    r = state(q, 'E' * (least + b))
    assert state(r, 'EE') == r
    return dict(u=u, q=q, seed_exponent=least+b, r=r, EE=r,
                v=v, final=state(r, v))

def equality_in_domain(x, y, least, parity):
    if len(x) != len(y):
        return dict(collision=False, reason='different lengths')
    solution = None
    for (a, b), (c, e) in zip(x, y):
        coefficient, constant = a-c, b-e
        if not coefficient:
            if constant:
                return dict(collision=False, reason='unequal constants')
            continue
        value = Fraction(-constant, coefficient)
        if solution is not None and solution != value:
            return dict(collision=False, reason='incompatible coordinate equations')
        solution = value
    if solution is None:
        return dict(collision=True, reason='identical affine tuples')
    valid = solution.denominator == 1 and solution >= least and solution.numerator % 2 == parity
    return dict(collision=valid, only_possible_parameter=str(solution))

FAMILIES = {
    'H': (tup(4,1,t,0), 2, 0, {'D1','D2','D3','M12','M23','M34','drop'}),
    'J0': (tup(1,3,1,0,1), 0, 0, {'D2','D3','M23','M34','M45'}),
    'J': (tup(1,3,1,t,1), 2, 0, {'D2','D3','M23','M34','M45'}),
    'Eshort': (tup(3,1,1,t), 2, 0, {'D1','D2','D3','D4','M12','M23'}),
    'B': (tup(2,2,t), 1, 1, {'drop'}),
    'F': (tup(5,0,1), 0, 0, {'D3','M12','M23'}),
    'P': (tup(3,2,t,1), 1, 1, {'D1','D2','D4','M34'}),
    'A': (tup(1,2,1,1,t,1), 3, 1, {'D2','D3','D5','M45'}),
    'L': (tup(1,1,2,1,1,t,1,1), 3, 1, {'D3','D4','D6','D8','M56','M78'}),
}

ledgers, by_operation = {}, {}
for name, (parent, least, parity, zero_ops) in FAMILIES.items():
    raw = table(parent, least)
    grouped = {}
    by_operation[name] = dict(raw)
    for op, child in raw:
        grouped.setdefault(child, []).append(op)
    collisions = []
    for x, y in itertools.combinations(grouped, 2):
        result = equality_in_domain(x, y, least, parity)
        assert not result['collision'], (name, x, y, result)
        collisions.append(dict(left=x, right=y, result=result))
    rows = []
    for child, operations in grouped.items():
        p = profile(child, least)
        is_zero = p['final'] in accepting
        assert all((op in zero_ops) == is_zero for op in operations), (name, operations, p)
        rows.append(dict(operations=operations, child=child, profile=p, zero=is_zero))
    ledgers[name] = dict(parent=parent, least=least, parity=parity,
                         raw=len(raw), distinct=len(rows), rows=rows,
                         collision_equations=collisions)

edges = []
covered = set()

def edge(family, child_op, reply_op, expected, contract, least=None,
         target_parameter=None, target_least=None, target_parity=None):
    parent, parent_least, parity, zero_ops = FAMILIES[family]
    assert child_op not in zero_ops
    child = by_operation[family][child_op]
    source_least = parent_least if least is None else least
    assert source_least >= parent_least and source_least % 2 == parity
    actual = apply(child, reply_op, source_least)
    assert actual == expected, (family, child_op, reply_op, actual, expected)
    if target_parameter is not None:
        a, b = target_parameter
        assert a >= 0 and a * source_least + b >= target_least
        assert (a * parity + b) % 2 == target_parity
    edges.append(dict(family=family, child_operation=child_op,
                      reply=reply_op, target=expected, contract=contract,
                      source_least=source_least, target_parameter=target_parameter,
                      target_least=target_least, target_parity=target_parity))
    covered.add((family, child_op))

edge('J0','D1','drop',tup(3,1,0),'Old Lemma 2, Y_3(1)')
edge('J0','D5','M12',tup(4,1,0,0),'Old Corollary 1.1, H0')
edge('J','D1','drop',tup(3,1,t),'Four III.4',target_parameter=t,target_least=2,target_parity=0)
edge('J','D4','D4',tup(1,3,1,shift(-2),1),'Earlier even J case, including J0',target_parameter=shift(-2),target_least=0,target_parity=0)
edge('J','D5','M12',tup(4,1,t,0),'New H',target_parameter=t,target_least=2,target_parity=0)
edge('J','M12','D4',tup(4,1,t,0),'New H',target_parameter=t,target_least=2,target_parity=0)
edge('J','drop','D1',tup(3,1,t),'Four III.4',target_parameter=t,target_least=2,target_parity=0)
edge('Eshort','M34','D3',tup(3,1,t),'Four III.4',target_parameter=t,target_least=2,target_parity=0)
edge('Eshort','drop','D3',tup(3,1,0),'Old Lemma 2, Y_3(1)')
edge('B','D2','D1',tup(1,1,t),'S2 2.2 odd row',target_parameter=t,target_least=1,target_parity=1)
edge('B','D3','D1',tup(1,2,shift(-1)),'Four III.3 even Y and actual Y0',target_parameter=shift(-1),target_least=0,target_parity=0)
edge('P','D3','D3',tup(3,2,shift(-2),1),'Earlier odd P case, including P1',least=3,target_parameter=shift(-2),target_least=1,target_parity=1)
edge('P','M12','D3',tup(5,t,0),'d=1: Old Y5(1); odd d>=3: Bare Section 2',target_parameter=t,target_least=1,target_parity=1)
edge('P','M23','D3',tup(3,shift(2),0),'Bare Section 2',target_parameter=shift(2),target_least=3,target_parity=1)
edge('P','drop','D1',tup(2,2,t),'New B',target_parameter=t,target_least=1,target_parity=1)

# Actual fixed P1 base, as a symbolic endpoint proof, not a parameter sweep.
p1_child = apply(tup(3,2,1,1), 'D3', 0)
assert p1_child == tup(3,2,0,1)
assert apply(p1_child, 'M12', 0) == tup(5,0,1)
edges.append(dict(family='P1 actual base', child_operation='D3',
                  child=p1_child, reply='M12', target=tup(5,0,1), contract='New F'))

edge('A','D1','D1',tup(1,1,1,t,1),'Three-left interface odd',target_parameter=t,target_least=1,target_parity=1)
edge('A','D4','M12',tup(3,1,0,t,1),'Accepted D6 Wp',target_parameter=t,target_least=3,target_parity=1)
edge('A','D6','M12',tup(3,1,1,t,0),'Six-left first merge 7.2',target_parameter=t,target_least=3,target_parity=1)
edge('A','M12','D5',tup(3,1,1,t,0),'Six-left first merge 7.2',target_parameter=t,target_least=3,target_parity=1)
edge('A','M23','D4',tup(1,3,1,shift(-1),1),'New J',target_parameter=shift(-1),target_least=0,target_parity=0)
edge('A','M34','M12',tup(3,2,t,1),'New P',target_parameter=t,target_least=1,target_parity=1)
edge('A','M56','M12',tup(3,1,1,shift(1)),'New Eshort',target_parameter=shift(1),target_least=2,target_parity=0)
edge('A','drop','D2',tup(1,1,1,1,t),'Four Part II odd row',target_parameter=t,target_least=1,target_parity=1)

edge('L','D1','drop',tup(1,2,1,1,t,1),'New A',target_parameter=t,target_least=3,target_parity=1)
edge('L','D2','D8',tup(1,0,2,1,1,t,1,0),'New terminal V',target_parameter=t,target_least=3,target_parity=1)
edge('L','D5','D8',tup(1,1,2,1,0,t,1,0),'Accepted D6 T4',target_parameter=t,target_least=3,target_parity=1)
edge('L','D7','D8',tup(1,1,2,1,1,t,0,0),'Accepted D8 U',target_parameter=t,target_least=3,target_parity=1)
edge('L','M12','D7',tup(2,2,1,1,t,1,0),'Six-left first merge fixed P3',target_parameter=t,target_least=3,target_parity=1)
edge('L','M23','D6',tup(1,3,1,1,t,0,1),'New terminal U',target_parameter=t,target_least=3,target_parity=1)
edge('L','M34','D7',tup(1,1,3,1,t,1,0),'Old Theorem 3, checked OAE prefix and Y_d(1)',target_parameter=t,target_least=3,target_parity=1)
edge('L','M45','D7',tup(1,1,2,2,t,1,0),'New terminal Z',target_parameter=t,target_least=3,target_parity=1)
edge('L','M67','D3',tup(1,1,1,1,1,shift(1),1),'Accepted five-left even interface',target_parameter=shift(1),target_least=4,target_parity=0)
edge('L','drop','D1',tup(1,2,1,1,t,1),'New A',target_parameter=t,target_least=3,target_parity=1)

exact_not_one = {
    ('J0','M12'): '2: Old F_(4,1)(1)',
    ('J0','drop'): '3: Four III.3 V at 1',
    ('B','D1'): '2: Four III.3 odd Y',
    ('B','M12'): '3: Four I.3 (4,odd)',
    ('B','M23'): '3: S2 2.2 (2,odd)',
    ('F','D1'): '2: Old F_(4,1)(0)',
    ('F','drop'): '2: S2 odd rectangle',
}
covered.update(exact_not_one)
for name, ledger in ledgers.items():
    for row in ledger['rows']:
        if not row['zero']:
            assert any((name, op) in covered for op in row['operations']), (name,row)

# The only inspected move on the original parent is the requested M34.
original = tup(1,1,1,1,1,1,t,1,1)
assert apply(original,'M34',3) == FAMILIES['L'][0]

# Exact fixed OAE contract for L M34.
increments = (1,1,3,1)
bottom_rows = list(itertools.accumulate(increments))
top_rows = list(reversed(bottom_rows))
columns = [sum(r >= j for r in top_rows) for j in range(1, max(top_rows)+1)]
assert top_rows == [6,5,2,1] and columns == [4,3,2,2,2,1]
assert all(x % 2 == 0 for x in top_rows[::2] + columns[::2])
assert word(tup(*increments)) == 'ENEN' + 'EE' + 'ENEN'

result = dict(dfa_sha256=hashlib.sha256(DFA.read_bytes()).hexdigest(),
              ledgers=ledgers, prescribed_edges=edges,
              exact_not_one_contracts=[dict(family=k[0],operation=k[1],contract=v)
                                       for k,v in exact_not_one.items()],
              original_M34_target=FAMILIES['L'][0],
              OAE=dict(increments=increments,top_rows=top_rows,columns=columns))
(HERE/'final_literal_tables.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(dict(named_parents=len(ledgers),raw_operations=sum(x['raw'] for x in ledgers.values()),
                      distinct_children=sum(x['distinct'] for x in ledgers.values()),
                      within_table_affine_pair_equations=sum(len(x['collision_equations']) for x in ledgers.values()),
                      prescribed_positive_reply_edges=len(edges),
                      exact_non_one_contracts=len(exact_not_one),
                      original_parent_edges=1),indent=2))
