#!/usr/bin/env python3
"""Independent, bounded symbolic verification of the frozen original-D3 A note.

Reads the frozen mathematical note and git-show source contracts only.  It never
imports or executes an old checker, computes an SG value, searches a game tree,
or samples a parameter range.  Old exact-value theorems remain accepted inputs.
"""
import argparse
import ast
import hashlib
import itertools
import json
from pathlib import Path
import re
import subprocess
import sys
import traceback
from datetime import datetime, timezone
from fractions import Fraction

PIN = "ee122279bf7c7bce1fcaefb3719df269100e0562"
PROOF_NAME = "CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md"
PROOF_SHA = "033187404c5da243c7f966877d5ed0c2080d2bc12e65c69a8a60c2a47f3d3876"
SOURCES = {
    "CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
    "CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md": "9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415",
    "CRIM4_Q_ORIGINAL_D4_REDUCTION.md": "4d6772fd03b26fefc29dfd0e04d8a343071adc7e9c65780b1f1e4c74e1a6c7f8",
    "CRIM4_Q_D4_O_D3_REPLY.md": "cf205ab8428ce7408a48771235175858750c9a32f306db5f232b0445df622806",
    "CRIM4_Q_FOUR_LEFT_BASE_D3.md": "d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd",
    "CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md": "e6877709bc1a9375f060bace5948c084d076a6ff908dcd7494ab291996b0e86b",
    "CRIM4_Q_O_M89_REPLY_TWO.md": "e1226d68188656651ff6f6c11dfb147c45410340b1533a86d041a72cecfe210c",
    "CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md": "75a0fd27aed04f1a5e29475d3c447eb7737306546963f5161821dfd39c3730e2",
}


def now():
    return datetime.now(timezone.utc).isoformat()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def aexpr(text):
    """Parse only an integer affine expression in d, as (coefficient, constant)."""
    def visit(node):
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return (0, node.value)
        if isinstance(node, ast.Name) and node.id == "d":
            return (1, 0)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            x = visit(node.operand)
            return (-x[0], -x[1])
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub)):
            left, right = visit(node.left), visit(node.right)
            sign = 1 if isinstance(node.op, ast.Add) else -1
            return (left[0] + sign * right[0], left[1] + sign * right[1])
        raise ValueError("Not an allowed affine expression: " + text)
    return visit(ast.parse(text.strip(), mode="eval").body)


def tup(text):
    return tuple(aexpr(item) for item in text.strip("() ").split(","))


def plus(x, y):
    return (x[0] + y[0], x[1] + y[1])


def at(x, d):
    return x[0] * d + x[1]


def min_on_ray(x, low):
    require(x[0] >= 0, "Unbounded-negative coordinate cannot use this domain check")
    return at(x, low)


def substitute(t, d):
    return tuple((0, at(x, d)) for x in t)


def fmt(x):
    k, b = x
    if not k:
        return str(b)
    head = "d" if k == 1 else "-d" if k == -1 else str(k) + "*d"
    return head + ("+" + str(b) if b > 0 else str(b) if b < 0 else "")


def show(t):
    return "(" + ",".join(fmt(x) for x in t) + ")"


def move(source, operation, low=3):
    """Apply exactly one specified literal operation, with uniform legality."""
    require(min_on_ray(source[0], low) > 0, "Noncanonical source")
    require(all(min_on_ray(x, low) >= 0 for x in source), "Negative source coordinate")
    answer = list(source)
    if operation.startswith("D"):
        i = int(operation[1:]) - 1
        require(min_on_ray(answer[i], low) > 0, "Illegal decrement " + operation)
        answer[i] = plus(answer[i], (0, -1))
        while answer and answer[0] == (0, 0):
            answer.pop(0)
        require(not answer or min_on_ray(answer[0], low) > 0,
                "Unsplit boundary-dependent leading trim")
    elif operation.startswith("M"):
        m = re.fullmatch(r"M([1-9])([1-9])", operation)
        require(m is not None, "Bad merge name")
        i, j = int(m[1]) - 1, int(m[2]) - 1
        require(j == i + 1 and j < len(answer), "Nonadjacent merge")
        answer[i:j + 1] = [plus(answer[i], answer[j])]
    elif operation == "drop":
        answer.pop()
    else:
        raise ValueError(operation)
    return tuple(answer)


def build_a_table(source):
    """The only complete game option table constructed by this program."""
    result = []
    for i, x in enumerate(source, 1):
        minimum = min_on_ray(x, 3)
        if minimum > 0:
            op = "D" + str(i)
            result.append((op, move(source, op)))
        else:
            require(x == (0, 0), "Parameter-dependent move legality not admitted")
    for i in range(1, len(source)):
        op = "M" + str(i) + str(i + 1)
        result.append((op, move(source, op)))
    result.append(("drop", move(source, "drop")))
    return result


def operations(text):
    return tuple(re.findall(r"D[1-9]|M[1-9][1-9]|drop", text))


def section(text, start, end):
    return text.split(start, 1)[1].split(end, 1)[0]


def md_rows(text):
    for line in text.splitlines():
        if line.startswith("|"):
            yield [part.strip() for part in line.strip("|").split("|")]


def pair_solution(left, right):
    if len(left) != len(right):
        return {"solution": "empty", "reason": "different tuple lengths"}
    equations = [(a[0] - b[0], a[1] - b[1]) for a, b in zip(left, right)]
    roots = set()
    contradiction = False
    for k, b in equations:
        if not k:
            contradiction |= bool(b)
        else:
            roots.add(Fraction(-b, k))
    detail = {"coordinate_equations_kd_plus_b": equations,
              "candidate_roots": [str(q) for q in sorted(roots)]}
    if contradiction or len(roots) > 1:
        return dict(detail, solution="empty", reason="inconsistent coordinate equations")
    if not roots:
        raise AssertionError("Two supposedly distinct rows are identical affine tuples")
    q = next(iter(roots))
    admitted = q.denominator == 1 and q >= 3 and q.numerator % 2 == 1
    require(not admitted, "Hidden collision at d=" + str(q))
    return dict(detail, solution="singleton outside odd d>=3", root=str(q),
                domain_intersection="empty")


def literal_dfa(source):
    transitions = accepting = None
    for node in ast.parse(source).body:
        if not isinstance(node, ast.Assign):
            continue
        names = [t.id for t in node.targets if isinstance(t, ast.Name)]
        if "TRANSITIONS" in names:
            transitions = ast.literal_eval(node.value)
        elif "ACCEPTING" in names:
            v = node.value
            require(isinstance(v, ast.Call) and isinstance(v.func, ast.Name)
                    and v.func.id == "frozenset" and len(v.args) == 1,
                    "Unexpected accepting-data syntax")
            accepting = frozenset(ast.literal_eval(v.args[0]))
    require(len(transitions) == 17 and all(len(row) == 2 for row in transitions), "DFA dimensions")
    require(all(0 <= q < 17 for row in transitions for q in row), "DFA range")
    require(accepting == {0, 1, 2, 4, 10, 14, 16}, "Accepted-state mismatch")
    return transitions, accepting


def run_word(transitions, q, word):
    require(set(word) <= {"E", "N"}, "Nonword character")
    for ch in word:
        q = transitions[q][0 if ch == "E" else 1]
    return q


def fixed_word(t):
    require(all(k == 0 and b >= 0 for k, b in t), "Not a fixed nonnegative tuple")
    return "".join("E" * b + "N" for k, b in t)


def profile(t, transitions):
    variable = [i for i, (k, _) in enumerate(t) if k]
    require(len(variable) == 1 and t[variable[0]][0] == 1, "Not one d-run")
    i = variable[0]
    u, v = fixed_word(t[:i]), "N" + fixed_word(t[i + 1:])
    seed = 3 + t[i][1]
    require(seed >= 1, "Invalid E-run seed")
    q = run_word(transitions, 0, u)
    r = run_word(transitions, q, "E" * seed)
    ee = run_word(transitions, r, "EE")
    require(r == ee, "EE identity fails")
    final = run_word(transitions, r, v)
    return dict(u=u, q=q, seed_exponent=seed, r=r, ee=ee, v=v, final=final,
                all_domain_reason="d=3+2n, n>=0; each additional EE fixes r")


def source_excerpt(text, needle, label):
    require(needle in text, "Missing exact old-contract text: " + label)
    begin = text.index(needle)
    line = text.count("\n", 0, begin) + 1
    return {"label": label, "start_line": line, "exact_text": needle}


def verify(args, record):
    proof_bytes = (args.proof_dir / PROOF_NAME).read_bytes()
    require(sha(proof_bytes) == PROOF_SHA, "Frozen proof hash mismatch before decoding")
    proof = proof_bytes.decode()
    record["proof"] = {"path": str(args.proof_dir / PROOF_NAME), "sha256": sha(proof_bytes)}
    sources = {}
    record["source_bindings"] = []
    for name, expected in SOURCES.items():
        argv = ["git", "-C", str(args.repo), "show", PIN + ":research/" + name]
        p = subprocess.run(argv, capture_output=True)
        require(p.returncode == 0, "git show failed: " + name)
        require(sha(p.stdout) == expected, "Old-source hash mismatch: " + name)
        sources[name] = p.stdout.decode()
        record["source_bindings"].append(dict(name=name, argv=argv, exit_code=p.returncode,
                                            stderr=p.stderr.decode(), sha256=sha(p.stdout)))
    tr, accepting = literal_dfa(sources["crim4_family_automaton_check.py"])
    record["dfa_literal"] = dict(initial=0, columns=["E", "N"], transitions=tr,
                                 accepting=sorted(accepting), old_program_executed=False)

    A = tup("1,1,0,0,1,1,d,1,1")
    raw = build_a_table(A)
    grouped = {}
    for op, child in raw:
        grouped.setdefault(child, []).append(op)
    generated = {tuple(ops): child for child, ops in grouped.items()}
    claimed = {}
    for cells in md_rows(section(proof, "## 2.", "## 3.")):
        ops = operations(cells[0])
        if not ops:
            continue
        candidates = [s for s in re.findall(r"\(([^()]*)\)", cells[1]) if "," in s]
        require(len(candidates) == 1, "Ambiguous table child tuple")
        require(ops not in claimed, "Duplicate manuscript row")
        claimed[ops] = {"tuple": tup(candidates[0]), "state": int(cells[2])}
    require(set(generated) == set(claimed), "Operation-group coverage mismatch")
    for ops, child in generated.items():
        require(child == claimed[ops]["tuple"], "Wrong tuple for " + str(ops))
    require(len(raw) == 16 and len(generated) == 14, "16/14 counts fail")
    require([ops for ops in generated if len(ops) > 1] == [("M23", "M34", "M45")],
            "Unexpected identically equal operation group")
    record["raw_operations"] = [{"operation": op, "tuple": show(t)} for op, t in raw]
    record["pairwise_affine_checks"] = []
    for (oa, ta), (ob, tb) in itertools.combinations(generated.items(), 2):
        detail = pair_solution(ta, tb)
        record["pairwise_affine_checks"].append(dict(left=oa, right=ob, **detail))
    require(len(record["pairwise_affine_checks"]) == 91, "91 pair count")

    printed_profiles = {}
    for cells in md_rows(section(proof, "## 7.", "## 8.")):
        ops = operations(cells[0])
        if not ops:
            continue
        printed_profiles[ops] = dict(u=cells[1].strip("`"), q=int(cells[2]),
                                    seed_exponent=int(cells[3]), r=int(cells[4]),
                                    ee=int(cells[5]), v=cells[6].strip("`"), final=int(cells[7]))
    require(set(printed_profiles) == set(generated), "Profile coverage")
    record["rows_and_profiles"] = []
    zero_rows = []
    for ops, child in generated.items():
        pr = profile(child, tr)
        require(all(pr[k] == v for k, v in printed_profiles[ops].items()), "Profile mismatch " + str(ops))
        require(pr["final"] == claimed[ops]["state"], "Table/profile state mismatch")
        if pr["final"] in accepting:
            zero_rows.append(ops)
        record["rows_and_profiles"].append(dict(operations=ops, tuple=show(child),
                                                is_P=pr["final"] in accepting, **pr))
    require(zero_rows == [("D1",), ("drop",)], "Wrong zero rows")

    def child(op):
        return next(t for ops, t in generated.items() if op in ops)

    edges = [
        ("original D3 source to A", tup("1,1,0,1,1,1,d,1,1"), "D4", A, 3, "odd d>=3"),
        ("A-D5 child to old K", child("D5"), "drop", tup("1,1,0,0,0,1,d,1"), 3, "odd d>=3"),
        ("common zero-merge child to old four-left", child("M23"), "M23", tup("1,1,1,1,d,1,1"), 3, "odd d>=3"),
        ("central to smaller A", child("D7"), "D7", tup("1,1,0,0,1,1,d-2,1,1"), 5, "odd d>=5"),
        ("actual C2 to actual A1", substitute(child("D7"), 3), "D7", substitute(A, 1), 3, "fixed tuples"),
    ]
    record["specified_edges"] = []
    for label, source, op, target, low, domain in edges:
        result = move(source, op, low)
        require(result == target, "Edge mismatch: " + label)
        record["specified_edges"].append(dict(label=label, source=show(source), operation=op,
                                               actual_result=show(result), expected_target=show(target),
                                               domain=domain, coordinate_minimum=(min_on_ray(source[int(op[1:])-1], low) if op.startswith("D") else None)))

    mu = tup("1,1,0,0,1,1")
    increments = [b for k, b in mu]
    running, bottom_rows = 0, []
    for value in increments:
        running += value
        bottom_rows.append(running)
    rows = bottom_rows[::-1]
    columns = [sum(r >= j for r in rows) for j in range(1, max(rows) + 1)]
    require(rows == [4, 3, 2, 2, 2, 1] and columns == [6, 5, 2, 1], "Incorrect OAE geometry")
    require(all(x % 2 == 0 for x in rows[::2] + columns[::2]), "Prefix is not OAE")
    suffix = tup("d,1,0")
    require(mu + suffix == child("D9"), "Specific OAE suffix target does not match")
    record["specified_oae_prefix"] = dict(tuple=show(mu), word=fixed_word(mu), rows_top_to_bottom=rows,
                                          columns_left_to_right=columns, odd_rows=rows[::2],
                                          odd_columns=columns[::2], suffix=show(suffix), n=1,
                                          target=show(child("D9")), domain="odd d>=3; odd n=1")

    A1 = substitute(A, 1)
    I3 = tup("1,1,1,1,1,3,1")
    w1, wi = fixed_word(A1), fixed_word(I3)
    conjugate = w1[::-1].translate(str.maketrans("EN", "NE"))
    require(w1 == "ENENNNENENENENEN" and wi == "ENENENENENEEENEN", "Displayed fixed words")
    require(conjugate == wi, "A1 conjugacy fails")
    require("`" + w1 + "`" in proof and "`" + wi + "`" in proof, "Proof word binding")
    old_O1_target = tup("1,1,1,1,3,1,1")
    require(I3 != old_O1_target, "Improper identification of the old O1 target with I3")
    record["one_new_fixed_conjugacy"] = dict(source=show(A1), target=show(I3), word_source=w1,
                                             word_target=wi, reversed_swapped=conjugate,
                                             old_O1_conjugate_input=show(old_O1_target), distinct=True)

    # Check exact textual source contracts; their proofs are accepted inputs,
    # not reexecuted, expanded, or certified by this program.
    contract_texts = [
        ("CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md", "**Theorem 3.** If $\\mu$ is OAE, including the empty partition, then\n$$\n\\boxed{\nG\\bigl(\\mu\\diamond Y_d(n)\\bigr)=1\n\\quad(d\\ge3\\text{ odd},\\ n\\ge1\\text{ odd}).\n}", "specific suffix lift"),
        ("CRIM4_Q_ORIGINAL_D4_REDUCTION.md", "Its exact prefix mu=(1,1,0,0,1,1) has word ENEN|NN|ENEN, top-to-bottom rows (4,3,2,2,2,1) and column heights (6,5,2,1).", "same exact OAE prefix"),
        ("CRIM4_Q_D4_O_D3_REPLY.md", "K^{O3}_d=(1,1,0,0,0,1,d,1).$$", "K full tuple"),
        ("CRIM4_Q_D4_O_D3_REPLY.md", "$$\\boxed{G(K^{O3}_d)=2,\\qquad G(U^{O3}_d)\\ne2\n\\quad(d\\ge3\\text{ odd}).}\\tag{1}$$", "K exact value and d=3 included"),
        ("CRIM4_Q_FOUR_LEFT_BASE_D3.md", "\\boxed{G(X_3(4,2))=2,\\qquad\nG(X_d(4,2))=2\\quad(d\\ge3\\text{ odd}).}", "four-left actual endpoint and full domain"),
        ("CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md", "$$\\boxed{G(I_d)\\ge2\\quad(d\\ge3\\text{ odd}),}\\tag{1}$$", "I lower bound only"),
        ("CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md", "$$\\boxed{G(I_3)=2\\iff\nG(U_3)\\ne2,\\ G(V_3)\\ne2,\\ G(W_3)\\ne2,\\ G(K_*)\\ne2.}\\tag{3}$$", "I3 equality remains conditional"),
        ("CRIM4_Q_O_M89_REPLY_TWO.md", "O_1=(1,1,1,0,0,1,1,1,1)\\cong(1,1,1,1,3,1,1)=X_3(4,2),\n\\qquad G(O_1)=2.", "accepted O1 base is different"),
        ("CRIM4_Q_O_M89_REPLY_TWO.md", "\\boxed{G(O_d)=2\\quad\\text{for every odd }d\\ge3.}\n\\tag{9}", "accepted O theorem"),
        ("CRIM4_Q_O_M89_REPLY_TWO.md", "| odd d>=5 | 15 of 18 | D3, M23, M45 |\n| d=3 | 14 of 18 | D3, D7, M23, M45 |", "unchanged accepted parent ledger"),
    ]
    record["accepted_contract_excerpts"] = [dict(source=name, **source_excerpt(sources[name], needle, label))
                                              for name, needle, label in contract_texts]
    record["exact_positive_calls"] = [
        dict(target=show(child("D9")), value=1, domain="odd d>=3; n=1 odd", source="Theorem 3; exact OAE prefix checked"),
        dict(target=show(edges[1][3]), value=2, domain="odd d>=3, including actual d=3", source="K^(O3) equation (1)"),
        dict(target=show(edges[2][3]), value=2, domain="odd d>=3, including separately proved d=3", source="FourLeftBase equation (1)"),
    ]

    settled = {( "D1",), ("D5",), ("D9",), ("M23", "M34", "M45"), ("drop",)}
    residual = set(generated) - settled
    central = ("D7",)
    expected_noncentral = {("D2",), ("D6",), ("D8",), ("M12",), ("M56",),
                           ("M67",), ("M78",), ("M89",)}
    require(len(settled) == 5 and len(residual) == 9, "5 settled/9 residual counts")
    require(residual - {central} == expected_noncentral, "Eight noncentral residual conditions")
    require(substitute(child("D7"), 3) == tup("1,1,0,0,1,1,2,1,1"), "Actual C2 boundary")
    rank = (Fraction(1, 2), Fraction(-3, 2))
    smaller_rank = (rank[0], rank[1] - 2 * rank[0])
    require(rank[0] - smaller_rank[0] == 0 and rank[1] - smaller_rank[1] == 1, "Rank descent")
    require(at((1, -2), 5) == 3 and at((1, -1), 5) == 4, "Central induction domain")
    record["conditional_structure"] = dict(
        settled_rows=[list(x) for x in generated if x in settled],
        pointwise_residual_rows=[list(x) for x in generated if x in residual],
        noncentral_rows=[list(x) for x in generated if x in expected_noncentral],
        rank="n=(d-3)/2", rank_of_smaller_A="n-1", induction_domain="odd d>=5",
        actual_base_A="A3", assumed_fixed_boundary=show(tup("1,1,0,0,1,1,2,1,1")),
        global_forward="Every noncentral Y is an A option; C2 is an A3 option.",
        global_reverse="Assume all eight exclusions and C2!=2; base by pointwise criterion; induct via central D7 to smaller A.",
        no_conditions_discharged=True, no_exact_A_value_asserted=True)

    shape_rows = []
    for ops, t in generated.items():
        require(len(t) in (8, 9), "Unexpected option length")
        if len(t) == 9:
            require(t[2] == (0, 0), "Nine-coordinate child lacks third-coordinate zero")
        shape_rows.append(dict(operations=ops, arity=len(t), third_coordinate=fmt(t[2])))
    record["literal_O_obstruction"] = dict(
        O_arity=9, O_third_coordinate=1, checked_A_rows=shape_rows,
        move_invariant="No move increases tuple length. A merge/drop shortens it. A nine-coordinate-preserving move is an untrimmed decrement and cannot increase coordinate 3 from 0 to 1.",
        scope="No literal A child, or single literal reply from an A child, equals any O_t; conjugate or deeper uses are not ruled out.",
        successor_tables_constructed=0)
    record["counts"] = dict(complete_tables=1, raw_operations=len(raw), distinct_rows=len(generated),
                              affine_pairs=len(record["pairwise_affine_checks"]), ee_profiles=len(generated),
                              specified_edges=len(edges), exact_oae_checks=1, new_fixed_conjugacies=1,
                              settled_rows=5, pointwise_conditions=9, universal_noncentral_conditions=8,
                              fixed_global_boundary_conditions=1, new_original_parent_closures=0)
    print("BOUND proof_sha256=" + PROOF_SHA + " pinned_sources=" + str(len(sources)))
    print("OBSERVED " + json.dumps(record["counts"], sort_keys=True))
    print("DFA_FINALS " + json.dumps({','.join(r['operations']): r['final'] for r in record['rows_and_profiles']}, sort_keys=True))
    print("SOURCE_DOMAINS odd_d_ge_3: exact_one, K_two, FourLeft_two; I3_lower_bound_only")
    print("SCOPE no_SG_evaluation no_game_tree no_parameter_sweep no_old_checker no_parent_closure")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--proof-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Refusing to overwrite existing output")
    program = Path(__file__).read_bytes()
    record = dict(start_utc=now(), argv=sys.argv, source_pin=PIN,
                  program_path=str(Path(__file__).resolve()), program_sha256=sha(program),
                  program_source=program.decode(), role="fresh independent verifier")
    exit_code = 0
    try:
        verify(args, record)
        record["structural_checks_completed"] = True
    except Exception:
        exit_code = 1
        record["structural_checks_completed"] = False
        record["exception_traceback"] = traceback.format_exc()
        traceback.print_exc()
    record.update(end_utc=now(), exit_code=exit_code)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8") as f:
        json.dump(record, f, indent=2)
        f.write("\n")
    print("RESULT " + str(args.output) + " sha256=" + sha(args.output.read_bytes()) + " exit_code=" + str(exit_code))
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
