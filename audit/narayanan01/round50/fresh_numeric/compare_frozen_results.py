#!/usr/bin/env python3
"""Compare already-frozen independent results; never imports either verifier."""
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parent
WITNESS=HERE.parent/'witness'
EVIDENCE=WITNESS/'control_N52'
independent=json.loads((HERE/'independent_columns.json').read_text())
own_summary=json.loads((HERE/'independent_summary.json').read_text())
own_rows=json.loads((HERE/'independent_rows.json').read_text())
supplied=json.loads((EVIDENCE/'columns.json').read_text())
summary=json.loads((EVIDENCE/'summary.json').read_text())
receipt=json.loads((EVIDENCE/'receipt.json').read_text())
checks=[]
discrepancies=[]

def check(label,actual,expected):
    ok=actual==expected
    row={'check':label,'pass':ok}
    checks.append(row)
    if not ok:
        discrepancies.append({'check':label,'independent_or_actual':str(actual),'supplied_or_expected':str(expected)})

def cycle(x):
    x=tuple(x)
    i=x.index(min(x))
    return x[i:]+x[:i]

def target(root,odds,evens,matching):
    return (root,tuple(sorted(cycle(x) for x in odds)),tuple(sorted(cycle(x) for x in evens)),tuple(sorted(tuple(sorted(x)) for x in matching)))

own_by_target={target(c['target']['root'],c['target']['odd_cycles'],c['target']['even_cycles'],c['target']['matching']):c for c in independent}
supplied_by_target={target(c['target'][0],c['target'][3],c['target'][1],c['target'][2]):c for c in supplied}
check('12 distinct independently constructed actual columns',len(own_by_target),12)
check('12 distinct supplied actual columns',len(supplied_by_target),12)
check('complete actual directed target identity sets',set(own_by_target),set(supplied_by_target))
mapping=[]
for t,c in sorted(own_by_target.items()):
    if t not in supplied_by_target:
        continue
    w=supplied_by_target[t]
    label=w['id']
    mapping.append({'supplied_label':label,'independent_id':c['id'],'independent_kind':c['kind'],'independent_index':c['index']})
    for name in ('H','S0','SK','SW','h'):
        check(f'{label} exact {name}',F(c[name]),F(w[name]))
    check(f'{label} exact rho/lambda',F(c['rho']),F(w['lambda']))
    check(f'{label} full ledger sums to one',sum(F(c[k]) for k in ('H','S0','SK','SW')),F(1))
    own_cycles={cycle(x['cycle']):x for x in c['even_cycle_ledgers']}
    their_cycles={cycle(x['circle']):x for x in w['circles']}
    check(f'{label} actual even-circle identity sets',set(own_cycles),set(their_cycles))
    for R,own in own_cycles.items():
        if R not in their_cycles:
            continue
        other=their_cycles[R]
        for field in ('H','S0','SK','SW'):
            check(f'{label} circle starting {R[0]} exact {field}',F(own[field]),F(other[field]))
        check(f'{label} circle starting {R[0]} raw edge weight',F(1,520),F(other['raw_weight']))
    if 'pure_four_load' in w:
        pure_load=sum((F(x['H']) for x in c['even_cycle_ledgers'] if min(x['cycle'])>=11),F(0))
        check(f'{label} complete four-pure-cycle load',pure_load,F(w['pure_four_load']))
    if c['kind']=='exit':
        check(f'{label} shared increment from both actual old directions',F(c['increment_from_selected_actual_rows']),F(w['increment']))
        check(f'{label} final shared exit load',F(c['final_with_selected_actual_increment']),F(w['final_load']))
        check(f'{label} coupled old direction count',w['coupled_direction_count'],2)
        check(f'{label} final load fits capacity',F(w['final_load'])<=1,True)
    else:
        check(f'{label} post-withdrawal pool load',F(c['pool_after_proportional_withdrawal']),F(1))

check('N',own_summary['N'],summary['N'])
check('q',own_summary['q'],summary['q'])
check('vertex count',own_summary['vertex_count'],summary['n'])
check('column count',own_summary['column_count'],summary['columns'])
check('complete formal inverse slot count',own_summary['formal_inverse_slot_count'],summary['inverse_slots'])
check('distinct reconstructed actual source count',own_summary['distinct_legal_actual_rows'],summary['distinct_reconstructed_sources'])
own_source=own_summary['selected_original_rows'][0]
row_data=next(r for r in own_rows if r['id']==own_source['id'])
main_channel=next(ch for ch in row_data['channels'] if ch['length']==51)
for a,b in [('K','old_K'),('W','old_W')]:
    check(f'original selected row {a}',F(own_source[a]),F(summary[b]))
check('original selected row full actual degree',own_source['degree'],summary['main_D'])
check('original selected row G cross-edge count',main_channel['r_G'],summary['main_r'])
check('original selected row edge beta',F(1,520),F(summary['beta']))
check('original selected row normalized edge f',F(1,520),F(summary['f']))
for typ in ('T','V'):
    check(f'one old row combined {typ} pool loss',F(own_source['actual_loss_by_type'][typ]),F(summary[typ+'_loss']))
check('T and V combined once per actual old row',F(own_source['actual_combined_loss']),F(summary['total_loss_once']))
check('per-exit increment from one actual old row',F(own_source['actual_combined_loss'])/4,F(summary['per_exit_increment']))
check('both actual old row losses coincide',own_summary['selected_original_rows'][0]['actual_combined_loss'],own_summary['selected_original_rows'][1]['actual_combined_loss'])
summary_ledger={x['id']:x for x in summary['column_ledger']}
check('summary and column-file labels',set(summary_ledger),set(x['id'] for x in supplied))
for c in supplied:
    z=summary_ledger[c['id']]
    for name in ('H','S0','SK','SW','h','lambda'):
        check(f"summary {c['id']} {name}",F(c[name]),F(z[name]))
    if 'increment' in c:
        for name in ('increment','final_load'):
            check(f"summary {c['id']} {name}",F(c[name]),F(z[name]))

actual_source_hash=hashlib.sha256((WITNESS/'control.py').read_bytes()).hexdigest()
check('receipt source SHA256 matches actual witness/control.py',actual_source_hash,receipt['source_sha256'])
check('receipt is only N52',receipt['single_input_N'],52)
check('receipt exit status',receipt['exit_status'],0)
artifact_hashes={}
for file in receipt['files']:
    path=EVIDENCE/file['path']
    payload=path.read_bytes()
    digest=hashlib.sha256(payload).hexdigest()
    artifact_hashes[file['path']]=digest
    check(f"receipt hash {file['path']}",digest,file['sha256'])
    check(f"receipt size {file['path']}",len(payload),file['bytes'])

freeze=json.loads((HERE/'freeze_before_comparison.json').read_text())
for name,digest in freeze['hashes'].items():
    check(f'independent precomparison freeze still holds: {name}',hashlib.sha256((HERE/name).read_bytes()).hexdigest(),digest)

result={'verdict':'EXACT MATCH' if not discrepancies else 'DISCREPANCIES',
        'scope':'Finite corroboration of the one specified N52 control, not a graph-family proof or a max-flow computation',
        'checked_actual_columns':len(mapping),'checks_run':len(checks),
        'failed_checks':len(discrepancies),'discrepancies':discrepancies,
        'physical_column_mapping':sorted(mapping,key=lambda x:x['supplied_label']),
        'source_sha256_actual':actual_source_hash,'source_sha256_receipt':receipt['source_sha256'],
        'supplied_artifact_hashes':artifact_hashes,'checks':checks}
(HERE/'comparison.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ('checks','supplied_artifact_hashes')},indent=2))
raise SystemExit(bool(discrepancies))
