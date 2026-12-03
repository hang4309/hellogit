#!/usr/bin/env python3
"""Fresh focused rational checks; no author imports or graph/word/network sweep.

These checks validate arithmetic in three explicitly described realizations.
The counts supplied below are independently derived in the accompanying
FRESH_STRUCTURAL_REVIEW.md. This is not actual-F graph execution.
"""

from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json


ROOT = Path(__file__).resolve().parent


def encode(value):
    if isinstance(value, Q):
        return str(value)
    if isinstance(value, dict):
        return {key: encode(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(item) for item in value]
    return value


def digest(relative):
    return hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()


frozen = {
    "CHANNEL_COMPENSATION_REVIEW.md":
        "17694ffe3740c9bd4ef07ee5f9c030389f77402f9a1d1fe1618ed1d8be1598bc",
    "CHANNEL_diagnostic.py":
        "6521d5f4514969710611e520d9e3643c6f106bf7cf86dae464afcd8bb1f5619e",
    "CHANNEL_results.json":
        "ae299dd5b4990c27c5397e4b3adcae7de5eacdecfe4ae300d098859848d2aeb0",
    "DUALITY_REVIEW.md":
        "7cfca6b30aae3ace2779c9e9c07ced17381404f3f08fe8da05419d36a75f0089",
}
observed_hashes = {name: digest(name) for name in frozen}
assert observed_hashes == frozen

# Named e=3, m=5 channel-compensation realization. The source's C-root
# output inventory is 4,8,4m,4,8, and Q has exactly two one-pattern roots.
e, m = 3, 5
phi = Q(3 * e, 5)
A = phi + Q(3, 5)
w = 1 / (20 * A)
h = Q(2, 2 * m - 1)
C_inventory = [4, 8, 4 * m, 4, 8]
DC = sum(C_inventory)
DQ = 4
rC, rQ = 4 * m - 6, 5 * m - 1
KC = max(Q(0), Q(5 * m - rC, 5) / A)
KQ = max(Q(0), Q(5 * m - rQ, 5) / A)
WC, WQ = DC * w, DQ * w
loss = h * (4 * w) / (WC + WQ)
cap = 2 * WQ
assert (KC, KQ, WC, WQ) == (Q(11, 12), Q(1, 12), Q(11, 12), Q(1, 12))
assert KC + KQ == WC + WQ == 1
assert (DC, DQ, loss, cap) == (44, 4, Q(1, 54), Q(1, 6))
assert loss / DQ == h * w <= 2 * w
channel53 = {
    "parameters": {"e": e, "m": m, "n": 12 * e + 17},
    "Phi": phi, "A": A, "w": w,
    "C_root_output_inventory": C_inventory,
    "r_C": rC, "r_Q": rQ, "D_C": DC, "D_Q": DQ,
    "K_C": KC, "K_Q": KQ, "W_C": WC, "W_Q": WQ,
    "K_total": KC + KQ, "W_total": WC + WQ,
    "complete_four_pool_withdrawal": loss,
    "other_channel_cap": cap,
    "increment_per_Q_output": loss / DQ,
    "cap_per_Q_output": 2 * w,
}

# Named L=7, m=3 cap-schedule boundary. This is a rational calculation
# from the analytic inventories, not generation of its 39-vertex F graph.
L, m = 7, 3
AC = Q(11, 10) + Q(1, 2 * L)
AQ = Q(6, 5)
WC = 1 / AC
WQ = 1 / (5 * AQ)
W = WC + WQ
h = Q(2, 2 * m - 1)
loss = h * WC / W
cap = 2 * WQ
assert (AC, W, loss, cap, loss - cap) == (
    Q(41, 35), Q(251, 246), Q(84, 251), Q(1, 3), Q(1, 753)
)
channel39 = {
    "parameters": {"L": L, "m": m, "n": L + 32},
    "A_C": AC, "A_Q": AQ,
    "K_total_and_W_total": W,
    "raw_C_collision_mass": WC,
    "full_uniform_withdrawal": loss,
    "specified_other_channel_cap": cap,
    "positive_shortfall": loss - cap,
}

# DUALITY's m=5,q=6 boundary realization: all quantities derive from
# its named K6, induced C9, and three C16 satellites, with four C5s.
m, q, T, chi = 5, 6, 8, 0
phi = Q(6, 2 * 5) + 3 * Q(16, 2 * 15)
a = (q - 1) * phi
rC = 4 * m - 6
w = 1 / (4 * a)
K = Q((q - 1) * m - rC, 1) / a
D = 4 * ((q - 1) * m - rC)
W = D * w
D15_lhs = (q - 3) * m + 4 - T - chi
D22_lhs = a + min(T, 4 * m - 4)
D22_rhs = (m - 1) * (2 * m - 3)
h = Q(2, 2 * m - 1)
assert (phi, a, rC, D, K, W) == (Q(11, 5), 11, 14, 44, 1, 1)
assert D15_lhs == a
assert D22_lhs == 19 < D22_rhs == 28
assert 4 * h < 1
assert Q(2 * T, 1) / D22_lhs >= (h / (1 - h)) * Q(T, m - 1)
duality_boundary = {
    "parameters": {"m": m, "q": q, "T": T, "chi_star": chi},
    "Phi": phi, "a": a, "w": w,
    "r_C": rC, "D_C": D, "K": K, "W": W,
    "D15_left_side": D15_lhs,
    "D22_left_side": D22_lhs, "D22_right_side": D22_rhs,
    "normalized_slot_deficit_lower_bound_D20": Q(2 * T, 1) / D22_lhs,
    "noexit_slot_upper_bound_D21": Q(T, m - 1),
    "required_deficit_charge": (h / (1 - h)) * Q(T, m - 1),
    "worst_root_withdrawal_in_units_of_w": 4 * h,
    "one_type1_pattern_capacity_in_units_of_w": 1,
}

result = encode({
    "review_type": "Fresh analytic audit plus focused exact-rational arithmetic",
    "scope": {
        "author_code_imported_or_executed": False,
        "actual_F_graph_constructed_or_traversed": False,
        "graph_order_word_or_abstract_network_sweep": False,
        "Lean_Lake_or_CI_run": False,
        "unbounded_claims_established_by_finite_execution": False,
    },
    "frozen_input_hashes_observed": observed_hashes,
    "named_channel53_arithmetic": channel53,
    "named_channel39_arithmetic": channel39,
    "named_duality_boundary_arithmetic": duality_boundary,
})
out = ROOT / "STRUCTURAL_FRESH_rational_results.json"
out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
