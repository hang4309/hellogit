"""Small read-only views of current publication navigation and archive metadata."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent
REPO=Path("/workspace/scratch/ed9e1de5dec9/open-math-research")
core=json.loads((ROOT/"publication_core_manifest.json").read_text())
for p in core["modified_existing"]:
    text=(REPO/p).read_text()
    print("CURRENT_HEADINGS",p)
    for i,line in enumerate(text.splitlines(),1):
        if line.startswith("#"):
            print(i,line)
for prefix in ("research/CRIM4_Q_D4_TERMINAL_SUPPORTS.md","research/CRIM4_Q_D4_GAP_S_SUPPORT.md","research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md","research/CRIM4_Q_D4_ODD_GAP_REPLIES.md"):
    print("PUBLISHED_PREFIX",prefix)
    print((REPO/prefix).read_text().split("**Fixed accepted input:**",1)[0])
for path in [f["path"] for f in core["files"] if "MANIFEST" in Path(f["path"]).name or Path(f["path"]).name in ("EXECUTION_INDEX.json","author_seal_readback.json")]:
    if not path.endswith(".json"):
        continue
    data=json.loads((REPO/path).read_text())
    print("ARCHIVE_MANIFEST_SCHEMA",path)
    if isinstance(data,dict):
        for key,value in data.items():
            if isinstance(value,list) and len(value)>4:
                print(key,{"length":len(value),"first_two":value[:2]})
            elif isinstance(value,dict) and len(value)>8:
                print(key,{"length":len(value),"first_two":list(value.items())[:2]})
            else:
                print(key,value)
    else:
        print(data if len(data)<=4 else {"length":len(data),"first_two":data[:2]})
print("VERIFIER_MANIFEST_FIRST_LINES")
print("\n".join((REPO/"audit/crim4_q_d4_reduction/verifier/SHA256SUMS.txt").read_text().splitlines()[:5]))
