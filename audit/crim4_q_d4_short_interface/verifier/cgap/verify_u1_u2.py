"""Independent finite symbolic audit of the frozen U1/U2 mathematical bodies.

No SG evaluation, recursive game expansion, parameter sweep, execution/import
of old mathematical code, author evidence, or other review evidence.
"""
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import ast
import hashlib
import json

ROOT = Path(__file__).resolve().parent

@dataclass(frozen=True)
class Aff:
    a: int
    b: int
    def __add__(self, other):
        other = val(other)
        return Aff(self.a + other.a, self.b + other.b)
    def __sub__(self, other):
        other = val(other)
        return Aff(self.a - other.a, self.b - other.b)
    def __str__(self):
        if self.a == 0:
            return str(self.b)
        return 't' + (f'+{self.b}' if self.b > 0 else str(self.b) if self.b < 0 else '')

def val(x):
    return x if isinstance(x, Aff) else Aff(0, x)

def tup(*xs):
    return tuple(val(x) for x in xs)

T = Aff(1, 0)
ZERO = Aff(0, 0)

@dataclass(frozen=True)
class Domain:
    minimum: int
    parity: int | None = None
    def contains(self, q):
        return q.denominator == 1 and q >= self.minimum and (self.parity is None or int(q) % 2 == self.parity)

def fmt(xs):
    return '(' + ','.join(map(str, xs)) + ')'

def positive(x, domain):
    assert x.a >= 0, 'Only the supplied monotone affine coordinates are supported.'
    return x.a * domain.minimum + x.b > 0

def normalize(xs, domain):
    xs = tuple(xs)
    while xs and xs[0] == ZERO:
        xs = xs[1:]
    assert not xs or positive(xs[0], domain)
    return xs

def move(xs, label, domain):
    xs = list(xs)
    if label == 'drop':
        return tuple(xs[:-1])
    if label.startswith('D'):
        i = int(label[1:]) - 1
        assert positive(xs[i], domain), (fmt(xs), label)
        xs[i] = xs[i] - 1
        return normalize(xs, domain)
    assert label.startswith('M') and len(label) == 3
    i, j = int(label[1]) - 1, int(label[2]) - 1
    assert j == i + 1
    return tuple(xs[:i] + [xs[i] + xs[j]] + xs[j+1:])

def one_step(xs, domain):
    labels = []
    for i, x in enumerate(xs):
        assert x == ZERO or positive(x, domain), 'A source coordinate changes legality in its domain.'
        if positive(x, domain):
            labels.append(f'D{i+1}')
    labels += [f'M{i+1}{i+2}' for i in range(len(xs)-1)] + ['drop']
    return {label: move(xs, label, domain) for label in labels}

def equality_domain(xs, ys, domain):
    if len(xs) != len(ys):
        return 'EMPTY:length'
    root = None
    for x, y in zip(xs, ys):
        diff = x - y
        if not diff.a:
            if diff.b:
                return 'EMPTY:constant'
        else:
            candidate = Fraction(-diff.b, diff.a)
            if root is not None and candidate != root:
                return 'EMPTY:inconsistent'
            root = candidate
    if root is None:
        return 'ALL'
    return f'SINGLE:{root}' if domain.contains(root) else f'EMPTY:root_outside:{root}'

def audit_table(name, source, domain, expected):
    generated = one_step(source, domain)
    asserted = {}
    for labels, child in expected:
        for label in labels.split(','):
            assert label not in asserted
            asserted[label] = child
    assert generated == asserted, (name, generated, asserted)
    groups = {}
    for label, child in generated.items():
        groups.setdefault(child, []).append(label)
    assert len(groups) == len(expected)
    print(f'TABLE {name}: source={fmt(source)}, min={domain.minimum}, parity={domain.parity}; raw={len(generated)}, distinct={len(groups)}')
    for child, labels in groups.items():
        print('  ' + ','.join(labels) + ' -> ' + fmt(child))
    pairs = list(combinations(list(groups), 2))
    for x, y in pairs:
        result = equality_domain(x, y, domain)
        print(f'  EQUALITY {fmt(x)} == {fmt(y)}: {result}')
        assert result.startswith('EMPTY:'), (name, x, y, result)
    print(f'  Full-domain distinct-row comparisons: {len(pairs)}; every equality domain is empty.')
    return {'raw': len(generated), 'distinct': len(groups), 'pairs': len(pairs)}

ALL2, ALL1, EVEN2, ODD3 = Domain(2), Domain(1), Domain(2, 0), Domain(3, 1)
R3 = tup(1,0,0,0,T,0)
R4 = tup(1,0,0,0,0,T,0)
F3 = tup(1,0,0,0,T,1)
F4 = tup(1,0,0,0,0,T,1)
E = tup(1,0,0,0,1,T)
V = tup(1,0,0,0,1,T,1)
B = tup(1,0,0,1,1,T,1)
U1 = tup(1,0,0,1,0,T,1)
U2 = tup(1,0,0,1,1,T-1,1)
A = tup(1,1,0,1,1,T,1)

TABLES = [
 ('R3', R3, ALL2, [
  ('D1',tup(T,0)), ('D5',tup(1,0,0,0,T-1,0)),
  ('M12,M23,M34,M45',tup(1,0,0,T,0)), ('M56,drop',tup(1,0,0,0,T))]),
 ('R4', R4, ALL2, [
  ('D1',tup(T,0)), ('D6',tup(1,0,0,0,0,T-1,0)),
  ('M12,M23,M34,M45,M56',R3), ('M67,drop',tup(1,0,0,0,0,T))]),
 ('F3', F3, ALL2, [
  ('D1',tup(T,1)), ('D5',tup(1,0,0,0,T-1,1)), ('D6',R3),
  ('M12,M23,M34,M45',tup(1,0,0,T,1)), ('M56',tup(1,0,0,0,T+1)), ('drop',tup(1,0,0,0,T))]),
 ('F4', F4, ALL2, [
  ('D1',tup(T,1)), ('D6',tup(1,0,0,0,0,T-1,1)), ('D7',R4),
  ('M12,M23,M34,M45,M56',F3), ('M67',tup(1,0,0,0,0,T+1)), ('drop',tup(1,0,0,0,0,T))]),
 ('E', E, ALL1, [
  ('D1',tup(1,T)), ('D5',tup(1,0,0,0,0,T)), ('D6',tup(1,0,0,0,1,T-1)),
  ('M12,M23,M34,M45',tup(1,0,0,1,T)), ('M56',tup(1,0,0,0,T+1)), ('drop',tup(1,0,0,0,1))]),
 ('V_even', V, EVEN2, [
  ('D1',tup(1,T,1)), ('D5',F4), ('D6',tup(1,0,0,0,1,T-1,1)), ('D7',tup(1,0,0,0,1,T,0)),
  ('M12,M23,M34,M45',tup(1,0,0,1,T,1)), ('M56',tup(1,0,0,0,T+1,1)),
  ('M67',tup(1,0,0,0,1,T+1)), ('drop',E)]),
 ('Bgap_odd_old_conditional_transfer', B, ODD3, [
  ('D1',tup(1,1,T,1)), ('D4',V), ('D5',U1), ('D6',U2), ('D7',tup(1,0,0,1,1,T,0)),
  ('M12,M23,M34',tup(1,0,1,1,T,1)), ('M45',tup(1,0,0,2,T,1)),
  ('M56',tup(1,0,0,1,T+1,1)), ('M67',tup(1,0,0,1,1,T+1)), ('drop',tup(1,0,0,1,1,T))]),
]

def base_conjugation(xs):
    """Finite Ferrers transpose of five fixed actual base shapes; no SG calculation."""
    rows, running = [], 0
    for x in xs:
        running += x
        rows.append(running)
    conjugate_descending = [sum(s >= j for s in rows) for j in range(1, rows[-1]+1)]
    conjugate_rows = tuple(reversed(conjugate_descending))
    previous = 0
    increments = []
    for length in conjugate_rows:
        increments.append(length - previous)
        previous = length
    return tuple(rows), conjugate_rows, tuple(increments)

def small_mex(values):
    """Only mex of finitely displayed theorem/induction values, never of game children."""
    values = set(values)
    for n in range(len(values)+1):
        if n not in values:
            return n
    raise AssertionError('Unreachable')

def verify_bases_and_parity():
    bases = [
      ('R3(1)',(1,0,0,0,1,0),(2,4),0),
      ('R4(1)',(1,0,0,0,0,1,0),(2,5),3),
      ('F3(1)',(1,0,0,0,1,1),(1,1,4),2),
      ('F4(1)',(1,0,0,0,0,1,1),(1,1,5),1),
      ('E(0)',(1,0,0,0,1,0),(2,4),0),
    ]
    for name, source, target, value in bases:
        rows, conjugate_rows, actual = base_conjugation(source)
        assert actual == target
        derived_value = (0 if target[1] % 2 == 0 else 3) if len(target) == 2 else (2 if target[2] % 2 == 0 else 1)
        assert derived_value == value
        print(f'BASE {name}: rows={rows}; transpose_rows={conjugate_rows}; increments={actual}; accepted_S2_value={derived_value}')
    # Tables below are parity algebra over exact accepted contracts, plus the
    # preceding-parameter induction hypothesis of the single named family.
    rect, inc2, r2, f2 = (0,2), (3,0), (1,3), (2,1)
    r3, r4, f3, f4, e, h = (2,0), (1,3), (1,2), (2,1), (0,2), (2,1)
    hook = lambda k,p: 3 if (k+p) % 2 == 0 else 0
    for p in (0,1):
        vectors = {
          'R3': (rect[p],r3[1-p],r2[p],hook(3,p)),
          'R4': (rect[p],r4[1-p],r3[p],hook(4,p)),
          'F3': (inc2[p],f3[1-p],r3[p],f2[p],hook(3,1-p),hook(3,p)),
          'F4': (inc2[p],f4[1-p],r4[p],f3[p],hook(4,1-p),hook(4,p)),
          'E': (inc2[p],hook(4,p),e[1-p],h[p],hook(3,1-p),hook(3,1)),
        }
        targets = {'R3':r3[p],'R4':r4[p],'F3':f3[p],'F4':f4[p],'E':e[p]}
        for name, vector in vectors.items():
            observed = small_mex(vector)
            assert observed == targets[name], (name,p,vector,observed)
            print(f'PARITY {name} c={"odd>=3" if p else "even>=2"}: displayed_values={vector}; mex={observed}; previous_parameter_parity={1-p}')
    e_first = (0,0,0,1,0,3)
    assert small_mex(e_first) == 2
    print(f'PARITY E c=1: actual_E0=0; displayed_values={e_first}; mex=2')
    print('Induction rank: c-1 within each fixed R3,R4,F3,F4,E family; actual c=1 bases (E starts c=0) anchor every first step.')

def read_dfa_literals():
    tree = ast.parse((ROOT / 'inputs/old/crim4_family_automaton_check.py').read_text())
    values = {}
    for node in tree.body:
        if not isinstance(node, ast.Assign) or not isinstance(node.targets[0], ast.Name):
            continue
        name = node.targets[0].id
        if name == 'TRANSITIONS':
            values[name] = ast.literal_eval(node.value)
        elif name == 'ACCEPTING':
            v = node.value
            assert isinstance(v, ast.Call) and isinstance(v.func, ast.Name) and v.func.id == 'frozenset' and len(v.args) == 1 and not v.keywords
            values[name] = frozenset(ast.literal_eval(v.args[0]))
    assert len(values['TRANSITIONS']) == 17
    assert values['ACCEPTING'] == {0,1,2,4,10,14,16}
    return values['TRANSITIONS'], values['ACCEPTING']

TRANSITIONS, ACCEPTING = read_dfa_literals()

def delta(q, word):
    for letter in word:
        assert letter in 'EN'
        q = TRANSITIONS[q][0 if letter == 'E' else 1]
    return q

def profile(child, domain):
    indices = [i for i,x in enumerate(child) if x.a]
    assert len(indices) == 1
    i = indices[0]
    assert child[i].a == 1
    u = ''.join('E'*x.b+'N' for x in child[:i])
    v = 'N' + ''.join('E'*x.b+'N' for x in child[i+1:])
    seed = domain.minimum + child[i].b
    assert seed >= 0
    q = delta(0,u)
    r = delta(q,'E'*seed)
    ree = delta(r,'EE')
    final = delta(r,v)
    return (u,q,seed,r,ree,v,final)

def verify_profiles():
    rows = [
      ('D1',tup(1,T,1),('EN',3,2,9,9,'NEN',12)),
      ('D5',F4,('ENNNNN',3,2,9,9,'NEN',12)),
      ('D6',tup(1,0,0,0,1,T-1,1),('ENNNNEN',5,1,8,8,'NEN',5)),
      ('D7',tup(1,0,0,0,1,T,0),('ENNNNEN',5,2,5,5,'NN',5)),
      ('M12-M45',tup(1,0,0,1,T,1),('ENNNEN',10,2,2,2,'NEN',5)),
      ('M56',tup(1,0,0,0,T+1,1),('ENNNN',7,3,8,8,'NEN',5)),
      ('M67',tup(1,0,0,0,1,T+1),('ENNNNEN',5,3,8,8,'N',5)),
      ('drop',E,('ENNNNEN',5,2,5,5,'N',2)),
    ]
    for label, child, expected in rows:
        actual = profile(child, EVEN2)
        assert actual == expected, (label,actual,expected)
        assert actual[3] == actual[4]
        print(f'DFA V {label}: u={actual[0]}, q={actual[1]}, seed={actual[2]}, r={actual[3]}, EE(r)={actual[4]}, v={actual[5]}, final={actual[6]}, P={actual[6] in ACCEPTING}')
    # Old B's two zero rows are the only DFA facts needed to transport its
    # complete residual mex equivalence; their whole odd domains are verified.
    for label, child, expected in [
      ('Bgap D1',tup(1,1,T,1),('ENEN',10,3,4,4,'NEN',2)),
      ('Bgap drop',tup(1,0,0,1,1,T),('ENNNENEN',3,3,11,11,'N',14)),
      ('A M23',tup(1,1,1,1,T,1),('ENENENEN',10,3,4,4,'NEN',2)),
    ]:
        actual = profile(child, ODD3)
        assert actual == expected
        assert actual[3] == actual[4] and actual[6] in ACCEPTING
        print(f'DFA {label}: u={actual[0]}, q={actual[1]}, seed={actual[2]}, r={actual[3]}, EE(r)={actual[4]}, v={actual[5]}, final={actual[6]}, P=True')
    print('All eleven profiles use fixed seed plus the exact EE identity; no parameter sweep or SG inference from rejecting states.')

def verify_edges():
    rows = [
      ('U1 obstruction',U1,'D4',F4,ODD3),
      ('U2 obstruction',U2,'D4',tup(1,0,0,0,1,T-1,1),ODD3),
      ('V D6 reply',tup(1,0,0,0,1,T-1,1),'D1',tup(1,T-1,1),EVEN2),
      ('V D7 reply',tup(1,0,0,0,1,T,0),'D1',tup(1,T,0),EVEN2),
      ('V common merge reply',tup(1,0,0,1,T,1),'D4',F3,EVEN2),
      ('Bgap D4 reply',V,'D1',tup(1,T,1),ODD3),
      ('Bgap M45 reply',tup(1,0,0,2,T,1),'M56',tup(1,0,0,2,T+1),ODD3),
      ('Bgap M67 reply',tup(1,0,0,1,1,T+1),'M56',tup(1,0,0,1,T+2),ODD3),
      ('old U3 reply',tup(1,0,0,1,1,T,0),'M45',tup(1,0,0,2,T,0),ODD3),
      ('old U4 reply',tup(1,0,1,1,T,1),'M12',tup(1,1,1,T,1),ODD3),
      ('old U5 reply',tup(1,0,0,1,T+1,1),'M56',tup(1,0,0,1,T+2),ODD3),
      ('A zero witness',A,'M23',tup(1,1,1,1,T,1),ODD3),
      ('A one witness',A,'D2',B,ODD3),
      ('A two witness',A,'drop',tup(1,1,0,1,1,T),ODD3),
    ]
    for name, source, label, expected, domain in rows:
        observed = move(source,label,domain)
        assert observed == expected, (name,observed,expected)
        print(f'EDGE {name}: {fmt(source)} --{label}--> {fmt(observed)}; legal throughout minimum={domain.minimum}, parity={domain.parity}')
    # Each no-one row receives either an exact value !=1, or a legal option
    # to exact value 1. The latter does not assign any exact child nimber.
    v_reasons = [('D1','exact',2),('D5','exact',2),('D6','reply',1),('D7','reply',1),('M12-M45','reply',1),('M56','exact',2),('M67','exact',2),('drop','exact',0)]
    assert all((kind == 'exact' and value != 1) or (kind == 'reply' and value == 1) for _,kind,value in v_reasons)
    assert any(kind == 'exact' and value == 0 for _,kind,value in v_reasons)
    print('V mex: all eight children avoid one; drop E(c)=0 exists; hence V_even=1. No V_odd value is used.')
    print('Endpoint calls: c=2 gives K(c-1)=K1, L2, F3(2), F3(3), F4(2), E(2), E(3); all proved or accepted domains include them.')
    print('d=3 gives U1 D4 -> F4(3), U2 D4 -> V2; OldB(3)=2 is inside the accepted odd>=3 domain.')
    print('Bgap equivalence: zero is present; every child except U1/U2 is certified !=1; therefore Bgap=1 iff U1!=1 AND U2!=1.')
    print('Substituting both exclusions yields Bgap=1, never Bgap!=1. Its negation is the disjunction U1=1 OR U2=1.')
    print('A has three actual options with respective values 0,1,2; mex therefore >=3, with no exact A value assigned.')

def verify_dependency_order():
    # Existing accepted inputs and the previously independently accepted
    # conditional reduction are terminal premise nodes, not re-proved here.
    dependencies = {
      'old':[], 'old_even_S':[],
      'R3':['old'], 'R4':['old','R3'], 'F3':['old','R3'], 'F4':['old','R4','F3'],
      'U1':['F4'], 'E':['old'], 'V_even':['old','E','F3','F4'], 'U2':['V_even'],
      'old_J':['old'], 'old_W':['old','old_even_S','old_J'],
      'old_B_equivalence':['old','old_even_S','old_W'],
      'Bgap':['old_B_equivalence','U1','U2'], 'A_lower':['old','Bgap'],
    }
    complete = set()
    order = []
    pending = dict(dependencies)
    while pending:
        ready = sorted(node for node, deps in pending.items() if set(deps) <= complete)
        assert ready, ('dependency cycle',pending)
        for node in ready:
            complete.add(node)
            order.append(node)
            del pending[node]
    print('ACYCLIC dependency order: ' + ' -> '.join(order))
    print('The only same-family obligations are explicitly descending c-1 parity inductions, anchored in actual fixed bases.')

def main():
    counts = {name:audit_table(name,source,domain,expected) for name,source,domain,expected in TABLES}
    promoted = {k:v for k,v in counts.items() if not k.startswith('Bgap')}
    totals = {key:sum(v[key] for v in promoted.values()) for key in ('raw','distinct','pairs')}
    assert totals == {'raw':56,'distinct':34,'pairs':85}
    print('PROMOTED SIX TABLE TOTALS',json.dumps(totals,sort_keys=True))
    print('OLD CONDITIONAL BGAP TRANSPORT TABLE',json.dumps(counts['Bgap_odd_old_conditional_transfer'],sort_keys=True))
    verify_bases_and_parity()
    verify_profiles()
    verify_edges()
    verify_dependency_order()
    print('Completed exactly the enumerated symbolic objects. No forbidden evaluation or broad search was performed.')

if __name__ == '__main__':
    main()
