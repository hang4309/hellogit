#!/usr/bin/env python3
"""Independent complete immediate B6 review with V explicitly unexpanded.

Only one finite one-step set, six chosen replies, conjugation, fixed DFA,
and exact source-domain imports. No SG evaluator or descendant search.
"""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import subprocess

HEAD = '223f5a5a4ff4dbba708f4b3ad8f09a4ca261e899'
INPUT_SHA = 'dacf79f6ff2bd17c7ac4ea6fcb8631119eb7dc7a21e87595ece876fb20efe780'
D3_SHA = 'a758a75a5ba8894ee8f73f0480b902773afec5db73399dfdae6326063d17e058'
SOURCES = {
    'research/CRIM4_COMPOSITION_GAME.md': '4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md': '2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
    'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md': '95923c94eec4b12ee0b6699c8e36f939c32d91bf173b136dc2b846e79d1343e6',
    'research/crim4_family_automaton_check.py': '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
    'research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md': '39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126',
}
CHECKS = []


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def check(ok, name, observed=None):
    CHECKS.append({'name': name, 'ok': bool(ok), 'observed': observed})
    if not ok:
        raise AssertionError((name, observed))


def main():
    ap = argparse.ArgumentParser()
    for flag in ['repo', 'input', 'd3-input', 'out']:
        ap.add_argument('--' + flag, required=True, type=Path)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    def git(*argv):
        return subprocess.check_output(['git', *argv], cwd=args.repo)

    raw = args.input.read_bytes()
    check(digest(raw) == INPUT_SHA, 'B6 target hash verified before content decode', digest(raw))
    note = raw.decode()
    (args.out / 'frozen_b6_note.md').write_bytes(raw)
    d3raw = args.d3_input.read_bytes()
    check(digest(d3raw) == D3_SHA, 'separate frozen D3 input matches claimed dependency', digest(d3raw))
    check(D3_SHA in note and HEAD in note, 'B6 text correctly binds D3 and fixed source checkpoint')
    check(git('rev-parse', 'HEAD').decode().strip() == HEAD, 'repository fixed HEAD')
    before = git('status', '--porcelain')
    check(before == b'', 'repository clean before check')
    docs = {}
    for path, expected in SOURCES.items():
        data = git('show', HEAD + ':' + path)
        check(digest(data) == expected, 'fixed source digest: ' + path, digest(data))
        docs[path] = data.decode()
    four = docs['research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md']
    anchors = [
        'For every positive c, put A_c=(1,1,1,1,c).',
        r'G(A_c)=1\quad(c\text{ odd})', r'G(A_c)=2\quad(c\text{ even})',
        r'C_c=(1,1,0,0,c)&1&2.', 'All four hold for positive c.',
        r'G(Z_c)=1\quad(c\ge2\text{ even})', r'Z_c=(1,1,0,1,c).',
        'First define P_c=(1,0,1,c) and H_c=(1,0,0,1,c).',
        r'G(H_c)=1\ (c\text{ odd})',
        'The actual zero-parameter positions above supply the c=1 starts.',
        '| (1,1,2,1) | decrement 2 to S4 | merge 2+1 to Rstar_3 | drop final 1 to Rstar_2 |',
    ]
    for anchor in anchors:
        check(anchor in four, 'exact positive-value input/domain anchor', anchor)
    tree = ast.parse(docs['research/crim4_family_automaton_check.py'])
    defs = [n for n in tree.body if isinstance(n, ast.Assign)
            and any(isinstance(t, ast.Name) and t.id == 'TRANSITIONS' for t in n.targets)]
    check(len(defs) == 1, 'one fixed DFA data literal')
    transitions = ast.literal_eval(defs[0].value)
    accept = {0, 1, 2, 4, 10, 14, 16}
    V = (2, 0, 1, 1, 6)
    move_sources = []

    def word(c):
        return ''.join('E' * n + 'N' for n in c)

    def canon(w):
        return w.lstrip('N').rstrip('E')

    def decode(w):
        return tuple(map(len, w[:-1].split('N'))) if w else ()

    def state(c):
        s = 0
        for a in word(c):
            s = transitions[s][int(a == 'N')]
        return s

    def edge(c, kind, index=None):
        assert c != V, 'V must not be expanded by this review'
        move_sources.append(c)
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
            r = c[:i] + (c[i] + c[i + 1],) + c[i + 2:]
            letter = sum(c[:i + 1]) + i
        else:
            assert kind == 'F'
            r, letter = c[:-1], len(word(c)) - 1
        r = tuple(r)
        w = word(c)
        check(word(r) == canon(w[:letter] + w[letter + 1:]),
              'chosen move matches one literal boundary deletion', [c, kind, index, r])
        return r

    def conjugation(c, target):
        cw = word(c)[::-1].translate(str.maketrans('EN', 'NE'))
        byword = decode(cw)
        total, rows = 0, []
        for x in c:
            total += x
            rows.append(total)
        columns = [sum(x >= j for x in rows) for j in range(1, total + 1)][::-1]
        byrows = tuple(a - b for a, b in zip(columns, [0] + columns[:-1]))
        check(byword == byrows == target, 'conjugation checked in two independent encodings', [c, target])

    b6 = (1, 1, 0, 1, 1, 6)
    positive = [i for i, x in enumerate(b6, 1) if x > 0]
    check(positive == [1, 2, 4, 5, 6], 'exact five decrement indices; no D3')
    children = {f'D{i}': edge(b6, 'D', i) for i in positive}
    children.update({f'M{i}{i+1}': edge(b6, 'M', i) for i in range(1, 6)})
    children['DROP'] = edge(b6, 'F')
    expected = {
        'D1': (1, 0, 1, 1, 6), 'D2': (1, 0, 0, 1, 1, 6),
        'D4': (1, 1, 0, 0, 1, 6), 'D5': (1, 1, 0, 1, 0, 6),
        'D6': (1, 1, 0, 1, 1, 5), 'M12': V,
        'M23': (1, 1, 1, 1, 6), 'M34': (1, 1, 1, 1, 6),
        'M45': (1, 1, 0, 2, 6), 'M56': (1, 1, 0, 1, 7),
        'DROP': (1, 1, 0, 1, 1),
    }
    check(children == expected, 'all eleven composition operations match the proposed table')
    literal = [decode(canon(word(b6)[:i] + word(b6)[i + 1:])) for i in range(len(word(b6)))]
    check(len(children) == 11 and len(set(children.values())) == 10,
          'eleven operations give exactly ten distinct children')
    check(len(literal) == 16 and set(literal) == set(children.values()),
          'sixteen literal row/column deletions give the same complete child set')
    expected_states = {'D1': 2, 'D2': 12, 'D4': 12, 'D5': 12, 'D6': 12,
                       'M12': 5, 'M23': 5, 'M34': 5, 'M45': 12, 'M56': 12, 'DROP': 12}
    states = {label: state(c) for label, c in children.items()}
    check(states == expected_states, 'all fixed-position DFA states match the author table', states)
    check([name for name in children if states[name] in accept] == ['D1'], 'D1 is the sole P child')

    facts = {
        'H7': ((1, 0, 0, 1, 7), 'Four II.2 (2.2), c=7 positive odd'),
        'C7': ((1, 1, 0, 0, 7), 'Four II (0.1), c=7 positive odd'),
        'Z6': ((1, 1, 0, 1, 6), 'Four II.2 (2.1), c=6 even >=2'),
        'A5': ((1, 1, 1, 1, 5), 'Four II statement, c=5 positive odd'),
    }
    check(7 >= 1 and 7 % 2 == 1 and 5 >= 1 and 5 % 2 == 1 and 6 >= 2 and 6 % 2 == 0,
          'all invoked positive-one parameter domains satisfied')
    specs = [('D2', 'M', 5, 'H7'), ('D4', 'M', 5, 'C7'), ('D5', 'M', 4, 'Z6'),
             ('D6', 'M', 2, 'A5'), ('M45', 'D', 4, 'Z6'), ('M56', 'D', 4, 'C7')]
    replies = []
    for label, kind, index, fact in specs:
        target = edge(children[label], kind, index)
        check(target == facts[fact][0], 'fixed SG1 reply exact target: ' + label, [target, fact])
        check(state(target) not in accept, 'positive theorem input agrees with P/N: ' + fact)
        replies.append({'child': label, 'move': [kind, index], 'target': target, 'imported_value': 1, 'source': facts[fact][1]})
    check(children['M23'] == (1,) * 4 + (6,) and 6 > 0 and 6 % 2 == 0,
          'duplicated zero-merge child is exactly A6=2 on Four II domain')
    conjugation(children['DROP'], (1, 1, 2, 1))
    representatives = [name for name in children if name != 'M34']
    resolved = {r['child'] for r in replies} | {'D1', 'M23', 'DROP'}
    unknown = [name for name in representatives if name not in resolved]
    check(unknown == ['M12'] and children['M12'] == V, 'V is the sole unclassified no-one obligation', unknown)
    check(len(resolved) == 9 and len(representatives) == 10, 'complete B6 mex partition is nine resolved plus V')

    y5 = (1, 1, 0, 1, 1, 1, 5)
    check(edge(y5, 'M', 6) == b6, 'Y5 has the specified immediate B6 child')
    yzero = edge(y5, 'M', 2)
    check(yzero == (1,) * 5 + (5,) and state(yzero) in accept, 'Y5 actual SG0 witness remains present')
    ydrop = edge(y5, 'F')
    conjugation(ydrop, (1, 1, 1, 2, 1))
    interface = docs['research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md']
    check(r'E_c=(1,1,1,c,1)\qquad(c\ge1)' in interface and r'2,&c\text{ even}.' in interface,
          'Y5 drop SG2 input is exact Interface c=2, as in frozen D3 reduction')
    check(V not in move_sources, 'no move from unresolved V was generated', {'V_move_calls': move_sources.count(V)})
    check(git('status', '--porcelain') == before, 'repository unchanged')
    out = {
        'input_sha256': INPUT_SHA, 'd3_dependency_sha256': D3_SHA, 'head': HEAD,
        'source_sha256': SOURCES, 'B6': b6, 'V': V, 'children': children,
        'DFA_states': states, 'SG1_replies': replies,
        'resolved_no_one_rows': sorted(resolved), 'sole_open_row': unknown[0],
        'drop_conjugate': (1, 1, 2, 1), 'drop_bound': 3,
        'B6_conclusion': 'B6=1 iff V!=1; V=1 implies B6>=3',
        'Y5_consequence': 'V!=1 implies B6=1 and Y5>=3; V=1 leaves the other five Y5 no-one conditions',
        'V_move_calls': 0, 'V_value_assigned': False, 'SG1_witness_established': False,
        'checks': CHECKS, 'result': 'ten-child B6 conditional mex verified; V remains open and unexpanded',
    }
    (args.out / 'observations.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps({k: out[k] for k in ['result', 'B6_conclusion', 'Y5_consequence', 'V_move_calls', 'V_value_assigned', 'SG1_witness_established']}, indent=2))
    print(f'{len(CHECKS)} independent structural/domain assertions passed; no SG evaluation.')


if __name__ == '__main__':
    main()
