#!/usr/bin/env python3
"""Independent, named one-layer verification of the three frozen O-M12 notes.

There is deliberately no SG evaluator, recursive position expansion, parameter
sampling loop, old-module import, old checker execution, or network use.
All accepted inputs are obtained using git show at PIN, never the current HEAD.
"""
from __future__ import annotations

import argparse
import ast
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import re
import subprocess
import sys
import traceback

PIN = "30f25b37b1f39a9080e8f2e5ce915bb01853c821"
PROOFS = {
    "CRIM4_Q_O_M12_LEFT_SUPPORT.md": "5a91b5675e8758fef64223ccd4702bf096c0dbb6323acbc88d7ad41bf2bd8f0c",
    "CRIM4_Q_O_M12_RIGHT_SUPPORT.md": "2f4b251fc9b079013973df963b32f37c3a8da6894d59528adf9608e74194ff8b",
    "CRIM4_Q_O_M12_VALUE_ONE.md": "f4ce591e5120bd3e459fda8f9b11b67abee258d3b7e2d8f3d69ed441a5c8c76c",
}
SOURCES = {
    "CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
    "CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md": "c7e6df9c3f4b0cd2e80b2ffaea771cc7c443b62d37c3ff83205c4b7b66237055",
    "CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md": "1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973",
    "CRIM4_Q_D4_CGAP_OBSTRUCTION.md": "b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1",
    "CRIM4_Q_D4_O_TWO_REDUCTION.md": "55e4c50257f9207a2e55a88b04bd3267098439d2cb88cabc4208a9be5fdb2ce8",
    "CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md": "211440b84b4be42336a7360ccadd6919f4d75b6151dff1b61e5c15fc4491003a",
}


@dataclass(frozen=True)
class Aff:
    a: int
    b: int

    def __add__(self, other):
        if isinstance(other, int):
            other = Aff(0, other)
        return Aff(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        if isinstance(other, int):
            other = Aff(0, other)
        return Aff(self.a - other.a, self.b - other.b)

    def value(self, x):
        return self.a * x + self.b

    def text(self, symbol="d"):
        if self.a == 0:
            return str(self.b)
        p = symbol if self.a == 1 else f"{self.a}*{symbol}"
        return p if self.b == 0 else p + ("+" if self.b > 0 else "") + str(self.b)


@dataclass(frozen=True)
class Domain:
    symbol: str
    minimum: int
    parity: int

    def info(self):
        return {"symbol": self.symbol, "minimum": self.minimum,
                "parity_mod_2": self.parity,
                "normal_form": f"{self.symbol}={self.minimum}+2*n, n integer >=0"}


ODD = Domain("d", 3, 1)
EVEN = Domain("c", 4, 0)
EVIDENCE = {"accepted_pin": PIN, "scope": "exactly the three frozen O-M12 manuscripts",
            "checks": [], "source_ledger": [], "tables": [], "edges": [],
            "contract_applications": [], "mex": []}


def check(condition, name, observed=None):
    EVIDENCE["checks"].append({"name": name, "ok": bool(condition), "observed": observed})
    if not condition:
        raise AssertionError(f"{name}: {observed!r}")


def digest(data):
    return sha256(data).hexdigest()


def affine(text, symbol="d"):
    text = text.strip().replace(" ", "")
    if re.fullmatch(r"-?\d+", text):
        return Aff(0, int(text))
    match = re.fullmatch(re.escape(symbol) + r"([+-]\d+)?", text)
    if not match:
        raise ValueError(f"Unsupported affine atom {text!r}")
    return Aff(1, int(match.group(1) or 0))


def position(text, symbol="d"):
    candidates = re.findall(r"\(([0-9a-z,+\- ]+)\)", text)
    candidates = [v for v in candidates if "," in v]
    if len(candidates) != 1:
        raise ValueError(f"Need one explicit full tuple in {text!r}")
    return tuple(affine(v, symbol) for v in candidates[0].split(","))


def pos_text(pos, symbol="d"):
    return "(" + ",".join(v.text(symbol) for v in pos) + ")"


def coeffs(pos):
    return [[v.a, v.b] for v in pos]


def valid(pos, domain):
    check(bool(pos), "nonempty_named_source", pos_text(pos, domain.symbol))
    for i, value in enumerate(pos):
        check(value.a >= 0 and value.value(domain.minimum) >= (1 if i == 0 else 0),
              "whole_domain_coordinate_validity",
              {"i": i + 1, "coefficient": value.a, "minimum": value.value(domain.minimum)})


def one_move(pos, label, domain):
    """One explicitly requested operation, never expansion of its result."""
    if label == "drop":
        check(len(pos) > 0, "legal_drop")
        return pos[:-1]
    if label.startswith("D"):
        i = int(label[1:]) - 1
        check(0 <= i < len(pos) and pos[i].a >= 0 and pos[i].value(domain.minimum) > 0,
              "decrement_positive_on_entire_domain", {"operation": label, "source": pos_text(pos)})
        result = pos[:i] + (pos[i] - 1,) + pos[i + 1:]
        if i == 0:
            while result and result[0] == Aff(0, 0):
                result = result[1:]
            check(not result or result[0].value(domain.minimum) > 0,
                  "no_unhandled_endpoint_trim", pos_text(result))
        return result
    match = re.fullmatch(r"M([1-9])([1-9])", label)
    check(match is not None, "recognized_merge_label", label)
    i, j = int(match.group(1)) - 1, int(match.group(2)) - 1
    check(j == i + 1 and j < len(pos), "legal_adjacent_merge", label)
    return pos[:i] + (pos[i] + pos[j],) + pos[j + 1:]


def named_layer(name, pos, domain):
    """Only the six explicitly registered inventory sources may be expanded."""
    allowed = {"LEFT_Z", "RIGHT_R", "RIGHT_U", "V12", "ACCEPTED_O_SCOPE", "ORIGINAL_X_SCOPE"}
    check(name in allowed, "named_one_layer_allowlist", name)
    valid(pos, domain)
    labels = []
    for i, value in enumerate(pos):
        if value.value(domain.minimum) > 0:
            labels.append(f"D{i+1}")
        else:
            check(value == Aff(0, 0), "no_parameter_dependent_legality", value.text())
    labels += [f"M{i+1}{i+2}" for i in range(len(pos) - 1)] + ["drop"]
    raw = {label: one_move(pos, label, domain) for label in labels}
    grouped = {}
    for label, child in raw.items():
        grouped.setdefault(child, []).append(label)
    return raw, grouped


def collision(left, right, domain):
    result = {"left": pos_text(left, domain.symbol), "right": pos_text(right, domain.symbol),
              "equations": [], "has_domain_solution": False}
    if len(left) != len(right):
        result["reason"] = "different_tuple_lengths"
        return result
    candidates, constant_conflict = [], False
    for i, (x, y) in enumerate(zip(left, right), 1):
        delta = x - y
        if delta == Aff(0, 0):
            continue
        result["equations"].append({"coordinate": i, "a": delta.a, "b": delta.b,
                                    "equation": f"{delta.text(domain.symbol)}=0"})
        if delta.a == 0:
            constant_conflict = True
        else:
            candidates.append(Fraction(-delta.b, delta.a))
    result["candidate_parameters"] = [str(x) for x in candidates]
    if constant_conflict:
        result["reason"] = "inconsistent_constant_equation"
    elif len(set(candidates)) > 1:
        result["reason"] = "inconsistent_coordinate_equations"
    elif not candidates:
        result["reason"] = "identical_affine_tuples"
        result["has_domain_solution"] = True
    else:
        x = candidates[0]
        result["has_domain_solution"] = (x.denominator == 1 and x >= domain.minimum
                                         and x.numerator % 2 == domain.parity)
        result["reason"] = "domain_solution" if result["has_domain_solution"] else "candidate_outside_domain"
    return result


def markdown_tables(text):
    blocks, block = [], []
    for line in text.splitlines() + [""]:
        if line.strip().startswith("|"):
            block.append([v.strip().strip("`") for v in line.strip().strip("|").split("|")])
        elif block:
            if len(block) >= 2:
                blocks.append({"header": block[0], "rows": block[2:]})
            block = []
    return blocks


def select_table(text, header_prefix, occurrence=0):
    matches = [t for t in markdown_tables(text) if t["header"][0] == header_prefix]
    check(len(matches) > occurrence, "source_table_found", {"header": header_prefix, "occurrence": occurrence})
    return matches[occurrence]["rows"]


def operations(cell):
    return tuple(re.findall(r"D[1-9]|M[1-9][1-9]|drop", cell))


def read_sources(args):
    proof_text, old_text = {}, {}
    for name, expected in PROOFS.items():
        path = args.proof_dir / name
        data = path.read_bytes()
        got = digest(data)
        check(got == expected, "frozen_proof_sha256_before_decode", {"name": name, "sha256": got})
        proof_text[name] = data.decode("utf-8")
        EVIDENCE["source_ledger"].append({"kind": "frozen_proof", "path": str(path),
                                           "name": name, "sha256": got, "bytes": len(data)})
    for name, expected in SOURCES.items():
        argv = ["git", "-C", str(args.repo), "show", PIN + ":research/" + name]
        call = subprocess.run(argv, capture_output=True, check=False)
        check(call.returncode == 0, "git_show_fixed_pin", {"argv": argv, "exit": call.returncode})
        got = digest(call.stdout)
        check(got == expected, "accepted_source_sha256_before_decode", {"name": name, "sha256": got})
        old_text[name] = call.stdout.decode("utf-8")
        EVIDENCE["source_ledger"].append({"kind": "accepted_source", "path": "research/" + name,
                                           "pin": PIN, "sha256": got, "bytes": len(call.stdout),
                                           "git_show_argv": argv, "git_show_exit": call.returncode,
                                           "git_show_stderr": call.stderr.decode("utf-8")})
    return proof_text, old_text


def read_dfa_ast(text):
    tree = ast.parse(text)
    data = {}
    for node in tree.body:
        if not isinstance(node, ast.Assign) or len(node.targets) != 1:
            continue
        target = node.targets[0]
        if not isinstance(target, ast.Name):
            continue
        if target.id == "TRANSITIONS":
            data["transitions"] = ast.literal_eval(node.value)
        if target.id == "ACCEPTING":
            value = node.value
            check(isinstance(value, ast.Call) and isinstance(value.func, ast.Name)
                  and value.func.id == "frozenset" and len(value.args) == 1 and not value.keywords,
                  "accepting_wrapper_is_known_data_syntax")
            check(isinstance(value.args[0], ast.Set), "accepting_payload_is_literal_set")
            data["accepting"] = sorted(ast.literal_eval(value.args[0]))
    trans = data["transitions"]
    check(len(trans) == 17 and all(len(row) == 2 and all(type(s) is int and 0 <= s < 17 for s in row)
                                  for row in trans), "dfa_shape_and_range", trans)
    check(data["accepting"] == [0, 1, 2, 4, 10, 14, 16], "dfa_accepting_states", data["accepting"])
    data.update({"initial_state": 0, "columns": ["E", "N"],
                 "read_mode": "AST literal_eval of TRANSITIONS and ACCEPTING payload only; no module execution"})
    EVIDENCE["dfa"] = data
    return trans, set(data["accepting"])


def delta(trans, q, word):
    for letter in word:
        if letter not in "EN":
            raise ValueError("Invalid DFA letter")
        q = trans[q][0 if letter == "E" else 1]
    return q


def canonical_profile(pos, domain, trans):
    variables = [i for i, value in enumerate(pos) if value.a != 0]
    check(len(variables) == 1 and pos[variables[0]].a == 1, "single_affine_E_run", pos_text(pos))
    i = variables[0]
    u = "".join("E" * value.b + "N" for value in pos[:i])
    v = "N" + "".join("E" * value.b + "N" for value in pos[i + 1:])
    seed = pos[i].value(domain.minimum)
    check(seed >= 0, "actual_minimum_exponent_nonnegative", seed)
    q = delta(trans, 0, u)
    r = delta(trans, q, "E" * seed)
    ee = delta(trans, r, "EE")
    final = delta(trans, r, v)
    check(r == ee, "whole_domain_EE_fixed_point", {"u": u, "seed": seed, "r": r, "EE": ee, "v": v})
    return {"variable_coordinate": i + 1, "u": u, "q": q, "seed": seed, "r": r,
            "EE": ee, "v": v, "final": final, "exponent": pos[i].text(domain.symbol),
            "identity": f"{u} E^({seed}+2*n) {v}, n>=0; EE fixes state {r}"}


def verify_table(name, source, domain, printed_rows, profile_rows, trans, accepting,
                 expected_raw, expected_rows, context=False, old_profile=False):
    raw, grouped = named_layer(name, source, domain)
    check(len(raw) == expected_raw and len(grouped) == expected_rows, "inventory_counts",
          {"name": name, "raw": len(raw), "distinct": len(grouped)})
    table = {"name": name, "scope": "accepted_parent_context" if context else "new_mathematics",
             "source": pos_text(source, domain.symbol), "source_coefficients": coeffs(source),
             "domain": domain.info(), "raw_operations": [], "rows": [], "collisions": []}
    for operation, child in raw.items():
        table["raw_operations"].append({"operation": operation, "child": pos_text(child), "coefficients": coeffs(child)})
    if printed_rows is not None:
        expected = {}
        for row in printed_rows:
            child = position(row[1], domain.symbol)
            ops = operations(row[0])
            check(child not in expected, "no_duplicate_printed_child_row", {"table": name, "child": pos_text(child)})
            expected[child] = ops
        check(set(expected) == set(grouped), "printed_children_equal_complete_generated_children", name)
        for child, ops in grouped.items():
            check(set(ops) == set(expected[child]), "exact_duplicate_operation_group",
                  {"table": name, "operations": ops, "child": pos_text(child)})
    profiles = {}
    if profile_rows is not None:
        for row in profile_rows:
            key = frozenset(operations(row[0]))
            check(key not in profiles, "unique_profile_operation_group", sorted(key))
            profiles[key] = row
        check(set(profiles) == {frozenset(v) for v in grouped.values()}, "profiles_cover_every_distinct_row", name)
    printed_by_op = {operations(row[0])[0]: row for row in printed_rows or []}
    for child, ops in grouped.items():
        record = {"operations": ops, "child": pos_text(child), "coefficients": coeffs(child)}
        if profile_rows is not None:
            profile = canonical_profile(child, domain, trans)
            claim = profiles[frozenset(ops)]
            claimed = {"u": claim[1], "q": int(claim[2]), "seed": int(claim[3]),
                       "r": int(claim[4]), "EE": int(claim[4] if old_profile else claim[5]),
                       "v": claim[5] if old_profile else claim[6],
                       "final": int(claim[6] if old_profile else claim[7])}
            check(all(profile[k] == value for k, value in claimed.items()), "printed_canonical_identity_exact",
                  {"table": name, "operations": ops, "derived": profile, "printed": claimed})
            record["profile"] = profile
            record["is_zero"] = profile["final"] in accepting
            print(f"PROFILE {name} {','.join(ops)} u={profile['u']} q={profile['q']} seed={profile['seed']} "
                  f"r={profile['r']} EE={profile['EE']} v={profile['v']} final={profile['final']} zero={record['is_zero']}")
            if name != "LEFT_Z":
                row = printed_by_op[ops[0]]
                check(int(row[2]) == profile["final"], "option_table_DFA_state_exact", {"table": name, "operations": ops})
        table["rows"].append(record)
    for (left, left_ops), (right, right_ops) in combinations(grouped.items(), 2):
        result = collision(left, right, domain)
        result.update({"left_operations": left_ops, "right_operations": right_ops})
        check(not result["has_domain_solution"], "no_whole_domain_row_collision", {"table": name, **result})
        table["collisions"].append(result)
    table["counts"] = {"raw_operations": len(raw), "distinct_rows": len(grouped),
                        "distinct_row_pairs": len(table["collisions"]),
                        "canonical_profiles": len(grouped) if profile_rows is not None else 0,
                        "zero_rows": sum(row.get("is_zero", False) for row in table["rows"])}
    EVIDENCE["tables"].append(table)
    print("TABLE", name, json.dumps(table["counts"], sort_keys=True))
    return table, raw


def source_anchor(old, name, snippet):
    check(snippet in old[name], "exact_source_contract_anchor", {"source": name, "snippet": snippet})
    offset = old[name].index(snippet)
    return {"source": "research/" + name, "source_sha256": SOURCES[name],
            "start_line": old[name][:offset].count("\n") + 1,
            "literal_excerpt": snippet}


def contracts(old):
    bindings = {}
    specs = {
        "OLD_T_TWO": ("CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md", "(1,1,0,0,0,d,1,0)", 2,
                      ["Return to T_d=(1,1,0,0,0,d,1,0), odd d>=3.",
                       r"\boxed{G(T_d)=2\quad(d\ge3\text{ odd}).}\tag{12}"]),
        "OLD_WJ_ONE": ("CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md", "(2,1,0,0,d,1)", 1,
                       ["Wj_d&=(2,1,0,0,d,1)",
                        r"\boxed{G(Wv_d)=G(Wj_d)=G(Wp_d)=1\quad(d\ge3\text{ odd}).} \tag{4}",
                        "### 4.2 Wj: `(2,1,0,0,d,1)`\n\nDomain: odd d>=3."]),
        "OLD_CGAP_ONE": ("CRIM4_Q_D4_CGAP_OBSTRUCTION.md", "(1,1,0,0,1,d,1)", 1,
                         ["For odd integers d>=3, set", "C_d=(1,1,0,0,1,d,1)",
                          r"\boxed{G(C_d)=1,\qquad G(C^0_d)\ne1\quad(d\ge3\text{ odd}).}\tag{1}"]),
        "OLD_O_TERMINAL_ONE": ("CRIM4_Q_D4_O_TWO_REDUCTION.md", "(1,1,1,0,0,1,d,1,0)", 1,
                               ["For every odd integer d>=3, define", "T_d=(1,1,1,0,0,1,d,1,0)",
                                "The accepted theorem is `G(T_d)=1`"]),
    }
    for key, (name, tuple_text, value, snippets) in specs.items():
        bindings[key] = {"tuple": position(tuple_text), "value": value, "domain": ODD,
                         "source_bindings": [source_anchor(old, name, s) for s in snippets]}
    EVIDENCE["accepted_contracts"] = {k: {"tuple": pos_text(v["tuple"]), "value": v["value"],
                                                     "domain": v["domain"].info(), "source_bindings": v["source_bindings"]}
                                               for k, v in bindings.items()}
    return bindings


def substitution(contract_name, contract, target, parameter, domain, occurrence):
    expected = tuple(Aff(value.a * parameter.a, value.a * parameter.b + value.b) for value in contract["tuple"])
    check(expected == target, "contract_exact_tuple_substitution", {"contract": contract_name, "target": pos_text(target)})
    target_minimum = parameter.value(domain.minimum)
    check(parameter.a >= 0 and target_minimum >= contract["domain"].minimum,
          "contract_lower_bound_on_whole_domain", {"contract": contract_name, "target_minimum": target_minimum})
    check((parameter.a * domain.parity + parameter.b) % 2 == contract["domain"].parity,
          "contract_parity_on_whole_domain", {"contract": contract_name, "parameter": parameter.text(domain.symbol)})
    record = {"occurrence": occurrence, "contract": contract_name, "source_domain": domain.info(),
              "parameter_substitution": parameter.text(domain.symbol), "target_minimum": target_minimum,
              "target_tuple": pos_text(target, domain.symbol), "value": contract["value"]}
    EVIDENCE["contract_applications"].append(record)
    print("CONTRACT", json.dumps(record, sort_keys=True))
    return contract["value"]


def edge(name, source, operation, target, domain, role):
    actual = one_move(source, operation, domain)
    check(actual == target, "actual_single_move_reply", {"name": name, "actual": pos_text(actual), "target": pos_text(target)})
    record = {"name": name, "source": pos_text(source, domain.symbol), "operation": operation,
              "target": pos_text(target, domain.symbol), "domain": domain.info(), "role": role}
    EVIDENCE["edges"].append(record)
    print("EDGE", name, record["source"], operation, record["target"])
    return record


def mex_one(table, exclusions, exact_overrides=None):
    exact_overrides = exact_overrides or {}
    zero_witnesses, certificates = [], []
    for row in table["rows"]:
        key = row["operations"][0]
        if row["is_zero"]:
            zero_witnesses.append(key)
            certificates.append({"operations": row["operations"], "exact_value": 0,
                                 "reason": "accepting DFA whole-domain identity"})
        elif key in exact_overrides:
            val, reason = exact_overrides[key]
            check(val != 1, "exact_positive_row_avoids_one", {"row": key, "value": val})
            certificates.append({"operations": row["operations"], "exact_value": val, "reason": reason})
        else:
            check(key in exclusions, "every_nonzero_row_has_actual_value_one_reply", {"table": table["name"], "row": key})
            certificates.append({"operations": row["operations"], "forbidden_value": 1, "reason": exclusions[key]})
    check(bool(zero_witnesses), "mex_has_zero_witness", {"table": table["name"], "witnesses": zero_witnesses})
    record = {"table": table["name"], "conclusion": 1, "zero_witnesses": zero_witnesses,
              "complete_option_certificates": certificates,
              "rule": "every legal child avoids 1, and at least one legal child has exact value 0"}
    if all("exact_value" in cert for cert in certificates):
        record["exact_option_value_set"] = sorted({cert["exact_value"] for cert in certificates})
    EVIDENCE["mex"].append(record)
    print("MEX", table["name"], "=1; zero witnesses", ",".join(zero_witnesses),
          "; covered distinct rows", len(certificates))
    return 1


def run(args):
    proof, old = read_sources(args)
    left, right, main = [proof[name] for name in PROOFS]
    trans, accepting = read_dfa_ast(old["crim4_family_automaton_check.py"])
    for snippet in ["E^(c_1) N E^(c_2) N ... E^(c_r) N",
                    "Decrease any positive increment by one, trimming leading zeros if the first increment becomes zero.",
                    "Merge any adjacent pair of increments by replacing them with their sum.", "Delete the last increment."]:
        source_anchor(old, "CRIM4_COMPOSITION_GAME.md", snippet)
    bindings = contracts(old)
    Z = position("(2,1,0,0,0,d,1,0)")
    J = position("(2,1,0,0,0,d,1,1)")
    R = position("(2,0,0,1,d,0,0)")
    U = position("(2,1,0,0,1,d,0,0)")
    ZR = position("(1,1,0,0,1,d,0,0)")
    E = position("(2,1,0,0,1,d,0,1)")
    V = position("(2,1,0,0,1,d,1,1)")
    O = position("(1,1,1,0,0,1,d,1,1)")
    X = position("(1,1,1,1,1,1,d,1,1)")
    H = position("(1,1,1,0,1,1,d,1,1)")
    EVIDENCE["named_expansion_registry"] = {"LEFT_Z": pos_text(Z), "RIGHT_R": pos_text(R),
                                            "RIGHT_U": pos_text(U), "V12": pos_text(V),
                                            "ACCEPTED_O_SCOPE": pos_text(O), "ORIGINAL_X_SCOPE": pos_text(X)}

    ztable, zraw = verify_table("LEFT_Z", Z, ODD, select_table(left, "Operation(s)"),
                               select_table(left, "Operations"), trans, accepting, 12, 8)
    tvalue = substitution("OLD_T_TWO", bindings["OLD_T_TWO"], zraw["D1"], Aff(1, 0), ODD, "LEFT_Z.D1")
    mex_one(ztable, {}, {"D1": (tvalue, "OLD_T_TWO at the identical odd d>=3")})
    edge("LEFT_J_D8_TO_Z", J, "D8", Z, ODD, "new_no_one_reply")
    edge("V_D5_TO_J", V, "D5", J, ODD, "parent_identification")

    rtable, rraw = verify_table("RIGHT_R", R, ODD, select_table(right, "R operation(s)"),
                               select_table(right, "Operation(s)", 0), trans, accepting, 10, 6)
    mex_one(rtable, {})
    edge("RIGHT_ZR_M12_TO_R", ZR, "M12", R, ODD, "new_no_one_reply")
    utable, uraw = verify_table("RIGHT_U", U, ODD, select_table(right, "U operation(s)"),
                               select_table(right, "Operation(s)", 1), trans, accepting, 12, 8)
    check(uraw["D1"] == ZR, "right_nonP_child_identity")
    mex_one(utable, {"D1": "RIGHT_ZR_M12_TO_R; independently completed RIGHT_R mex=1"})
    edge("RIGHT_E_D8_TO_U", E, "D8", U, ODD, "new_no_one_reply")
    Fc = position("(2,1,0,0,1,c,1)", "c")
    Wc = position("(2,1,0,0,c+1,1)", "c")
    edge("RIGHT_FEVEN_M56_TO_WJ", Fc, "M56", Wc, EVEN, "old_one_contract_reply")
    substitution("OLD_WJ_ONE", bindings["OLD_WJ_ONE"], Wc, Aff(1, 1), EVEN, "RIGHT_FEVEN.reply")
    edge("V_D7_TO_E", V, "D7", E, ODD, "parent_identification")
    Fshift = position("(2,1,0,0,1,d+1,1)")
    edge("V_M67_TO_FSHIFT", V, "M67", Fshift, ODD, "parent_identification")
    check((ODD.parity + 1) % 2 == EVEN.parity and ODD.minimum + 1 == EVEN.minimum,
          "parent_to_even_domain_entire_domain", {"c": "d+1", "minimum_c": 4})

    vtable, vraw = verify_table("V12", V, ODD, select_table(main, "V12 operation(s)"),
                               select_table(main, "Operation(s)"), trans, accepting, 14, 12)
    check(vraw["D5"] == J and vraw["D7"] == E and vraw["M67"] == Fshift, "parent_reply_sources_are_actual_children")
    Wshift = position("(2,1,0,0,d+2,1)")
    edge("V_FSHIFT_M56_TO_WJSHIFT", Fshift, "M56", Wshift, ODD, "old_one_contract_reply")
    substitution("OLD_WJ_ONE", bindings["OLD_WJ_ONE"], Wshift, Aff(1, 2), ODD, "V12.M67.reply")
    Cgap = position("(1,1,0,0,1,d,1)")
    edge("V_DROP_D1_TO_CGAP", vraw["drop"], "D1", Cgap, ODD, "old_one_contract_reply")
    substitution("OLD_CGAP_ONE", bindings["OLD_CGAP_ONE"], Cgap, Aff(1, 0), ODD, "V12.drop.reply")
    for name, target in [("NEW_LEFT_Z_ONE", Z), ("NEW_RIGHT_U_ONE", U)]:
        substitution(name, {"tuple": target, "value": 1, "domain": ODD}, target, Aff(1, 0), ODD, "V12." + name)
    mex_one(vtable, {"D5": "LEFT_J_D8_TO_Z; LEFT_Z mex=1",
                    "D7": "RIGHT_E_D8_TO_U; RIGHT_U mex=1",
                    "M67": "V_FSHIFT_M56_TO_WJSHIFT; OLD_WJ_ONE at d+2>=5 odd",
                    "drop": "V_DROP_D1_TO_CGAP; OLD_CGAP_ONE at d>=3 odd"})
    edge("O_M12_TO_V", O, "M12", V, ODD, "exactly_one_new_O_closure")

    old_o = old["CRIM4_Q_D4_O_TWO_REDUCTION.md"]
    otable, oraw = verify_table("ACCEPTED_O_SCOPE", O, ODD, select_table(old_o, "O operation(s)"),
                               select_table(old_o, "O row"), trans, accepting, 16, 14, context=True, old_profile=True)
    xtable, xraw = verify_table("ORIGINAL_X_SCOPE", X, ODD, None, None, trans, accepting, 18, 18, context=True)
    check(oraw["M12"] == V and xraw["M12"] != V, "local_O_M12_distinct_from_original_M12",
          {"O_M12": pos_text(oraw["M12"]), "original_M12": pos_text(xraw["M12"])})
    check(xraw["D4"] == H, "original_D4_exact_H")
    edge("H_D5_TO_O", H, "D5", O, ODD, "orientation_only_no_original_parent_closure")
    q33 = old["CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md"].split("## 33. Shared even replies", 1)[1].split("## 34.", 1)[0]
    accepted_residual = select_table(q33, "O operation")
    old_residual = {row[0]: position(row[1]) for row in accepted_residual}
    check(set(old_residual) == {"D2", "D8", "M12", "M89"}, "old_exact_four_noncentral_residuals", sorted(old_residual))
    check(all(oraw[label] == child for label, child in old_residual.items()), "old_residuals_are_literal_O_children")
    new_residual = {row[0]: position(row[1]) for row in select_table(main, "Remaining O operation")}
    reduced = {label: child for label, child in old_residual.items() if label != "M12"}
    check(new_residual == reduced, "remove_exactly_local_M12", sorted(new_residual))
    central = position("(1,1,1,0,0,1,d-1,1,1)")
    predecessor = position("(1,1,1,0,0,1,d-2,1,1)")
    check(oraw["D7"] == central, "central_child_exact_identity")
    edge("O_CENTRAL_D7_TO_PREDECESSOR", central, "D7", predecessor, ODD, "conditional_induction_reply_only")
    O1 = tuple(Aff(0, value.value(1)) for value in O)
    predecessor_at3 = tuple(Aff(0, value.value(3)) for value in predecessor)
    check(predecessor_at3 == O1, "actual_central_endpoint_target_is_O1", pos_text(O1))
    canonical_O1 = "".join("E" * value.b + "N" for value in O1)
    conjugate_word = canonical_O1[::-1].translate(str.maketrans("EN", "NE"))
    accepted_O1_conjugate = position("(1,1,1,1,3,1,1)")
    expected_word = "".join("E" * value.b + "N" for value in accepted_O1_conjugate)
    check(conjugate_word == expected_word, "actual_O1_fixed_conjugation", {"word": canonical_O1, "conjugate": conjugate_word})
    base_anchor = source_anchor(old, "CRIM4_Q_D4_O_TWO_REDUCTION.md", r"\boxed{G(O_1)=2.}\tag{4}")
    terminal_value = substitution("OLD_O_TERMINAL_ONE", bindings["OLD_O_TERMINAL_ONE"], oraw["D9"], Aff(1, 0), ODD, "O_scope.D9")
    check(terminal_value == 1, "O_one_witness_retained")
    zero_o_ops = {op for row in otable["rows"] if row["is_zero"] for op in row["operations"]}
    check(zero_o_ops == {"D1", "drop"}, "O_zero_witnesses_reconstructed", sorted(zero_o_ops))
    old_known_no_two = {"D1", "D3", "D6", "D9", "M23", "M34", "M45", "M56", "M67", "M78", "drop"}
    check(set(oraw) - old_known_no_two == set(old_residual) | {"D7"}, "old_complete_mex_scope_partition")
    check(set(oraw) - (old_known_no_two | {"M12"}) == set(new_residual) | {"D7"}, "new_complete_mex_scope_partition")
    for snippet in ["13/18 closed for odd d>=5", "D3,D4,D5,M23,M45 open; at d=3 D7 also remains open, hence 12/18."]:
        source_anchor(old, "CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md", snippet)
    original_open = {"D3", "D4", "D5", "M23", "M45"}
    original_endpoint_open = original_open | {"D7"}
    check(original_open <= set(xraw) and len(xraw) - len(original_open) == 13,
          "original_parent_stable_scope_13_of_18")
    check(original_endpoint_open <= set(xraw) and len(xraw) - len(original_endpoint_open) == 12,
          "original_parent_endpoint_scope_12_of_18")
    check(Aff(1, -2).value(5) >= 3 and (1 - 2) % 2 == 1 and -2 < 0,
          "central_strict_descent_domain_for_d_ge5", {"target": "d-2", "minimum": 3, "rank_decrease": 1})
    EVIDENCE["parent_scope"] = {
        "old_noncentral": sorted(old_residual), "removed_only": "M12", "new_noncentral": sorted(new_residual),
        "general_pointwise_conditions": ["central D7", *sorted(new_residual)],
        "d3_pointwise_conditions": sorted(new_residual), "base_O1": base_anchor,
        "global_equivalence": "all odd d>=3: O_d=2 iff all three noncentral exclusions hold universally; neither side is established",
        "induction": {"d": "3+2*n", "predecessor": "1+2*n", "n0_target": "O1=2 accepted",
                      "n_ge1_predecessor_rank": "n-1<n", "conditional_only": True},
        "original_parent": {"raw_distinct_children": 18, "odd_d_ge5_closed": 13,
                            "odd_d_ge5_open": sorted(original_open), "d3_closed": 12,
                            "d3_open": sorted(original_endpoint_open), "unchanged": True},
        "unproved": ["O=2", "original D4", "original-parent equality", "general Q=3", "staircase formula"],
    }
    for filename, text in proof.items():
        for table in markdown_tables(text):
            for row in table["rows"]:
                if len(row) > 1 and re.fullmatch(r"[0-9a-f]{64}", row[1]):
                    candidates = re.findall(r"(?:research/)?([A-Za-z0-9_]+\.(?:md|py))", row[0])
                    if candidates:
                        source_name = candidates[0]
                        expected = SOURCES.get(source_name, PROOFS.get(source_name))
                        check(expected is not None and expected == row[1], "manuscript_source_or_companion_hash_binding",
                              {"manuscript": filename, "source": source_name, "sha256": row[1]})
    new_tables = [t for t in EVIDENCE["tables"] if t["scope"] == "new_mathematics"]
    context_tables = [t for t in EVIDENCE["tables"] if t["scope"] != "new_mathematics"]
    def totals(tables):
        return {key: sum(t["counts"][key] for t in tables)
                for key in ["raw_operations", "distinct_rows", "distinct_row_pairs", "canonical_profiles", "zero_rows"]}
    EVIDENCE["counts"] = {"new_tables": len(new_tables), "new_mathematics": totals(new_tables),
                          "context_tables": len(context_tables), "accepted_parent_context": totals(context_tables),
                          "explicit_single_move_edges": len(EVIDENCE["edges"]),
                          "contract_application_records": len(EVIDENCE["contract_applications"]),
                          "new_complete_mex_arguments": len(EVIDENCE["mex"]),
                          "parameter_samples": 0, "SG_evaluations": 0, "recursive_expansions": 0}
    check(EVIDENCE["counts"]["new_mathematics"] == {"raw_operations": 48, "distinct_rows": 34,
          "distinct_row_pairs": 137, "canonical_profiles": 34, "zero_rows": 28}, "new_exact_denominators", EVIDENCE["counts"])
    EVIDENCE["result"] = "PASS exact mathematical obligations relative to fixed accepted contracts"
    print("RESULT", EVIDENCE["result"])
    print("COUNTS", json.dumps(EVIDENCE["counts"], sort_keys=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--proof-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    args.repo = args.repo.resolve()
    args.proof_dir = args.proof_dir.resolve()
    args.output_dir = args.output_dir.resolve()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    EVIDENCE["verifier_argv"] = sys.argv
    EVIDENCE["resolved_arguments"] = {key: str(value) for key, value in vars(args).items()}
    exit_code = 0
    try:
        run(args)
    except Exception as exc:
        exit_code = 1
        EVIDENCE["result"] = "FAIL"
        EVIDENCE["exception"] = repr(exc)
        traceback.print_exc()
    EVIDENCE["exit_code"] = exit_code
    (args.output_dir / "symbolic_evidence.json").write_text(json.dumps(EVIDENCE, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    ledger = {"accepted_pin": PIN, "sources": EVIDENCE["source_ledger"]}
    (args.output_dir / "sources_hash_ledger.json").write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
