#!/usr/bin/env python3
"""Instrument the sealed R53 drafter control without writing its outputs.

This tests which allocation branches were executed. It is not a replacement
independent proof of the R53 graph theorem or of its numeric ledgers.
"""
from collections import Counter
from fractions import Fraction
import hashlib
import json
from pathlib import Path

ROOT = Path.cwd()
script = ROOT/'audit/narayanan01/round53/core_geometry/check_named_e28.py'
claimed = '8aed923985ed5ceaac05ddd50cfc70e53c69fee0b2adc425bf814d1686e216cf'
actual = hashlib.sha256(script.read_bytes()).hexdigest()
assert actual == claimed
text = script.read_text()
definitions, run = text.split('R4 = cycle((11, O[0], O[1], O[2]))', 1)
run = 'R4 = cycle((11, O[0], O[1], O[2]))' + run.split('ledgers = dict(', 1)[0]
env = {'__file__':str(script),'__name__':'r54_scope_instrumentation'}
exec(compile(definitions,str(script),'exec'), env)
original_h = env['pool_h']
counts = Counter()
supports = Counter()
special = {
    (0,7,8,9,10): {9:Fraction(1),10:Fraction(1)},
    (4,5,6,9,10): {9:Fraction(1),10:Fraction(1)},
    (6,7,8,9,10): {6:Fraction(1),8:Fraction(1)},
    (5,6,7,9,10): {7:Fraction(3,4),9:Fraction(3,4),10:Fraction(1,2)},
}


def reference_h(t):
    counts['all_calls'] += 1
    root,odd,E,M=t
    if sorted(map(len,E)) != [4,28]:
        counts['profile_rejected'] += 1
        h = Fraction(0)
    else:
        U = env['r25_support'](t)
        if U is not None:
            counts['pool_reconstruction_calls'] += 1
            supports[U] += 1
            # Full-cover arithmetic alone excludes C7 in this graph.
            assert len(U) == 57-20-4-28 == 5
            assert len(M)==2
        c4=next(c for c in E if len(c)==4)
        if sum(x in range(12) for x in c4)!=1 or U is None:
            h=Fraction(0)
        else:
            counts['admitted_pool_calls'] += 1
            h = special[U].get(root,Fraction(0)) if U in special else Fraction(2,len(U))
    assert original_h(t) == h
    return h


env['pool_h'] = reference_h
exec(compile(run,str(script),'exec'),env)
observed = {name:env[key] for name,key in [('A_short_receiver','ledgerA'),('B_short_receiver','ledgerB'),('long_receiver','ledgerL')]}
observed = json.loads(json.dumps(observed))
saved_path = ROOT/'audit/narayanan01/round53/core_geometry/named_e28_full_ledgers.json'
saved_hash = hashlib.sha256(saved_path.read_bytes()).hexdigest()
saved = json.loads(saved_path.read_text())
assert observed == saved
# The new induced C7 using x is a real core support, but does not fit the
# named graph's C4+C28 full-cover profile.  Its specified allocation would
# be uniform 2/7, whereas the literal broader helper branch says 2/3.
new_support=(0,1,2,3,4,5,11)
assert all(sum(env['adj'](u,v) for v in new_support if u!=v)==2 for u in new_support)
result={
    'input_hash_before_execution':actual,
    'saved_full_ledgers_sha256_before_comparison':saved_hash,
    'named_graph_order':57,'odd_satellite_vertices':20,'even_profile':[4,28],
    'forced_pool_support_size':5,
    'instrumentation_counts':dict(counts),
    'all_reconstructed_supports':[{'support':u,'count':c} for u,c in sorted(supports.items())],
    'all_three_complete_saved_ledgers_identical':True,
    'c7_branch_executions':0,
    'real_new_core_C7':new_support,
    'hypothetical_helper_h_at_root_1':'2/3',
    'R51_specified_new_support_h_at_root_1':'2/7',
    'disposition':'P2 latent reuse/scope discrepancy; no reported R53 named number affected; no theorem defect established',
}
print(json.dumps(result,indent=2))
