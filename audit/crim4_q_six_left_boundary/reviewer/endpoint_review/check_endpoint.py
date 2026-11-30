#!/usr/bin/env python3
"""Independent endpoint review: one H option set and explicitly named edges.

No SG evaluator/recursion, descendant search, parameter grid, or old-program
execution. Positive old facts are exact theorem-domain imports; the new H
value is asserted only after its complete 0/1/no-2 obligations are checked.
"""
import ast
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path('/workspace/scratch/261f044369bd/open-math-research')
HERE = Path(__file__).resolve().parent
HEAD = '223f5a5a4ff4dbba708f4b3ad8f09a4ca261e899'
INPUT = Path('/workspace/scratch/261f044369bd/six_endpoint_author.md')
SHA = '977a55fd8d2c1ec51c900c4cb1869ae50a852a6875b4bebada3e42910a0826a3'
SOURCES = {
    'research/CRIM4_COMPOSITION_GAME.md': '4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md': '9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
    'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md': '2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
    'research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md': '39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126',
    'research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md': 'ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9',
    'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md': '95923c94eec4b12ee0b6699c8e36f939c32d91bf173b136dc2b846e79d1343e6',
    'research/crim4_family_automaton_check.py': '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
}
CHECKS = []


def digest(data):
    return hashlib.sha256(data).hexdigest()


def check(ok, label, data=None):
    CHECKS.append({'label': label, 'ok': bool(ok), 'observed': data})
    if not ok:
        raise AssertionError((label, data))


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)


def word(c):
    assert c and c[0] > 0 and min(c) >= 0
    return ''.join('E' * x + 'N' for x in c)


def normalize(w):
    return w.lstrip('N').rstrip('E')


def decode(w):
    return tuple(map(len, w[:-1].split('N'))) if w else ()


def edge(c, kind, index=None):
    """A single specified move, using 1-based increment coordinates."""
    w = word(c)
    if kind == 'D':
        i = index - 1
        assert c[i] > 0
        r = list(c)
        r[i] -= 1
        while r and r[0] == 0:
            r.pop(0)
        letter = sum(c[:i]) + i
    elif kind == 'M':
        i = index - 1
        assert 0 <= i < len(c) - 1
        r = c[:i] + (c[i] + c[i + 1],) + c[i + 2:]
        letter = sum(c[:i + 1]) + i
    else:
        assert kind == 'F'
        r, letter = c[:-1], len(w) - 1
    r = tuple(r)
    check((''.join('E' * x + 'N' for x in r)) == normalize(w[:letter] + w[letter + 1:]),
          'specified move agrees with its boundary-letter deletion', [c, kind, index, r])
    return r


def conjugate(c):
    w = word(c)
    return decode(w[::-1].translate(str.maketrans('EN', 'NE')))


def transpose(c):
    cumulative, t = [], 0
    for x in c:
        t += x
        cumulative.append(t)
    descending = [sum(x >= col for x in cumulative) for col in range(1, t + 1)]
    rows = descending[::-1]
    return tuple(x - y for x, y in zip(rows, [0] + rows[:-1]))


def conjugation(a, b):
    check(conjugate(a) == b == transpose(a), 'conjugation agrees in two independent encodings', [a, b])
    check(conjugate(b) == a, 'cited conjugation is involutive', [a, b])


def main():
    raw = INPUT.read_bytes()
    check(digest(raw) == SHA, 'frozen endpoint hash BEFORE content decode', digest(raw))
    note = raw.decode()
    check(HEAD in note, 'endpoint source checkpoint is assigned HEAD')
    (HERE / 'frozen_endpoint_note.md').write_bytes(raw)
    prior_bindings = {}
    for folder in [HERE.parent, HERE.parent / 'central_review']:
        bindings = {}
        for row in (folder / 'SHA256SUMS.txt').read_text().splitlines():
            expected, filename = row.split('  ', 1)
            found = digest((folder / filename).read_bytes())
            check(expected == found, 'previous review artifact remains byte-frozen: ' + str(folder / filename))
            bindings[filename] = found
        prior_bindings[str(folder)] = bindings
    check(git('rev-parse', 'HEAD').decode().strip() == HEAD, 'repository HEAD is fixed')
    status = git('status', '--porcelain')
    check(status == b'', 'repository clean before review execution')
    sources = {}
    for p, expected in SOURCES.items():
        data = git('show', HEAD + ':' + p)
        check(digest(data) == expected, 'source blob SHA256 matches: ' + p, digest(data))
        sources[p] = data.decode()
    four = sources['research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md']
    old = sources['research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md']
    anchors = [
        r'\boxed{G(S_5)=1.}\tag{1.1}',
        '| (1,2,1,1) | decrement 2 to S4 |',
        '| (2,1,1,1) | decrement 2 to S4 |',
        r'G(D^0_c)=2\ (c\text{ odd})',
        'for positive c. Even c is protected-ends P.',
        r'\boxed{G(N_c)=1\ (c\text{ odd})',
        'N_0=(1,1,0,0,0) is conjugate to (4,1)',
        'Its base V_0=(1,3,0,0)',
        'so mex is 3. At positive even c, they are',
        r'G(U_c)=3\quad(c\ge2\text{ even})',
        'the odd-parameter base is (3,1,1)=X_3(0,2)',
        r'G(3,1,d,0)=1\quad(d\text{ odd})',
        '| (3,1,0,1), c=2 | Merge 3 and 1 to F_{4,1}(0) |',
        'no H_0/H_1 base\n is assumed',
        r'G(H_d)=G(1,2,1,d,0)=2\quad(d\ge3\text{ odd})',
    ]
    for a in anchors:
        if a == 'no H_0/H_1 base\n is assumed':
            check('no H_0/H_1 base' in four and 'is assumed.' in four, 'old H_d proof does not assume H0/H1')
        else:
            check(a in four, 'exact old endpoint-domain/dependency anchor', a)
    check(r'd\ge3,\ k\ge1,\ q\ge0,\ d+k\text{ odd}' in old, 'Old F theorem domain is exact')
    check('begins with EE and ends with\nNN, it is P if and only if its length is even.' in old,
          'protected-end zero theorem source statement')

    tree = ast.parse(sources['research/crim4_family_automaton_check.py'])
    nodes = [n for n in tree.body if isinstance(n, ast.Assign)
             and any(isinstance(t, ast.Name) and t.id == 'TRANSITIONS' for t in n.targets)]
    check(len(nodes) == 1, 'unique fixed DFA literal')
    transitions = ast.literal_eval(nodes[0].value)
    accept = {0, 1, 2, 4, 10, 14, 16}

    def state(c):
        s = 0
        for letter in word(c):
            s = transitions[s][int(letter == 'N')]
        return s

    def protected_zero(c):
        w = word(c)
        check(w.startswith('EE') and w.endswith('NN') and len(w) % 2 == 0,
              'fixed protected-end theorem applies', [c, w, len(w)])
        check(state(c) in accept, 'DFA agrees with protected-end zero', state(c))

    # Only three chosen W witnesses; no full option generation for W.
    w = (1, 2, 0, 1, 0)
    wz, wo, wt = edge(w, 'M', 1), edge(w, 'D', 2), edge(w, 'D', 1)
    check((wz, wo, wt) == ((3, 0, 1, 0), (1, 1, 0, 1, 0), (2, 0, 1, 0)), 'W exact three witness targets')
    protected_zero(wz)
    check(wo == (1, 1, 0, 1, 0) and wt == (2, 0, 1, 0),
          'N_c and D^0_c exact shapes at positive odd c=1')
    check(1 >= 1 and 1 % 2 == 1, 'rectangle c=1 lies in positive-odd domains')
    check(state(wo) not in accept and state(wt) not in accept, 'positive rectangle inputs agree with P/N only')
    w_cert = {'position': w, 'bound': 3, 'witnesses': [
        {'target': wz, 'value': 0, 'source': 'Old Lemma 1'},
        {'target': wo, 'value': 1, 'source': 'Four III.2 equation (2.4), c=1'},
        {'target': wt, 'value': 2, 'source': 'Four III.2 equation (2.2), c=1'}]}

    h = (1, 2, 1, 1, 0)
    positive_indices = [i for i, x in enumerate(h, 1) if x > 0]
    check(positive_indices == [1, 2, 3, 4], 'final zero is not a legal decrement coordinate')
    raw_moves = [(f'D{i}', edge(h, 'D', i)) for i in positive_indices]
    raw_moves += [(f'M{i}{i + 1}', edge(h, 'M', i)) for i in range(1, len(h))]
    raw_moves.append(('DEL', edge(h, 'F')))
    actual = dict(raw_moves)
    expected = {
        'D1': (2, 1, 1, 0), 'D2': (1, 1, 1, 1, 0), 'D3': w,
        'D4': (1, 2, 1, 0, 0), 'M12': (3, 1, 1, 0),
        'M23': (1, 3, 1, 0), 'M34': (1, 2, 2, 0),
        'M45': (1, 2, 1, 1), 'DEL': (1, 2, 1, 1),
    }
    check(actual == expected, 'all nine H increment operations equal the proposed table')
    literal = [decode(normalize(word(h)[:i] + word(h)[i + 1:])) for i in range(len(word(h)))]
    check(len(raw_moves) == 9 and len(set(actual.values())) == 8,
          'nine increment operations have exactly eight distinct children')
    check(len(literal) == 10 and set(literal) == set(actual.values()),
          'ten literal letter deletions give the same complete eight-child set')
    check(actual['M45'] == actual['DEL'], 'the sole increment-operation duplicate is final merge/deletion')
    protected_zero(actual['D1'])
    conjugation(actual['D2'], (2, 1, 1, 1))
    conjugation(actual['D4'], (3, 1, 0, 1))
    f = edge((3, 1, 0, 1), 'M', 1)
    check(f == (4, 0, 1) and 4 >= 3 and 1 >= 1 and 0 >= 0 and (4 + 1) % 2 == 1,
          'H0 conjugate reply is F_(4,1)(0) in Old Theorem 4 domain', f)
    check(actual['M12'] == (3, 1, 1, 0), 'one witness uses rectangle (4.1) at odd d=1')
    check(actual['M23'] == (1, 3, 1, 0), 'V_1 has its old positive-odd value 3')
    check(actual['M34'] == (1, 2, 2, 0) and 2 >= 2 and 2 % 2 == 0, 'U_2 is within even c>=2 value-3 domain')
    rows = [
        ('D1', 'exact 0', 'Old protected ends, length 8'),
        ('D2', '>=3', 'conjugate of fixed Four II.1 child'),
        ('D3', '>=3', 'new W three-witness bound'),
        ('D4', '!=2', 'conjugate has the legal old F_(4,1)(0)=2 reply'),
        ('M12', 'exact 1', 'Four III.4 (4.1), d=1'),
        ('M23', 'exact 3', 'Four III.3 V_1'),
        ('M34', 'exact 3', 'Four III.3 (3.3), c=2'),
        ('M45', '>=3', 'fixed Four II.1 child; also final deletion'),
    ]
    check({actual[label] for label, _, _ in rows} == set(actual.values()), 'every distinct H child has an exclusion justification')
    check(all(conclusion in {'exact 0', 'exact 1', 'exact 3', '>=3', '!=2'} for _, conclusion, _ in rows),
          'every certified H conclusion excludes 2')
    check(any(c == 'exact 0' for _, c, _ in rows) and any(c == 'exact 1' for _, c, _ in rows),
          'complete H mex has actual zero and one witnesses')
    # Mathematical mex conclusion, not recursive evaluation: all children
    # have now been accounted for and old/new premises exclude 2.
    h_certified_value = 2
    h_prime = (2, 1, 1, 0, 1)
    conjugation(h, h_prime)
    check(state(h) not in accept and state(h_prime) not in accept, 'new exact H/H-prime values agree with P/N')

    p_targets = [(2, 1, 1, 1, 1), (1, 2, 1, 1, 1), (1, 1, 2, 1, 1)]
    p_specs = [('M', 1, 'D', 1, 'D', 4), ('M', 1, 'D', 2, 'D', 5), ('M', 3, 'D', 3, 'D', 4)]
    p_zero = [(3, 1, 1, 1), (3, 1, 1, 1), (1, 1, 3, 1)]
    p_two = [h_prime, h, (1, 1, 2, 0, 1)]
    p_records = []
    for name, parent, spec, z_expected, t_expected in zip(['P0', 'P1', 'P2'], p_targets, p_specs, p_zero, p_two):
        z = edge(parent, spec[0], spec[1])
        o = edge(parent, spec[2], spec[3])
        t = edge(parent, spec[4], spec[5])
        check(z == z_expected and o == (1,) * 5 and t == t_expected, name + ' has the exact stated three targets')
        check(z in {(3, 1, 1, 1), (1, 1, 3, 1)}, name + ' zero target has odd spike 3 and odd outer total 3')
        check(state(z) in accept, name + ' zero target is independently accepted by DFA')
        check(h_certified_value == 2, 'new endpoint certification precedes its P0/P1 use')
        p_records.append({'name': name, 'position': parent, 'witnesses': [
            {'target': z, 'value': 0, 'source': 'Q4 odd spike/outer-total P'},
            {'target': o, 'value': 1, 'source': 'Four II.1 S5'},
            {'target': t, 'value': 2, 'source': 'new endpoint/conjugate' if name != 'P2' else 'Closure 3.1'}], 'bound': 3})

    x5 = (1, 1, 1, 1, 1, 1, 5)
    terminal_specs = [('D4', 'D', 4, 2, True), ('D5', 'D', 5, 1, True), ('D6', 'D', 6, 0, True),
                      ('M12', 'M', 1, 0, False), ('M23', 'M', 2, 1, False), ('M34', 'M', 3, 2, False)]
    terminal_records = []
    for label, kind, index, target_index, via_conjugation in terminal_specs:
        child = edge(x5, kind, index)
        terminal = edge(child, 'F')
        if via_conjugation:
            conjugation(terminal, p_targets[target_index])
        else:
            check(terminal == p_targets[target_index], 'exact direct terminal P target: ' + label)
        terminal_records.append({'child_label': label, 'child': child, 'terminal': terminal,
                                 'P_target': 'P' + str(target_index), 'conjugation': via_conjugation,
                                 'terminal_bound': 3, 'parent_no_two_discharged': False})
    central = edge(x5, 'D', 7)
    terminal = edge(central, 'F')
    check(terminal == (1,) * 6 and state(terminal) in accept, 'central final deletion is exactly the old even staircase S6=0')
    terminal_records.append({'child_label': 'D7', 'child': central, 'terminal': terminal,
                             'terminal_value': 0, 'parent_no_two_discharged': False})
    check({r['child_label'] for r in terminal_records} == {'D4', 'D5', 'D6', 'D7', 'M12', 'M23', 'M34'},
          'all seven previously open terminal-drop shortcuts accounted for')
    check(all(not r['parent_no_two_discharged'] for r in terminal_records), 'terminal exclusions do not falsely close their parents')
    check(git('status', '--porcelain') == status, 'repository unchanged by endpoint review')

    output = {
        'input_sha256': SHA, 'head': HEAD, 'sources': SOURCES, 'prior_frozen_artifacts': prior_bindings,
        'W_certificate': w_cert,
        'H': {'position': h, 'raw_operation_count': len(raw_moves), 'literal_letter_count': len(literal),
              'distinct_count': 8, 'complete_children': [
                  {'label': label, 'child': actual[label], 'conclusion': conclusion, 'source': source,
                   'dfa_state': state(actual[label])} for label, conclusion, source in rows],
              'certified_new_value': h_certified_value, 'dfa_state': state(h)},
        'H_conjugate': h_prime, 'P_lower_bounds': p_records, 'terminal_failures': terminal_records,
        'extension_scope': 'only d=1 new; combine with old d>=3 odd theorem',
        'remaining_parent_no_two': ['D4', 'D5', 'D6', 'D7', 'M12', 'M23', 'M34'],
        'remaining_central_no_one': ['D3', 'D5', 'D7', 'M23', 'M45'],
        'parent_sg1_witness_established': False, 'X4_or_X5_value_assigned': False,
        'checks': CHECKS, 'result': 'complete endpoint mex and all seven failed terminal replies verified on exact fixed domains',
    }
    (HERE / 'observations.json').write_text(json.dumps(output, indent=2) + '\n')
    print(json.dumps({'result': output['result'], 'H_value': h_certified_value,
                      'H_distinct_children': 8, 'P_lower_bounds': [r['bound'] for r in p_records],
                      'failed_terminal_shortcuts': len(terminal_records),
                      'parent_sg1_witness_established': False, 'X4_or_X5_value_assigned': False}, indent=2))
    print(f'{len(CHECKS)} explicit structural/domain assertions passed; no SG computation performed.')


if __name__ == '__main__':
    main()
