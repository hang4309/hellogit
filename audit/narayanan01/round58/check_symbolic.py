#!/usr/bin/env python3
"""Exact R58 symbolic and fixed-core audit. No graph-order sweep."""
import json
import sympy as sp

e = sp.symbols("e", integer=True, positive=True)
m, g, r_roots = sp.symbols("m g r_roots", integer=True, positive=True)

# R52 complete normalization and long-channel original gate at e=22.
A = sp.Rational(2, 3) + sp.Rational(22, 2 * (22 - 1))
kappa22 = (sp.Rational(3) - sp.Rational(36, 22 - 1)) / A
long_base22 = sp.Rational(22, 6 * (22 - 13))
short_base = sp.Rational(2, 9)
column22 = short_base + sp.Rational(3, 2) * long_base22

assert A == sp.Rational(25, 21)
assert kappa22 == sp.Rational(27, 25) and kappa22 > 1
assert long_base22 == sp.Rational(11, 27)
assert column22 == sp.Rational(5, 6)
assert 1 - column22 == sp.Rational(1, 6)

# Fixed twelve-core F adjacency of the exact R50+x graph.
F_edges = {
    (0, 1), (1, 2), (2, 3), (3, 4),
    (4, 5), (5, 6), (0, 6),
    (4, 7), (7, 8), (0, 8),
    (4, 9), (9, 10), (0, 10),
    (5, 8), (7, 9), (6, 10), (5, 7), (6, 8),
    (0, 11), (5, 11), (10, 11),
}
F_edges = {tuple(sorted(x)) for x in F_edges}
core_vertices = set(range(12))
O = {f"o{i}" for i in range(13)} | {"a"}

def F(u, v):
    if u in O and v in O:
        return True
    if u in O and v in core_vertices:
        return True
    if v in O and u in core_vertices:
        return True
    if u in core_vertices and v in core_vertices:
        return tuple(sorted((u, v))) in F_edges
    return False

Q_core = (10, 1, 2, 3, 4, 5, 11)
M_core = (0, 8, 7, 9, 6)
r_missing = sum(
    tuple(sorted((u, v))) not in F_edges
    for u in Q_core for v in M_core
)
assert r_missing == 25

length_Q = 21
matching_size = 3
J = 0  # Every Q vertex has at least one ordinary cyclic neighbor.
D_I = 4 * (matching_size * length_Q - r_missing) + 2 * J
K = (sp.Rational(matching_size) - sp.Rational(r_missing, length_Q)) / A
W = sp.Rational(D_I, 4 * length_Q) / A
beta_Q = 1 / (4 * (22 - 1) * A)
f = beta_Q / W
assert D_I == 152
assert K == sp.Rational(38, 25) and W == K and K > 1
assert beta_Q == sp.Rational(1, 100)
assert f == sp.Rational(1, 152)
assert 4 * f == sp.Rational(1, 38)

# The root 10 has exactly the two F-neighbors 0,9 in D={08,79}.
D = (0, 8, 7, 9)
root_neighbors_in_D = tuple(
    v for v in D if tuple(sorted((10, v))) in F_edges
)
assert root_neighbors_in_D == (0, 9)

# Exact equal-share caps for all four structural cases.
caps = {
    "c_le_6": {
        "g_lower_bound": 3,
        "outputs": "4*m*g",
        "loss_cap": "4*m*f",
        "per_exit_factor": sp.Rational(1, 3),
    },
    "c_eq_8": {
        "ordinary_roots": 13,
        "outputs": 52,
        "loss_cap": "4*f",
        "per_exit_factor": sp.Rational(1, 13),
    },
    "c_eq_7_g_positive": {
        "ordinary_exit_count": "12*g",
        "g_min": 1,
        "loss_cap": "4*f",
        "per_exit_factor_upper": sp.Rational(1, 3),
    },
    "c_eq_7_g_zero_ordinary_pair": {
        "ordinary_roots": 14,
        "outputs": 56,
        "loss_cap": "4*f",
        "per_exit_factor": sp.Rational(1, 14),
    },
    "c_eq_7_g_zero_mixed_pair": {
        "exits_per_actual_pool_root": 8,
        "loss_cap": "4*f*sum_v h_D(v)",
        "sum_v_h_bound": 1,
        "per_exit_factor_upper": sp.Rational(1, 2),
    },
}
assert sp.Rational(4, 52) == sp.Rational(1, 13)
assert sp.Rational(4, 56) == sp.Rational(1, 14)
assert sp.Rational(4, 8) == sp.Rational(1, 2)
assert sp.Rational(4, 12) == sp.Rational(1, 3)

# The next e=20 scalar is not an obstruction if alpha=1/2 were available;
# the graph/exit classification at e=20 remains unproved.
long_base20 = sp.Rational(20, 6 * (20 - 13))
column20_if_same_alpha = short_base + sp.Rational(3, 2) * long_base20
assert long_base20 == sp.Rational(10, 21)
assert column20_if_same_alpha == sp.Rational(59, 63)
assert column20_if_same_alpha < 1

result = {
    "assertions": "all passed",
    "e22": {
        "A": str(A),
        "long_original_K_lower_bound": str(kappa22),
        "complete_long_baseline": str(long_base22),
        "short_baseline_ceiling": str(short_base),
        "worst_complete_column": str(column22),
        "column_margin": str(1 - column22),
    },
    "actual_positive_loss_witness": {
        "graph_order": 73,
        "ordinary_clique_size": 41,
        "Q_core_vertices": list(Q_core),
        "matching_core_vertices": list(M_core),
        "missing_F_cross_pairs_r": r_missing,
        "J": J,
        "D_I": D_I,
        "original_K": str(K),
        "complete_W": str(W),
        "beta_Q": str(beta_Q),
        "normalized_old_edge": str(f),
        "four_pool_withdrawal": str(4 * f),
        "root_10_F_neighbors_in_D": list(root_neighbors_in_D),
    },
    "row_restoration_caps": {
        "c_le_6_per_exit": "f/3",
        "c_eq_8_per_exit": "f/13",
        "c_eq_7_g_positive_per_exit": "f/(3*g) <= f/3",
        "c_eq_7_g_zero_ordinary_pair_per_exit": "f/14",
        "c_eq_7_g_zero_mixed_pair_per_exit": "f/(2*r) <= f/2",
    },
    "e20_if_alpha_half": {
        "long_baseline": str(long_base20),
        "complete_column_bound": str(column20_if_same_alpha),
        "status": "scalar bound only; e20 graph classification remains open",
    },
}
print(json.dumps(result, indent=2, sort_keys=True))
