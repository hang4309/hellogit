#!/usr/bin/env python3
"""R50 issue refresh: exact document checks and named rational identities only."""
from pathlib import Path
from fractions import Fraction as F
import datetime
import hashlib
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    inventory = json.loads((HERE/'inventory.json').read_text())
    prior = (ROOT/'audit/narayanan01/round49/issue_review.md').read_text()
    assert all(x['sha256'] in prior for x in inventory['direct_checks'])
    assert all(x['body_matches_listing'] and x['request_success'] and
               x['declared_comments'] == x['all_pages_comments'] == 0
               for x in inventory['direct_checks'])
    assert inventory['list_entries'] < 100
    controls = [ROOT/'research/NARAYANAN_01_ROUND12.md',
                ROOT/'research/NARAYANAN_01_ETA_ZERO_D_COVERAGE.md']
    assert all(not any(c in p.read_bytes() for c in (8,12,13)) for p in controls)
    docs = [ROOT/f'research/NARAYANAN_01_ROUND{i}.md' for i in range(12,26)]
    assert all('\\`' not in p.read_text() for p in docs)
    assert all('\\n- ' not in p.read_text() for p in docs)

    # q=28 check of the original gate in R40, not a graph-size sweep.
    q=28
    phi=F(3*q,q-1)
    A=phi+F(q,2*(q-1))
    exact_gate=4*(q-1)-(q-1)*A
    wrong_gate=4*(q-1)-(q-1)*phi
    assert exact_gate == F(q,2)-4 == 10
    assert wrong_gate == q-4 == 24
    assert q-10 > exact_gate

    # R28 comparison at its stated parameter example.
    m,k=3,5
    phi28=13*F(4,2*3)
    A28=phi28+F(6,2*5)
    reciprocal_sum=F(k,1)/A28
    assert phi28 == F(26,3) and A28 == F(139,15)
    assert reciprocal_sum == F(75,139) < F(5,9)
    assert F(6,2*m-1)*reciprocal_sum == F(90,139) < F(2,2*m-3)

    # Literal four-edge collision identity from issue 26, not enumeration.
    old_mass=F(52+4*60,12)
    B=F(4,12)
    assert old_mass == F(73,3)
    assert F(2,5)*B == F(2,15) < old_mass-1

    cmd=['python3','audit/narayanan01/round44/notation_lint.py']
    lint=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True)
    (HERE/'notation_lint.stdout.json').write_text(lint.stdout)
    (HERE/'notation_lint.stderr.txt').write_text(lint.stderr)
    assert lint.returncode == 0, 'Current inherited notation gate failed; inspect saved output'

    paths=[ROOT/'lakefile.lean', ROOT/'.github/workflows/narayanan-research.yml',
           ROOT/'HANDOFF.md', *docs,
           ROOT/'research/NARAYANAN_01_ROUND28.md',
           ROOT/'research/NARAYANAN_01_ROUND33.md',
           ROOT/'research/NARAYANAN_01_ROUND40.md',
           ROOT/'Narayanan45RowRestoration.lean',
           ROOT/'Narayanan46RowRestoration.lean',
           ROOT/'Narayanan49MissingSlotUnion.lean']
    result={'started_at':started,
            'ended_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'head_at_check':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
            'issue_bodies_match_R49':True,
            'comment_collections_complete_and_empty':True,
            'new_issues':[],
            'R40_q28':{'Phi':str(phi),'A':str(A),'original_K_threshold':str(exact_gate),'incorrect_Phi_only_threshold':str(wrong_gate)},
            'R28_parameter_example':{'Phi':str(phi28),'A':str(A28),'sum_reciprocals':str(reciprocal_sum),'loss_cap':str(F(6,5)*reciprocal_sum)},
            'issue26_named_identity':{'W=K':str(old_mass),'B':str(B),'h0B':str(F(2,5)*B)},
            'notation_lint':{'command':cmd,'exit_code':lint.returncode},
            'source_sha256':{str(p.relative_to(ROOT)):sha(p) for p in paths},
            'scope':'No graph enumeration, Lean compilation, CI execution, or network mutation.'}
    (HERE/'check_result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
