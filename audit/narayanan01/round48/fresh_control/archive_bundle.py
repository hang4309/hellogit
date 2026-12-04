#!/usr/bin/env python3
"""Lossless packaging of the frozen three-control ROUND48 verifier run."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import shutil


def sha(data):
    return hashlib.sha256(data).hexdigest()


def manifest(path):
    return dict((line.split('  ',1)[1],line.split('  ',1)[0])
                for line in path.read_text().splitlines() if line)


def summary_bytes(obj):
    return (json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()


def verify(bundle):
    expected=manifest(bundle/'run1/SHA256SUMS.txt')
    raw=gzip.decompress((bundle/'run1/verification_results.json.gz').read_bytes())
    assert sha(raw)==expected['verification_results.json'], 'full result changed'
    results=json.loads(raw)
    for name in ('A','B','C'):
        fn='control_'+name+'_summary.json'
        assert sha(summary_bytes(results[name]))==expected[fn], fn+' cannot be recovered byte-for-byte'
    for fn,wanted in expected.items():
        if fn.endswith('.jsonl.gz'):
            assert sha((bundle/'run1'/fn).read_bytes())==wanted, fn+' ledger changed'
    top=bundle/'SHA256SUMS.txt'
    if top.exists():
        for fn,wanted in manifest(top).items():
            assert sha((bundle/fn).read_bytes())==wanted, fn+' bundle hash changed'
    print(json.dumps({'archive_verified':True,'full_result_sha256':sha(raw),
                      'restorable_summaries':3,'unchanged_compressed_ledgers':7},sort_keys=True))


def build(original,bundle):
    if bundle.exists():
        raise RuntimeError('destination must not exist; no archive is overwritten')
    expected=manifest(original/'run1/SHA256SUMS.txt')
    for fn,wanted in expected.items():
        assert sha((original/'run1'/fn).read_bytes())==wanted, fn+' differs from frozen run manifest'
    bundle.mkdir();(bundle/'run1').mkdir()
    for name in ('verify_r48.py','FRESH_VERIFICATION.md','EXECUTION_RECEIPT.json',
                 'ORIGINAL_INPUT_SHA256SUMS.txt','archive_bundle.py'):
        shutil.copyfile(original/name,bundle/name)
    shutil.copyfile(original/'run1/SHA256SUMS.txt',bundle/'run1/SHA256SUMS.txt')
    for fn in expected:
        if fn.endswith('.jsonl.gz'):
            shutil.copyfile(original/'run1'/fn,bundle/'run1'/fn)
    raw=(original/'run1/verification_results.json').read_bytes()
    with (bundle/'run1/verification_results.json.gz').open('wb') as f:
        with gzip.GzipFile(filename='',mode='wb',fileobj=f,mtime=0) as z:
            z.write(raw)
    results=json.loads(raw)
    mapping={
        'purpose':'Lossless compact delivery of the one frozen named-control run.',
        'original_run_directory':str(original/'run1'),
        'original_manifest_preserved_at':'run1/SHA256SUMS.txt',
        'report_path_convention':'FRESH_VERIFICATION.md describes original run1 paths; the mapping below explains the compact archive.',
        'full_result':{'original':'run1/verification_results.json','archive':'run1/verification_results.json.gz',
                       'restore':'gzip decompress without text normalization',
                       'uncompressed_sha256':sha(raw),
                       'compressed_sha256':sha((bundle/'run1/verification_results.json.gz').read_bytes())},
        'summaries':[],
        'ledgers':[{'path':'run1/'+fn,'sha256':wanted,'transfer':'copied byte-for-byte; not recompressed'}
                   for fn,wanted in expected.items() if fn.endswith('.jsonl.gz')],
        'verifier':'verify_r48.py is copied byte-for-byte; run the same three public controls with its --out argument.',
        'archive_verification_command':'python archive_bundle.py verify .',
        'scope':'No numerical re-execution and no new graph input is performed by archive packaging.'}
    for key in ('A','B','C'):
        fn='control_'+key+'_summary.json';rb=summary_bytes(results[key])
        assert sha(rb)==expected[fn], 'summary serialization is not byte-for-byte reversible'
        mapping['summaries'].append({'original':'run1/'+fn,'result_key':key,
          'restore_python':"(json.dumps(results['"+key+"'], ensure_ascii=False, sort_keys=True, indent=2) + '\\n').encode('utf-8')",
          'sha256':sha(rb),'bytes':len(rb)})
    (bundle/'archive_mapping.json').write_bytes(summary_bytes(mapping))
    entries=[]
    for p in sorted(bundle.rglob('*')):
        if p.is_file(): entries.append(sha(p.read_bytes())+'  '+str(p.relative_to(bundle)))
    (bundle/'SHA256SUMS.txt').write_text('\n'.join(entries)+'\n')
    verify(bundle)


def main():
    ap=argparse.ArgumentParser();sub=ap.add_subparsers(dest='mode',required=True)
    b=sub.add_parser('build');b.add_argument('original',type=Path);b.add_argument('bundle',type=Path)
    v=sub.add_parser('verify');v.add_argument('bundle',type=Path)
    a=ap.parse_args()
    if a.mode=='build':build(a.original,a.bundle)
    else:verify(a.bundle)


if __name__=='__main__':main()
