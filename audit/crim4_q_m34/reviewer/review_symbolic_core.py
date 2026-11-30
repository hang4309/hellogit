"""New independent one-step symbolic helpers for the M34 review.

No SG evaluation, parameter sampling, successor search or old-code execution.
Each affine coordinate is the pair (coefficient of d, constant term).
"""
from fractions import Fraction
import ast
import re


def coordinate(token):
    token = token.strip()
    if re.fullmatch(r'-?\d+', token):
        return (0, int(token))
    match = re.fullmatch(r'd(?:([+-])(\d+))?', token)
    assert match, token
    return (1, (1 if match[1] == '+' else -1) * int(match[2]) if match[1] else 0)


def parse_tuple(text):
    text = text.strip().strip('`').strip()
    assert text.startswith('(') and text.endswith(')'), text
    return tuple(coordinate(x) for x in text[1:-1].split(','))


def pretty(position):
    def term(value):
        a, b = value
        if a == 0:
            return str(b)
        assert a == 1
        return 'd' if b == 0 else 'd' + ('+' if b > 0 else '-') + str(abs(b))
    return '(' + ','.join(term(x) for x in position) + ')'


def add(left, right):
    return (left[0] + right[0], left[1] + right[1])


def domain_positive(value):
    a, b = value
    assert a in {0, 1}
    return 3 * a + b >= 1


def apply(position, operation):
    result = list(position)
    if operation == 'drop':
        assert result
        return tuple(result[:-1])
    match = re.fullmatch(r'D(\d+)', operation)
    if match:
        index = int(match[1]) - 1
        assert 0 <= index < len(result)
        assert domain_positive(result[index]), (operation, pretty(position))
        a, b = result[index]
        result[index] = (a, b - 1)
        if index == 0:
            while result and result[0] == (0, 0):
                result.pop(0)
            if result:
                assert domain_positive(result[0])
        return tuple(result)
    match = re.fullmatch(r'M([1-9])([1-9])', operation)
    assert match, operation
    left, right = int(match[1]) - 1, int(match[2]) - 1
    assert right == left + 1 and right < len(result)
    return tuple(result[:left] + [add(result[left], result[right])] + result[right + 1:])


def complete_one_step(position):
    operations = []
    for index, value in enumerate(position, 1):
        if value == (0, 0):
            continue
        assert domain_positive(value), pretty(position)
        operations.append('D' + str(index))
    operations += ['M' + str(i) + str(i + 1) for i in range(1, len(position))]
    operations.append('drop')
    groups = {}
    for operation in operations:
        child = apply(position, operation)
        groups.setdefault(child, []).append(operation)
    return operations, groups


def exact_collision(left, right):
    """Solve all coordinate equalities, then intersect with odd integers >=3."""
    if len(left) != len(right):
        return {'possible': False, 'reason': 'different lengths'}
    candidate = None
    equations = []
    for x, y in zip(left, right):
        a, b = x[0] - y[0], x[1] - y[1]
        equations.append([a, b])
        if a == 0:
            if b:
                return {'possible': False, 'reason': 'inconsistent constant coordinate', 'equations': equations}
            continue
        value = Fraction(-b, a)
        if candidate is not None and candidate != value:
            return {'possible': False, 'reason': 'inconsistent affine roots', 'equations': equations}
        candidate = value
    if candidate is None:
        return {'possible': True, 'reason': 'identical affine tuple', 'equations': equations}
    in_domain = candidate.denominator == 1 and candidate >= 3 and candidate.numerator % 2 == 1
    return {'possible': in_domain, 'candidate': str(candidate), 'equations': equations,
            'reason': 'root in domain' if in_domain else 'root outside odd d>=3'}


def read_dfa_literals(path):
    tree = ast.parse(path.read_text())
    constants = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            if name == 'TRANSITIONS':
                constants[name] = ast.literal_eval(node.value)
            if name == 'ACCEPTING':
                assert isinstance(node.value, ast.Call)
                assert isinstance(node.value.func, ast.Name) and node.value.func.id == 'frozenset'
                assert len(node.value.args) == 1 and not node.value.keywords
                constants[name] = frozenset(ast.literal_eval(node.value.args[0]))
    assert len(constants['TRANSITIONS']) == 17
    assert all(len(row) == 2 and all(isinstance(x, int) and 0 <= x < 17 for x in row)
               for row in constants['TRANSITIONS'])
    assert constants['ACCEPTING'] == {0, 1, 2, 4, 10, 14, 16}
    return constants['TRANSITIONS'], constants['ACCEPTING']


def transition(table, start, word):
    state = start
    for letter in word:
        assert letter in 'EN'
        state = table[state][0 if letter == 'E' else 1]
    return state


def fixed_word(increments):
    assert all(a == 0 and b >= 0 for a, b in increments)
    return ''.join('E' * b + 'N' for a, b in increments)


def variable_profile(position, table):
    variables = [i for i, value in enumerate(position) if value[0] != 0]
    assert len(variables) == 1
    i = variables[0]
    a, b = position[i]
    assert a == 1 and 3 + b >= 0
    prefix = fixed_word(position[:i])
    tail = 'N' + fixed_word(position[i + 1:])
    q = transition(table, 0, prefix)
    seed_exponent = 3 + b
    r = transition(table, q, 'E' * seed_exponent)
    ee = transition(table, r, 'EE')
    final = transition(table, r, tail)
    assert ee == r, (pretty(position), r, ee)
    return {'prefix': prefix, 'offset': b, 'q': q, 'seed_exponent': seed_exponent,
            'r': r, 'ee': ee, 'tail': tail, 'final': final}


def fixed_partition(increments):
    total = 0
    bottom = []
    for value in increments:
        assert isinstance(value, int) and value >= 0
        total += value
        bottom.append(total)
    rows = list(reversed(bottom))
    columns = [sum(row >= index for row in rows) for index in range(1, rows[0] + 1)]
    return rows, columns
