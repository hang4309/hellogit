#!/usr/bin/env python3
"""Fixed one-step transcription check for the separate D8 d=3 endpoint.

This is not an SG evaluator. It reads no old program, contains no recursion,
and has no parameter loop. Positive values are proved in the manuscript.
Only nine named supports are enumerated at one step; replies are checked
by applying their individual stated operation, not expanding their trees.
"""
from collections import defaultdict
import hashlib
import json
from pathlib import Path

TRANSITIONS = (
    (1, 0), (2, 3), (4, 5), (6, 7), (2, 8), (8, 2), (9, 10),
    (8, 3), (5, 5), (11, 12), (1, 13), (9, 14), (15, 9),
    (15, 10), (16, 12), (12, 12), (14, 9),
)
ACCEPTING = {0, 1, 2, 4, 10, 14, 16}


def word(c):
    return ''.join('E' * n + 'N' for n in c)


def state(c):
    q = 0
    for letter in word(c):
        q = TRANSITIONS[q][letter == 'N']
    return q


def canon(c):
    c = tuple(c)
    i = 0
    while i < len(c) and c[i] == 0:
        i += 1
    return c[i:]


def apply(c, op):
    if op == 'drop':
        assert c
        return c[:-1]
    i = int(op[1]) - 1
    if op[0] == 'D':
        assert c[i] > 0
        return canon(c[:i] + (c[i] - 1,) + c[i + 1:])
    assert op[0] == 'M' and int(op[2]) == i + 2
    return c[:i] + (c[i] + c[i + 1],) + c[i + 2:]


def one_step(c):
    grouped = defaultdict(list)
    for i, n in enumerate(c, 1):
        if n:
            op = 'D' + str(i)
            grouped[apply(c, op)].append(op)
    for i in range(1, len(c)):
        op = 'M' + str(i) + str(i + 1)
        grouped[apply(c, op)].append(op)
    grouped[apply(c, 'drop')].append('drop')
    return dict(grouped)


def conjugate(c):
    w = word(c)[::-1].translate(str.maketrans('EN', 'NE'))
    assert not w or w[0] == 'E' and w[-1] == 'N'
    out, n = [], 0
    for letter in w:
        if letter == 'E':
            n += 1
        else:
            out.append(n)
            n = 0
    return tuple(out)


H = {
    'H1': (3, 3, 1, 1, 0),
    'H2': (3, 0, 3, 2, 0),
    'H3': (3, 0, 0, 1, 3, 0),
    'H4': (3, 0, 1, 1, 2, 0),
    'H5': (3, 1, 1, 3, 0),
    'H6': (3, 0, 1, 4, 0),
}
H_COUNTS = {'H1': (9, 8), 'H2': (8, 6), 'H3': (9, 6),
            'H4': (10, 8), 'H5': (9, 8), 'H6': (8, 6)}
TARGETS = {
    **H,
    'T2': (3, 0, 1, 1),
    'TR': (3, 0, 3, 1),
    'T4': (3, 0, 1, 1, 1, 1),
    'AZ': (3, 0, 3, 1, 0, 0),
    'PL': (3, 0, 0, 0, 1, 1, 1, 1),
    'PM': (3, 0, 1, 1, 0, 0, 1, 1),
    'PR': (3, 0, 1, 1, 1, 1, 0, 0),
    'Y': (3, 1, 1, 1, 1, 1, 0),
    'A': (3, 0, 3, 1, 1, 1),
    'B': (3, 0, 1, 1, 3, 1),
}

# Each record is (all parent operations giving the child, child, DFA state,
#                 actual reply operation or None, named target or None).
A_ROWS = [
    ('D1', (2, 0, 3, 1, 1, 1), 2, None, None),
    ('D3', (3, 0, 2, 1, 1, 1), 8, 'D3', 'T4'),
    ('D4', (3, 0, 3, 0, 1, 1), 2, None, None),
    ('D5', (3, 0, 3, 1, 0, 1), 8, 'D6', 'AZ'),
    ('D6', (3, 0, 3, 1, 1, 0), 2, None, None),
    ('M12/M23', (3, 3, 1, 1, 1), 8, 'D5', 'H1'),
    ('M34', (3, 0, 4, 1, 1), 2, None, None),
    ('M45', (3, 0, 3, 2, 1), 8, 'D5', 'H2'),
    ('M56', (3, 0, 3, 1, 2), 2, None, None),
    ('drop', (3, 0, 3, 1, 1), 5, 'drop', 'TR'),
]
B_ROWS = [
    ('D1', (2, 0, 1, 1, 3, 1), 2, None, None),
    ('D3', (3, 0, 0, 1, 3, 1), 8, 'D6', 'H3'),
    ('D4', (3, 0, 1, 0, 3, 1), 2, None, None),
    ('D5', (3, 0, 1, 1, 2, 1), 8, 'D6', 'H4'),
    ('D6', (3, 0, 1, 1, 3, 0), 2, None, None),
    ('M12/M23', (3, 1, 1, 3, 1), 8, 'D5', 'H5'),
    ('M34', (3, 0, 2, 3, 1), 2, None, None),
    ('M45', (3, 0, 1, 4, 1), 8, 'D5', 'H6'),
    ('M56', (3, 0, 1, 1, 4), 2, None, None),
    ('drop', (3, 0, 1, 1, 3), 5, 'drop', 'T2'),
]
T6_ROWS = [
    ('D1', (2, 0, 1, 1, 1, 1, 1, 1), 2, None, None),
    ('D3', (3, 0, 0, 1, 1, 1, 1, 1), 8, 'D4', 'PL'),
    ('D4', (3, 0, 1, 0, 1, 1, 1, 1), 2, None, None),
    ('D5', (3, 0, 1, 1, 0, 1, 1, 1), 8, 'D6', 'PM'),
    ('D6', (3, 0, 1, 1, 1, 0, 1, 1), 2, None, None),
    ('D7', (3, 0, 1, 1, 1, 1, 0, 1), 8, 'D8', 'PR'),
    ('D8', (3, 0, 1, 1, 1, 1, 1, 0), 2, None, None),
    ('M12/M23', (3, 1, 1, 1, 1, 1, 1), 8, 'D7', 'Y'),
    ('M34', (3, 0, 2, 1, 1, 1, 1), 2, None, None),
    ('M45', (3, 0, 1, 2, 1, 1, 1), 8, 'M34', 'A'),
    ('M56', (3, 0, 1, 1, 2, 1, 1), 2, None, None),
    ('M67', (3, 0, 1, 1, 1, 2, 1), 8, 'M56', 'B'),
    ('M78', (3, 0, 1, 1, 1, 1, 2), 2, None, None),
    ('drop', (3, 0, 1, 1, 1, 1, 1), 5, 'drop', 'T4'),
]


def main():
    report = {'kind': 'fixed one-step transcription only', 'supports': {}}
    raw_total = distinct_total = replies = 0
    for name, c in H.items():
        w = word(c)
        assert len(w) == 13 and w.startswith('EEE') and w.endswith('ENN')
        assert state(c[:-1]) == 2
        children = one_step(c)
        counts = sum(map(len, children.values())), len(children)
        assert counts == H_COUNTS[name]
        assert all(state(child) in ACCEPTING for child in children)
        raw_total += counts[0]
        distinct_total += counts[1]
        report['supports'][name] = {'raw': counts[0], 'distinct': counts[1],
                                    'all_children_P': True}
    for name, c, rows, counts in [
        ('A', TARGETS['A'], A_ROWS, (11, 10)),
        ('B', TARGETS['B'], B_ROWS, (11, 10)),
        ('T6', (3, 0, 1, 1, 1, 1, 1, 1), T6_ROWS, (15, 14)),
    ]:
        expected = {child: ops.split('/') for ops, child, _, _, _ in rows}
        assert len(expected) == len(rows)
        children = one_step(c)
        assert children == expected
        assert (sum(map(len, children.values())), len(children)) == counts
        p_count = n_count = 0
        for _, child, q, reply, target in rows:
            assert state(child) == q
            if reply is None:
                assert q in ACCEPTING
                p_count += 1
            else:
                assert q not in ACCEPTING
                assert apply(child, reply) == TARGETS[target]
                n_count += 1
                replies += 1
        assert p_count > 0
        raw_total += counts[0]
        distinct_total += counts[1]
        report['supports'][name] = {'raw': counts[0], 'distinct': counts[1],
                                    'P_children': p_count, 'actual_replies': n_count}
    assert conjugate(TARGETS['PL']) == (1, 1, 1, 1, 4, 0, 0)
    assert conjugate(TARGETS['PM']) == (1, 1, 3, 1, 2, 0, 0)
    for c in [TARGETS['AZ'], TARGETS['PR'], (3, 1, 2, 0, 0), (5, 1, 2, 0, 0)]:
        w = word(c)
        assert len(w) % 2 == 1 and w.startswith('EEE') and w.endswith('NNN')
    J = (1, 1, 1, 1, 1, 1, 2, 0, 0)
    C = (1, 1, 1, 1, 1, 1, 2, 0, 1)
    assert conjugate(J) == (3, 0, 1, 1, 1, 1, 1, 1)
    assert apply(C, 'D9') == J
    assert (raw_total, distinct_total, replies) == (90, 76, 17)
    report['totals'] = {'raw': raw_total, 'distinct_by_parent': distinct_total,
                        'actual_non_P_replies': replies}
    manuscript = Path(__file__).with_name('CRIM4_Q_SIX_LEFT_D8_D3_ENDPOINT.md')
    report['manuscript_sha256'] = hashlib.sha256(manuscript.read_bytes()).hexdigest()
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
