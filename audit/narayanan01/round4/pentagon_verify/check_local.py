#!/usr/bin/env python3
"""Fixed seven-vertex operation check and ten-vertex marking check only.

This does not enumerate graph orders or any unbounded graph family.
All conclusions used in note.md have separate symbolic proofs.
"""

from itertools import permutations


U = tuple(range(5))
A_VERTEX, B_VERTEX = 5, 6
DIRECTED_CYCLES = [(0,) + p for p in permutations((1, 2, 3, 4))]


def canonical_cycle(cycle):
    i = cycle.index(min(cycle))
    return cycle[i:] + cycle[:i]


def outputs(q, a_neighbors, b_neighbors):
    def adjacent(x, y):
        if x < 5 and y < 5:
            return x != y
        if {x, y} == {A_VERTEX, B_VERTEX}:
            return True
        if x >= 5:
            x, y = y, x
        return x in (a_neighbors if y == A_VERTEX else b_neighbors)

    generated = []
    for i, singleton in enumerate(q):
        path = tuple(q[(i + j) % 5] for j in range(1, 5))
        for x, y in ((A_VERTEX, B_VERTEX), (B_VERTEX, A_VERTEX)):
            if adjacent(path[-1], x) and adjacent(y, path[0]):
                generated.append((singleton, canonical_cycle(path + (x, y))))
    for inserted, singleton in ((A_VERTEX, B_VERTEX), (B_VERTEX, A_VERTEX)):
        for i in range(5):
            if adjacent(q[i], inserted) and adjacent(inserted, q[(i + 1) % 5]):
                cycle = q[:i + 1] + (inserted,) + q[i + 1:]
                generated.append((singleton, canonical_cycle(cycle)))
    assert len(generated) == len(set(generated)), (q, a_neighbors, b_neighbors)
    return set(generated)


def marked_edges(a_neighbors, b_neighbors):
    count = 0
    for marks in (a_neighbors, b_neighbors):
        count += sum(i in marks and (i + 1) % 5 in marks for i in range(5))
    count += sum(i in a_neighbors and j in b_neighbors
                 for i in range(5) for j in range(5)
                 if (j - i) % 5 in (2, 3))
    return count


def main():
    minimum = {s: 100 for s in range(11)}
    equality_linear = []
    for a_mask in range(32):
        a_neighbors = {i for i in U if a_mask & (1 << i)}
        for b_mask in range(32):
            b_neighbors = {i for i in U if b_mask & (1 << i)}
            s = len(a_neighbors) + len(b_neighbors)
            intersection = len(a_neighbors & b_neighbors)
            fixed = outputs(U, a_neighbors, b_neighbors)
            e = marked_edges(a_neighbors, b_neighbors)
            assert len(fixed) == e
            assert e >= 2 * s - 7
            minimum[s] = min(minimum[s], e)

            all_outputs = set()
            sum_sizes = 0
            for q in DIRECTED_CYCLES:
                new_outputs = outputs(q, a_neighbors, b_neighbors)
                assert not (all_outputs & new_outputs), (q, a_mask, b_mask)
                all_outputs |= new_outputs
                sum_sizes += len(new_outputs)
            formula = 6 * (s * (s - 1) - 2 * intersection)
            assert len(all_outputs) == sum_sizes == formula
            assert formula >= 48 * s - 144
            if formula == 48 * s - 144:
                equality_linear.append((s, len(a_neighbors), len(b_neighbors), intersection))

    edges = set()
    for i in U:
        for layer in (0, 1):
            x = (2 * i + 5 * layer) % 10
            y = (2 * ((i + 1) % 5) + 5 * layer) % 10
            edges.add(tuple(sorted((x, y))))
        for j in U:
            if (j - i) % 5 in (2, 3):
                edges.add(tuple(sorted((2 * i, (2 * j + 5) % 10))))
    cycle_square_edges = {tuple(sorted((i, (i + d) % 10)))
                          for i in range(10) for d in (1, 2)}
    assert edges == cycle_square_edges

    print("Scope: 1,024 markings of one fixed ten-vertex template; 24 directed cycles on one fixed five-set.")
    print("H is exactly C10 squared under a_i -> 2i, b_i -> 2i+5 modulo 10.")
    print("Minimum induced edge counts by s:", [minimum[s] for s in range(11)])
    print("Fixed-cycle operation outputs equal induced marking edges in all 1,024 cases.")
    print("No duplicates within one operation set, or across its 24 auxiliary directed five-cycles.")
    print("Union output count equals 6[s(s-1)-2|A intersection B|] in all 1,024 cases.")
    print("Both stated lower bounds hold in all 1,024 cases.")
    print("Resymmetrized linear-bound equality parameter types:", sorted(set(equality_linear)))
    print("No Lean verification was performed. The unbounded proofs are in note.md.")


if __name__ == "__main__":
    main()
