"""Fetch fixed accepted markdown inputs and show headings only; no old program runs."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
ROOT=Path(__file__).resolve().parent
REPO=Path("/workspace/scratch/ed9e1de5dec9/open-math-research")
COMMIT="b7084d4cd0c3bdc12126109f3278a7b51a7d896c"
AUTHOR=Path("/workspace/scratch/ed9e1de5dec9/q_d4_author/frozen/CRIM4_Q_ORIGINAL_D4_REDUCTION.md")
EXPECTED="c0890f4f98208aaee82b2afd04bd9435401bd747928b0ea0aa153c17d5e7ed75"
raw=AUTHOR.read_bytes()
assert hashlib.sha256(raw).hexdigest()==EXPECTED
(ROOT/"main_input.md").write_bytes(raw)
sources=re.findall(r"\| `(research/[^`]+)` \| `([a-f0-9]{64})` \|",raw.decode())
assert len(sources)==18
dest=ROOT/"accepted_main"
dest.mkdir(exist_ok=False)
for path,expected in sources:
    cmd=["git","-C",str(REPO),"show",f"{COMMIT}:{path}"]
    result=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    tag=Path(path).name
    (dest/(tag+".command.json")).write_text(json.dumps(cmd)+"\n")
    (dest/(tag+".stderr.txt")).write_bytes(result.stderr)
    (dest/(tag+".status.json")).write_text(json.dumps({"exit_code":result.returncode})+"\n")
    (dest/tag).write_bytes(result.stdout)
    assert result.returncode==0
    actual=hashlib.sha256(result.stdout).hexdigest()
    assert actual==expected,(path,actual,expected)
    print(json.dumps({"path":path,"sha256":actual}))
    for i,line in enumerate(result.stdout.decode().splitlines(),1):
        if line.startswith("#"):
            print(f"{i}: {line}")
