#!/usr/bin/env python3
"""Bounded mechanical bundle verification; never writes into the repository.

The actual public diagnostic rerun is separately retained in reproduce.*.
This program checks byte bindings, locator-only rewriting, navigation, and
local change scope. It neither re-proves mathematics nor recompiles Lean.
"""
from contextlib import redirect_stdout
from pathlib import Path
from urllib.parse import unquote, urlsplit
import ast
import datetime
import difflib
import hashlib
import io
import json
import re
import subprocess

REPO = Path('/workspace/scratch/3db789d8a59e/open-math-research')
OUT = Path('/workspace/scratch/3db789d8a59e/round2_verify_bundle')
BASE = '62f27e2956b7d030751cbc0ae9c78a2b880706aa'
MAIN = 'f82d7321cad795548e12c22adcfe503092250e91'
MANIFEST = 'audit/narayanan01/round2/VERIFY_INPUT_SHA256SUMS.txt'
MANIFEST_SHA = 'dd6544684bf6e367257af016886be067f88fde5aec2936541dfb022dc0de6f94'
LEAN_SHA = '7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9'
HISTORY_SHA = '1791c4e6d0f0ef09ceffb5e297e3a596acf4c97ae1da5e2e76565fcfc43641b4'
ROUND2 = REPO / 'audit/narayanan01/round2'

OUT.mkdir(parents=True, exist_ok=True)
commands = []
results = {'scope': 'mechanical artifact verification only',
           'started_utc': datetime.datetime.now(datetime.timezone.utc).isoformat()}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(argv, expected_exit_codes=(0,)):
    p = subprocess.run(argv, cwd=REPO, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    commands.append({'cwd': str(REPO), 'argv': argv, 'exit_code': p.returncode,
                     'stdout': p.stdout.decode(errors='replace'),
                     'stderr': p.stderr.decode(errors='replace')})
    assert p.returncode in expected_exit_codes, commands[-1]
    return p.stdout


# Freeze gate, before reading any document content in this verification.
actual_manifest_sha = digest((REPO / MANIFEST).read_bytes())
assert actual_manifest_sha == MANIFEST_SHA
manifest_check = run(['sha256sum', '-c', MANIFEST]).decode()
entries = {}
for line in (REPO / MANIFEST).read_text().splitlines():
    expected, relative = line.split(maxsplit=1)
    relative = relative.lstrip('*')
    assert relative not in entries
    assert digest((REPO / relative).read_bytes()) == expected
    entries[relative] = expected
assert len(entries) == 25
assert manifest_check.count(': OK\n') == 25
results['input_manifest'] = {'path': MANIFEST, 'sha256': actual_manifest_sha,
                             'entry_count': len(entries), 'all_ok': True}

# Local scope is established from git without any checkout, commit, or writes.
head = run(['git', 'rev-parse', 'HEAD']).decode().strip()
branch = run(['git', 'branch', '--show-current']).decode().strip()
assert head == BASE
assert branch == 'narayanan-01-20261201'
status = run(['git', 'status', '--porcelain=v1', '-uall']).decode()
changed = run(['git', 'diff', '--name-only', BASE]).decode().splitlines()
assert set(changed) == {'HANDOFF.md', 'research/NARAYANAN_01_STATUS.md'}
run(['git', 'diff', '--check', BASE], expected_exit_codes=(0, 2))
diff_whitespace_result = commands[-1]
results['nonblocking_whitespace_check'] = diff_whitespace_result
untracked = [line[3:] for line in status.splitlines() if line.startswith('?? ')]
allowed_research = {
    'research/NARAYANAN_01_BLOCK_RECOVERY.md',
    'research/NARAYANAN_01_K4_BLOCK_CERTIFICATE.md',
    'research/NARAYANAN_01_LOCAL_SWITCHING_OBSTRUCTIONS.md',
}
assert all(p in allowed_research or p.startswith('audit/narayanan01/round2/')
           for p in untracked)
assert not any(p.endswith('.lean') for p in untracked)
main_ref = run(['git', 'rev-parse', 'refs/heads/main']).decode().strip()
assert main_ref == MAIN
tracked = run(['git', 'ls-files', '-z']).decode().split('\0')
protected = sorted(p for p in tracked if p and
                   (p.endswith('.lean') or p.startswith('.github/workflows/')))
protected_bindings = []
for relative in protected:
    old = run(['git', 'show', BASE + ':' + relative])
    current = (REPO / relative).read_bytes()
    assert old == current, relative
    protected_bindings.append({'path': relative, 'sha256': digest(current),
                               'identical_to_round1_baseline': True})
assert digest((REPO / 'Narayanan01.lean').read_bytes()) == LEAN_SHA
results['local_git_scope'] = {
    'head': head, 'branch': branch, 'main_ref': main_ref,
    'tracked_changed': changed, 'untracked_allowed_paths': untracked,
    'protected_lean_and_workflow_files': protected_bindings,
    'remote_pr_and_remote_heads': 'not inspected by this verifier',
}

# Exact historical handoff preservation, independently extracted from main.
historical = run(['git', 'show', MAIN + ':HANDOFF.md'])
assert len(historical) == 16619
assert digest(historical) == HISTORY_SHA
assert (REPO / 'HANDOFF.md').read_bytes().endswith(historical)
results['historical_handoff'] = {'bytes': len(historical), 'sha256': digest(historical),
                                 'is_exact_suffix_of_current_handoff': True}

# Capture the wrapper's actual transformed strings without executing suites.
# The suites were really executed once in the separately saved reproduce.log.
namespace = {'__file__': str(ROUND2 / 'reproduce.py'),
             '__name__': 'mechanical_capture_only'}
exec(compile((ROUND2 / 'reproduce.py').read_text(),
             str(ROUND2 / 'reproduce.py'), 'exec'), namespace)
captured = {}


def capture_exec(code, suite_namespace):
    captured[suite_namespace['__file__']] = code


namespace['compile'] = lambda code, filename, mode: code
namespace['exec'] = capture_exec
capture_output = io.StringIO()
with redirect_stdout(capture_output):
    for name in namespace['SUITES']:
        namespace['run_suite'](name)

allowed_replacements = {
    'author_block': [],
    'review_block': [
        ('/workspace/scratch/3db789d8a59e/round2_cactus/CACTUS_BLOCK_INJECTION.md',
         str(ROUND2 / 'frozen/block_recovery.author.md')),
    ],
    'review_k4': [
        ('/workspace/scratch/3db789d8a59e', str(REPO)),
        ('round2_encoding/K4_BLOCK_CERTIFICATE.md',
         'audit/narayanan01/round2/frozen/k4_certificate.author.md'),
        ('round2_switching/LOCAL_SWITCHING_REPORT.md',
         'audit/narayanan01/round2/frozen/local_switching.author.md'),
        ('round2_cactus/CACTUS_BLOCK_INJECTION.md',
         'audit/narayanan01/round2/frozen/block_recovery.author.md'),
    ],
}
wrapper_bindings = []
wrapper_diff = []
for name, (relative, expected_sha) in namespace['SUITES'].items():
    script = ROUND2 / relative
    raw = script.read_text()
    assert digest(script.read_bytes()) == expected_sha
    assert expected_sha == entries[str(script.relative_to(REPO))]
    rewritten = captured[str(script)]
    expected = raw
    for old, new in allowed_replacements[name]:
        assert expected.count(repr(old)) == 1, (name, old)
        expected = expected.replace(repr(old), repr(new))
    assert rewritten == expected, name
    reverse_constants = {new: old for old, new in allowed_replacements[name]}

    class NormalizeLocators(ast.NodeTransformer):
        def visit_Constant(self, node):
            if isinstance(node.value, str) and node.value in reverse_constants:
                return ast.copy_location(ast.Constant(reverse_constants[node.value]), node)
            return node

    normalized = NormalizeLocators().visit(ast.parse(rewritten))
    assert ast.dump(normalized, include_attributes=False) == ast.dump(
        ast.parse(raw), include_attributes=False)
    wrapper_diff.extend(difflib.unified_diff(raw.splitlines(keepends=True),
                                           rewritten.splitlines(keepends=True),
                                           fromfile=relative + ' (raw)',
                                           tofile=relative + ' (in-memory)'))
    wrapper_bindings.append({'suite': name, 'source_sha256': expected_sha,
                             'only_allowed_locator_string_changes': True,
                             'normalized_ast_identical': True,
                             'changed_string_literals': len(allowed_replacements[name])})
(OUT / 'wrapper_binding.diff').write_text(''.join(wrapper_diff))
(OUT / 'wrapper_capture.log').write_text(
    'Capture only: the suite bodies were not executed during this check.\n'
    'Actual execution is recorded separately in reproduce.log.\n\n'
    + capture_output.getvalue())
results['wrapper_rebinding'] = wrapper_bindings

# Validate publication-navigation links. Historical main content is byte-bound
# above, while HANDOFF navigation is checked only in the new first six sections.
documents = [REPO / 'HANDOFF.md', REPO / 'research/NARAYANAN_01_STATUS.md']
documents += sorted(REPO / relative for relative in allowed_research)
documents += sorted(ROUND2.rglob('*.md'))
deferred_paths = {
    str(ROUND2 / 'BUNDLE_VERIFICATION.md'),
    str(ROUND2 / 'PUBLICATION_SHA256SUMS.txt'),
}
links = []
external_count = 0
for document in documents:
    content = document.read_text()
    if document == REPO / 'HANDOFF.md':
        content = content.split('## 以下逐字节保留 main 基线的历史总交接', 1)[0]
    for match in re.finditer(r'\[[^\]\n]*\]\(([^)\n]+)\)', content):
        locator = match.group(1)
        parsed = urlsplit(locator)
        if parsed.scheme or locator.startswith('//'):
            external_count += 1
            continue
        target = (document.parent / unquote(parsed.path)).resolve()
        exists = target.exists()
        deferred = str(target) in deferred_paths
        assert exists or deferred, (document, locator)
        assert not parsed.fragment, ('unexpected local anchor requiring separate check', locator)
        links.append({'from': str(document.relative_to(REPO)),
                      'line': content[:match.start()].count('\n') + 1,
                      'locator': locator, 'resolved': str(target.relative_to(REPO)),
                      'exists': exists, 'explicitly_deferred': deferred})
assert (ROUND2 / 'README.md').is_file()
for relative in allowed_research:
    assert any(link['from'] == relative
               and link['resolved'] == 'audit/narayanan01/round2/README.md'
               and link['exists'] for link in links)
(OUT / 'relative_links.json').write_text(json.dumps(links, indent=2, ensure_ascii=False) + '\n')
results['relative_links'] = {
    'documents_scanned': [str(p.relative_to(REPO)) for p in documents],
    'relative_link_count': len(links),
    'existing_count': sum(link['exists'] for link in links),
    'explicitly_deferred_count': sum(not link['exists'] and link['explicitly_deferred'] for link in links),
    'external_links_not_checked': external_count,
    'round2_readme_present': True,
    'all_three_publication_audit_links_resolve': True,
}

# All full SHA-256 strings claimed in the publication binding materials must
# match actual frozen/published files from this verified input manifest.
binding_documents = [ROUND2 / 'README.md',
                     ROUND2 / 'review_block/publication_addendum.md',
                     ROUND2 / 'review_k4/publication_addendum.md']
known_hashes = set(entries.values())
hash_references = []
for document in binding_documents:
    referenced = re.findall(r'(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])', document.read_text())
    assert all(value in known_hashes for value in referenced), document
    hash_references.append({'document': str(document.relative_to(REPO)),
                            'sha256_references': len(referenced),
                            'all_match_verified_input_files': True})
results['publication_hash_references'] = hash_references

# Ending gate detects changes after diagnostics/capture/link checks.
assert digest((REPO / MANIFEST).read_bytes()) == MANIFEST_SHA
run(['sha256sum', '-c', MANIFEST])
results['frozen_inputs_unchanged_after_checks'] = True
results['finished_utc'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
results['result'] = 'all bounded mechanical assertions completed'
(OUT / 'verification_results.json').write_text(json.dumps(results, indent=2, ensure_ascii=False) + '\n')
(OUT / 'verification_commands.json').write_text(json.dumps(commands, indent=2, ensure_ascii=False) + '\n')
log = []
for command in commands:
    # Omit source blobs from the readable command log; full outputs remain in JSON.
    stdout = command['stdout']
    if command['argv'][:2] == ['git', 'show']:
        stdout = '[read-only byte comparison; output retained in verification_commands.json]\n'
    log.append('$ ' + ' '.join(command['argv']) + '\nexit_code=' + str(command['exit_code'])
               + '\nstdout:\n' + stdout + 'stderr:\n' + command['stderr'] + '\n')
(OUT / 'verification.log').write_text('\n'.join(log))
print(json.dumps(results, indent=2, ensure_ascii=False))
