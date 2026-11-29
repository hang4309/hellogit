#!/usr/bin/env python3
"""Finite symbolic audit of the four-left-one base proof; no SG evaluator.

This script only checks hashes, immediate legal moves, complete displayed
option sets, conjugation, finite DFA words, and stated reference domains.
It neither recursively explores the game nor scans parameter ranges.
The unbounded induction and mex reasoning are reviewed in the accompanying
human-readable report, not replaced by finite computation.
"""

from hashlib import sha256
from pathlib import Path
import argparse
import json

REPO = Path(__file__).resolve().parents[1]

EXPECTED = {
    REPO / 'research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md': 'ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9',
    REPO / 'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md': '2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
}

# Transcription read from research/crim4_q_child_automaton_check.py, lines 7-12.
# That module is not imported or executed.
DELTA = (
    (1, 0), (2, 3), (4, 5), (6, 7), (2, 8), (8, 2),
    (9, 10), (8, 3), (5, 5), (11, 12), (1, 13),
    (9, 14), (15, 9), (15, 10), (16, 12), (12, 12), (14, 9),
)
ACCEPTING = {0, 1, 2, 4, 10, 14, 16}


def trim(p):
    p = tuple(p)
    while p and p[0] == 0:
        p = p[1:]
    return p


def options(p):
    """One generation only, using exactly the three permitted move rules."""
    p = tuple(p)
    out = set()
    for i, v in enumerate(p):
        if v > 0:
            out.add(trim(p[:i] + (v - 1,) + p[i + 1:]))
    for i in range(len(p) - 1):
        out.add(p[:i] + (p[i] + p[i + 1],) + p[i + 2:])
    if p:
        out.add(p[:-1])
    return out


def word(p):
    return ''.join('E' * v + 'N' for v in p)


def from_word(w):
    w = w.lstrip('N').rstrip('E')
    out, e = [], 0
    for ch in w:
        if ch == 'E':
            e += 1
        else:
            out.append(e)
            e = 0
    assert e == 0
    return tuple(out)


def conjugate(p):
    w = word(p)[::-1].translate(str.maketrans('EN', 'NE'))
    return from_word(w)


def dfa(w, state=0):
    for ch in w:
        state = DELTA[state][0 if ch == 'E' else 1]
    return state


OPTION_LISTS = [
    ('1.3: (3,0,1)', (3,0,1), [(2,0,1),(3,0,0),(3,1),(3,0)]),
    ('1.7: (3,3,0)', (3,3,0), [(2,3,0),(3,2,0),(6,0),(3,3)]),
    ('2.1: T2', (3,0,1,1), [(2,0,1,1),(3,0,0,1),(3,0,1,0),(3,1,1),(3,0,2),(3,0,1)]),
    ('2.2: TR', (3,0,3,1), [(2,0,3,1),(3,0,2,1),(3,0,3,0),(3,3,1),(3,0,4),(3,0,3)]),
    ('3.1: S base', (1,1,2,0,1), [(1,2,0,1),(1,0,2,0,1),(2,2,0,1),(1,3,0,1),(1,1,1,0,1),(1,1,2,0,0),(1,1,2,1),(1,1,2,0)]),
    ('3.2: D base', (2,0,2,0,1), [(1,0,2,0,1),(2,0,1,0,1),(2,0,2,0,0),(2,2,0,1),(2,0,2,1),(2,0,2,0)]),
    ('3.2: conjugate helper', (3,0,2,0), [(2,0,2,0),(3,0,1,0),(3,2,0),(3,0,2)]),
    ('3.3: W1', (3,0,1,0,1), [(2,0,1,0,1),(3,0,0,0,1),(3,0,1,0,0),(3,1,0,1),(3,0,1,1),(3,0,1,0)]),
    ('3.4: R base', (3,1,2,0,1), [(2,1,2,0,1),(3,0,2,0,1),(3,1,1,0,1),(3,1,2,0,0),(4,2,0,1),(3,3,0,1),(3,1,2,1),(3,1,2,0)]),
    ('3.5: first K helper', (1,0,0,0,2,0), [(2,0),(1,0,0,0,1,0),(1,0,0,2,0),(1,0,0,0,2)]),
    ('3.5: second K helper', (1,1,0,0,1,0), [(1,0,0,1,0),(1,0,0,0,1,0),(1,1,0,0,0,0),(2,0,0,1,0),(1,1,0,1,0),(1,1,0,0,1)]),
    ('3.6: K base', (1,1,0,0,2,0,1), [(1,0,0,2,0,1),(1,0,0,0,2,0,1),(1,1,0,0,1,0,1),(1,1,0,0,2,0,0),(2,0,0,2,0,1),(1,1,0,2,0,1),(1,1,0,0,2,1),(1,1,0,0,2,0)]),
    ('4: T', (3,0,1,1,1,1), [(2,0,1,1,1,1),(3,1,1,1,1),(3,0,0,1,1,1),(3,0,1,0,1,1),(3,0,1,1,0,1),(3,0,1,1,1,0),(3,0,2,1,1),(3,0,1,2,1),(3,0,1,1,2),(3,0,1,1,1)]),
    ('4A.1: preliminary helper', (4,0,2), [(3,0,2),(4,0,1),(4,2),(4,0)]),
    ('4A.1: H', (1,0,2,0,0,1), [(2,0,0,1),(1,0,1,0,0,1),(1,0,2,0,0,0),(1,2,0,0,1),(1,0,2,0,1),(1,0,2,0,0)]),
    ('4A.2: W0', (2,1,0,0), [(1,1,0,0),(2,0,0,0),(3,0,0),(2,1,0)]),
    ('4A.2: L', (1,1,2,1,0,0), [(1,2,1,0,0),(1,0,2,1,0,0),(2,2,1,0,0),(1,3,1,0,0),(1,1,1,1,0,0),(1,1,2,0,0,0),(1,1,3,0,0),(1,1,2,1,0)]),
    ('4A.3: Z', (1,1,2,1,0,1), [(1,2,1,0,1),(1,0,2,1,0,1),(2,2,1,0,1),(1,3,1,0,1),(1,1,1,1,0,1),(1,1,2,0,0,1),(1,1,2,1,0,0),(1,1,3,0,1),(1,1,2,1,1),(1,1,2,1,0)]),
    ('5: Cstar', (1,1,1,1,2,0,1), [(1,1,1,2,0,1),(1,0,1,1,2,0,1),(1,1,0,1,2,0,1),(1,1,1,0,2,0,1),(2,1,1,2,0,1),(1,2,1,2,0,1),(1,1,2,2,0,1),(1,1,1,3,0,1),(1,1,1,1,1,0,1),(1,1,1,1,2,0,0),(1,1,1,1,2,1),(1,1,1,1,2,0)]),
]

# These are explicit, fixed one-move replies from the proof. Labels are
# references to the proof text, not independently computed SG values.
REPLIES = [
    ('2.2 a', (2,0,3,1),(2,0,3)),
    ('2.2 b', (3,3,1),(3,3,0)),
    ('3.1 a', (1,0,2,0,1),(1,0,2,0)),
    ('3.1 b', (2,2,0,1),(4,0,1)),
    ('3.1 c', (1,3,0,1),(4,0,1)),
    ('3.1 d', (1,1,1,0,1),(1,1,1,0)),
    ('3.1 e', (1,1,2,1),(1,1,2)),
    ('3.2 a', (1,0,2,0,1),(1,0,2,0)),
    ('3.2 b', (2,0,1,0,1),(2,0,1,0)),
    ('3.2 c', (2,2,0,1),(2,2,0)),
    ('3.2 d', (2,0,2,1),(2,0,2)),
    ('3.3 a', (2,0,1,0,1),(2,0,1,0)),
    ('3.3 b', (3,0,0,0,1),(3,0,0,1)),
    ('3.3 c', (3,1,0,1),(3,0,0,1)),
    ('3.3 d', (3,0,1,1),(3,0,0,1)),
    ('3.4 a', (2,1,2,0,1),(1,1,2,0,1)),
    ('3.4 b', (3,0,2,0,1),(3,0,1,0,1)),
    ('3.4 c', (3,1,1,0,1),(3,0,1,0,1)),
    ('3.4 d', (4,2,0,1),(6,0,1)),
    ('3.4 e', (3,3,0,1),(6,0,1)),
    ('3.4 f', (3,1,2,1),(3,0,2,1)),
    ('3.5 a', (1,0,0,1,0),(1,0)),
    ('3.5 b', (1,1,0,1,0),(2,0,1,0)),
    ('3.6 a', (1,0,0,0,2,0,1),(1,0,0,0,2,0)),
    ('3.6 b', (1,1,0,0,1,0,1),(1,1,0,0,1,0)),
    ('3.6 c', (2,0,0,2,0,1),(2,0,2,0,1)),
    ('3.6 d', (1,1,0,2,0,1),(1,1,2,0,1)),
    ('3.6 e', (1,1,0,0,2,1),(1,1,0,0,2)),
    ('4 old-zero child', (3,1,1,1,1),(3,1,1,1,0)),
    ('4 a', (3,0,0,1,1,1),(3,0,0,0,1,1)),
    ('4 b', (3,0,1,0,1,1),(3,0,0,0,1,1)),
    ('4 c', (3,0,1,1,0,1),(3,0,1,1,0,0)),
    ('4 d', (3,0,2,1,1),(3,0,3,1)),
    ('4 e', (3,0,1,2,1),(3,0,3,1)),
    ('4 f', (3,0,1,1,2),(3,0,1,1)),
    ('4 g', (3,0,1,1,1),(3,0,1,1)),
    ('4A.1 a', (1,0,1,0,0,1),(1,0,1,0,0)),
    ('4A.1 b', (1,2,0,0,1),(1,2,0,0,0)),
    ('4A.1 c', (1,0,2,0,1),(1,0,2,0)),
    ('4A.2 E1', (1,2,1,0,0),(2,1,0,0)),
    ('4A.2 E2', (1,0,2,1,0,0),(2,1,0,0)),
    ('4A.2 N1', (2,2,1,0,0),(4,1,0,0)),
    ('4A.2 N2', (1,3,1,0,0),(4,1,0,0)),
    ('4A.3 a', (1,0,2,1,0,1),(1,0,2,0,0,1)),
    ('4A.3 b', (2,2,1,0,1),(4,1,0,1)),
    ('4A.3 c', (1,3,1,0,1),(4,1,0,1)),
    ('4A.3 d', (1,1,1,1,0,1),(1,1,2,0,1)),
    ('4A.3 e', (1,1,2,0,0,1),(1,1,2,0,1)),
    ('4A.3 f', (1,1,3,0,1),(1,1,2,0,1)),
    ('4A.3 g', (1,1,2,1,1),(1,1,2,0,1)),
    ('4A.4', (1,1,1,1,1,0,1),(1,1,2,1,0,1)),
    ('5 E1', (1,1,1,2,0,1),(1,1,2,0,1)),
    ('5 E2', (1,0,1,1,2,0,1),(1,1,2,0,1)),
    ('5 E3', (1,1,0,1,2,0,1),(1,1,0,0,2,0,1)),
    ('5 E4', (1,1,1,0,2,0,1),(1,1,0,0,2,0,1)),
    ('5 N1', (2,1,1,2,0,1),(3,1,2,0,1)),
    ('5 N2', (1,2,1,2,0,1),(3,1,2,0,1)),
    ('5 N3', (1,1,2,2,0,1),(1,1,4,0,1)),
    ('5 N4', (1,1,1,3,0,1),(1,1,4,0,1)),
    ('5 suffix merge', (1,1,1,1,2,1),(1,1,1,1,2)),
    ('5 B to Cstar', (1,1,1,1,3,0,1),(1,1,1,1,2,0,1)),
]

CONJUGATIONS = [
    ((3,0,1),(1,2,0,0)),
    ((3,0,1,1),(1,1,2,0,0)),
    ((3,0,3,1),(1,1,0,0,2,0,0)),
    ((2,0,2,0,0),(3,0,2,0)),
    ((3,0,1,1,1,1),(1,1,1,1,2,0,0)),
    ((3,0,0,0,1,1),(1,1,4,0,0)),
    ((2,0,0,1),(1,3,0)),
    ((1,0,1,0,0),(3,2)),
    ((1,0,2,0,0,0),(4,0,2)),
    ((1,2,0,0,0),(4,0,1)),
    ((1,0,2,0,0),(3,0,2)),
]

P_WORDS = [
    (3,0,0),(3,1),(3,3),(2,0,1,1),(3,0,1,0),(3,0,2),
    (3,0,3,0),(3,0,4),(1,2,0,1),(1,1,2,0),(2,0,2,0),
    (3,1,2,0),(2,0),(1,0,0,0,1,0),(1,0,0,0,2),
    (1,1,0,0,0,0),(2,0,0,1,0),(1,0,0,2,0,1),
    (1,1,0,0,2,0),(2,0,1,1,1,1),(3,0,1,1,1,0),
    (4,2),(4,0),(1,1,0,0),(2,0,0,0),(2,1,0),
    (1,1,1,1,0,0),(1,1,2,0,0,0),(1,1,3,0,0),
    (1,1,2,1,0),(1,2,1,0,1),(1,1,1,1,2,0),
]

SPECIFIED_STATES = [
    ((2,0,1,1),2),((1,2,0,1),14),((1,0,0,0,1,0),2),
    ((1,0,0,2,0,1),14),((2,0,1,1,1,1),2),((1,2,1,0,1),14),
]

ODD_PROTECTED = [
    (3,0,1,0,0),(3,1,2,0,0),(3,0,1,1,0,0),
    (4,0,0),(6,0,0),(4,1,0,0),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path,
                        help='Optional destination for the full finite-check JSON')
    args = parser.parse_args()
    results = {'hashes': [], 'option_sets': [], 'replies': [],
               'conjugations': [], 'dfa_words': [], 'specified_states': [],
               'protected_odd_words': [], 'all_P_option_sets': [], 'domains': []}
    for path, expected in EXPECTED.items():
        actual = sha256(path.read_bytes()).hexdigest()
        assert actual == expected, (str(path), actual, expected)
        results['hashes'].append({'path': str(path.relative_to(REPO)), 'sha256': actual})
    for label, parent, expected in OPTION_LISTS:
        actual = options(parent)
        assert actual == set(expected), (label, actual - set(expected), set(expected) - actual)
        results['option_sets'].append({'label':label, 'parent':parent, 'count':len(actual), 'children':sorted(actual)})
    for label, child, reply in REPLIES:
        assert reply in options(child), (label,child,reply)
        results['replies'].append({'label':label, 'child':child, 'reply':reply})
    for left, right in CONJUGATIONS:
        actual = conjugate(left)
        assert actual == right, (left,actual,right)
        assert conjugate(right) == left
        results['conjugations'].append({'left':left, 'right':right})
    for p in P_WORDS:
        state = dfa(word(p))
        assert state in ACCEPTING, (p,state)
        results['dfa_words'].append({'position':p,'word':word(p),'state':state})
    for p, expected in SPECIFIED_STATES:
        actual = dfa(word(p))
        assert actual == expected, (p,actual,expected)
        results['specified_states'].append({'position':p,'state':actual})
    assert dfa('ENNNN') == 7
    assert dfa('E', 7) == 8
    assert dfa('NN', 8) == 2
    for p in ODD_PROTECTED:
        w = word(p)
        assert len(w) % 2 == 1 and w.startswith('EEE') and w.endswith('NNN'), (p,w)
        results['protected_odd_words'].append({'position':p,'length':len(w),'word':w})
    for p in [(3,3,0),(3,0,2,0),(2,1,0,0)]:
        observed = [{'child': child, 'state': dfa(word(child))} for child in sorted(options(p))]
        assert all(o['state'] in ACCEPTING for o in observed), (p,observed)
        results['all_P_option_sets'].append({'parent':p,'children':observed})
    for label,d,k,q in [('Old F(3,2,0)',3,2,0),('Old F(4,1,0)',4,1,0),('Old F(6,1,0)',6,1,0),('Old F(4,1,1)',4,1,1)]:
        assert d >= 3 and k >= 1 and q >= 0 and (d+k) % 2 == 1
        results['domains'].append({'reference':label,'d':d,'k':k,'q':q})
    assert 4 >= 4 and 4 % 2 == 0 and 0 >= 0
    results['domains'].append({'reference':'S2 F(4,1,0)','d':4,'k':1,'q':0})
    assert 3 >= 3 and 3 % 2 == 1
    results['domains'].append({'reference':'Old Y_3(3)','d':3,'n':3})
    counts = {key:len(val) for key,val in results.items()}
    results['scope'] = 'Finite displayed identities only; no SG evaluation, no recursion, no parameter sweep.'
    results['counts'] = counts
    if args.output is not None:
        args.output.write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'result': 'all finite symbolic assertions matched',
                      'counts': counts, 'scope': results['scope'],
                      'output': str(args.output) if args.output else None},
                     ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
