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
 'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md': '9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
 'CRIM4_Q_O_M67_EVEN_REPLY.md': '11c0e70a7e360f92a2c1b205c3940a149fb2dd3d3deb2c0a37fcf9dc248b3c64',
 'CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md': '55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c',
 'CRIM4_Q_O_EVEN_GAP_REPLY.md': 'c62f4451e8ac4c433fd30b945264b3b877ffc04c55fd32c23f17a481606dcd15',
 'CRIM4_Q_O_M12_RIGHT_SUPPORT.md': '2f4b251fc9b079013973df963b32f37c3a8da6894d59528adf9608e74194ff8b',
 'CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md': '75333c4d70e74372b119adac680fef6c2a1173ad9a48351a5b22f847e082275a',
 'CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md': 'a5feb8fb8bda0430d16691b55c647acb8cfed3d672ab5167230314cf0469df48',
 'CRIM4_Q_D4_O_TWO_REDUCTION.md': '22529a8fb9a068e00abbfc627f1a94ecb937ccc71ad8cf4b076b770ac32c9836',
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
        relative = 'research/' + name
        assert relative in names, ('missing canonical research source', relative)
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
                                literal_node = node.value
                                if (isinstance(literal_node, ast.Call)
                                        and isinstance(literal_node.func, ast.Name)
                                        and literal_node.func.id == 'frozenset'
                                        and len(literal_node.args) == 1
                                        and not literal_node.keywords):
                                    literal_node = literal_node.args[0]
                                value = ast.literal_eval(literal_node)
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
