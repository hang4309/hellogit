"""Reproduction of the author's already executed static DFA/conjugation call.

Only literal transition data are read from the fixed accepted commit.
No repository script is imported or executed; no SG calculation is present.
This author material is not an independent review or a proof checker.
"""
import ast
import subprocess

REPO = '/workspace/scratch/261f044369bd/open-math-research'
REV = 'afe4b9966ab4cc5b2ae1cc478ef231bd405a7205'
source = subprocess.check_output(
    ['git', 'show', REV + ':research/crim4_family_automaton_check.py'],
    cwd=REPO, text=True,
)
TRANSITIONS = next(
    ast.literal_eval(node.value)
    for node in ast.parse(source).body
    if isinstance(node, ast.Assign)
    and any(isinstance(t, ast.Name) and t.id == 'TRANSITIONS' for t in node.targets)
)


def run(state, word):
    for letter in word:
        state = TRANSITIONS[state][letter == 'N']
    return state


def word(increments):
    return ''.join('E' * x + 'N' for x in increments)


rows = [
    ('Z D2', (1, 0, 1, 1, 1), 3, 'NN'),
    ('Z D4', (1, 1, 1, 0, 1), 3, 'NN'),
    ('Z M12', (2, 1, 1, 1), 3, 'NN'),
    ('Z M34', (1, 1, 2, 1), 3, 'NN'),
    ('Z M56', (1, 1, 1, 1), 4, 'NN'),
    ('Z M67=drop', (1, 1, 1, 1, 1), 3, 'N'),
    ('Ustar D1', (1, 1, 1, 0), 3, 'NN'),
]
for label, prefix, base, tail in rows:
    before = run(0, word(prefix))
    after = run(before, 'E' * base)
    further = run(after, 'EE')
    final = run(after, tail)
    assert after == further
    print(label, {
        'prefix': before,
        'after_Eb': after,
        'after_EE': further,
        'tail': tail,
        'final': final,
    })

base_word = word((1, 1, 1, 1, 1, 1, 0))
conjugate = base_word[::-1].translate(str.maketrans('EN', 'NE'))
target_word = word((2, 1, 1, 1, 1, 1))
assert conjugate == target_word
print('exact Z1/K conjugation', base_word, conjugate)
