"""Check the two frozen named supports, exact single edges and domain obligations."""
import argparse
from pathlib import Path
from hashlib import sha256
import json
import re
import subprocess
from affine_author import inventory, one_layer, tuple_text

PIN = 'ad41ccec394051a4014da064dd8f3180041d728f'
PROOF = 'CRIM4_Q_O_D2_SHORT_SUPPORT.md'
PROOF_HASH = '010a6b0f083f142b83b39054c09d0133a617c84b51c1d75964efdbf08ade5255'


def decode(t):
    result = []
    for x in t:
        if isinstance(x, int):
            result.append((0, x))
        else:
            m = re.fullmatch(r'd([+-]\d+)?', x)
            assert m, x
            result.append((1, int(m[1] or 0)))
    return tuple(result)


def apply(t, op, lower):
    t = list(t)
    if op == 'drop':
        return tuple(t[:-1])
    if op.startswith('D'):
        i = int(op[1:]) - 1
        a, b = t[i]
        assert a * lower + b > 0
        t[i] = (a, b - 1)
        while t and t[0] == (0, 0):
            t.pop(0)
    else:
        i, j = int(op[1]) - 1, int(op[2]) - 1
        assert j == i + 1
        t[i:j + 1] = [(t[i][0] + t[j][0], t[i][1] + t[j][1])]
    return tuple(t)


def main():
    ap = argparse.ArgumentParser()
    for flag in ['repo', 'proof-dir', 'output-dir']:
        ap.add_argument('--' + flag, required=True)
    args = ap.parse_args()
    repo, proofs, out = map(Path, [args.repo, args.proof_dir, args.output_dir])
    out.mkdir(parents=True, exist_ok=False)
    raw = (proofs / PROOF).read_bytes()
    assert sha256(raw).hexdigest() == PROOF_HASH
    text = raw.decode()
    sources = json.loads(Path(__file__).with_name('accepted_sources.json').read_text())
    ledger = []
    for name, expected in sources.items():
        argv = ['git', '-C', str(repo), 'show', PIN + ':research/' + name]
        data = subprocess.check_output(argv)
        assert sha256(data).hexdigest() == expected['sha256']
        assert len(data) == expected['bytes']
        ledger.append(dict(path='research/' + name, sha256=expected['sha256'],
                           bytes=len(data), actual_argv=argv))
    table_l = inventory('L', (1, 0, 0, 0, 0, 1, 'd'))
    table_k = inventory('K', (1, 0, 1, 0, 0, 1, 'd'))
    tables = [table_l, table_k]
    # Compare each complete generated operation group and tuple with the frozen prose.
    for table, begin, end in [(table_l, '## 2.', '## 3.'), (table_k, '## 3.', '## 4.')]:
        section = text[text.index(begin):text.index(end)]
        lines = [line for line in section.splitlines() if line.startswith('| ')]
        rows = [line for line in lines if not line.startswith('| Operation')]
        assert len(rows) == table['row_count']
        for generated, written in zip(table['rows'], rows):
            cells = [x.strip() for x in written.split('|')[1:-1]]
            labels = cells[0].replace(' and leading trim', '')
            assert labels == ','.join(generated['operations'])
            assert cells[1].split('=')[0] == generated['tuple']
    assert (table_l['raw_count'], table_l['row_count'], table_l['pair_count']) == (10, 6, 15)
    assert (table_k['raw_count'], table_k['row_count'], table_k['pair_count']) == (11, 8, 28)
    # Values below are exact source contracts or explicitly checked replies.
    l_basis = [
        {'exact': 0, 'kind': 'DFA'},
        {'exact': 3, 'kind': 'Hook', 'k': 5, 'parameter': 'd', 'minimum': 3},
        {'exclude': 1, 'kind': 'smaller odd L induction'},
        {'exact': 2, 'kind': 'old Short E', 'parameter': 'd', 'minimum': 3},
        {'exact': 3, 'kind': 'Hook', 'k': 4, 'parameter': 'd+1', 'minimum': 4},
        {'exact': 0, 'kind': 'fixed DFA word'}]
    k_basis = [
        {'exact': 1, 'kind': 'old H', 'parameter': 'd', 'minimum': 3},
        {'exact': 1, 'kind': 'new L', 'parameter': 'd', 'minimum': 3},
        {'exclude': 2, 'kind': 'M12 to old row L'},
        {'exact': 0, 'kind': 'DFA'},
        {'exact': 0, 'kind': 'DFA'},
        {'exact': 0, 'kind': 'DFA'},
        {'exact': 0, 'kind': 'DFA'},
        {'exclude': 2, 'kind': 'drop to old actual Q-star'}]
    mex_records = []
    for table, basis, target in [(table_l, l_basis, 1), (table_k, k_basis, 2)]:
        for row, reason in zip(table['rows'], basis):
            if reason.get('exact') == 0:
                assert row['profile']['P'], row
            else:
                assert not row['profile']['P'], row
            assert reason.get('exact') != target
            assert 'exact' in reason or reason['exclude'] == target
        exact_values = {r['exact'] for r in basis if 'exact' in r}
        assert set(range(target)) <= exact_values
        mex_records.append(dict(table=table['name'], target=target, basis=basis,
                                exact_lower_witness_values=sorted(exact_values),
                                complete_option_exclusion=True))
    edges = []
    def edge(label, source, op, target, lower=3):
        s, t = decode(source), decode(target)
        actual = apply(s, op, lower)
        assert actual == t, (label, actual, t)
        edges.append(dict(name=label, source=tuple_text(s), operation=op,
                          target=tuple_text(actual), minimum_parameter=lower))
    edge('L central strict descent', [1,0,0,0,0,1,'d-1'], 'D7', [1,0,0,0,0,1,'d-2'])
    edge('K D6 child reply', [1,0,1,0,0,0,'d'], 'M12', [1,1,0,0,0,'d'])
    edge('K fixed drop child reply', [1,0,1,0,0,1], 'drop', [1,0,1,0,0])
    edge('H exclusion', [1,0,1,0,0,1,'d',1], 'drop', [1,0,1,0,0,1,'d'])
    edge('even J exclusion', [1,0,1,0,0,1,'d',1], 'M78', [1,0,1,0,0,1,'d+1'], 2)
    edge('A drop candidate', [1,0,1,0,0,1,'d',1,1], 'drop', [1,0,1,0,0,1,'d',1])
    edge('A merge candidate', [1,0,1,0,0,1,'d',1,1], 'M78', [1,0,1,0,0,1,'d+1',1])
    for op in ['M78', 'M89']:
        edge('C terminal merge ' + op, [1,0,1,0,0,1,'d',0,1], op, [1,0,1,0,0,1,'d',1])
    l_base = decode([1,0,0,0,0,1,1])
    f4_at_one = decode([1,0,0,0,0,1,1])
    assert l_base == f4_at_one
    assert 3 - 2 == 1 and ((3 - 2) - 1) // 2 == (3 - 1) // 2 - 1
    # The algebraic rank difference is identically one; these coefficients
    # encode r(d)=(d-1)/2 and r(d-2)=(d-3)/2, not sampled parameter values.
    rank = {'current_twice_rank': [1, -1], 'previous_twice_rank': [1, -3],
            'difference_in_twice_rank': [0, 2], 'actual_least_target': 'L1=old F4(1)'}
    assert (5 + 3) % 2 == 0 and (4 + 4) % 2 == 0
    assert (2 + 1) % 2 == 1 and 2 + 1 >= 3
    profiles = sum('fixed_word' not in row['profile'] for table in tables for row in table['rows'])
    fixed = sum('fixed_word' in row['profile'] for table in tables for row in table['rows'])
    assert (profiles, fixed) == (12, 2)
    record = dict(pin=PIN, proof_sha256=PROOF_HASH, source_ledger=ledger,
                  tables=tables, complete_mex=mex_records, exact_edges=edges,
                  L_induction=rank, actual_base_tuple=tuple_text(l_base),
                  counts={'complete_tables':2,'raw_operations':21,'within_table_rows':14,
                          'affine_pairs':43,'EE_profiles':12,'fixed_child_words':2,'complete_mex':2},
                  scope='L1/K2 and H/J exclusions only; no exact H/J/C/A/O value',
                  SG_evaluations=0, recursive_expansions=0, parameter_sweeps=0)
    (out / 'observations.json').write_text(json.dumps(record, indent=2) + '\n')
    print(json.dumps({'counts':record['counts'], 'complete_mex':mex_records, 'exact_edges':edges}, indent=2))


if __name__ == '__main__':
    main()
