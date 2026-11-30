"""One narrow read-only staging-warning review. No full-package/math rerun."""
from pathlib import Path, PurePosixPath
from collections import Counter
import hashlib
import json
import re
import subprocess
import sys

ROOT=Path('/workspace/scratch/e844b1884790/q30_staging_warning_verify')
REPO=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
ORIGINAL=Path('/workspace/scratch/e844b1884790/q30_publication_verify')
COPY='audit/crim4_q_d4_o_and_routes/publication/final_check'
FINAL='audit/crim4_q_d4_o_and_routes/FINAL_PUBLICATION_SHA256SUMS.txt'
ORIGINAL_SEAL='1202bdc273c36217d0620fe5a6c168c4950838b05419d4453bffc5ff2d8b1fd2'
records=[]
checks=[]

def sha(data): return hashlib.sha256(data).hexdigest()

def check(label,condition,**observed):
    result={'check':label,'ok':bool(condition),**observed}
    checks.append(result)
    print(json.dumps(result,ensure_ascii=False))
    return bool(condition)

def git(label,args,keep_stdout=True):
    command=['git',*args]
    p=subprocess.run(command,cwd=REPO,capture_output=True)
    out=ROOT/'commands'
    out.mkdir(exist_ok=True)
    if keep_stdout:
        (out/(label+'.stdout')).write_bytes(p.stdout)
    (out/(label+'.stderr')).write_bytes(p.stderr)
    (out/(label+'.exit.txt')).write_text(str(p.returncode)+'\n')
    records.append({'label':label,'command':command,'cwd':str(REPO),'exit':p.returncode,'stdout_bytes':len(p.stdout),'stdout_sha256':sha(p.stdout),'stderr_bytes':len(p.stderr),'stderr_sha256':sha(p.stderr),'raw_stdout_saved':keep_stdout})
    return p

def parse_inventory(data):
    result={}
    for line in data.decode('utf-8').splitlines():
        match=re.fullmatch(r'([0-9a-f]{64}) [ *](.+)',line)
        assert match, 'Malformed checksum row'
        digest,rel=match.groups()
        assert rel not in result and not PurePosixPath(rel).is_absolute() and '..' not in PurePosixPath(rel).parts
        result[rel]=digest
    return result

def main():
    p=git('01_diff_cached_check',['diff','--cached','--check'])
    diagnostics=[]
    for line in p.stdout.decode('utf-8').splitlines()+p.stderr.decode('utf-8').splitlines():
        match=re.match(r'^(.*):(\d+): (.*)$',line)
        if match:
            diagnostics.append({'path':match.group(1),'line':int(match.group(2)),'kind':match.group(3)})
    counts=Counter(row['kind'] for row in diagnostics)
    allowed={'trailing whitespace.','new blank line at EOF.'}
    check('cached check actual exit and diagnostic classes',p.returncode==2 and bool(diagnostics) and set(counts)<=allowed,actual_exit=p.returncode,classes=dict(counts),diagnostic_count=len(diagnostics),diagnostic_paths=len({x['path'] for x in diagnostics}))
    conflict_diagnostics=[row for row in diagnostics if 'conflict' in row['kind'].lower()]
    check('no conflict-marker diagnostics',not conflict_diagnostics,diagnostics=conflict_diagnostics)
    (ROOT/'diagnostics.json').write_text(json.dumps(diagnostics,ensure_ascii=False,indent=2)+'\n')
    p=git('02_unmerged_index',['ls-files','--unmerged','-z'])
    check('no unmerged index entries',p.returncode==0 and p.stdout==b'',actual_exit=p.returncode,output_bytes=len(p.stdout))
    p=git('03_staged_paths',['diff','--cached','--name-only','-z'])
    staged={x for x in p.stdout.decode('utf-8').split('\x00') if x}
    check('pre-attachment staged scope has 1278 paths',p.returncode==0 and len(staged)==1278,actual_exit=p.returncode,paths=len(staged))
    p=git('04_staged_final_inventory',['show',':'+FINAL])
    working=(REPO/FINAL).read_bytes()
    check('provisional final inventory staged bytes equal working bytes',p.returncode==0 and p.stdout==working,actual_exit=p.returncode,sha256=sha(working),bytes=len(working))
    inventory=parse_inventory(p.stdout)
    check('provisional final inventory exactly covers staged paths except itself',set(inventory)==staged-{FINAL} and len(inventory)==1277,inventory_count=len(inventory),missing=sorted(staged-{FINAL}-set(inventory)),extra=sorted(set(inventory)-(staged-{FINAL})),self_excluded=FINAL not in inventory)
    seal=(ORIGINAL/'SHA256SUMS.txt').read_bytes()
    assert sha(seal)==ORIGINAL_SEAL
    sources=parse_inventory(seal)
    source_expected=set(sources)|{'SHA256SUMS.txt'}
    actual_source={str(p.relative_to(ORIGINAL)) for p in ORIGINAL.rglob('*') if p.is_file()}
    actual_copy={str(p.relative_to(REPO/COPY)) for p in (REPO/COPY).rglob('*') if p.is_file()}
    staged_copy={x[len(COPY)+1:] for x in staged if x.startswith(COPY+'/')}
    check('copied publication seal exact file set',actual_source==source_expected==actual_copy==staged_copy,original_files=len(actual_source),expected_files=len(source_expected),working_copy_files=len(actual_copy),staged_copy_files=len(staged_copy),original_extra=sorted(actual_source-source_expected),copy_missing=sorted(source_expected-actual_copy),copy_extra=sorted(actual_copy-source_expected),stage_missing=sorted(source_expected-staged_copy),stage_extra=sorted(staged_copy-source_expected))
    sources['SHA256SUMS.txt']=ORIGINAL_SEAL
    copies=[]
    for number,(rel,digest) in enumerate(sorted(sources.items()),1):
        original=(ORIGINAL/rel).read_bytes()
        copied=(REPO/COPY/rel).read_bytes()
        p=git(f'copy_blob_{number:02d}',['show',':'+COPY+'/'+rel],keep_stdout=False)
        item={'path':rel,'expected_sha256':digest,'original_sha256':sha(original),'working_copy_sha256':sha(copied),'staged_blob_sha256':sha(p.stdout),'staged_git_exit':p.returncode,'bytes':len(original)}
        copies.append(item)
        check('publication evidence source/worktree/index exact',p.returncode==0 and sha(original)==digest and original==copied==p.stdout and inventory.get(COPY+'/'+rel)==digest,**item)
    (ROOT/'copy_bindings.json').write_text(json.dumps(copies,ensure_ascii=False,indent=2)+'\n')
    # No staged input is changed here; these are the exact before-attachment
    # inventory and index reads. Subsequent administrative attachments require
    # their own enlarged final inventory from the root, not this report.
    result={'scope':'narrow staging warning classes, copied publication seal, and provisional final-inventory path coverage before administrative attachments','staged_path_count':len(staged),'provisional_final_inventory_sha256':sha(working),'diagnostic_classes':dict(counts),'checks':checks,'commands':records,'failed_checks':sum(not x['ok'] for x in checks),'mathematical_programs_executed':0,'repository_files_written':0}
    (ROOT/'result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'completed_checks':len(checks),'failed_checks':result['failed_checks'],'git_exit_counts':dict(Counter(x['exit'] for x in records)),'full_package_rerun':False},ensure_ascii=False))
    return 1 if result['failed_checks'] else 0

if __name__=='__main__':
    sys.exit(main())
