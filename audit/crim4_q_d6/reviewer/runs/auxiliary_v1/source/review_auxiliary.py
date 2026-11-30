"""Independent review of the hash-bound eight-support manuscript.

This is a narrow proof-certificate inspection, not an SG evaluator.  The
manuscript tables are assertions to check against independently generated
symbolic one-step operations and exact finite DFA identities.  No author's
program or output is loaded.  Text after Appendix B is not parsed as evidence.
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
MANUSCRIPT = BASE / "frozen/CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md"
EXPECTED_SHA = "45b163fbb4c7951a0822659eb09737f31e5b6044fcd5147b267747a67b3e21de"
NAMES = ["V", "J", "P3", "P4", "T1", "T2", "T3", "T4"]


def main():
    raw = MANUSCRIPT.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == EXPECTED_SHA, digest
    text = raw.decode().split("## Appendix B.", 1)[0]
    pn = PN()
    profiles = {}
    appendix = text.split("## Appendix A.", 1)[1]
    for line in appendix.splitlines():
        if re.match(r"\| p\d+ \|", line):
            c = [x.strip() for x in line.strip("|").split("|")]
            assert len(c) == 7
            profiles[c[0]] = dict(q=int(c[1]), exponent=int(c[2]), r=int(c[3]), EE=int(c[4]), tail=c[5].strip("`"), final=int(c[6]))
    assert set(profiles) == {f"p{i}" for i in range(1, 10)}

    source_files = {
        "research/CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
        "research/crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
        "research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md": "9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415",
    }
    for path, expected in source_files.items():
        b = subprocess.check_output(["git", "show", FIXED_COMMIT + ":" + path], cwd=REPOSITORY)
        assert hashlib.sha256(b).hexdigest() == expected

    available = {
        "OldRect": {"shape": tup("(2,0,d,1,0)"), "minimum": 3, "source": "Old Theorem 3", "contract": oae_Y("(2,0,d,1,0)", 3, 2)},
        "OldS4": {"shape": tup("(1,1,1,1,d,1,0)"), "minimum": 3, "source": "Old Theorem 3", "contract": oae_Y("(1,1,1,1,d,1,0)", 3, 4)},
    }
    observations = {"manuscript_sha256": digest, "fixed_commit": FIXED_COMMIT, "sources": source_files, "old_calls": {k: v["contract"] for k, v in available.items()}, "families": []}
    totals = {"families": 0, "operations": 0, "distinct": 0, "P": 0, "N": 0, "replies": 0}
    headings = list(re.finditer(r"^## (\d+)\. (V|J|P3|P4|T1|T2|T3|T4): `([^`]+)`$", text, re.M))
    assert [m[2] for m in headings] == NAMES
    print("FROZEN_INPUT", digest)
    print("FIXED_DFA_LITERAL", source_files["research/crim4_family_automaton_check.py"])
    print("OLD_SOURCE_CALLS", json.dumps(observations["old_calls"], sort_keys=True))
    for i, h in enumerate(headings):
        name, parent = h[2], tup(h[3])
        end = headings[i + 1].start() if i + 1 < len(headings) else text.index("## 11.", h.end())
        section = text[h.end():end]
        count = re.search(r"There are (\d+) raw operations and (\d+) distinct children: (\d+) P and (\d+) N", section)
        assert count, name
        stated = tuple(map(int, count.groups()))
        operations = one_step(parent, 3)
        groups = collision_groups(operations, 3)
        rows = []
        covered = set()
        listed_children = set()
        dependency_names = set()
        actual_P, actual_N = 0, 0
        for line in section.splitlines():
            if not re.match(r"\| (?:D\d|M\d|drop)", line):
                continue
            cells = [x.strip() for x in line.strip("|").split("|")]
            assert len(cells) == 4, (name, line)
            labels = [x.strip() for x in cells[0].split(",")]
            child = tup(cells[1])
            assert child not in listed_children, (name, "duplicate manuscript row", show(child))
            listed_children.add(child)
            for label in labels:
                assert label in operations and label not in covered, (name, label)
                assert operations[label] == child, (name, label, show(operations[label]), show(child))
                covered.add(label)
            assert set(groups[child]) == set(labels), (name, "operation-collision group mismatch", labels, groups[child])
            m = re.fullmatch(r"(\d+) / (p\d+)", cells[2])
            assert m, (name, cells[2])
            state, profile_id = int(m[1]), m[2]
            proof = pn.profile(child, 3)
            assert proof["final_states"] == [state], (name, labels, proof)
            stated_profile = profiles[profile_id]
            assert proof["prefix_state"] == stated_profile["q"]
            assert 3 + proof["exponent_offset"] == stated_profile["exponent"]
            assert proof["seed_state"] == stated_profile["r"]
            assert pn.read(proof["seed_state"], "EE") == stated_profile["EE"] == proof["seed_state"]
            assert proof["suffix"] == stated_profile["tail"]
            assert state == stated_profile["final"]
            row = {"labels": labels, "child": show(child), "state": state, "profile_label": profile_id, "identity": proof}
            if proof["P"]:
                assert cells[3] == "P, hence SG 0", (name, labels, cells[3])
                actual_P += 1
            else:
                actual_N += 1
                reply = re.fullmatch(r"(D\d+|M\d\d|drop) to `([^`]+)` = 1 \((\w+)\)", cells[3])
                assert reply, (name, labels, cells[3])
                label, target, source_name = reply[1], tup(reply[2]), reply[3]
                assert move(child, label, 3) == target, (name, labels, "reply identity")
                assert source_name in available, (name, "unproved or circular dependency", source_name)
                contract = available[source_name]
                domain = match_contract(target, 3, contract["shape"], contract["minimum"])
                row["reply"] = {"move": label, "target": show(target), "source": source_name, "domain": domain}
                dependency_names.add(source_name)
                totals["replies"] += 1
                print("ACTUAL_REPLY", name, ",".join(labels), label, show(target), source_name, json.dumps(domain, sort_keys=True))
            rows.append(row)
        assert covered == set(operations), (name, "missing/excess operations", sorted(set(operations) - covered), sorted(covered - set(operations)))
        assert listed_children == set(groups)
        observed = (len(operations), len(groups), actual_P, actual_N)
        assert observed == stated, (name, observed, stated)
        assert actual_P > 0 and actual_P + actual_N == len(groups)
        available[name] = {"shape": parent, "minimum": 3, "source": "earlier complete table in this manuscript"}
        item = {"name": name, "parent": show(parent), "minimum": 3, "counts": dict(zip(["operations", "distinct", "P", "N"], observed)), "dependencies": sorted(dependency_names), "rows": rows}
        observations["families"].append(item)
        for key, value in zip(["operations", "distinct", "P", "N"], observed):
            totals[key] += value
        totals["families"] += 1
        print("COMPLETE_TABLE", name, json.dumps(item["counts"], sort_keys=True), "dependencies=" + ",".join(sorted(dependency_names)))
    observations["totals"] = totals
    observations["dependency_order"] = ["OldRect", "OldS4"] + NAMES
    observations["logical_rule_checked"] = "Every distinct child is either P or has one literal move to a named earlier SG-1 contract; at least one P child exists."
    out = BASE / "auxiliary.observations.json"
    out.write_text(json.dumps(observations, indent=2, sort_keys=True) + "\n")
    print("OBSERVED_TOTALS", json.dumps(totals, sort_keys=True))
    print("OBSERVATIONS_SHA256", hashlib.sha256(out.read_bytes()).hexdigest())
    print("COMPLETED: symbolic tables, exact collision equations, EE identities, actual replies, source domains, and acyclic dependencies checked.")
    print("No SG evaluator, game-tree expansion, parameter sampling/sweep, old-code execution, or external author evidence was used.")


if __name__ == "__main__":
    main()
