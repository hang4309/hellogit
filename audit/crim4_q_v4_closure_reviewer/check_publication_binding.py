#!/usr/bin/env python3
"""Byte/hash and editorial-diff binding only; no mathematical checks rerun."""
import argparse
import difflib
from hashlib import sha256
import json
from pathlib import Path
import re

ap=argparse.ArgumentParser()
ap.add_argument('--manifest',type=Path,required=True)
ap.add_argument('--out',type=Path,required=True)
args=ap.parse_args()
args.out.mkdir(parents=True,exist_ok=True)
MANIFEST_HASH='2af1e39ad725358d73b55a02f109357b98343c4e9c58952a9bb4b74175cd883f'
EXPECTED={
 'CRIM4_Q_R_SHORT_REPLACEMENTS.md':(
  '95c478316907b8741ecbb61469797549ae59ab86b692cec53825460513e2e668',
  '0dfd7590f0311656dbbdbfd155fad7b82177a350ecc77bfb89e5489b4599de91'),
 'CRIM4_Q_R_FOUR_RIGHT_ONES.md':(
  '1556ace9bedab473081f2ef410f73a6212d313eeb8baae8567f1a65eb34dbb67',
  '61a4b86341226b55961f5a11fa519b7424577c3a3bfcd22c3ea6f988b6b91e6d'),
 'CRIM4_Q_FOUR_LEFT_V4_CLOSURE.md':(
  'f8b90736bddb6166ecb902eab143c5a909135f4bec3d53a4d41165275c833f43',
  'bf7aaba74a44c1c72601e6da75cb69e1a5e104e6b4bb405aee1f93d31ea922d6'),
}
data=args.manifest.read_bytes()
assert sha256(data).hexdigest()==MANIFEST_HASH
manifest=json.loads(data)
assert set(manifest)==set(EXPECTED)
out={'manifest_sha256':MANIFEST_HASH,'bindings':{},'math_checker_rerun':False}
texts={}

def normalized(s):
    return s.replace('\\[','$$').replace('\\]','$$')
def display_math(s):
    return re.findall(r'\$\$(.*?)\$\$',normalized(s),re.S)
def tables(s):
    result=[]
    active=[]
    for line in s.splitlines()+['']:
        if line.startswith('|'):
            active.append(line)
        elif active:
            block='\n'.join(active)
            if 'SHA-256' not in block:
                result.append(block)
            active=[]
    return result
def between(s,start,end=None):
    s=normalized(s)
    tail=s.split(start,1)[1]
    return tail.split(end,1)[0] if end is not None else tail

for name,(draft_hash,final_hash) in EXPECTED.items():
    item=manifest[name]
    assert item['draft_sha256']==draft_hash and item['final_sha256']==final_hash
    db=Path(item['draft']).read_bytes(); fb=Path(item['final']).read_bytes()
    assert sha256(db).hexdigest()==draft_hash
    assert sha256(fb).hexdigest()==final_hash
    draft=db.decode(); final=fb.decode(); texts[name]=(draft,final)
    assert display_math(draft)==display_math(final),name
    old_tables=tables(draft)
    if name=='CRIM4_Q_R_SHORT_REPLACEMENTS.md':
        old_tables=[x.replace('d=3,k=2,t=0','d=3,k=2,q=0') for x in old_tables]
    assert old_tables==tables(final),name
    raw_diff=''.join(difflib.unified_diff(draft.splitlines(True),final.splitlines(True),
       fromfile='reviewed-draft/'+name,tofile='publication/'+name))
    editorial_diff=''.join(difflib.unified_diff(normalized(draft).splitlines(True),
       normalized(final).splitlines(True),fromfile='normalized-reviewed-draft/'+name,
       tofile='normalized-publication/'+name))
    raw_path=args.out/(name+'.independent.diff')
    norm_path=args.out/(name+'.normalized.diff')
    raw_path.write_text(raw_diff); norm_path.write_text(editorial_diff)
    out['bindings'][name]={'draft_sha256':draft_hash,'final_sha256':final_hash,
       'display_math_blocks_unchanged':len(display_math(draft)),
       'mathematical_tables_unchanged':len(old_tables),
       'independent_diff_sha256':sha256(raw_diff.encode()).hexdigest(),
       'normalized_diff_sha256':sha256(editorial_diff.encode()).hexdigest()}

hkold,hknew=texts['CRIM4_Q_R_SHORT_REPLACEMENTS.md']
rold,rnew=texts['CRIM4_Q_R_FOUR_RIGHT_ONES.md']
aold,anew=texts['CRIM4_Q_FOUR_LEFT_V4_CLOSURE.md']
assert between(hkold,'## 2. A restricted terminal-two value one')==between(hknew,'## 2. A restricted terminal-two value one')
assert between(rold,'## 3. Two terminal-two values after R','## 7. Acyclic assembly and precise scope')==between(rnew,'## 3. Two terminal-two values after R','## 7. Acyclic assembly and precise scope')
assert between(aold,'## 2. The restricted R/A NN-terminal SG-1 support','## 5. Assembly of the v=4 theorem and the new corollary')==between(anew,'## 2. The restricted R/A NN-terminal SG-1 support','## 5. Assembly of the v=4 theorem and the new corollary')
old_assembly=between(aold,'## 5. Assembly of the v=4 theorem and the new corollary','## 6. Dependency order and scope')
new_assembly=between(anew,'## 5. Assembly of the v=4 theorem and the new corollary','## 6. Dependency order and scope')
old_assembly=old_assembly.replace('In particular G(X_5(4,4))=2. This is the conclusion of the author proof chain,\nnot a statement that the independent review has already been completed.','In particular G(X_5(4,4))=2.')
assert old_assembly==new_assembly
out['critical_proof_sections_unchanged_after_delimiter_normalization']={
    'HK':'Sections 2 through 6', 'R':'Sections 3 through 6',
    'A':'Sections 2 through 4; Section 5 excluding only the authorship disclaimer'}
hkhash=EXPECTED['CRIM4_Q_R_SHORT_REPLACEMENTS.md'][1]
rhash=EXPECTED['CRIM4_Q_R_FOUR_RIGHT_ONES.md'][1]
assert rnew.count(hkhash)==2 and anew.count(hkhash)==2 and anew.count(rhash)==2
for old in [EXPECTED['CRIM4_Q_R_SHORT_REPLACEMENTS.md'][0],EXPECTED['CRIM4_Q_R_FOUR_RIGHT_ONES.md'][0],
            '7e27d835abf07a99188426488a580c27246550c1a909fbcaf5f0227152e57ed9']:
    assert old not in rnew and old not in anew
assert '(CRIM4_Q_R_SHORT_REPLACEMENTS.md)' in rnew
assert '(CRIM4_Q_R_FOUR_RIGHT_ONES.md)' in anew
assert '(CRIM4_Q_R_SHORT_REPLACEMENTS.md)' in anew
out['downstream_hash_occurrences']={'R_binds_HK':2,'A_binds_HK':2,'A_binds_R':2}
out['superseded_R_final_hash_absent']=True
(args.out/'publication_binding_observations.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
