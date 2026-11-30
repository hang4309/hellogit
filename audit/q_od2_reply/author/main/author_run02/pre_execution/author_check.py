"""Author bookkeeping for the single complete C table; no SG evaluation."""
import argparse
from pathlib import Path
from hashlib import sha256
import json
import re
import subprocess
from affine_author import inventory, tuple_text

PIN = 'ad41ccec394051a4014da064dd8f3180041d728f'
PROOF = 'CRIM4_Q_O_D2_REPLY_TWO.md'
PROOF_HASH = '1a9a1a23a74ad23bdc236e14f5f195ec6804eb0b337b092e7caa54ddd72d3d16'
DEPENDENCIES = {
    'CRIM4_Q_O_D2_SHORT_SUPPORT.md': '010a6b0f083f142b83b39054c09d0133a617c84b51c1d75964efdbf08ade5255',
    'CRIM4_Q_O_D2_EVEN_CENTRAL_SUPPORT.md': '4524fce4387efacec804437093eaf8b45012af2f8389ed60ebb807b3ed27c9be',
    'CRIM4_Q_O_D2_EVEN_ZERO_REPLY.md': '9372f88dfb1516cec7349852c307e02362d61035a25fa73fbd771ee4819d8622',
    'CRIM4_Q_O_D2_C_TERMINAL_SUPPORTS.md': 'ed8c80556cfb3ccb4a1163ad4457cb6c964fc349ec29ea0469248e17d1b96d15',
}


def decode(seq):
    result = []
    for x in seq:
        if isinstance(x, int):
            result.append((0, x))
        else:
            m = re.fullmatch(r'd([+-]\d+)?', x)
            assert m, x
            result.append((1, int(m[1] or 0)))
    return tuple(result)


def apply(seq, operation):
    x = list(seq)
    if operation == 'drop':
        return tuple(x[:-1])
    if operation.startswith('D'):
        i = int(operation[1:]) - 1
        a, b = x[i]
        assert a >= 0 and a * 3 + b > 0
        x[i] = (a, b - 1)
        while x and x[0] == (0, 0):
            x.pop(0)
    else:
        i, j = int(operation[1]) - 1, int(operation[2]) - 1
        assert j == i + 1
        x[i:j + 1] = [(x[i][0] + x[j][0], x[i][1] + x[j][1])]
    return tuple(x)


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
    deps = []
    for name, expected in DEPENDENCIES.items():
        b = (proofs / name).read_bytes()
        assert sha256(b).hexdigest() == expected
        assert name in text and expected in text
        deps.append({'name': name, 'sha256': expected, 'bytes': len(b)})
    sources = json.loads(Path(__file__).with_name('accepted_sources.json').read_text())
    ledger = []
    old_texts = {}
    for name, expected in sources.items():
        argv = ['git', '-C', str(repo), 'show', PIN + ':research/' + name]
        b = subprocess.check_output(argv)
        assert sha256(b).hexdigest() == expected['sha256'] and len(b) == expected['bytes']
        ledger.append(dict(path='research/' + name, **expected, actual_argv=argv))
        old_texts[name] = b.decode()
    four = old_texts['CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md']
    assert '(c even >=4,k=1)' in four
    assert 'Hence both restricted C-prefix F families are SG 2 for every q>=0.' in four
    old_q = old_texts['CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md']
    assert '### 35.3 Two noncentral residuals' in old_q
    assert '13/18 closed for odd d>=5' in old_q and '12/18' in old_q
    c = inventory('C', (1,0,1,0,0,1,'d',0,1))
    assert (c['raw_count'], c['row_count'], c['pair_count']) == (14,10,45)
    section = text[text.index('## 2.'):text.index('## 3.')]
    written = [x for x in section.splitlines() if x.startswith('| ') and not x.startswith('| C operation')]
    assert len(written) == 10
    for generated, row in zip(c['rows'], written):
        cells = [x.strip() for x in row.split('|')[1:-1]]
        labels = cells[0].replace(' and leading trim','')
        assert labels == ','.join(generated['operations'])
        assert cells[1].split('=')[-1] == generated['tuple']
    section = text[text.index('## 3.'):text.index('## 4.')]
    profiles = [x for x in section.splitlines() if x.startswith('| ') and not x.startswith('| C operation')]
    assert len(profiles) == 10
    for generated, row in zip(c['rows'], profiles):
        p = generated['profile']
        cells = [x.strip() for x in row.split('|')[1:-1]]
        assert cells == [','.join(generated['operations']),p['u'],str(p['q']),
                         str(p['minimum_exponent']),str(p['r']),str(p['EE']),p['v'],str(p['final'])]
    assert [r['profile']['P'] for r in c['rows']] == [False]*9+[True]
    edges = []
    def edge(name, source, operation, target, kind, contract):
        s,t = decode(source),decode(target)
        actual = apply(s,operation)
        assert actual == t, (name,actual,t)
        edges.append(dict(name=name,source=tuple_text(s),operation=operation,
                          target=tuple_text(t),kind=kind,contract=contract))
    edge('C D1 reply',[1,0,0,1,'d',0,1],'drop',[1,0,0,1,'d',0],'support','new J0 odd>=3 =2')
    edge('C D3 reply',[1,0,0,0,0,1,'d',0,1],'drop',[1,0,0,0,0,1,'d',0],'support','new J4 terminal0 odd>=3 =2')
    target_t = [1,0,1,0,0,0,'d-1',0,1]
    edge('C D6 reply',[1,0,1,0,0,0,'d',0,1],'D7',target_t,'support','new T even>=2 =2; at d3 actual T2')
    edge('C D7 reply',[1,0,1,0,0,1,'d-1',0,1],'D6',target_t,'support','same exact T')
    target_cf = [1,1,0,0,'d+1',0,1]
    edge('C M12/M23 reply',[1,1,0,0,1,'d',0,1],'M56',target_cf,'support','old CF even>=4 =2')
    edge('C zero merge reply',[1,0,1,0,1,'d',0,1],'M56',[1,0,1,0,'d+1',0,1],'support','new P even>=4 =2')
    edge('C M67 reply',[1,0,1,0,0,'d+1',0,1],'M12',target_cf,'support','old CF even>=4 =2')
    edge('C terminal merge reply',[1,0,1,0,0,1,'d',1],'drop',[1,0,1,0,0,1,'d'],'support','new K odd>=3 =2')
    edge('O to A',[1,1,1,0,0,1,'d',1,1],'D2',[1,0,1,0,0,1,'d',1,1],'context','old O local D2 identity')
    edge('A to C',[1,0,1,0,0,1,'d',1,1],'D8',[1,0,1,0,0,1,'d',0,1],'context','new exact C2 excludes A2')
    edge('old central strict descent',[1,1,1,0,0,1,'d-1',1,1],'D7',[1,1,1,0,0,1,'d-2',1,1],'context','conditional old O; actual O1 base at d3')
    assert len(edges) == 11 and sum(x['kind']=='support' for x in edges)==8
    basis = [{'exclude':2,'edge':edges[i]['name']} for i in range(4)]
    basis += [{'exact':1,'contract':'new T1 odd>=3'}]
    basis += [{'exclude':2,'edge':edges[i]['name']} for i in range(4,8)]
    basis += [{'exact':0,'contract':'literal accepted DFA'}]
    assert len(basis)==10
    assert {0,1} <= {x['exact'] for x in basis if 'exact' in x}
    assert all(x.get('exact')!=2 and (('exact' in x) or x['exclude']==2) for x in basis)
    parameter_maps = [dict(parameter='d',coefficients=[1,0],minimum=3,parity=1,contract='J0/J4/K/T1'),
                      dict(parameter='d-1',coefficients=[1,-1],minimum=2,parity=0,contract='T even including actual2'),
                      dict(parameter='d+1',coefficients=[1,1],minimum=4,parity=0,contract='CF/P even>=4')]
    for p in parameter_maps:
        a,b = p['coefficients']
        assert a*3+b==p['minimum'] and (a*3+b)%2==p['parity'] and a*2==2
    rank = dict(twice_current=[1,-1],twice_previous=[1,-3],difference=[0,2],actual_base_parameter=1,
                assumption='whole odd>=3 M89 exclusion',conclusion='conditional all-odd O=2 equivalence only')
    assert [a-b for a,b in zip(rank['twice_current'],rank['twice_previous'])]==rank['difference']
    counts = dict(complete_tables=1,raw_operations=14,within_table_rows=10,affine_pairs=45,
                  EE_profiles=10,fixed_child_words=0,complete_mex=1,support_reply_edges=8,context_edges=3)
    record = dict(pin=PIN,proof_sha256=PROOF_HASH,dependencies=deps,source_ledger=ledger,
                  table=c,exact_edges=edges,mex_basis=basis,parameter_maps=parameter_maps,
                  conditional_O_rank=rank,counts=counts,
                  residual=dict(noncentral=['M89'],general_pointwise_conditions=2,d3_conditions=1,
                                original_parent_odd_ge5='13/18',original_parent_d3='12/18'),
                  SG_evaluations=0,recursive_expansions=0,parameter_sweeps=0)
    (out/'observations.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps({'counts':counts,'exact_edges':edges,'parameter_maps':parameter_maps,
                      'mex_basis':basis,'residual':record['residual']},indent=2))


if __name__ == '__main__':
    main()
