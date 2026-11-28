#!/usr/bin/env python3
"""Verify that A343368, not its cross-reference A343326, defines the target."""

from html import unescape
from pathlib import Path
import re
from urllib.request import Request, urlopen

OUT = Path("artifacts/oeis_sources")
OUT.mkdir(parents=True, exist_ok=True)
EXPECTED = (
    "Number of ways to write n as floor((a^3+b^3)/3) + "
    "floor((c^3+d^3)/5)"
)

def normalized_text(body: str) -> str:
    body = unescape(body)
    body = re.sub(r"<[^>]+>", " ", body)
    return re.sub(r"\s+", " ", body)

results = {}
for ident in ("A343368", "A343326"):
    url = f"https://oeis.org/{ident}/internal"
    print(f"FETCH {url}")
    req = Request(url, headers={"User-Agent": "open-math-research/1.0 (public reproducibility check)"})
    with urlopen(req, timeout=30) as response:
        body = response.read().decode("utf-8", "replace")
        status = response.status
    (OUT / f"{ident}.html").write_text(body, encoding="utf-8")
    text = normalized_text(body)
    found = EXPECTED in text
    results[ident] = found
    print(f"HTTP {status}; saved {len(body)} chars; exact target definition found={found}")

assert results["A343368"], "A343368 did not return the target definition"
assert not results["A343326"], "A343326 unexpectedly defines the target formula"
print("PASS: A343368 is the source entry; A343326 is not the defining entry.")
