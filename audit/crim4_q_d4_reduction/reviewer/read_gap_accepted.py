"""Read fixed accepted source text for the gap-support review; no execution."""
from pathlib import Path
import hashlib
import json
import subprocess
ROOT = Path(__file__).resolve().parent
REPO = Path("/workspace/scratch/ed9e1de5dec9/open-math-research")
COMMIT = "b7084d4cd0c3bdc12126109f3278a7b51a7d896c"
SOURCES = {
    "research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md": "ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9",
    "research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md": "2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e",
    "research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md": "8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1",
}
dest = ROOT / "accepted_gap"
dest.mkdir(exist_ok=False)
for path, expected in SOURCES.items():
    cmd = ["git", "-C", str(REPO), "show", f"{COMMIT}:{path}"]
    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    tag = Path(path).name
    (dest / (tag + ".command.json")).write_text(json.dumps(cmd) + "\n")
    (dest / (tag + ".stderr.txt")).write_bytes(result.stderr)
    (dest / (tag + ".status.json")).write_text(json.dumps({"exit_code": result.returncode}) + "\n")
    if result.returncode:
        (dest / (tag + ".failed.stdout.txt")).write_bytes(result.stdout)
        raise SystemExit(result.returncode)
    actual = hashlib.sha256(result.stdout).hexdigest()
    assert actual == expected, (path, actual, expected)
    (dest / tag).write_bytes(result.stdout)
    print(json.dumps({"path": path, "commit": COMMIT, "sha256": actual}))
    print(result.stdout.decode())
