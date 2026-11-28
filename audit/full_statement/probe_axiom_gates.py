#!/usr/bin/env python3
"""Execute the frozen workflow's exact Python gate on bounded test logs."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent


def extract_gate(path, expected_sha256):
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest() == expected_sha256
    text = data.decode()
    start = text.index("          python3 - <<'PY'\n") + len("          python3 - <<'PY'\n")
    end = text.index("          PY\n", start)
    return "\n".join(line[10:] for line in text[start:end].splitlines()) + "\n"


old_gate = extract_gate(ROOT / "remote_frozen/.github/workflows/lean.yml",
                       "57ad2c27524f74d0e2d0631dd53614ebbbdac867eb3ca3f52c92c57d8d6a4a32")
new_gate = extract_gate(ROOT / "revision2_frozen/.github/workflows/lean.yml",
                       "79b973756b4b12df5b07e2bda18330440ac1bb76feef71c6aa373c057062a030")
names = ["miller_conjecture_4_2", "miller_exact_range", "miller_original_cases",
         "miller_conjecture_4_2_complete"]


def line(name, axioms="propext, Classical.choice, Quot.sound"):
    return f"'{name}' depends on axioms: [{axioms}]"


valid = "\n".join(line(n) for n in names) + "\n"
cases = [
    ("revision1_actual_failed_build_log", old_gate,
     (ROOT / "ci_run_46169670974_job_141055000712.log").read_text(), False),
    ("revision2_standard_axioms_and_prefix_names", new_gate, valid, True),
    ("revision2_sorryAx", new_gate,
     valid.replace(line(names[0]), line(names[0], "propext, sorryAx, Quot.sound")), False),
    ("revision2_custom_axiom", new_gate,
     valid.replace(line(names[1]), line(names[1], "propext, Untrusted.oracle")), False),
    ("revision2_missing_base_but_complete_present", new_gate,
     valid.replace(line(names[0]) + "\n", ""), False),
    ("revision2_missing_one_other_theorem", new_gate,
     valid.replace(line(names[2]) + "\n", ""), False),
    ("revision2_duplicate_axiom_line", new_gate, valid + line(names[1]) + "\n", False),
    ("revision2_malformed_axiom_line", new_gate,
     valid.replace(line(names[3]), f"'{names[3]}' depends on axioms: malformed"), False),
]
results = []
for name, code, log, should_accept in cases:
    with tempfile.TemporaryDirectory(prefix="gate-probe-") as tmp:
        Path(tmp, "lean-axioms.log").write_text(log)
        p = subprocess.run([sys.executable, "-c", code], cwd=tmp,
                           capture_output=True, text=True, check=False)
    accepted = p.returncode == 0
    assert accepted == should_accept, (name, p.returncode, p.stdout, p.stderr)
    results.append({"case": name, "expected_accept": should_accept,
                    "observed_accept": accepted, "exit_code": p.returncode,
                    "stdout": p.stdout, "stderr": p.stderr})
(ROOT / "axiom_gate_probe_results.json").write_text(json.dumps(results, indent=2) + "\n")
for result in results:
    print(json.dumps({k: result[k] for k in ["case", "expected_accept", "observed_accept", "exit_code"]}))
