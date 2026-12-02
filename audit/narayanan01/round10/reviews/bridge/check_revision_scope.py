#!/usr/bin/env python3
"""Byte-level v2 scope verification only; no mathematical diagnostic rerun.

Unified diffs are not canonical. Verify the supplied diff by interpreting its
hunks against frozen v1 and reproducing v2 exactly, not by byte-comparing two
different diff engines' hunk choices.
"""
from pathlib import Path
import hashlib, json, re

B=Path('/workspace/scratch/narayanan-round10-20261202/bridge')
R=Path('/workspace/scratch/narayanan-round10-20261202/reviews/bridge')
expected={
 'ETA_ZERO_D_COVERAGE.author.md':'b83cdb161e7c73e31001245ad50d287101a8ce7caa57adfd12c71514eee355e4',
 'frozen-v1/ETA_ZERO_D_COVERAGE.author.md':'e695ec5f5cd9d0f72b1d901e9951b35736cafcf8e782d4da8cb30dacaaa9d4a2',
 'j/ETA_ZERO_J_BOUND.author.md':'eb8244c077cff896168df6521fa1252cb7bf00cb1f9dad7b2c99a5811f066304',
 'D_revision_v1_to_v2.zero-context.diff':'400c96d6c5813953a97ab5e0d28367be9dd5a45e77991d762f81956a1554c689'}
observations=[]
for name,h in expected.items():
 actual=hashlib.sha256((B/name).read_bytes()).hexdigest()
 assert actual==h,(name,actual,h)
 observations.append({'file':name,'observed_sha256':actual,'matches_claim':True})
old=(B/'frozen-v1/ETA_ZERO_D_COVERAGE.author.md').read_text()
new=(B/'ETA_ZERO_D_COVERAGE.author.md').read_text()
def sections(s):
 matches=list(re.finditer(r'(?m)^## (\d+)\.',s))
 return {int(m.group(1)):s[m.start():matches[k+1].start() if k+1<len(matches) else len(s)] for k,m in enumerate(matches)}
a,b=sections(old),sections(new)
for n in (1,3,4,5,6,9):
 assert a[n]==b[n],n
 observations.append({'D_section':n,'byte_content_unchanged':True})
equations_equal=re.findall(r'\\\[(.*?)\\\]',a[8],re.S)==re.findall(r'\\\[(.*?)\\\]',b[8],re.S)
assert equations_equal
observations.append({'D_section_8_displayed_equations_unchanged':equations_equal})

old_lines=old.splitlines(keepends=True)
patch=(B/'D_revision_v1_to_v2.zero-context.diff').read_text().splitlines(keepends=True)
assert patch[:2]==['--- frozen-v1/ETA_ZERO_D_COVERAGE.author.md\n','+++ ETA_ZERO_D_COVERAGE.author.md\n']
out=[];cursor=0;k=2;hunks=0
while k<len(patch):
 header=re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@\n',patch[k])
 assert header,patch[k]
 old_start=int(header[1]);old_len=int(header[2] or 1)
 new_start=int(header[3]);new_len=int(header[4] or 1)
 start=old_start-1 if old_len else old_start
 assert start>=cursor
 out.extend(old_lines[cursor:start]);cursor=start
 assert len(out)==(new_start-1 if new_len else new_start)
 k+=1;used_old=used_new=0
 while k<len(patch) and not patch[k].startswith('@@ '):
  line=patch[k];kind=line[0];body=line[1:]
  assert kind in ('-','+',' '),line
  if kind in ('-',' '):
   assert old_lines[cursor]==body,(cursor,old_lines[cursor],body)
   cursor+=1;used_old+=1
  if kind in ('+',' '):out.append(body);used_new+=1
  k+=1
 assert (used_old,used_new)==(old_len,new_len)
 hunks+=1
out.extend(old_lines[cursor:])
assert ''.join(out)==new
observations.append({'supplied_diff_exactly_transforms_frozen_v1_into_v2':True,'checked_hunk_count':hunks,'method':'Validate every old line, hunk offsets/counts, and exact reconstructed new bytes'})
initial=hashlib.sha256((R/'REVIEW.initial.md').read_bytes()).hexdigest()
assert initial=='a688418b8dd6a4939eef23342313377418a9106205b281ba60f8c8df47f90b7f'
observations.append({'initial_review_preserved_sha256':initial})
print(json.dumps({'scope':'Byte-level revision scope check only; local mathematical diagnostic not rerun','observations':observations},ensure_ascii=False,indent=2))
