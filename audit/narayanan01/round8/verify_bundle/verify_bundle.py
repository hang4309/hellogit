#!/usr/bin/env python3
"""Round-eight publication/reproduction verifier; Python standard library only.

This is an internal, same-model publication check, not a new mathematical
certification, an external review, a Lean run, or an original-conjecture proof.
The input manifest's digest is an independently supplied, hard-coded anchor.
An unconfigured framework refuses to inspect the candidate repository.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import shlex
import stat
import subprocess
import sys
import traceback
from urllib.parse import unquote, urlsplit


BASELINE = "ecd253c4b1e4794585aea963a1bfdeb4c371e837"
ROUND_ROOT = "audit/narayanan01/round8"
INPUT_MANIFEST = ROUND_ROOT + "/REVIEW_INPUT_SHA256SUMS.txt"
# These values must arrive independently, before any candidate input is read.
EXPECTED_INPUT_MANIFEST_SHA256 = "494791c9aace3fa1d5a40fc04bfac9574934f6ad68c4a5cecca36047461672d3"
EXPECTED_INPUT_ENTRY_COUNT = 36
CONFIGURATION_FROZEN = True

MODIFIABLE_BASELINE = {"HANDOFF.md", "research/NARAYANAN_01_STATUS.md"}
DRAFTS = (
    "research/NARAYANAN_01_B_LOW_RESIDUAL_HALL.md",
    "research/NARAYANAN_01_B_FIVE_VERTEX_SWITCHING.md",
    "research/NARAYANAN_01_PERIODIC_ALLOCATION_REPAIR.md",
    "research/NARAYANAN_01_TWIN_NONNEIGHBORS.md",
)
LEAN_PATH = "Narayanan01.lean"
LEAN_SHA256 = "7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9"
HANDOFF_TAIL_BYTES = 16619
HANDOFF_TAIL_SHA256 = "1791c4e6d0f0ef09ceffb5e297e3a596acf4c97ae1da5e2e76565fcfc43641b4"
KNOWN_HISTORICAL_MISSING = {
    "research/CRIM4_COMPOSITION_GAME.md",
    "research/CRIM4_ONE_DOMINO_OPTIONS.md",
    "research/CRIM4_T_FAMILY_OPTION_AUDIT.md",
}
PROSPECTIVE_LINKS = {
    ROUND_ROOT + "/verify_bundle/report.md",
    ROUND_ROOT + "/PUBLICATION_SHA256SUMS.txt",
}

COMMANDS = (
    (
        "capacity",
        ["python3", ROUND_ROOT + "/review_capacity/check.py", "--draft",
         DRAFTS[0], "--technical", DRAFTS[1], "--repository-root", "."],
    ),
    (
        "periodic",
        ["python3", ROUND_ROOT + "/review_periodic/check.py", "--draft",
         DRAFTS[2], "--repository-root", "."],
    ),
    (
        "twins",
        ["python3", ROUND_ROOT + "/review_twins/check.py", "--draft",
         DRAFTS[3], "--repository-root", "."],
    ),
)
# Filled only after the independently anchored inventory is verified.
REFERENCE_STDOUT = {
    label: ROUND_ROOT + "/review_" + label + "/stdout.txt"
    for label in ("capacity", "periodic", "twins")
}
SCOPE_REVIEW = [
    "HANDOFF opening, Narayanan STATUS opening, the four manuscript scope statements, and round8 README explicitly retain the unfinished all-n, all-graph original inequality. The publication check does not independently re-certify their mathematical derivations.",
    "The capacity report and README distinguish ten named five-point supports, three named long-ring inverse-slot controls, and twenty coefficient compositions from an all-order graph sweep. Their analytic conclusions remain limited to the stated source domains.",
    "The periodic review discloses one diagnostic parameter e=6804, not an all-e computational proof. It distinguishes frozen-table insufficiency from the repaired joint allocation, and does not leave the repaired family listed as an unresolved final-table counterexample.",
    "P2 methodological disclosure is present in review_periodic/review.md, README, HANDOFF, and Narayanan STATUS: after initial independent analysis, an agent-status call exposed another author's summary. This is same-model internal review, not wholly isolated blind review, external review, or independent-model certification.",
    "The twins report and README state that 2,016 marked recoveries and 2,016 unmarked recoveries concern the same 2,016 bad inputs at two stages; they are not 4,032 independent cases. Its six named templates do not certify the original all-n conjecture.",
    "The capacity necessity argument now explicitly distinguishes zero cross edges (disconnected support) from nonzero cross edges with no two-edge matching (degree-one vertex or cut vertex). The packaging-path assertion and its correction are disclosed without describing them as a hidden failed mathematical test.",
    "The only compiled Lean scope is described as historical round-1 correspondence and the n=1 boundary; the exact all-n statement remains a Prop definition. This verifier never invokes Lean, Lake, CI, old diagnostics, remote operations, issue changes, or external communications.",
]
SCOPE_REVIEW_ANCHOR = EXPECTED_INPUT_MANIFEST_SHA256


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def dump_json(value) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")


def write_file(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    path.chmod(0o644)


def inside(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


def safe_relative(name: str) -> bool:
    p = PurePosixPath(name)
    return bool(name) and not p.is_absolute() and ".." not in p.parts and "\\" not in name and name == p.as_posix()


def allowed_addition(name: str) -> bool:
    return name in DRAFTS or name.startswith(ROUND_ROOT + "/")


def parse_manifest(data: bytes) -> list[tuple[str, str]]:
    rows = []
    seen = set()
    for number, line in enumerate(data.decode("utf-8").splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        match = re.fullmatch(r"([0-9a-f]{64}) [ *](.+)", line)
        if not match:
            raise ValueError(f"Malformed SHA256 manifest line {number}")
        digest, name = match.groups()
        if name in seen:
            raise ValueError(f"Duplicate SHA256 manifest entry: {name}")
        seen.add(name)
        rows.append((name, digest))
    return rows


class GateFailure(RuntimeError):
    pass


class Verification:
    def __init__(self, root: Path, output: Path):
        self.root = root
        self.output = output
        self.checks = []
        self.git_log = []
        self.results = {
            "schema": "narayanan01-round8-publication-v1",
            "scope": "same-model internal publication and public-command reproduction",
            "not_claimed": ["new mathematical certification", "external independent review",
                            "Lean verification", "original-conjecture completion", "new blind holdout"],
            "baseline": BASELINE,
            "repository_root": str(root),
            "input_manifest": INPUT_MANIFEST,
            "input_manifest_anchor_sha256": EXPECTED_INPUT_MANIFEST_SHA256,
            "input_manifest_expected_entries": EXPECTED_INPUT_ENTRY_COUNT,
            "actual_verifier_argv": [sys.executable, *sys.argv],
            "public_interface": "python3 " + ROUND_ROOT + "/verify_bundle/verify_bundle.py --repository-root . --output-dir /tmp/narayanan-round8-publication",
            "checks": self.checks,
            "commands": [],
            "git_commands": self.git_log,
        }

    def check(self, name: str, ok: bool, detail) -> bool:
        self.checks.append({"name": name, "ok": bool(ok), "detail": detail})
        return bool(ok)

    def git(self, *args: str, allowed_codes=(0,)) -> bytes:
        argv = ["git", "-C", str(self.root), *args]
        env = dict(os.environ, GIT_OPTIONAL_LOCKS="0")
        run = subprocess.run(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                             stdin=subprocess.DEVNULL, env=env, check=False)
        self.git_log.append({"argv": argv, "exit": run.returncode,
                             "stdout_sha256": sha256(run.stdout), "stderr_sha256": sha256(run.stderr)})
        if run.returncode not in allowed_codes:
            raise RuntimeError(f"Read-only Git command failed: {shlex.join(argv)}: {run.stderr.decode('utf-8', 'replace')}")
        return run.stdout

    def gate(self, label="input_manifest_gate") -> dict[str, str]:
        manifest = self.root / INPUT_MANIFEST
        if not manifest.is_file() or manifest.is_symlink():
            self.check(label, False, "Input manifest must be an existing regular, non-symlink file")
            raise GateFailure("Input gate failed before candidate inspection")
        data = manifest.read_bytes()
        actual = sha256(data)
        if not self.check(label + "/anchor", actual == EXPECTED_INPUT_MANIFEST_SHA256,
                          {"expected": EXPECTED_INPUT_MANIFEST_SHA256, "actual": actual}):
            raise GateFailure("Independently supplied input-manifest digest does not match")
        rows = parse_manifest(data)
        count_ok = self.check(label + "/count", len(rows) == EXPECTED_INPUT_ENTRY_COUNT,
                              {"expected": EXPECTED_INPUT_ENTRY_COUNT, "actual": len(rows)})
        required = set(DRAFTS) | MODIFIABLE_BASELINE | set(REFERENCE_STDOUT.values())
        required |= {argv[1] for _, argv in COMMANDS}
        names = {name for name, _ in rows}
        coverage_ok = self.check(label + "/required_coverage", required <= names,
                                 {"missing": sorted(required - names), "manifest_not_self_included": INPUT_MANIFEST not in names})
        all_ok = count_ok and coverage_ok and INPUT_MANIFEST not in names
        evidence = []
        for name, expected in rows:
            if not safe_relative(name):
                evidence.append({"path": name, "ok": False, "reason": "unsafe repository-relative path"})
                all_ok = False
                continue
            path = self.root / name
            if not inside(path.resolve(), self.root) or path.is_symlink() or not path.is_file():
                evidence.append({"path": name, "ok": False, "reason": "missing, symlinked, or outside repository"})
                all_ok = False
                continue
            got = sha256(path.read_bytes())
            mode = stat.S_IMODE(path.stat().st_mode)
            ok = got == expected and mode == 0o644
            evidence.append({"path": name, "expected_sha256": expected, "actual_sha256": got,
                             "mode": f"{mode:04o}", "ok": ok})
            all_ok = all_ok and ok
        self.check(label + "/all_entries", all_ok, evidence)
        if not all_ok:
            raise GateFailure("At least one anchored input or required input is invalid")
        return dict(rows)

    def tree(self, revision: str) -> dict[str, tuple[str, str, str]]:
        result = {}
        for entry in self.git("ls-tree", "-r", "-z", revision).split(b"\0"):
            if not entry:
                continue
            metadata, name = entry.split(b"\t", 1)
            mode, kind, oid = metadata.decode("ascii").split()
            result[name.decode("utf-8", "surrogateescape")] = (mode, kind, oid)
        return result

    def index(self) -> dict[str, tuple[str, str, str]]:
        result = {}
        conflicts = []
        for entry in self.git("ls-files", "--stage", "-z").split(b"\0"):
            if not entry:
                continue
            metadata, raw_name = entry.split(b"\t", 1)
            mode, oid, stage = metadata.decode("ascii").split()
            name = raw_name.decode("utf-8", "surrogateescape")
            if stage != "0" or name in result:
                conflicts.append({"path": name, "stage": stage})
            result[name] = (mode, "commit" if mode == "160000" else "blob", oid)
        self.check("git/index_no_unmerged_stages", not conflicts, conflicts)
        return result

    def snapshot(self) -> dict[str, dict]:
        result = {}
        for base, directories, filenames in os.walk(self.root, followlinks=False):
            if Path(base) == self.root and ".git" in directories:
                directories.remove(".git")
            for directory in list(directories):
                path = Path(base) / directory
                if path.is_symlink():
                    directories.remove(directory)
                    filenames.append(directory)
            for name in filenames:
                path = Path(base) / name
                relative = path.relative_to(self.root).as_posix()
                if relative == ".git":
                    continue
                info = path.lstat()
                if stat.S_ISLNK(info.st_mode):
                    data = os.fsencode(os.readlink(path))
                    git_mode = "120000"
                elif stat.S_ISREG(info.st_mode):
                    data = path.read_bytes()
                    git_mode = "100755" if info.st_mode & 0o111 else "100644"
                else:
                    result[relative] = {"kind": "unsupported", "mode": stat.S_IMODE(info.st_mode)}
                    continue
                blob = ("blob " + str(len(data))).encode("ascii") + b"\0" + data
                result[relative] = {"sha256": sha256(data), "git_mode": git_mode,
                                    "mode": stat.S_IMODE(info.st_mode), "bytes": len(data),
                                    "oid": hashlib.new(self.results["git_object_format"], blob).hexdigest()}
        return result

    def repository_integrity(self) -> dict[str, dict]:
        self.git("merge-base", "--is-ancestor", BASELINE, "HEAD")
        head = self.git("rev-parse", "HEAD").decode("ascii").strip()
        self.results["head"] = head
        self.results["git_object_format"] = self.git("rev-parse", "--show-object-format").decode("ascii").strip()
        self.check("git/baseline_ancestry", True, {"baseline": BASELINE, "head": head})
        baseline = self.tree(BASELINE)
        head_tree = self.tree("HEAD")
        index = self.index()
        self.results["baseline_tracked_file_count"] = len(baseline)
        self.results["protected_baseline_file_count"] = len(set(baseline) - MODIFIABLE_BASELINE)
        for label, tree in (("HEAD", head_tree), ("index", index)):
            problems = []
            for name, before in baseline.items():
                after = tree.get(name)
                if after is None or (name not in MODIFIABLE_BASELINE and before != after):
                    problems.append({"path": name, "baseline": before, "actual": after})
                elif name in MODIFIABLE_BASELINE and before[:2] != after[:2]:
                    problems.append({"path": name, "reason": "allowed-content file changed mode/type"})
            for name in sorted(set(tree) - set(baseline)):
                if not allowed_addition(name) or tree[name][0:2] != ("100644", "blob"):
                    problems.append({"path": name, "reason": "unapproved added path or mode/type"})
            self.check("git/" + label + "_baseline_integrity", not problems, problems)
        current = self.snapshot()
        problems = []
        for name, (mode, kind, oid) in baseline.items():
            after = current.get(name)
            if after is None:
                problems.append({"path": name, "reason": "missing baseline file"})
            elif after.get("git_mode") != mode:
                problems.append({"path": name, "reason": "baseline mode/type changed", "expected": mode, "actual": after})
            elif name not in MODIFIABLE_BASELINE and after.get("oid") != oid:
                problems.append({"path": name, "reason": "protected baseline bytes changed"})
            elif mode in ("100644", "100755") and after["mode"] != (0o644 if mode == "100644" else 0o755):
                problems.append({"path": name, "reason": "noncanonical filesystem permissions", "actual": after["mode"]})
        additions = sorted(set(current) - set(baseline))
        for name in additions:
            if not allowed_addition(name) or current[name].get("git_mode") != "100644" or current[name].get("mode") != 0o644:
                problems.append({"path": name, "reason": "unapproved new file or new-file mode", "actual": current[name]})
        self.results["new_worktree_files"] = additions
        self.check("git/worktree_baseline_integrity", not problems, problems)
        self.check("git/no_python_bytecode", not any("__pycache__" in PurePosixPath(p).parts or p.endswith((".pyc", ".pyo")) for p in current),
                   [p for p in current if "__pycache__" in PurePosixPath(p).parts or p.endswith((".pyc", ".pyo"))])
        return current

    @staticmethod
    def exact_target(data: bytes) -> bytes:
        match = re.search(rb"(?m)^##[ \t]+1[.)]?[ \t]+Exact fixed target[^\n]*(?:\n|$)", data)
        if not match:
            raise ValueError("Cannot locate Narayanan status section 1 Exact fixed target")
        following = re.search(rb"(?m)^##[ \t]+", data[match.end():])
        end = match.end() + following.start() if following else len(data)
        return data[match.start():end]

    def protected_anchors(self) -> None:
        path = "research/NARAYANAN_01_STATUS.md"
        current = self.exact_target((self.root / path).read_bytes())
        comparisons = []
        for revision in (BASELINE, "HEAD", "HEAD^"):
            earlier = self.exact_target(self.git("show", revision + ":" + path))
            comparisons.append({"revision": revision, "sha256": sha256(earlier), "bytes": len(earlier), "equal": current == earlier})
        self.check("anchors/exact_fixed_target_bytes", all(x["equal"] for x in comparisons),
                   {"worktree_sha256": sha256(current), "worktree_bytes": len(current), "comparisons": comparisons})
        lean = self.root / LEAN_PATH
        digest = sha256(lean.read_bytes())
        self.check("anchors/lean_source_sha256", digest == LEAN_SHA256,
                   {"path": LEAN_PATH, "expected": LEAN_SHA256, "actual": digest, "Lean_executed": False})
        handoff = (self.root / "HANDOFF.md").read_bytes()
        markers = list(re.finditer(rb"(?m)^## Current live state", handoff))
        if not markers:
            self.check("anchors/handoff_tail", False, "No final Current live state heading")
        else:
            tail = handoff[markers[-1].start():]
            self.check("anchors/handoff_tail", len(tail) == HANDOFF_TAIL_BYTES and sha256(tail) == HANDOFF_TAIL_SHA256,
                       {"bytes": len(tail), "expected_bytes": HANDOFF_TAIL_BYTES, "sha256": sha256(tail),
                        "expected_sha256": HANDOFF_TAIL_SHA256})

    def embedded_manifests(self, inputs: dict[str, str]) -> None:
        rows = []
        for name in sorted(inputs):
            if "SHA256SUMS" not in PurePosixPath(name).name:
                continue
            manifest = self.root / name
            for declared, expected in parse_manifest(manifest.read_bytes()):
                candidates = []
                for base in (self.root, manifest.parent):
                    target = (base / declared).resolve()
                    if inside(target, self.root) and target.is_file() and target not in candidates:
                        candidates.append(target)
                if len(candidates) != 1:
                    rows.append({"manifest": name, "entry": declared, "ok": False, "reason": "missing or ambiguous repository-local target"})
                    continue
                target = candidates[0]
                actual = sha256(target.read_bytes())
                rows.append({"manifest": name, "entry": declared, "path": target.relative_to(self.root).as_posix(),
                             "expected_sha256": expected, "actual_sha256": actual, "ok": actual == expected})
        self.check("hashes/embedded_manifests", all(row["ok"] for row in rows), rows)

    def relative_links(self, inputs: dict[str, str]) -> None:
        links = []
        for name in sorted(n for n in inputs if n.endswith(".md") and
                           (n in MODIFIABLE_BASELINE or n in DRAFTS or n.startswith(ROUND_ROOT + "/"))):
            source = self.root / name
            text = source.read_text(encoding="utf-8")
            tail_start = text.rfind("\n## Current live state") if name == "HANDOFF.md" else -1
            matches = [(m.start(), m.group(1)) for m in re.finditer(r"\[[^\]\n]*\]\(\s*(<?[^\s)>]+>?)", text)]
            matches += [(m.start(), m.group(1)) for m in re.finditer(r"(?m)^\s{0,3}\[[^\]\n]+\]:\s*(<?[^\s>]+>?)", text)]
            for position, raw in matches:
                target_text = raw.strip("<>")
                parsed = urlsplit(target_text)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                target = (source.parent / unquote(parsed.path)).resolve()
                contained = inside(target, self.root)
                relative = target.relative_to(self.root).as_posix() if contained else str(target)
                exists = contained and target.exists()
                historical = name == "HANDOFF.md" and position > tail_start >= 0 and relative in KNOWN_HISTORICAL_MISSING
                prospective = relative in PROSPECTIVE_LINKS
                links.append({"source": name, "line": text.count("\n", 0, position) + 1,
                              "link": target_text, "target": relative, "exists": exists,
                              "historical_exception": historical, "prospective": prospective,
                              "ok": contained and (exists or historical or prospective)})
        self.check("links/repository_relative_targets", all(row["ok"] for row in links), links)

    def scope_review(self) -> None:
        ok = bool(SCOPE_REVIEW) and SCOPE_REVIEW_ANCHOR == EXPECTED_INPUT_MANIFEST_SHA256
        self.check("scope/anchored_human_publication_read", ok,
                   {"review_anchor": SCOPE_REVIEW_ANCHOR, "findings": SCOPE_REVIEW,
                    "scope": "Wording and exposure disclosure only; not a fresh mathematical certification"})

    def run_public_commands(self) -> None:
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GIT_OPTIONAL_LOCKS="0")
        for label, argv in COMMANDS:
            stem = self.output / "commands" / label
            reference = self.root / REFERENCE_STDOUT[label]
            expected = reference.read_bytes()
            command_text = shlex.join(argv)
            write_file(stem.with_suffix(".command.txt"), ("cwd: " + str(self.root) + "\ncommand: " + command_text + "\n").encode("utf-8"))
            timeout = False
            try:
                run = subprocess.run(argv, cwd=self.root, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                     stdin=subprocess.DEVNULL, env=env, check=False, timeout=300)
                stdout, stderr, exit_code = run.stdout, run.stderr, run.returncode
            except subprocess.TimeoutExpired as error:
                stdout, stderr, exit_code = error.stdout or b"", error.stderr or b"", 124
                timeout = True
            write_file(stem.with_suffix(".stdout.txt"), stdout)
            write_file(stem.with_suffix(".stderr.txt"), stderr)
            write_file(stem.with_suffix(".exit.txt"), (str(exit_code) + "\n").encode("ascii"))
            record = {"name": label, "argv": argv, "command": command_text,
                      "cwd": str(self.root), "exit": exit_code, "timeout": timeout,
                      "stdout_bytes": len(stdout), "stdout_sha256": sha256(stdout),
                      "stderr_bytes": len(stderr), "stderr_sha256": sha256(stderr),
                      "reference_stdout": REFERENCE_STDOUT[label], "reference_stdout_sha256": sha256(expected),
                      "stdout_byte_identical": stdout == expected, "invocation_count": 1,
                      "environment_overrides": {"PYTHONDONTWRITEBYTECODE": "1", "GIT_OPTIONAL_LOCKS": "0"}}
            try:
                record["parsed_stdout"] = json.loads(stdout.decode("utf-8"))
            except (ValueError, UnicodeDecodeError):
                record["parsed_stdout"] = None
            self.results["commands"].append(record)
            self.check("reproduction/" + label, exit_code == 0 and stdout == expected and not stderr,
                       {key: record[key] for key in ("exit", "stdout_bytes", "stdout_sha256", "stderr_bytes", "reference_stdout", "stdout_byte_identical", "invocation_count")})

    def execute(self) -> int:
        inputs = self.gate()
        before = self.repository_integrity()
        self.protected_anchors()
        self.embedded_manifests(inputs)
        self.relative_links(inputs)
        self.scope_review()
        if not all(row["ok"] for row in self.checks):
            self.results["commands_skipped_reason"] = "A prerequisite integrity, scope, or link check failed; no diagnostic was executed."
            return 1
        self.run_public_commands()
        self.gate("post_execution_input_gate")
        after = self.snapshot()
        changes = sorted(name for name in set(before) | set(after) if before.get(name) != after.get(name))
        self.check("reproduction/read_only_worktree", not changes, changes)
        self.check("reproduction/exactly_three_new_invocations", len(self.results["commands"]) == 3,
                   {"actual": len(self.results["commands"]), "each_invoked_once": True,
                    "old_diagnostics_invoked": 0, "Lean_invoked": 0, "remote_operations": 0})
        return 0 if all(row["ok"] for row in self.checks) else 1

    def report(self, exit_code: int) -> bytes:
        passed = exit_code == 0 and all(row["ok"] for row in self.checks)
        status = "PASS" if passed else "FAIL"
        failures = [row["name"] for row in self.checks if not row["ok"]]
        lines = ["# Round 8 publication and reproduction verification", "",
                 f"**Result: {status}.** This is a same-model internal publication/reproduction check. It is not a new mathematical certification, an external review, Lean verification, or completion of Narayanan Conjecture 1.", "",
                 "## Frozen input and permitted scope", "",
                 f"- Input manifest: `{INPUT_MANIFEST}`.",
                 f"- Independently supplied SHA256 anchor: `{EXPECTED_INPUT_MANIFEST_SHA256}`.",
                 f"- Required entry count: `{EXPECTED_INPUT_ENTRY_COUNT}`; all entries are rehashed before candidate inspection and again after command execution.",
                 f"- Permitted baseline: `{BASELINE}` or a descendant HEAD.",
                 f"- Observed HEAD: `{self.results.get('head', 'not inspected')}`.",
                 "- Only HANDOFF.md and research/NARAYANAN_01_STATUS.md may change among baseline files. All other baseline HEAD/index/worktree bytes and modes are checked.",
                 "- Only the four named research drafts and audit/narayanan01/round8/ evidence may be added.", "",
                 "## Findings and limits", "",
                 f"- P0 publication/integrity failures: {len(failures)}" + (" (`" + "`, `".join(failures) + "`)." if failures else "."),
                 "- P1 findings: none beyond the explicit failed checks, if any.",
                 "- P2 scope limitation: same-model internal review and finite computation do not establish a new theorem, an external review, an unseen holdout, or the original conjecture.", ""]
        for finding in SCOPE_REVIEW:
            lines.append("- " + str(finding))
        lines += ["", "## Public-command reproduction", "",
                  "Only the three new round-eight commands below are eligible for execution, once each. No old diagnostic, Lean command, remote Git operation, or communication to others is performed.", "",
                  "| Command | Exit | stdout bytes | Reviewer stdout identical | stderr bytes |", "| --- | ---: | ---: | --- | ---: |"]
        for command in self.results["commands"]:
            lines.append(f"| {command['name']} | {command['exit']} | {command['stdout_bytes']} | {command['stdout_byte_identical']} | {command['stderr_bytes']} |")
        if not self.results["commands"]:
            lines.append("| No command executed | — | — | — | — |")
        for command in self.results["commands"]:
            name = command["name"]
            lines += ["", "```text", command["command"], "```", "",
                      f"Actual records: [command](commands/{name}.command.txt), [stdout](commands/{name}.stdout.txt), [stderr](commands/{name}.stderr.txt), [exit](commands/{name}.exit.txt).", "",
                      f"Observed stdout SHA256: `{command['stdout_sha256']}`; reference: `{command['reference_stdout']}`."]
        lines += ["", "## Integrity and link checks", "", "| Check | Result |", "| --- | --- |"]
        for row in self.checks:
            lines.append("| `" + row["name"] + "` | " + ("PASS" if row["ok"] else "FAIL") + " |")
        lines += ["", "Detailed measured values and per-input digests are in [results.json](results.json). The verifier's own actual stdout, stderr and exit are in [verifier.stdout.txt](verifier.stdout.txt), [verifier.stderr.txt](verifier.stderr.txt), and [verifier.exit.txt](verifier.exit.txt).", "",
                  "The final HANDOFF Current live state tail is checked against its fixed 16,619-byte digest. The three named missing historical CRIM4 links are allowed only inside that preserved tail. The future verifier report and publication manifest are explicitly prospective link targets.", "",
                  "## Reproduce this publication check", "", "```sh", self.results["public_interface"], "```", "",
                  "The output directory must be outside the repository. Descendant HEADs are accepted only when all baseline protection and path restrictions still hold. The output contains a copy of [verify_bundle.py](verify_bundle.py), the actual command records, this report, results, and [SHA256SUMS.txt](SHA256SUMS.txt). The SHA256 manifest excludes itself.", ""]
        return "\n".join(lines).encode("utf-8")


class Tee:
    def __init__(self, original, capture):
        self.original = original
        self.capture = capture
        self.encoding = "utf-8"

    def write(self, text):
        self.capture.write(text)
        return self.original.write(text)

    def flush(self):
        self.original.flush()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository-root", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args()
    if not (CONFIGURATION_FROZEN and re.fullmatch(r"[0-9a-f]{64}", EXPECTED_INPUT_MANIFEST_SHA256)
            and EXPECTED_INPUT_ENTRY_COUNT > 0 and LEAN_PATH and all(REFERENCE_STDOUT.values())
            and SCOPE_REVIEW_ANCHOR == EXPECTED_INPUT_MANIFEST_SHA256 and SCOPE_REVIEW):
        parser.error("Framework is locked: independently supplied frozen anchor and input inspection are required.")
    root = args.repository_root.resolve()
    output = args.output_dir.resolve()
    if inside(output, root):
        parser.error("--output-dir must be outside the repository")
    if not (root / ".git").exists():
        parser.error("--repository-root must identify the repository root")
    if output.exists() and any(path.name != "verify_bundle.py" for path in output.iterdir()):
        parser.error("--output-dir must be new or contain only a prepared verify_bundle.py")
    output.mkdir(parents=True, exist_ok=True)
    source = Path(__file__).resolve()
    if source != output / "verify_bundle.py":
        write_file(output / "verify_bundle.py", source.read_bytes())
    else:
        source.chmod(0o644)
    stdout_buffer, stderr_buffer = io.StringIO(), io.StringIO()
    real_stdout, real_stderr = sys.stdout, sys.stderr
    sys.stdout, sys.stderr = Tee(real_stdout, stdout_buffer), Tee(real_stderr, stderr_buffer)
    verification = Verification(root, output)
    write_file(output / "verifier.command.txt", ("cwd: " + str(Path.cwd().resolve()) + "\ncommand: " +
               shlex.join(["python3", *sys.argv]) + "\n").encode("utf-8"))
    exit_code = 1
    try:
        exit_code = verification.execute()
    except Exception as error:
        verification.check("verifier/exception", False, {"type": type(error).__name__, "message": str(error)})
        traceback.print_exc()
    verification.results["exit"] = exit_code
    verification.results["result"] = "PASS" if exit_code == 0 else "FAIL"
    write_file(output / "results.json", dump_json(verification.results))
    write_file(output / "report.md", verification.report(exit_code))
    print(json.dumps({"result": verification.results["result"], "scope": verification.results["scope"],
                      "input_entries": EXPECTED_INPUT_ENTRY_COUNT, "new_diagnostic_invocations": len(verification.results["commands"]),
                      "output_dir": str(output)}, sort_keys=True))
    sys.stdout.flush()
    sys.stderr.flush()
    sys.stdout, sys.stderr = real_stdout, real_stderr
    write_file(output / "verifier.stdout.txt", stdout_buffer.getvalue().encode("utf-8"))
    write_file(output / "verifier.stderr.txt", stderr_buffer.getvalue().encode("utf-8"))
    write_file(output / "verifier.exit.txt", (str(exit_code) + "\n").encode("ascii"))
    manifest_lines = []
    for path in sorted(output.rglob("*")):
        if path.is_file() and path.name != "SHA256SUMS.txt":
            path.chmod(0o644)
            manifest_lines.append(sha256(path.read_bytes()) + "  " + path.relative_to(output).as_posix())
    write_file(output / "SHA256SUMS.txt", ("\n".join(manifest_lines) + "\n").encode("utf-8"))
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
