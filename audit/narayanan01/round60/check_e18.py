#!/usr/bin/env python3
"""Exact R60 fixed-core and e=18 ordinary-C4 audit.

Only the fixed twelve-vertex R50+x core is inspected.  The subset
certificate ranges over its 924 six-subsets, not graph orders.
"""
from fractions import Fraction as Q
from itertools import combinations
from collections import Counter
import json

CORE = tuple(range(12))
F_EDGES = {
    (0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(0,6),
    (4,7),(7,8),(0,8),(4,9),(9,10),(0,10),
    (5,8),(7,9),(6,10),(5,7),(6,8),
    (0,11),(5,11),(10,11),
}
F_EDGES = {tuple(sorted(e)) for e in F_EDGES}

def F(a,b):
    if a == b:
        return False
    if isinstance(a,int) and isinstance(b,int):
        return tuple(sorted((a,b))) in F_EDGES
    return True

SUPPORTS = {
    "T":  ((0,8,7,9,10), (9,10)),
    "U":  ((4,5,6,10,9), (9,10)),
    "V":  ((5,6,10,9,7), (7,9,10)),
    "W":  ((6,8,7,9,10), (6,8)),
    "X1": ((4,5,11,10,9), (4,5,9,10,11)),
    "X2": ((5,7,9,10,11), (5,7,9,10,11)),
}

def is_induced_c5(S):
    return len(S) == 5 and all(
        sum(F(v,w) for w in S if w != v) == 2 for v in S
    )

all_c5 = {
    tuple(S) for S in combinations(CORE,5) if is_induced_c5(S)
}
listed_c5 = {tuple(sorted(U)) for U,_ in SUPPORTS.values()}
assert all_c5 == listed_c5
assert len(all_c5) == 6

# A positive pool loss forces an actual selected core C5 U with
# |S intersect U|=1, where S is the six Q-core vertices.
hist = Counter()
min_inner = {}
qualifying = []
for S_tuple in combinations(CORE,6):
    S = set(S_tuple)
    supports_hit = []
    for name,(U,allowed_roots) in SUPPORTS.items():
        inter = S.intersection(U)
        if len(inter) == 1:
            root = next(iter(inter))
            supports_hit.append((name,root))
    if not supports_hit:
        continue
    T = set(CORE) - S
    d = {v: sum(F(v,w) for w in T) for v in S}
    top_two = sorted(d.values(), reverse=True)[:2]
    inner = 2*sum(d.values()) - sum(top_two)
    k = len(S.intersection({1,2,3,11}))
    hist[k] += 1
    min_inner[k] = min(min_inner.get(k, inner), inner)
    qualifying.append({
        "S": list(S_tuple),
        "d": {str(v):d[v] for v in sorted(S)},
        "inner": inner,
        "exit_lower_bound": 2*inner,
        "support_roots": [[name,root] for name,root in supports_hit],
    })

assert sum(hist.values()) == 353
assert {k:hist[k] for k in range(5)} == {0:0,1:21,2:147,3:158,4:27}
assert min_inner == {1:12,2:10,3:9,4:8}
assert min(2*x["inner"] for x in qualifying) == 16

# Exact g=0 positive-loss witness: two ordinary Q-neighbors at T10.
o = lambda i: f"o{i}"
Q_cycle = (
    1,o(0),2,o(1),o(2),3,o(3),o(4),4,
    o(5),o(6),10,o(7),o(8),11,o(9),o(10)
)
M = ((0,8),(5,6),(7,9))
assert len(Q_cycle) == 17 and len(set(Q_cycle)) == 17
assert all(F(Q_cycle[i],Q_cycle[(i+1)%17]) for i in range(17))
Q_core = {v for v in Q_cycle if isinstance(v,int)}
M_core = {v for p in M for v in p}
assert Q_core == {1,2,3,4,10,11}
assert M_core == {0,5,6,7,8,9}
assert Q_core.isdisjoint(M_core) and Q_core | M_core == set(CORE)

r = sum(not F(q,z) for q in Q_cycle for p in M for z in p)
J = legal = 0
for i in range(17):
    a,b = Q_cycle[i-1], Q_cycle[(i+1)%17]
    for u,v in M:
        for x,y in ((u,v),(v,u)):
            ea,eb = F(a,x),F(b,y)
            J += int(not ea and not eb)
            legal += int(ea and eb)
D_I = 2*legal
assert D_I == 4*17*3 - 4*r + 2*J
A18 = Q(61,51)
K = (Q(3)-Q(r,17))/A18
W = Q(D_I,4*17)/A18
beta = 1/(4*17*A18)
f = beta/W
assert (r,J,legal,D_I) == (27,5,53,106)
assert K == Q(72,61) and W == Q(159,122)
assert beta == Q(3,244) and f == Q(1,106)

# The selected support is T=(0,8,7,9,10), root 10, with D={08,79}
# and borrowed pair 56. Both Q-neighbors of 10 are ordinary.
T = (0,8,7,9,10)
root = 10
D = ((0,8),(7,9))
borrowed = (5,6)
assert is_induced_c5(T)
assert set(T)-{root} == {0,8,7,9}
assert set(D[0])|set(D[1]) == set(T)-{root}
assert borrowed in M
root_index = Q_cycle.index(root)
root_neighbors = [Q_cycle[root_index-1],Q_cycle[(root_index+1)%17]]
assert root_neighbors == [o(6),o(7)]
assert all(isinstance(z,str) for z in root_neighbors)
assert sum(F(root,z) for p in M for z in p) == 3
assert F(root,6) and not F(root,5)
pool_patterns = 2
pool_outputs = 2*pool_patterns
h_T10 = Q(1)
H_T10_lower = 2*f # the two distinct directed Q rows, reversals separately
rho_T10 = max(Q(0), H_T10_lower+h_T10-1)/H_T10_lower
loss_T10 = pool_outputs*f*rho_T10
assert pool_outputs == 4
assert H_T10_lower > 0 and rho_T10 == 1
assert loss_T10 == Q(2,53) > 0

# e=18 scalar column and short-row core receiver.
beta18 = Q(3,244)
long_slots = 36
L18 = long_slots*beta18
C18 = Q(2,9)
alpha18 = Q(2,3)
column18 = C18 + (1+alpha18)*L18
margin18 = 1-column18
w4 = 1/(12*A18)
short_K_min = Q(7,1)/(3*A18)
short_edge_max = Q(1,28)
short_missing_slots = 4*w4
short_increment_max = 2*w4
short_remaining = short_missing_slots-short_increment_max
assert L18 == Q(27,61)
assert column18 == Q(527,549) and margin18 == Q(22,549)
assert column18 < 1
assert w4 == Q(17,244)
assert short_K_min == Q(119,61) and short_K_min > 1
assert short_edge_max < w4
assert short_missing_slots == Q(17,61)
assert short_increment_max == Q(17,122)
assert short_remaining == Q(17,122)

# R36 shared-collision bound for m>=4, converted from w/W to f_s.
w18 = 1/(12*A18)
ratio_w_beta = w18/beta18
collision_count_cap = 3
h4 = Q(2,7)
loss_factor_m4 = 4*collision_count_cap*h4*ratio_w_beta
cap_c_le5_m4 = loss_factor_m4/(4*4*2)
cap_c6_m4 = loss_factor_m4/44
assert ratio_w_beta == Q(17,3)
assert loss_factor_m4 == Q(136,7)
assert cap_c_le5_m4 == Q(17,28)
assert cap_c6_m4 == Q(34,77)
assert cap_c_le5_m4 < Q(2,3) and cap_c6_m4 < Q(2,3)

# Exact rational row-cap consequences of the structural exit counts.
row_caps = {
    "c_le_5_m_eq_3": Q(8,24),
    "c_le_5_m_ge_4": cap_c_le5_m4,
    "c_eq_8_m_eq_3_positive_loss": Q(4,36),
    "c_eq_7_m_eq_3_g_positive": Q(4,12),
    "c_eq_7_m_eq_3_g_zero_mixed": Q(4,12),
    "c_eq_7_m_eq_3_g_zero_ordinary_pair": Q(4,40),
    "c_eq_6_m_eq_3_single_D_g_positive": Q(4,12),
    "c_eq_6_m_eq_3_single_D_g_zero_mixed": Q(4,20),
    "c_eq_6_m_eq_3_all_core_g_positive": Q(8,12),
    "c_eq_6_m_eq_3_all_core_g_zero": Q(8,16),
    "c_eq_6_m_eq_4": cap_c6_m4,
    "c_ge_9_m_eq_3_no_pool": Q(0),
    "c_ge_7_m_eq_4_no_pool": Q(0),
    "c_ge_6_m_ge_5_no_pool": Q(0),
}
assert row_caps["c_le_5_m_eq_3"] == Q(1,3)
assert row_caps["c_eq_7_m_eq_3_g_zero_ordinary_pair"] == Q(1,10)
assert row_caps["c_eq_8_m_eq_3_positive_loss"] == Q(1,9)
assert row_caps["c_eq_6_m_eq_3_all_core_g_zero"] == Q(1,2)
assert max(v for v in row_caps.values()) == Q(2,3)

# Gap arithmetic used by the structural cases.
gaps_c6_g0 = [1,2,2,2,2,2]
gaps_c7_g0_min = [1,1,1,2,2,2,1]
gaps_c6_singleD_g0 = [1,2,2,2,2,2]
assert sum(gaps_c6_g0) == 11 and max(gaps_c6_g0) == 2
assert sum(gaps_c7_g0_min) == 10 and max(gaps_c7_g0_min) == 2
assert sum(x==2 for x in gaps_c7_g0_min) == 3
assert sum(x==2 for x in gaps_c6_singleD_g0) == 5

def frac(x):
    return f"{x.numerator}/{x.denominator}"

result = {
    "assertions": "all passed",
    "fixed_core": {
        "core_vertices": 12,
        "induced_core_C5_count": 6,
        "six_subsets_total": 924,
        "six_subsets_with_at_least_one_U_intersection_one": 353,
        "subset_count_by_k_intersection_with_1_2_3_x": {
            str(k): hist[k] for k in range(5)
        },
        "minimum_inner_2sum_d_minus_top_two": {
            str(k): min_inner[k] for k in sorted(min_inner)
        },
        "minimum_non_pool_exit_count": 16,
    },
    "e18_g0_positive_loss_witness": {
        "n": 65,
        "Q": list(Q_cycle),
        "Q_core": sorted(Q_core),
        "Q_ordinary_count": 11,
        "cyclic_gap_lengths": [1,2,2,2,2,2],
        "M": [list(p) for p in M],
        "support": list(T),
        "root": root,
        "D": [list(p) for p in D],
        "borrowed_pair": list(borrowed),
        "root_Q_neighbors": root_neighbors,
        "root_matching_degree": 3,
        "root_F_neighbors_in_borrowed_pair": [6],
        "legal_attachment_patterns": pool_patterns,
        "directed_pool_outputs": pool_outputs,
        "actual_pool_allocation_h": frac(h_T10),
        "H_lower_from_two_Q_directions": frac(H_T10_lower),
        "rho_each_T10_pool": frac(rho_T10),
        "r": r, "J": J, "legal_patterns_before_direction": legal,
        "D_I": D_I,
        "A": frac(A18), "original_K": frac(K), "complete_W": frac(W),
        "beta_Q": frac(beta), "f": frac(f),
        "four_pool_outputs_old_mass_lower": frac(loss_T10),
        "positive_loss": True,
    },
    "e18_row_caps": {**{k:frac(v) for k,v in row_caps.items()},
        "universal_restoration_factor": "2/3"},

    "e18_column": {
        "A": frac(A18),
        "beta_long_edge": frac(beta18),
        "formal_long_inverse_slots": long_slots,
        "long_baseline_upper": frac(L18),
        "short_baseline_upper": frac(C18),
        "restoration_factor": frac(alpha18),
        "complete_column_upper": frac(column18),
        "complete_column_margin": frac(margin18),
    },
    "short_core_receiver": {
        "w4": frac(w4),
        "short_original_K_min": frac(short_K_min),
        "short_edge_upper": frac(short_edge_max),
        "one_shared_four_slot_reserve": frac(short_missing_slots),
        "maximum_two_old_direction_increment": frac(short_increment_max),
        "remaining_core_receiver_slack": frac(short_remaining),
    },
    "gap_facts": {
        "c6_g0_gap_multiset": gaps_c6_g0,
        "c7_g0_minimum_length_two_gaps": 3,
        "c7_g0_minimum_ordinary_roots_in_length_two_gaps": 6,
        "c7_g0_ordinary_ordinary_pair_roots": 10,
        "c6_single_D_g0_minimum_length_two_gaps": 5,
        "c6_single_D_g0_minimum_ordinary_roots_in_length_two_gaps": 10,
    },
}
print(json.dumps(result, indent=2, sort_keys=True))
