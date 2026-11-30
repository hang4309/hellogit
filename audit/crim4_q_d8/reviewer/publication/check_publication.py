#!/usr/bin/env python3
"""Publication binding only: byte identity, scope and navigation.

No mathematical checker is imported or executed. The sealed mathematical
verdict is an input, and no move, DFA, SG or parameter calculation is run.
"""
from pathlib import Path
import difflib
import hashlib
import json
import re
import subprocess

ROOT = Path(__file__).parent
REPO = ROOT.parent.parent/'open-math-research'
BASE = 'b0d32b10887aee19d98c3dde1443591f208e63d5'
CORE_PATH = 'audit/crim4_q_d8/publication_core_manifest.json'
CORE_SHA = '2b6aa64444effaa048628e8a4088402258647e22313b969a3e65f89f497fbbc0'
TAIL_MARKER = '## 以下完整保留原有总交接（历史快照）'
TAIL_SHA = 'a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(['git',*args],cwd=REPO)


def old(path):
    return git('show',BASE+':'+path).decode()


def text(path):
    return (REPO/path).read_text()


def main():
    core_bytes=(REPO/CORE_PATH).read_bytes()
    assert sha(core_bytes)==CORE_SHA
    core=json.loads(core_bytes)
    assert core['fixed_input']==BASE
    assert len(core['files'])==core['file_count']==68
    seen=set();content_bytes=0
    for record in core['files']:
        path=record['path']
        assert path not in seen and not Path(path).is_absolute() and '..' not in Path(path).parts
        seen.add(path)
        data=(REPO/path).read_bytes()
        assert len(data)==record['bytes'] and sha(data)==record['sha256'],path
        content_bytes+=len(data)
    assert content_bytes==core['content_bytes']==1003504
    assert git('rev-parse','HEAD').decode().strip()==BASE
    assert git('branch','--show-current').decode().strip()=='crim4-staircase-sg-20261129'

    accepted=json.loads(text('audit/crim4_q_d8/accepted_reports.json'))
    assert accepted['fixed_input']==BASE
    assert accepted['reviewer_accepts'] and accepted['fresh_verifier_accepts']
    for report in accepted['reports']:
        assert sha((REPO/report['archive_path']).read_bytes())==report['sha256']
        assert report['archive_path'] in seen
    reviewer_root=REPO/'audit/crim4_q_d8/reviewer'
    reviewer_seal=json.loads((reviewer_root/'sealed_manifest.json').read_text())
    assert sha((reviewer_root/'sealed_manifest.json').read_bytes())=='d38ba07271caddb5e93915d2f977d7e389d01d7f710fc227a9d9371f53df4f52'
    assert len(reviewer_seal['artifacts'])==22
    for item in reviewer_seal['artifacts']:
        data=(reviewer_root/item['path']).read_bytes()
        assert len(data)==item['bytes'] and sha(data)==item['sha256'],item['path']
        assert str((reviewer_root/item['path']).relative_to(REPO)) in seen
    verifier_root=REPO/'audit/crim4_q_d8/verifier'
    verifier_seal=json.loads((verifier_root/'MATH_VERDICT_SEAL.json').read_text())
    assert verifier_seal['accepted_input_commit']==BASE
    assert verifier_seal['publication_candidate_read_before_seal'] is False
    assert verifier_seal['reviewer_report_read_before_seal'] is False
    for path,digest in verifier_seal['artifact_sha256'].items():
        assert sha((verifier_root/path).read_bytes())==digest,path
        assert str((verifier_root/path).relative_to(REPO)) in seen

    # The old author manifests retain their original basenames. Proof
    # identities resolve to the explicit central frozen archive; other
    # original artifacts resolve in the corresponding author directory.
    author_binding_count=0
    author_manifests=[
        ('main','FROZEN_D8_ODD_DRAFT.json','artifacts'),
        ('endpoint','FROZEN_MANIFEST.json','files'),
        ('endpoint','EXECUTION_EVIDENCE_MANIFEST.json','artifacts_sha256'),
    ]
    for role,manifest_name,key in author_manifests:
        base=REPO/'audit/crim4_q_d8/author'/role
        manifest=json.loads((base/manifest_name).read_text())
        for name,digest in manifest[key].items():
            artifact=(REPO/'audit/crim4_q_d8/frozen'/name) if name.startswith('CRIM4_') and name.endswith('.md') else base/name
            assert sha(artifact.read_bytes())==digest,(role,name)
            assert str(artifact.relative_to(REPO)) in seen
            author_binding_count+=1

    new_status=('**Status:** independently reviewed for the stated scope. See the\n'
                '[D8 review record](../audit/CRIM4_Q_D8_REVIEW.md) for the separate\n'
                'Reviewer and fresh-context Verifier evidence. The combined all-odd\n'
                'D8 result is stated in [Q Section 25](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#25-terminal-zero-replies-close-original-d8-30-november-2026).\n')
    bindings=json.loads(text('audit/crim4_q_d8/proof_bindings.json'))
    diffs=[];binding_observations=[]
    for binding in bindings:
        frozen=(REPO/binding['frozen_path']).read_bytes()
        published=(REPO/binding['published_path']).read_bytes()
        assert sha(frozen)==binding['frozen_sha256'] and sha(published)==binding['published_sha256']
        original=frozen.decode()
        if binding['published_path'].endswith('D8_ODD_SUPPORT.md'):
            old_status=('**Status:** author draft frozen for independent review. No independent\n'
                        'acceptance is claimed by this manuscript or its author checker.\n')
            assert original.count(old_status)==1
            expected=original.replace(old_status,new_status,1)
            gap_one='|---|---:|---:|---:|---:|---:|---|---:|\n\n| p1'
            gap_two='|---|---|\n\n| `research/CRIM4_COMPOSITION_GAME.md`'
            assert expected.count(gap_one)==expected.count(gap_two)==1
            expected=expected.replace(gap_one,gap_one.replace('\n\n','\n'),1)
            expected=expected.replace(gap_two,gap_two.replace('\n\n','\n'),1)
            changes='Status/navigation and exactly two appendix table-gap deletions'
        else:
            old_status='**Status:** frozen author candidate, awaiting independent review.\n'
            assert original.count(old_status)==1
            expected=original.replace(old_status,new_status,1)
            changes='Status/navigation only'
        assert expected.encode()==published,binding['published_path']
        diffs.extend(difflib.unified_diff(original.splitlines(keepends=True),published.decode().splitlines(keepends=True),
                    fromfile='frozen/'+Path(binding['frozen_path']).name,tofile=binding['published_path']))
        binding_observations.append({'published_path':binding['published_path'],'allowed_changes':changes,
                                     'all_other_bytes_unchanged':True})
    assert ''.join(diffs)==text('audit/crim4_q_d8/proof_publication.diff')

    handoff=text('HANDOFF.md')
    historical=handoff[handoff.index(TAIL_MARKER):].encode()
    old_handoff=old('HANDOFF.md')
    old_historical=old_handoff[old_handoff.index(TAIL_MARKER):].encode()
    assert historical==old_historical and len(historical)==17004 and sha(historical)==TAIL_SHA
    handoff_current=handoff[:handoff.index(TAIL_MARKER)]

    # Exact retention of the older accepted mathematical bodies.
    bodies={}
    for path in ['research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md','research/CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md']:
        before=old(path);after=text(path)
        old_body=before[before.index('**Status:**'):]
        new_body=after[after.index('**Status:**'):]
        assert old_body==new_body,path
        bodies[path]={'marker':'**Status:**','sha256':sha(new_body.encode())}
    q_path='research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'
    q_old=old(q_path);q_new=text(q_path)
    section_one='## 1. Single-spike notation and partition form'
    old_hygiene='## 25. Research hygiene'
    new_twenty_five='## 25. Terminal-zero replies close original D8 (30 November 2026)'
    new_hygiene='## 26. Research hygiene'
    retained_old=q_old[q_old.index(section_one):q_old.index(old_hygiene)]
    retained_new=q_new[q_new.index(section_one):q_new.index(new_twenty_five)]
    assert retained_old==retained_new
    assert q_old[q_old.index(old_hygiene)+len(old_hygiene):]==q_new[q_new.index(new_hygiene)+len(new_hygiene):]
    bodies[q_path]={'sections':'1-24 unchanged; Research hygiene body unchanged with heading renumbered',
                    'retained_sections_sha256':sha(retained_new.encode())}
    plan_path='research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md'
    plan_old=old(plan_path);plan_new=text(plan_path)
    marker='### Current Q checkpoint:'
    assert plan_old[:plan_old.index(marker)]==plan_new[:plan_new.index(marker)]
    bodies[plan_path]={'pre_current_checkpoint_sha256':sha(plan_new[:plan_new.index(marker)].encode())}
    changed_tracked=set(git('diff','--name-only',BASE).decode().splitlines())
    expected_changed={'HANDOFF.md',q_path,plan_path,
        'research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md',
        'research/CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md'}
    assert changed_tracked==expected_changed,changed_tracked

    # Summary consistency is checked as metadata binding, not mathematics.
    q_section=q_new[q_new.index(new_twenty_five):q_new.index(new_hygiene)]
    plan_current=plan_new[plan_new.index(marker):]
    audit=text('audit/CRIM4_Q_D8_REVIEW.md')
    assert '**本轮只处理 D8，已证 G(1^6,d,0,1)=1，覆盖所有奇 d>=3。**' in handoff_current
    assert '十一项排二' in handoff_current and '七项待证' in handoff_current
    assert '十项闭合、八项待证' in handoff_current
    assert 'D3、D4、D5、D6、M23、M34、M45' in handoff_current
    assert '原父 d=3 的 D7 是 (1^6,2,1,1)' in handoff_current
    assert '父局面的 SG=2、一般 Q 排二、精确 Q=3 和阶梯结论仍未证明' in handoff_current
    for name,region in [('Q Section 25',q_section),('current plan',plan_current),('D8 audit',audit)]:
        normalized=' '.join(region.split())
        assert 'odd d>=3' in normalized or r'd\ge3\text{ odd}' in normalized,name
        assert 'eleven' in normalized and 'seven' in normalized and 'ten' in normalized and 'eight' in normalized,name
        assert 'D7' in normalized and ('remains open' in normalized or 'remains additional' in normalized),name
        assert ('c>=4' in normalized or 'c=d-1>=4' in normalized) and 'c=2' in normalized,name
    for region in [q_section,plan_current,audit]:
        normalized=''.join(region.split())
        assert 'D3,D4,D5,D6,M23,M34,M45' in normalized

    current_regions={
        'HANDOFF.md':handoff_current,
        q_path:q_new[:q_new.index(section_one)]+q_section,
        plan_path:plan_current,
        'audit/CRIM4_Q_D8_REVIEW.md':audit,
        'research/CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md':text('research/CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md'),
        'research/CRIM4_Q_SIX_LEFT_D8_D3_ENDPOINT.md':text('research/CRIM4_Q_SIX_LEFT_D8_D3_ENDPOINT.md'),
    }
    for path in ['research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md','research/CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md']:
        value=text(path);current_regions[path]=value[:value.index('**Status:**')]
    links=[]
    q_anchor='25-terminal-zero-replies-close-original-d8-30-november-2026'
    for path,region in current_regions.items():
        for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)',region):
            if re.match(r'^[a-zA-Z]+://',target):
                continue
            destination,sep,anchor=target.partition('#')
            resolved=((REPO/path).parent/destination).resolve() if destination else (REPO/path)
            assert resolved.is_file(),(path,target)
            assert resolved.is_relative_to(REPO)
            if anchor:
                assert anchor==q_anchor and resolved==REPO/q_path,(path,target)
                assert new_twenty_five in resolved.read_text()
            links.append({'source':path,'target':target,'resolved':str(resolved.relative_to(REPO))})
    historical_missing=[]
    for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)',historical.decode()):
        if re.match(r'^[a-zA-Z]+://',target):
            continue
        destination=target.partition('#')[0]
        if destination and not (REPO/destination).exists():
            historical_missing.append(target)
    baseline_historical_missing=[]
    for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)',old_historical.decode()):
        if re.match(r'^[a-zA-Z]+://',target):
            continue
        destination=target.partition('#')[0]
        if destination:
            present=subprocess.run(['git','cat-file','-e',BASE+':'+destination],
                                   cwd=REPO,capture_output=True)
            if present.returncode:
                baseline_historical_missing.append(target)
    assert set(historical_missing)==set(baseline_historical_missing),historical_missing

    external=json.loads(text('audit/crim4_q_d8/external_status.json'))
    # External facts remain root-provided provenance; do not contact services.
    assert not re.search(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}',json.dumps(external))
    observation={'core_manifest_sha256':CORE_SHA,'core_files':68,'core_content_bytes':content_bytes,
        'proof_binding':binding_observations,'reviewer_sealed_artifacts':22,
        'verifier_sealed_artifacts':len(verifier_seal['artifact_sha256']),
        'author_manifest_bindings':author_binding_count,'retained_bodies':bodies,
        'historical_handoff_tail':{'bytes':17004,'sha256':TAIL_SHA,'unchanged':True},
        'scope':{'K':'SG1, all odd d>=3 assembled from distinct domains',
                 'parent_odd_d_ge5':{'closed':11,'open':7},'parent_d3':{'closed':10,'open':8},
                 'original_parent_d3_D7':'open','parent_equality_general_Q_staircase':'open'},
        'current_relative_links_checked':links,'inherited_historical_missing_links':historical_missing,
        'b0_historical_missing_links':baseline_historical_missing,
        'external':'Root provenance only; not independently re-fetched in publication review.',
        'mathematics_rerun':False}
    (ROOT/'observations.json').write_text(json.dumps(observation,indent=2,ensure_ascii=False)+'\n')
    print('PASS: all 68 frozen core files and 1,003,504 content bytes match their exact hashes.')
    print('PASS: frozen-to-published differences are exactly allowed status/navigation and two table-gap repairs.')
    print('PASS: both sealed mathematical evidence packages and author provenance bindings are present and unchanged.')
    print('PASS: historical tail is unchanged at 17,004 bytes; old mathematical bodies retained.')
    print('PASS: current scopes, 11/7 and 10/8 ledgers, original d3 D7 opening and current relative links agree.')
    print('Publication-only check; no mathematical checker or external service call was run.')


if __name__=='__main__':
    main()
