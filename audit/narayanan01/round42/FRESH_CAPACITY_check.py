#!/usr/bin/env python3
"""Independent ROUND42 local capacity audit; no project-code imports.

This is a finite audit of specified interfaces and actual columns.  It is
not an enumeration of graphs by order, and not an all-parameter proof.
All arithmetic involving weights, gates, and loads uses Fraction.
"""

from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import argparse
import json


ROOT = Path(__file__).resolve().parents[3]
EXPECTED = {
    "audit/narayanan01/round42/SLOT_CAPACITY.md":
        "1dc26f030b7116ef181c747185e974b0c9a608b09c87a3ffbad4f91abd3c98bc",
    "audit/narayanan01/round42/DENSE_FAMILY.md":
        "b1a50b567b472785dc004134e49c20136b6fc26e27bcbffddf2fe4029d7c6d7e",
}
INPUTS = tuple(EXPECTED) + (
    "research/NARAYANAN_01_ROUND21.md",
    "research/NARAYANAN_01_ROUND25.md",
    "research/NARAYANAN_01_ROUND36.md",
    "research/NARAYANAN_01_ROUND40.md",
    "research/NARAYANAN_01_ROUND41.md",
)


def pair(a, b):
    return tuple(sorted((a, b)))


def directed(c):
    c = tuple(c)
    i = c.index(min(c))
    return c[i:] + c[:i]


def directions(c):
    a, b = directed(c), directed(tuple(reversed(c)))
    assert a != b, "Old/new long-cycle reversal must stay distinct."
    return (a, b)


def matching(m):
    return tuple(sorted(pair(*p) for p in m))


def contribution(length):
    return F(length, 2 * (length - 1))


def phi(cycles):
    return sum((contribution(len(c)) for c in cycles), F(0))


def cycle_edges(c):
    return {pair(c[i], c[(i + 1) % len(c)]) for i in range(len(c))}


def inverse_path(r, j):
    return tuple(r[(j + 2 + k) % len(r)] for k in range(len(r) - 2))


def original_k(circles, m, old_e, edge):
    total = F(0)
    endpoints = tuple(x for p in m for x in p)
    parts = []
    for c in circles:
        missing = sum(not edge(x, y) for x in c for y in endpoints)
        a = phi(old_e) + contribution(len(c) + 1)
        term = max(F(0), F(len(m)) - F(missing, len(c))) / a
        total += term
        parts.append((missing, term))
    return total, parts


def operation_keys(circles, m, edge):
    """Construct every legal I output, retaining actual new directions.

    Within a fixed actual source, the output root uniquely identifies the
    consumed old circle.  The unchanged circles then reconstruct from the
    source, so (root,new directed circle,remaining matching) is an injective
    encoding of its actual outputs, with no artificial channel labels.
    """
    output = {}
    degrees = []
    for channel, c in enumerate(circles):
        before = len(output)
        for i, root in enumerate(c):
            path = c[i + 1:] + c[:i]
            for index, p in enumerate(m):
                rest = matching(m[:index] + m[index + 1:])
                for a, b in (p, p[::-1]):
                    if edge(path[-1], a) and edge(b, path[0]):
                        for r in directions(path + (a, b)):
                            key = (root, r, rest)
                            assert key not in output, "Duplicate actual I output."
                            output[key] = channel
        degrees.append(len(output) - before)
    return output, degrees


def count_operations(circles, m, edge):
    """Direct root/pair/pattern count; orientation factor checked above."""
    degrees = []
    for c in circles:
        count = 0
        for i in range(len(c)):
            left, right = c[(i - 1) % len(c)], c[(i + 1) % len(c)]
            for a, b in m:
                count += 2 * (edge(left, a) and edge(right, b))
                count += 2 * (edge(left, b) and edge(right, a))
        degrees.append(count)
    return degrees


def full_w(circles, m, old_e, edge, construct=True):
    degrees = count_operations(circles, m, edge)
    if construct:
        _, explicit = operation_keys(circles, m, edge)
        assert explicit == degrees
    weights = [F(1, 4 * len(c)) /
               (phi(old_e) + contribution(len(c) + 1)) for c in circles]
    return sum((d * w for d, w in zip(degrees, weights)), F(0)), degrees


def direct_missing(z, r, j, d, edge):
    p = (r[j], r[(j + 1) % len(r)])
    c = (z,) + inverse_path(r, j)
    m = tuple(d) + (pair(*p),)
    return sum(not edge(x, y) for x in c for q in m for y in q)


def claimed_missing(z, r, j, d, edge):
    p = (r[j], r[(j + 1) % len(r)])
    de = tuple(x for q in d for x in q)
    a = sum(not edge(z, x) for x in de)
    ds = [sum(not edge(x, y) for y in de) for x in r]
    root_pair = 2 - edge(z, p[0]) - edge(z, p[1])
    chi = sum(not edge(x, y) for x in p for y in r if y not in p)
    return a + root_pair + sum(ds) - ds[j] - ds[(j + 1) % len(r)] + chi


def root_words_and_missing():
    words = usable_slots = checked_missing = 0
    hist = {}
    for length in (4, 6, 8):
        r, z = tuple(range(10, 10 + length)), 0
        for bits in product((0, 1), repeat=length):
            words += 1
            base = cycle_edges(r)
            base.update(pair(z, r[i]) for i, bit in enumerate(bits) if bit)
            edge = lambda x, y, base=base: pair(x, y) in base
            predicted = sum(bits[(j - 1) % length] * bits[(j + 2) % length]
                            for j in range(length))
            reconstructed = set()
            for j in range(length):
                c = (z,) + inverse_path(r, j)
                if not all(edge(c[i], c[(i + 1) % len(c)])
                           for i in range(len(c))):
                    continue
                p = pair(r[j], r[(j + 1) % length])
                for old_direction in directions(c):
                    identity = (old_direction, p)
                    assert identity not in reconstructed
                    reconstructed.add(identity)
                    outs, deg = operation_keys((old_direction,), (p,), edge)
                    assert (z, directed(r), ()) in outs
                    assert deg == count_operations((old_direction,), (p,), edge)
            assert len(reconstructed) == 2 * predicted
            usable_slots += len(reconstructed)
            hist.setdefault(length, Counter())[predicted] += 1

        # Four root-word classes crossed with six independently specified
        # chord/cross-edge patterns. No enumeration of ambient graphs.
        d = ((100, 101), (102, 103))
        for bits in ((1,) * length, (0,) * length,
                     tuple(i % 2 for i in range(length)),
                     tuple(0 if i in (0, 1) else 1 for i in range(length))):
            for mode in range(6):
                edges = cycle_edges(r) | {pair(*p) for p in d}
                edges.update(pair(z, r[i]) for i, bit in enumerate(bits) if bit)
                for x in (z,) + r:
                    for y in (100, 101, 102, 103):
                        keep = (mode == 0 or (mode > 1 and
                                (x * 13 + y * 7 + mode) % (mode + 1) != 0))
                        if keep:
                            edges.add(pair(x, y))
                for i, x in enumerate(r):
                    for y in r[i + 1:]:
                        if mode in (0, 2) or (mode == 5 and (x + y) % 2):
                            edges.add(pair(x, y))
                edge = lambda x, y, edges=edges: pair(x, y) in edges
                for j in range(length):
                    # The partition identity also makes sense at unusable
                    # formal blocks; test those rather than discarding them.
                    assert direct_missing(z, r, j, d, edge) == claimed_missing(z, r, j, d, edge)
                    checked_missing += 1
    return {"root_words": words, "actual_old_direction_slots": usable_slots,
            "missing_edge_partitions": checked_missing,
            "b_histograms": {str(k): dict(sorted(v.items())) for k, v in hist.items()}}


class Interface:
    def __init__(self, old_length, adjacent_u_blocks, lengths):
        assert old_length in (3, 5, 7)
        assert lengths[0] == old_length + 1
        self.u = set(range(7))
        self.z = 10
        self.p = (11, 12)
        ordinary = list(range(13, 13 + old_length - 2))
        if adjacent_u_blocks == 2:
            r = (0, 1, 2) + tuple(ordinary)
        elif adjacent_u_blocks == 1:
            assert len(ordinary) >= 3
            r = (0, ordinary[0], 1, 2) + tuple(ordinary[1:])
        else:
            assert len(ordinary) >= 3
            r = (0, ordinary[0], 1, ordinary[1], 2) + tuple(ordinary[2:])
        next_id = 50
        evens = [r]
        for length in lengths[1:]:
            evens.append(tuple(range(next_id, next_id + length)))
            next_id += length
        self.evens = tuple(evens)
        self.ordinary = {self.z, *self.p, *ordinary}
        self.ordinary.update(x for c in self.evens[1:] for x in c)
        self.odds = tuple(tuple(range(10000 + 10 * i, 10005 + 10 * i)) for i in range(4))
        self.satellite_edges = set().union(*(cycle_edges(c) for c in self.odds))
        self.satellite_edges.update(pair(0, c[0]) for c in self.odds)
        self.d = ((3, 4), (5, 6), self.p)
        self.extra = set()
        self.a = adjacent_u_blocks
        for c in self.evens + self.odds:
            assert all(self.edge(c[i], c[(i + 1) % len(c)]) for i in range(len(c)))
        assert all(self.edge(*p) for p in self.d)

    def edge(self, x, y):
        if x == y:
            return False
        if pair(x, y) in self.extra:
            return True
        if x in self.ordinary and y in self.ordinary | self.u:
            return True
        if y in self.ordinary and x in self.u:
            return True
        if x in self.u and y in self.u:
            return (x - y) % 7 in (1, 6)
        return pair(x, y) in self.satellite_edges


def inverse_column(model, construct=True):
    ph = phi(model.evens)
    h = s0 = sk = sw = F(0)
    channels = []
    actual_rows = set()
    positive_other_k = positive_other_w = 0
    for index, r in enumerate(model.evens):
        w = F(1, 4 * (len(r) - 1)) / ph
        old_e = model.evens[:index] + model.evens[index + 1:]
        b = qualified = 0
        load = channel_sw = F(0)
        histogram = Counter()
        for j in range(len(r)):
            c = (model.z,) + inverse_path(r, j)
            if not model.edge(c[1], model.z) or not model.edge(c[-1], model.z):
                continue
            b += 1
            p = pair(r[j], r[(j + 1) % len(r)])
            m = model.d + (p,)
            circles = (c,) + model.odds
            k, parts = original_k(circles, m, old_e, model.edge)
            ww, degrees = full_w(circles, m, old_e, model.edge, construct)
            assert ww >= k
            assert direct_missing(model.z, r, j, model.d, model.edge) == claimed_missing(model.z, r, j, model.d, model.edge)
            positive_other_k += any(part[1] > 0 for part in parts[1:])
            positive_other_w += any(d > 0 for d in degrees[1:])
            if construct:
                outs, _ = operation_keys(circles, m, model.edge)
                assert (model.z, directed(r), matching(model.d)) in outs
            for old_direction in directions(c):
                identity = (tuple(sorted((old_direction,) + model.odds)),
                            matching(m), tuple(sorted(old_e)))
                assert identity not in actual_rows
                actual_rows.add(identity)
                if k >= 1:
                    qualified += 1
                    flow = w / ww
                    load += flow
                    channel_sw += w - flow
                    histogram[(parts[0][0], degrees[0], str(k), str(ww))] += 1
        channel_s0 = 2 * (len(r) - b) * w
        channel_sk = (2 * b - qualified) * w
        assert 2 * len(r) * w - load == channel_s0 + channel_sk + channel_sw
        h += load
        s0 += channel_s0
        sk += channel_sk
        sw += channel_sw
        channels.append({"length": len(r), "usable_directions": 2 * b,
                         "qualified_directions": qualified, "baseline": str(load),
                         "w": str(w), "S0": str(channel_s0), "SK": str(channel_sk),
                         "SW": str(channel_sw),
                         "qualified_r_D_K_W": [{"r": a, "D": b, "K": c, "W": d, "directions": n}
                              for (a, b, c, d), n in sorted(histogram.items())]})
    assert sum((2 * len(r) * F(1, 4 * (len(r) - 1)) / ph for r in model.evens), F(0)) == 1
    assert 1 - h == s0 + sk + sw
    assert h <= 1
    return {"Phi": str(ph), "H": str(h), "S0": str(s0), "SK": str(sk), "SW": str(sw),
            "all_actual_rows": len(actual_rows), "positive_other_K_blocks": positive_other_k,
            "positive_other_degree_blocks": positive_other_w, "channels": channels}


def pool_matching(v):
    path = tuple((v + i) % 7 for i in range(1, 7))
    return matching(tuple((path[i], path[i + 1]) for i in (0, 2, 4)))


def marked_scope(model):
    r = model.evens[0]
    all_candidates = set()
    marked = set()
    group_incidences = 0
    per_row = []
    for j in range(len(r)):
        c = (model.z,) + inverse_path(r, j)
        m = model.d + (pair(r[j], r[(j + 1) % len(r)]),)
        for old_c in directions(c):
            row = (old_c, matching(m))
            all_candidates.add(row)
            outs, _ = operation_keys((old_c,) + model.odds, m, model.edge)
            # Each qualifying target below reconstructs U from its root plus
            # ALL matching endpoints and the unique C7-v alternating matching.
            pools = [key for key in outs if key[0] in model.u and
                     key[2] == pool_matching(key[0]) and
                     not (set(key[1]) & model.u)]
            if pools:
                marked.add(row)
                groups = {key[1] for key in pools}
                group_incidences += len(groups)
                assert len(pools) == len(groups) == 4
                assert sum(x in model.u for p in m for x in p) == 6
                per_row.append({"old_U_root": next(x for x in old_c if x in model.u),
                                "pool_groups": len(groups), "pool_outputs": len(pools)})
    assert len(marked) == 2 * model.a
    return {"actual_candidate_directions": len(all_candidates),
            "distinct_marked_rows": len(marked), "row_group_incidences": group_incidences,
            "per_row": per_row}


def qualification_windows():
    fixtures = {
        3: {"lower": (4, 4, 4), "interior": (4, 10, 10, 10), "upper": (4, 4, 4, 4)},
        5: {"lower": (6, 4, 46, 46, 46), "interior": (6, 4, 4, 16, 16), "upper": (6, 4, 4, 4, 6)},
        7: {"lower": (8, 36, 36, 36, 36, 36), "interior": (8, 8, 8, 22, 22, 22), "upper": (8, 8, 8, 8, 8, 8)},
    }
    summaries = []
    lower_failure = None
    for old_length, levels in fixtures.items():
        for a in ((2,) if old_length == 3 else (0, 1, 2)):
            for level, lengths in levels.items():
                model = Interface(old_length, a, lengths)
                ph = phi(model.evens)
                if level == "lower":
                    assert ph == 4 - F(6, old_length)
                elif level == "upper":
                    assert ph == 4 - F(4, old_length)
                else:
                    assert 4 - F(6, old_length) < ph < 4 - F(4, old_length)
                result = inverse_column(model, construct=True)
                r = model.evens[0]
                k_qualified = Counter()
                for j in range(len(r)):
                    p = pair(r[j], r[(j + 1) % len(r)])
                    c = (model.z,) + inverse_path(r, j)
                    m = model.d + (p,)
                    kk = sum(x in model.u for x in p)
                    missing = direct_missing(model.z, r, j, model.d, model.edge)
                    assert missing >= (3 - kk) * (2 + kk)
                    kval, parts = original_k((c,) + model.odds, m, model.evens[1:], model.edge)
                    ww, degrees = full_w((c,) + model.odds, m, model.evens[1:], model.edge, True)
                    assert all(term == 0 for _, term in parts[1:])
                    assert degrees[1:] == [0, 0, 0, 0]
                    if kk == 2:
                        assert missing == 4
                        assert degrees[0] == 16 * old_length - 16
                        assert kval == ww == (4 - F(4, old_length)) / ph
                        assert (F(1, 4 * old_length) / ph) / ww == F(1, 16 * (old_length - 1))
                    if kval >= 1:
                        k_qualified[kk] += 2
                        if level == "lower" and kk != 2:
                            lower_failure = {"L": old_length, "a_star": a, "Phi": str(ph),
                                             "block": p, "k": kk, "r": missing, "K": str(kval)}
                if level != "lower":
                    assert result["channels"][0]["qualified_directions"] == 2 * a
                    assert not k_qualified[0] and not k_qualified[1]
                    w = F(result["channels"][0]["w"])
                    assert F(result["channels"][0]["SK"]) == 2 * (old_length + 1 - a) * w
                    assert F(result["channels"][0]["baseline"]) == F(a, 8 * (old_length - 1))
                    assert 2 * (old_length + 1 - a) * w > 2 * a * F(2, 7) * w
                scope = marked_scope(model)
                summaries.append({"L": old_length, "a_star": a, "level": level,
                                  "Phi": str(ph), "qualified_by_k": dict(k_qualified),
                                  "modified_channel": result["channels"][0], "scope": scope})
    assert lower_failure is not None, "Strict lower endpoint negative control did not fire."
    return {"actual_interface_targets": len(summaries), "targets": summaries,
            "strict_lower_endpoint_negative_control": lower_failure}


def omitted_channel_controls():
    model = Interface(5, 1, (6, 4, 4, 16, 16))  # actual Phi=3
    r = model.evens[0]
    selected = next(j for j in range(len(r))
                    if direct_missing(model.z, r, j, model.d, model.edge) == 6)
    c = (model.z,) + inverse_path(r, selected)
    m = model.d + (pair(r[selected], r[(selected + 1) % len(r)]),)
    baseline_k, base_parts = original_k((c,) + model.odds, m, model.evens[1:], model.edge)
    assert baseline_k == F(14, 15) < 1
    for x in model.odds[0]:
        for y in model.ordinary | model.u:
            model.extra.add(pair(x, y))
    changed_k, changed_parts = original_k((c,) + model.odds, m, model.evens[1:], model.edge)
    changed_w, changed_d = full_w((c,) + model.odds, m, model.evens[1:], model.edge, True)
    assert changed_k >= 1 and changed_parts[1][1] > 0
    complete = inverse_column(model, construct=True)
    assert complete["positive_other_K_blocks"] > 0
    assert complete["positive_other_degree_blocks"] > 0

    # K=0 on another channel does NOT imply degree=0 there.
    sparse = Interface(5, 1, (6, 4, 4, 4, 6))  # upper endpoint, Phi=16/5
    j = next(j for j in range(6) if all(x in sparse.u for x in
             (sparse.evens[0][j], sparse.evens[0][(j + 1) % 6])))
    cc = (sparse.z,) + inverse_path(sparse.evens[0], j)
    mm = sparse.d + (pair(sparse.evens[0][j], sparse.evens[0][(j + 1) % 6]),)
    s = sparse.odds[0]
    # Both links attach to endpoints of the SAME matching pair and to
    # vertices with a common cyclic neighbor, so there are actual outputs.
    sparse.extra.update((pair(s[1], 3), pair(s[3], 4)))
    kk, pp = original_k((cc,) + sparse.odds, mm, sparse.evens[1:], sparse.edge)
    ww, dd = full_w((cc,) + sparse.odds, mm, sparse.evens[1:], sparse.edge, True)
    assert pp[1][1] == 0 and dd[1] > 0
    assert kk == 1 and ww > 1

    # A full actual degree >=1 is not the original qualification gate.
    c5 = (0, 1, 2, 3, 4)
    mm2 = ((10, 11), (12, 13), (14, 15), (16, 17))
    edges = cycle_edges(c5) | {pair(*p) for p in mm2}
    edges.update(pair(x, y) for x in (0, 2) for p in mm2 for y in p)
    odd = tuple(tuple(range(100 + 10 * i, 105 + 10 * i)) for i in range(4))
    edges.update(set().union(*(cycle_edges(s) for s in odd)))
    edges.update(pair(0, s[0]) for s in odd)  # connected, with inactive satellites
    edge = lambda x, y: pair(x, y) in edges
    k2, _ = original_k((c5,) + odd, mm2, (), edge)
    w2, d2 = full_w((c5,) + odd, mm2, (), edge, True)
    assert k2 == 0 and w2 == F(4, 3) and d2 == [16, 0, 0, 0, 0]
    return {
        "positive_other_K": {"operated_only_K": str(baseline_k),
                             "full_K": str(changed_k), "full_W": str(changed_w),
                             "degrees": changed_d, "full_column_identity": complete},
        "zero_K_positive_degree": {"K": str(kk), "W": str(ww), "degrees": dd,
                                    "other_K": str(pp[1][1])},
        "degree_not_qualification": {"K": str(k2), "W": str(w2), "degrees": d2},
    }


class DenseColumn:
    def __init__(self, q, p_type):
        self.q = q
        self.u = set(range(7))
        blocks = [tuple(range(10 + i * q, 10 + (i + 1) * q)) for i in range(7)]
        self.marks = {b[0]: i for i, b in enumerate(blocks)}
        self.block = {x: i for i, b in enumerate(blocks) for x in b}
        self.ports = {x for b in blocks for x in b[1:8]}
        self.ordinary = set(self.block) - set(self.marks)
        nonports = [b[8:] for b in blocks]
        self.z = nonports[0][0]
        if p_type == "within_block":
            p = (nonports[1][0], nonports[1][1])
        elif p_type == "across_blocks":
            p = (nonports[1][0], nonports[2][0])
        elif p_type == "ports":
            p = (blocks[1][3], blocks[2][3])
        else:
            raise ValueError(p_type)
        o1, o2, o3 = nonports[0][1:4]
        r = (o2, o3, 0, o1, 3, 4)
        self.d = ((1, 2), (5, 6), pair(*p))
        used = {self.z, o1, o2, o3, *p}
        reserved = {x for b in blocks for x in (b[1], b[2])}
        donor_vertices = sorted(self.ordinary - used - reserved)[:152]
        assert len(donor_vertices) == 152
        used.update(donor_vertices)
        donors = tuple(tuple(donor_vertices[38 * i:38 * (i + 1)]) for i in range(4))
        giant = tuple(x for b in blocks for x in (b[1], b[0], b[2]))
        giant += tuple(sorted(self.ordinary - used - reserved))
        self.evens = (r,) + donors + (giant,)
        self.odds = tuple(tuple(range(10000 + 10 * i, 10005 + 10 * i)) for i in range(4))
        self.satellite_edges = set().union(*(cycle_edges(c) for c in self.odds))
        self.satellite_edges.update(pair(0, c[0]) for c in self.odds)
        all_vertices = {self.z} | {x for c in self.evens + self.odds for x in c} | {x for p in self.d for x in p}
        assert len(all_vertices) == 7 * q + 27
        assert sum(len(c) for c in self.evens) == 7 * q
        assert len(giant) == 7 * q - 158
        for c in self.evens + self.odds:
            assert all(self.edge(c[i], c[(i + 1) % len(c)]) for i in range(len(c)))
        assert all(self.edge(*p) for p in self.d)

    def edge(self, x, y):
        if x == y:
            return False
        if x in self.ordinary and y in self.ordinary:
            return True
        if (x in self.u and y in self.ordinary) or (y in self.u and x in self.ordinary):
            return True
        if x in self.u and y in self.u:
            return (x - y) % 7 in (1, 6)
        if x in self.marks:
            return y in self.ports or (y in self.ordinary and self.block[y] == self.marks[x]) or y == self.marks[x]
        if y in self.marks:
            return self.edge(y, x)
        return pair(x, y) in self.satellite_edges


def dense_certificates():
    cases = []
    for p_type in ("within_block", "across_blocks", "ports"):
        model = DenseColumn(100, p_type)
        result = inverse_column(model, construct=False)
        ph = phi(model.evens)
        assert ph == F(1167, 370) + F(1, 2 * (7 * 100 - 159))
        assert F(14, 5) < ph < F(16, 5)
        small = result["channels"][0]
        w6 = F(small["w"])
        assert small["usable_directions"] == 12
        assert small["qualified_directions"] == 2
        assert small["baseline"] == "1/32"
        assert F(small["S0"]) == 0 and F(small["SK"]) == 10 * w6
        assert all(c["qualified_directions"] == c["usable_directions"] == 76 for c in result["channels"][1:5])
        donor = result["channels"][1]
        w38 = F(donor["w"])
        assert donor["qualified_r_D_K_W"] == [{"r": 0, "D": 592, "K": str(4 / ph), "W": str(4 / ph), "directions": 76}]
        assert w38 / w6 == F(5, 37)
        assert w38 - F(1, 592) > w38 / 5 == w6 / 37
        # Construct all 22 real donor identities. Check both old directions,
        # and explicitly construct their complete 592-output actual rows.
        r = model.evens[1]
        assigned = [set(), set()]
        for j in range(11):
            c = (model.z,) + inverse_path(r, j)
            mm = model.d + (pair(r[j], r[(j + 1) % len(r)]),)
            for direction, old_c in enumerate(directions(c)):
                identity = (old_c, matching(mm))
                assigned[direction].add(identity)
                outs, deg = operation_keys((old_c,) + model.odds, mm, model.edge)
                assert deg == [592, 0, 0, 0, 0]
                assert (model.z, directed(r), matching(model.d)) in outs
        assert len(assigned[0]) == len(assigned[1]) == 11
        assert assigned[0].isdisjoint(assigned[1])
        budget = 11 * (w38 - F(1, 592))
        assert budget > F(11, 37) * w6 > F(2, 7) * w6
        assert F(11, 37) - F(2, 7) == F(3, 259)
        increment = 2 * F(2, 7) * w6
        # Either one reserve separately pays BOTH marked edges while the
        # entire computed six-channel baseline is retained.
        assert increment < F(small["SK"])
        assert increment < 2 * budget
        assert F(result["H"]) + increment <= 1
        cases.append({"p_type": p_type, "q": 100, "column": result,
                      "donor_identities": 22, "budget_per_marked_direction": str(budget),
                      "increment_per_marked_direction": str(F(2, 7) * w6),
                      "all_baselines_plus_two_increments": str(F(result["H"]) + increment)})

    # Exact parameter boundary controls are arithmetic, not graph tests.
    parameter = []
    for q in (28, 100, 102, 1000000):
        n = 7 * q - 158
        ph = F(1167, 370) + F(1, 2 * (n - 1))
        assert F(14, 5) < ph < F(16, 5)
        parameter.append({"q": q, "N": n, "Phi": str(ph)})

    # A marked p is outside the stated certificate: it really destroys r=0.
    model = DenseColumn(100, "ports")
    foreign_mark = next(y for y, i in model.marks.items() if i == 6)
    p0 = model.d[-1][0]
    marked_d = model.d[:-1] + (pair(p0, foreign_mark),)
    assert model.edge(p0, foreign_mark)
    r = model.evens[1]
    marked_r = direct_missing(model.z, r, 0, marked_d, model.edge)
    assert marked_r > 0
    return {"actual_dense_columns": cases, "parameter_arithmetic": parameter,
            "marked_p_negative_control_missing_count": marked_r}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--results", required=True)
    args = parser.parse_args()
    input_hashes = {p: sha256((ROOT / p).read_bytes()).hexdigest() for p in INPUTS}
    for p, expected in EXPECTED.items():
        assert input_hashes[p] == expected, (p, input_hashes[p], expected)
    result = {"scope": "Fresh independent finite exact interface/actual-column checks; not an all-parameter proof.",
              "input_sha256": input_hashes}
    tests = (("root_words_and_missing", root_words_and_missing),
             ("qualification_windows", qualification_windows),
             ("omitted_channel_controls", omitted_channel_controls),
             ("dense_certificates", dense_certificates))
    for name, test in tests:
        result[name] = test()
        print("PASS", name, flush=True)
    result["status"] = "PASS"
    Path(args.results).write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print("Finite checks complete; analytic review and frozen-main integration are separate.", flush=True)


if __name__ == "__main__":
    main()
