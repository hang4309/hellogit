#!/usr/bin/env python3
"""Compare fresh complete GitHub responses to the sealed R55 intake.

This script is a read-only comparator of captured responses. It performs no
GitHub mutation and does not certify mathematical or Lean correctness.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "issue_review"
INTAKE = HERE.parent / "intake"
OLD_SEAL = "e8057c21886a63bf8d9f0701cd20c8bff6f93754108ef19c59356a2c57feeff2"
PREVIOUS = HERE.parent / "final_issue_refresh"
PREVIOUS_SEAL = "0bc7e88d58c53b7ab34f64c6d14d09f33d3cacf64f1c46060725fd0dd1afa6db"
EXPECTED_HEAD = "91ca0f4862ae32de2b759689fcfb43e82996e61e"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def read(path):
    return json.loads(path.read_text())


def parse_fetch(path):
    response = read(path)["response"]
    assert response.get("isError") is not True, path
    return json.loads(response["structuredContent"]["content"])


def main():
    manifest_path = OLD / "SHA256SUMS.txt"
    assert sha(manifest_path.read_bytes()) == OLD_SEAL
    seal_checks = []
    for line in manifest_path.read_text().splitlines():
        digest, relative = line.split("  ", 1)
        actual = sha((ROOT / relative).read_bytes())
        seal_checks.append({"path":relative,"expected_sha256":digest,"actual_sha256":actual,"matches":digest==actual})
    assert all(x["matches"] for x in seal_checks), "Prior sealed evidence changed"
    previous_manifest = PREVIOUS / "SHA256SUMS.txt"
    assert sha(previous_manifest.read_bytes()) == PREVIOUS_SEAL
    previous_seal_checks = []
    for line in previous_manifest.read_text().splitlines():
        digest, relative = line.split("  ", 1)
        actual = sha((ROOT / relative).read_bytes())
        previous_seal_checks.append({"path":relative,"expected_sha256":digest,"actual_sha256":actual,"matches":digest==actual})
    assert all(x["matches"] for x in previous_seal_checks), "Previous final refresh evidence changed"
    issue_checks = []
    for n in range(20, 29):
        old_path = OLD / "raw" / f"issue_{n}.json"
        new_path = HERE / "raw" / f"issue_{n}.json"
        old, new = read(old_path), read(new_path)
        assert new["body"]["status"] == new["comments"]["status"] == "fulfilled"
        assert not new["body"]["value"].get("isError")
        assert not new["comments"]["value"].get("isError")
        ob, nb = old["body"]["structuredContent"]["issue"], new["body"]["value"]["structuredContent"]["issue"]
        oc, nc = old["comments"]["structuredContent"]["comments"], new["comments"]["value"]["structuredContent"]["comments"]
        previous = read(PREVIOUS/"raw"/f"issue_{n}.json")
        pb = previous["body"]["value"]["structuredContent"]["issue"]
        pc = previous["comments"]["value"]["structuredContent"]["comments"]
        fields = sorted(set(ob) | set(nb))
        changes = {k:{"before":ob.get(k),"after":nb.get(k)} for k in fields if ob.get(k)!=nb.get(k)}
        issue_checks.append({
            "issue":n,"url":nb["url"],"retrieved_started_at":new["retrieved_started_at"],
            "retrieved_completed_at":new["retrieved_completed_at"],"updated_at":nb["updated_at"],
            "before_body_sha256":sha(ob["body"].encode()),"after_body_sha256":sha(nb["body"].encode()),
            "full_normalized_issue_unchanged":not changes,"changed_fields":changes,
            "equal_to_previous_final_refresh":pb==nb and pc==nc,
            "all_comments_equal":oc==nc,"declared_comment_count":nb["comments"],
            "retrieved_comment_count":len(nc),"comments_api_scope":"connector transparently retrieves all pages",
            "before_raw_sha256":sha(old_path.read_bytes()),"after_raw_sha256":sha(new_path.read_bytes()),
        })
    inventory = parse_fetch(HERE/"raw/all_issues_page1.json")
    assert isinstance(inventory,list) and len(inventory)<100
    entries = {x["number"]:x for x in inventory}
    previous_inventory = parse_fetch(PREVIOUS/"raw/all_issues_page1.json")
    previous_entries = {x["number"]:x for x in previous_inventory}
    inventory_diff = []
    for n in sorted(set(entries) | set(previous_entries)):
        before, after = previous_entries.get(n), entries.get(n)
        if before != after:
            keys = sorted(set(before or {}) | set(after or {}))
            inventory_diff.append({"number":n,"changes":{k:{"before":(before or {}).get(k),"after":(after or {}).get(k)} for k in keys if (before or {}).get(k)!=(after or {}).get(k)}})
    inventory_checks=[]
    for n in range(20,29):
        nb=read(HERE/"raw"/f"issue_{n}.json")["body"]["value"]["structuredContent"]["issue"]
        b=entries[n]
        inventory_checks.append({"issue":n,"body_equal":b["body"]==nb["body"],
                                 "updated_at_equal":b["updated_at"]==nb["updated_at"],
                                 "comment_count_equal":b["comments"]==nb["comments"]})
    current_pr=read(HERE/"raw/pr5.json")["response"]["structuredContent"]
    initial_pr=read(INTAKE/"pr5.json")["structuredContent"]
    pr_fields=("head","head_sha","base","base_sha","state","draft","merged","merge_commit_sha","updated_at")
    pr_check={k:{"before":initial_pr[k],"after":current_pr[k],"matches":initial_pr[k]==current_pr[k]} for k in pr_fields}
    main_ref=parse_fetch(HERE/"raw/main_ref.json")["object"]["sha"]
    crim_ref=parse_fetch(HERE/"raw/crim_ref.json")["object"]["sha"]
    research_ref=parse_fetch(HERE/"raw/research_ref.json")["object"]["sha"]
    result={
        "scope":"fresh remote issue/protected-ref readback only; no mathematical review, new CI claim or mutation",
        "comparison_executed_at_utc":datetime.now(timezone.utc).isoformat(),
        "prior_seal_sha256":OLD_SEAL,"prior_seal_checks":seal_checks,
        "previous_refresh_seal_sha256":PREVIOUS_SEAL,"previous_refresh_seal_checks":previous_seal_checks,
        "issues":issue_checks,
        "repository_inventory":{"request":"state=all, sort=updated, direction=desc, per_page=100, page=1",
                                "returned_records":len(inventory),"issues":sum("pull_request" not in x for x in inventory),
                                "pull_requests":sum("pull_request" in x for x in inventory),"maximum_number":max(entries),
                                "has_full_next_page":False,"new_numbers_after_28":sorted(n for n in entries if n>28),
                                "full_inventory_changes_since_previous_refresh":inventory_diff,
                                "direct_reads_match_later_inventory":inventory_checks},
        "protected_refs":{"main":{"actual":main_ref,"initial_from_pr_base":initial_pr["base_sha"],"matches":main_ref==initial_pr["base_sha"]},
                          "crim":{"actual":crim_ref,"initial_from_pr_head":initial_pr["head_sha"],"matches":crim_ref==initial_pr["head_sha"]}},
        "pr5":pr_check,"research_head_at_read":research_ref,"matches_expected_published_head":research_ref==EXPECTED_HEAD,
        "new_allegations_or_comments":any(x["changed_fields"] or not x["all_comments_equal"] for x in issue_checks),
    }
    (HERE/"comparison.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"all_issue_objects_unchanged":all(x["full_normalized_issue_unchanged"] for x in issue_checks),
                      "all_comment_arrays_equal":all(x["all_comments_equal"] for x in issue_checks),
                      "all_declared_comment_counts_zero":all(x["declared_comment_count"]==0 for x in issue_checks),
                      "protected_refs":result["protected_refs"],"pr5_fields_unchanged":all(x["matches"] for x in pr_check.values()),
                      "repository_records":len(inventory),"largest_issue_number":max(entries),
                      "research_head_at_read":research_ref,"prior_seal_verified_files":len(seal_checks),
                      "previous_refresh_verified_files":len(previous_seal_checks),"full_inventory_change_count":len(inventory_diff)},indent=2))
    assert not result["new_allegations_or_comments"]
    assert not inventory_diff
    assert all(x["equal_to_previous_final_refresh"] for x in issue_checks)
    assert research_ref == EXPECTED_HEAD
    assert all(x["matches"] for x in pr_check.values())
    assert all(x["matches"] for x in result["protected_refs"].values())
    assert all(x["body_equal"] and x["updated_at_equal"] and x["comment_count_equal"] for x in inventory_checks)


if __name__ == "__main__":
    main()
