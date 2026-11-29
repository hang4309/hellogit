"""Exact mex certificate for the odd one-domino base cases N=a+b in {1,3,5}.

This enumerates every legal decrement, adjacent merge, and final-increment
deletion from P(a,b)=(1^a,2,1^b), recursively computes exact Grundy values,
and checks the complete option-value masks. It is a finite base-case
certificate, not an infinite-family proof.
"""
from functools import lru_cache


def canon(state):
    state = list(state)
    while state and state[0] == 0:
        state.pop(0)
    return tuple(state)


def options(state):
    out = set()
    for i, value in enumerate(state):
        if value:
            child = list(state)
            child[i] -= 1
            out.add(canon(child))
    for i in range(len(state) - 1):
        out.add(canon(state[:i] + (state[i] + state[i + 1],) + state[i + 2 :]))
    if state:
        out.add(canon(state[:-1]))
    out.discard(state)
    return out


@lru_cache(maxsize=None)
def grundy(state):
    reachable = {grundy(child) for child in options(state)}
    value = 0
    while value in reachable:
        value += 1
    return value


def P(a, b):
    return (1,) * a + (2,) + (1,) * b


# Complete option masks obtained from the exact recurrence.
EXPECTED = {
    (0, 1): {0, 1, 2},
    (1, 0): {0, 1, 2},
    (0, 3): {0, 1, 2, 4},
    (1, 2): {0, 1, 2, 4},
    (2, 1): {0, 1, 2},
    (3, 0): {0, 1, 2},
    (0, 5): {0, 2, 4, 5},
    (1, 4): {0, 2, 4, 5},
    (2, 3): {0, 2, 4, 5},
    (3, 2): {0, 1, 2, 4, 5},
    (4, 1): {0, 1, 2, 4, 5},
    (5, 0): {0, 1, 2, 4},
}

# Representative legal options for the required mex witnesses. Each state
# is written in increment notation and is checked against the exact option set.
WITNESSES = {
    (0, 1): {0: (1, 1), 1: (3,), 2: (2,)},
    (1, 0): {0: (1, 1), 1: (1,), 2: (2,)},
    (0, 3): {0: (1, 1, 1, 1), 1: (2, 2, 1), 2: (2, 1, 1)},
    (1, 2): {0: (1, 1, 1, 1), 1: (1, 2, 2), 2: (1, 2, 1)},
    (2, 1): {0: (1, 1, 1, 1), 1: (1, 0, 2, 1), 2: (1, 1, 2)},
    (3, 0): {0: (1, 0, 1, 2), 1: (1, 1, 0, 2), 2: (1, 1, 2)},
    (0, 5): {0: (1, 1, 1, 1, 1, 1)},
    (1, 4): {0: (1, 1, 1, 1, 1, 1)},
    (2, 3): {0: (1, 1, 1, 1, 1, 1)},
    (3, 2): {0: (1, 0, 1, 2, 1, 1), 1: (1, 1, 1, 3, 1), 2: (1, 1, 1, 2, 1)},
    (4, 1): {0: (1, 1, 0, 1, 2, 1), 1: (1, 1, 1, 1, 3), 2: (1, 1, 1, 1, 2)},
    (5, 0): {0: (1, 0, 1, 1, 1, 2), 1: (1, 1, 1, 1, 1), 2: (1, 1, 1, 1, 2)},
}


def expected_parent_value(a, b):
    total = a + b
    if total in (1, 3):
        return 3
    if total == 5:
        return 3 if a > b else 1
    raise ValueError("only fixed base totals 1, 3, 5 are included")


def main():
    for (a, b), expected_mask in sorted(EXPECTED.items(), key=lambda item: (sum(item[0]), item[0])):
        parent = P(a, b)
        children = options(parent)
        actual_mask = {grundy(child) for child in children}
        target = expected_parent_value(a, b)
        assert actual_mask == expected_mask, (a, b, actual_mask, expected_mask)
        assert grundy(parent) == target, (a, b, grundy(parent), target)
        for value, witness in WITNESSES[(a, b)].items():
            assert witness in children, (a, b, value, witness, "not a legal option")
            assert grundy(witness) == value, (a, b, value, witness, grundy(witness))
        if target == 1:
            assert set(WITNESSES[(a, b)]) == {0}
            assert 1 not in actual_mask and 0 in actual_mask
        else:
            assert set(WITNESSES[(a, b)]) == {0, 1, 2}
            assert {0, 1, 2}.issubset(actual_mask) and 3 not in actual_mask
        print(f"P({a},{b}): G={target}; option SG set={sorted(actual_mask)}")

    print(f"memoized exact states: {grundy.cache_info().currsize}")


if __name__ == "__main__":
    main()
