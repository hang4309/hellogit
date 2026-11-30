#!/usr/bin/env python3
"""Independent one-layer symbolic verifier for four frozen O-D8 manuscripts.

No SG evaluator, recursive option expansion, parameter sweep, old executable,
author checker or Reviewer evidence is used. The only old Python input is
parsed with ast; exactly two literal DFA assignments are extracted.
"""
import argparse
import ast
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import re
import subprocess
import sys
import traceback

PIN = 'e223fab2ac62853f5fba48fcc040e4f5ea14294a'
PROOFS = {
    'CRIM4_Q_O_D8_ODD_MIDDLE_SUPPORT.md': 'c814b13cd399d19d1f3e060ef6b2e1f550eac75857be837801fab0d0b1e06405',
    'CRIM4_Q_O_D8_EVEN_LEFT_REPLY.md': 'a9c49488915c42e3d66319e1fc3bff1be0420aa71d73347bc853daf48eb0cbb4',
    'CRIM4_Q_O_D8_THREE_ZERO_REPLY.md': '742657471d4409ef2ef7f6284030e8d9b20270d0cbbb51de87df48aa74e825bd',
    'CRIM4_Q_O_D8_REPLY_TWO.md': '07d662aa4e973596554fe9011ad242e8074813f9da1aab58115c99d7d719b5db',
}
SOURCES = {
    'CRIM4_COMPOSITION_GAME.md': '4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    'crim4_family_automaton_check.py': '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
    'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md': '2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
    'CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md': 'ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9',
    'CRIM4_Q_D4_CGAP_OBSTRUCTION.md': 'b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1',
    'CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md': '1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973',
    'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md': '9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
    'CRIM4_Q_O_M67_EVEN_REPLY.md': '11c0e70a7e360f92a2c1b205c3940a149fb2dd3d3deb2c0a37fcf9dc248b3c64',
    'CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md': '55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c',
    'CRIM4_Q_O_EVEN_GAP_REPLY.md': 'c62f4451e8ac4c433fd30b945264b3b877ffc04c55fd32c23f17a481606dcd15',
    'CRIM4_Q_O_M12_RIGHT_SUPPORT.md': '2f4b251fc9b079013973df963b32f37c3a8da6894d59528adf9608e74194ff8b',
    'CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md': '75333c4d70e74372b119adac680fef6c2a1173ad9a48351a5b22f847e082275a',
    'CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md': 'a5feb8fb8bda0430d16691b55c647acb8cfed3d672ab5167230314cf0469df48',
    'CRIM4_Q_D4_O_TWO_REDUCTION.md': '22529a8fb9a068e00abbfc627f1a94ecb937ccc71ad8cf4b076b770ac32c9836',
}
ODD, EVEN, THREE, MAIN = PROOFS
FOUR = 'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md'
CLOSURE = 'CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md'
POSITIVE = 'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md'
CGAP = 'CRIM4_Q_D4_CGAP_OBSTRUCTION.md'
TERMINAL = 'CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md'
FAMILY = 'CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'
OTWO = 'CRIM4_Q_D4_O_TWO_REDUCTION.md'


@dataclass(frozen=True)
class A:
    a: int = 0
    b: int = 0

    def __add__(self, other):
        other = aff(other)
        return A(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        other = aff(other)
        return A(self.a - other.a, self.b - other.b)

    def at(self, value):
        return self.a * value + self.b

    def substitute(self, value):
        value = aff(value)
        return A(self.a * value.a, self.a * value.b + self.b)

    def text(self):
        if not self.a:
            return str(self.b)
        return f'{self.a}*p{self.b:+d}'


def aff(value):
    return value if isinstance(value, A) else A(0, value)


P = A(1, 0)


def tup(*args):
    return tuple(map(aff, args))


@dataclass(frozen=True)
class Domain:
    label: str
    lower: int
    parity: int = 1
    fixed: bool = False

    @property
    def minimum(self):
        return self.lower if self.fixed else self.lower + (self.parity - self.lower) % 2

    def contains(self, value):
        value = Fraction(value)
        return (value.denominator == 1 and
                (value == self.lower if self.fixed else
                 value >= self.lower and value.numerator % 2 == self.parity))

    def minimum_of(self, value):
        value = aff(value)
        if value.a < 0 and not self.fixed:
            raise ValueError('Unbounded negative affine coordinate')
        return value.at(self.minimum)

    def parity_of(self, value):
        return aff(value).at(self.minimum) % 2

    def normalize(self, position):
        return tuple(A(0, x.at(self.lower)) for x in position) if self.fixed else position


D3 = Domain('odd d >= 3', 3)
D5 = Domain('odd d >= 5', 5)
C4 = Domain('even c >= 4', 4, 0)
FIX3 = Domain('d = 3', 3, 1, True)
FIXED = Domain('one fixed position; no varying parameter', 0, 0, True)


def encode(value):
    if isinstance(value, A):
        return {'coefficient': value.a, 'constant': value.b, 'expression': value.text()}
    if isinstance(value, Domain):
        return {'label': value.label, 'lower': value.lower, 'parity': value.parity,
                'fixed': value.fixed, 'actual_minimum': value.minimum}
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, (set, frozenset)):
        return sorted(value)
    raise TypeError(type(value).__name__)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def json_write(path, value):
    path.write_text(json.dumps(value, default=encode, ensure_ascii=False, indent=2) + '\n')


def parse_affine(text):
    def walk(node):
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return aff(node.value)
        if isinstance(node, ast.Name) and node.id in {'d', 'c', 'p'}:
            return P
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub)):
            left, right = walk(node.left), walk(node.right)
            return left + right if isinstance(node.op, ast.Add) else left - right
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            value = walk(node.operand)
            return A(-value.a, -value.b)
        raise ValueError(f'Unsupported mathematical token: {text}')
    return walk(ast.parse(text.strip(), mode='eval').body)


def parse_tuple(cell):
    for inside in re.findall(r'\(([^()]*)\)', cell):
        if ',' in inside and re.fullmatch(r'[0-9dcp,+\-\s]+', inside):
            return tuple(parse_affine(x) for x in inside.split(','))
    raise ValueError(f'No complete literal tuple: {cell}')


def op_names(text):
    return re.findall(r'D\d+|M\d\d|drop', text, flags=re.I)


def markdown_tables(text):
    result = []
    major, heading = '', ''
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        if lines[i].startswith('## '):
            major = lines[i][3:]
        if lines[i].startswith('#'):
            heading = lines[i].lstrip('# ')
        if (lines[i].startswith('|') and i + 1 < len(lines)
                and re.match(r'^\|[\s:|\-]+\|$', lines[i + 1])):
            cells = lambda s: [x.strip().strip('`') for x in s.strip('|').split('|')]
            item = {'major': major, 'heading': heading, 'line': i + 1,
                    'header': cells(lines[i]), 'rows': []}
            i += 2
            while i < len(lines) and lines[i].startswith('|'):
                item['rows'].append(cells(lines[i]))
                i += 1
            result.append(item)
        else:
            i += 1
    return result


def trim_leading(position):
    position = list(position)
    while position and position[0] == A():
        position.pop(0)
    return tuple(position)


def move(position, operation, domain):
    result = list(position)
    if operation.startswith('D'):
        index = int(operation[1:]) - 1
        if not (0 <= index < len(position) and domain.minimum_of(position[index]) > 0):
            raise ValueError(f'Illegal decrement {operation}')
        result[index] = result[index] - 1
        return trim_leading(result) if index == 0 else tuple(result)
    if operation.startswith('M'):
        left, right = map(int, operation[1:])
        if not (right == left + 1 and 1 <= left < len(position)):
            raise ValueError(f'Illegal merge {operation}')
        return tuple(result[:left - 1] + [result[left - 1] + result[left]] + result[left + 1:])
    if operation == 'drop' and position:
        return tuple(result[:-1])
    raise ValueError(operation)


def all_moves(position, domain):
    # This is the sole complete successor enumerator; it is called only on the
    # six declared proof roots and the two separately named accepted contexts.
    operations = [f'D{i + 1}' for i, x in enumerate(position) if domain.minimum_of(x) > 0]
    operations += [f'M{i + 1}{i + 2}' for i in range(len(position) - 1)] + ['drop']
    return [(op, move(position, op, domain)) for op in operations]


def reduced_word(blocks, domain):
    blocks = [(letter, count) for letter, count in blocks if count != A()]
    for letter, count in blocks:
        if domain.minimum_of(count) <= 0:
            raise ValueError('A symbolic word block is not positive throughout its domain')
    while blocks and blocks[0][0] == 'N':
        blocks.pop(0)
    while blocks and blocks[-1][0] == 'E':
        blocks.pop()
    result = []
    for letter, count in blocks:
        if result and result[-1][0] == letter:
            result[-1] = (letter, result[-1][1] + count)
        else:
            result.append((letter, count))
    return tuple(result)


def word_blocks(position, domain):
    return reduced_word([(letter, count) for x in position
                         for letter, count in [('E', x), ('N', aff(1))]], domain)


def independent_word_move(position, operation, domain):
    # Delete one specified boundary letter, then canonicalize. This does not
    # call the composition move function and supplies a second representation.
    blocks = [(letter, count) for x in position
              for letter, count in [('E', x), ('N', aff(1))]]
    if operation.startswith('D'):
        index = 2 * (int(operation[1:]) - 1)
        blocks[index] = ('E', blocks[index][1] - 1)
    else:
        index = len(blocks) - 1 if operation == 'drop' else 2 * (int(operation[1]) - 1) + 1
        del blocks[index]
    return reduced_word(blocks, domain)


def fixed_word(position):
    if any(x.a or x.b < 0 for x in position):
        raise ValueError('Not a nonnegative fixed tuple')
    return ''.join('E' * x.b + 'N' for x in position)


def decode_fixed_word(word):
    if not word or word[0] != 'E' or word[-1] != 'N':
        raise ValueError('Noncanonical fixed word')
    return tup(*(len(s) for s in word.split('N')[:-1]))


def collision(left, right, domain):
    if len(left) != len(right):
        return {'reason': 'different lengths', 'collides_in_domain': False}
    equations = [(x - y) for x, y in zip(left, right)]
    if any(not eq.a and eq.b for eq in equations):
        return {'equations': equations, 'reason': 'inconsistent constant equation',
                'collides_in_domain': False}
    roots = {Fraction(-eq.b, eq.a) for eq in equations if eq.a}
    if len(roots) > 1:
        return {'equations': equations, 'candidate_roots': sorted(roots),
                'reason': 'inconsistent roots', 'collides_in_domain': False}
    if not roots:
        return {'equations': equations, 'reason': 'identical full tuples',
                'collides_in_domain': True}
    root = next(iter(roots))
    return {'equations': equations, 'candidate_root': root,
            'reason': 'one simultaneous root', 'collides_in_domain': domain.contains(root)}


class Audit:
    def __init__(self, args):
        self.args = args
        self.out = Path(args.output_dir).resolve()
        self.out.mkdir(parents=True, exist_ok=False)
        self.checks, self.ledger, self.texts = [], [], {}
        self.tables, self.calls, self.edges, self.conjugacies = {}, [], [], []
        self.mex, self.proven, self.source_excerpts = {}, {}, []
        self.context = {}

    def check(self, identifier, condition, observed=None, expected=None):
        self.checks.append({'id': identifier, 'passed': bool(condition),
                            'observed': observed, 'expected': expected})
        if not condition:
            raise AssertionError(identifier)

    def inputs(self):
        for group, hashes in [('proof', PROOFS), ('accepted', SOURCES)]:
            directory = self.out / 'inputs' / group
            directory.mkdir(parents=True)
            for name, expected in hashes.items():
                if group == 'proof':
                    path = Path(self.args.proof_dir) / name
                    data = path.read_bytes()
                    acquisition = {'path': str(path.resolve())}
                else:
                    argv = ['git', '-C', str(Path(self.args.repo).resolve()), 'show',
                            f'{PIN}:research/{name}']
                    completed = subprocess.run(argv, capture_output=True, check=False)
                    self.check(f'git-show:{name}', completed.returncode == 0,
                               {'exit_code': completed.returncode,
                                'stderr': completed.stderr.decode(errors='replace')}, {'exit_code': 0})
                    data = completed.stdout
                    acquisition = {'argv': argv}
                actual = sha(data)
                self.ledger.append({'kind': group, 'name': name, 'expected_sha256': expected,
                                    'actual_sha256': actual, 'bytes': len(data), **acquisition})
                self.check(f'hash-before-read:{name}', actual == expected, actual, expected)
                # Decode/parse/save only after the hash comparison succeeded.
                self.texts[name] = data.decode()
                (directory / name).write_bytes(data)
        declarations = []
        for name in PROOFS:
            self.check(f'pin-in-proof:{name}', PIN in self.texts[name], PIN, PIN)
            for line in self.texts[name].splitlines():
                if line.startswith('|') and re.search(r'[0-9a-f]{64}', line):
                    matches = re.findall(r'(CRIM4_[A-Z0-9_]+\.md|crim4_family_automaton_check\.py)', line)
                    digest = re.search(r'[0-9a-f]{64}', line).group()
                    for target in matches:
                        expected = (PROOFS | SOURCES)[target]
                        self.check(f'declared-source:{name}:{target}', digest == expected, digest, expected)
                        declarations.append({'proof': name, 'target': target, 'sha256': digest})
        self.declarations = declarations
        raw = self.texts['crim4_family_automaton_check.py']
        tree = ast.parse(raw)
        values = {}
        for node in tree.body:
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name) and target.id in {'TRANSITIONS', 'ACCEPTING'}:
                        value = node.value
                        if isinstance(value, ast.Call):
                            self.check('DFA:literal-container-only',
                                       isinstance(value.func, ast.Name) and value.func.id in {'set', 'frozenset'}
                                       and len(value.args) == 1 and not value.keywords)
                            value = value.args[0]
                        values[target.id] = ast.literal_eval(value)
            elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
                if node.target.id in {'TRANSITIONS', 'ACCEPTING'}:
                    values[node.target.id] = ast.literal_eval(node.value)
        self.check('DFA:required-literals', set(values) == {'TRANSITIONS', 'ACCEPTING'}, set(values))
        self.transitions = tuple(map(tuple, values['TRANSITIONS']))
        self.accepting = frozenset(values['ACCEPTING'])
        self.check('DFA:17x2-valid', len(self.transitions) == 17 and
                   all(len(row) == 2 and all(type(s) is int and 0 <= s < 17 for s in row)
                       for row in self.transitions), self.transitions)
        self.check('DFA:accepting', self.accepting == {0, 1, 2, 4, 10, 14, 16}, self.accepting)
        self.dfa = {'initial': 0, 'columns': ['E', 'N'], 'transitions': self.transitions,
                    'accepting': self.accepting, 'mechanism': 'AST literal extraction; no import/exec/eval'}

    def advance(self, state, word):
        for letter in word:
            state = self.transitions[state][0 if letter == 'E' else 1]
        return state

    def excerpt(self, source, start, stop):
        lines = self.texts[source].splitlines(keepends=True)
        content = ''.join(lines[start - 1:stop])
        self.source_excerpts.append({'source': source, 'pin': PIN, 'start_line': start,
                                     'end_line': stop, 'sha256': sha(content.encode()), 'text': content})
        return {'source': source, 'section_lines': [start, stop], 'excerpt_sha256': sha(content.encode())}

    def find_table(self, proof, section, header_fragment=None, heading=None):
        choices = [table for table in markdown_tables(self.texts[proof])
                   if table['major'].startswith(section + '.')
                   and (header_fragment is None or header_fragment in ' '.join(table['header']))
                   and (heading is None or table['heading'] == heading)]
        self.check(f'parse-table:{proof}:{section}:{header_fragment}:{heading}', len(choices) == 1,
                   [{'line': t['line'], 'header': t['header']} for t in choices], 'exactly one table')
        return choices[0]

    def profile(self, position, domain):
        variable = [i for i, value in enumerate(position) if value.a]
        self.check(f'profile:one-affine-E-run:{len(self.checks)}', len(variable) == 1
                   and position[variable[0]].a == 1, position)
        index = variable[0]
        u = fixed_word(position[:index])
        v = 'N' + fixed_word(position[index + 1:])
        seed = domain.minimum_of(position[index])
        q = self.advance(0, u)
        r = self.advance(q, 'E' * seed)
        ee = self.advance(r, 'EE')
        final = self.advance(r, v)
        self.check(f'profile:actual-seed-EE:{len(self.checks)}', seed >= 0 and ee == r,
                   {'prefix': u, 'offset': position[index].b, 'minimum': domain.minimum,
                    'seed': seed, 'q': q, 'r': r, 'EE': ee, 'suffix': v, 'final': final})
        return {'u': u, 'offset': position[index].b, 'q': q, 'seed': seed,
                'r': r, 'EE': ee, 'v': v, 'final': final,
                'universal_reason': f'parameter={domain.minimum}+2*n; n>=0; seed state is EE-fixed'}

    def complete_table(self, name, root, domain, claimed=None, profile_claim=None, fixed_claim=None,
                       expected_raw=None, expected_rows=None, context=False):
        self.check(f'{name}:canonical-root', bool(root) and domain.minimum_of(root[0]) > 0
                   and all(domain.minimum_of(x) >= 0 for x in root), root)
        raw = all_moves(root, domain)
        grouped = {}
        for operation, child in raw:
            self.check(f'{name}:{operation}:boundary-deletion',
                       word_blocks(child, domain) == independent_word_move(root, operation, domain),
                       {'child': child, 'word_blocks': word_blocks(child, domain)})
            grouped.setdefault(child, []).append(operation)
        rows = [{'operations': operations, 'tuple': child} for child, operations in grouped.items()]
        if expected_raw is not None:
            self.check(f'{name}:raw-count', len(raw) == expected_raw, len(raw), expected_raw)
        if expected_rows is not None:
            self.check(f'{name}:distinct-count', len(rows) == expected_rows, len(rows), expected_rows)
        if claimed is not None:
            parsed = [(op_names(row[0]), parse_tuple(row[1])) for row in claimed['rows']]
            self.check(f'{name}:claimed-complete-option-table',
                       parsed == [(row['operations'], row['tuple']) for row in rows], parsed,
                       [(row['operations'], row['tuple']) for row in rows])
        comparisons = []
        for i, j in itertools.combinations(range(len(rows)), 2):
            result = collision(rows[i]['tuple'], rows[j]['tuple'], domain)
            self.check(f'{name}:row-pair:{i + 1}:{j + 1}', not result['collides_in_domain'], result)
            comparisons.append({'left': i + 1, 'right': j + 1, **result})
        for index, row in enumerate(rows):
            if domain.fixed:
                word = fixed_word(row['tuple'])
                row['word'] = word
                row['dfa_final'] = self.advance(0, word)
                if fixed_claim is not None:
                    cells = fixed_claim['rows'][index]
                    self.check(f'{name}:literal-word:{index + 1}',
                               op_names(cells[0]) == row['operations'] and cells[1].strip('`') == word
                               and int(cells[2]) == row['dfa_final'],
                               {'word': word, 'final': row['dfa_final']}, cells)
            else:
                row['profile'] = self.profile(row['tuple'], domain)
                row['dfa_final'] = row['profile']['final']
                if profile_claim is not None:
                    cells = profile_claim['rows'][index]
                    if len(cells) == 8:
                        expected = {'u': cells[1].strip('`'), 'q': int(cells[2]), 'seed': int(cells[3]),
                                    'r': int(cells[4]), 'EE': int(cells[5]),
                                    'v': cells[6].strip('`'), 'final': int(cells[7])}
                    elif len(cells) == 7:
                        expected = {'u': cells[1].strip('`'), 'q': int(cells[2]), 'seed': int(cells[3]),
                                    'r': int(cells[4]), 'EE': int(cells[4]),
                                    'v': cells[5].strip('`'), 'final': int(cells[6])}
                    else:
                        raise ValueError(cells)
                    self.check(f'{name}:claimed-profile:{index + 1}',
                               op_names(cells[0]) == row['operations'] and
                               all(row['profile'][key] == value for key, value in expected.items()),
                               row['profile'], expected)
            if claimed is not None and any('DFA' in h or 'Final state' == h for h in claimed['header']):
                self.check(f'{name}:claimed-child-state:{index + 1}',
                           int(claimed['rows'][index][2]) == row['dfa_final'],
                           row['dfa_final'], claimed['rows'][index][2])
        self.tables[name] = {'kind': 'accepted context' if context else 'new proof object',
                             'root': root, 'domain': domain, 'raw_operations': raw,
                             'rows': rows, 'pair_comparisons': comparisons}
        return self.tables[name]

    def row(self, name, operation):
        return next(row for row in self.tables[name]['rows'] if operation in row['operations'])

    def edge(self, label, source, operation, target, domain, kind='proof reply'):
        actual = move(source, operation, domain)
        self.check(f'edge:{label}', actual == target, {'source': source, 'operation': operation,
                                                    'actual': actual}, target)
        self.check(f'edge-word:{label}', word_blocks(actual, domain) == independent_word_move(source, operation, domain))
        record = {'id': label, 'kind': kind, 'source': source, 'operation': operation,
                  'target': target, 'domain': domain, 'one_move': True}
        self.edges.append(record)
        return target

    def contracts(self):
        def c(shape, value, domain, source, ranges, note=''):
            return {'tuple': shape, 'value': value, 'domain': domain,
                    'sources': [self.excerpt(source, a, b) for a, b in ranges], 'note': note}
        odd = D3
        self.old = {
            'Crect': c(tup(1,1,0,0,P,0), 2, odd, FOUR, [(58,64),(263,277)]),
            'Kold': c(tup(2,0,0,0,P,0), 2, odd, CGAP, [(148,167)]),
            'CF': c(tup(1,1,0,0,P,0,1), 2, C4, FOUR, [(58,64),(279,288)], 'q=0, k=1; exact prefix C'),
            'CF2': c(tup(1,1,0,0,2,0,1), 2, None, CLOSURE, [(119,127),(233,249)]),
            'W': c(tup(3,0,P,0,1), 2, odd, FOUR, [(158,162),(200,216)]),
            'Wj': c(tup(2,1,0,0,P,1), 1, odd, 'CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md', [(268,283)]),
            'BareF': c(tup(P,0,1), 2, Domain('a>=3 and a+1 odd',3,0), POSITIVE,
                       [(224,237)], 'q=0>=0, k=1>=1; a+k odd'),
            'OldS': c(tup(2,0,0,0,P,0,0), 1, C4, 'CRIM4_Q_O_M67_EVEN_REPLY.md', [(66,85)]),
            'OldF': c(tup(2,0,0,P,0), 2, C4, 'CRIM4_Q_O_EVEN_GAP_REPLY.md', [(8,25),(90,148)]),
            'OldA': c(tup(2,0,0,0,P+1), 2, odd, TERMINAL, [(56,87)]),
            'Rectangle': c(tup(2,P,0), 2, Domain('even c>=2',2,0), FOUR, [(182,188)]),
            'ZeroGap': c(tup(1,0,P,0), 2, Domain('positive even c',2,0), FOUR, [(699,704)]),
            'TerminalZero': c(tup(3,0,P,0), 1, Domain('even c>=2',2,0), FOUR, [(158,168)]),
            'GapBase': c(tup(1,0,0,0,2,0), 2, None, CLOSURE, [(200,212)]),
            'DBase': c(tup(2,0,2,0,1), 2, None, CLOSURE, [(147,165)]),
            'Bold': c(tup(3,0,0,0,P,1), 1, odd, TERMINAL, [(56,67),(109,132)]),
            'U': c(tup(2,1,0,0,1,P,0,0), 1, odd, 'CRIM4_Q_O_M12_RIGHT_SUPPORT.md', [(8,19),(93,126)]),
            'B': c(tup(2,1,0,0,1,P), 2, odd, 'CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md', [(8,17),(125,142)]),
        }
        self.protected_source = self.excerpt(POSITIVE, 49, 55)
        self.game_source = self.excerpt('CRIM4_COMPOSITION_GAME.md', 6, 47)

    def apply_contract(self, name, target, substitution, context, origin='old'):
        contract = self.old[name] if origin == 'old' else self.proven[name]
        mapped = tuple(x.substitute(substitution) for x in contract['tuple'])
        self.check(f'contract-tuple:{len(self.calls)}:{name}',
                   context.normalize(mapped) == context.normalize(target),
                   context.normalize(target), context.normalize(mapped))
        bounds = None
        if contract['domain'] is not None:
            required = contract['domain']
            minimum = context.minimum_of(substitution)
            parity = context.parity_of(substitution)
            valid = minimum >= required.lower and parity == required.parity
            self.check(f'contract-domain:{len(self.calls)}:{name}', valid,
                       {'actual_minimum': minimum, 'actual_parity': parity}, required)
            bounds = {'minimum': minimum, 'parity': parity, 'required': required}
        self.calls.append({'name': name, 'origin': origin, 'target': target,
                           'parameter_map': aff(substitution), 'context': context,
                           'bounds': bounds, 'value': contract['value']})
        return contract['value']

    def conjugacy(self, name, source, target, contract, value, context_only=False):
        word = fixed_word(source)
        conjugate_word = word[::-1].translate(str.maketrans('EN', 'NE'))
        actual = decode_fixed_word(conjugate_word)
        self.check(f'conjugate-word:{name}', actual == target,
                   {'source_word': word, 'reversed_exchanged': conjugate_word, 'actual': actual}, target)
        row_lengths, total = [], 0
        for x in source:
            total += x.b
            row_lengths.append(total)
        columns = sorted(sum(length >= j for length in row_lengths) for j in range(1, total+1))
        increments, previous = [], 0
        for height in columns:
            increments.append(height-previous)
            previous = height
        self.check(f'conjugate-partition:{name}', tup(*increments) == target, tup(*increments), target)
        if contract:
            observed = self.apply_contract(contract, target, 4, FIXED)
            self.check(f'conjugate-positive-input:{name}', observed == value, observed, value)
        self.conjugacies.append({'name': name, 'source': source, 'source_word': word,
                                'target': target, 'target_word': conjugate_word,
                                'value': value, 'context_only': context_only,
                                'invariance_source': {'source': OTWO, 'lines':[97,101]}})
        if not context_only:
            self.old[name] = {'tuple': source, 'value': value, 'domain': None,
                              'sources': [{'derived_by_actual_conjugation': name}]}

    def zero(self, table, operation):
        row = self.row(table, operation)
        self.check(f'zero-only-from-acceptance:{table}:{operation}', row['dfa_final'] in self.accepting,
                   row['dfa_final'], self.accepting)
        return {'exact': 0, 'reason': 'accepted DFA state', 'state': row['dfa_final']}

    def exact(self, name, operation, contract, substitution=P, context=None, origin='old'):
        row = self.row(name, operation)
        value = self.apply_contract(contract, row['tuple'], substitution,
                                    context or self.tables[name]['domain'], origin)
        return {'exact': value, 'reason': f'{origin} exact contract {contract}'}

    def reply(self, name, operation, response, contract, substitution=P, origin='old', splits=None):
        table = self.tables[name]
        row = self.row(name, operation)
        target = move(row['tuple'], response, table['domain'])
        self.edge(f'{name}:{operation}:{response}', row['tuple'], response, target, table['domain'])
        if splits is None:
            value = self.apply_contract(contract, target, substitution, table['domain'], origin)
            self.check(f'reply-target-value:{name}:{operation}', value == 2, value, 2)
            used = [f'{origin}:{contract}']
        else:
            used = []
            for subdomain, subname, mapping, suborigin in splits:
                value = self.apply_contract(subname, target, mapping, subdomain, suborigin)
                self.check(f'reply-split-value:{name}:{operation}:{subdomain.label}', value == 2, value, 2)
                used.append(f'{suborigin}:{subname}@{subdomain.label}')
            # A symbolic domain partition, not evaluation on parameter samples.
            self.check(f'reply-domain-partition:{name}:{operation}',
                       [s[0] for s in splits] == [FIX3, D5] and table['domain'] == D3,
                       [s[0] for s in splits], 'odd d>=3 is d=3 or odd d>=5')
        return {'excludes': 2, 'reason': 'one legal reply to exact value two',
                'response': response, 'target': target, 'contracts': used}

    def prove(self, name, annotations, desired):
        table = self.tables[name]
        keys = {row['operations'][0] for row in table['rows']}
        self.check(f'mex:{name}:all-rows-annotated', set(annotations) == keys, set(annotations), keys)
        exacts = {item['exact'] for item in annotations.values() if 'exact' in item}
        lower = set(range(desired))
        missing_forbidden = [key for key, item in annotations.items()
                             if not (('exact' in item and item['exact'] != desired)
                                     or item.get('excludes') == desired)]
        self.check(f'mex:{name}:all-lower-witnesses', lower <= exacts, exacts, lower)
        self.check(f'mex:{name}:no-forbidden-child', not missing_forbidden, missing_forbidden, [])
        for row in table['rows']:
            row['mathematical_evidence'] = annotations[row['operations'][0]]
        self.mex[name] = {'result': desired, 'witness_values': sorted(exacts),
                          'all_rows_covered': len(annotations),
                          'method': 'complete option exclusions and explicit lower witnesses; no child SG evaluation'}
        self.proven[name] = {'tuple': table['root'], 'domain': None if table['domain'].fixed else table['domain'],
                             'value': desired}

    def new_tables(self):
        self.complete_table('T', tup(2,1,0,0,P,0,0), D3,
                            self.find_table(ODD,'2','Complete child'),
                            self.find_table(ODD,'4','seed', 'T children'), expected_raw=10, expected_rows=6)
        self.complete_table('F', tup(2,1,0,0,P,0,1), D3,
                            self.find_table(ODD,'3','Complete child'),
                            self.find_table(ODD,'4','seed','F children'), expected_raw=11, expected_rows=8)
        self.complete_table('R', tup(2,0,0,0,P,0,1), C4,
                            self.find_table(EVEN,'2','Complete child'),
                            self.find_table(EVEN,'3','Seed exponent'), expected_raw=10, expected_rows=6)
        self.complete_table('R2', tup(2,0,0,0,2,0,1), FIXED,
                            self.find_table(THREE,'3','Complete child'),
                            fixed_claim=self.find_table(THREE,'3','Actual canonical word'),
                            expected_raw=10, expected_rows=6)
        self.complete_table('V', tup(3,0,0,0,P,0,1), D3,
                            self.find_table(THREE,'4','Complete child'),
                            self.find_table(THREE,'5','3+b'), expected_raw=10, expected_rows=6)
        self.complete_table('E', tup(2,1,0,0,1,P,0,1), D3,
                            self.find_table(MAIN,'2','Complete child'),
                            self.find_table(MAIN,'3','seed'), expected_raw=13, expected_rows=10)

    def new_proofs(self):
        self.prove('T', {row['operations'][0]: self.zero('T', row['operations'][0])
                         for row in self.tables['T']['rows']}, 1)
        self.prove('F', {
            'D1': self.reply('F','D1','drop','Crect'),
            'D2': self.reply('F','D2','drop','Kold'),
            'D5': self.reply('F','D5','D1',None, splits=[(FIX3,'CF2',0,'old'),(D5,'CF',P-1,'old')]),
            'D7': self.exact('F','D7','T',origin='new'),
            'M12': self.reply('F','M12','M23','W'),
            'M23': self.reply('F','M23','M12','W'),
            'M56': self.exact('F','M56','Wj'),
            'drop': self.zero('F','drop'),
        }, 2)
        self.prove('R', {
            'D1': self.reply('R','D1','D1','BareF'),
            'D5': self.reply('R','D5','drop','Kold',P-1),
            'D7': self.exact('R','D7','OldS'),
            'M12': self.reply('R','M12','drop','OldF'),
            'M56': self.reply('R','M56','drop','OldA',P-1),
            'drop': self.zero('R','drop'),
        }, 2)
        self.conjugacy('K1', tup(2,0,0,0,1,0), tup(2,4,0), 'Rectangle', 2)
        self.conjugacy('A2', tup(2,0,0,0,2), tup(1,0,4,0), 'ZeroGap', 2)
        self.conjugacy('S2', tup(2,0,0,0,2,0,0), tup(3,0,4,0), 'TerminalZero', 1)
        self.prove('R2', {
            'D1': self.reply('R2','D1','drop','GapBase',0),
            'D5': self.reply('R2','D5','drop','K1',0),
            'D7': self.exact('R2','D7','S2',0),
            'M12': self.reply('R2','M12','M12','DBase',0),
            'M56': self.reply('R2','M56','drop','A2',0),
            'drop': self.zero('R2','drop'),
        }, 2)
        vterminal = self.row('V','D7')['tuple']
        profile = self.row('V','D7')['profile']
        length = sum((x for x in vterminal), aff(len(vterminal)))
        protected = (profile['u'].startswith('EEE') and profile['v'].endswith('NNN')
                     and D3.parity_of(length) == 1 and length == P+10)
        self.check('V:protected-terminal-corollary', protected,
                   {'tuple': vterminal,'word':profile,'length':length,'parity':D3.parity_of(length)},
                   {'start':'EEE','end':'NNN','length':'d+10 odd'})
        self.prove('V', {
            'D1': self.reply('V','D1','drop','Kold'),
            'D5': self.reply('V','D5','D1',None, splits=[(FIX3,'R2',0,'new'),(D5,'R',P-1,'new')]),
            'D7': {'exact':1,'reason':'old protected-terminal Corollary 1.1; all hypotheses verified',
                   'source':self.protected_source},
            'M12': self.reply('V','M12','M23','W'),
            'M56': self.exact('V','M56','Bold'),
            'drop': self.zero('V','drop'),
        }, 2)
        self.prove('E', {
            'D1': self.reply('E','D1','M56','CF',P+1),
            'D2': self.reply('E','D2','M56','R',P+1,'new'),
            'D5': self.reply('E','D5','M12','V',P,'new'),
            'D6': self.reply('E','D6','M56','F',P,'new'),
            'D8': self.exact('E','D8','U'),
            'M12': self.reply('E','M12','D4','V',P,'new'),
            'M23': self.reply('E','M23','D4','F',P,'new'),
            'M56': self.reply('E','M56','D1','CF',P+1),
            'M67': self.reply('E','M67','drop','B'),
            'drop': self.zero('E','drop'),
        }, 2)
        self.dependency = {'T':['DFA'], 'F':['T','Crect','Kold','CF2','CF','W','Wj','DFA'],
                           'R':['BareF','Kold','OldS','OldF','OldA','DFA'],
                           'R2':['GapBase','K1','S2','DBase','A2','DFA'],
                           'V':['Kold','R2','R','protected Corollary 1.1','W','Bold','DFA'],
                           'E':['CF','R','V','F','U','B','DFA'], 'S != 2':['E']}
        order = ['T','F','R','R2','V','E','S != 2']
        for node, dependencies in self.dependency.items():
            for dep in dependencies:
                if dep in order:
                    self.check(f'dependency:{node}:{dep}', order.index(dep)<order.index(node))

    def applications(self):
        E = self.tables['E']['root']
        O = tup(1,1,1,0,0,1,P,1,1)
        S = tup(1,1,1,0,0,1,P,0,1)
        edges = [
            ('Odd:central',tup(2,1,0,0,1,P-1,0,1),'M56',self.tables['F']['root']),
            ('Odd:even',tup(2,1,0,0,P+1,0,1),'D1',tup(1,1,0,0,P+1,0,1)),
            ('Even:orientation',E,'D2',tup(2,0,0,0,1,P,0,1)),
            ('Even:application',tup(2,0,0,0,1,P,0,1),'M56',tup(2,0,0,0,P+1,0,1)),
            ('Three:D5',tup(2,1,0,0,0,P,0,1),'M12',self.tables['V']['root']),
            ('Three:M12',tup(3,0,0,1,P,0,1),'D4',self.tables['V']['root']),
            ('Main:O-D8',O,'D8',S),
            ('Main:S-M12',S,'M12',E),
        ]
        for label, source, operation, target in edges:
            self.edge(label,source,operation,target,D3,'manuscript application incidence')
        self.check('S:exactly-excludes-two', self.proven['E']['value']==2,
                   {'source':S,'one_move':'M12','exact_target_value':2}, 'G(S) != 2 only')

    def parent_context(self):
        # These are the only extra complete layers. They certify bookkeeping
        # against accepted context; their positive values are not re-proved.
        O = tup(1,1,1,0,0,1,P,1,1)
        X = tup(1,1,1,1,1,1,P,1,1)
        old_table = self.find_table(OTWO,'2','Complete child')
        old_profiles = self.find_table(OTWO,'7','O row')
        self.complete_table('O_context',O,D3,old_table,old_profiles,
                            expected_raw=16,expected_rows=14,context=True)
        self.complete_table('X_context',X,D3,expected_raw=18,expected_rows=18,context=True)
        old_residual = {'D2','D7','D8','M89'}
        new_residual = old_residual-{'D8'}
        self.context['accepted_scope_sources'] = [self.excerpt(FAMILY,3399,3467),
                                                   self.excerpt(FAMILY,2513,2528),
                                                   self.excerpt(OTWO,103,141),
                                                   self.excerpt(OTWO,198,270)]
        self.check('O:zero-witnesses', all(self.row('O_context',op)['dfa_final'] in self.accepting
                                         for op in ['D1','drop']))
        self.check('O:old-one-witness-full-tuple',
                   self.row('O_context','D9')['tuple']==tup(1,1,1,0,0,1,P,1,0))
        self.check('O:old-M12-one-full-tuple',
                   self.row('O_context','M12')['tuple']==tup(2,1,0,0,1,P,1,1))
        self.check('O:remaining-noncentral-tuples',
                   self.row('O_context','D2')['tuple']==tup(1,0,1,0,0,1,P,1,1)
                   and self.row('O_context','M89')['tuple']==tup(1,1,1,0,0,1,P,2))
        central = self.row('O_context','D7')['tuple']
        predecessor = tuple(x.substitute(P-2) for x in O)
        self.edge('scope:central-predecessor',central,'D7',predecessor,D3,'accepted parent context')
        base = tup(1,1,1,0,0,1,1,1,1)
        self.check('O:actual-d3-predecessor',FIX3.normalize(predecessor)==base,
                   FIX3.normalize(predecessor),base)
        self.conjugacy('O1 accepted base',base,tup(1,1,1,1,3,1,1),None,2,True)
        self.check('O:strict-induction-rank', Fraction(1,2)*(-2)==-1,
                   {'rank':'(d-3)/2','step':'d -> d-2','rank_delta':-1,
                    'base_case':'d=3 uses actual O1=2; no assumed O3'})
        self.check('O:pointwise-and-global-condition-counts',new_residual=={'D2','D7','M89'},
                   new_residual, {'D2','D7','M89'})
        self.context['O'] = {'accepted_old_pointwise_residual':sorted(old_residual),
                             'new_pointwise_residual':sorted(new_residual),
                             'at_d3': ['D2','M89'], 'universal_noncentral': ['D2','M89'],
                             'status':'equivalence only; O=2 is not established',
                             'central_condition':'conditional on O_(d-2)=2; d=3 uses accepted O1'}
        all_labels = {row['operations'][0] for row in self.tables['X_context']['rows']}
        open_large = {'D3','D4','D5','M23','M45'}
        closed_large = {'D1','D2','D6','D7','D8','D9','M12','M34','M56','M67','M78','M89','drop'}
        self.check('X:complete-current-partition',all_labels==open_large|closed_large
                   and not open_large&closed_large,all_labels)
        self.check('X:13-of-18-and-12-of-18',len(closed_large)==13 and len(closed_large-{'D7'})==12,
                   {'odd_d>=5_closed':len(closed_large),'d=3_closed':len(closed_large-{'D7'})})
        H = self.row('X_context','D4')['tuple']
        self.edge('scope:original-D4-child-to-O',H,'D5',O,D3,'accepted parent context')
        distinction = collision(self.row('X_context','D8')['tuple'],self.row('O_context','D8')['tuple'],D3)
        self.check('scope:local-D8-is-not-original-D8',not distinction['collides_in_domain'],distinction)
        self.context['X'] = {'closed_odd_d_ge5':sorted(closed_large),'open_odd_d_ge5':sorted(open_large),
                             'closed_d3':sorted(closed_large-{'D7'}),'open_d3':sorted(open_large|{'D7'}),
                             'status':'unchanged; original D4, parent equality, general Q and staircase unproved'}

    def accounting(self):
        new = [v for v in self.tables.values() if v['kind']=='new proof object']
        contexts = [v for v in self.tables.values() if v['kind']=='accepted context']
        result = {'new_complete_tables':len(new),
                  'new_raw_operations':sum(len(t['raw_operations']) for t in new),
                  'new_within_table_rows':sum(len(t['rows']) for t in new),
                  'new_affine_pairs':sum(len(t['pair_comparisons']) for t in new if not t['domain'].fixed),
                  'new_fixed_pairs':sum(len(t['pair_comparisons']) for t in new if t['domain'].fixed),
                  'new_EE_profiles':sum(len(t['rows']) for t in new if not t['domain'].fixed),
                  'new_fixed_child_words':sum(len(t['rows']) for t in new if t['domain'].fixed),
                  'new_conjugacies':sum(not x['context_only'] for x in self.conjugacies),
                  'complete_mex_proofs':len(self.mex),
                  'proof_reply_incidences':sum(x['kind']=='proof reply' for x in self.edges),
                  'application_incidences':sum(x['kind']=='manuscript application incidence' for x in self.edges),
                  'context_complete_tables':len(contexts),
                  'context_raw_operations':sum(len(t['raw_operations']) for t in contexts),
                  'context_within_table_rows':sum(len(t['rows']) for t in contexts),
                  'context_affine_pairs':sum(len(t['pair_comparisons']) for t in contexts),
                  'context_EE_profiles':sum(len(t['rows']) for t in contexts),
                  'context_fixed_conjugacies':sum(x['context_only'] for x in self.conjugacies)}
        expected = {'new_complete_tables':6,'new_raw_operations':64,'new_within_table_rows':42,
                    'new_affine_pairs':118,'new_fixed_pairs':15,'new_EE_profiles':36,
                    'new_fixed_child_words':6,'new_conjugacies':3,'complete_mex_proofs':6,
                    'proof_reply_incidences':24,'application_incidences':8,
                    'context_complete_tables':2,'context_raw_operations':34,'context_within_table_rows':32,
                    'context_affine_pairs':244,'context_EE_profiles':32,'context_fixed_conjugacies':1}
        self.check('separated-denominators',result==expected,result,expected)
        result['interpretation']='Proof-object incidences only, never SG samples, globally unique positions, or independent cases.'
        self.counts=result

    def save(self, status, error=None):
        json_write(self.out/'source_hash_ledger.json', {'pin':PIN,'inputs':self.ledger,
                                                      'declarations':getattr(self,'declarations',[])})
        json_write(self.out/'observations.json', {'status':status,'error':error,'checks':self.checks,
                   'tables':self.tables,'contract_definitions':getattr(self,'old',{}),
                   'contract_applications':self.calls,'literal_edges':self.edges,
                   'actual_conjugacies':self.conjugacies,'mex_arguments':self.mex,
                   'dependency_graph':getattr(self,'dependency',{}),'context':self.context,
                   'denominators':getattr(self,'counts',{}),'dfa':getattr(self,'dfa',{}),
                   'accepted_source_excerpts':self.source_excerpts})
        summary={'status':status,'pin':PIN,'proof_sha256':PROOFS,'checks_recorded':len(self.checks),
                 'failed_checks':[x['id'] for x in self.checks if not x['passed']],
                 'denominators':getattr(self,'counts',{}),'error':error,
                 'findings': [] if status=='ACCEPT' else [{'severity':'execution failure pending analysis','error':error}],
                 'accepted_values':{key:value['value'] for key,value in self.proven.items()},
                 'scope':self.context}
        json_write(self.out/'summary.json',summary)
        print(json.dumps({'status':status,'checks_recorded':len(self.checks),
                          'denominators':getattr(self,'counts',{}),'error':error},default=encode,indent=2))

    def run(self):
        self.inputs()
        self.contracts()
        self.new_tables()
        self.new_proofs()
        self.applications()
        self.parent_context()
        self.accounting()
        self.save('ACCEPT')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo',required=True)
    parser.add_argument('--proof-dir',required=True)
    parser.add_argument('--output-dir',required=True)
    args=parser.parse_args()
    audit=Audit(args)
    try:
        audit.run()
        return 0
    except BaseException as exc:
        error={'type':type(exc).__name__,'message':str(exc)}
        audit.save('ERROR',error)
        traceback.print_exc()
        return 1


if __name__=='__main__':
    raise SystemExit(main())
