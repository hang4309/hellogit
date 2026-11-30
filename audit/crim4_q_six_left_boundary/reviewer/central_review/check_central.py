#!/usr/bin/env python3
"""New independent single-parent check, with explicit edges and an affine identity.

No SG recurrence, descendant enumeration, parameter sampling, old checker
execution, or author-checker import occurs. Positive values are fixed named
theorem inputs. Initial boundary-review artifacts are read only for hash binding.
"""
import ast
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path('/workspace/scratch/261f044369bd/open-math-research')
HERE = Path(__file__).resolve().parent
HEAD = '223f5a5a4ff4dbba708f4b3ad8f09a4ca261e899'
TARGET = Path('/workspace/scratch/261f044369bd/six_central_author/CRIM4_Q_SIX_LEFT_CENTRAL_OBSTRUCTION.md')
TARGET_SHA = '1c9378efbd829d89c4c76e3cb96419fc1c429839ec6924b211519a95276c867a'
SOURCES = {
    'research/CRIM4_COMPOSITION_GAME.md': '4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md': '95923c94eec4b12ee0b6699c8e36f939c32d91bf173b136dc2b846e79d1343e6',
    'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md': '2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
    'research/crim4_family_automaton_check.py': '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
}
CHECKS = []


def digest(b):
    return hashlib.sha256(b).hexdigest()


def check(ok, name, data=None):
    CHECKS.append({'name': name, 'ok': bool(ok), 'observed': data})
    if not ok:
        raise AssertionError((name, data))


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)


def word(c):
    return ''.join('E' * x + 'N' for x in c)


def normalize(w):
    return w.lstrip('N').rstrip('E')


def parse(w):
    return tuple(len(x) for x in w[:-1].split('N')) if w else ()


def move(c, kind, index=None):
    """One specified operation, zero-based increment index."""
    w = word(c)
    if kind == 'D':
        assert c[index] > 0
        result = list(c)
        result[index] -= 1
        while result and result[0] == 0:
            result.pop(0)
        letter = sum(c[:index]) + index
    elif kind == 'M':
        assert 0 <= index < len(c) - 1
        result = c[:index] + (c[index] + c[index + 1],) + c[index + 2:]
        letter = sum(c[:index + 1]) + index
    else:
        assert kind == 'F'
        result, letter = c[:-1], len(w) - 1
    result = tuple(result)
    check(word(result) == normalize(w[:letter] + w[letter + 1:]),
          'explicit increment edge agrees with deleting its boundary letter', [c, kind, index, result])
    return result


def main():
    raw = TARGET.read_bytes()
    check(digest(raw) == TARGET_SHA, 'new target hash before content decode', digest(raw))
    note = raw.decode()
    (HERE / 'frozen_central_note.md').write_bytes(raw)
    check(HEAD in note, 'target names assigned fixed commit')
    initial = {}
    for row in (HERE.parent / 'SHA256SUMS.txt').read_text().splitlines():
        expected, filename = row.split('  ', 1)
        actual = digest((HERE.parent / filename).read_bytes())
        check(actual == expected, 'initial boundary artifact stays byte-frozen: ' + filename, actual)
        initial[filename] = actual
    check(git('rev-parse', 'HEAD').decode().strip() == HEAD, 'HEAD remains fixed')
    status = git('status', '--porcelain')
    check(status == b'', 'repository starts clean')
    sources = {}
    for path, expected in SOURCES.items():
        data = git('show', HEAD + ':' + path)
        check(digest(data) == expected, 'fixed source SHA matches claimed binding: ' + path, digest(data))
        sources[path] = data.decode()
    four = sources['research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md']
    check(r'\boxed{G(S_5)=1.}\tag{1.1}' in four, 'S5=1 is an exact symbolic old theorem')
    check('For every positive c, put A_c=(1,1,1,1,c).' in four, 'Four II row domain is positive c')
    check(r'G(A_c)=2\quad(c\text{ even})' in four, 'Four II positive-even row value is 2')
    q = sources['research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md']
    check('If `d>=3` is odd and `a+b` is odd' in q, 'Q odd-spike P theorem has exact domain')
    tree = ast.parse(sources['research/crim4_family_automaton_check.py'])
    constants = [n for n in tree.body if isinstance(n, ast.Assign)
                 and any(isinstance(t, ast.Name) and t.id == 'TRANSITIONS' for t in n.targets)]
    check(len(constants) == 1, 'one fixed DFA transition literal')
    transitions = ast.literal_eval(constants[0].value)
    accept = {0, 1, 2, 4, 10, 14, 16}

    def state(c):
        s = 0
        for letter in word(c):
            s = transitions[s][int(letter == 'N')]
        return s

    parent = (1, 1, 1, 1, 1, 1, 4)
    labels = [f'D{i}' for i in range(1, 8)] + [f'M{i}{i + 1}' for i in range(1, 7)] + ['DEL']
    children = [move(parent, 'D', i) for i in range(7)]
    children += [move(parent, 'M', i) for i in range(6)] + [move(parent, 'F')]
    named = dict(zip(labels, children))
    author_states = [12, 2, 9, 2, 9, 2, 8, 2, 9, 2, 9, 2, 14, 10]
    observed_states = [state(c) for c in children]
    check(observed_states == author_states, 'all fourteen source-independent DFA evaluations match note', observed_states)
    letters = word(parent)
    literal_children = [parse(normalize(letters[:i] + letters[i + 1:])) for i in range(len(letters))]
    check(len(letters) == 17 and len(set(children)) == 14,
          'seventeen literal moves; fourteen distinct increment children', [len(letters), len(set(children))])
    check(set(literal_children) == set(children), 'complete parent child set agrees with literal one-letter deletions')
    p = [label for label in labels if state(named[label]) in accept]
    n = [label for label in labels if state(named[label]) not in accept]
    check(p == ['D2', 'D4', 'D6', 'M12', 'M34', 'M56', 'M67', 'DEL'], 'exact eight P children', p)
    check(n == ['D1', 'D3', 'D5', 'D7', 'M23', 'M45'], 'exact six N children', n)

    h = named['D1']
    hz = move(h, 'D', 5)
    ho = move(h, 'F')
    ht = move(h, 'D', 0)
    check(hz == (1,) * 5 + (3,) and 3 >= 3 and 3 % 2 == 1 and 5 % 2 == 1,
          'H zero witness satisfies Q odd-spike domain', hz)
    check(ho == (1,) * 5, 'H one witness is the exact old S5 theorem', ho)
    check(ht == (1,) * 4 + (4,) and 4 > 0 and 4 % 2 == 0,
          'H two witness satisfies exact Four II domain', ht)
    check(state(hz) in accept and state(ho) not in accept and state(ht) not in accept,
          'P/N agrees with imported 0,1,2 witness values', [state(hz), state(ho), state(ht)])
    remaining = [label for label in n if label != 'D1']
    check(remaining == ['D3', 'D5', 'D7', 'M23', 'M45'], 'exact five no-one obligations', remaining)
    check(len(p) + 1 + len(remaining) == len(children), 'mex reduction accounts for every child')

    # For arbitrary h>=0, d=1+2h. These pairs are (constant,h coefficient).
    one_affine, zero_affine, d = (1, 0), (0, 0), (1, 2)
    b = (one_affine, one_affine, zero_affine, one_affine, one_affine, d)
    target = (one_affine,) * 4 + (d,)
    affine_edges = []
    for index in (1, 2):  # The TWO moves adjacent to the one zero; no h values sampled.
        a, c = b[index:index + 2]
        merged = (a[0] + c[0], a[1] + c[1])
        result = b[:index] + (merged,) + b[index + 2:]
        check(result == target, 'arbitrary odd-d zero-removal identity', {'merge_index': index, 'result': result})
        affine_edges.append({'merge_index_zero_based': index, 'target': result})
    check(d[0] >= 1 and d[1] >= 0 and d[0] % 2 == 1 and d[1] % 2 == 0,
          'affine target parameter is positive odd for every h>=0', d)
    b5 = move(named['D3'], 'M', 5)
    check(b5 == (1, 1, 0, 1, 1, 5), 'selected proposed D3 reply is precisely B5', b5)
    check(git('status', '--porcelain') == status, 'repository unchanged')

    observations = {
        'target_sha256': TARGET_SHA, 'head': HEAD, 'initial_boundary_artifact_hashes': initial,
        'sources': SOURCES, 'parent': parent,
        'ledger': [{'label': label, 'child': named[label], 'dfa_state': state(named[label]),
                    'P': state(named[label]) in accept} for label in labels],
        'H_witnesses': [{'target': hz, 'imported_sg': 0, 'theorem': 'Q4'},
                        {'target': ho, 'imported_sg': 1, 'theorem': 'Four II.1'},
                        {'target': ht, 'imported_sg': 2, 'theorem': 'Four II'}],
        'H_lower_bound': 3, 'remaining_no_one': remaining,
        'affine_B_d': {'domain': 'd=1+2h,h>=0', 'parent': b, 'moves': affine_edges,
                       'target_theorem': 'Four II positive-odd row=1', 'conclusion': 'B_d!=1'},
        'selected_B5_reply': b5, 'central_sg_assigned': False, 'parent_X5_sg_assigned': False,
        'checks': CHECKS,
        'result': 'central reduction and failed B_d one-reply verified on fixed theorem inputs; five conditions remain open',
    }
    (HERE / 'observations.json').write_text(json.dumps(observations, indent=2) + '\n')
    print(json.dumps({key: observations[key] for key in ['result', 'H_lower_bound', 'remaining_no_one',
                                                       'central_sg_assigned', 'parent_X5_sg_assigned']}, indent=2))
    print(f'{len(CHECKS)} explicit checks passed; no positive SG computation performed.')


if __name__ == '__main__':
    main()
