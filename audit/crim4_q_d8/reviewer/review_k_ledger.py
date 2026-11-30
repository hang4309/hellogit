#!/usr/bin/env python3
"""Independent symbolic check of the one named K ledger; no SG evaluator.

Domain: d=3+2h, h a nonnegative integer. Affine equality is solved exactly.
Variable E-runs are checked by a seed and an exact EE fixed point, not a
parameter loop. This program neither imports nor executes repository code.
"""
from fractions import Fraction
import json
from pathlib import Path

TRANSITIONS = (
    (1, 0), (2, 3), (4, 5), (6, 7), (2, 8), (8, 2), (9, 10),
    (8, 3), (5, 5), (11, 12), (1, 13), (9, 14), (15, 9),
    (15, 10), (16, 12), (12, 12), (14, 9),
)
ACCEPTING = {0, 1, 2, 4, 10, 14, 16}


def c(n):
    return (0, n)


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def sub1(x):
    return (x[0], x[1] - 1)


def tup(*xs):
    return tuple(c(x) if isinstance(x, int) else x for x in xs)


def canonical(xs):
    xs = tuple(xs)
    while xs and xs[0] == c(0):
        xs = xs[1:]
    if xs:
        assert xs[0][1] > 0
    assert all(a >= 0 and b >= 0 for a, b in xs)
    return xs


def one_step(xs):
    result = {}
    for i, (a, b) in enumerate(xs):
        if a or b:
            # Every listed decrement must be legal on the whole h>=0 domain.
            assert b > 0, ('domain requires a split', xs, i)
            result[f'D{i+1}'] = canonical(xs[:i] + (sub1(xs[i]),) + xs[i+1:])
    for i in range(len(xs) - 1):
        result[f'M{i+1}{i+2}'] = canonical(xs[:i] + (add(xs[i], xs[i+1]),) + xs[i+2:])
    if xs:
        result['drop'] = canonical(xs[:-1])
    return result


def affine_collision(xs, ys):
    if len(xs) != len(ys):
        return None
    candidate = None
    for x, y in zip(xs, ys):
        coefficient, constant = x[0] - y[0], x[1] - y[1]
        if coefficient == 0:
            if constant:
                return None
        else:
            root = Fraction(-constant, coefficient)
            if candidate is not None and candidate != root:
                return None
            candidate = root
    if candidate is None:
        return 'identical'
    if candidate.denominator == 1 and candidate >= 0:
        return int(candidate)
    return None


def run_e(state, count):
    for _ in range(count):
        state = TRANSITIONS[state][0]
    return state


def state_of(xs):
    state = 0
    witnesses = []
    for index, (a, b) in enumerate(xs, 1):
        assert a >= 0 and b >= 0
        before = state
        state = run_e(state, b)
        if a:
            assert run_e(state, a) == state, ('nonstationary variable run', xs, index)
            witnesses.append({'index': index, 'prefix_state': before,
                              'base_exponent': b, 'step_exponent': a,
                              'seed_state': state, 'fixed_state': run_e(state, a)})
        state = TRANSITIONS[state][1]
    return state, witnesses


def display(xs):
    terms = []
    for a, b in xs:
        terms.append(str(b) if a == 0 else f'{a}h{b:+}')
    return '(' + ','.join(terms) + ')'


def main():
    d = (2, 3)
    K = tup(1, 1, 1, 1, 1, 1, d, 0, 1)
    expected = {
        'D1': (tup(1,1,1,1,1,d,0,1), 12),
        'D2': (tup(1,0,1,1,1,1,d,0,1), 8),
        'D3': (tup(1,1,0,1,1,1,d,0,1), 14),
        'D4': (tup(1,1,1,0,1,1,d,0,1), 8),
        'D5': (tup(1,1,1,1,0,1,d,0,1), 14),
        'D6': (tup(1,1,1,1,1,0,d,0,1), 8),
        'D7': (tup(1,1,1,1,1,1,sub1(d),0,1), 8),
        'D9': (tup(1,1,1,1,1,1,d,0,0), 2),
        'M12': (tup(2,1,1,1,1,d,0,1), 8),
        'M23': (tup(1,2,1,1,1,d,0,1), 14),
        'M34': (tup(1,1,2,1,1,d,0,1), 8),
        'M45': (tup(1,1,1,2,1,d,0,1), 14),
        'M56': (tup(1,1,1,1,2,d,0,1), 8),
        'M67': (tup(1,1,1,1,1,add(d,c(1)),0,1), 14),
        'M78': (tup(1,1,1,1,1,1,d,1), 2),
        'M89': (tup(1,1,1,1,1,1,d,1), 2),
        'drop': (tup(1,1,1,1,1,1,d,0), 5),
    }
    observed = one_step(K)
    assert set(observed) == set(expected)
    rows = []
    for operation, child in observed.items():
        expected_child, expected_state = expected[operation]
        assert child == expected_child, (operation, child, expected_child)
        state, witnesses = state_of(child)
        assert state == expected_state, (operation, state, expected_state)
        rows.append({'operation': operation, 'child': display(child),
                     'dfa_state': state, 'P': state in ACCEPTING,
                     'whole_domain_fixed_point': witnesses})

    operations = list(observed)
    collisions = []
    pairs_checked = 0
    for i, left in enumerate(operations):
        for right in operations[i+1:]:
            pairs_checked += 1
            collision = affine_collision(observed[left], observed[right])
            if collision is not None:
                collisions.append([left, right, collision])
    assert collisions == [['M78', 'M89', 'identical']], collisions
    distinct = set(observed.values())
    assert len(observed) == 17 and len(distinct) == 16
    p_children = {child for child in distinct if state_of(child)[0] in ACCEPTING}
    assert len(p_children) == 7 and len(distinct - p_children) == 9
    result = {
        'scope': 'K_d only: d=3+2h for all integers h>=0',
        'raw_operations': len(observed), 'distinct_children': len(distinct),
        'P_children': len(p_children), 'N_children': len(distinct-p_children),
        'affine_pairs_solved': pairs_checked, 'collisions': collisions,
        'rows': rows,
        'limitations': 'No SG value computed; no parameter samples; no descendant tree; accepted DFA data only.',
    }
    output = Path(__file__).with_name('k_ledger_observations.json')
    output.write_text(json.dumps(result, indent=2) + '\n')
    print('PASS: all 17 K operations match the named ledger; exact affine identities give 16 children.')
    print('PASS: DFA seeds and exact EE fixed points prove 7 P / 9 N for every odd d>=3.')
    print('Scope: literal one-step, affine collision and P/N check only; no SG evaluation or parameter sweep.')


if __name__ == '__main__':
    main()
