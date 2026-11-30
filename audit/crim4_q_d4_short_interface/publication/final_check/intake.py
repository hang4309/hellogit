from pathlib import Path
import hashlib,json,re,subprocess
repo=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
out=Path('/workspace/scratch/e844b1884790/d4_final_publication_verify')
rel='audit/crim4_q_d4_short_interface/PUBLICATION_INPUT_SHA256SUMS.txt'
manifest=repo/rel;data=manifest.read_bytes()
expected='d453937f68df25cb5612d10045a16b175a4fe7f675d0b1436770f608ea47a95e'
assert hashlib.sha256(data).hexdigest()==expected
records=[]
for n,line in enumerate(data.decode().splitlines(),1):
 m=re.fullmatch(r'([0-9a-f]{64})\s+\*?(.+)',line);assert m,(n,line)
 path=repo/m.group(2);raw=path.read_bytes();actual=hashlib.sha256(raw).hexdigest()
 records.append({'path':m.group(2),'expected_sha256':m.group(1),'actual_sha256':actual,'bytes':len(raw),'ok':actual==m.group(1),'symlink':path.is_symlink()})
def git(*args):return subprocess.check_output(['git',*args],cwd=repo,text=True).strip()
modified=git('diff','--name-only','HEAD').splitlines();untracked=git('ls-files','--others','--exclude-standard').splitlines()
changed=set(modified+untracked);listed={x['path'] for x in records}
result={'head':git('rev-parse','HEAD'),'branch':git('branch','--show-current'),'manifest_path':rel,'manifest_sha256':expected,'manifest_count':len(records),'manifest_unique_paths':len(listed),'manifest_bytes':sum(r['bytes'] for r in records),'modified':modified,'untracked_count':len(untracked),'actual_changed_count':len(changed),'unlisted_changes':sorted(changed-listed),'listed_but_unchanged':sorted(listed-changed),'mismatches':[r for r in records if not r['ok']],'symlinks':[r['path'] for r in records if r['symlink']],'records':records}
(out/'INITIAL_MANIFEST_CHECK.json').write_text(json.dumps(result,indent=2)+'\n')
(out/'BOUND_PUBLICATION_INPUT_SHA256SUMS.txt').write_bytes(data)
print(json.dumps({k:v for k,v in result.items() if k!='records'},indent=2))
