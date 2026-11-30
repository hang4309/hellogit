"""Independent narrow review of the frozen D6 main manuscript.

This checks only the nine explicitly named one-step tables and individually
specified reply moves.  It does not evaluate SG values, expand descendants,
sample parameters, or run any pre-existing mathematical program.  The earlier
independent auxiliary judgment is imported by its sealed bytes, without rerun.
"""

from pathlib import Path
import hashlib
import json
import re
import subprocess

from review_symbolic_core import (
    FIXED_COMMIT, REPOSITORY, PN, tup, show, move, one_step,
    collision_groups, match_contract, oae_Y,
)


BASE = Path(__file__).resolve().parent
MANUSCRIPT = BASE / "frozen/CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md"
MAIN_SHA = "3a7f326d3cedd8170b53ccaa446e6c7d57d04e6d6d439e574d577e3e9f2db3a4"
AUX_SHA = "45b163fbb4c7951a0822659eb09737f31e5b6044fcd5147b267747a67b3e21de"
AUX_REVIEW_SHA = "926860962bc6db788e6c5138a42f1c7830adedd6a150e07873f6f38cd020e69c"
AUX_OBSERVATIONS_SHA = "0d57af86da32abd4843ba9d98ded660a4b61db9e886b6b07ee50556ed96752f1"
CORE_SHA = "674ce63d0c364732392704318c3d3eb9fb3377a24d059f2db6287c24696811d0"
NAMES = ["B", "Ev", "Ej", "Ep", "Wv", "Wj", "Wp", "A", "H"]

# Exact source contracts, transcribed by the reviewer from the accepted source
# statements, rather than inferred from DFA rejection or an author's run.
OLD_CONTRACTS = {
    "OldT": ("(2,1,0,d)", 3, "Four Part II Section 4 equation (4.3)"),
    "OldCRow": ("(1,1,0,0,d)", 1, "Four Part I Section 6 and II (0.1)"),
    "ThreeOddInterface": ("(1,1,1,d,1)", 1, "Three-left interface equation (1), odd branch"),
    "Ustar": ("(2,1,1,0,d,0)", 3, "Five-left odd terminal zero Section 2 equation (3)"),
    "EvenU": ("(2,1,1,0,d)", 0, "Six-left even row Section 2 equation (2), even domain"),
    "FourOddRow": ("(1,1,1,1,d)", 1, "Four Part II statement, odd branch"),
    "D8C": ("(1,1,1,1,1,0,d,0,0)", 3, "D8 support Section 5 family C"),
    "FiveEven": ("(1,1,1,1,1,d,1)", 4, "Five-left even interface equation (1), even domain"),
}

SOURCE_TEXT = {
    "Ev_d = E^v_(d-1), equation (3)": "Ev",
    "Ej_d = E^j_(d-1), equation (3)": "Ej",
    "Ep_d = E^p_(d-1), equation (3)": "Ep",
    "B_d, equation (3)": "B",
    "OldT, Four Part II (4.3)": "OldT",
    "OldCRow, Four Part I.6": "OldCRow",
    "ThreeOddInterface": "ThreeOddInterface",
    "Wv_d, equation (4)": "Wv",
    "Wj_d, equation (4)": "Wj",
    "Wp_d, equation (4)": "Wp",
    "Ustar, FiveLeftZero (3)": "Ustar",
    "EvenU at c=d+1>=4": "EvenU",
    "FourOddRow at t=d": "FourOddRow",
    "A_d, equation (5)": "A",
    "T1_d, separate support (2)": "T1",
    "T2_d, separate support (2)": "T2",
    "T3_d, separate support (2)": "T3",
    "T4_d, separate support (2)": "T4",
    "Old with prefix (1^4,0,0), equation (6)": "OldT5",
    "accepted D8 C_d, odd d>=3": "D8C",
    "FiveEven at c=d+1>=4": "FiveEven",
}


def checked_bytes(path, expected):
    b = path.read_bytes()
    assert hashlib.sha256(b).hexdigest() == expected, (str(path), hashlib.sha256(b).hexdigest())
    return b


def main():
    full_text = checked_bytes(MANUSCRIPT, MAIN_SHA).decode()
    text = full_text.split("## Appendix B.", 1)[0]
    checked_bytes(BASE / "review_symbolic_core.py", CORE_SHA)
    checked_bytes(BASE / "AUXILIARY_REVIEW.md", AUX_REVIEW_SHA)
    checked_bytes(BASE / "frozen/CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md", AUX_SHA)
    aux = json.loads(checked_bytes(BASE / "runs/auxiliary_v1/observations.json", AUX_OBSERVATIONS_SHA))
    assert aux["manuscript_sha256"] == AUX_SHA and AUX_SHA in text

    pn = PN()
    profiles = {}
    appendix = text.split("## Appendix A.", 1)[1]
    for line in appendix.splitlines():
        if re.match(r"\| p\d+ \|", line):
            c = [x.strip() for x in line.strip("|").split("|")]
            assert len(c) == 7
            profiles[c[0]] = dict(q=int(c[1]), exponent=int(c[2]), r=int(c[3]), EE=int(c[4]), tail=c[5].strip("`"), final=int(c[6]))
    assert set(profiles) == {f"p{i}" for i in range(1, 32)}

    source_rows = re.findall(r"^\| `?(research/[^`|]+)`? \| `([0-9a-f]{64})` \|$", full_text, re.M)
    assert len(source_rows) == 9
    actual_sources = {}
    for path, asserted_hash in source_rows:
        raw = subprocess.check_output(["git", "show", FIXED_COMMIT + ":" + path], cwd=REPOSITORY)
        digest = hashlib.sha256(raw).hexdigest()
        assert digest == asserted_hash, (path, digest, asserted_hash)
        actual_sources[path] = digest

    available = {name: {"shape": tup(shape), "minimum": minimum, "source": location} for name, (shape, minimum, location) in OLD_CONTRACTS.items()}
    for item in aux["families"]:
        if item["name"] in {"T1", "T2", "T3", "T4"}:
            available[item["name"]] = {"shape": tup(item["parent"]), "minimum": item["minimum"], "source": "sealed independent auxiliary review"}
    assert {"T1", "T2", "T3", "T4"} <= set(available)

    oae = oae_Y("(1,1,1,1,0,0,d,1,0)", 3, 6)
    prefix = [1, 1, 1, 1, 0, 0]
    cumulative, total = [], 0
    for x in prefix:
        total += x
        cumulative.append(total)
    rows = list(reversed(cumulative))
    columns = [sum(r >= j for r in rows) for j in range(1, total + 1)]
    word = "".join("E" * x + "N" for x in prefix)
    assert rows == [4, 4, 4, 3, 2, 1] and columns == [6, 5, 4, 3] and word == "ENENENENNN"
    oae.update(rows=rows, columns=columns, prefix_word=word)
    available["OldT5"] = {"shape": tup("(1,1,1,1,0,0,d,1,0)"), "minimum": 3, "source": "Old Theorem 3", "contract": oae}

    observations = {
        "main_sha256": MAIN_SHA,
        "auxiliary_sha256": AUX_SHA,
        "auxiliary_review_sha256": AUX_REVIEW_SHA,
        "auxiliary_observations_sha256": AUX_OBSERVATIONS_SHA,
        "auxiliary_math_rerun": False,
        "fixed_commit": FIXED_COMMIT,
        "sources": actual_sources,
        "old_contracts": {k: {"shape": show(v["shape"]), "minimum": v["minimum"], "source": v["source"]} for k, v in available.items()},
        "OAE_T5": oae,
        "families": [],
    }
    totals = {"families": 0, "operations": 0, "distinct": 0, "P": 0, "N": 0, "replies": 0, "distinct_pair_comparisons": 0}
    headings = list(re.finditer(r"^### \d+\.\d+ (?:Complete )?(B|Ev|Ej|Ep|Wv|Wj|Wp|A|H)(?: table)?: `([^`]+)`$", text, re.M))
    assert [m[1] for m in headings] == NAMES
    print("MAIN_FROZEN_INPUT", MAIN_SHA)
    print("AUXILIARY_PREVIOUS_JUDGMENT_BOUND", AUX_REVIEW_SHA, "no mathematical rerun")
    print("T5_EXACT_OAE_LIFT", json.dumps(oae, sort_keys=True))

    for i, h in enumerate(headings):
        name, parent = h[1], tup(h[2])
        end = headings[i + 1].start() if i + 1 < len(headings) else text.index("## Appendix A.", h.end())
        section = text[h.end():end]
        count = re.search(r"(\d+) raw operations, (\d+) distinct children: (\d+) P and (\d+) N", section)
        assert count, name
        stated = tuple(map(int, count.groups()))
        operations = one_step(parent, 3)
        groups = collision_groups(operations, 3)
        rows_checked, covered, listed_children = [], set(), set()
        dependencies = set()
        actual_P, actual_N = 0, 0
        for line in section.splitlines():
            if not re.match(r"\| (?:D\d|M\d|drop)", line):
                continue
            c = [x.strip() for x in line.strip("|").split("|")]
            assert len(c) == 4, (name, line)
            labels, child = [x.strip() for x in c[0].split(",")], tup(c[1])
            assert child not in listed_children, (name, "duplicate listed row", show(child))
            listed_children.add(child)
            for label in labels:
                assert label in operations and label not in covered, (name, label)
                assert operations[label] == child, (name, label, show(operations[label]), show(child))
                covered.add(label)
            assert set(groups[child]) == set(labels), (name, "collision grouping", labels, groups[child])
            m = re.fullmatch(r"(\d+) / (p\d+)", c[2])
            assert m
            state, profile_id = int(m[1]), m[2]
            proof = pn.profile(child, 3)
            pp = profiles[profile_id]
            assert proof["final_states"] == [state] and state == pp["final"], (name, labels, proof, pp)
            assert proof["prefix_state"] == pp["q"]
            assert 3 + proof["exponent_offset"] == pp["exponent"]
            assert proof["seed_state"] == pp["r"]
            assert pn.read(proof["seed_state"], "EE") == pp["EE"] == proof["seed_state"]
            assert proof["suffix"] == pp["tail"]
            row = {"labels": labels, "child": show(child), "state": state, "profile_label": profile_id, "identity": proof}
            if proof["P"]:
                actual_P += 1
                assert c[3] == "P, hence SG 0"
            else:
                actual_N += 1
                m = re.fullmatch(r"(D\d+|M\d\d|drop) to `([^`]+)` = 1 \((.+)\)", c[3])
                assert m, (name, labels, c[3])
                label, target, description = m[1], tup(m[2]), m[3]
                assert description in SOURCE_TEXT, ("unregistered source claim", description)
                source_name = SOURCE_TEXT[description]
                assert move(child, label, 3) == target, (name, labels, "literal reply mismatch")
                assert source_name in available, (name, "unproved or circular source", source_name)
                source = available[source_name]
                domain = match_contract(target, 3, source["shape"], source["minimum"])
                row["reply"] = {"move": label, "target": show(target), "source": source_name, "source_location": source["source"], "domain": domain}
                dependencies.add(source_name)
                totals["replies"] += 1
                print("ACTUAL_REPLY", name, ",".join(labels), label, show(target), source_name, json.dumps(domain, sort_keys=True))
            rows_checked.append(row)
        assert covered == set(operations), (name, "missing operations", sorted(set(operations) - covered))
        assert listed_children == set(groups)
        observed = (len(operations), len(groups), actual_P, actual_N)
        assert observed == stated, (name, observed, stated)
        assert actual_P > 0 and actual_P + actual_N == len(groups)
        available[name] = {"shape": parent, "minimum": 3, "source": "earlier complete table in this main proof"}
        item = {"name": name, "parent": show(parent), "minimum": 3, "counts": dict(zip(["operations", "distinct", "P", "N"], observed)), "dependencies": sorted(dependencies), "rows": rows_checked}
        observations["families"].append(item)
        for key, value in zip(["operations", "distinct", "P", "N"], observed):
            totals[key] += value
        totals["distinct_pair_comparisons"] += len(groups) * (len(groups) - 1) // 2
        totals["families"] += 1
        print("COMPLETE_TABLE", name, json.dumps(item["counts"], sort_keys=True), "dependencies=" + ",".join(sorted(dependencies)))

    # Literal identifications only: no other parent's successor table is built.
    original = tup("(1,1,1,1,1,1,d,1,1)")
    H = available["H"]["shape"]
    original_D5 = move(original, "D5", 3)
    shared = move(H, "D5", 3)
    assert move(original, "D6", 3) == H
    assert move(original_D5, "D6", 3) == shared == tup("(1,1,1,1,0,0,d,1,1)")
    assert move(shared, "D9", 3) == available["OldT5"]["shape"]
    H_table = observations["families"][-1]
    observed_H_P = [row["labels"] for row in H_table["rows"] if row["identity"]["P"]]
    assert observed_H_P == [["D3"], ["D7"], ["D9"], ["M23"], ["M45"], ["M56", "M67"], ["M89"]]
    assert len([row for row in H_table["rows"] if "reply" in row]) == 9
    observations["original_D6_identity"] = {"original": show(original), "move": "D6", "target": show(H)}
    observations["literal_shared_child"] = {"tuple": show(shared), "from_original_D5": "D6", "from_original_D6": "D5", "historical_identity_claimed": False, "positive_value_claimed": False, "reply": "D9 to OldT5"}
    observations["even_support_parameterization"] = {"formula": "c=d-1", "odd_d_minimum": 3, "even_c_minimum": 2, "bijection": "Every even c>=2 gives the unique odd d=c+1>=3.", "lowest_central_decrement_exponent": 1}
    assert min(pp["exponent"] for pp in profiles.values()) == 1
    assert totals["distinct_pair_comparisons"] == 330
    observations["totals"] = totals
    observations["dependency_order"] = NAMES
    observations["logical_rule_checked"] = "Every distinct child is P or has one actual move to an accepted/earlier SG-1 contract; each table has at least one P child."
    out = BASE / "main.observations.json"
    out.write_text(json.dumps(observations, indent=2, sort_keys=True) + "\n")
    print("ORIGINAL_D6_IDENTITY", json.dumps(observations["original_D6_identity"], sort_keys=True))
    print("LITERAL_SHARED_CHILD", json.dumps(observations["literal_shared_child"], sort_keys=True))
    print("EVEN_SUPPORT_ENDPOINT", json.dumps(observations["even_support_parameterization"], sort_keys=True))
    print("OBSERVED_TOTALS", json.dumps(totals, sort_keys=True))
    print("OBSERVATIONS_SHA256", hashlib.sha256(out.read_bytes()).hexdigest())
    print("COMPLETED: all nine complete main tables, affine collisions, EE identities, actual replies, exact source domains and dependency order checked.")
    print("No auxiliary mathematical rerun, author checker/output file, SG evaluator, game-tree expansion, parameter sampling/sweep, or old-code execution was used.")


if __name__ == "__main__":
    main()
