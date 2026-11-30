#!/usr/bin/env python3
"""Independent unbounded affine verification of the v4 eighteen-child reduction.

No SG recursion or parameter scanning. The only variable central value is
d=5+2h with h universally nonnegative; n=4+2k is an opaque tail block in the
prefix table. All old text is fetched from one pinned Git commit.
"""
from __future__ import annotations
import argparse
import ast
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import subprocess

COMMIT = "ab45922aec042178ac06f29c9feb0e1c6838ca04"
REDUCTION_DRAFT_SHA = "474d8003a19084a4c085280eeb2a7c15a882de5525234118b949fdca4be00ace"
DC_DRAFT_SHA = "182a26140078df35ba7648e0c8328ac866fd55532a2ba1ae1cfa61c715c54753"
Z_SHA = "123ec6148083ada4af4b1b15d160027b31175b3b7eeca7fcdd7c4456d9e55a96"
REDUCTION_FINAL_SHA = "813a86f610cd37b8ef7ecb968beb4ba39832e982ebba06f8c17486bf4453d6fd"
DC_FINAL_SHA = "e9971dfa4d6a519c3337f92ab5ca858f82d3c5a66ef0d40566271a808ce27ccf"
SOURCES = {
    "CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md": "9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415",
    "CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md": "8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1",
    "CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md": "2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e",
    "CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md": "ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9",
    "CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md": "4d5c87a883f4c8adb4708cb36489ce093af4ed2e83cbce2b89857a63be6db3d1",
    "CRIM4_Q_FIRST_LEFT_MERGE.md": "8b5e83a54f9a343a70f56cdedcabc22eb7d27a097023e1c886658c52ea764617",
    "crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
}


def need(test, message):
    if not test:
        raise AssertionError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


@dataclass(frozen=True)
class Lin:
    c: int
    h: int = 0

    def __add__(self, other):
        other = li(other)
        return Lin(self.c + other.c, self.h + other.h)

    __radd__ = __add__

    def __sub__(self, other):
        other = li(other)
        return Lin(self.c - other.c, self.h - other.h)

    def __str__(self):
        return str(self.c) if not self.h else f"{self.c}+{self.h}h"

    def ge(self, minimum=0):
        return self.c >= minimum and self.h >= 0

    def parity(self, residue):
        return self.c % 2 == residue and self.h % 2 == 0


def li(x):
    return x if isinstance(x, Lin) else Lin(x)


def vec(xs):
    return tuple(li(x) for x in xs)


def show(t):
    return [str(x) for x in t]


def dec(t, i):
    need(t[i].ge(1), "decrement is not uniformly legal")
    result = list(t)
    result[i] = result[i] - 1
    while result and result[0] == Lin(0):
        result.pop(0)
    return tuple(result)


def merge(t, i):
    need(i + 1 < len(t), "merge lacks adjacent coordinate")
    return t[:i] + (t[i] + t[i+1],) + t[i+2:]


def options(t):
    return [(f"D{i+1}", dec(t, i)) for i, x in enumerate(t) if x.ge(1)] + [(f"M{i+1},{i+2}", merge(t, i)) for i in range(len(t)-1)] + [("Delete final 1", t[:-1])]


def collision_witness(a, b):
    """Solve ALL affine coordinate equalities exactly, no h samples."""
    if len(a) != len(b):
        return {"distinct_reason": "different lengths", "lengths": [len(a), len(b)]}
    forced = None
    for i, (x, y) in enumerate(zip(a, b)):
        eq = x - y
        if eq.h == 0:
            if eq.c:
                return {"distinct_reason": "unequal constants at one coordinate", "coordinate": i+1, "difference": str(eq)}
        else:
            root = Fraction(-eq.c, eq.h)
            if root < 0 or root.denominator != 1:
                return {"distinct_reason": "coordinate equality forces h outside N0", "coordinate": i+1, "forced_h": str(root)}
            if forced is not None and forced != root:
                return {"distinct_reason": "coordinate equalities force incompatible h", "forced_h": [str(forced), str(root)]}
            forced = root
    raise AssertionError(f"potential collision for nonnegative integer h={forced}: {show(a)}, {show(b)}")


def run(trans, state, w):
    for ch in w:
        state = trans[state][ch == "N"]
    return state


def const_word(t):
    need(all(x.h == 0 for x in t), "word is not constant")
    return "".join("E" * x.c + "N" for x in t)


def dfa_affine_tuple(trans, t):
    states, loops = {0}, []
    for x in t:
        need(x.ge() and x.h in (0, 2), "DFA only uses constant or even repeated central E-run")
        states = {run(trans, s, "E" * x.c) for s in states}
        if x.h:
            seen, todo, edges = set(states), list(states), []
            while todo:
                s = todo.pop()
                out = run(trans, s, "EE")
                edges.append([s, out])
                if out not in seen:
                    seen.add(out)
                    todo.append(out)
            states = seen
            loops.append(sorted(edges))
        states = {run(trans, s, "N") for s in states}
    return sorted(states), loops


def verify_new(path, expected_draft, expected_final, draft_status):
    data = path.read_bytes()
    current_sha = sha(data)
    if expected_final:
        need(current_sha == expected_final, f"final hash mismatch: {path}")
    else:
        need(current_sha == expected_draft, f"draft hash mismatch: {path}")
    lines = data.splitlines(keepends=True)
    indices = [i for i, s in enumerate(lines) if s.startswith(b"**Status:**")]
    need(len(indices) == 1, "one Status line expected")
    lines[indices[0]] = draft_status.encode() + b"\n"
    need(sha(b"".join(lines)) == expected_draft, "non-Status mathematical change detected")
    return {"path_at_execution": str(path), "sha256": current_sha, "draft_sha256": expected_draft, "delta": "none or exact one Status line"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument("--reduction", type=Path)
    parser.add_argument("--dc", type=Path)
    parser.add_argument("--z", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.reduction = args.reduction or args.repo / "research/CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md"
    args.dc = args.dc or args.repo / "research/CRIM4_Q_DC_PREFIX_X_STRIPS.md"
    args.z = args.z or args.repo / "research/CRIM4_Q_FOUR_LEFT_TWO_GAPS.md"
    source_data, source_manifest = {}, []
    for name, expected in SOURCES.items():
        rp = "research/" + name
        data = subprocess.check_output(["git", "show", COMMIT + ":" + rp], cwd=args.repo)
        need(sha(data) == expected, f"old blob SHA mismatch: {name}")
        source_data[name] = data.decode()
        blob = subprocess.check_output(["git", "rev-parse", COMMIT + ":" + rp], cwd=args.repo, text=True).strip()
        source_manifest.append({"path": rp, "git_blob": blob, "sha256": expected})
    z_data = args.z.read_bytes()
    need(sha(z_data) == Z_SHA, "new Z final SHA mismatch")
    inputs = [
        verify_new(args.reduction, REDUCTION_DRAFT_SHA, REDUCTION_FINAL_SHA, "**Status:** symbolic reduction draft for independent review; the full X_d(4,4) value remains open."),
        verify_new(args.dc, DC_DRAFT_SHA, DC_FINAL_SHA, "**Status:** symbolic proof draft for independent review."),
        {"path_at_execution": str(args.z), "sha256": Z_SHA},
    ]
    transitions = None
    accepting = {0, 1, 2, 4, 10, 14, 16}
    for node in ast.parse(source_data["crim4_family_automaton_check.py"]).body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "TRANSITIONS" for t in node.targets):
            transitions = ast.literal_eval(node.value)
    need(transitions is not None and len(transitions) == 17, "static DFA missing")
    d = Lin(5, 2)
    # Prefix moves preserve the opaque entire n=4+2k tail, k>=0.
    n_as_function_of_k = Lin(4, 2)
    need(n_as_function_of_k.ge(4) and n_as_function_of_k.parity(0), "opaque tail outside even n>=4")
    need((n_as_function_of_k + 3).parity(1), "general E1 child outer total not odd")
    head = vec([1, 1, 1, 1, d])
    prefix_rows = []
    prefix_targets = [vec([1,1,d]), vec([1,1,d]), vec([1,1,0,0,d]), vec([1,1,0,0,d]), vec([3,1,d]), vec([3,1,d]), vec([1,1,d+2]), vec([1,1,d+2])]
    first_children = [dec(head, i) for i in range(4)] + [merge(head, i) for i in range(4)]
    second_ops = [(dec,0),(dec,0),(dec,3),(dec,2),(merge,0),(merge,0),(merge,2),(merge,2)]
    for i, (child, (operation, coordinate), target) in enumerate(zip(first_children, second_ops, prefix_targets)):
        actual = operation(child, coordinate)
        need(actual == target, f"prefix reply mismatch row {i+1}")
        need(actual[-1].ge(5) and actual[-1].parity(1), "prefix target central parameter outside odd d>=5")
        prefix_rows.append({"row": i+1, "first_letter": ("E"+str(i+1)) if i<4 else ("N"+str(i-3)), "child_head": show(child), "second_operation": operation.__name__, "second_coordinate": coordinate+1, "target_head": show(actual), "tail": "1^(4+2k), k>=0, unchanged on both moves", "classification": "new C strip, SG2" if i in (2,3) else "candidate R strip, UNPROVED" if i in (4,5) else "old S2 strip, SG2", "target_central_domain": "odd >=5"})
    need(sum("UNPROVED" not in r["classification"] for r in prefix_rows) == 6, "prefix closed count")
    source = vec([1,1,1,1,d,1,1,1,1])
    generated = options(source)
    expected = [
        vec([1,1,1,d,1,1,1,1]), vec([1,0,1,1,d,1,1,1,1]), vec([1,1,0,1,d,1,1,1,1]), vec([1,1,1,0,d,1,1,1,1]),
        vec([1,1,1,1,d-1,1,1,1,1]), vec([1,1,1,1,d,0,1,1,1]), vec([1,1,1,1,d,1,0,1,1]), vec([1,1,1,1,d,1,1,0,1]), vec([1,1,1,1,d,1,1,1,0]),
        vec([2,1,1,d,1,1,1,1]), vec([1,2,1,d,1,1,1,1]), vec([1,1,2,d,1,1,1,1]), vec([1,1,1,d+1,1,1,1,1]), vec([1,1,1,1,d+1,1,1,1]),
        vec([1,1,1,1,d,2,1,1]), vec([1,1,1,1,d,1,2,1]), vec([1,1,1,1,d,1,1,2]), vec([1,1,1,1,d,1,1,1]),
    ]
    need([t for _,t in generated] == expected, "eighteen-row table differs from independent generator")
    distinctness = []
    for (i, a), (j, b) in itertools.combinations(enumerate(expected, 1), 2):
        distinctness.append({"rows": [i,j], **collision_witness(a,b)})
    need(len(distinctness) == 153, "all unordered pairs must be checked")
    # Every value-two target below is an explicitly named old or independent new contract.
    reply_map = {
        2: (dec,0,vec([1,1,d,1,1,1,1]),"old S2 X_d(2,4)=2","old"),
        3: (dec,3,vec([1,1,0,0,d,1,1,1,1]),"new C X strip, odd d>=5,n=4","C"),
        4: (dec,2,vec([1,1,0,0,d,1,1,1,1]),"new C X strip, odd d>=5,n=4","C"),
        6: (dec,7,vec([1,1,1,1,d,0,1,0,1]),"new A Z_d(0,1)=2","Z"),
        7: (dec,7,vec([1,1,1,1,d,1,0,0,1]),"old A F_(d,2)(1)=2","old"),
        8: (dec,4,vec([1,1,1,1,d-1,1,1,0,1]),"old A F_(d-1,1)(2)=2","old"),
        10: (merge,0,vec([3,1,d,1,1,1,1]),"candidate R X strip; value 2 unproved","unresolved"),
        11: (merge,0,vec([3,1,d,1,1,1,1]),"candidate R X strip; value 2 unproved","unresolved"),
        12: (merge,2,vec([1,1,d+2,1,1,1,1]),"old S2 X_(d+2)(2,4)=2","old"),
        13: (merge,2,vec([1,1,d+2,1,1,1,1]),"old S2 X_(d+2)(2,4)=2","old"),
        15: (dec,6,vec([1,1,1,1,d,2,0,1]),"candidate A J_d(0,0); value 2 unproved","unresolved"),
        16: (dec,4,vec([1,1,1,1,d-1,1,2,1]),"candidate A E_(d-1)(1); value 2 unproved","unresolved"),
    }
    rows = []
    for number, (move, child) in enumerate(generated,1):
        row = {"row": number, "move": move, "child": show(child)}
        if number in (1,18):
            states, loops = dfa_affine_tuple(transitions, child)
            need(set(states) <= accepting, "asserted P witness rejected")
            row.update({"classification": "SG0", "origin": "old", "contract": "odd d>=5; outer total 7 odd", "DFA_states": states, "EE_closure_edges": loops})
        elif number == 9:
            row.update({"classification": "SG1", "origin": "old", "contract": "Old OAE-prefix terminal-zero lift, d odd>=3, n=3 odd>=1"})
        elif number in (5,14):
            c, b = (d-1,4) if number == 5 else (d+1,3)
            need(c.ge(4) and c.parity(0) and b>=1,"Closure exclusion outside its domain")
            row.update({"classification": "SG!=2", "origin": "old", "contract": f"Closure X_c(4,b)!=2, c={c} even>=4,b={b}>=1"})
        elif number == 17:
            target=child[:-1]
            need(target==vec([1,1,1,1,d,1,1]),"last-2 deletion target mismatch")
            row.update({"classification":"SG!=2","origin":"old","reply":"delete final 2","target":show(target),"contract":"old X_d(4,2)=2, odd d>=5"})
        else:
            operation, coordinate, target, contract, origin = reply_map[number]
            actual = operation(child,coordinate)
            need(actual==target,f"row {number} reply target differs")
            need(d.ge(5) and d.parity(1),"Z/C/S2 central domain")
            if number in (8,16):
                need((d-1).ge(4) and (d-1).parity(0),"even center domain")
            if number in (12,13):
                need((d+2).ge(5) and (d+2).parity(1),"S2 spill domain")
            row.update({"classification":"UNRESOLVED" if origin=="unresolved" else "SG!=2","origin":origin,"reply":operation.__name__,"reply_coordinate":coordinate+1,"target":show(actual),"contract":contract,"single_reply_legal":True})
        rows.append(row)
    counts = {key:sum(r["origin"]==key for r in rows) for key in ("old","Z","C","unresolved")}
    need(counts=={"old":11,"Z":1,"C":2,"unresolved":4},"progress attribution wrong")
    unresolved = [r["move"] for r in rows if r["classification"]=="UNRESOLVED"]
    need(unresolved==["M1,2","M2,3","M6,7","M7,8"],"wrong remaining four")
    need(any(r["classification"]=="SG0" for r in rows) and any(r["classification"]=="SG1" for r in rows),"mex iff lacks zero/one witnesses")
    # Check the explicit small-n warning against a fixed old statement.
    need("C meld(d,1,1)!=2" in source_data["CRIM4_Q_FIRST_LEFT_MERGE.md"], "old n=2 failure statement missing")
    result = {
        "verdict":"PASS as an exact symbolic reduction, conditional on the new C theorem as a separately verified input",
        "fixed_checkpoint":COMMIT,"fixed_source_hashes":source_manifest,"new_inputs":inputs,
        "universal_parameters":{"d":"5+2h, h an arbitrary nonnegative integer","n_in_prefix_table":"4+2k, k an arbitrary nonnegative integer","n_in_eighteen_child_table":4},
        "prefix_rows":prefix_rows,"eighteen_rows":rows,"pairwise_distinctness":distinctness,
        "progress_counts":counts,"closed_children":14,"unresolved_children":unresolved,
        "mex_equivalence":"for every odd d>=5, X_d(4,4)=2 iff these exact four children all have SG different from 2",
        "candidate_target_values":"R X, A J, A E are not assigned; their value-two assertions are merely sufficient routes",
        "old_n2_boundary":"C meld(d,1,1)!=2 imported from First-left-merge Section 5, not contradicted by new C n>=4 theorem",
        "dependency_graph":[["old inputs","old eleven exclusions"],["fixed old inputs + new Z","new D/C strip"],["new Z independent theorem","D6"],["new C independent strip","D3,D4"],["fourteen exclusions + four unresolved","exact conditional mex reduction"]],
        "methods":{"SG_recursion":False,"parameter_sampling":False,"old_test_execution":False,"author_or_reviewer_checker":False,"affine_identity_checks":True,"finite_DFA_closure":True},
        "findings":{"P0":[],"P1":[],"P2":[]},
    }
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps({"verdict":result["verdict"],"symbolic_children":len(rows),"pairwise_distinctness_proofs":len(distinctness),"prefix_reply_rows":len(prefix_rows),"progress_counts":counts,"unresolved":unresolved,"observations_sha256":sha(args.out.read_bytes())},indent=2,ensure_ascii=False))


if __name__=="__main__":
    main()
