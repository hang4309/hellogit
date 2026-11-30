#!/usr/bin/env python3
import argparse
import concurrent.futures
import datetime
import hashlib
import json
from pathlib import Path
import subprocess

EXPECTED={
 'CRIM4_Q_O_M67_EVEN_REPLY.md':'11c0e70a7e360f92a2c1b205c3940a149fb2dd3d3deb2c0a37fcf9dc248b3c64',
 'CRIM4_Q_O_D8_THREE_ZERO_REPLY.md':'742657471d4409ef2ef7f6284030e8d9b20270d0cbbb51de87df48aa74e825bd',
 'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':'9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
 'CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md':'ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9',
 'CRIM4_Q_O_EVEN_GAP_REPLY.md':'c62f4451e8ac4c433fd30b945264b3b877ffc04c55fd32c23f17a481606dcd15',
 'CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md':'75333c4d70e74372b119adac680fef6c2a1173ad9a48351a5b22f847e082275a',
 'CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md':'2da770257b61926ac3518d2f1a475204778395ef75dd502443b0885d4c69e33f',
}

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',required=True);p.add_argument('--proof-dir',required=True);p.add_argument('--output-dir',required=True)
    a=p.parse_args();out=Path(a.output_dir);out.mkdir(parents=True,exist_ok=False)
    pin='ad41ccec394051a4014da064dd8f3180041d728f'
    def read(item):
        name,expected=item;command=['git','show',pin+':research/'+name]
        began=datetime.datetime.now(datetime.timezone.utc).isoformat()
        r=subprocess.run(command,cwd=a.repo,capture_output=True)
        row={'source':'research/'+name,'pin':pin,'command':command,'utc_started':began,
             'utc_ended':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exit':r.returncode,'stderr':r.stderr.decode(),
             'expected':expected,'sha256':hashlib.sha256(r.stdout).hexdigest(),'bytes':len(r.stdout)}
        assert r.returncode==0 and row['sha256']==expected,row
        (out/name).write_bytes(r.stdout)
        return row
    with concurrent.futures.ThreadPoolExecutor(max_workers=7) as pool:rows=list(pool.map(read,EXPECTED.items()))
    (out/'source_hash_ledger.json').write_text(json.dumps(rows,indent=2)+'\n')
    for row in rows:print(json.dumps(row))

if __name__=='__main__':main()
