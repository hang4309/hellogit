#!/usr/bin/env python3
"""Round-7 publication reproduction, using only the Python standard library.

Run from a repository checkout, with an output directory outside that checkout:
  python3 audit/narayanan01/round7/verify_bundle/verify_bundle.py \
    --repository-root . --output-dir /tmp/narayanan-round7-publication

This checks packaging and repeats exactly the three new reviewer diagnostics.
It does not independently certify mathematics, invoke Lean, or contact remotes.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import sys
from urllib.parse import unquote, urlsplit

BASE = "5f9b536e552348c1f17a76c5ef75c8cc7a8edfaa"
MANIFEST = "audit/narayanan01/round7/REVIEW_INPUT_SHA256SUMS.txt"
MANIFEST_SHA = "963bc310bc8f6ab7308cfa7ef9bb83429891a6231f854045f8c3cf565650b21e"
LEAN_SHA = "7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9"
TAIL_SHA = "1791c4e6d0f0ef09ceffb5e297e3a596acf4c97ae1da5e2e76565fcfc43641b4"
TAIL_SIZE = 16619
PREFIX = "audit/narayanan01/round7/"
MUTABLE = {"HANDOFF.md", "research/NARAYANAN_01_STATUS.md"}
NEW_PROOFS = {
    "research/NARAYANAN_01_PENTAGON_JOINT_RESIDUAL.md",
    "research/NARAYANAN_01_PENTAGON_FOUR_CYCLE_CAPACITY.md",
    "research/NARAYANAN_01_NESTED_TWO_NONNEIGHBORS.md",
}
PROSPECTIVE = {PREFIX + "verify_bundle/report.md", PREFIX + "PUBLICATION_SHA256SUMS.txt"}
INHERITED_MISSING = {
    "research/CRIM4_COMPOSITION_GAME.md",
    "research/CRIM4_ONE_DOMINO_OPTIONS.md",
    "research/CRIM4_T_FAMILY_OPTION_AUDIT.md",
}
COMMANDS = {
    "joint": ["python3", PREFIX + "review_joint/check.py", "--draft",
              "research/NARAYANAN_01_PENTAGON_JOINT_RESIDUAL.md", "--technical",
              "research/NARAYANAN_01_PENTAGON_FOUR_CYCLE_CAPACITY.md", "--repository-root", "."],
    "contract": ["python3", PREFIX + "review_contract/check.py", "--draft",
                 "research/NARAYANAN_01_PENTAGON_FOUR_CYCLE_CAPACITY.md", "--repository-root", "."],
    "nested": ["python3", PREFIX + "review_nested/check.py", "--draft",
               "research/NARAYANAN_01_NESTED_TWO_NONNEIGHBORS.md"],
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def run_git(root, *args):
    p = subprocess.run(["git", *args], cwd=root, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    require(p.returncode == 0, "git command failed: " + " ".join(args))
    return p.stdout


def manifest_entries(raw):
    rows = []
    seen = set()
    for line in raw.decode("utf-8").splitlines():
        if not line:
            continue
        m = re.fullmatch(r"([0-9a-f]{64}) [ *](.+)", line)
        require(m is not None, "malformed SHA256 manifest")
        digest, name = m.groups()
        path = PurePosixPath(name)
        require(not path.is_absolute() and ".." not in path.parts, "unsafe manifest path")
        require(name not in seen, "duplicate manifest path: " + name)
        seen.add(name)
        rows.append((name, digest))
    return rows


def check_manifest(root):
    # No release file is decoded or interpreted before this anchored gate.
    raw = (root / MANIFEST).read_bytes()
    require(sha(raw) == MANIFEST_SHA, "frozen input manifest hash mismatch")
    entries = manifest_entries(raw)
    require(len(entries) == 29, "expected exactly 29 frozen inputs")
    for name, digest in entries:
        p = root / name
        require(p.resolve().is_relative_to(root), "input escapes repository: " + name)
        require(sha(p.read_bytes()) == digest, "frozen input hash mismatch: " + name)
    return entries


def tree(root, ref):
    result = {}
    for record in run_git(root, "ls-tree", "-r", "-z", ref).split(b"\0"):
        if not record:
            continue
        metadata, name = record.split(b"\t", 1)
        mode, kind, oid = metadata.decode().split()
        require(kind == "blob", "unsupported non-file baseline entry")
        result[name.decode()] = (mode, oid)
    return result


def working_bytes_and_mode(path):
    st = path.lstat()
    if stat.S_ISLNK(st.st_mode):
        return os.fsencode(os.readlink(path)), "120000"
    require(stat.S_ISREG(st.st_mode), "non-regular tracked path")
    return path.read_bytes(), "100755" if st.st_mode & 0o111 else "100644"


def check_protection(root):
    run_git(root, "cat-file", "-e", BASE + "^{commit}")
    run_git(root, "merge-base", "--is-ancestor", BASE, "HEAD")
    baseline = tree(root, BASE)
    head = tree(root, "HEAD")
    index = {}
    for record in run_git(root, "ls-files", "--stage", "-z").split(b"\0"):
        if not record:
            continue
        metadata, name = record.split(b"\t", 1)
        mode, oid, stage = metadata.decode().split()
        require(stage == "0", "unmerged index entry")
        index[name.decode()] = (mode, oid)
    protected = 0
    modified = []
    for name, (mode, oid) in baseline.items():
        data, current_mode = working_bytes_and_mode(root / name)
        old = run_git(root, "cat-file", "blob", oid)
        if name in MUTABLE:
            require(current_mode == mode, "mutable documentation mode changed: " + name)
            if data != old:
                modified.append(name)
            continue
        require(data == old and current_mode == mode, "protected working bytes/mode changed: " + name)
        require(head.get(name) == (mode, oid), "protected HEAD bytes/mode changed: " + name)
        require(index.get(name) == (mode, oid), "protected index bytes/mode changed: " + name)
        protected += 1
    actual = set(head) | set(index)
    # Check all release candidates, including untracked paths shown by Git.
    # Ignored runtime caches are not publication candidates unless staged.
    actual.update(p.decode() for p in run_git(root, "ls-files", "--others", "--exclude-standard", "-z").split(b"\0") if p)
    additions = sorted(actual - set(baseline))
    for name in additions:
        require(name in NEW_PROOFS or name.startswith(PREFIX), "unapproved new path: " + name)
    require(NEW_PROOFS <= actual, "missing new proof")
    return {"baseline": BASE, "head": run_git(root, "rev-parse", "HEAD").decode().strip(),
            "baseline_file_count": len(baseline), "protected_file_count": protected,
            "modified_parent_paths": sorted(modified), "allowed_new_paths": additions}


def exact_section(data):
    start = data.index(b"## 1. Exact fixed target\n")
    stop = data.index(b"\n## 2.", start)
    return data[start:stop]


def check_fixed_text(root):
    name = "research/NARAYANAN_01_STATUS.md"
    old = run_git(root, "show", BASE + ":" + name)
    fixed = exact_section((root / name).read_bytes())
    require(fixed == exact_section(old), "exact fixed-target section changed")
    require(sha((root / "Narayanan01.lean").read_bytes()) == LEAN_SHA, "Lean hash changed")
    handoff = (root / "HANDOFF.md").read_bytes()
    tail = handoff[-TAIL_SIZE:]
    require(tail.startswith(b"## Current live state"), "historical tail start changed")
    require(sha(tail) == TAIL_SHA, "historical tail SHA mismatch")
    parent_tail = run_git(root, "show", BASE + ":HANDOFF.md")[-TAIL_SIZE:]
    require(tail == parent_tail, "historical tail differs from baseline")
    return {"fixed_target_section_sha256": sha(fixed), "lean_sha256": LEAN_SHA,
            "historical_tail_bytes": TAIL_SIZE, "historical_tail_sha256": TAIL_SHA}


def check_links(root):
    documents = sorted(MUTABLE | NEW_PROOFS | {PREFIX + "README.md"} |
                       {PREFIX + "review_" + name + "/review.md" for name in COMMANDS})
    records = []
    missing_inherited = set()
    prospective = set()
    for name in documents:
        raw = (root / name).read_bytes()
        boundary = len(raw) - TAIL_SIZE if name == "HANDOFF.md" else None
        text = raw.decode("utf-8")
        for m in re.finditer(r"\[[^\]\n]*\]\(([^)\n]+)\)", text):
            target = m.group(1).strip().split()[0].strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            dest = (root / name).parent / unquote(parsed.path)
            require(dest.resolve().is_relative_to(root), "local link escapes repository")
            resolved = dest.resolve().relative_to(root).as_posix()
            status = "present"
            if not dest.exists():
                is_tail = boundary is not None and len(text[:m.start()].encode("utf-8")) >= boundary
                if is_tail and resolved in INHERITED_MISSING:
                    status = "inherited_missing"
                    missing_inherited.add(resolved)
                elif resolved in PROSPECTIVE:
                    status = "prospective"
                    prospective.add(resolved)
                else:
                    raise RuntimeError("missing local link: " + name + " -> " + resolved)
            records.append({"source": name, "target": resolved, "status": status})
    require(missing_inherited == INHERITED_MISSING, "inherited CRIM exception set changed")
    return {"checked_local_links": len(records), "inherited_missing": sorted(missing_inherited),
            "prospective_missing": sorted(prospective), "links": records}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository-root", type=Path, default=Path("."))
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    root = args.repository_root.resolve()
    output = args.output_dir.resolve()
    require(not output.is_relative_to(root), "output directory must be outside the repository")
    entries = check_manifest(root)
    print("INTAKE PASS: anchored manifest and all 29 input hashes")
    for name in COMMANDS:
        directory = root / PREFIX / ("review_" + name)
        subentries = manifest_entries((directory / "SHA256SUMS.txt").read_bytes())
        require({p for p, _ in subentries} == {"check.py", "stdout.txt", "review.md"},
                "unexpected reviewer manifest entries")
        for path, digest in subentries:
            require(sha((directory / path).read_bytes()) == digest, "reviewer manifest mismatch")
    result = {"input_manifest_sha256": MANIFEST_SHA, "verified_input_count": len(entries),
              "repository": check_protection(root), "fixed_text": check_fixed_text(root),
              "local_links": check_links(root), "commands": {}}
    print("PROTECTION PASS: all " + str(result["repository"]["protected_file_count"]) +
          " protected parent files retain bytes and modes in HEAD, index and worktree")
    print("TARGET PASS: exact target section, Lean SHA and 16619-byte historical tail")
    print("LINKS PASS: " + str(result["local_links"]["checked_local_links"]) +
          " local links; three inherited CRIM exceptions; " +
          str(len(result["local_links"]["prospective_missing"])) + " prospective outputs")
    output.mkdir(parents=True, exist_ok=True)
    for name, command in COMMANDS.items():
        p = subprocess.run(command, cwd=root, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        (output / (name + ".stdout.txt")).write_bytes(p.stdout)
        (output / (name + ".stderr.txt")).write_bytes(p.stderr)
        (output / (name + ".exitcode.txt")).write_text(str(p.returncode) + "\n")
        (output / (name + ".command.txt")).write_text(" ".join(command) + "\n")
        expected = (root / PREFIX / ("review_" + name) / "stdout.txt").read_bytes()
        require(p.returncode == 0, name + " checker failed")
        require(p.stderr == b"", name + " checker produced stderr")
        require(p.stdout == expected, name + " stdout differs from frozen reviewer log")
        result["commands"][name] = {"command": command, "exit_code": p.returncode,
                                   "stderr_bytes": len(p.stderr), "stdout_bytes": len(p.stdout),
                                   "stdout_sha256": sha(p.stdout), "exact_stdout_match": True}
        print("REPRODUCTION PASS: " + name + "; exit 0; empty stderr; exact stdout SHA256 " + sha(p.stdout))
    # Guard against checker-induced or concurrent mutations without rerunning diagnostics.
    check_manifest(root)
    require(check_protection(root) == result["repository"], "repository state changed during reproduction")
    result["status"] = "PASS"
    result["scope"] = "Publication checks and three existing round-7 diagnostics; no independent mathematical certification."
    (output / "results.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print("FINAL PASS: publication checks; no extra mathematical tests, old suites, Lean, Lake, CI or remote calls")


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, OSError, ValueError) as exc:
        print("FAIL: " + str(exc), file=sys.stderr)
        sys.exit(1)
