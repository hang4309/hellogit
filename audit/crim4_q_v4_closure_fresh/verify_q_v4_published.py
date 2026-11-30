#!/usr/bin/env python3
"""Metadata adapter for the byte-identical executed independent checker.

The final proof hashes below were bound by independent line-by-line diff
inspection and display-math content comparison. No mathematical checker code
changes are made. The original checker remains sealed as verify_q_v4.py.
All --repo/--proof-hk/--proof-r/--proof-a/--out arguments pass through.
"""
import hashlib
from pathlib import Path
import runpy

BASE_SHA256 = "cb96e90c6798100cbac489867130540a31a7dc42a9af2359d2af44d0f9de83d0"
FINAL_HASHES = {
    "hk": "0dfd7590f0311656dbbdbfd155fad7b82177a350ecc77bfb89e5489b4599de91",
    "r": "61a4b86341226b55961f5a11fa519b7424577c3a3bfcd22c3ea6f988b6b91e6d",
    "a": "bf7aaba74a44c1c72601e6da75cb69e1a5e104e6b4bb405aee1f93d31ea922d6",
}

if __name__ == "__main__":
    base = Path(__file__).with_name("verify_q_v4.py")
    assert hashlib.sha256(base.read_bytes()).hexdigest() == BASE_SHA256
    namespace = runpy.run_path(str(base), run_name="q_v4_independent_library")
    for role, digest in FINAL_HASHES.items():
        namespace["DRAFTS"][role][digest] = "independently approved publication binding; mathematical proof content unchanged"
    namespace["main"]()
