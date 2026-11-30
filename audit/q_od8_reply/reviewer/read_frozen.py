#!/usr/bin/env python3
"""Bind and display one frozen manuscript; no author code is read."""
import argparse
import hashlib
import json
from pathlib import Path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--manuscript', required=True)
    parser.add_argument('--sha256', required=True)
    parser.add_argument('--output-dir', required=True)
    args = parser.parse_args()
    manuscript = Path(args.manuscript).resolve()
    data = manuscript.read_bytes()
    actual = hashlib.sha256(data).hexdigest()
    assert actual == args.sha256, (str(manuscript), actual, args.sha256)
    out = Path(args.output_dir).resolve()
    out.mkdir(parents=True, exist_ok=True)
    (out / manuscript.name).write_bytes(data)
    identity = {'path_read': str(manuscript), 'sha256': actual, 'bytes': len(data),
                'verified_before_decode': True}
    (out / (manuscript.stem + '.identity.json')).write_text(json.dumps(identity, indent=2)+'\n')
    print(json.dumps(identity))
    print(data.decode())

if __name__ == '__main__':
    main()
