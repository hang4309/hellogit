#!/usr/bin/env python3
"""Losslessly archive frozen raw results without modifying their bytes."""
import gzip
import hashlib
import io
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
freeze=json.loads((HERE/'freeze_before_comparison.json').read_text())
records=[]
for name in ('independent_rows.json','independent_columns.json'):
    source=HERE/name
    raw=source.read_bytes()
    raw_sha=hashlib.sha256(raw).hexdigest()
    assert raw_sha==freeze['hashes'][name]
    def deterministic_gzip():
        target=io.BytesIO()
        with gzip.GzipFile(filename='',mode='wb',fileobj=target,compresslevel=9,mtime=0) as handle:
            handle.write(raw)
        return target.getvalue()
    compressed=deterministic_gzip()
    assert deterministic_gzip()==compressed
    archive=HERE/(name+'.gz')
    archive.write_bytes(compressed)
    restored=gzip.decompress(archive.read_bytes())
    assert restored==raw
    assert source.read_bytes()==raw
    records.append({'original_path':name,'original_sha256':raw_sha,'original_bytes':len(raw),
                    'gzip_path':archive.name,'gzip_sha256':hashlib.sha256(compressed).hexdigest(),
                    'gzip_bytes':len(compressed),'gzip_compresslevel':9,'gzip_mtime':0,
                    'gzip_filename_header':'','deterministic_second_encoding_equal':True,
                    'decompressed_bytes':len(restored),'decompressed_sha256':hashlib.sha256(restored).hexdigest(),
                    'round_trip_byte_for_byte_equal':True,'original_preserved':True,
                    'original_matches_precomparison_freeze':True})
mapping={'purpose':'Deterministic lossless archive of frozen independent results; all old freeze files and original raw files remain unchanged.',
         'raw_originals_to_exclude_from_git_only':['independent_rows.json','independent_columns.json'],
         'restore_in_fresh_checkout':'gzip -dk independent_rows.json.gz independent_columns.json.gz',
         'files':records}
(HERE/'archive_mapping.json').write_text(json.dumps(mapping,indent=2)+'\n')
print(json.dumps(mapping,indent=2))
