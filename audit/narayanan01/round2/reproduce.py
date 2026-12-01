#!/usr/bin/env python3
"""Run the published diagnostics, rebinding only frozen-source file locations."""
from pathlib import Path
import argparse
import hashlib

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]

SUITES = {
    "author_block": (
        "author_block/targeted_checks.py",
        "ffacaf9f75d7448c13585670ce1e50578acef60af12da2457428fa657c54128e",
    ),
    "review_block": (
        "review_block/independent_checks.py",
        "3ef9e55144ec4bc303bd81a13601b847be2ea518a1919b0b661258509c526ba6",
    ),
    "review_k4": (
        "review_k4/targeted_review.py",
        "900a3b4b2a27ad280e0e172581d8969fd70d9abceb3e4a533afbe09bb40232fc",
    ),
}


def replace_once(code, old, new):
    assert code.count(old) == 1, ("unexpected locator occurrence count", old)
    return code.replace(old, new)


def run_suite(name):
    relative, expected = SUITES[name]
    script = HERE / relative
    raw = script.read_bytes()
    observed = hashlib.sha256(raw).hexdigest()
    assert observed == expected, (script, observed, expected)
    code = raw.decode()
    if name == "review_block":
        code = replace_once(
            code,
            "SOURCE = Path('/workspace/scratch/3db789d8a59e/round2_cactus/CACTUS_BLOCK_INJECTION.md')",
            "SOURCE = Path(" + repr(str(HERE / "frozen/block_recovery.author.md")) + ")",
        )
    elif name == "review_k4":
        code = replace_once(
            code,
            "ROOT = Path('/workspace/scratch/3db789d8a59e')",
            "ROOT = Path(" + repr(str(REPO)) + ")",
        )
        for old, new in (
            ("round2_encoding/K4_BLOCK_CERTIFICATE.md", "k4_certificate.author.md"),
            ("round2_switching/LOCAL_SWITCHING_REPORT.md", "local_switching.author.md"),
            ("round2_cactus/CACTUS_BLOCK_INJECTION.md", "block_recovery.author.md"),
        ):
            code = replace_once(code, repr(old), repr("audit/narayanan01/round2/frozen/" + new))
    print("RUN", name, "original_script_sha256", observed, flush=True)
    namespace = {"__name__": "__main__", "__file__": str(script)}
    exec(compile(code, str(script), "exec"), namespace)
    print("COMPLETED", name, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("suite", nargs="*", choices=tuple(SUITES))
    args = parser.parse_args()
    for name in args.suite or SUITES:
        run_suite(name)


if __name__ == "__main__":
    main()
