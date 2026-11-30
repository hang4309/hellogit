"""Reviewer's new symbolic one-step utilities for the frozen M34 main proof.

Affines are pairs (coefficient, constant).  Domain lower bounds and
parities are exact.  There is no SG evaluation or successor search.
"""
import ast
from fractions import Fraction
import re


def scalar(token):
    token = token.strip()
    if re.fullmatch(r'-?\d+', token):
        return (0, int(token))
    m = re.fullmatch(r'[cd](?:([+-])(\d+))?', token)
    assert m, token
    return (1, (1 if m[1] == '+' else -1) * int(m[2]) if m[1] else 0)


def position(text):
    text = text.strip().strip('`$').strip()
    assert text.startswith('(') and text.endswith(')'), text
    return tuple(scalar(x) for x in text[1:-1].split(','))


def show(p, symbol='d'):
    def s(value):
        a, b = value
        if not a:
            return str(b)
        assert a == 1
        return symbol if not b else symbol + ('+' if b > 0 else '-') + str(abs(b))
    return '(' + ','.join(s(x) for x in p) + ')'


def domain(lower, parity):
    assert lower >= 0 and lower % 2 == parity
    return {'lower': lower, 'parity': parity, 'step': 2}


def minimum(value, dom):
    a, b = value
    assert a >= 0
    if dom is None:
        assert a == 0
        return b
    return a * dom['lower'] + b


def canonical(p, dom):
    assert p and minimum(p[0], dom) >= 1
    assert all(minimum(v, dom) >= 0 for v in p)


def op(p, label, dom):
    canonical(p, dom)
    result = list(p)
    if label == 'drop':
        result.pop()
    elif (m := re.fullmatch(r'D(\d+)', label)):
        i = int(m[1]) - 1
        assert 0 <= i < len(result)
        assert minimum(result[i], dom) >= 1, (show(p), label, dom)
        a, b = result[i]
        result[i] = (a, b - 1)
        if i == 0:
            while result and result[0] == (0, 0):
                result.pop(0)
    else:
        m = re.fullmatch(r'M([1-9])([1-9])', label)
        assert m, label
        i, j = int(m[1]) - 1, int(m[2]) - 1
        assert j == i + 1 and j < len(result)
        result[i:j + 1] = [(result[i][0] + result[j][0], result[i][1] + result[j][1])]
    if result:
        canonical(tuple(result), dom)
    return tuple(result)


def one_step(p, dom):
    canonical(p, dom)
    labels = []
    for i, v in enumerate(p, 1):
        if v == (0, 0):
            continue
        assert minimum(v, dom) >= 1, 'Domain must not cross a zero of a legal parent coordinate'
        labels.append('D' + str(i))
    labels += ['M' + str(i) + str(i + 1) for i in range(1, len(p))] + ['drop']
    grouped = {}
    for label in labels:
        grouped.setdefault(op(p, label, dom), []).append(label)
    return labels, grouped


def collision(p, q, dom):
    if len(p) != len(q):
        return {'possible': False, 'reason': 'different lengths'}
    root = None
    equations = []
    for v, w in zip(p, q):
        a, b = v[0] - w[0], v[1] - w[1]
        equations.append([a, b])
        if not a:
            if b:
                return {'possible': False, 'reason': 'constant contradiction', 'equations': equations}
            continue
        assert dom is not None
        candidate = Fraction(-b, a)
        if root is not None and candidate != root:
            return {'possible': False, 'reason': 'inconsistent roots', 'equations': equations}
        root = candidate
    if root is None:
        return {'possible': True, 'reason': 'identical affines', 'equations': equations}
    included = root.denominator == 1 and root >= dom['lower'] and root.numerator % 2 == dom['parity']
    return {'possible': included, 'root': str(root), 'reason': 'root in domain' if included else 'root outside domain', 'equations': equations}


def replace(p, parameter):
    a, b = parameter
    return tuple((v[0] * a, v[0] * b + v[1]) for v in p)


def subset(parameter, caller_domain, target_domain):
    a, b = parameter
    assert a >= 0
    least = minimum(parameter, caller_domain)
    assert least >= target_domain['lower'], (parameter, caller_domain, target_domain)
    if caller_domain is None:
        parity = b % 2
    else:
        parity = (a * caller_domain['parity'] + b) % 2
    assert parity == target_domain['parity'], (parameter, caller_domain, target_domain)
    return {'parameter_affine': parameter, 'minimum_parameter': least,
            'parity': parity, 'target_domain': target_domain}


def match_contract(target, pattern, caller_domain, target_domain):
    assert len(target) == len(pattern)
    variable = None
    for actual, expected in zip(target, pattern):
        a, b = expected
        if a == 0:
            assert actual == expected, (show(target), show(pattern))
        else:
            assert a == 1
            value = (actual[0], actual[1] - b)
            if variable is not None:
                assert variable == value
            variable = value
    if variable is None:
        assert target_domain is None
        return {'literal_fixed_target': show(target)}
    assert target_domain is not None
    return subset(variable, caller_domain, target_domain)


def literals(path):
    constants = {}
    for node in ast.parse(path.read_text()).body:
        if not isinstance(node, ast.Assign) or len(node.targets) != 1 or not isinstance(node.targets[0], ast.Name):
            continue
        name = node.targets[0].id
        if name == 'TRANSITIONS':
            constants[name] = ast.literal_eval(node.value)
        elif name == 'ACCEPTING':
            assert isinstance(node.value, ast.Call)
            assert isinstance(node.value.func, ast.Name) and node.value.func.id == 'frozenset'
            assert len(node.value.args) == 1 and not node.value.keywords
            constants[name] = frozenset(ast.literal_eval(node.value.args[0]))
    table, accepting = constants['TRANSITIONS'], constants['ACCEPTING']
    assert len(table) == 17
    assert all(len(row) == 2 and all(isinstance(v, int) and 0 <= v < 17 for v in row) for row in table)
    assert accepting == {0, 1, 2, 4, 10, 14, 16}
    return table, accepting


def read_word(table, state, word):
    for letter in word:
        assert letter in 'EN'
        state = table[state][0 if letter == 'E' else 1]
    return state


def word(p):
    assert all(a == 0 and b >= 0 for a, b in p)
    return ''.join('E' * b + 'N' for a, b in p)


def profile(p, dom, table):
    indices = [i for i, v in enumerate(p) if v[0]]
    if not indices:
        w = word(p)
        return {'fixed_word': w, 'final': read_word(table, 0, w)}
    assert len(indices) == 1 and dom is not None
    i = indices[0]
    a, b = p[i]
    assert a == 1
    prefix = word(p[:i]); tail = 'N' + word(p[i + 1:])
    exponent = dom['lower'] + b
    assert exponent >= 0
    q = read_word(table, 0, prefix)
    r = read_word(table, q, 'E' * exponent)
    ee = read_word(table, r, 'EE')
    assert ee == r, (show(p), dom, r, ee)
    return {'prefix': prefix, 'q': q, 'offset': b, 'seed_parameter': dom['lower'],
            'seed_exponent': exponent, 'r': r, 'ee': ee, 'tail': tail,
            'final': read_word(table, r, tail)}


def partition(increments):
    bottom = []; total = 0
    for x in increments:
        assert isinstance(x, int) and x >= 0
        total += x; bottom.append(total)
    rows = bottom[::-1]
    columns = [sum(v >= j for v in rows) for j in range(1, rows[0] + 1)]
    return rows, columns
