#!/usr/bin/env python3
"""Publication-only byte/diff/scope binding. No mathematical checker is run."""
from pathlib import Path
import difflib
import hashlib
import json
import re
import subprocess
import sys

ROOT = Path("/workspace/scratch/261f044369bd")
CANDIDATE = ROOT / "six2_candidates"
MATH = ROOT / "six2_fresh_verifier"
OUT = MATH / "publication"
REPO = ROOT / "open-math-research"
MANIFEST = ROOT / "six2_publication_manifest.json"
EXPECTED_MANIFEST = "c2d733301494a7ec6aa0be5025414f04a08efdc9618d90ddb8d27a3ce775b815"
MATH_SEAL = "6b80d604d290180c7c5e33eaf38c75a68c46831516077031b8291a52a6e4323d"
HEAD = "5275716774783ba7434176e07e4f6d64d6062fac"
TREE = "ba591606d5a04b2e5ab88d547b242a4ff7981800"
AUDIT = Path("audit/crim4_q_six_left_two_right")
HISTORY_HASH = "a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45"
FINDINGS = []
RECORDS = []


def sha(data):
    return hashlib.sha256(data).hexdigest()


def record(ok, name, **details):
    row = {"check": name, "ok": bool(ok), **details}
    RECORDS.append(row)
    if not ok:
        FINDINGS.append(row)
    print(json.dumps(row, sort_keys=True, ensure_ascii=False))


def read(relative):
    return (CANDIDATE / relative).read_bytes()


def commit_bytes(relative):
    # The only external program used here is git for reading a fixed object.
    return subprocess.check_output(["git", "show", HEAD + ":" + relative], cwd=REPO)


def flat(data):
    return " ".join(data.decode("utf-8").split())


def required(text, phrases, context):
    normalized = flat(text)
    for phrase in phrases:
        record(phrase in normalized, "scope anchor: " + context, phrase=phrase)


def seal_check(base, expected_seal_hash, role):
    seal = (base / "SHA256SUMS.txt").read_bytes()
    record(sha(seal) == expected_seal_hash, "sealed package manifest: " + role, sha256=sha(seal))
    lines = seal.decode().splitlines()
    count = 0
    for line in lines:
        if not line.strip():
            continue
        digest, relative = line.split("  ", 1)
        path = Path(relative)
        record(not path.is_absolute() and ".." not in path.parts, "safe sealed package path: " + role, path=relative)
        data = (base / relative).read_bytes()
        record(sha(data) == digest, "sealed package file: " + role, path=relative, sha256=sha(data))
        count += 1
    return count


record(sha(MANIFEST.read_bytes()) == EXPECTED_MANIFEST, "publication manifest hash", sha256=sha(MANIFEST.read_bytes()))
manifest = json.loads(MANIFEST.read_text())
record(manifest["fixed_head"] == HEAD and manifest["fixed_tree"] == TREE, "fixed source metadata")
actual_tree = subprocess.check_output(["git", "rev-parse", HEAD + "^{tree}"], cwd=REPO, text=True).strip()
record(actual_tree == TREE, "fixed git tree", actual=actual_tree)
record(manifest["candidate_root"] == str(CANDIDATE), "candidate root")
record(len(manifest["files"]) == 111, "manifest entry count", count=len(manifest["files"]))

expected_paths = set()
for entry in manifest["files"]:
    relative = entry["path"]
    path = Path(relative)
    record(not path.is_absolute() and ".." not in path.parts, "safe candidate path", path=relative)
    record(relative not in expected_paths, "unique candidate path", path=relative)
    expected_paths.add(relative)
    data = read(relative)
    record(len(data) == entry["bytes"] and sha(data) == entry["sha256"], "candidate file bytes", path=relative, bytes=len(data), sha256=sha(data))

template = manifest["handoff_template"]
template_bytes = read(template["path"])
record(sha(template_bytes) == template["sha256"], "separate HANDOFF template hash", sha256=sha(template_bytes))
record(template_bytes == read(AUDIT / "HANDOFF.template.md"), "root and archived HANDOFF templates identical")
listed = set(subprocess.check_output(["rg", "--files", "--hidden", "--no-ignore", str(CANDIDATE)], text=True).splitlines())
relative_listed = {str(Path(p).relative_to(CANDIDATE)) for p in listed}
record(relative_listed == expected_paths | {template["path"]}, "candidate file inventory has no unlisted extras", files=len(relative_listed))

# Verify our original mathematical package without executing it.
math_count = seal_check(MATH, MATH_SEAL, "original verifier")
record(math_count == 9, "original verifier sealed file count", count=math_count)
role_packages = json.loads(read(AUDIT / "role_packages.json"))
for role in role_packages:
    base = CANDIDATE / AUDIT / role["role"]
    count = seal_check(base, role["sha256"], "archived " + role["role"])
    record(count == role["files"], "archived role count", role=role["role"], count=count)
    original = MATH if role["role"] == "verifier" else ROOT / "six2_reviewer"
    record((base / "SHA256SUMS.txt").read_bytes() == (original / "SHA256SUMS.txt").read_bytes(), "role seal copy matches original", role=role["role"])
    for line in (base / "SHA256SUMS.txt").read_text().splitlines():
        if line.strip():
            _, relative = line.split("  ", 1)
            record((base / relative).read_bytes() == (original / relative).read_bytes(), "role file copy matches original", role=role["role"], path=relative)
    if role["role"] == "verifier":
        record(role["sha256"] == MATH_SEAL, "archived verifier retains accepted mathematical seal")

# Bind all five accepted proof bodies to their publication copies.
input_binding = json.loads((MATH / "INPUT_HASH_MANIFEST.json").read_text())
proof_bindings = json.loads(read(AUDIT / "proof_bindings.json"))
record(proof_bindings["fixed_source_commit"] == HEAD, "proof bindings fixed commit")
record(proof_bindings["allowed_publication_changes"] == ["status", "review navigation", "draft-review provenance"], "publication change allowlist")
label_keys = {"parent": "A", "central_r2": "C_R2", "first_merge": "E", "interface_r2": "B", "delta": "D"}
record({p["label"] for p in proof_bindings["proofs"]} == set(label_keys), "exactly five approved final proof objects")
status = (
    "**Status:** independently reviewed for the stated auxiliary lemmas,\n"
    "conditional reductions and certificate obstructions. The target\n"
    "X5(6,2)=2 remains unproved. See the\n"
    "[separate review record](../audit/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REVIEW.md).\n"
    "Review requirements in the preserved author body have been met for\n"
    "this stated scope; frozen originals and revisions remain archived.\n"
).encode()
generated_proof_diff = ""
for proof in proof_bindings["proofs"]:
    original = read(proof["frozen_path"])
    published = read(proof["published_path"])
    accepted = input_binding["frozen"][label_keys[proof["label"]]]
    record(sha(original) == proof["frozen_sha256"] == accepted["sha256"], "frozen proof is independently accepted object", label=proof["label"], sha256=sha(original))
    record(original == Path(accepted["path"]).read_bytes(), "frozen archive equals original author bytes", label=proof["label"])
    record(sha(published) == proof["published_sha256"], "published proof binding hash", label=proof["label"], sha256=sha(published))
    title = original.split(b"\n\n", 1)[0] + b"\n\n"
    body = original[original.index(b"**Fixed"):]
    record(published == title + status + body, "exact status-only publication substitution", label=proof["label"])
    record(published[published.index(b"**Fixed"):] == body, "mathematical body byte-identical", label=proof["label"], body_sha256=sha(body))
    generated_proof_diff += "".join(difflib.unified_diff(original.decode().splitlines(True), published.decode().splitlines(True), fromfile=proof["frozen_path"], tofile=proof["published_path"]))
record(generated_proof_diff.encode() == read(AUDIT / "proof_publication.diff"), "stored proof publication diff exactly describes bytes")

# R1 -> R2 is an already approved mathematical wording revision, not part
# of the publication substitution above.  Only its accepted bytes are bound.
r1 = read(AUDIT / "frozen/central_r1_author.md")
r2 = read(AUDIT / "frozen/central_r2_author.md")
record(sha(r1) == input_binding["frozen"]["C"]["sha256"], "preserved central R1 accepted input hash")
record(sha(r2) == input_binding["frozen"]["C_R2"]["sha256"], "accepted central R2 input hash")
revision = json.loads(read(AUDIT / "central_revision_note.json"))
record(revision["r1"]["sha256"] == sha(r1) and revision["r2"]["sha256"] == sha(r2), "separate central revision metadata")
actual_revision_diff = "".join(difflib.unified_diff(r1.decode().splitlines(True), r2.decode().splitlines(True), fromfile=revision["r1"]["file"], tofile=revision["r2"]["file"]))
record(actual_revision_diff.encode() == read(AUDIT / "central_r1_to_r2.diff"), "separate R1/R2 diff exact")
record("at least two letters" in revision["change"] and "R1 preserved" in revision["change"], "revision note states precision change and preservation")

# Preserve all older Q proof sections and the historical HANDOFF tail.
q_path = "research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md"
plan_path = "research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md"
old_q, new_q = commit_bytes(q_path), read(q_path)
old_sections = old_q[old_q.index(b"## 1."):old_q.index(b"## 22. Research hygiene")]
new_sections = new_q[new_q.index(b"## 1."):new_q.index(b"## 22. Six-left")]
record(old_sections == new_sections, "Q Sections 1-21 byte-identical", bytes=len(new_sections), sha256=sha(new_sections))
old_hygiene = old_q[old_q.index(b"## 22. Research hygiene"):]
new_hygiene = new_q[new_q.index(b"## 23. Research hygiene"):]
record(new_hygiene.replace(b"## 23. Research hygiene", b"## 22. Research hygiene", 1) == old_hygiene, "Research hygiene changed only section number")
old_plan, new_plan = commit_bytes(plan_path), read(plan_path)
record(old_plan[:old_plan.index(b"### Current Q checkpoint:")] == new_plan[:new_plan.index(b"### Current Q checkpoint:")], "proof plan prior sections unchanged")
old_handoff = commit_bytes("HANDOFF.md")
record(len(template_bytes[-17004:]) == 17004 and sha(template_bytes[-17004:]) == HISTORY_HASH, "HANDOFF historical tail exact length and hash", bytes=17004, sha256=sha(template_bytes[-17004:]))
record(template_bytes[-17004:] == old_handoff[-17004:], "HANDOFF historical tail equals fixed commit")
record(template_bytes.count(b"__SIX2_SHA__") == 2 and template_bytes.count(b"__SIX2_SHORT__") == 1, "HANDOFF has only stated commit substitution tokens")

generated_summary_diff = ""
for rel, before, after in ((q_path, old_q, new_q), (plan_path, old_plan, new_plan), ("HANDOFF.md", old_handoff, template_bytes)):
    generated_summary_diff += "".join(difflib.unified_diff(before.decode().splitlines(True), after.decode().splitlines(True), fromfile="a/" + rel, tofile="b/" + rel))
record(generated_summary_diff.encode() == read(AUDIT / "summary_publication.diff"), "stored summary diff exactly describes fixed-base edits")
summary_manifest = json.loads(read(AUDIT / "summary_author_manifest.json"))
record(summary_manifest["fixed_commit"] == HEAD and summary_manifest["history_bytes"] == 17004 and summary_manifest["history_sha256"] == HISTORY_HASH, "summary author binding metadata")
for path, digest in summary_manifest["candidate_sha256"].items():
    record(sha(read(path)) == digest, "summary author byte binding", path=path)

# Textual scope anchors supplement the independent manual reading of the
# complete changed sections.  These do not constitute new mathematics.
q22 = new_q[new_q.index(b"## 22. Six-left"):new_q.index(b"## 23. Research hygiene")]
required(q22, [
    "Eight children now have direct fixed-input exclusions of 2; ten remain open.",
    "Neither the conditional reductions below nor the old zero/one witnesses prove X5(6,2)=2.",
    "It does not assert that the latter exclusion of 2 is equivalent to X4(5,2)!=1;",
    "but is still unproved.",
    "They are not promoted to exact SG 2.",
    "In particular this note does not close M45.",
    "I5=1 is only one candidate certificate",
    "General Q!=2, exact Q=3, and the staircase conclusion remain open.",
], "new Q Section 22")
current_plan = new_plan[new_plan.index(b"### Current Q checkpoint:"):]
required(current_plan, [
    "no exact X5(6,2) value is asserted.",
    "Both are exact conditional statements, not completed parent exclusions.",
    "It is neither an accepted input nor a compulsory detour.",
    "General Q!=2, exact Q=3 and the staircase conclusion remain open.",
    "PR #5 remains Draft; do not merge, synchronize the base or modify main.",
], "current proof plan")
handoff_current = template_bytes[:-17004]
required(handoff_current, [
    "当前目标仍是 X5(6,2)，尚未证明其 SG=2。",
    "原父 M12 的排二仍开放。",
    "不要把 I_d 当已证输入，也不要把它当成唯一必经路线。",
    "这条路线未闭合，不代表 D7 的排二只能这样做。",
    "当前只证明了条件归约和指定辅助引理，没有证明 X5(6,2)=2。",
], "current HANDOFF")
audit_entry = read("audit/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REVIEW.md")
required(audit_entry, [
    "They do not establish G(X5(6,2))=2.",
    "The shared I_d=1 candidate is itself unproved",
    "not claimed necessary for that weaker exclusion.",
    "this proof clarification is not hidden inside a publication-status edit.",
    "The failed checker, raw output, exit 1, execution receipt and parser-only repair diff are preserved",
    "The fresh Verifier's first full independent mathematical run completed with exit 0.",
    "This preparatory reader failure was not a mathematical counterexample or a successful assertion.",
], "audit entry")

# Verify archived execution receipts, hashes and the actual retained error.
# This reads metadata/log bytes only; no checker is executed.
reviewer = CANDIDATE / AUDIT / "reviewer"
for run in ("parent_interface", "central", "delta", "prefix"):
    receipt = json.loads((reviewer / (run + "_execution_receipt.json")).read_text())
    program = reviewer / Path(receipt["command"][-1]).name
    code = int((reviewer / (run + "_exit_code.txt")).read_text())
    record(receipt["exit_code"] == code == 0, "retained approved reviewer exit receipt", run=run, exit_code=code)
    record(sha(program.read_bytes()) == receipt["program_sha256"], "retained reviewer executed program hash", run=run)
    record(sha((reviewer / "static_core.py").read_bytes()) == receipt["core_sha256"], "retained reviewer core hash", run=run)
    record(sha((reviewer / (run + "_raw.log")).read_bytes()) == receipt["raw_log_sha256"], "retained reviewer raw hash", run=run)
failed = reviewer / "failed_runs/prefix_parser_v1"
failed_receipt = json.loads((failed / "prefix_execution_receipt.json").read_text())
record(failed_receipt["exit_code"] == int((failed / "prefix_exit_code.txt").read_text()) == 1, "retained failed reviewer run actual exit 1")
record(sha((failed / "check_prefix.py").read_bytes()) == failed_receipt["program_sha256"], "retained failed checker hash")
failed_raw = (failed / "prefix_raw.log").read_bytes()
record(sha(failed_raw) == failed_receipt["raw_log_sha256"], "retained failed raw hash")
stderr_tail = failed_raw.decode().rsplit("STDERR\n", 1)[-1]
record("KeyError: 'P_i meld(d'" in stderr_tail and "Traceback" in stderr_tail, "archived failure is the stated parser KeyError")
old_parser, repaired_parser = (failed / "check_prefix.py").read_bytes(), (reviewer / "check_prefix.py").read_bytes()
parser_before = b"# Match the finite-state identity table's six parent-row groups.\nzero_identity_rows=markdown_table(TEXT,\"| Zero assertion | Prefix state |\")\nfor row in zero_identity_rows[:6]:"
parser_after = b"# Match the finite-state identity table's five parent-row groups.\nzero_identity_rows=markdown_table(TEXT,\"| Zero assertion | Prefix state |\")\nfor row in zero_identity_rows[:5]:"
record(old_parser.count(parser_before) == 1 and old_parser.replace(parser_before, parser_after) == repaired_parser, "reviewer repair changes only grouped-row parser bound/comment")
parser_diff = "".join(difflib.unified_diff(old_parser.decode().splitlines(True), repaired_parser.decode().splitlines(True), fromfile="failed-parser-v1", tofile="corrected-parser"))
record(parser_diff.encode() == (failed / "reviewer_parser_fix.diff").read_bytes(), "stored parser repair diff exact")
verifier_archive = CANDIDATE / AUDIT / "verifier"
record((verifier_archive / "RUN_01.exit_code.txt").read_bytes() == b"0\n", "retained verifier full-run exit 0")
record(b"Actual process exit code: 1" in (verifier_archive / "PRELIMINARY_AST_LITERAL_FAILURE.txt").read_bytes(), "retained verifier preparatory AST failure")

# Mail records are sanitized status metadata.  No connected account or
# live external state is accessed in this publication-only task.
external = json.loads(read(AUDIT / "external_status.json"))
mail = external["personal_mail"]
allowed_mail_keys = {"identity", "query", "result_count", "no_next_page", "message_id_set_unchanged_from_previous_turn", "new_messages_read"}
record(set(mail) == allowed_mail_keys, "personal mail record contains only approved status/count fields")
record(mail["new_messages_read"] == 0 and mail["result_count"] == 2 and mail["no_next_page"] is True, "mail summary is consistent with no new message bodies archived")
record(external["work_mail_accessed"] is False and external["outgoing_messages"] is False, "no work mailbox or outgoing message recorded")
email_pattern = re.compile(rb"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
email_counts = []
for path in sorted(expected_paths | {template["path"]}):
    count = len(email_pattern.findall(read(path)))
    if count:
        email_counts.append({"path": path, "count": count})
record(not email_counts, "no email-address strings in candidate package", affected_files=email_counts)
required(audit_entry, ["Personal addresses, mail IDs and message bodies are not archived here."], "mail privacy disclosure")

record(sha((MATH / "SHA256SUMS.txt").read_bytes()) == MATH_SEAL, "original mathematical seal unchanged at end", sha256=sha((MATH / "SHA256SUMS.txt").read_bytes()))
result = {
    "manifest_sha256": EXPECTED_MANIFEST,
    "mathematical_seal_sha256": MATH_SEAL,
    "candidate_entries": 111,
    "separate_handoff_template": template,
    "checks": len(RECORDS),
    "failures": FINDINGS,
    "exit_code": 1 if FINDINGS else 0,
    "mathematical_checks_executed": False,
    "external_actions_performed": False,
    "records": RECORDS,
}
(OUT / "publication_bytes_evidence.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
print("FINAL", json.dumps({k: v for k, v in result.items() if k != "records"}, ensure_ascii=False, sort_keys=True))
sys.exit(result["exit_code"])
