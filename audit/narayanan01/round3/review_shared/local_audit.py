#!/usr/bin/env python3
"""Independent targeted checks of the supplied joint Hall proof.

No author code is imported. This is a fixed-local-candidate audit, plus the
specifically requested C9 instance; it is not a search over graph families.
All directed cycles are identified only under rotation, never reversal.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPECTED_DRAFT_SHA256 = "e806dab514c29a2f41ae6cbe27b953e37d9a42e57e00b92faf6d5d55afc8b06f"
REVISED_DRAFT_SHA256 = "48e16b14c1ad97263cc5407b7d57c4396481cdb32b966bb580ae369500c88a40"


def edge(a, b):
    return tuple(sorted((a, b)))


def canon_cycle(c):
    c = tuple(c)
    p = c.index(min(c))
    return c[p:] + c[:p]


def cycle_edges(c):
    return frozenset(edge(c[i], c[(i + 1) % len(c)]) for i in range(len(c)))


def canon_matching(m):
    return tuple(sorted(edge(*e) for e in m))


def cycles_on(vertices):
    v = tuple(sorted(vertices))
    for p in permutations(v[1:]):
        yield (v[0],) + p


def matchings(vertices):
    v = tuple(sorted(vertices))
    if not v:
        yield ()
        return
    a = v[0]
    for i in range(1, len(v)):
        b = v[i]
        rest = v[1:i] + v[i + 1:]
        for tail in matchings(rest):
            yield canon_matching(((a, b),) + tail)


def merge_cycles(e, f):
    for c in cycles_on(e + f):
        ce = cycle_edges(c)
        if edge(*e) in ce and edge(*f) in ce:
            yield c


def target(v, c, m):
    return (v, canon_cycle(c) if c else (), canon_matching(m))


def target_edges(t):
    _, c, m = t
    return (cycle_edges(c) if c else frozenset()) | frozenset(m)


def legal(t, missing):
    return not (target_edges(t) & missing)


def raw_s3(s):
    q, m = s
    out = []
    for v in q:
        e = tuple(x for x in q if x != v)
        for f in m:
            for c in merge_cycles(e, f):
                out.append(target(v, c, tuple(x for x in m if x != f)))
    return out


def raw_s5(s, relation):
    q, m = s
    out = []
    for i, v in enumerate(q):
        p = tuple(q[(i + j) % 5] for j in range(1, 5))
        a, b = edge(*p[:2]), edge(*p[2:])
        if relation == "D":
            out.append(target(v, p, m))
        elif relation == "T2":
            out.append(target(v, (), m + (a, b)))
        elif relation == "L":
            for c in merge_cycles(a, b):
                out.append(target(v, c, m))
        elif relation == "E":
            for e, h in ((a, b), (b, a)):
                for f in m:
                    for c in merge_cycles(e, f):
                        out.append(target(v, c, tuple(x for x in m if x != f) + (h,)))
        else:
            raise ValueError(relation)
    return out


def sources(n, length, missing=frozenset()):
    vertices = tuple(range(n))
    for qv in combinations(vertices, length):
        rest = tuple(v for v in vertices if v not in qv)
        valid_m = [m for m in matchings(rest) if not (frozenset(m) & missing)]
        for c in cycles_on(qv):
            if cycle_edges(c) & missing:
                continue
            for m in valid_m:
                yield (c, m)


def targets4(n, missing=frozenset()):
    vertices = tuple(range(n))
    for v in vertices:
        rest = tuple(x for x in vertices if x != v)
        for qv in combinations(rest, 4):
            leftover = tuple(x for x in rest if x not in qv)
            valid_m = [m for m in matchings(leftover) if not (frozenset(m) & missing)]
            for c in cycles_on(qv):
                if cycle_edges(c) & missing:
                    continue
                for m in valid_m:
                    yield target(v, c, m)


def emit(label, value):
    print(f"{label}: {json.dumps(value, ensure_ascii=False, sort_keys=True)}", flush=True)


def assert_equal(actual, expected, label):
    emit(label, {"observed": actual, "expected": expected})
    assert actual == expected, (label, actual, expected)


def verify_handoffs():
    drafts = ROOT.parent / "cycle_competition"
    artifacts = (
        (drafts / "joint_hall_switching_initial_e806dab5.md", EXPECTED_DRAFT_SHA256),
        (drafts / "joint_hall_switching.md", REVISED_DRAFT_SHA256),
    )
    for path, expected in artifacts:
        observed = hashlib.sha256(path.read_bytes()).hexdigest()
        assert_equal(observed, expected, f"SHA256 {path.name}")


def check_local_candidate_counts():
    # One fixed n=7 complete-graph source of each type.
    s3 = ((0, 1, 2), ((3, 4), (5, 6)))
    s5 = ((0, 1, 2, 3, 4), ((5, 6),))
    r3 = raw_s3(s3)
    r5 = {name: raw_s5(s5, name) for name in ("D", "E", "L", "T2")}
    assert_equal([len(r3), len(set(r3))], [24, 24], "S3 raw/distinct targets")
    for name, expected in (("D", 5), ("E", 40), ("L", 20), ("T2", 5)):
        assert_equal([len(r5[name]), len(set(r5[name]))], [expected, expected], f"S5 {name} raw/distinct targets")
    assert_equal(len(set(r5["D"]) & set(r5["E"])), 0, "D/E same-source overlap")
    assert_equal(len(set(r5["L"]) & set(r5["E"])), 0, "L/E same-source overlap")

    cross3 = [edge(u, w) for u in range(3) for w in range(3, 7)]
    cross5 = [edge(u, w) for u in range(5) for w in range(5, 7)]
    chords5 = [e for e in combinations(range(5), 2) if e not in cycle_edges(s5[0])]
    losses3 = {str(e): sum(e in target_edges(t) for t in r3) for e in cross3}
    lossesE = {str(e): sum(e in target_edges(t) for t in r5["E"]) for e in cross5}
    lossesD = {str(e): sum(e in target_edges(t) for t in r5["D"]) for e in chords5}
    lossesL = {str(e): sum(e in target_edges(t) for t in r5["L"]) for e in chords5}
    emit("S3 single cross-edge deletion losses", losses3)
    emit("E single cross-edge deletion losses", lossesE)
    emit("D single chord deletion losses", lossesD)
    emit("L single chord deletion losses", lossesL)
    assert set(losses3.values()) == {4}
    assert set(lossesE.values()) == {8}
    assert set(lossesD.values()) == {1}
    assert set(lossesL.values()) == {6}

    # Three deliberately overlapping defect patterns exercise union bounds.
    patterns = [
        {(0, 2), (0, 3), (0, 5), (0, 6)},
        set(chords5),
        {(0, 5), (1, 5), (2, 5), (0, 6), (1, 6), (4, 6)},
    ]
    observations = []
    for missing in patterns:
        m_q = len(set(chords5) & missing)
        m_out = len(set(cross5) & missing)
        degree = Counter(x for e in missing for x in e)
        delta = max(degree.values(), default=0)
        d = sum(legal(t, missing) for t in r5["D"])
        e = sum(legal(t, missing) for t in r5["E"])
        l = sum(legal(t, missing) for t in r5["L"])
        weighted = 16 * d + e
        union_bound = 120 - 8 * (2 * m_q + m_out)
        observations.append({"missing": sorted(missing), "m_Q": m_q, "m_out": m_out,
                             "Delta": delta, "D": d, "E": e, "L": l,
                             "weighted_degree": weighted, "union_bound": union_bound,
                             "degree_budget": 2 * m_q + m_out, "5Delta": 5 * delta})
        assert d == 5 - m_q
        assert e >= 40 - 8 * m_out
        assert l >= 20 - 6 * m_q
        assert weighted >= union_bound >= 40 * (3 - delta)
    emit("overlapping missing-edge patterns", observations)


def check_fixed_target_inverse():
    # Count actual distinct source neighbors of one fixed target, by forward
    # generation from all eligible sources on these seven labelled vertices.
    t4 = target(0, (1, 2, 3, 4), ((5, 6),))
    t2 = target(0, (), ((1, 2), (3, 4), (5, 6)))
    inv3 = {s for s in sources(7, 3) if t4 in set(raw_s3(s))}
    inv5 = {}
    for relation in ("D", "E", "L", "T2"):
        sought = t2 if relation == "T2" else t4
        inv5[relation] = {s for s in sources(7, 5) if sought in set(raw_s5(s, relation))}
    assert_equal(len(inv3), 8, "fixed T4 distinct S3 inverse degree")
    for name, expected in (("D", 4), ("E", 32), ("L", 16), ("T2", 24)):
        assert_equal(len(inv5[name]), expected, f"fixed target distinct {name} inverse degree")
    assert_equal(len(inv5["D"] & inv5["E"]), 0, "fixed T4 D/E source overlap")
    assert_equal(16 * len(inv5["D"]) + len(inv5["E"]), 96, "fixed T4 weighted S5 column load before normalization")
    emit("D inverse directed cycles", sorted(s[0] for s in inv5["D"]))


def check_threshold_algebra():
    # Exact rational spot checks at the neighboring integer threshold points;
    # monotonicity itself is assessed in the written mathematical review.
    main = []
    baseline = []
    for delta in (0, 1, 2, 7):
        threshold = 5 if delta == 0 else 5 * delta + 4
        vals = []
        for k in (threshold - 1, threshold):
            load = Fraction(2, 3 * (k - 1 - delta)) + Fraction(4 * k, 5 * (k - delta))
            vals.append({"k": k, "load": str(load), "satisfies": load <= 1})
        assert [x["satisfies"] for x in vals] == [False, True]
        main.append({"Delta": delta, "points": vals})
        bt = 5 * delta + 5
        vals = []
        for k in (bt - 1, bt):
            load = Fraction(2, 3 * (k - 1 - delta)) + Fraction(4 * (2 * k - 3), 5 * (2 * k - 3 - 2 * delta))
            vals.append({"k": k, "load": str(load), "satisfies": load <= 1})
        assert [x["satisfies"] for x in vals] == [False, True]
        baseline.append({"Delta": delta, "points": vals})
    emit("joint Hall exact threshold spot checks", main)
    emit("unweighted baseline exact threshold spot checks", baseline)
    small = []
    for k in (2, 3, 4):
        beta = Fraction(5, 4 * k * (k - 1))
        base = Fraction(2, 3 * (k - 1)) + Fraction(4, 5)
        widened = Fraction(2, 3 * (k - 1)) + Fraction(4, 5) * (1 - beta)
        small.append({"k": k, "T4_only_source_ratio": str(base), "beta": str(beta), "T4_load_after_T2_split": str(widened)})
        assert 0 < beta < 1 and widened < 1 < base
    assert_equal([x["T4_only_source_ratio"] for x in small], ["22/15", "17/15", "46/45"], "complete F small capacity ratios")
    emit("Delta zero T2 split", small)


def check_c9():
    # One user-named instance, G=C9, F=complement; no graph-order sweep.
    n = 9
    missing = cycle_edges(tuple(range(n)))
    s3 = set(sources(n, 3, missing))
    s5 = set(sources(n, 5, missing))
    t4 = set(targets4(n, missing))
    t2 = {target(v, (), m)
          for v in range(n)
          for m in matchings(tuple(x for x in range(n) if x != v))
          if not (frozenset(m) & missing)}
    values = {"G": "C9", "n": 9, "k": 4, "Delta": 2,
              "S3": len(s3), "S5": len(s5), "S3_plus_S5": len(s3) + len(s5),
              "T4": len(t4), "T2": len(t2)}
    emit("user-named C9 capacity instance", values)
    assert_equal([len(s3), len(t2)], [462, 324], "user C9 462/324 belongs to S3/T2")


def check_bridge_scope_correction():
    f = set(combinations(range(4), 2)) | set(combinations(range(4, 7), 2)) | {(3, 4)}
    missing = frozenset(set(combinations(range(7), 2)) - f)
    delta = max(sum(v in e for e in missing) for v in range(7))
    double_transpositions = list(matchings(range(4)))
    four_cycles = list(cycles_on(range(4)))
    s3_inputs = [((4, 5, 6), m) for m in double_transpositions]
    actual_degrees = [sum(legal(t, missing) for t in raw_s3(s)) for s in s3_inputs]
    assert_equal([len(four_cycles), len(double_transpositions)], [6, 3], "K4 even covers by cycle type")
    assert_equal([delta, actual_degrees], [4, [0, 0, 0]], "bridge graph S3 inputs and actual forward degrees")


if __name__ == "__main__":
    verify_handoffs()
    emit("review_scope", {"draft_sha256_at_handoff": EXPECTED_DRAFT_SHA256,
                          "revised_draft_sha256_at_handoff": REVISED_DRAFT_SHA256,
                          "independent_code": True, "author_tests_used": False,
                          "graph_family_sweep": False})
    check_local_candidate_counts()
    check_fixed_target_inverse()
    check_threshold_algebra()
    check_c9()
    check_bridge_scope_correction()
    emit("completion", "All stated targeted assertions completed; see observed values above.")
