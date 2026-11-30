from pathlib import Path
import hashlib
import json
import subprocess
import sys

ROOT = Path('/workspace/scratch/e844b1884790/d4_obstruction_verifier')
REPO = Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
COMMIT = 'b7084d4cd0c3bdc12126109f3278a7b51a7d896c'
OLD = {
    'CRIM4_COMPOSITION_GAME.md': '4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md': '8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1',
    'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md': '2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
    'CRIM4_Q_TERMINAL_TWO_SUPPORT.md': '63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f',
    'CRIM4_Q_SIX_LEFT_D4_ODD_B.md': '98a3c8575939f8069d7ac4598a66d7e975a36c25e658864164ff520173f0e57f',
    'CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md': '39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126',
    'crim4_family_automaton_check.py': '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
}
FROZEN = {
    'CRIM4_Q_D4_U1_OBSTRUCTION.md': (Path('/workspace/scratch/e844b1884790/d4_short_gap_author/frozen/CRIM4_Q_D4_U1_OBSTRUCTION.md'), 'a59686b57120a01968bc0b19ed0917c084d9488f071e2cd8a79e4e9bfe347a02'),
    'CRIM4_Q_D4_U2_OBSTRUCTION.md': (Path('/workspace/scratch/e844b1884790/d4_short_gap_author/frozen/CRIM4_Q_D4_U2_OBSTRUCTION.md'), '38e3397e8e8b4b283e7c588f7218680ccd9862cb3725b5191381f8b26f235a3f'),
    'CRIM4_Q_D4_ODD_GAP_REPLIES.md': (REPO / 'audit/crim4_q_d4_reduction/frozen/CRIM4_Q_D4_ODD_GAP_REPLIES.md', 'c59dc979f2eacfa1289d9c85786c37f0844f07bf2729b9bf4cb72930f754f51b'),
    'CRIM4_Q_D4_GAP_S_SUPPORT.md': (REPO / 'audit/crim4_q_d4_reduction/frozen/CRIM4_Q_D4_GAP_S_SUPPORT.md', 'd07d2a06fa4c053b164677d5bb51c3ca5d9579a18d6ac504b446891f5f8b063c'),
}

def main():
    (ROOT / 'inputs/old').mkdir(parents=True, exist_ok=True)
    (ROOT / 'inputs/frozen').mkdir(parents=True, exist_ok=True)
    (ROOT / 'evidence/capture').mkdir(parents=True, exist_ok=True)
    records = []
    for name, expected in OLD.items():
        command = ['git', 'show', f'{COMMIT}:research/{name}']
        p = subprocess.run(command, cwd=REPO, capture_output=True)
        (ROOT / 'evidence/capture' / f'{name}.stdout').write_bytes(p.stdout)
        (ROOT / 'evidence/capture' / f'{name}.stderr').write_bytes(p.stderr)
        actual = hashlib.sha256(p.stdout).hexdigest()
        rec = {'source': f'{COMMIT}:research/{name}', 'command': command, 'cwd': str(REPO), 'exit': p.returncode, 'sha256': actual, 'expected': expected}
        records.append(rec)
        print(json.dumps(rec, ensure_ascii=False))
        if p.returncode or actual != expected:
            raise SystemExit(f'Old source binding failed: {name}')
        (ROOT / 'inputs/old' / name).write_bytes(p.stdout)
    for name, (source, expected) in FROZEN.items():
        command = ['sha256sum', str(source)]
        p = subprocess.run(command, capture_output=True)
        (ROOT / 'evidence/capture' / f'{name}.sha256.stdout').write_bytes(p.stdout)
        (ROOT / 'evidence/capture' / f'{name}.sha256.stderr').write_bytes(p.stderr)
        data = source.read_bytes()
        actual = hashlib.sha256(data).hexdigest()
        rec = {'source': str(source), 'command': command, 'exit': p.returncode, 'sha256': actual, 'expected': expected}
        records.append(rec)
        print(json.dumps(rec, ensure_ascii=False))
        if p.returncode or actual != expected:
            raise SystemExit(f'Frozen source binding failed: {name}')
        (ROOT / 'inputs/frozen' / name).write_bytes(data)
    (ROOT / 'evidence/capture/manifest.json').write_text(json.dumps(records, ensure_ascii=False, indent=2) + '\n')
    print('Captured seven exact old-commit source files and four hash-matching frozen mathematical inputs.')

if __name__ == '__main__':
    main()
