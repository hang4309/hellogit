#!/usr/bin/env python3
"""R49 independent exact verifier, written only from the public input and R21/25/27/36.

Every equality assertion below is a structural or bookkeeping invariant. There
are no expected numerical answers, parameter searches, or imported verifier code.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import json
import sys
import time
from datetime import datetime, timezone

BASE = Path(__file__).resolve().parent
SPEC = json.loads((BASE / "input.json").read_text())
OPEN_FILES = []


def utc():
    return datetime.now(timezone.utc).isoformat()


def progress(event, **kw):
    print(json.dumps({"utc": utc(), "event": event, **kw}, sort_keys=True), flush=True)


def serial(x):
    if isinstance(x, F):
        return str(x)
    if isinstance(x, set):
        return sorted(x)
    raise TypeError(type(x).__name__)


def js(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":"), default=serial)


def save(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True, default=serial) + "\n")


class Ledger:
    def __init__(self, path):
        self.file = path.open("w")
        self.count = 0
        OPEN_FILES.append(self)

    def write(self, value):
        self.file.write(js(value) + "\n")
        self.count += 1

    def close(self):
        self.file.close()


def pair(a, b):
    return tuple(sorted((a, b)))


def matching(pairs):
    return tuple(sorted(pair(*p) for p in pairs))


def cycle(c):
    c = tuple(c)
    if not c:
        raise ValueError("empty cycle")
    j = c.index(min(c))
    return c[j:] + c[:j]


def reverse(c):
    return cycle(tuple(reversed(c)))


def support(c):
    return tuple(sorted(c))


def family(cs):
    return tuple(sorted(cycle(c) for c in cs))


def delete_matching(c, root):
    j = c.index(root)
    path = c[j + 1:] + c[:j]
    assert len(path) % 2 == 0
    return matching(zip(path[::2], path[1::2]))


class Graph:
    def __init__(self, q):
        self.q = q
        self.ordinary = tuple(range(11, 11 + q))
        self.satellites = tuple(tuple(range(11 + q + 5*i, 16 + q + 5*i)) for i in range(4))
        self.n = 11 + q + 20
        self.vertices = tuple(range(self.n))
        self.adj = [set() for _ in self.vertices]
        for a, b in SPEC["core_edges"]:
            self.add(a, b)
        for a, b in combinations(self.ordinary, 2):
            self.add(a, b)
        for a in self.ordinary:
            for b in range(11):
                self.add(a, b)
        for c in self.satellites:
            for i in range(5):
                self.add(c[i], c[(i+1) % 5])
            self.add(0, c[0])
        self.connected = len(self.reachable(0)) == self.n
        assert self.connected
        self._induced = {}

    def add(self, a, b):
        assert a != b
        self.adj[a].add(b)
        self.adj[b].add(a)

    def edge(self, a, b):
        return b in self.adj[a]

    def reachable(self, root, omitted=None):
        seen = {root}
        todo = [root]
        while todo:
            a = todo.pop()
            for b in self.adj[a]:
                if omitted is not None and pair(a, b) == omitted:
                    continue
                if b not in seen:
                    seen.add(b)
                    todo.append(b)
        return seen

    def actual_cycle(self, c):
        return len(c) >= 3 and len(set(c)) == len(c) and all(self.edge(c[i], c[(i+1) % len(c)]) for i in range(len(c)))

    def induced_cycle(self, vertices):
        vertices = tuple(sorted(vertices))
        if vertices in self._induced:
            return self._induced[vertices]
        vs = set(vertices)
        if len(vs) < 3 or any(len(self.adj[v] & vs) != 2 for v in vertices):
            ans = None
        else:
            start = min(vs)
            path = [start]
            previous = None
            current = start
            while True:
                choices = sorted((self.adj[current] & vs) - ({previous} if previous is not None else set()))
                nxt = choices[0]
                if nxt == start:
                    break
                if nxt in path:
                    break
                path.append(nxt)
                previous, current = current, nxt
            ans = cycle(path) if len(path) == len(vs) and self.edge(path[-1], start) else None
            if ans is not None:
                ans = min(ans, reverse(ans))
        self._induced[vertices] = ans
        return ans

    def validate_cover(self, odds, evens, pairs, root=None):
        vertices = [] if root is None else [root]
        errors = []
        for c in odds:
            vertices.extend(c)
            if len(c) % 2 != 1 or len(c) < 3 or not self.actual_cycle(c):
                errors.append({"invalid_odd_cycle": c})
        for c in evens:
            vertices.extend(c)
            if len(c) % 2 != 0 or len(c) < 4 or not self.actual_cycle(c):
                errors.append({"invalid_even_cycle": c})
        for a, b in pairs:
            vertices.extend((a, b))
            if not self.edge(a, b):
                errors.append({"invalid_matching_edge": [a, b]})
        if sorted(vertices) != list(self.vertices):
            errors.append({"full_cover_failed": True, "vertex_count": len(vertices), "unique_count": len(set(vertices))})
        return {"valid": not errors, "errors": errors, "vertex_count": len(vertices), "unique_count": len(set(vertices))}

    def description(self):
        bridges = []
        for c in self.satellites:
            reachable = self.reachable(c[0], pair(0, c[0]))
            assert reachable == set(c)
            bridges.append({"bridge": [0, c[0]], "satellite_side_after_bridge_deletion": sorted(reachable), "induced_cycle": self.induced_cycle(c)})
        edges = [[a, b] for a in self.vertices for b in sorted(self.adj[a]) if a < b]
        return {"n": self.n, "q": self.q, "vertices_in_fixed_order": self.vertices, "ordinary": self.ordinary,
                "satellites": self.satellites, "F_edges": edges, "G_definition": "simple complement of F on this vertex set",
                "F_connected": self.connected, "bridge_certificates": bridges,
                "cycle_separation_reason": "A simple cycle cannot cross a bridge. Each satellite is an induced C5, and a zero-domino cycle cover must cover all five satellite vertices by its own C5."}


class Registry:
    """Reference identifiers are storage keys, never mathematical cycle labels."""
    def __init__(self, out):
        self.cycles = {}
        self.cycle_values = []
        self.targets = {}
        self.sources = {}
        self.cycles_ledger = Ledger(out / "cycles.jsonl")
        self.targets_ledger = Ledger(out / "target_contexts.jsonl")
        self.sources_ledger = Ledger(out / "source_contexts.jsonl")

    def cid(self, c):
        c = cycle(c)
        if c not in self.cycles:
            idx = len(self.cycle_values)
            self.cycles[c] = idx
            self.cycle_values.append(c)
            self.cycles_ledger.write({"cycle_id": idx, "vertices_in_directed_rotation_canonical_order": c,
                                      "support": support(c), "length": len(c)})
        return self.cycles[c]

    def context(self, odds, evens, pairs, root=None):
        return {"root": root, "odd_cycle_ids": sorted(self.cid(c) for c in odds),
                "even_cycle_ids": sorted(self.cid(c) for c in evens), "matching": matching(pairs)}

    def target(self, odds, evens, pairs, root):
        obj = self.context(odds, evens, pairs, root)
        key = js(obj)
        if key not in self.targets:
            idx = len(self.targets)
            self.targets[key] = idx
            self.targets_ledger.write({"target_id": idx, **obj})
        return self.targets[key]

    def source(self, odds, evens, pairs):
        obj = self.context(odds, evens, pairs)
        key = js(obj)
        if key not in self.sources:
            idx = len(self.sources)
            self.sources[key] = idx
            self.sources_ledger.write({"source_id": idx, **obj})
        return self.sources[key]


TYPES = []
for item in SPEC["types"]:
    TYPES.append({**item, "support": support(item["support"]), "B": pair(*item["B"]), "C": pair(*item["C"])})
TYPE_MAP = {(t["support"], t["root"], matching([t["B"], t["C"]])): t for t in TYPES}
TYPE_BY_NAME = {t["name"]: t for t in TYPES}


def phi(evens):
    return sum((F(len(c), 2*(len(c)-1)) for c in evens), F(0))


def root_distribution(c):
    u = support(c)
    if len(c) == 5:
        roots = sorted(t["root"] for t in TYPES if t["support"] == u)
        return {r: F(1, 2) for r in roots}, "public C5 roots" if len(roots) == 2 else "missing or ambiguous public C5 roots"
    if len(c) == 7:
        roots = [r for r in (1, 2, 3) if r in u]
        return {r: F(1, 3) for r in roots}, "public C7 roots" if len(roots) == 3 else "public C7 roots not all in support"
    return {}, "no public root schedule for this length"


def control_A():
    out = BASE / "A"
    out.mkdir(exist_ok=True)
    graph = Graph(SPEC["A"]["q"])
    save(out / "graph.json", graph.description())
    registry = Registry(out)
    supports_ledger = Ledger(out / "induced_supports.jsonl")
    covers_ledger = Ledger(out / "residual_covers.jsonl")
    sources_ledger = Ledger(out / "directed_sources.jsonl")
    sats_ledger = Ledger(out / "satellite_direction_contexts.jsonl")
    roots_ledger = Ledger(out / "root_outputs.jsonl")
    local_vertices = tuple(range(11 + graph.q))
    induced = []
    tested_subsets = 0
    for length in range(5, len(local_vertices) + 1, 2):
        for vs in combinations(local_vertices, length):
            tested_subsets += 1
            c = graph.induced_cycle(vs)
            if c is not None:
                induced.append(c)
    induced.sort(key=support)
    for idx, c in enumerate(induced):
        roots, schedule_status = root_distribution(c)
        supports_ledger.write({"support_id": idx, "support": support(c), "directed_cycle_ids": [registry.cid(c), registry.cid(reverse(c))],
                               "contains_ordinary_vertex": bool(set(c) & set(graph.ordinary)), "length": len(c),
                               "public_root_weights_per_actual_direction": roots, "root_schedule_status": schedule_status})
    satellite_contexts = []
    for mask in range(1 << len(graph.satellites)):
        cs = family(c if not (mask >> i) & 1 else reverse(c) for i, c in enumerate(graph.satellites))
        satellite_contexts.append(cs)
        sats_ledger.write({"satellite_context_id": mask, "odd_cycle_ids": [registry.cid(c) for c in cs],
                           "reconstruction": "bit i reverses the satellite having the i-th smallest vertex support; the final cycle family is unordered"})

    @lru_cache(None)
    def even_covers(vs):
        if not vs:
            return ((),)
        if len(vs) < 4 or len(vs) % 2:
            return ()
        start = vs[0]
        vset = set(vs)
        result = []

        def walk(path, used):
            if len(path) >= 4 and len(path) % 2 == 0 and graph.edge(path[-1], start):
                remainder = tuple(sorted(vset - used))
                for tail in even_covers(remainder):
                    result.append(family((tuple(path),) + tail))
            for nxt in sorted((vset - used) & graph.adj[path[-1]]):
                walk(path + [nxt], used | {nxt})

        walk([start], {start})
        assert len(result) == len(set(result)), "duplicate even cover after rotation and family deduplication"
        return tuple(sorted(result))

    odd_families = []

    def choose_odds(start, selected, used):
        k = len(selected) + len(graph.satellites)
        if selected and k >= 5 and k % 2 == 1:
            residual = tuple(v for v in local_vertices if v not in used)
            if len(residual) % 2 == 0:
                odd_families.append((tuple(selected), residual))
        for i in range(start, len(induced)):
            if not (used & set(induced[i])):
                choose_odds(i + 1, selected + [i], used | set(induced[i]))

    choose_odds(0, [], set())
    cover_count = 0
    source_count = 0
    root_output_count = 0
    by_support = defaultdict(lambda: {"residual_covers": 0, "directed_source_templates": 0, "even_length_partitions": Counter()})
    all_source_keys = set()
    all_group_keys = set()
    schedule_failures = []
    for selected_ids, residual in odd_families:
        selected_cycles = tuple(induced[i] for i in selected_ids)
        for evens in even_covers(residual):
            cover_id = cover_count
            cover_count += 1
            selected_supports = [support(c) for c in selected_cycles]
            selector_support = min(selected_supports + [support(c) for c in graph.satellites])
            selector_index = next(i for i, c in enumerate(selected_cycles) if support(c) == selector_support)
            stat_key = str(selector_support)
            by_support[stat_key]["residual_covers"] += 1
            by_support[stat_key]["even_length_partitions"][str(tuple(sorted(map(len, evens))))] += 1
            covers_ledger.write({"residual_cover_id": cover_id, "core_induced_support_ids": selected_ids,
                                 "residual_vertices": residual, "even_cycle_ids": [registry.cid(c) for c in evens],
                                 "even_length_partition": sorted(map(len, evens)), "selected_support": selector_support,
                                 "cycle_family_is_unlabelled": True, "rotations_identified_reversal_distinct": True})
            for dirbits in product((0, 1), repeat=len(selected_cycles)):
                core_odds = family(reverse(c) if b else c for c, b in zip(selected_cycles, dirbits))
                q = next(c for c in core_odds if support(c) == selector_support)
                distributions, schedule_status = root_distribution(q)
                if sum(distributions.values(), F(0)) != 1:
                    schedule_failures.append({"source_template": source_count, "reason": schedule_status})
                key = (core_odds, evens)
                assert key not in all_source_keys
                all_source_keys.add(key)
                sid = source_count
                source_count += 1
                by_support[stat_key]["directed_source_templates"] += 1
                full_validation_count = 0
                for satellite_odds in satellite_contexts:
                    odds = family(core_odds + satellite_odds)
                    validation = graph.validate_cover(odds, evens, ())
                    assert validation["valid"]
                    assert all(len(c) >= 5 and graph.induced_cycle(c) is not None for c in odds)
                    assert min(map(support, odds)) == selector_support
                    full_validation_count += 1
                sources_ledger.write({"directed_source_template_id": sid, "residual_cover_id": cover_id,
                                      "directed_core_odd_cycle_ids": [registry.cid(c) for c in core_odds],
                                      "even_cycle_ids": [registry.cid(c) for c in evens], "matching": [], "residual_path": [],
                                      "satellite_context_ids_to_expand": list(range(len(satellite_contexts))),
                                      "reconstruction": "For each listed satellite context, take the unordered union of its actual directed odd cycles with directed_core_odd_cycle_ids. Keep exactly the listed actual even cycles. This produces one actual source per context.",
                                      "selected_odd_cycle_id": registry.cid(q), "selected_support": selector_support,
                                      "original_selector_verified": True, "fullcovers_verified": full_validation_count,
                                      "original_root_weight": F(1, len(q)), "proposed_root_weights": distributions,
                                      "proposed_row_sum": sum(distributions.values(), F(0))})
                retained_core = tuple(c for c in core_odds if c != q)
                group_key = (selector_support, retained_core, evens)
                all_group_keys.add(group_key)
                for root in sorted(q):
                    mp = delete_matching(q, root)
                    assert mp == delete_matching(reverse(q), root)
                    for satellite_odds in satellite_contexts:
                        validation = graph.validate_cover(family(retained_core + satellite_odds), evens, mp, root)
                        assert validation["valid"]
                    roots_ledger.write({"directed_source_template_id": sid, "root": root, "matching": mp,
                                        "retained_core_odd_cycle_ids": [registry.cid(c) for c in retained_core],
                                        "even_cycle_ids": [registry.cid(c) for c in evens],
                                        "satellite_context_ids_to_expand": list(range(len(satellite_contexts))),
                                        "original_R25_weight_per_actual_source": F(1, len(q)),
                                        "proposed_weight_per_actual_source": distributions.get(root, F(0)),
                                        "type": TYPE_MAP.get((selector_support, root, mp), {}).get("name")})
                    root_output_count += 1
    result = {"q": graph.q, "n": graph.n, "tested_local_odd_subsets": tested_subsets,
              "induced_supports": [{"support": support(c), "length": len(c), "cycle": c} for c in induced],
              "compatible_core_odd_families": len(odd_families), "residual_cover_records": cover_count,
              "directed_source_templates": source_count, "satellite_direction_contexts": len(satellite_contexts),
              "actual_directed_source_count": source_count * len(satellite_contexts),
              "group_templates": len(all_group_keys), "actual_groups": len(all_group_keys) * len(satellite_contexts),
              "original_root_output_templates": root_output_count,
              "original_actual_source_output_edges": root_output_count * len(satellite_contexts),
              "by_selected_support": dict(by_support), "public_schedule_failures": schedule_failures,
              "completeness": "All local induced odd subsets were tested. Every compatible disjoint odd support family with required odd cycle count was examined. Residual even covers are enumerated by the least remaining vertex, every even length >=4, and every directed simple tour; families are not labelled. The bridge certificates reduce full-graph covers to these local covers and the four forced C5s."}
    save(out / "summary.json", result)
    progress("A_complete", supports=len(induced), residual_covers=cover_count, directed_source_templates=source_count,
             actual_directed_sources=result["actual_directed_source_count"])
    return result


class BVerifier:
    def __init__(self):
        self.out = BASE / "B"
        self.out.mkdir(exist_ok=True)
        self.N = SPEC["B"]["N"]
        self.q = 5*self.N - 6
        self.g = Graph(self.q)
        self.reg = Registry(self.out)
        self.patterns = Ledger(self.out / "operation_patterns.jsonl")
        self.operations = Ledger(self.out / "actual_operations.jsonl")
        self.rows = Ledger(self.out / "source_rows.jsonl")
        self.slots = Ledger(self.out / "inverse_slots.jsonl")
        self.slack = Ledger(self.out / "slack_slots.jsonl")
        self.pool_decisions = Ledger(self.out / "pool_tests.jsonl")
        self.stats_cache = {}
        self.pool_cache = {}
        self.overlaps = []
        self.target_root = SPEC["B"]["root"]
        self.target_matching = matching(SPEC["B"]["matching"])
        self.target_odds = family(self.g.satellites)
        cursor = 13
        pure = []
        for _ in range(4):
            pure.append(cycle(range(cursor, cursor+self.N)))
            cursor += self.N
        self.z = tuple(range(cursor, cursor+self.N-8))
        assert self.z[-1] == self.g.ordinary[-1]
        z = self.z
        mixed = cycle((4,5,7,z[0],z[1],0,z[2],z[3],1,z[4],z[5],2,z[6],z[7],3,z[8],z[9],8) + z[10:])
        self.target_evens = family(tuple(pure) + (mixed,))
        self.target_validation = self.g.validate_cover(self.target_odds, self.target_evens, self.target_matching, self.target_root)
        assert self.target_validation["valid"]
        self.target_id = self.reg.target(self.target_odds, self.target_evens, self.target_matching, self.target_root)
        self.target_phi = phi(self.target_evens)
        save(self.out / "graph.json", self.g.description())
        save(self.out / "target.json", {"target_id": self.target_id, "root": self.target_root, "matching": self.target_matching,
                                        "odd_cycle_ids": [self.reg.cid(c) for c in self.target_odds],
                                        "even_cycle_ids": [self.reg.cid(c) for c in self.target_evens],
                                        "pure_even_cycles": pure, "mixed_even_cycle": mixed, "z_vertices": self.z,
                                        "Phi": self.target_phi, "fullcover_validation": self.target_validation})

    def pool_test(self, root, pairs, retained_odds):
        pairs = matching(pairs)
        retained_odds = family(retained_odds)
        key = (root, pairs, retained_odds)
        if key in self.pool_cache:
            return self.pool_cache[key]
        idx = len(self.pool_cache)
        endpoints = tuple(sorted(v for p in pairs for v in p))
        u = tuple(sorted((root,) + endpoints))
        c = self.g.induced_cycle(u)
        path_degrees = {v: len(self.g.adj[v] & set(endpoints)) for v in endpoints}
        endpoint_vertices = tuple(v for v in endpoints if path_degrees[v] == 1)
        induced_path = len(endpoints) >= 4 and len(endpoint_vertices) == 2 and all(path_degrees[v] in (1,2) for v in endpoints)
        if induced_path:
            seen = {endpoint_vertices[0]}
            todo = [endpoint_vertices[0]]
            while todo:
                v = todo.pop()
                for w in self.g.adj[v] & set(endpoints):
                    if w not in seen:
                        seen.add(w)
                        todo.append(w)
            induced_path = len(seen) == len(endpoints)
        root_neighbors = tuple(v for v in endpoints if self.g.edge(root, v))
        root_endpoint_test = induced_path and root_neighbors == endpoint_vertices
        matching_test = c is not None and delete_matching(c, root) == pairs
        odd_restrictions = all(len(q) >= 5 and len(q) % 2 and self.g.induced_cycle(q) is not None for q in retained_odds)
        count_test = 1 + len(retained_odds) >= 5 and (1 + len(retained_odds)) % 2 == 1
        selector_test = u == min([u] + [support(q) for q in retained_odds])
        original = len(pairs) >= 2 and induced_path and root_endpoint_test and matching_test and odd_restrictions and count_test and selector_test and self.g.connected
        chosen_type = TYPE_MAP.get((u, root, pairs)) if original else None
        distribution, status = root_distribution(c) if original else ({}, "not original R25 pool")
        result = {"pool_test_id": idx, "root": root, "matching": pairs,
                  "retained_odd_cycle_ids": [self.reg.cid(q) for q in retained_odds], "recovered_support": u,
                  "recovered_induced_cycle_id": self.reg.cid(c) if c is not None else None,
                  "induced_path": induced_path, "path_degrees": path_degrees, "path_endpoints": endpoint_vertices,
                  "root_neighbors_in_matching": root_neighbors, "root_endpoint_test": root_endpoint_test,
                  "alternating_matching_test": matching_test, "retained_odd_restrictions": odd_restrictions,
                  "source_odd_count_test": count_test, "canonical_selector_test": selector_test,
                  "F_connected": self.g.connected, "is_original_R25_pool": bool(original),
                  "type": chosen_type["name"] if chosen_type else None,
                  "active_C5": bool(chosen_type), "public_combined_new_load": 2 * distribution.get(root, F(0)),
                  "root_schedule_status": status,
                  "fullcover_reason": "For every actual operation referencing this test, replace root and all remaining matching pairs by the recovered cycle; all other actual directed cycles are retained. The operation fullcover is separately checked."}
        self.pool_cache[key] = result
        self.pool_decisions.write(result)
        return result

    def channel_data(self, odds, evens, pairs):
        m = len(pairs)
        vertices = [v for p in pairs for v in p]
        old_phi = phi(evens)
        info = []
        for q in odds:
            length = len(q)
            r = sum(not self.g.edge(x, y) for x in q for y in vertices)
            A = old_phi + F(length + 1, 2*length)
            positive_part = max(F(0), F(m) - F(r, length))
            info.append({"odd_cycle_id": self.reg.cid(q), "length": length, "r_G_cross_edges": r,
                         "m_minus_r_over_L": F(m) - F(r, length), "positive_part": positive_part,
                         "A": A, "K_contribution": positive_part/A, "beta": F(1, 4*length)/A})
        return old_phi, info

    def row(self, odds, evens, pairs):
        odds, evens, pairs = family(odds), family(evens), matching(pairs)
        sid = self.reg.source(odds, evens, pairs)
        if sid in self.stats_cache:
            return self.stats_cache[sid]
        validation = self.g.validate_cover(odds, evens, pairs)
        old_phi, info = self.channel_data(odds, evens, pairs)
        K = sum((c["K_contribution"] for c in info), F(0))
        common = {"source_id": sid, "fullcover": validation, "actual": validation["valid"], "Phi_E": old_phi,
                  "channel_data": info, "r_each": [c["r_G_cross_edges"] for c in info], "formal_K": K}
        if not validation["valid"]:
            result = {**common, "qualified": False, "K": None, "W": None, "full_D": None,
                      "selected": False, "d": None, "a": None, "increment_per_exit": F(0),
                      "central_baseline": F(0), "central_delta": F(0), "reason": "not an actual full-cover source"}
            self.rows.write(result)
            self.stats_cache[sid] = result
            return result
        assert len(odds) >= 5 and len(odds) % 2 == 1 and len(pairs) >= 1
        ops = []
        seen_targets = set()
        per_channel = Counter()
        pattern_count = 0
        legal_pattern_count = 0
        for q, channel in zip(odds, info):
            qid = channel["odd_cycle_id"]
            retained_odds = family(c for c in odds if c != q)
            for root in q:
                ri = q.index(root)
                path = q[ri+1:] + q[:ri]
                left, right = path[-1], path[0]
                for borrowed in pairs:
                    remaining_pairs = matching(p for p in pairs if p != borrowed)
                    pool = self.pool_test(root, remaining_pairs, retained_odds)
                    for pattern, ordered in enumerate((borrowed, tuple(reversed(borrowed)))):
                        a, b = ordered
                        left_ok, right_ok = self.g.edge(left, a), self.g.edge(right, b)
                        legal = left_ok and right_ok
                        patid = self.patterns.count
                        oriented_ids = []
                        pattern_count += 1
                        if legal:
                            legal_pattern_count += 1
                            new_base = cycle(path + (a, b))
                            for direction, new_c in enumerate((new_base, reverse(new_base))):
                                new_evens = family(evens + (new_c,))
                                full = self.g.validate_cover(retained_odds, new_evens, remaining_pairs, root)
                                assert full["valid"], "literal legal operation did not produce an actual full cover"
                                tid = self.reg.target(retained_odds, new_evens, remaining_pairs, root)
                                assert tid not in seen_targets, "duplicate actual I output within one actual source"
                                seen_targets.add(tid)
                                if pool["is_original_R25_pool"]:
                                    recovered = self.reg.cycle_values[pool["recovered_induced_cycle_id"]]
                                    zfull = self.g.validate_cover(family(retained_odds + (recovered,)), new_evens, ())
                                    assert zfull["valid"]
                                opid = self.operations.count
                                op = {"operation_id": opid, "pattern_id": patid, "source_id": sid,
                                      "consumed_odd_cycle_id": qid, "root": root, "borrowed_pair": borrowed,
                                      "pattern": pattern, "output_direction": direction,
                                      "new_even_cycle_id": self.reg.cid(new_c), "target_id": tid,
                                      "beta": channel["beta"], "pool_test_id": pool["pool_test_id"],
                                      "active_C5": pool["active_C5"], "type": pool["type"],
                                      "is_control_target": tid == self.target_id, "fullcover_verified": True}
                                self.operations.write(op)
                                ops.append(op)
                                oriented_ids.append(opid)
                                per_channel[qid] += 1
                        self.patterns.write({"pattern_id": patid, "source_id": sid, "odd_cycle_id": qid,
                                             "root": root, "borrowed_pair": borrowed, "pattern": pattern,
                                             "attachment_edges": [[left, a], [right, b]],
                                             "attachment_present": [left_ok, right_ok], "legal": legal,
                                             "actual_operation_ids": oriented_ids})
        for channel in info:
            channel["actual_D"] = per_channel[channel["odd_cycle_id"]]
            channel["actual_raw_mass"] = channel["actual_D"] * channel["beta"]
        W = sum((op["beta"] for op in ops), F(0))
        assert W == sum((c["actual_raw_mass"] for c in info), F(0))
        assert W >= K, "actual full-row mass contradicts original per-channel positive-part bound"
        central = [op for op in ops if op["is_control_target"]]
        assert len(central) == 1, "an actual inverse source must have exactly one operation to the actual control target"
        qualified = K >= 1
        active = [op for op in ops if op["active_C5"]]
        active_types = sorted({op["type"] for op in active})
        fixed_specs = sorted({(op["consumed_odd_cycle_id"], TYPE_BY_NAME[op["type"]]["root"], TYPE_BY_NAME[op["type"]]["B"]) for op in active})
        selected = qualified and bool(active)
        loss_raw = sum((op["beta"] for op in active), F(0))
        loss = loss_raw/W if qualified else F(0)
        exits = []
        defined = len(fixed_specs) <= 1
        if len(active_types) > 1 or not defined:
            self.overlaps.append({"source_id": sid, "active_types": active_types, "fixed_specs": fixed_specs,
                                  "qualified": qualified, "loss_is_one_whole_row_total": loss})
        if active and defined:
            fixed_q, fixed_root, fixed_b = fixed_specs[0]
            exits = [op for op in ops if (op["consumed_odd_cycle_id"], op["root"], op["borrowed_pair"]) == (fixed_q, fixed_root, fixed_b)]
        per_exit = loss / len(exits) if selected and defined and exits else F(0)
        if selected and (not defined or not exits):
            defined = False
        baseline = central[0]["beta"]/W if qualified else F(0)
        central_withdrawal = baseline if qualified and central[0]["active_C5"] else F(0)
        central_exit = any(op["is_control_target"] for op in exits)
        central_increment = per_exit if qualified and central_exit else F(0)
        if qualified and defined:
            assert F(1) - loss + per_exit*len(exits) == 1
        result = {**common, "qualified": qualified, "K": K, "W": W, "full_D": len(ops),
                  "operation_pattern_count": pattern_count, "legal_pattern_count": legal_pattern_count,
                  "all_outputs_distinct": True, "selected": selected,
                  "active_types": active_types, "active_pool_operation_ids": [op["operation_id"] for op in active],
                  "fixed_exit_specs": fixed_specs, "reroute_defined": defined, "d": len(active), "a": len(exits),
                  "raw_active_loss": loss_raw, "whole_row_normalized_loss": loss,
                  "fixed_exit_operation_ids": [op["operation_id"] for op in exits], "increment_per_exit": per_exit,
                  "fixed_exits_also_active": [op["operation_id"] for op in exits if op["active_C5"]],
                  "central_operation_id": central[0]["operation_id"], "central_baseline": baseline,
                  "central_is_fixed_exit": central_exit, "central_withdrawal": central_withdrawal,
                  "central_increment": central_increment, "central_delta": central_increment-central_withdrawal,
                  "change_status": "selected" if selected else ("unchanged qualified" if qualified else "not admitted by original K"),
                  "row_mass_after_replacement": F(1)-loss+per_exit*len(exits) if qualified and defined else None}
        self.rows.write(result)
        self.stats_cache[sid] = result
        return result

    def run(self):
        results = []
        slots_count = 0
        seen_actual_sources = {}
        duplicate_inverse_sources = []
        total_H = F(0)
        total_S0 = F(0)
        total_SK = F(0)
        total_SW = F(0)
        total_delta = F(0)
        for R in self.target_evens:
            rid = self.reg.cid(R)
            w = F(1, 4*(len(R)-1))/self.target_phi
            actual_blocks = 0
            actual_directions = 0
            qualified_directions = 0
            selected_directions = 0
            H = F(0)
            S0 = F(0)
            SK = F(0)
            SW = F(0)
            delta = F(0)
            old_evens = family(c for c in self.target_evens if c != R)
            for j in range(len(R)):
                block = pair(R[j], R[(j+1) % len(R)])
                before, after = R[(j-1) % len(R)], R[(j+2) % len(R)]
                attachments = [self.g.edge(self.target_root, before), self.g.edge(self.target_root, after)]
                literal = all(attachments)
                actual_blocks += int(literal)
                path = tuple(R[(j+2+k) % len(R)] for k in range(len(R)-2))
                base_q = cycle((self.target_root,) + path)
                for direction, old_q in enumerate((base_q, reverse(base_q))):
                    sid_number = slots_count
                    slots_count += 1
                    odds = family(self.target_odds + (old_q,))
                    pairs = matching(self.target_matching + (block,))
                    row = self.row(odds, old_evens, pairs)
                    assert row["actual"] == literal
                    duplicate_of = None
                    if row["actual"]:
                        if row["source_id"] in seen_actual_sources:
                            duplicate_of = seen_actual_sources[row["source_id"]]
                            duplicate_inverse_sources.append({"slot": sid_number, "earlier_slot": duplicate_of, "source_id": row["source_id"]})
                        else:
                            seen_actual_sources[row["source_id"]] = sid_number
                    unique = duplicate_of is None
                    actual_directions += int(row["actual"])
                    qualified_directions += int(row["qualified"] and unique)
                    selected_directions += int(row["selected"] and unique)
                    h = row["central_baseline"] if unique else F(0)
                    d = row["central_delta"] if unique else F(0)
                    s0 = w if not literal else F(0)
                    sk = w if literal and (not row["qualified"] or not unique) else F(0)
                    sw = w-h if row["qualified"] and unique else F(0)
                    if row["actual"]:
                        main_channel = next(c for c in row["channel_data"] if c["odd_cycle_id"] == self.reg.cid(old_q))
                        assert main_channel["beta"] == w
                    H += h
                    S0 += s0
                    SK += sk
                    SW += sw
                    delta += d
                    rec = {"slot_id": sid_number, "actual_even_cycle_id": rid, "block_start_index": j,
                           "borrowed_adjacent_block": block, "block_in_target_direction": [R[j], R[(j+1)%len(R)]],
                           "external_neighbors": [before, after], "attachment_edges": [[self.target_root, before],[self.target_root, after]],
                           "attachment_present": attachments, "literal_attachment": literal,
                           "old_direction_index": direction, "reconstructed_old_cycle_id": self.reg.cid(old_q),
                           "source_id": row["source_id"], "actual": row["actual"], "full_source_valid": row["fullcover"]["valid"],
                           "qualified": row["qualified"], "r_each": row["r_each"], "channel_data": row["channel_data"],
                           "K": row["K"], "formal_K_if_nonactual": row["formal_K"] if not row["actual"] else None,
                           "W": row["W"], "full_D": row["full_D"], "w_C": w,
                           "selected": row["selected"], "d": row["d"], "a": row["a"],
                           "active_types": row.get("active_types", []), "whole_row_normalized_loss": row.get("whole_row_normalized_loss", F(0)),
                           "increment_per_exit": row["increment_per_exit"], "central_baseline": h, "central_delta": d,
                           "change_status": row.get("change_status", "nonactual inverse identity"),
                           "duplicate_actual_source_of_slot": duplicate_of,
                           "full_operation_ledger_reference": "source_id in operation_patterns.jsonl and actual_operations.jsonl"}
                    self.slots.write(rec)
                    self.slack.write({"slot_id": sid_number, "source_id": row["source_id"], "cycle_id": rid,
                                      "formal_slot_weight": w, "S0": s0, "SK": sk, "SW": sw, "H": h,
                                      "central_replacement_delta": d, "slot_identity": s0+sk+sw+h,
                                      "reason": "missing literal attachment" if not literal else ("original K rejects" if not row["qualified"] else ("deduplicated inverse" if not unique else "qualified complete row normalization"))})
                    assert s0 + sk + sw + h == w
            assert S0 == 2*(len(R)-actual_blocks)*w
            assert SK == (2*actual_blocks-qualified_directions)*w
            assert H + S0 + SK + SW == 2*len(R)*w
            results.append({"actual_even_cycle_id": rid, "length": len(R), "formal_adjacent_blocks": len(R),
                            "literal_usable_blocks_b_C": actual_blocks, "actual_inverse_directions": actual_directions,
                            "qualified_actual_directions_Q_C": qualified_directions, "selected_actual_directions": selected_directions,
                            "w_C": w, "H": H, "S0": S0, "SK": SK, "SW": SW,
                            "increment_delta": delta, "formal_cap": 2*len(R)*w})
            total_H += H
            total_S0 += S0
            total_SK += SK
            total_SW += SW
            total_delta += delta
            progress("B_cycle_complete", cycle_id=rid, slots_completed=slots_count, actual_rows=len(seen_actual_sources),
                     operation_records=self.operations.count, pattern_records=self.patterns.count)
        assert total_H + total_S0 + total_SK + total_SW == 1
        target_pool = self.pool_test(self.target_root, self.target_matching, self.target_odds)
        new_load = target_pool["public_combined_new_load"]
        defined = all(row.get("reroute_defined", True) for row in self.stats_cache.values() if row["qualified"])
        final_load = total_H + total_delta + new_load if defined else None
        qualified_rows = [row for row in self.stats_cache.values() if row["qualified"]]
        selected_rows = [row for row in qualified_rows if row["selected"]]
        stat_groups = defaultdict(lambda: {"count": 0, "source_ids": []})
        for row in self.stats_cache.values():
            key = js({"actual": row["actual"], "qualified": row["qualified"], "K": row["K"], "W": row["W"],
                      "full_D": row["full_D"], "r_each": row["r_each"], "selected": row["selected"],
                      "active_types": row.get("active_types", []), "d": row["d"], "a": row["a"]})
            stat_groups[key]["count"] += 1
            stat_groups[key]["source_ids"].append(row["source_id"])
        save(self.out / "source_stat_groups.json", [{"statistics": json.loads(k), **v} for k, v in sorted(stat_groups.items())])
        save(self.out / "type_overlaps.json", self.overlaps)
        save(self.out / "cycle_slack_ledger.json", results)
        result = {"N": self.N, "q": self.q, "n": self.g.n, "target_id": self.target_id,
                  "target_Phi": self.target_phi, "formal_inverse_slots": slots_count,
                  "actual_unique_inverse_sources": len(seen_actual_sources), "qualified_actual_directions": len(qualified_rows),
                  "selected_actual_directions": len(selected_rows), "duplicate_inverse_sources": duplicate_inverse_sources,
                  "cycles": results, "H": total_H, "S0": total_S0, "SK": total_SK, "SW": total_SW,
                  "H_plus_S0_plus_SK_plus_SW": total_H+total_S0+total_SK+total_SW,
                  "whole_column_increment": total_delta, "new_row_load_at_target": new_load,
                  "final_load": final_load, "one_minus_final_load": 1-final_load if final_load is not None else None,
                  "reroute_defined_for_all_qualified_rows": defined, "active_type_overlap_count": len(self.overlaps),
                  "type_overlaps": self.overlaps, "operation_pattern_records": self.patterns.count,
                  "actual_operation_records": self.operations.count, "canonical_cycle_records": len(self.reg.cycles),
                  "canonical_target_contexts": len(self.reg.targets), "source_contexts": len(self.reg.sources),
                  "pool_test_records": self.pool_decisions.count,
                  "selected_rows": [{k: row[k] for k in ("source_id", "active_types", "r_each", "K", "W", "full_D", "d", "a",
                                                           "whole_row_normalized_loss", "increment_per_exit", "central_baseline", "central_increment",
                                                           "central_delta", "fixed_exits_also_active", "row_mass_after_replacement")} for row in selected_rows],
                  "all_qualified_row_normalization_valid": all(row["W"] >= 1 for row in qualified_rows),
                  "scope": "One physical target column; every actual even-cycle adjacent block and both reconstructed old directions were checked. Complete all-channel I rows were enumerated for every actual inverse, including those rejected by K. No all-q or global Hall claim follows from this diagnostic."}
        save(self.out / "summary.json", result)
        progress("B_complete", H=str(total_H), S0=str(total_S0), SK=str(total_SK), SW=str(total_SW),
                 increment=str(total_delta), final_load=str(final_load), selected_rows=len(selected_rows))
        return result


def write_readme(a, b):
    text = f"""# R49 fresh-context independent verification

The verifier was written from input.json and only the frozen original R21/R25/R36 definitions plus the R27 selector/literal-operation excerpt. The script hash was frozen before execution. No prior-round implementation, other-agent draft, expected numerical answer, or parameter scan was used.

## Exact observed results

- A: {len(a['induced_supports'])} induced local long odd supports; {a['residual_cover_records']} directed residual even covers; {a['directed_source_templates']} directed source templates, each expanded through the explicit {a['satellite_direction_contexts']} satellite contexts, giving {a['actual_directed_source_count']} actual directed sources.
- B: {b['formal_inverse_slots']} formal inverse slots; {b['actual_unique_inverse_sources']} distinct actual inverse sources; {b['qualified_actual_directions']} pass original K; {b['selected_actual_directions']} are altered by the active C5 rule.
- B exact baseline H = {b['H']}.
- B S0 = {b['S0']}, SK = {b['SK']}, SW = {b['SW']}; H+S0+SK+SW = {b['H_plus_S0_plus_SK_plus_SW']}.
- B whole-column replacement increment = {b['whole_column_increment']}; final load = {b['final_load']}; remaining capacity = {b['one_minus_final_load']}.
- Active type overlaps found: {b['active_type_overlap_count']}.

## Reconstruction of every object and operation

All cycles are stored in cycles.jsonl as actual vertex sequences, canonical only under rotation; reversal is a different cycle. Numeric IDs are storage references and do not label the mathematical cycle family. Source and target contexts contain unordered cycle families through sorted reference sets and the complete matching. These contexts are written once.

A/residual_covers.jsonl lists every actual directed residual cover, with no labels on its cycle family. A/directed_sources.jsonl lists each actual core direction and residual cover; expand it once for every explicit satellite_context_id in A/satellite_direction_contexts.jsonl. The resulting unordered union gives every actual directed source. A/root_outputs.jsonl gives all original R25 root outputs, their exact consecutive matching, original weight, and public selected-root weight. Full source/target covers and the lexicographic support selector were checked for all sixteen satellite contexts.

B/inverse_slots.jsonl has one record for every actual target even cycle, each adjacent block, and each of two old directions. Attachment tests, full-source validation, per-channel complement-edge counts, positive-part K, complete W, full D, selected/unchanged status, loss and exit counts are explicit. For nonactual formal reconstructions K/W/D are undefined; formal_K and the complete per-channel cross-edge counts are nevertheless supplied, and the source context records the actual failing edges.

B/operation_patterns.jsonl records every channel/root/matching-pair/attachment pattern for every actual inverse source, including illegal patterns. B/actual_operations.jsonl records both actual output directions of every legal pattern, the canonical target context, exact beta, and original-R25 pool-test reference. Recompute W for a source by summing beta over its operation records, or by multiplying each channel's actual_D by its beta in B/source_rows.jsonl. Normalize exactly once by this W. The loss is the sum beta/W over all active C5 operations of the one actual old direction. Each fixed exit is explicitly listed in the source-row record. Its increment is this one whole-row loss divided by the complete number of legal exits at the type root, same old odd channel, and fixed B. All unchanged qualified old directions are included in H.

B/pool_tests.jsonl contains the induced path, alternating matching, root endpoints, retained-odd restrictions, full-cover reconstruction reason, fixed original selector, and public root-selection tests. B/slack_slots.jsonl is a complete per-direction S0/SK/SW/H ledger; B/cycle_slack_ledger.json aggregates by actual even circle. Every slot sums to its original formal cap, and the complete column sum was checked to equal one with Fraction arithmetic.

## Limits

These are exactly controls A and B. A is finite full-cover enumeration; B is an exact one-column diagnostic. Neither replaces an all-q proof, proves a global Hall assertion, or settles per(I+Adj(G)) >= H(G) for arbitrary n. Only symmetric 0/1 simple undirected graphs are considered. No repository write, GitHub write, main/CRIM/PR5 operation, merge/reset/force action, or issue comment is part of this run.
"""
    (BASE / "README.md").write_text(text)


def main():
    freeze = json.loads((BASE / "freeze.json").read_text())
    actual_hash = sha256(Path(__file__).read_bytes()).hexdigest()
    assert actual_hash == freeze["verifier_sha256"], "script differs from pre-execution frozen hash"
    assert sha256((BASE / "input.json").read_bytes()).hexdigest() == freeze["input_sha256"]
    start = time.monotonic()
    progress("verifier_started", verifier_sha256=actual_hash, input_sha256=freeze["input_sha256"])
    a = control_A()
    b = BVerifier().run()
    for f in OPEN_FILES:
        f.close()
    write_readme(a, b)
    save(BASE / "summary.json", {"A": a, "B": b, "arbitrary_n_problem": "unresolved",
                                 "finite_controls_are_not_all_q_proofs": True,
                                 "verifier_sha256": actual_hash, "elapsed_seconds": time.monotonic()-start})
    progress("verifier_finished", elapsed_seconds=time.monotonic()-start)


if __name__ == "__main__":
    main()
