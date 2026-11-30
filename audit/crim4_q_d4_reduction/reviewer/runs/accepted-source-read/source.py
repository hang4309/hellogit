"""Snapshot only three explicitly authorized accepted source blobs; never import or run them."""
from pathlib import Path
import hashlib
import json
import subprocess

ROOT = Path(__file__).resolve().parent
REPO = Path("/workspace/scratch/ed9e1de5dec9/open-math-research")
COMMIT = "b7084d4cd0c3bdc12126109f3278a7b51a7d896c"
SOURCES = {
    "research/CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md": "9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415",
    "research/crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
}
dest = ROOT / "accepted"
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
