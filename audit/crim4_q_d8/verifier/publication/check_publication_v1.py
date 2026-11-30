#!/usr/bin/env python3
"""Publication-only byte, scope, link, and archive binding check.

No mathematical checker is executed or imported. No move generation, DFA
calculation, SG evaluation, parameter sampling, old test, or network call.
"""

from pathlib import Path
from hashlib import sha256
from urllib.parse import unquote
import difflib
import json
import re
import subprocess

OUT = Path(__file__).resolve().parent
VERIFY = OUT.parent
WORK = VERIFY.parent
REPO = WORK / "open-math-research"
ARCHIVE = REPO / "audit" / "crim4_q_d8"
COMMIT = "b0d32b10887aee19d98c3dde1443591f208e63d5"
CORE_HASH = "2b6aa64444effaa048628e8a4088402258647e22313b969a3e65f89f497fbbc0"
MATH_SEAL_HASH = "ef515955a29bd5ca6d091e03c6107971fd259cd8526b779fba4e98cc7194a06a"
TAIL_HASH = "a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45"
OBS = {"scope": __doc__.strip(), "fixed_input": COMMIT, "core_manifest_sha256": CORE_HASH}


def require(condition, label, observed=None):
    if not condition:
        raise AssertionError(json.dumps({"obligation": label, "observed": observed}, ensure_ascii=False))


def digest(data):
    return sha256(data).hexdigest()


def git_bytes(path):
    return subprocess.check_output(["git", "show", COMMIT + ":" + path], cwd=REPO)


def compact(text):
    return " ".join(text.split())


core_bytes = (ARCHIVE / "publication_core_manifest.json").read_bytes()
require(digest(core_bytes) == CORE_HASH, "frozen core manifest hash")
require(core_bytes == (OUT / "frozen_core_manifest.json").read_bytes(), "pre-read frozen core manifest copy")
core = json.loads(core_bytes)
require(core["fixed_input"] == COMMIT and core["file_count"] == len(core["files"]) == 68,
        "fixed checkpoint and 68 distinct core files")
require(len({item["path"] for item in core["files"]}) == 68, "core paths are unique")
core_checks = []
for item in core["files"]:
    payload = (REPO / item["path"]).read_bytes()
    observed = {"path": item["path"], "bytes": len(payload), "sha256": digest(payload)}
    require(observed == item, "core file binding", observed)
    core_checks.append(observed)
require(sum(row["bytes"] for row in core_checks) == core["content_bytes"] == 1003504,
        "core total content bytes")
OBS["core_files"] = core_checks
print(json.dumps({"core_files_bound": len(core_checks), "total_bytes": core["content_bytes"]}))

# Preserve the already sealed mathematical judgment and every sealed artifact.
seal_bytes = (VERIFY / "MATH_VERDICT_SEAL.json").read_bytes()
require(digest(seal_bytes) == MATH_SEAL_HASH, "original mathematical verdict seal unchanged")
require((ARCHIVE / "verifier" / "MATH_VERDICT_SEAL.json").read_bytes() == seal_bytes,
        "archived mathematical verdict seal is exact copy")
seal = json.loads(seal_bytes)
verifier_copies = []
for path, expected in seal["artifact_sha256"].items():
    original = (VERIFY / path).read_bytes()
    archived = (ARCHIVE / "verifier" / path).read_bytes()
    require(digest(original) == digest(archived) == expected and original == archived,
            "sealed verifier original and archive unchanged", path)
    verifier_copies.append({"path": path, "sha256": expected})
require((VERIFY / "SHA256SUMS.txt").read_bytes() == (ARCHIVE / "verifier" / "SHA256SUMS.txt").read_bytes(),
        "verifier complete checksum manifest retained")
for line in (VERIFY / "SHA256SUMS.txt").read_text().splitlines():
    expected, path = line.split("  ", 1)
    require(digest((VERIFY / path).read_bytes()) == digest((ARCHIVE / "verifier" / path).read_bytes()) == expected,
            "verifier checksum manifest entry", path)
OBS["sealed_verifier_copies"] = verifier_copies
print(json.dumps({"sealed_verifier_artifacts_unchanged": len(verifier_copies), "seal_sha256": MATH_SEAL_HASH}))

# Exact allowed transformations; do not normalize arbitrary whitespace.
published_status = (
    "**Status:** independently reviewed for the stated scope. See the\n"
    "[D8 review record](../audit/CRIM4_Q_D8_REVIEW.md) for the separate\n"
    "Reviewer and fresh-context Verifier evidence. The combined all-odd\n"
    "D8 result is stated in [Q Section 25](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#25-terminal-zero-replies-close-original-d8-30-november-2026).\n"
)
names = ["CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md", "CRIM4_Q_SIX_LEFT_D8_D3_ENDPOINT.md"]
proof_results, independent_diff = [], ""
bindings = json.loads((ARCHIVE / "proof_bindings.json").read_text())
require(len(bindings) == 2, "exactly two frozen-to-published proof bindings")
for name, binding in zip(names, bindings):
    frozen = (ARCHIVE / "frozen" / name).read_bytes()
    published = (REPO / "research" / name).read_bytes()
    require(binding["frozen_path"] == "audit/crim4_q_d8/frozen/" + name
            and binding["published_path"] == "research/" + name,
            "proof binding exact paths", name)
    require(binding["frozen_sha256"] == digest(frozen) and binding["published_sha256"] == digest(published),
            "proof binding exact hashes", name)
    text = frozen.decode()
    if name == names[0]:
        old_status = ("**Status:** author draft frozen for independent review. No independent\n"
                      "acceptance is claimed by this manuscript or its author checker.\n")
        changes = [
            ("|---|---:|---:|---:|---:|---:|---|---:|\n\n| p1 |", "|---|---:|---:|---:|---:|---:|---|---:|\n| p1 |"),
            ("| Accepted file | SHA-256 |\n|---|---|\n\n", "| Accepted file | SHA-256 |\n|---|---|\n"),
        ]
    else:
        old_status = "**Status:** frozen author candidate, awaiting independent review.\n"
        changes = []
    require(text.count(old_status) == 1, "unique original status text", name)
    expected_text = text.replace(old_status, published_status, 1)
    for before, after in changes:
        require(expected_text.count(before) == 1, "exactly one occurrence of each permitted table-gap repair", name)
        expected_text = expected_text.replace(before, after, 1)
    require(expected_text.encode() == published, "publication differs only by exact permitted transformations", name)
    lines = published.decode().splitlines()
    delimiter_rows = []
    for i, line in enumerate(lines):
        stripped = line.replace(" ", "")
        if re.fullmatch(r"\|(?:\:?-+\:?\|)+", stripped):
            require(i > 0 and lines[i - 1].startswith("|") and i + 1 < len(lines) and lines[i + 1].startswith("|"),
                    "published table delimiter has contiguous header and data", (name, i + 1))
            delimiter_rows.append(i + 1)
    independent_diff += "".join(difflib.unified_diff(text.splitlines(True), published.decode().splitlines(True),
                                                  fromfile="frozen/" + name, tofile="research/" + name))
    proof_results.append({"name": name, "frozen_sha256": digest(frozen), "published_sha256": digest(published),
                          "permitted_blank_lines_removed": len(changes), "table_delimiters_checked": len(delimiter_rows)})
require(independent_diff.encode() == (ARCHIVE / "proof_publication.diff").read_bytes(),
        "independently regenerated proof diff matches published diff bytes")
(OUT / "independent_proof_publication.diff").write_text(independent_diff)
OBS["proof_bindings"] = proof_results
print(json.dumps({"proof_publication_bindings": proof_results}))

# Historical mathematical bodies remain exactly as accepted.
q_path = "research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md"
q_old = git_bytes(q_path).decode()
q_new = (REPO / q_path).read_text()
q_start = "## 1. Single-spike notation and partition form"
q_old_end = "## 25. Research hygiene"
q_new_start = "## 25. Terminal-zero replies close original D8 (30 November 2026)"
q_new_end = "## 26. Research hygiene"
old_sections = q_old[q_old.index(q_start):q_old.index(q_old_end)]
new_sections = q_new[q_new.index(q_start):q_new.index(q_new_start)]
require(old_sections == new_sections, "Q Sections 1-24 unchanged byte for byte")
require(q_old.split(q_old_end, 1)[1] == q_new.split(q_new_end, 1)[1], "Q Research hygiene body unchanged")
require(q_old.splitlines()[0] == q_new.splitlines()[0], "Q title unchanged")
old_target = re.search(r"^\*\*Target:\*\*.*$", q_old, re.M).group(0)
require(old_target in q_new, "Q target unchanged")
q_current = q_new[:q_new.index(q_start)] + q_new[q_new.index(q_new_start):q_new.index(q_new_end)]

plan_path = "research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md"
plan_old, plan_new = git_bytes(plan_path).decode(), (REPO / plan_path).read_text()
plan_marker = "### Current Q checkpoint:"
require(plan_old.split(plan_marker, 1)[0] == plan_new.split(plan_marker, 1)[0], "proof plan historical body unchanged")
plan_current = plan_new[plan_new.index(plan_marker):]

historical_checks = [{"path": q_path, "preserved": "Sections 1-24 and hygiene body", "bytes": len(old_sections.encode()),
                       "sha256": digest(old_sections.encode())},
                      {"path": plan_path, "preserved": "all content before Current Q checkpoint",
                       "bytes": len(plan_old.split(plan_marker, 1)[0].encode()),
                       "sha256": digest(plan_old.split(plan_marker, 1)[0].encode())}]
current_ledger_headers = {}
for path in ("research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md", "research/CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md"):
    old, new = git_bytes(path).decode(), (REPO / path).read_text()
    require(old.splitlines()[0] == new.splitlines()[0], "historical ledger title unchanged", path)
    marker = "**Status:**"
    require(old[old.index(marker):] == new[new.index(marker):], "entire historical mathematical body unchanged", path)
    body = old[old.index(marker):].encode()
    historical_checks.append({"path": path, "preserved": "entire body beginning at Status", "bytes": len(body), "sha256": digest(body)})
    current_ledger_headers[path] = new[:new.index(marker)]

handoff_old = git_bytes("HANDOFF.md")
handoff_new = (REPO / "HANDOFF.md").read_bytes()
require(len(handoff_new) > 17004 and handoff_new[-17004:] == handoff_old[-17004:], "HANDOFF exact historical tail bytes")
require(digest(handoff_new[-17004:]) == TAIL_HASH, "HANDOFF 17004-byte tail digest")
handoff_current = handoff_new[:-17004].decode()
historical_checks.append({"path": "HANDOFF.md", "preserved": "final historical tail", "bytes": 17004, "sha256": TAIL_HASH})
allowed_changes = {"HANDOFF.md", q_path, plan_path, *current_ledger_headers}
changed = set(subprocess.check_output(["git", "diff", "--name-only", "--diff-filter=MDR", COMMIT], cwd=REPO).decode().splitlines())
require(changed == allowed_changes, "only five approved tracked documentation files changed", sorted(changed))
OBS["historical_body_bindings"] = historical_checks
print(json.dumps({"historical_documents_bound": len(historical_checks), "HANDOFF_tail_bytes": 17004,
                  "HANDOFF_tail_sha256": TAIL_HASH, "tracked_changed_files": sorted(changed)}))

# Counts and summary scope are checked against the sealed mathematical result,
# preserving the fixed accepted parent ledger's label inventory.
all_rows = {"D" + str(i) for i in range(1, 10)} | {"M" + str(i) + str(i + 1) for i in range(1, 9)} | {"drop"}
closed5 = {"D1", "D2", "D7", "D8", "D9", "M12", "M56", "M67", "M78", "M89", "drop"}
open5 = {"D3", "D4", "D5", "D6", "M23", "M34", "M45"}
closed3, open3 = closed5 - {"D7"}, open5 | {"D7"}
require(len(all_rows) == 18 and closed5 | open5 == all_rows and not closed5 & open5, "11/7 complete parent label partition")
require(len(closed5) == 11 and len(open5) == 7 and len(closed3) == 10 and len(open3) == 8,
        "correct parent count arithmetic and original D7 boundary distinction")
q_compact = compact(q_current)
required_q = [
    "G(1^6,d,0,1)=1\\qquad(d\\ge3\\text{ odd})",
    "original even c>=4 domain",
    "eleven closed exclusions are D1,D2,D7,D8,D9,M12,M56,M67,M78,M89 and final deletion",
    "D3,D4,D5,D6,M23,M34,M45",
    "At d=3, ten exclusions are closed and eight remain: add D7",
    "X2(6,2)=(1^6,2,1,1)",
    "Neither the parent equality X_d(6,2)=2, general Q!=2, exact Q=3 nor the staircase conclusion is proved",
]
for snippet in required_q:
    require(snippet in q_compact, "Q current scope statement", snippet)
for snippet in ("G(1^6,d,0,1)=1，覆盖所有奇 d>=3", "十一项排二闭合、七项待证", "十项闭合、八项待证",
                "D3、D4、D5、D6、M23、M34、M45", "原父 d=3 的 D7 是 (1^6,2,1,1)", "继续开放"):
    require(snippet in compact(handoff_current), "current HANDOFF scope statement", snippet)
for snippet in ("G(1^6,d,0,1)=1 for every odd d>=3", "eleven exclusions of 2 are now closed",
                "D3,D4,D5,D6,M23,M34,M45", "ten closed and eight open rows", "old c>=4 theorem is not extended to c=2"):
    require(snippet in compact(plan_current), "proof plan current scope statement", snippet)
for snippet in ("adds D8 for every odd d>=3", "eleven closed exclusions and seven open",
                "At d=3 original D7 additionally remains open"):
    require(snippet in compact(current_ledger_headers["research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md"]),
            "parent historical-ledger current navigation", snippet)
for snippet in ("closes its mex at SG 1 for odd d>=5", "closes d=3", "still has even c>=4",
                "not a general extension"):
    require(snippet in compact(current_ledger_headers["research/CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md"]),
            "central historical-ledger current navigation", snippet)
audit_text = (REPO / "audit/CRIM4_Q_D8_REVIEW.md").read_text()
for snippet in ("every odd d>=3", "eleven exclusions of 2 closed and seven open for odd d>=5",
                "ten closed and eight open", "original D7 remains additional", "not CRIM Lean formalization"):
    require(snippet in compact(audit_text), "current audit summary scope", snippet)
OBS["scope_bindings"] = {"assembled_domain": "all odd d>=3", "main_manuscript_domain": "odd d>=5",
                         "endpoint": "separate d=3 proof", "old_even_theorem": "c>=4 unchanged",
                         "parent_closed_odd_ge5": sorted(closed5), "parent_open_odd_ge5": sorted(open5),
                         "parent_closed_d3": sorted(closed3), "parent_open_d3": sorted(open3),
                         "parent_equality_and_full_Q": "unproved; not certified"}
print(json.dumps({"scope": "all odd d>=3 via separate endpoint", "parent_counts_odd_ge5": [11, 7], "parent_counts_d3": [10, 8], "original_d3_D7": "open"}))

# All accepted-source scopes continue to refer to fixed b0d32b bytes.
input_bindings = json.loads((VERIFY / "combined_input_binding.json").read_text())
source_checks = []
for item in input_bindings["accepted"]:
    raw = git_bytes(item["path"])
    require(digest(raw) == item["sha256"], "accepted source fixed-commit byte binding", item["path"])
    source_checks.append({"path": item["path"], "commit": COMMIT, "sha256": item["sha256"]})
OBS["fixed_accepted_sources"] = source_checks

# Copy completeness follows each declared role/author evidence manifest.
copy_checks = []
reviewer_seal = json.loads((ARCHIVE / "reviewer/sealed_manifest.json").read_text())
for item in reviewer_seal["artifacts"]:
    archived = (ARCHIVE / "reviewer" / item["path"]).read_bytes()
    original = (WORK / "d8_review" / item["path"]).read_bytes()
    require(len(archived) == item["bytes"] and digest(archived) == item["sha256"] and archived == original,
            "complete sealed reviewer copy", item["path"])
    copy_checks.append({"role": "reviewer", "path": item["path"], "sha256": item["sha256"]})
require((ARCHIVE / "reviewer/sealed_manifest.json").read_bytes() == (WORK / "d8_review/sealed_manifest.json").read_bytes(),
        "reviewer seal copied unchanged")

for role, original_dir, manifest_name, field in [
    ("main", WORK / "d8_author", "FROZEN_D8_ODD_DRAFT.json", "artifacts"),
    ("endpoint", WORK / "d8_boundary_author", "FROZEN_MANIFEST.json", "files"),
    ("endpoint", WORK / "d8_boundary_author", "EXECUTION_EVIDENCE_MANIFEST.json", "artifacts_sha256"),
]:
    manifest_path = ARCHIVE / "author" / role / manifest_name
    require(manifest_path.read_bytes() == (original_dir / manifest_name).read_bytes(), "author manifest exact original copy", manifest_name)
    manifest = json.loads(manifest_path.read_text())
    for filename, expected in manifest[field].items():
        destination = ARCHIVE / "frozen" / filename if filename in names else ARCHIVE / "author" / role / filename
        original, archived = (original_dir / filename).read_bytes(), destination.read_bytes()
        require(original == archived and digest(archived) == expected, "complete declared author evidence copy", (role, filename))
        copy_checks.append({"role": "author_" + role, "path": str(destination.relative_to(REPO)), "sha256": expected})

acceptance = json.loads((ARCHIVE / "accepted_reports.json").read_text())
for item in acceptance["reports"]:
    archived, original = (REPO / item["archive_path"]).read_bytes(), (WORK / item["path"]).read_bytes()
    require(archived == original and digest(archived) == item["sha256"], "acceptance report/seal binding", item["role"])
transcript = json.loads((ARCHIVE / "author/endpoint/d8_d3_endpoint_execution_transcript.json").read_text())
require(transcript["original_execution_timestamp"] is None
        and transcript["stream_capture"]["stdout_separately_captured"] is None
        and transcript["stream_capture"]["stderr_separately_captured"] is None,
        "endpoint author record does not invent unavailable timestamps/streams")
require("created later" in transcript["provenance"] and "not originally redirected execution output" in transcript["provenance"],
        "endpoint author transcript provenance is explicit")
OBS["archive_copy_bindings"] = copy_checks
OBS["endpoint_author_transcript"] = {"later_preservation_explicit": True, "separate_streams_unknown": True,
                                     "original_timestamp_unknown": True, "independent_acceptance_input": False}
print(json.dumps({"declared_reviewer_and_author_copy_bindings": len(copy_checks), "verifier_copy_bindings": len(verifier_copies),
                  "endpoint_author_streams_and_timestamp": "explicitly unknown"}))

# Check current local Markdown navigation. Preserved historical tail/body links
# are not newly introduced dependencies and deliberately stay outside this set.
current_texts = {
    "HANDOFF.md": handoff_current,
    q_path: q_current,
    plan_path: plan_current,
    "audit/CRIM4_Q_D8_REVIEW.md": audit_text,
    **current_ledger_headers,
    **{"research/" + name: (REPO / "research" / name).read_text() for name in names},
}


def heading_slugs(text):
    result, counts = set(), {}
    for line in text.splitlines():
        match = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
        if not match:
            continue
        heading = match.group(1).lower()
        slug = "".join(char for char in heading if char.isalnum() or char in " _-").replace(" ", "-")
        suffix = counts.get(slug, 0)
        counts[slug] = suffix + 1
        result.add(slug if suffix == 0 else slug + "-" + str(suffix))
    return result


link_checks, external_links = [], []
for path, text in current_texts.items():
    for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
        if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
            external_links.append({"from": path, "url": target, "status": "not independently fetched"})
            continue
        destination_text, separator, fragment = target.partition("#")
        destination = ((REPO / path).parent / unquote(destination_text)).resolve() if destination_text else (REPO / path).resolve()
        require(destination.is_relative_to(REPO.resolve()) and destination.is_file(), "current local link exists", (path, target))
        if separator:
            require(unquote(fragment) in heading_slugs(destination.read_text()), "current local heading fragment exists", (path, target))
        link_checks.append({"from": path, "target": target, "resolved": str(destination.relative_to(REPO)), "fragment_checked": bool(separator)})
OBS["current_local_links"] = link_checks
OBS["external_links_not_fetched"] = external_links
OBS["historical_link_scope"] = "Known preserved historical-tail missing link remains recorded P2 legacy; not treated as a new dependency."
print(json.dumps({"current_local_links_verified": len(link_checks), "external_links_not_independently_fetched": len(external_links)}))

external = json.loads((ARCHIVE / "external_status.json").read_text())
require(external["fixed_mathematical_input"] == COMMIT and external["pr"]["draft"] is True
        and external["pr"]["merged"] is False, "root external provenance internal scope")
OBS["external_fact_provenance"] = {"source": "root external_status.json", "independent_external_check": False,
                                    "scope": "Internal consistency only; PR, public issue, workflow and mail facts are root provenance."}
OBS["verdict"] = "APPROVE publication core at the frozen manifest; no mathematical rerun"
(OUT / "publication_observations_v1.json").write_text(json.dumps(OBS, indent=2, ensure_ascii=False) + "\n")
print(json.dumps({"verdict": OBS["verdict"], "mathematical_report_unchanged": True, "core_sha256": CORE_HASH}))
