#!/usr/bin/env python3
"""Independent ROUND43 structural controls; stdlib only, one fixed q=14 graph.

Written from the original R21/R25 operation definitions and frozen prose.
No author/reviewer executable or result file is imported or read.  Finite
controls test transcription and interfaces; the report contains the proof.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
EXPECTED = {
    "audit/narayanan01/round43/COMMON_FLOW.md": "a77271092bd0c978a3970f15fe70d80f6922e31ec5bb74b1d0ad1c6ea64711b2",
    "audit/narayanan01/round43/SIGNATURES.md": "cb7436d7c5501c6d9b5f5db5700b656143e25cb6b25e0fc2ee2a9f02457762b3",
    "research/NARAYANAN_01_ROUND21.md": "32d36e812c8459f394f013cad0dae6d17d09833884f46c6b4e6d1185b226d25c",
    "research/NARAYANAN_01_ROUND25.md": "fe4d83b02653843b5836b34bbf829b78f066acd35deefc0bab1f28e274cf703d",
    "research/NARAYANAN_01_ROUND36.md": "fee706fcdc15583e79548846d4e54c6d4222935cace7e763a93a5e86b698196a",
    "research/NARAYANAN_01_ROUND42.md": "b33a84ff63b0e24e5435886edbce99b60e31be06403e00bd2957a504eb819473",
}


def canon(c):
    c = tuple(c)
    j = c.index(min(c))
    return c[j:] + c[:j]


def unoriented(c):
    return min(canon(c), canon(tuple(reversed(c))))


def edge(a, b):
    return tuple(sorted((a, b)))


def matching(m):
    return tuple(sorted(edge(*p) for p in m))


Q = 14
T = frozenset(range(9))
A = frozenset(range(5))
O = frozenset(range(9, 9 + Q))
CORE = T | O
SUPPORTS = ((0, 1, 2, 3, 4, 5, 6), (0, 1, 2, 3, 4, 7, 8))
SATS = tuple(tuple(range(9 + Q + 5 * k, 9 + Q + 5 * k + 5)) for k in range(4))
ALL = frozenset(range(Q + 29))
ADJ = {v: set() for v in ALL}


def add(a, b):
    ADJ[a].add(b)
    ADJ[b].add(a)


for cyc in SUPPORTS + SATS:
    for a, b in zip(cyc, cyc[1:] + cyc[:1]):
        add(a, b)
for a, b in combinations(sorted(O), 2):
    add(a, b)
for a in O:
    for b in T:
        add(a, b)
for cyc in SATS:
    add(0, cyc[0])


def adj(a, b):
    return b in ADJ[a]


def cycle_ok(c):
    return len(set(c)) == len(c) and all(adj(a, b) for a, b in zip(c, c[1:] + c[:1]))


def alternating(c, v):
    j = c.index(v)
    path = c[j + 1:] + c[:j]
    return matching(zip(path[::2], path[1::2]))


SIG = {(s, v): alternating(c, v) for s, c in enumerate(SUPPORTS) for v in c}


def full_row(c, m, e):
    c, m, e = canon(c), matching(m), tuple(sorted(canon(r) for r in e))
    listed = list(c) + [x for p in m for x in p]
    listed += [x for r in e + SATS for x in r]
    assert len(listed) == len(set(listed)) == len(ALL) and set(listed) == ALL
    assert len(c) >= 3 and len(c) % 2 and cycle_ok(c)
    assert len(m) == 4 and all(adj(*p) for p in m)
    assert all(len(r) >= 4 and len(r) % 2 == 0 and cycle_ok(r) for r in e)
    return c, m, e


def target(z, n, e):
    return z, matching(n), tuple(sorted(canon(r) for r in e))


def operation(c, m, e, z, p):
    """Actual removal/insertion, including both new directed circle objects."""
    assert z in c and p in m
    j = c.index(z)
    path = c[j + 1:] + c[:j]
    n = tuple(x for x in m if x != p)
    found = set()
    for aa, bb in (p, tuple(reversed(p))):
        r = (aa, bb) + path
        if cycle_ok(r):
            for rr in (canon(r), canon(tuple(reversed(r)))):
                found.add(target(z, n, e + (rr,)))
    return found


def outputs(row):
    c, m, e = row
    answer = set()
    for z in c:
        for p in m:
            answer.update(operation(c, m, e, z, p))
    return answer


@lru_cache(None)
def actual_degree(c, m):
    # Direct actual output identities, with rotation identified and reversal kept.
    return len(outputs((c, m, ())))


@lru_cache(None)
def profile_cached(c, m, lengths):
    phi = sum((F(l, 2 * (l - 1)) for l in lengths), F(0))
    endpoints = tuple(x for p in m for x in p)
    data = []
    K = W = F(0)
    for old in (c,) + SATS:
        l = len(old)
        r = sum(not adj(x, y) for x in old for y in endpoints)
        d = actual_degree(unoriented(old), m)
        aa = phi + F(l + 1, 2 * l)
        ki = max(F(0), F(4) - F(r, l)) / aa
        wi = F(d, 4 * l) / aa
        K += ki
        W += wi
        data.append((r, d, ki, wi))
    assert W >= K
    assert all(item[1] == 0 and item[2] == 0 for item in data[1:])
    beta = F(1, 4 * len(c)) / (phi + F(len(c) + 1, 2 * len(c)))
    return {"K": K, "W": W, "beta": beta, "channels": tuple(data)}


def profile(row):
    c, m, e = row
    return profile_cached(unoriented(c), m, tuple(sorted(map(len, e))))


def signatures(row):
    c, m, _ = row
    mm = set(m)
    return tuple((s, v) for (s, v), d in SIG.items() if v in c and set(d) <= mm)


def pool_id(t):
    z, n, e = t
    found = [(s, e) for (s, v), d in SIG.items() if v == z and n == d]
    assert len(found) <= 1
    return found[0] if found else None


def recipe(row):
    c, m, e = row
    sig = signatures(row)
    if not sig:
        return None
    assert len(sig) <= 2
    if len(sig) == 2:
        assert sig[0][1] == sig[1][1] in (0, 2, 4)
        v = sig[0][1]
        pairs = tuple(p for p in m if set(p) <= A)
        assert len(pairs) == 2
        z, kind = v, "A-double"
    else:
        s, v = sig[0]
        d = SIG[s, v]
        j = c.index(v)
        theta_neighbors = [x for x in (c[j - 1], c[(j + 1) % len(c)]) if x in T]
        assert len(theta_neighbors) <= 1
        if not theta_neighbors:
            pairs = tuple(p for p in d if all(not adj(v, x) for x in p))
            assert len(pairs) == 1
            z, kind = v, "A-single"
        else:
            x = theta_neighbors[0]
            jx = c.index(x)
            other = [y for y in (c[jx - 1], c[(jx + 1) % len(c)]) if y != v]
            assert len(other) == 1
            y = other[0]
            if y in O:
                pairs = tuple(p for p in d if any(adj(v, a) for a in p))
                assert len(pairs) == 2 and all(sum(adj(v, a) for a in p) == 1 for p in pairs)
                z, kind = x, "B"
            else:
                assert y in T and not adj(v, y)
                pairs = tuple(p for p in m if p not in d)
                assert len(pairs) == 1 and set(pairs[0]) <= O
                z, kind = y, "C"
    chosen = set()
    for p in pairs:
        chosen.update(operation(c, m, e, z, p))
    assert len(chosen) == (8 if len(sig) == 2 else 4)
    return kind, tuple(sorted(chosen))


def channel_word(t, r):
    z = t[0]
    word = tuple(int(adj(z, x)) for x in r)
    valid = tuple(bool(word[j - 1] and word[(j + 2) % len(r)]) for j in range(len(r)))
    return word, valid


@lru_cache(None)
def inventory(t):
    z, n, et = t
    phi = sum((F(len(r), 2 * (len(r) - 1)) for r in et), F(0))
    H = S0 = SK = SW = F(0)
    entries = []
    seen_rows = set()
    channels = []
    for r in et:
        l = len(r)
        w = F(1, 4 * (l - 1)) / phi
        word, usable = channel_word(t, r)
        qcount = 0
        local_h = F(0)
        for j in range(l):
            if not usable[j]:
                S0 += 2 * w
                continue
            p = edge(r[j], r[(j + 1) % l])
            rest = tuple(r[(j + 2 + k) % l] for k in range(l - 2))
            old_e = tuple(rr for rr in et if rr != r)
            old_m = matching(n + (p,))
            dirs = {canon((z,) + rest), canon(tuple(reversed((z,) + rest)))}
            assert len(dirs) == 2
            for c in sorted(dirs):
                row = full_row(c, old_m, old_e)
                assert row not in seen_rows
                seen_rows.add(row)
                pp = profile(row)
                assert pp["beta"] == w
                qual = pp["K"] >= 1
                if qual:
                    assert pp["W"] >= 1
                    f = w / pp["W"]
                    H += f
                    local_h += f
                    SW += w - f
                    qcount += 1
                else:
                    SK += w
                entries.append((r, p, row, qual))
        channels.append({"R": r, "word": word, "usable_blocks": sum(usable),
                         "qualified_directions": qcount, "H": str(local_h), "w": str(w)})
    assert H + S0 + SK + SW == 1
    assert H <= 1
    return {"H": H, "S0": S0, "SK": SK, "SW": SW,
            "entries": tuple(entries), "channels": channels}


HNEW = F(2, 7)


@lru_cache(None)
def actual_loss(row):
    pp = profile(row)
    assert pp["K"] >= 1
    pool_outputs = tuple(sorted(t for t in outputs(row) if pool_id(t) is not None))
    assert len(pool_outputs) == 4 * len(signatures(row))
    loss = F(0)
    lambdas = []
    for t in pool_outputs:
        H = inventory(t)["H"]
        lam = max(F(0), H + HNEW - 1) / H if H else F(0)
        assert 0 <= lam <= HNEW
        lambdas.append(lam)
        loss += lam * pp["beta"] / pp["W"]
    rep = recipe(row)
    assert rep is not None
    per_edge = loss / len(rep[1])
    assert per_edge <= HNEW * pp["beta"] / pp["W"] <= HNEW * pp["beta"]
    assert loss <= len(pool_outputs) * HNEW * pp["beta"] / pp["W"]
    # The same row has ONE mass balance, including both signatures if present.
    assert F(1) - loss + len(rep[1]) * per_edge == 1
    return loss, per_edge, tuple(lambdas), len(pool_outputs)


def partitions_for(total):
    if total == 0:
        return ((),)
    answer = [(total,)]
    if total >= 8:
        answer.append((4, total - 4))
    if total == 12:
        answer.append((4, 4, 4))
    return tuple(dict.fromkeys(answer))


def seed_rows():
    # Exhaust finite theta/ordinary interfaces, not graph orders or all tours.
    # Ordinary names retain one fixed order; positions of the at most two
    # alternative theta vertices are exhausted for the named old lengths.
    rows = set()
    for (s, v), d in SIG.items():
        alt = tuple(sorted(T - set(SUPPORTS[s])))
        for a_count in range(3):
            for pa in combinations(alt, a_count):
                po = tuple(sorted(O))[:2 - a_count]
                p = edge(*(pa + po))
                m = matching(d + (p,))
                available_alt = tuple(x for x in alt if x not in pa)
                available_o = tuple(x for x in sorted(O) if x not in po)
                for theta_count in range(len(available_alt) + 1):
                    for qa in combinations(available_alt, theta_count):
                        for length in (3, 5, 7, 11):
                            n_o = length - 1 - theta_count
                            if not 0 <= n_o <= len(available_o):
                                continue
                            qo = available_o[:n_o]
                            for positions in permutations(range(1, length), theta_count):
                                c = [None] * length
                                c[0] = v
                                for pos, x in zip(positions, qa):
                                    c[pos] = x
                                oi = iter(qo)
                                c = tuple(next(oi) if x is None else x for x in c)
                                if not cycle_ok(c):
                                    continue
                                remainder = sorted(CORE - set(c) - {x for pair in m for x in pair})
                                for shape in partitions_for(len(remainder)):
                                    cursor, e = 0, []
                                    for size in shape:
                                        e.append(tuple(remainder[cursor:cursor + size]))
                                        cursor += size
                                    for cc in (c, tuple(reversed(c))):
                                        rows.add(full_row(cc, m, tuple(e)))
    return sorted(rows)


def describe_target(t):
    z, n, e = t
    return {"root": z, "matching": n, "even_cycles": e}


def main():
    gates = {}
    for rel, expected in EXPECTED.items():
        observed = sha256((ROOT / rel).read_bytes()).hexdigest()
        gates[rel] = {"expected": expected, "observed": observed, "match": observed == expected}
    assert all(g["match"] for g in gates.values()), gates

    # Independent fixed matching intersection table with root exclusion.
    syntactic, actual = [], []
    for v in SUPPORTS[0]:
        for w in SUPPORTS[1]:
            union = set(SIG[0, v]) | set(SIG[1, w])
            endpoints = [x for p in union for x in p]
            if len(union) <= 4 and len(endpoints) == len(set(endpoints)):
                syntactic.append((v, w))
                if v not in endpoints and w not in endpoints:
                    actual.append((v, w))
    assert len(syntactic) == 7 and actual == [(0, 0), (2, 2), (4, 4)]
    for (s, v), d in SIG.items():
        assert sum(all(not adj(v, x) for x in p) for p in d) == 1
        assert sum(sum(adj(v, x) for x in p) == 1 for p in d) == 2

    # Exhaust all subsets of the fixed nine-vertex theta for induced cycles.
    induced = []
    for size in range(4, 10):
        for subset in combinations(sorted(T), size):
            ss = set(subset)
            if not all(len(ADJ[v] & ss) == 2 for v in subset):
                continue
            reached, frontier = set(), [subset[0]]
            while frontier:
                v = frontier.pop()
                if v not in reached:
                    reached.add(v)
                    frontier.extend((ADJ[v] & ss) - reached)
            if reached == ss:
                induced.append(subset)
    assert induced == [(0, 4, 5, 6, 7, 8), tuple(range(7)), (0, 1, 2, 3, 4, 7, 8)]
    assert all(min(SUPPORTS[s]) < min(c) for s in (0, 1) for c in SATS)

    rows = seed_rows()
    counts, qualified = Counter(), Counter()
    controls = {}
    min_absent = {}
    double_checks = 0
    for row in rows:
        c, m, e = row
        sig = signatures(row)
        assert 1 <= len(sig) <= 2
        all_outputs = outputs(row)
        pools = {t for t in all_outputs if pool_id(t) is not None}
        assert len(pools) == 4 * len(sig)
        pp = profile(row)
        assert len(all_outputs) == pp["channels"][0][1]
        kind, exits = recipe(row)
        counts[kind] += 1
        qualified[kind] += int(pp["K"] >= 1)
        assert set(exits) <= all_outputs and not set(exits) & pools
        assert all(pool_id(t) is None for t in exits)
        if len(sig) == 2:
            v = sig[0][1]
            deg_t = len(ADJ[v] & T)
            assert pp["channels"][0][0] == 8 - deg_t
            assert pp["channels"][0][1] == 16 * (len(c) - 2) + 4 * deg_t
            assert pp["K"] == pp["W"]
            double_checks += 1
        for t in exits:
            created = [r for r in t[2] if r not in e]
            assert len(created) == 1
            word, usable = channel_word(t, created[0])
            absent = len(usable) - sum(usable)
            assert 0 in word and absent >= 2
            min_absent[kind] = min(min_absent.get(kind, absent), absent)
            first_d = set(SIG[sig[0]])
            conflict = next(p for p in m if p not in first_d)
            key = (kind, t[0], len(c), tuple(sorted(map(len, e))),
                   sum(x in T for x in conflict), sum(x in T for x in c))
            controls.setdefault(key, t)

    # Named chain control with a retained C8, including the tempting other-pool
    # inverse.  Its borrowed pair is type 1, so it is legal but NOT selected A.
    named_chain = full_row((0, 8, 7, 11, 12, 13, 14),
                           ((1, 2), (3, 4), (5, 6), (9, 10)),
                           ((15, 16, 17, 18, 19, 20, 21, 22),))
    chain_target = target(7, ((1, 2), (3, 4), (5, 6)),
                          ((0, 8, 9, 10, 11, 12, 13, 14),
                           (15, 16, 17, 18, 19, 20, 21, 22)))
    assert chain_target in recipe(named_chain)[1]
    controls[("named-chain",)] = chain_target
    cross_source = full_row((7, 9, 10, 11, 12, 13, 14),
                            ((0, 8), (1, 2), (3, 4), (5, 6)),
                            ((15, 16, 17, 18, 19, 20, 21, 22),))
    assert signatures(cross_source) == ((1, 7),)
    assert chain_target in outputs(cross_source)
    assert chain_target not in recipe(cross_source)[1]
    assert profile(named_chain)["K"] >= 1 and profile(cross_source)["K"] >= 1

    target_reports = []
    max_marked = {"common": 0, "branch": 0}
    positive_increments = 0
    qualified_marked_edges = 0
    structural_marked_edges = 0
    for t in sorted(set(controls.values())):
        inv = inventory(t)
        marked = defaultdict(list)
        total_delta = F(0)
        selected_classes = Counter()
        selected_qualified_classes = Counter()
        details = []
        for r, p, row, qual in inv["entries"]:
            rr = recipe(row)
            if rr is None or t not in rr[1]:
                continue
            structural_marked_edges += 1
            marked[r].append(row)
            selected_classes[rr[0]] += 1
            detail = {"R": r, "borrowed_block": p, "old_cycle": row[0],
                      "matching": row[1], "kind": rr[0], "qualified": qual}
            if qual:
                qualified_marked_edges += 1
                loss, increase, lambdas, pool_count = actual_loss(row)
                total_delta += increase
                selected_qualified_classes[rr[0]] += 1
                detail.update({"K": str(profile(row)["K"]), "W": str(profile(row)["W"]),
                               "combined_loss": str(loss), "increment": str(increase),
                               "pool_count": pool_count, "lambdas": [str(x) for x in lambdas]})
            details.append(detail)
        root_class = "common" if t[0] in A else "branch"
        limit = 4 if root_class == "common" else 6
        active_weight = F(0)
        phi = sum((F(len(r), 2 * (len(r) - 1)) for r in t[2]), F(0))
        for r, sources in marked.items():
            assert len(sources) == len(set(sources)) <= limit
            max_marked[root_class] = max(max_marked[root_class], len(sources))
            word, usable = channel_word(t, r)
            assert 0 in word and len(r) - sum(usable) >= 2
            active_weight += F(1, 4 * (len(r) - 1)) / phi
        assert inv["S0"] >= 4 * active_weight
        assert 1 - inv["H"] >= 4 * active_weight
        assert total_delta <= limit * HNEW * active_weight
        assert inv["H"] + total_delta <= 1
        positive_increments += int(total_delta > 0)
        target_reports.append({"target": describe_target(t), "channels": inv["channels"],
                               "H": str(inv["H"]), "S0": str(inv["S0"]),
                               "SK": str(inv["SK"]), "SW": str(inv["SW"]),
                               "Delta": str(total_delta), "marked_classes": dict(selected_classes),
                               "qualified_marked_classes": dict(selected_qualified_classes),
                               "all_marked_actual_directions": details})

    assert positive_increments > 0
    chain_report = next(x for x in target_reports if x["target"] == describe_target(chain_target))
    # Only the unique chain-restoring OO block is selected in this control;
    # other qualified formal sources remain included in H and its ledger.
    chain_entries = inventory(chain_target)["entries"]
    formal_pool_directions = sum(bool(signatures(row)) for _, _, row, qual in chain_entries if qual)
    assert formal_pool_directions > sum(chain_report["qualified_marked_classes"].values())

    result = {
        "status": "PASS with prose-only precision finding recorded separately",
        "scope": "One q=14,n=43 actual graph; finite interface controls, not an all-q proof or order sweep",
        "inputs": gates,
        "graph": {"q": Q, "n": len(ALL), "ordinary_vertices": sorted(O),
                  "theta_edges": sorted(edge(a, b) for a in T for b in ADJ[a] & T if a < b),
                  "satellites": SATS},
        "signatures": {"syntactically_compatible_pairs": syntactic,
                       "actual_root_excluded_pairs": actual, "fixed_theta_induced_cycles": induced},
        "seed_rows": len(rows), "seed_counts": dict(counts),
        "original_qualified_seed_counts": dict(qualified),
        "double_complete_W_equals_K_checks": double_checks,
        "minimum_missing_blocks_on_designated_channels": min_absent,
        "complete_inverse_control_columns": len(target_reports),
        "maximum_marked_directions_per_actual_R_observed": max_marked,
        "structural_marked_actual_edges_checked": structural_marked_edges,
        "qualified_marked_actual_edges_checked": qualified_marked_edges,
        "columns_with_actual_positive_restoration": positive_increments,
        "cached_full_row_profiles": profile_cached.cache_info().currsize,
        "cached_complete_target_ledgers": inventory.cache_info().currsize,
        "named_chain": {"old_K": str(profile(named_chain)["K"]), "old_W": str(profile(named_chain)["W"]),
                        "cross_source_K": str(profile(cross_source)["K"]),
                        "cross_source_W": str(profile(cross_source)["W"]),
                        "formal_qualified_pool_ancestor_directions": formal_pool_directions,
                        "selected_qualified_classes": chain_report["qualified_marked_classes"],
                        "cross_source_actual_legal_edge": True, "cross_source_selected_edge": False,
                        "explanation": "Root 7 sees 8; pair (0,8) is type 1. A-single selects (1,2)."},
        "control_columns": target_reports,
    }
    path = OUT / "FRESH_STRUCTURE_results.json"
    path.write_text(json.dumps(result, indent=2) + "\n")
    summary = {k: v for k, v in result.items() if k not in ("inputs", "control_columns", "graph")}
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
