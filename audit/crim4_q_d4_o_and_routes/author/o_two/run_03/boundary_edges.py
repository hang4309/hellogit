#!/usr/bin/env python3
"""Only three specified edges and one fixed conjugation; no game expansion."""
import hashlib
import json
from pathlib import Path

root = Path.cwd()
source = root / 'accepted' / 'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md'
source_hash = hashlib.sha256(source.read_bytes()).hexdigest()
assert source_hash == '8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1'

def word(position):
    return ''.join('E' * x + 'N' for x in position)

def decode(text):
    assert text.endswith('N')
    return tuple(len(run) for run in text[:-1].split('N'))

k1 = (1, 1, 1, 0, 0, 1, 1)
k1_word = word(k1)
assert k1_word == 'ENENENNNENEN'
conjugate_word = k1_word[::-1].translate(str.maketrans('EN', 'NE'))
assert conjugate_word == 'ENENEEENENEN'
conjugate = decode(conjugate_word)
assert conjugate == (1, 1, 3, 1, 1)
terminal_merge = conjugate[:3] + (conjugate[3] + conjugate[4],)
assert terminal_merge == (1, 1, 3, 2)

# Every affine entry is (coefficient of d, constant).
one, zero, d = (0, 1), (0, 0), (1, 0)
prefix = (one, one, one, zero, zero, one)
v78 = prefix + ((1, 1), one)
v78_last_merge = v78[:-2] + ((v78[-2][0] + v78[-1][0],
                              v78[-2][1] + v78[-1][1]),)
assert v78_last_merge == prefix + ((1, 2),)
v89 = prefix + (d, (0, 2))
assert v89[:-1] == prefix + (d,)

print(json.dumps({
    'scope': 'one fixed conjugation; three specified legal edges only',
    'source_contract': {'file': source.name, 'sha256': source_hash,
        'section': '2.4', 'domain_used': 'odd c=3 lies in odd c>=3'},
    'K1': k1, 'word': k1_word, 'conjugate_word': conjugate_word,
    'conjugate': conjugate, 'conjugate_M45_target': terminal_merge,
    'V78_M78_affine_target': v78_last_merge,
    'V89_drop_affine_target': v89[:-1],
    'positive_values_computed': False,
    'new_family_inventories': 0
}, indent=2))
