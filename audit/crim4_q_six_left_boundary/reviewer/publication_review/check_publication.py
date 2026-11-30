#!/usr/bin/env python3
"""Publication-only hash/diff/status binding. Never runs mathematical checkers.

The five original mathematical objects and reviewer evidence are immutable.
This check binds their publication transforms, current summaries, HANDOFF
template, and audit front. Sibling verifier contents are not read.
"""
import argparse
import difflib
import hashlib
import json
from pathlib import Path
import re
import subprocess

BASE = '223f5a5a4ff4dbba708f4b3ad8f09a4ca261e899'
MATH_MANIFEST_SHA = '7b31d70b04d35525d730fe1ca9a81213ac86cd5a294fa7a8d0a32eb60f2e45a5'
AUTHOR_HASHES = {
    'boundary_author.md': 'a538876ffad4c198883c27aee0e43377f08de8aed859817d99ec65e9f2c89f9c',
    'central_author.md': '1c9378efbd829d89c4c76e3cb96419fc1c429839ec6924b211519a95276c867a',
    'endpoint_author.md': '977a55fd8d2c1ec51c900c4cb1869ae50a852a6875b4bebada3e42910a0826a3',
    'd3_author.md': 'a758a75a5ba8894ee8f73f0480b902773afec5db73399dfdae6326063d17e058',
    'b6_author.md': 'dacf79f6ff2bd17c7ac4ea6fcb8631119eb7dc7a21e87595ece876fb20efe780',
}
Q = 'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'
PLAN = 'research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md'
HANDOFF = 'HANDOFF.template.md'
BINDINGS = 'audit/crim4_q_six_left_boundary/proof_bindings.json'
PROMOTION_DIFF = 'audit/crim4_q_six_left_boundary/proof_status_link_changes.diff'
FRONT = 'audit/CRIM4_Q_SIX_LEFT_BOUNDARY_REVIEW.md'
HISTORICAL_SHA = 'a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45'
CHECKS = []


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check(ok, label, detail=None):
    CHECKS.append({'label': label, 'ok': bool(ok), 'detail': detail})
    if not ok:
        raise AssertionError((label, detail))


def main():
    p = argparse.ArgumentParser()
    for field in ['repo', 'candidate', 'bundle', 'out']:
        p.add_argument('--' + field, type=Path, required=True)
    p.add_argument('--manifest-sha', required=True)
    p.add_argument('--front-sha', required=True)
    args = p.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    snapshot = args.out / 'frozen_inputs'

    def git(*a):
        return subprocess.check_output(['git', *a], cwd=args.repo)

    def checked_candidate(path, expected):
        data = (args.candidate / path).read_bytes()
        check(sha(data) == expected, 'handoff digest verified before text decode: ' + path, sha(data))
        dest = snapshot / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        return data

    manifest_raw = checked_candidate('publication_input_hashes.json', args.manifest_sha)
    manifest = json.loads(manifest_raw)
    front_raw = checked_candidate(FRONT, args.front_sha)
    front = front_raw.decode()
    captured = {path: checked_candidate(path, digest) for path, digest in manifest.items()}
    check(set(manifest) == {Q, PLAN, HANDOFF, BINDINGS, PROMOTION_DIFF}, 'publication input manifest has exact expected five entries')

    math_manifest = (args.bundle / 'COMBINED_SHA256SUMS.txt').read_bytes()
    check(sha(math_manifest) == MATH_MANIFEST_SHA, 'combined mathematical evidence manifest remains frozen')
    evidence = {}
    for row in math_manifest.decode().splitlines():
        expected, relative = row.split('  ', 1)
        observed = sha((args.bundle / relative).read_bytes())
        check(expected == observed, 'frozen reviewer artifact unchanged: ' + relative)
        evidence[relative] = observed

    before = git('status', '--porcelain')
    head = git('rev-parse', 'HEAD').decode().strip()
    check(head == BASE, 'publication review uses the assigned original checkout', head)
    bindings = json.loads(captured[BINDINGS])
    check(bindings['fixed_input_commit'] == BASE, 'proof binding names exact base commit')
    check(len(bindings['proofs']) == 5, 'exactly five proof-object bindings')
    regenerated = []
    checked_proofs = []

    def normalized_tables(text):
        tables, current = [], []
        for line in text.splitlines():
            if line.startswith('|'):
                line = line.replace('Author assessment from fixed inputs', 'Established information from fixed inputs')
                line = line.replace('Apparent ', '').replace('apparent ', '')
                current.append(line)
            elif current:
                tables.append(current)
                current = []
        if current:
            tables.append(current)
        return tables

    published_docs = {}
    for entry in bindings['proofs']:
        basename = Path(entry['frozen_path']).name
        check(entry['frozen_sha256'] == AUTHOR_HASHES[basename], 'binding uses independently reviewed original: ' + basename)
        raw = checked_candidate(entry['frozen_path'], entry['frozen_sha256'])
        published = checked_candidate(entry['published_path'], entry['published_sha256'])
        source_original = Path(entry['source']).read_bytes()
        check(source_original == raw, 'archived original equals actual author bytes: ' + basename)
        a, b = raw.decode(), published.decode()
        check(re.findall(r'\$\$[\s\S]*?\$\$', a) == re.findall(r'\$\$[\s\S]*?\$\$', b),
              'all displayed mathematical statements unchanged: ' + basename)
        check(normalized_tables(a) == normalized_tables(b),
              'all theorem/source/move tables unchanged apart from reviewed confidence labels: ' + basename)
        check(re.findall(r'```[\s\S]*?```', a) == re.findall(r'```[\s\S]*?```', b),
              'all fenced mathematical/data blocks unchanged: ' + basename)
        regenerated.extend(difflib.unified_diff(a.splitlines(True), b.splitlines(True),
                           fromfile=entry['frozen_path'], tofile=entry['published_path']))
        published_docs[entry['published_path']] = b
        checked_proofs.append({'frozen_path': entry['frozen_path'], 'frozen_sha256': entry['frozen_sha256'],
                               'published_path': entry['published_path'], 'published_sha256': entry['published_sha256']})
    diff = ''.join(regenerated).encode()
    check(diff == captured[PROMOTION_DIFF], 'independently regenerated complete publication diff is byte-exact', sha(diff))
    (args.out / 'regenerated_proof_status_link_changes.diff').write_bytes(diff)
    d3 = published_docs['research/CRIM4_Q_SIX_LEFT_D3_WITNESS_REDUCTION.md']
    check('fresh Verifier follows the finite orbit' in d3 and 'Reviewer uses an\nequivalent global transition-function identity' in d3,
          'resolved P2: final D3 prose distinguishes the actual independent methods')

    q_old = git('show', BASE + ':' + Q).decode()
    q_new = captured[Q].decode()
    first = '## 1. Single-spike notation and partition form'
    eighteen = '## 18. The complete four-left-one positive-even strip (30 November 2026)'
    check(q_old[q_old.index(first):q_old.index(eighteen)] == q_new[q_new.index(first):q_new.index(eighteen)],
          'existing Q Sections 1-17 unchanged')
    old18 = q_old[q_old.index(eighteen):q_old.index('## 19. Research hygiene')]
    new18 = q_new[q_new.index(eighteen):q_new.index('## 19. The six-left zero-right boundary remains open')]
    status_sentence = '**Completed checkpoint:** this strip remains proved; the selected zero-right-side continuation is recorded in Section 19.\n\n'
    check(new18.replace(status_sentence, '') == old18, 'old u=4 strip unchanged except explicit current-status sentence')
    check(q_old.split('## 19. Research hygiene', 1)[1] == q_new.split('## 20. Research hygiene', 1)[1],
          'research hygiene content unchanged under heading renumbering')

    plan_old = git('show', BASE + ':' + PLAN).decode()
    plan_new = captured[PLAN].decode()
    check(plan_old.split('### Current Q checkpoint:', 1)[0] == plan_new.split('### Current Q checkpoint:', 1)[0],
          'proof-plan content before current checkpoint unchanged')
    check('G(B6)=1\\quad\\Longleftrightarrow\\quad G(V)\\ne1' in q_new,
          'summary preserves the B6 equivalence direction')
    check('Thus this one D3 obligation B6!=1 is equivalent to G(V)=1.' in q_new,
          'summary correctly negates the B6 equivalence for the Y5 condition')
    for fragment in ['D4, D5, D6, D7, M12, M23, M34.',
                     'There is still no\nproved SG-1 child.',
                     'Only the d=1 endpoint is new.',
                     'General even-even\nX5, general Q!=2, exact Q=3 and the staircase conclusion remain open.']:
        check(fragment in q_new, 'Q summary preserves a required scope statement', fragment)
    check('Its value is unknown.' in plan_new and 'other conditions. If V!=1, B6=1 and Y5>=3' in plan_new,
          'proof plan preserves both conditional outcomes and unresolved V')

    template = captured[HANDOFF]
    old_handoff = git('show', BASE + ':HANDOFF.md')
    marker = '## 以下完整保留原有总交接（历史快照）'.encode()
    history = template[template.index(marker):]
    old_history = old_handoff[old_handoff.index(marker):]
    check(history == old_history and len(history) == 17004 and sha(history) == HISTORICAL_SHA,
          'historical HANDOFF suffix remains exactly 17004 bytes and unchanged', sha(history))
    check(template.count(b'__SIX_MATH_SHA__') == 2 and template.count(b'__SIX_MATH_SHORT__') == 1,
          'HANDOFF has exactly two full-SHA placeholders and one short-SHA placeholder')
    placeholders = set(re.findall(rb'__[A-Z0-9_]+__', template))
    check(placeholders == {b'__SIX_MATH_SHA__', b'__SIX_MATH_SHORT__'}, 'no additional HANDOFF substitution marker exists')
    check(b'__SIX_' not in history, 'all permitted commit substitutions are outside historical block')
    handoff_text = template.decode()
    for fragment in ['没有一个在本轮被证明取 1', '本轮不重做这些证明', '一般偶偶 X5、一般 Q 排二、精确 Q=3、阶梯结论均仍开放']:
        check(fragment in handoff_text, 'HANDOFF preserves stated unresolved/reuse scope', fragment)

    check('verifier/INDEPENDENT_VERIFICATION_REPORT.md' in front, 'audit front uses supplied actual fresh-report basename')
    check('reviewer/COMBINED_REVIEW.md' in front and 'reviewer/publication_binding.md' in front,
          'audit front points to agreed reviewer archive destinations')
    check('These external checks belong to the coordinator, not to either independent' in front,
          'external-state statements remain explicitly coordinator-only')
    check('not a formal proof-assistant certificate' in front and 'different-model peer review' in front,
          'audit front retains role-separated-review limits')
    check('do **not** prove an SG-1 child of X5(6,0), nor\nclose any of its seven remaining no-two obligations.' in front,
          'audit front does not overstate completion')
    check('Q whole-file blob changed' in front and 'does not\nclaim that the two complete Q files have the same hash.' in front,
          'audit front accurately retains source-provenance distinction')
    check('V=1 would close only that route\'s B6 condition; V!=1 would instead\nforce B6=1 and Y5>=3' in front,
          'audit front preserves the correct next-breakpoint direction')

    summary_diff = []
    for original, key in [(Q, Q), (PLAN, PLAN), ('HANDOFF.md', HANDOFF)]:
        old = git('show', BASE + ':' + original)
        summary_diff.extend(difflib.unified_diff(old.decode().splitlines(True), captured[key].decode().splitlines(True),
                            fromfile=BASE + ':' + original, tofile=key))
    (args.out / 'reviewed_summary_changes.diff').write_text(''.join(summary_diff))
    check(git('status', '--porcelain') == before, 'no repository change during publication-only check')
    result = {
        'scope': 'publication-only binding; no mathematical checker execution',
        'base_commit': BASE, 'publication_input_manifest_sha256': args.manifest_sha,
        'audit_front_sha256': args.front_sha, 'bound_publication_inputs': manifest,
        'bound_proofs': checked_proofs, 'regenerated_diff_sha256': sha(diff),
        'historical_handoff': {'bytes': len(history), 'sha256': sha(history)},
        'handoff_allowed_substitutions': {'__SIX_MATH_SHA__': 2, '__SIX_MATH_SHORT__': 1},
        'filled_handoff_checked': False,
        'P2_resolved': {'issue': 'D3 promotion attributed an EE-orbit implementation to both independent roles',
                        'resolution': 'final text distinguishes fresh Verifier orbit from Reviewer global function identity',
                        'initial_manifest_sha256': 'a31a5807a866dedfee81347875603b57d1447ea00596ab332b3a20d14a570bc0',
                        'initial_diff_sha256': 'ca9c269142f6dba7bbdc24f7f0930ce91f758029f83fade9274800739c3e9ea7'},
        'mathematical_bundle_manifest_sha256': MATH_MANIFEST_SHA,
        'unchanged_math_artifacts': evidence,
        'sibling_verifier_content_read': False, 'external_services_queried': False,
        'checks': CHECKS, 'result': 'final publication candidate bound; mathematical scope and raw proofs preserved',
    }
    (args.out / 'observations.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: result[key] for key in ['result', 'publication_input_manifest_sha256', 'audit_front_sha256',
                                                 'regenerated_diff_sha256', 'historical_handoff', 'handoff_allowed_substitutions',
                                                 'filled_handoff_checked', 'sibling_verifier_content_read']}, indent=2))
    print(f'{len(CHECKS)} publication/provenance assertions passed; zero mathematical checker reruns.')


if __name__ == '__main__':
    main()
