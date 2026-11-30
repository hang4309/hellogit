#!/usr/bin/env python3
"""Independent, finite symbolic transcription verifier for the frozen D8 proofs.

Only explicitly named one-step ledgers are constructed.  No SG function, mex
routine, recursive option search, parameter sample/sweep, old executable code,
or old checker evidence is used.  The fixed DFA is read as AST literal data.
The positive-value inference remains the stated finite proof obligation:
there is a P option, and every other option has a certified one-option.
"""

from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import ast
import json
import re

BASE = Path(__file__).resolve().parent
ACCEPTED = BASE / "frozen_accepted" / "research"
MANIFEST = json.loads((BASE / "combined_input_binding.json").read_text())
EVIDENCE = {"scope": __doc__.strip(), "inputs": MANIFEST}


def demand(condition, label, observed=None):
    if not condition:
        raise AssertionError(json.dumps({"obligation": label, "observed": observed}, default=str))


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


for source in MANIFEST["accepted"]:
    demand(digest(BASE / "frozen_accepted" / source["path"]) == source["sha256"],
           "accepted bytes retain verified binding", source["path"])
for name in ("main", "endpoint"):
    demand(digest(BASE / ("frozen_" + name + ".md")) == MANIFEST[name]["sha256"],
           "manuscript bytes retain verified binding", name)

# AST data extraction only.  No source AST is compiled or evaluated.
data_nodes = {}
for node in ast.parse((ACCEPTED / "crim4_family_automaton_check.py").read_text()).body:
    if isinstance(node, ast.Assign):
        for target in node.targets:
            if isinstance(target, ast.Name) and target.id in ("TRANSITIONS", "ACCEPTING"):
                data_nodes[target.id] = node.value
TRANSITIONS = ast.literal_eval(data_nodes["TRANSITIONS"])
accept_node = data_nodes["ACCEPTING"]
demand(isinstance(accept_node, ast.Call) and isinstance(accept_node.func, ast.Name)
       and accept_node.func.id == "frozenset" and len(accept_node.args) == 1
       and not accept_node.keywords, "only the literal frozenset argument is admitted")
ACCEPTING = frozenset(ast.literal_eval(accept_node.args[0]))
demand(len(TRANSITIONS) == 17 and ACCEPTING == {0, 1, 2, 4, 10, 14, 16},
       "fixed accepted DFA dimensions and accepting states")
demand(TRANSITIONS[2] == (4, 5) and TRANSITIONS[4] == (2, 8)
       and TRANSITIONS[5] == (8, 2) and TRANSITIONS[8] == (5, 5),
       "E,N column order agrees with Old Lemma 1")
EVIDENCE["dfa_literal_data"] = {"transitions": TRANSITIONS, "accepting": sorted(ACCEPTING)}


def delta(state, word):
    demand(set(word) <= {"E", "N"}, "DFA word alphabet", word)
    for letter in word:
        state = TRANSITIONS[state][0 if letter == "E" else 1]
    return state


# A coordinate is the exact affine form a*d+b, represented by (a,b).
def affine(text):
    text = text.strip()
    if re.fullmatch(r"\d+", text):
        return (0, int(text))
    match = re.fullmatch(r"d(?:([+-])(\d+))?", text)
    demand(match is not None, "coordinate is a supported affine expression", text)
    if match.group(1) is None:
        return (1, 0)
    return (1, int(match.group(2)) * (1 if match.group(1) == "+" else -1))


def tuple_text(text):
    text = text.strip().strip("`")
    demand(text.startswith("(") and text.endswith(")"), "literal tuple syntax", text)
    values = []
    for token in text[1:-1].split(","):
        token = token.strip()
        repeat = re.fullmatch(r"(\d+)\^(\d+)", token)
        if repeat:
            values.extend([(0, int(repeat.group(1)))] * int(repeat.group(2)))
        elif token:
            values.append(affine(token))
    return tuple(values)


def constants(*values):
    return tuple((0, value) for value in values)


def display(position):
    def item(value):
        a, b = value
        if a == 0:
            return str(b)
        return "d" + ("+" + str(b) if b > 0 else str(b) if b < 0 else "")
    return "(" + ",".join(item(value) for value in position) + ")"


def at(position, d):
    # Used only for the explicitly requested fixed endpoint d=3, not a sample.
    demand(d == 3, "only the named d=3 endpoint is substituted")
    return tuple((0, a * d + b) for a, b in position)


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def positive(coordinate, minimum):
    a, b = coordinate
    demand(a >= 0, "all coordinate slopes are nonnegative", coordinate)
    if a * minimum + b > 0:
        return True
    demand(coordinate == (0, 0), "no domain-dependent zero coordinate is hidden", coordinate)
    return False


def normalize(position, minimum):
    result = tuple(position)
    while result and result[0] == (0, 0):
        result = result[1:]
    if result:
        demand(positive(result[0], minimum), "canonical first coordinate remains positive")
    return result


def move(position, operation, minimum):
    if operation == "drop":
        demand(bool(position), "final deletion is legal")
        return position[:-1]
    match = re.fullmatch(r"D([1-9])", operation)
    if match:
        index = int(match.group(1)) - 1
        demand(index < len(position) and positive(position[index], minimum),
               "displayed decrement is legal", (display(position), operation))
        child = list(position)
        a, b = child[index]
        child[index] = (a, b - 1)
        return normalize(child, minimum)
    match = re.fullmatch(r"M([1-9])([1-9])", operation)
    demand(match is not None, "supported local operation", operation)
    first, second = int(match.group(1)) - 1, int(match.group(2)) - 1
    demand(second == first + 1 and second < len(position), "adjacent merge is legal")
    return position[:first] + (add(position[first], position[second]),) + position[second + 1:]


def ledger(position, minimum):
    """One complete finite list for one explicitly named parent."""
    labels = ["D" + str(i + 1) for i, value in enumerate(position) if positive(value, minimum)]
    labels += ["M" + str(i + 1) + str(i + 2) for i in range(len(position) - 1)]
    labels += ["drop"]
    return {label: move(position, label, minimum) for label in labels}


def collisions(children, minimum):
    """Solve all coordinate equations over the entire odd d>=minimum domain."""
    records = []
    for left, right in combinations(children, 2):
        if len(left) != len(right):
            result = {"reason": "different_tuple_lengths", "solution": "none"}
        else:
            candidates, contradiction = [], None
            for index, (x, y) in enumerate(zip(left, right), 1):
                a, b = x[0] - y[0], x[1] - y[1]
                if a == 0 and b != 0:
                    contradiction = {"coordinate": index, "constant_difference": b}
                    break
                if a != 0:
                    candidates.append(Fraction(-b, a))
            if contradiction:
                result = {"reason": "constant_coordinate_contradiction", "solution": "none", **contradiction}
            elif not candidates:
                result = {"reason": "identical_affine_tuples", "solution": "all"}
            elif any(value != candidates[0] for value in candidates):
                result = {"reason": "inconsistent_coordinate_equations", "solution": "none",
                          "candidate_values": [str(value) for value in candidates]}
            else:
                value = candidates[0]
                inside = value.denominator == 1 and value >= minimum and value.numerator % 2 == 1
                result = {"reason": "single_rational_solution", "solution": str(value),
                          "inside_odd_domain": inside}
                demand(not inside, "no extra full-domain affine collision", (display(left), display(right), result))
            demand(result["solution"] != "all", "symbolic duplicate groups were already combined")
        records.append({"left": display(left), "right": display(right), **result})
    return records


def word(position):
    demand(all(a == 0 and b >= 0 for a, b in position), "fixed word has literal nonnegative coordinates")
    return "".join("E" * b + "N" for a, b in position)


def fixed_state(position):
    return delta(0, word(position))


def profile(position, minimum):
    indices = [i for i, (a, _) in enumerate(position) if a]
    demand(len(indices) == 1 and position[indices[0]][0] == 1, "one variable E-block")
    index = indices[0]
    prefix = word(position[:index])
    tail = "N" + word(position[index + 1:])
    seed_exponent = minimum + position[index][1]
    demand(seed_exponent >= 0, "seed exponent nonnegative")
    q = delta(0, prefix)
    r = delta(q, "E" * seed_exponent)
    ee = delta(r, "EE")
    demand(ee == r, "exact EE fixed point", (display(position), minimum, r, ee))
    return {"m": minimum, "prefix_u": prefix, "q": q, "seed": seed_exponent,
            "r": r, "ee": ee, "tail": tail, "last": delta(r, tail)}


def protected(position, minimum):
    """Check all hypotheses of accepted Old Corollary 1.1 algebraically."""
    demand(position and position[0][0] * minimum + position[0][1] >= 3,
           "protected target starts at least EEE", display(position))
    demand(position[-2:] == constants(0, 0), "protected target ends at least NNN", display(position))
    length_coefficient = sum(a for a, b in position)
    length_constant = sum(b for a, b in position) + len(position)
    demand((length_coefficient + length_constant) % 2 == 1,
           "protected word length is odd for every odd d", display(position))
    return {"source": "Old Corollary 1.1", "target": display(position),
            "minimum_first_E_run": position[0][0] * minimum + position[0][1],
            "length": {"d_coefficient": length_coefficient, "constant": length_constant},
            "odd_on_odd_domain": True, "suffix": "NNN"}


main = (BASE / "frozen_main.md").read_text()
endpoint = (BASE / "frozen_endpoint.md").read_text()
main_profiles = {}
for line in main.splitlines():
    columns = [part.strip() for part in line.split("|")[1:-1]]
    if columns and re.fullmatch(r"p\d+", columns[0]):
        demand(len(columns) == 8, "profile appendix has eight fields", columns)
        values = [int(value) for value in columns[1:6]]
        main_profiles[columns[0]] = dict(zip(("m", "q", "seed", "r", "ee"), values))
        main_profiles[columns[0]].update({"tail": columns[6].strip("`"), "last": int(columns[7])})

headers = list(re.finditer(r"^### (\w+): `(\([^`]+\))`$", main, re.M))
ORDER = ["J1", "J0", "J2", "R0", "R1", "R2", "R3", "H1", "H2", "H3", "H4", "A", "B", "C", "U", "V", "K"]
demand([match.group(1) for match in headers] == ORDER, "exact named main-family inventory")
MAIN = {}
for i, match in enumerate(headers):
    name = match.group(1)
    block = main[match.end():headers[i + 1].start() if i + 1 < len(headers) else main.index("## 7.", match.end())]
    count_match = re.search(r"Domain: odd d >= (\d+)\. (\d+) raw operations, (\d+) distinct children: (\d+) P and (\d+) non-P\.", block)
    demand(count_match is not None, "explicit domain and table counts", name)
    minimum, raw_count, unique_count, p_count, n_count = map(int, count_match.groups())
    rows = []
    for line in block.splitlines():
        columns = [part.strip() for part in line.split("|")[1:-1]]
        if not columns or not re.match(r"^(D\d|M\d|drop)", columns[0]):
            continue
        demand(len(columns) == 4, "main move row has four fields", columns)
        state_match = re.fullmatch(r"(\d+) / (p\d+)", columns[2])
        demand(state_match is not None, "main state/profile syntax", columns)
        row = {"ops": [value.strip() for value in columns[0].split(",")],
               "child": tuple_text(columns[1]), "state": int(state_match.group(1)),
               "profile_id": state_match.group(2), "claim": columns[3]}
        if not columns[3].startswith("P,"):
            reply_match = re.fullmatch(r"(D\d|M\d\d|drop) to `(\([^`]+\))` = 1 \(([^)]+)\)", columns[3])
            demand(reply_match is not None, "literal main reply syntax", columns[3])
            row["reply"] = {"op": reply_match.group(1), "target": tuple_text(reply_match.group(2)),
                            "dependency": reply_match.group(3)}
        rows.append(row)
    MAIN[name] = {"parent": tuple_text(match.group(2)), "minimum": minimum,
                  "stated_counts": (raw_count, unique_count, p_count, n_count), "rows": rows}


def main_dependency(dependency, target, minimum, caller):
    if dependency in MAIN:
        demand(ORDER.index(dependency) < ORDER.index(caller), "new support dependency is strictly earlier", (caller, dependency))
        demand(target == MAIN[dependency]["parent"] and minimum >= MAIN[dependency]["minimum"],
               "new support matches exact target and domain", (caller, dependency, display(target)))
        return {"kind": "earlier_new_support", "name": dependency, "minimum": MAIN[dependency]["minimum"]}
    if dependency in ("J3", "J4"):
        expected = tuple_text("(2,1,1,1,d,0,0)" if dependency == "J3" else "(2,1,1,1,1,d,0,0)")
        demand(target == expected and minimum >= 3, "FirstMerge (5) exact domain and target")
        return {"kind": "accepted", "source": "FirstMerge Section 3.1 (5)", "minimum": 3, "name": dependency}
    if dependency == "Z":
        demand(target == tuple_text("(1,1,1,1,1,d,0)") and minimum >= 3, "FiveLeftZero (1) exact domain and target")
        return {"kind": "accepted", "source": "FiveLeftZero (1)", "minimum": 3}
    if dependency == "E":
        demand(target == tuple_text("(1,1,1,1,1,1,d-1,0,0)") and minimum >= 5,
               "protected-even input cannot be extended to c=2", (display(target), minimum))
        prefix = word(constants(1, 1, 1, 1, 1, 1))
        demand(prefix == "ENEN" * 3, "S6 is explicitly tiled by OAE ENEN")
        return {"kind": "accepted", "source": "CentralR2 Section 2.1 (3)",
                "parameter": "c=d-1", "c_minimum": minimum - 1, "c_parity": "even", "OAE_tiles": ["ENEN"] * 3}
    demand(dependency == "Old Corollary 1.1", "all positive references are accounted for", dependency)
    return protected(target, minimum)


def verify_table(parent, minimum, rows, family):
    actual = ledger(parent, minimum)
    flattened = [operation for row in rows for operation in row["ops"]]
    demand(len(flattened) == len(set(flattened)) and set(flattened) == set(actual),
           "complete exactly-once legal operation labels", (family, flattened, list(actual)))
    demand(len({row["child"] for row in rows}) == len(rows), "distinct public table rows", family)
    for row in rows:
        for operation in row["ops"]:
            demand(actual[operation] == row["child"], "literal one-step child equality",
                   (family, operation, display(actual[operation]), display(row["child"])))
    pair_results = collisions([row["child"] for row in rows], minimum)
    return actual, pair_results


main_results = []
for name in ORDER:
    entry = MAIN[name]
    minimum, rows = entry["minimum"], entry["rows"]
    actual, pair_results = verify_table(entry["parent"], minimum, rows, name)
    observed_rows = []
    p_count = n_count = 0
    for row in rows:
        observed_profile = profile(row["child"], minimum)
        public_profile = main_profiles[row["profile_id"]]
        demand(all(observed_profile[key] == value for key, value in public_profile.items()),
               "row-specific prefix/seed/fixed-point/tail matches appendix", (name, row["ops"], observed_profile, public_profile))
        demand(observed_profile["last"] == row["state"], "public terminal DFA state", name)
        is_p = row["state"] in ACCEPTING
        demand(is_p == ("reply" not in row), "P classification and one-reply obligation agree", (name, row["ops"]))
        observed = {"ops": row["ops"], "child": display(row["child"]), "profile_id": row["profile_id"],
                    "profile": observed_profile, "P": is_p}
        if is_p:
            p_count += 1
        else:
            n_count += 1
            reply = row["reply"]
            demand(move(row["child"], reply["op"], minimum) == reply["target"],
                   "actual one-turn reply matches target", (name, row["ops"], reply["op"]))
            observed["reply"] = {"op": reply["op"], "target": display(reply["target"]),
                                 "justification": main_dependency(reply["dependency"], reply["target"], minimum, name)}
        observed_rows.append(observed)
    observed_counts = (len(actual), len(rows), p_count, n_count)
    demand(observed_counts == entry["stated_counts"], "all claimed main counts", (name, observed_counts, entry["stated_counts"]))
    demand(p_count > 0, "zero option for the finite one-proof", name)
    main_results.append({"family": name, "parent": display(entry["parent"]), "minimum_odd_d": minimum,
                         "counts": dict(zip(("raw", "distinct", "P", "nonP_replies"), observed_counts)),
                         "rows": observed_rows, "full_domain_pair_equations": pair_results,
                         "proof_obligations": "zero present; every remaining row has an independently checked legal one-option"})
    print(json.dumps({"main_family": name, "counts": observed_counts, "pair_equations": len(pair_results),
                      "domain": "odd d >= " + str(minimum)}))
EVIDENCE["main_families"] = main_results


# Endpoint proof: literal named finite parents only; no parameter sampling.
END = {
    "H1": tuple_text("(3,3,1,1,0)"),
    "H2": tuple_text("(3,0,3,2,0)"),
    "H3": tuple_text("(3,0,0,1,3,0)"),
    "H4": tuple_text("(3,0,1,1,2,0)"),
    "H5": tuple_text("(3,1,1,3,0)"),
    "H6": tuple_text("(3,0,1,4,0)"),
    "A": tuple_text("(3,0,3,1,1,1)"),
    "B": tuple_text("(3,0,1,1,3,1)"),
    "T6": tuple_text("(3,0,1,1,1,1,1,1)"),
    "T2": tuple_text("(3,0,1,1)"),
    "TR": tuple_text("(3,0,3,1)"),
    "T4": tuple_text("(3,0,1,1,1,1)"),
    "PL": tuple_text("(3,0,0,0,1,1,1,1)"),
    "PM": tuple_text("(3,0,1,1,0,0,1,1)"),
    "PR": tuple_text("(3,0,1,1,1,1,0,0)"),
    "J": tuple_text("(1,1,1,1,1,1,2,0,0)"),
    "C": tuple_text("(1,1,1,1,1,1,2,0,1)"),
}


def block_trace(position):
    states = []
    state = 0
    for coordinate in position:
        state = delta(state, word((coordinate,)))
        states.append(state)
    return states


endpoint_h = []
expected_h_counts = [(9, 8), (8, 6), (9, 6), (10, 8), (9, 8), (8, 6)]
for line in endpoint.splitlines():
    columns = [part.strip() for part in line.split("|")[1:-1]]
    if len(columns) == 4 and re.fullmatch(r"H[1-6]", columns[0]):
        name = columns[0]
        parent, target = tuple_text(columns[1]), tuple_text(columns[2])
        trace = [int(value) for value in columns[3].strip("`").split(",")]
        demand(parent == END[name], "endpoint all-P family public shape", name)
        demand(word(parent).startswith("EEE") and word(parent).endswith("NN")
               and not word(parent).endswith("NNN") and len(word(parent)) == 13,
               "endpoint H protected-end observation has exact hypotheses", name)
        demand(move(parent, "drop", 0) == target and block_trace(target) == trace and trace[-1] in ACCEPTING,
               "H exceptional final-N target exact P trace", name)
        actual = ledger(parent, 0)
        grouped = defaultdict(list)
        for operation, child in actual.items():
            grouped[child].append(operation)
        demands = []
        for child, operations in grouped.items():
            state = fixed_state(child)
            demand(state in ACCEPTING, "every endpoint H child is P", (name, operations, display(child), state))
            if child == target:
                reason = "explicit final-N target DFA trace"
            else:
                child_word = word(child)
                demand(child_word.startswith("EE") and child_word.endswith("NN") and len(child_word) % 2 == 0,
                       "all nonexceptional H options satisfy Old Lemma 1", (name, operations))
                reason = "Old Lemma 1: EE/NN, even length"
            demands.append({"ops": operations, "child": display(child), "state": state, "P_reason": reason})
        counts = (len(actual), len(grouped))
        demand(counts == expected_h_counts[int(name[1]) - 1], "H stated raw/distinct counts", (name, counts))
        endpoint_h.append({"family": name, "parent": display(parent), "counts": counts,
                           "exceptional_target_trace": trace, "rows": demands})
        print(json.dumps({"endpoint_allP": name, "counts": counts, "final_target_trace": trace}))
demand(len(endpoint_h) == 6, "all six endpoint all-P supports were read")
EVIDENCE["endpoint_allP"] = endpoint_h


def decode_word(value):
    demand(not value or (value[0] == "E" and value[-1] == "N"), "conjugate word is canonical")
    entries, es = [], 0
    for letter in value:
        if letter == "E":
            es += 1
        else:
            entries.append((0, es))
            es = 0
    demand(es == 0, "no trailing Es when decoding canonical word")
    return tuple(entries)


def conjugate(position):
    return decode_word(word(position)[::-1].translate(str.maketrans("EN", "NE")))


identities = [
    ("J", END["J"], END["T6"]),
    ("PL", END["PL"], tuple_text("(1,1,1,1,4,0,0)")),
    ("PM", END["PM"], tuple_text("(1,1,3,1,2,0,0)")),
]
conjugation_results = []
for name, left, right in identities:
    demand(conjugate(left) == right and conjugate(right) == left, "literal conjugation equality", name)
    conjugation_results.append({"name": name, "left": display(left), "right": display(right),
                                "left_word": word(left), "right_word": word(right)})
demand(word(constants(1, 1, 1, 1)) == "ENEN" * 2, "PL source uses S4 OAE and actual c=4")
pr_protected = protected(END["PR"], 0)

# Verify all hypotheses and the four literal prefix replies of the exact S2 lift.
W = tuple_text("(3,1,2,0,0)")
Wplus = tuple_text("(5,1,2,0,0)")
lift = tuple_text("(1,1,3,1,2,0,0)")
lift_bare = []
for label, parent in [("W", W), ("Wplus2", Wplus)]:
    justification = protected(parent, 0)
    actual = ledger(parent, 0)
    children = []
    for op, child in actual.items():
        state = fixed_state(child)
        demand(word(child).startswith("EE") and state in ACCEPTING,
               "exact S2 suffix-lift all-P and remaining EE hypothesis", (label, op, display(child), state))
        children.append({"op": op, "child": display(child), "state": state, "starts_EE": True})
    lift_bare.append({"name": label, "parent": display(parent), "justification": justification, "rows": children})
lift_prefix = {"D1": ("D1", W), "D2": ("D1", W), "M12": ("M12", Wplus), "M23": ("M12", Wplus)}
lift_rows = []
for operation, child in ledger(lift, 0).items():
    if operation in lift_prefix:
        reply, target = lift_prefix[operation]
        demand(move(child, reply, 0) == target, "S2 literal paired-prefix reply", operation)
        lift_rows.append({"op": operation, "child": display(child), "reply": reply, "target": display(target)})
    else:
        demand(child[:2] == constants(1, 1), "S2 suffix move retains prefix")
        suffix = child[2:]
        demand(word(suffix).startswith("EE") and fixed_state(suffix) in ACCEPTING and fixed_state(child) in ACCEPTING,
               "S2 suffix-child P preservation exact hypothesis", operation)
        lift_rows.append({"op": operation, "child": display(child), "state": fixed_state(child), "suffix_starts_EE": True})
EVIDENCE["endpoint_direct_supports"] = {
    "conjugations": conjugation_results,
    "PL_source": {"source": "CentralR2 Section 2.1 (3)", "actual_c": 4, "OAE_prefix": "S4", "prefix_tiles": ["ENEN", "ENEN"]},
    "PR_source": pr_protected,
    "PM_S2_suffix_lift": {"source": "TwoLeft Section 1 all-P suffix lift", "bare_inputs": lift_bare, "lift_table": lift_rows},
}


def endpoint_dependency(target, caller):
    for name in ("T2", "TR", "T4"):
        if target == END[name]:
            return {"kind": "accepted", "name": name,
                    "source": "FourLeftBaseClosure " + {"T2": "Section 2.1 (2.1)", "TR": "Section 2.2 (2.2)", "T4": "Section 4 (4.1)"}[name]}
    for name in ("H1", "H2", "H3", "H4", "H5", "H6", "PL", "PM", "PR", "A", "B"):
        if target == END[name]:
            demand(name not in ("A", "B") or caller == "T6", "endpoint support DAG remains acyclic", (caller, name))
            return {"kind": "earlier_endpoint_support", "name": name}
    if target == tuple_text("(3,1,1,1,1,1,0)"):
        return {"kind": "accepted", "source": "Old Lemma 2", "odd_spike_d": 3, "odd_tail_n": 5}
    demand(target == tuple_text("(3,0,3,1,0,0)"), "only stated extra protected target appears", display(target))
    return protected(target, 0)


sections = {
    "A": endpoint[endpoint.index("### 3.1 A="):endpoint.index("### 3.2 B=")],
    "B": endpoint[endpoint.index("### 3.2 B="):endpoint.index("## 4.")],
    "T6": endpoint[endpoint.index("## 5."):endpoint.index("## 6.")],
}
endpoint_results = []
for name, block in sections.items():
    rows = []
    for line in block.splitlines():
        columns = [part.strip() for part in line.split("|")[1:-1]]
        if not columns or not re.match(r"^(D\d|M\d|drop)", columns[0]):
            continue
        demand(len(columns) == 4, "endpoint move row has four fields", columns)
        row = {"ops": columns[0].split(" or "), "child": tuple_text(columns[1]),
               "state": int(columns[2]), "claim": columns[3]}
        if columns[3] != "P":
            match = re.fullmatch(r"(D\d|M\d\d|drop) -> (.+)", columns[3])
            demand(match is not None, "endpoint reply syntax", columns[3])
            target_text = match.group(2).strip("`")
            literal = re.search(r"\([^()]+\)", target_text)
            if literal:
                target = tuple_text(literal.group(0))
                if "=" in target_text:
                    alias = target_text.split("=")[0].replace("_", "")
                    demand(alias in END and END[alias] == target, "expanded endpoint target alias agrees")
            else:
                alias = target_text.replace("_", "")
                demand(alias in END, "endpoint target alias known", alias)
                target = END[alias]
            row["reply"] = {"op": match.group(1), "target": target}
        rows.append(row)
    actual, pair_results = verify_table(END[name], 0, rows, "endpoint_" + name)
    observed_rows, p_count, reply_count = [], 0, 0
    for row in rows:
        state = fixed_state(row["child"])
        demand(state == row["state"], "endpoint exact fixed DFA terminal state", (name, row["ops"], state))
        is_p = state in ACCEPTING
        demand(is_p == ("reply" not in row), "endpoint all non-P rows have a reply", (name, row["ops"]))
        observed = {"ops": row["ops"], "child": display(row["child"]), "state": state, "P": is_p}
        if is_p:
            p_count += 1
        else:
            reply_count += 1
            reply = row["reply"]
            demand(move(row["child"], reply["op"], 0) == reply["target"],
                   "endpoint literal one-turn reply", (name, row["ops"], reply["op"], display(reply["target"])))
            observed["reply"] = {"op": reply["op"], "target": display(reply["target"]),
                                 "justification": endpoint_dependency(reply["target"], name)}
        observed_rows.append(observed)
    expected_counts = (11, 10, 5, 5) if name in ("A", "B") else (15, 14, 7, 7)
    observed_counts = (len(actual), len(rows), p_count, reply_count)
    demand(observed_counts == expected_counts and p_count > 0, "endpoint counts and zero option", (name, observed_counts))
    endpoint_results.append({"family": name, "parent": display(END[name]),
                             "counts": dict(zip(("raw", "distinct", "P", "nonP_replies"), observed_counts)),
                             "rows": observed_rows, "pair_equations": pair_results})
    print(json.dumps({"endpoint_family": name, "counts": observed_counts}))
EVIDENCE["endpoint_main_tables"] = endpoint_results

# Conjugation sends the complete distinct option sets bijectively, despite
# differing multiplicities of raw composition operations.
j_ledger = ledger(END["J"], 0)
t_ledger = ledger(END["T6"], 0)
demand(len(j_ledger) == 16 and len(set(j_ledger.values())) == 14, "J has the claimed 16/14 ledger")
demand({conjugate(child) for child in j_ledger.values()} == set(t_ledger.values()),
       "conjugation preserves the entire distinct option set")
demand(move(END["C"], "D9", 0) == END["J"], "central child of K3 has literal D9 reply to J")
EVIDENCE["endpoint_J"] = {"raw": len(j_ledger), "distinct": len(set(j_ledger.values())),
                           "rows": [{"op": operation, "child": display(child), "conjugate": display(conjugate(child))}
                                    for operation, child in j_ledger.items()],
                           "distinct_option_conjugation_bijection": True,
                           "central_child_reply": {"from": display(END["C"]), "op": "D9", "to": display(END["J"])}}

# Exact assembly at the separately requested fixed boundary.  Main K's proof
# remains d>=5; only its displayed affine identities are substituted here.
k3 = at(MAIN["K"]["parent"], 3)
k3_actual = ledger(k3, 0)
k3_rows, k3_p, k3_n = [], 0, 0
for row in MAIN["K"]["rows"]:
    child = at(row["child"], 3)
    for operation in row["ops"]:
        demand(k3_actual[operation] == child, "K3 exact named boundary operation", operation)
    state = fixed_state(child)
    demand(state == row["state"], "K3 exact boundary DFA state", (row["ops"], state))
    observation = {"ops": row["ops"], "child": display(child), "state": state, "P": state in ACCEPTING}
    if state in ACCEPTING:
        k3_p += 1
    else:
        k3_n += 1
        reply = row["reply"]
        target = at(reply["target"], 3)
        demand(move(child, reply["op"], 0) == target, "K3 boundary literal reply", row["ops"])
        if reply["dependency"] == "E":
            demand(child == END["C"] and target == END["J"], "only central K3 reply uses the independent endpoint")
            justification = {"kind": "independent_endpoint", "name": "J", "old_c_ge_4_used_at_2": False}
        else:
            justification = main_dependency(reply["dependency"], reply["target"], 3, "K")
        observation["reply"] = {"op": reply["op"], "target": display(target), "justification": justification}
    k3_rows.append(observation)
demand((len(k3_actual), len(set(k3_actual.values())), k3_p, k3_n) == (17, 16, 7, 9),
       "exact K3 complete 17/16/7/9 ledger")
original_parent_d7 = tuple_text("(1,1,1,1,1,1,2,1,1)")
demand(original_parent_d7 != END["C"] and original_parent_d7 != k3,
       "original parent D7 is a distinct position and remains outside the proof")
EVIDENCE["K3_assembly"] = {"parent": display(k3), "counts": {"raw": 17, "distinct": 16, "P": 7, "nonP_replies": 9},
                            "rows": k3_rows, "excluded_original_parent_D7": display(original_parent_d7)}
print(json.dumps({"K3_assembly": [17, 16, 7, 9], "central_reply": "independent endpoint J", "original_parent_D7": "outside scope"}))

main_totals = {key: sum(result["counts"][key] for result in main_results)
               for key in ("raw", "distinct", "P", "nonP_replies")}
endpoint_totals = {
    "raw": sum(item["counts"][0] for item in endpoint_h) + sum(item["counts"]["raw"] for item in endpoint_results),
    "distinct": sum(item["counts"][1] for item in endpoint_h) + sum(item["counts"]["distinct"] for item in endpoint_results),
    "nonP_replies": sum(item["counts"]["nonP_replies"] for item in endpoint_results),
}
EVIDENCE["summary"] = {"main": main_totals, "endpoint_nine_primary_named_tables": endpoint_totals,
                        "main_profile_count": len(main_profiles),
                        "K_odd_d_ge_5_obligations_verified": True,
                        "J_fixed_endpoint_obligations_verified": True,
                        "K3_assembly_obligations_verified": True,
                        "combined_mathematical_domain": "all odd d>=3, by d>=5 theorem plus separate d=3 endpoint",
                        "no_claim_for_original_parent_D7_or_full_Q": True}
(BASE / "independent_evidence_v1.json").write_text(json.dumps(EVIDENCE, indent=2) + "\n")
print(json.dumps(EVIDENCE["summary"], sort_keys=True))
print("All finite symbolic proof obligations verified; no positive value was inferred from a rejecting DFA state.")
