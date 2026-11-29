"""Exact finite base-case and response-map checker for CRIM X_d(a,b).

This is deliberately a fixed-base audit, not an infinite proof.  The symbolic
response lemma is proved in CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md.
"""
from functools import lru_cache


def canon(state):
    state = list(state)
    while state and state[0] == 0:
        state.pop(0)
    return tuple(state)


def decrement(state, i):
    out = list(state)
    assert out[i] > 0
    out[i] -= 1
    return canon(out)


def merge(state, i):
    assert 0 <= i < len(state) - 1
    return canon(state[:i] + (state[i] + state[i + 1],) + state[i + 2 :])


def delete_last(state):
    assert state
    return canon(state[:-1])


def options(state):
    out = set()
    for i, value in enumerate(state):
        if value > 0:
            out.add(decrement(state, i))
    for i in range(len(state) - 1):
        out.add(merge(state, i))
    if state:
        out.add(delete_last(state))
    out.discard(state)
    return out


@lru_cache(maxsize=None)
def grundy(state):
    reachable = {grundy(child) for child in options(state)}
    value = 0
    while value in reachable:
        value += 1
    return value


def X(d, a, b):
    return (1,) * a + (d,) + (1,) * b


def check_perpendicular_response(d, a, b):
    """Check the explicit index map, including a=0 and b=0 boundaries."""
    parent = X(d, a, b)
    central = a
    left_target = X(d, a - 1, b) if a else None
    right_target = X(d, a, b - 1) if b else None
    targets = {x for x in (left_target, right_target) if x is not None}

    # Column deletions are increment decrements.
    for i, value in enumerate(parent):
        if value == 0:
            continue
        child = decrement(parent, i)
        if i == central:  # central spike decrement is the separate X_(d-1) move
            continue
        if i == 0:        # leading-zero trim already gives X_d(a-1,b)
            assert child == left_target
        elif i < central: # zero at c_i; delete row i, i.e. merge at i
            assert merge(child, i) in targets
        else:             # right zero; merge at i, or drop it if it is last
            response = delete_last(child) if i == len(parent) - 1 else merge(child, i)
            assert response in targets

    # Internal row deletions are adjacent merges.  Their perpendicular
    # response deletes a column in the merged increment, decrementing it by 1.
    for i in range(len(parent) - 1):
        child = merge(parent, i)
        response = decrement(child, i)
        assert response in targets

    # Top-row deletion is X_d(a,b-1) if b>0, and S_a if b=0.
    top = delete_last(parent)
    if b:
        assert top == right_target
    else:
        assert top == (1,) * a


def audit_q_total_five():
    expected = {
        (0, 5): {0, 1, 2},
        (1, 4): {0, 1, 2},
        (2, 3): {0, 1, 2, 4},
        (3, 2): {0, 1, 2, 4},
        (4, 1): {0, 1, 2, 4, 5},
        (5, 0): {0, 1, 2, 4},
    }
    for (a, b), expected_options in expected.items():
        parent = X(4, a, b)
        actual_options = {grundy(child) for child in options(parent)}
        assert grundy(parent) == 3, (a, b, grundy(parent))
        assert actual_options == expected_options, (a, b, actual_options)
        assert {0, 1, 2}.issubset(actual_options)
        assert 3 not in actual_options
        print(f"Q({a},{b}): G=3; option SG set={sorted(actual_options)}")


def audit_response_boundaries():
    # Bounded transcription guard only; the proof itself is symbolic.
    for d in range(2, 8):
        for a in range(9):
            for b in range(9):
                check_perpendicular_response(d, a, b)
    print("perpendicular-response index map: boundary sweep passed")


if __name__ == "__main__":
    audit_q_total_five()
    audit_response_boundaries()
    print(f"memoized Grundy states: {grundy.cache_info().currsize}")
