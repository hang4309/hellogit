#!/usr/bin/env python3
"""Publication byte integrity only: no math, SG, automaton, or old code runs."""
from pathlib import Path
import hashlib,json,subprocess
ROOT=Path('/workspace/scratch/ed9e1de5dec9/m34_fresh_verification/publication')
OWN=ROOT.parent
REPO=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
CORE='audit/crim4_q_m34/publication_core_manifest.json'
CORE_SHA='a7d58b54719ea12da0a1decd6df57811f0416a2fc4b2d03ac8143e0f82d3fb7c'
COMMIT='9b1535a18da79a7b65d1c0bd6d3033e035957f87'
TAIL_SHA='a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45'
TAIL_BYTES=17004
def digest(data):return hashlib.sha256(data).hexdigest()
def git(*args):
    result=subprocess.run(['git',*args],cwd=REPO,capture_output=True)
    assert result.returncode==0,(args,result.stderr.decode())
    return result.stdout
raw=(REPO/CORE).read_bytes()
assert digest(raw)==CORE_SHA
manifest=json.loads(raw)
assert manifest['fixed_input']==COMMIT
assert git('rev-parse','HEAD').decode().strip()==COMMIT
entries=manifest['files']
assert len(entries)==197
paths=[entry['path'] for entry in entries]
assert len(set(paths))==len(paths)
checks=[]
for entry in entries:
    path=REPO/entry['path']
    assert path.resolve().is_relative_to(REPO.resolve())
    assert not path.is_symlink() and path.is_file()
    data=path.read_bytes()
    actual=digest(data)
    assert actual==entry['sha256'] and len(data)==entry['bytes'],entry['path']
    checks.append({'path':entry['path'],'bytes':len(data),'sha256':actual})
tracked={x.decode() for x in git('diff','--name-only','-z',COMMIT).split(b'\0') if x}
untracked={x.decode() for x in git('ls-files','--others','--exclude-standard','-z').split(b'\0') if x}
changed=tracked|untracked
assert changed==set(paths)|{CORE},{'unlisted':sorted(changed-set(paths)-{CORE}),'listed_but_unchanged':sorted(set(paths)-changed)}
assert tracked=={'HANDOFF.md','research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md','research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md','research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md'}
assert len(untracked)==194

proof_checks=[]
for binding in manifest['proof_bindings']:
    frozen=(REPO/binding['frozen_path']).read_bytes()
    published=(REPO/binding['published_path']).read_bytes()
    assert digest(frozen)==binding['frozen_sha256']
    assert digest(published)==binding['published_sha256']
    anchor=b'**Fixed accepted input:**'
    assert frozen.count(anchor)==1 and published.count(anchor)==1
    fhead,fbody=frozen.split(anchor,1)
    phead,pbody=published.split(anchor,1)
    assert fbody==pbody
    assert fhead.splitlines()[0]==phead.splitlines()[0]
    assert phead.startswith(fhead.splitlines()[0]+b'\n\n**Status:**')
    assert b'independently reviewed' in phead.lower()
    assert b'CRIM4_Q_M34_REVIEW.md' in phead
    local=OWN/'main'/'frozen'/'main_manuscript.md' if 'SIX_LEFT' in binding['published_path'] else OWN/'frozen'/'support_manuscript.md'
    assert local.read_bytes()==frozen
    proof_checks.append({'published_path':binding['published_path'],'frozen_sha256':digest(frozen),'published_sha256':digest(published),'unchanged_body_bytes_including_anchor':len(anchor+fbody),'unchanged_body_sha256':digest(anchor+fbody),'frozen_header':fhead.decode(),'published_header':phead.decode()})

handoff=(REPO/'HANDOFF.md').read_bytes()
old_handoff=git('show',COMMIT+':HANDOFF.md')
tail=handoff[-TAIL_BYTES:]
assert digest(tail)==TAIL_SHA and old_handoff[-TAIL_BYTES:]==tail
assert manifest['historical_tail']=={'bytes':TAIL_BYTES,'sha256':TAIL_SHA}
first_tail_line=tail.splitlines()[0].decode()
assert first_tail_line.startswith('#'),first_tail_line

own_archives=[]
prefix='audit/crim4_q_m34/verifier/'
for path in paths:
    if path.startswith(prefix):
        relative=path[len(prefix):]
        original=OWN/relative
        assert original.is_file(),str(original)
        assert original.read_bytes()==(REPO/path).read_bytes(),relative
        own_archives.append(relative)
expected_own=set()
for relative in ['SUPPORT_SHA256SUMS','main/MAIN_SHA256SUMS']:
    seal_path=OWN/relative
    base=seal_path.parent
    for line in seal_path.read_text().splitlines():
        sha,name=line.split('  ',1)
        target=base/name
        assert digest(target.read_bytes())==sha
        expected_own.add(str(target.relative_to(OWN)))
    expected_own.add(relative)
expected_own|={'SUPPORT_MANIFEST.sha256','main/MAIN_MANIFEST.sha256'}
assert set(own_archives)==expected_own,(set(own_archives)-expected_own,expected_own-set(own_archives))
assert digest((OWN/'SUPPORT_SHA256SUMS').read_bytes())=='70782a5fcdb6b50b3535602c7d1a159523ce9c8028231b3f43413a3ddbd5d6b9'
assert digest((OWN/'main'/'MAIN_SHA256SUMS').read_bytes())=='1da1e438014caed04fcc2ded6f3d7d7413e5dca6badf865042373dabde1e13a4'

result={'purpose':'Publication byte integrity only; no mathematical re-execution','core_sha256':CORE_SHA,'head':COMMIT,'core_entries':len(entries),'actual_changed_paths':len(changed),'tracked_modified':sorted(tracked),'untracked_count':len(untracked),'files':checks,'proof_bindings':proof_checks,'handoff_tail':{'bytes':TAIL_BYTES,'sha256':digest(tail),'first_line':first_tail_line,'unchanged_from_fixed_commit':True},'verifier_archive_files_bound_to_unchanged_originals':len(own_archives),'verifier_archive_paths':sorted(own_archives)}
out=ROOT/'core_integrity_observations_v1.json'
assert not out.exists()
out.write_text(json.dumps(result,indent=2)+'\n')
(ROOT/'core_manifest_snapshot.json').write_bytes(raw)
(ROOT/'tracked_publication.diff').write_bytes(git('diff',COMMIT,'--',*sorted(tracked)))
print(json.dumps({key:value for key,value in result.items() if key not in {'files','verifier_archive_paths'}},indent=2))
