#!/usr/bin/env python3
"""Independent all-odd-parameter one-step/DFA/domain review.

Uses affine increments d=3+2h, h>=0, exact collision equations, and the
finite function identity E^2=E^4. No parameter sampling or SG evaluation.
"""
import argparse
import ast
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import subprocess

HEAD = '223f5a5a4ff4dbba708f4b3ad8f09a4ca261e899'
INPUT_SHA = 'a758a75a5ba8894ee8f73f0480b902773afec5db73399dfdae6326063d17e058'
SOURCES = {
    'research/CRIM4_COMPOSITION_GAME.md': '4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md': '2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
    'research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md': '39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126',
    'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md': '95923c94eec4b12ee0b6699c8e36f939c32d91bf173b136dc2b846e79d1343e6',
    'research/crim4_family_automaton_check.py': '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
}
CHECKS = []


def sha(b):
    return hashlib.sha256(b).hexdigest()


def check(ok, name, observed=None):
    CHECKS.append({'name': name, 'ok': bool(ok), 'observed': observed})
    if not ok:
        raise AssertionError((name, observed))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', type=Path, required=True)
    ap.add_argument('--input', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    def git(*arguments):
        return subprocess.check_output(['git', *arguments], cwd=args.repo)

    raw = args.input.read_bytes()
    check(sha(raw) == INPUT_SHA, 'input SHA before content decode', sha(raw))
    note = raw.decode()
    check(HEAD in note, 'fixed source checkpoint matches')
    (args.out / 'frozen_d3_note.md').write_bytes(raw)
    check(git('rev-parse', 'HEAD').decode().strip() == HEAD, 'repository fixed HEAD')
    status = git('status', '--porcelain')
    check(status == b'', 'repository initially clean')
    docs = {}
    for path, expected in SOURCES.items():
        data = git('show', HEAD + ':' + path)
        check(sha(data) == expected, 'exact source digest: ' + path, sha(data))
        docs[path] = data.decode()
    four = docs['research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md']
    interface = docs['research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md']
    check('For every positive c, put A_c=(1,1,1,1,c).' in four and r'G(A_c)=1\quad(c\text{ odd})' in four,
          'fixed Four II positive-odd four-one row=1 domain')
    check(r'E_c=(1,1,1,c,1)\qquad(c\ge1)' in interface and r'2,&c\text{ even}.' in interface,
          'fixed Interface domain includes positive even c=2')
    tree = ast.parse(docs['research/crim4_family_automaton_check.py'])
    assignments = [n for n in tree.body if isinstance(n, ast.Assign)
                   and any(isinstance(t, ast.Name) and t.id == 'TRANSITIONS' for t in n.targets)]
    check(len(assignments) == 1, 'one fixed transition-table literal')
    transitions = ast.literal_eval(assignments[0].value)
    printed_table = ast.literal_eval(note.split('```text\n', 1)[1].split('\n```', 1)[0])
    check(printed_table == transitions, 'draft DFA table exactly equals accepted fixed data')
    E = tuple(row[0] for row in transitions)
    N = tuple(row[1] for row in transitions)
    accept = {0, 1, 2, 4, 10, 14, 16}

    def compose(f, g):
        return tuple(g[f[s]] for s in range(17))

    def power(f, count):
        result = tuple(range(17))
        for _ in range(count):
            result = compose(result, f)
        return result

    e2, e4 = power(E, 2), power(E, 4)
    check(e2 == e4, 'global 17-state function equality E^2=E^4', {'E2': e2, 'E4': e4})
    # Consequently E^(a+2h)=E^a for every a>=2,h>=0. This is a
    # function identity, not a bounded evaluation at selected h values.
    ZERO, ONE, TWO, D = (0, 0), (1, 0), (2, 0), (3, 2)
    y = (ONE, ONE, ZERO, ONE, ONE, ONE, D)

    def operation(c, kind, index=None):
        if kind == 'D':
            i = index - 1
            a, b = c[i]
            assert a >= 1 and b >= 0
            result = c[:i] + ((a - 1, b),) + c[i + 1:]
            while result and result[0] == ZERO:
                result = result[1:]
            return result
        if kind == 'M':
            i = index - 1
            a, b = c[i]
            x, z = c[i + 1]
            return c[:i] + ((a + x, b + z),) + c[i + 2:]
        assert kind == 'F'
        return c[:-1]

    expected = {
        'D1': (ONE, ZERO, ONE, ONE, ONE, D),
        'D2': (ONE, ZERO, ZERO, ONE, ONE, ONE, D),
        'D4': (ONE, ONE, ZERO, ZERO, ONE, ONE, D),
        'D5': (ONE, ONE, ZERO, ONE, ZERO, ONE, D),
        'D6': (ONE, ONE, ZERO, ONE, ONE, ZERO, D),
        'D7': (ONE, ONE, ZERO, ONE, ONE, ONE, (2, 2)),
        'M12': (TWO, ZERO, ONE, ONE, ONE, D),
        'M23': (ONE, ONE, ONE, ONE, ONE, D),
        'M34': (ONE, ONE, ONE, ONE, ONE, D),
        'M45': (ONE, ONE, ZERO, TWO, ONE, D),
        'M56': (ONE, ONE, ZERO, ONE, TWO, D),
        'M67': (ONE, ONE, ZERO, ONE, ONE, (4, 2)),
        'DROP': (ONE, ONE, ZERO, ONE, ONE, ONE),
    }
    positive = [i for i, p in enumerate(y, 1) if p[0] >= 1 and p[1] >= 0]
    check(positive == [1, 2, 4, 5, 6, 7], 'exact legal decrement indices; D3 absent')
    actual = {f'D{i}': operation(y, 'D', i) for i in positive}
    actual.update({f'M{i}{i+1}': operation(y, 'M', i) for i in range(1, 7)})
    actual['DROP'] = operation(y, 'F')
    check(actual == expected, 'complete affine operation set equals the displayed formulas')
    check(len(actual) == 13 and len(set(actual.values())) == 12, '13 formal operations, 12 affine distinct shapes')

    def collision_domain(a, b):
        if len(a) != len(b):
            return {'classification': 'never', 'reason': 'different coordinate counts'}
        root = None
        for (x, u), (z, v) in zip(a, b):
            constant, coefficient = x - z, u - v
            if coefficient == 0:
                if constant != 0:
                    return {'classification': 'never', 'reason': 'unequal constant coordinate'}
            else:
                candidate = Fraction(-constant, coefficient)
                if root is not None and candidate != root:
                    return {'classification': 'never', 'reason': 'inconsistent affine roots'}
                root = candidate
        if root is None:
            return {'classification': 'all h>=0'}
        return {'classification': 'one h>=0' if root.denominator == 1 and root >= 0 else 'outside domain',
                'root': str(root)}

    collisions = []
    for (label_a, a), (label_b, b) in itertools.combinations(actual.items(), 2):
        solved = collision_domain(a, b)
        legal = solved['classification'] in {'all h>=0', 'one h>=0'}
        expected_collision = {label_a, label_b} == {'M23', 'M34'}
        check(legal == expected_collision, 'all-parameter child-collision equation', [label_a, label_b, solved])
        collisions.append({'pair': [label_a, label_b], 'solution': solved})

    def symbolic_state(c):
        transform = tuple(range(17))
        variable_blocks = 0
        for a, b in c:
            if b:
                check(b == 2 and a >= 2, 'variable E block belongs to proven E^(a+2h)=E^a domain', [a, b])
                variable_blocks += 1
            transform = compose(transform, power(E, a))
            transform = compose(transform, N)
        check(variable_blocks <= 1, 'at most one shared-parameter block in this child')
        return transform[0]

    expected_states = {'D1': 5, 'D2': 8, 'D4': 8, 'D5': 9, 'D6': 14, 'D7': 9,
                       'M12': 2, 'M23': 14, 'M34': 14, 'M45': 9, 'M56': 14, 'M67': 9, 'DROP': 12}
    states = {label: symbolic_state(c) for label, c in actual.items()}
    check(states == expected_states, 'all child DFA states hold for every h>=0', states)
    representatives = [label for label in actual if label != 'M34']
    p = [label for label in representatives if states[label] in accept]
    check(p == ['D6', 'M12', 'M23', 'M56'], 'exact four distinct P children', p)

    reply = operation(actual['D1'], 'M', 1)
    check(reply == (ONE, ONE, ONE, ONE, D), 'D1 child has exact legal SG1 reply (1^4,d)')
    check(D[0] >= 1 and D[1] >= 0 and D[0] % 2 == 1 and D[1] % 2 == 0,
          'reply d=3+2h is positive odd for all h>=0; Four II applies')
    drop = tuple(a for a, b in actual['DROP'])
    word = ''.join('E' * x + 'N' for x in drop)
    reversed_swapped = word[::-1].translate(str.maketrans('EN', 'NE'))
    conjugate = tuple(map(len, reversed_swapped[:-1].split('N')))
    partial, total = [], 0
    for c in drop:
        total += c
        partial.append(total)
    cols = [sum(r >= i for r in partial) for i in range(1, total + 1)][::-1]
    transposed = tuple(x - z for x, z in zip(cols, [0] + cols[:-1]))
    check(conjugate == transposed == (1, 1, 1, 2, 1), 'fixed drop conjugation in two encodings')
    check(2 > 0 and 2 % 2 == 0, 'Interface c=2 lies in exact positive-even domain')
    open_rows = [label for label in representatives if label not in p and label not in {'D1', 'DROP'}]
    check(open_rows == ['D2', 'D4', 'D5', 'D7', 'M45', 'M67'], 'exact six unresolved SG1 opportunities', open_rows)
    check(len(p) + 2 + len(open_rows) == 12, 'all distinct children accounted for in mex equivalence')
    check(len(p) > 0 and 'DROP' in representatives, 'actual SG0 and SG2 options present')
    parent_state = symbolic_state(y)
    check(parent_state not in accept, 'parent is N for all odd d>=3; no positive value inferred', parent_state)
    check(git('status', '--porcelain') == status, 'repository unchanged')

    output = {
        'input_sha256': INPUT_SHA, 'head': HEAD, 'sources': SOURCES,
        'parameter': 'd=3+2h for integer h>=0', 'affine_pair_format': '(constant,h coefficient)',
        'parent': y, 'parent_dfa_state': parent_state,
        'raw_operations': actual, 'collision_solutions': collisions,
        'global_E2_equals_E4': {'E2': e2, 'E4': e4}, 'all_parameter_states': states,
        'distinct_P_rows': p, 'D1_fixed_one_reply': reply,
        'drop': {'position': drop, 'conjugate': conjugate, 'imported_value': 2, 'source': 'Interface c=2'},
        'six_open_rows': open_rows,
        'six_U_correspondence': dict(zip([f'U{i}' for i in range(1, 7)], open_rows)),
        'conditional_conclusion': 'all six avoid1 iff Y_d=1; if any equals1 then Y_d>=3',
        'SG1_witness_established': False, 'checks': CHECKS,
        'result': 'complete all-odd-domain reduction verified without a parameter sample or SG evaluation',
    }
    (args.out / 'observations.json').write_text(json.dumps(output, indent=2) + '\n')
    print(json.dumps({k: output[k] for k in ['result', 'distinct_P_rows', 'six_open_rows', 'conditional_conclusion', 'SG1_witness_established']}, indent=2))
    print(f'{len(CHECKS)} exact structural/domain assertions passed; no parameter grid or SG computation.')


if __name__ == '__main__':
    main()
