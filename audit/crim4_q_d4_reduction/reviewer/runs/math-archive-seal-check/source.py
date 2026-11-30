"""Metadata-only validation of the four completed immutable mathematical seals."""
from pathlib import Path
import hashlib
import json
ROOT=Path(__file__).resolve().parent
reports=[]
for stage,report in (
    ("TERMINAL","REPORT_TERMINAL.md"),
    ("GAP","REPORT_GAP.md"),
    ("MAIN","REPORT_MAIN.md"),
    ("ODD_GAP","REPORT_ODD_GAP.md"),
):
    manifest=ROOT/(stage+"_SHA256SUMS.txt")
    seal=ROOT/(stage+"_SHA256SUMS.sha256.txt")
    expected=seal.read_text().split()[0]
    actual=hashlib.sha256(manifest.read_bytes()).hexdigest()
    assert actual==expected,(stage,"manifest digest",actual,expected)
    entries=[]
    for line in manifest.read_text().splitlines():
        digest,relative=line.split("  ",1)
        path=ROOT/relative
        assert path.resolve().is_relative_to(ROOT.resolve())
        got=hashlib.sha256(path.read_bytes()).hexdigest()
        assert got==digest,(stage,relative,got,digest)
        entries.append(relative)
    record={"stage":stage,"report":report,"report_sha256":hashlib.sha256((ROOT/report).read_bytes()).hexdigest(),"manifest":manifest.name,"manifest_sha256":actual,"manifest_entries":len(entries)}
    reports.append(record)
    print("SEALED_BYTES_VALIDATED",json.dumps(record))
print("METADATA_ONLY: four prior mathematical seals verified; no mathematical checker or old executable was run")
