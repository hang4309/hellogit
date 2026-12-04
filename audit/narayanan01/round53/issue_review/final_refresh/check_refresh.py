#!/usr/bin/env python3
"""Compare directly fetched final issue inputs; never mutate repository state."""

from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
INITIAL = HERE.parent / "github_reads"
CURRENT = HERE / "github_reads"


def digest_bytes(data):
    return hashlib.sha256(data).hexdigest()


def digest_file(path):
    return digest_bytes(path.read_bytes())


def load_snapshot(path):
    obj = json.loads(path.read_text())
    result = obj["result"]
    if "status" in result:
        assert result["status"] == "fulfilled", path
        result = result["value"]
    assert not result.get("isError", False), path
    return obj, result["structuredContent"]


def fetch_json(path):
    _, value = load_snapshot(path)
    return json.loads(value["content"])


def check_manifest(path):
    verified = []
    for line in path.read_text().splitlines():
        expected, relative = line.split("  ", 1)
        actual = digest_file(REPO / relative)
        assert actual == expected, relative
        verified.append({"file": relative, "sha256": actual})
    return {"manifest": str(path.relative_to(REPO)),
            "manifest_sha256": digest_file(path), "verified": verified}


def main():
    seals = [check_manifest(HERE.parent / name) for name in
             ("INPUT_SHA256SUMS.txt", "ADDITIONAL_INPUT_SHA256SUMS.txt")]
    current_files = sorted(CURRENT.glob("*.json"))
    assert len(current_files) == 22
    issue_checks = []
    for number in range(20, 28):
        old_raw, old_value = load_snapshot(INITIAL / f"issue_{number}.json")
        new_raw, new_value = load_snapshot(CURRENT / f"issue_{number}.json")
        old = old_value["issue"]
        new = new_value["issue"]
        assert old["issue_number"] == new["issue_number"] == number
        fields = sorted(set(old) | set(new))
        changed = [key for key in fields if old.get(key) != new.get(key)]
        _, old_comments_value = load_snapshot(INITIAL / f"comments_{number}.json")
        _, new_comments_value = load_snapshot(CURRENT / f"comments_{number}.json")
        old_comments = old_comments_value["comments"]
        new_comments = new_comments_value["comments"]
        check = {
            "number": number,
            "title": new["title"],
            "initial_retrieved_at": old_raw["retrieved_at"],
            "final_retrieved_at": new_raw["retrieved_at"],
            "whole_issue_object_equal": old == new,
            "changed_fields": changed,
            "body_utf8_equal": old["body"].encode() == new["body"].encode(),
            "body_utf8_bytes": len(new["body"].encode()),
            "body_sha256": digest_bytes(new["body"].encode()),
            "all_comment_objects_equal": old_comments == new_comments,
            "initial_comments": len(old_comments),
            "final_comments": len(new_comments),
            "declared_comments": new["comments"],
            "comments_canonical_sha256": digest_bytes(
                json.dumps(new_comments, ensure_ascii=False, sort_keys=True,
                           separators=(",", ":")).encode()),
            "state": new["state"],
            "updated_at": new["updated_at"],
        }
        issue_checks.append(check)

    old_collection = fetch_json(INITIAL / "all_repo_issues_page1.json")
    new_collection = fetch_json(CURRENT / "all_repo_issues_page1.json")
    assert len(new_collection) < 100
    old_issues = {x["number"]: x for x in old_collection if "pull_request" not in x}
    new_issues = {x["number"]: x for x in new_collection if "pull_request" not in x}
    old_prs = {x["number"]: x for x in old_collection if "pull_request" in x}
    new_prs = {x["number"]: x for x in new_collection if "pull_request" in x}
    added = sorted(set(new_issues) - set(old_issues))
    removed = sorted(set(old_issues) - set(new_issues))
    collection_changes = []
    fields = ("body", "title", "state", "comments", "updated_at", "closed_at")
    for number in sorted(set(new_issues) & set(old_issues)):
        changed = [key for key in fields
                   if old_issues[number].get(key) != new_issues[number].get(key)]
        if changed:
            collection_changes.append({"number": number, "changed_fields": changed})
    for number in range(20, 28):
        _, normalized = load_snapshot(CURRENT / f"issue_{number}.json")
        normalized = normalized["issue"]
        for key in fields:
            assert normalized.get(key) == new_issues[number].get(key), (number, key)
    collection = {
        "state": "all", "sort": "created", "direction": "desc",
        "page": 1, "per_page": 100,
        "records": len(new_collection), "last_page_by_short_page": True,
        "issues": sorted(new_issues), "pull_requests": sorted(new_prs),
        "new_issues": added, "removed_issues": removed,
        "new_pull_requests": sorted(set(new_prs) - set(old_prs)),
        "changed_issue_fields": collection_changes,
        "rest_and_per_issue_fetch_agree": True,
    }

    all_refs = fetch_json(CURRENT / "all_branch_refs.json")
    by_ref = {x["ref"]: x["object"]["sha"] for x in all_refs}
    expected = {
        "main": "f82d7321cad795548e12c22adcfe503092250e91",
        "crim4-staircase-sg-20261129": "e9800af1bcff47dffb8afcf181f580f859370f96",
    }
    ref_checks = {}
    for branch, filename in (("main", "main_ref.json"),
                             ("crim4-staircase-sg-20261129", "crim_ref.json"),
                             ("narayanan-01-20261201", "research_ref.json")):
        value = fetch_json(CURRENT / filename)
        ref = "refs/heads/" + branch
        assert value["ref"] == ref
        sha = value["object"]["sha"]
        assert sha == by_ref[ref]
        ref_checks[branch] = {"sha": sha, "collection_agrees": True,
                              "expected_sha": expected.get(branch)}
        if branch in expected:
            assert sha == expected[branch]

    pr = fetch_json(CURRENT / "pr5.json")
    pr_check = {key: pr[key] for key in
                ("number", "state", "draft", "merged", "merged_at", "closed_at")}
    pr_check.update({"head_ref": pr["head"]["ref"], "head_sha": pr["head"]["sha"],
                     "base_ref": pr["base"]["ref"], "base_sha": pr["base"]["sha"]})
    assert pr_check["number"] == 5
    assert pr_check["state"] == "open"
    assert pr_check["draft"] is True
    assert pr_check["merged"] is False
    assert pr_check["merged_at"] is None and pr_check["closed_at"] is None
    assert pr_check["head_ref"] == "crim4-staircase-sg-20261129"
    assert pr_check["head_sha"] == expected[pr_check["head_ref"]]
    assert pr_check["base_ref"] == "main"
    assert pr_check["base_sha"] == expected["main"]

    result = {
        "verdict": "UNCHANGED issue bodies/addenda/all comments; no new issue; protected refs and Draft PR 5 verified",
        "initial_snapshot_seals": seals,
        "issue_checks": issue_checks,
        "collection": collection,
        "refs": ref_checks,
        "pr5": pr_check,
        "raw_snapshot_hashes": {p.name: digest_file(p) for p in current_files},
        "limitations": [
            "This is a point-in-time direct GitHub read, not a guarantee about later changes.",
            "The exact historical process causing notation loss remains unestablished.",
            "Unwitnessed issue-side claims about external mathematical verification remain unverified.",
            "No implementation, frozen verification contract, or new Lean/remote CI evidence was read.",
        ],
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    assert not added and not removed and not collection_changes
    for item in issue_checks:
        assert item["whole_issue_object_equal"]
        assert item["body_utf8_equal"] and item["all_comment_objects_equal"]
        assert item["declared_comments"] == item["final_comments"] == 0
        assert item["state"] == "open"


if __name__ == "__main__":
    main()
