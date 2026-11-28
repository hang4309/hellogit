#!/usr/bin/env python3
"""Fetch OEIS text entries to resolve the candidate-database ID mismatch."""
from urllib.request import Request, urlopen
from pathlib import Path

OUT=Path("artifacts/oeis_sources")
OUT.mkdir(parents=True,exist_ok=True)
for ident in ("A343326","A343368"):
    url=f"https://oeis.org/{ident}?fmt=text"
    print(f"FETCH {url}")
    req=Request(url,headers={"User-Agent":"math-open-problem-research/1.0 (public reproducibility check)"})
    try:
        with urlopen(req,timeout=30) as response:
            body=response.read().decode("utf-8","replace")
            status=response.status
        (OUT/f"{ident}.txt").write_text(body,encoding="utf-8")
        lines=[line for line in body.splitlines() if line.startswith(("%N","%C","%F","%e","%t","%Y"))]
        print(f"HTTP {status}; saved {len(body)} chars")
        for line in lines[:12]:
            print(line)
        print("cube-floor formula mentions:",sum("floor" in line.lower() or "cube" in line.lower() for line in lines))
    except Exception as exc:
        print(f"FETCH FAILED: {type(exc).__name__}: {exc}")
