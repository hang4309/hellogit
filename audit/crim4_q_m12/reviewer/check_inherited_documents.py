"""New read-only review of the fixed e3bf7bd document/identity boundary.

No mathematical program, old checker, SG evaluator, or CI is run.
"""
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
HEAD = 'e3bf7bd655826ed87601ad3cf81e2b456bc33f2b'
observations = []

def git_bytes(path):
    return subprocess.check_output(['git', 'show', f'{HEAD}:{path}'], cwd=ROOT)

def observe(label, **facts):
    observations.append({'label': label, **facts})
    print(json.dumps(observations[-1], ensure_ascii=False), flush=True)

def sha(data):
    return hashlib.sha256(data).hexdigest()

assert subprocess.check_output(['git', 'rev-parse', HEAD], cwd=ROOT, text=True).strip() == HEAD
bindings = json.loads(git_bytes('audit/crim4_q_five_left_even/proof_bindings.json'))
for proof in bindings['proofs']:
    for kind in ['frozen', 'published']:
        data = git_bytes(proof[f'{kind}_path'])
        actual = sha(data)
        expected = proof[f'{kind}_sha256']
        observe('inherited-proof-byte-binding', proof=proof['label'], kind=kind,
                path=proof[f'{kind}_path'], actual_sha256=actual,
                claimed_sha256=expected, matches=actual == expected)
        assert actual == expected

for path in [
    'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md',
    'research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md',
    'research/CRIM4_ONE_DOMINO_OPTIONS.md',
]:
    text = git_bytes(path).decode()
    # Mask displayed formula blocks across lines before the prose scan. Some
    # complete valid display blocks close after text, not at start of a line.
    # Preserve newlines so reported source line numbers remain original.
    text = re.sub(r'\$\$[\s\S]*?\$\$', lambda m: '\n' * m.group().count('\n'), text)
    code_fence = False
    defects = []
    for line_no, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if stripped.startswith('```'):
            code_fence = not code_fence
            continue
        if code_fence:
            continue
        prose = re.sub(r'`[^`]*`|\$[^$]*\$', '', line)
        if re.search(r'\\[A-Za-z]+|\(\(|\(\{', prose):
            defects.append({'line': line_no, 'text': line})
    observe('issue-9-q-formatting', path=path, defects=defects)
    # A document defect is an observation, not a reason to suppress later checks.

plan = git_bytes('research/CRIM4_STAIRCASE_SG_PROOF_PLAN.md').decode()
section8 = plan.split('## 8. ', 1)[1].split('## 9.', 1)[0]
observe('issue-12-scope',
        all_v_text='balanced for every `v>=0`' in section8,
        arbitrary_v_text='`u,w` are both even and `v>=0` is arbitrary' in section8,
        odd_condition_text='the additional restriction is `v<v+1`' in section8,
        old_even_only_text='balanced for even' in section8)
assert 'balanced for every `v>=0`' in section8
assert '`u,w` are both even and `v>=0` is arbitrary' in section8
assert 'the additional restriction is `v<v+1`' in section8
assert 'balanced for even' not in section8

handoff = git_bytes('HANDOFF.md')
template = git_bytes('audit/crim4_q_five_left_even/HANDOFF.template.md')
boundary = '## 以下完整保留原有总交接（历史快照）'.encode()
for label, data in [('root', handoff), ('template', template)]:
    fence = False
    odds = []
    total = 0
    for line_no, line in enumerate(data.decode().splitlines(), 1):
        if line.lstrip().startswith('```'):
            fence = not fence
            continue
        if fence:
            continue
        ticks = line.count('`')
        total += ticks
        if ticks % 2:
            odds.append(line_no)
    tail = boundary + data.split(boundary, 1)[1]
    observe('issue-15-and-history', object=label, odd_inline_tick_lines=odds,
            total_ticks=total, tail_bytes=len(tail), tail_sha256=sha(tail))
    assert not odds and total % 2 == 0

root_prefix = handoff.split(boundary, 1)[0].decode()
template_prefix = template.split(boundary, 1)[0].decode()
observe('actual-root-handoff-staleness',
        root_says_ten_open='十项仍开放' in root_prefix,
        root_continues_old_candidate='I_d=(1^5,d,1)=1 是上述两条路线的一个充分候选' in root_prefix,
        reviewed_template_says_nine_open='九项待证' in template_prefix,
        reviewed_template_refutes_candidate='I_d=(1^5,d,1)=1 已被否定' in template_prefix,
        root_sha256=sha(handoff), template_sha256=sha(template))

print(json.dumps({'fixed_head': HEAD, 'observations': observations}, ensure_ascii=False, indent=2))
