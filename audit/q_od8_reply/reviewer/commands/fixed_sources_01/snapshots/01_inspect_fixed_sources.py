#!/usr/bin/env python3
"""Read exact accepted source contracts only after byte-hash verification."""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess

PIN = 'e223fab2ac62853f5fba48fcc040e4f5ea14294a'
EXPECTED = {
 'CRIM4_COMPOSITION_GAME.md': '4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'crim4_family_automaton_check.py': '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
 'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md': '2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
 'CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md': 'ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9',
 'CRIM4_Q_D4_CGAP_OBSTRUCTION.md': 'b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1',
 'CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md': '1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973',
}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', required=True)
    parser.add_argument('--output-dir', required=True)
    args = parser.parse_args()
    repo, out = Path(args.repo).resolve(), Path(args.output_dir).resolve()
    out.mkdir(parents=True, exist_ok=True)
    def git(*cmd):
        return subprocess.check_output(['git', '-C', str(repo), *cmd])
    head = git('rev-parse', 'HEAD').decode().strip()
    assert head == PIN, (head, PIN)
    status = git('status', '--porcelain=v1').decode()
    names = git('ls-tree', '-r', '--name-only', PIN).decode().splitlines()
    identities, verified = [], {}
    for name, expected in EXPECTED.items():
        matches = [x for x in names if Path(x).name == name]
        assert len(matches) == 1, (name, matches)
        relative = matches[0]
        data = git('show', f'{PIN}:{relative}')
        actual = hashlib.sha256(data).hexdigest()
        assert actual == expected, (name, actual, expected)
        working = (repo / relative).read_bytes()
        assert working == data, ('working accepted source differs from pin', relative)
        verified[name] = data
        identities.append({'name': name, 'git_path': relative, 'sha256': actual,
                           'bytes': len(data), 'working_bytes_match_pin': True})
    # Every source hash has passed before any mathematical text is decoded.
    source_dir = out / 'sources'
    source_dir.mkdir(exist_ok=True)
    outlines, literals = {}, {}
    for name, data in verified.items():
        (source_dir / name).write_bytes(data)
        source = data.decode()
        if name.endswith('.md'):
            outlines[name] = [line for line in source.splitlines() if line.startswith('#')]
        else:
            tree = ast.parse(source)
            for node in tree.body:
                if isinstance(node, (ast.Assign, ast.AnnAssign)):
                    targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                    for target in targets:
                        if isinstance(target, ast.Name):
                            try:
                                value = ast.literal_eval(node.value)
                            except (ValueError, TypeError):
                                continue
                            if isinstance(value, set):
                                value = sorted(value)
                            literals[target.id] = value
    record = {'pin': PIN, 'observed_head': head, 'working_status': status,
              'sources': identities, 'markdown_outlines': outlines,
              'dfa_top_level_literals_only': literals,
              'old_module_executed': False}
    (out / 'fixed_source_identity.json').write_text(json.dumps(record, indent=2) + '\n')
    print(json.dumps(record, indent=2))

if __name__ == '__main__':
    main()
