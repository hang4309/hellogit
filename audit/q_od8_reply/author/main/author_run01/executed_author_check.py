#!/usr/bin/env python3
"""Author check of the frozen E proof, replies and exact parent scope."""
import argparse
from hashlib import sha256
from pathlib import Path
import json
import re
import subprocess
import symbolic_author as sym

PROOF_SHA='07d662aa4e973596554fe9011ad242e8074813f9da1aab58115c99d7d719b5db'
COMPANIONS={
 'CRIM4_Q_O_D8_ODD_MIDDLE_SUPPORT.md':'c814b13cd399d19d1f3e060ef6b2e1f550eac75857be837801fab0d0b1e06405',
 'CRIM4_Q_O_D8_EVEN_LEFT_REPLY.md':'a9c49488915c42e3d66319e1fc3bff1be0420aa71d73347bc853daf48eb0cbb4',
 'CRIM4_Q_O_D8_THREE_ZERO_REPLY.md':'742657471d4409ef2ef7f6284030e8d9b20270d0cbbb51de87df48aa74e825bd'}
OLD={
 'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
 'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
 'CRIM4_Q_O_M12_RIGHT_SUPPORT.md':'2f4b251fc9b079013973df963b32f37c3a8da6894d59528adf9608e74194ff8b',
 'CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md':'75333c4d70e74372b119adac680fef6c2a1173ad9a48351a5b22f847e082275a',
 'CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md':'a5feb8fb8bda0430d16691b55c647acb8cfed3d672ab5167230314cf0469df48',
 'CRIM4_Q_D4_O_TWO_REDUCTION.md':'22529a8fb9a068e00abbfc627f1a94ecb937ccc71ad8cf4b076b770ac32c9836'}


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',type=Path,required=True)
    p.add_argument('--proof-dir',type=Path,required=True)
    p.add_argument('--output-dir',type=Path,required=True)
    a=p.parse_args()
    raw=(a.proof_dir/'CRIM4_Q_O_D8_REPLY_TWO.md').read_bytes()
    assert sha256(raw).hexdigest()==PROOF_SHA
    text=raw.decode()
    bound={}
    for name,want in COMPANIONS.items():
        blob=(a.proof_dir/name).read_bytes();assert sha256(blob).hexdigest()==want
        assert want in text
        bound[name]={'sha256':want,'bytes':len(blob)}
    old={}
    for name,want in OLD.items():
        blob=subprocess.check_output(['git','-C',str(a.repo),'show',sym.PIN+':research/'+name])
        assert sha256(blob).hexdigest()==want
        assert '| '+name+' | '+want+' |' in text
        old[name]=blob.decode()
    assert r'G(\mathcal U_d)=1' in old['CRIM4_Q_O_M12_RIGHT_SUPPORT.md'] or r'G(2,1,0,0,1,d,0,0)=1' in old['CRIM4_Q_O_M12_RIGHT_SUPPORT.md']
    assert 'B_d=(2,1,0,0,1,d)' in old['CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md']
    assert 'G(B_d)=2' in old['CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md']
    assert '### 7. C-prefix F' in old['CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md']
    _,tr,accept=sym.inputs(a.repo)
    E=sym.tup(2,1,0,0,1,'d',0,1)
    table=sym.table('E_odd',E,tr,accept)
    assert table['counts']=={'raw':13,'rows':10,'pairs':45,'profiles':10}
    rows={label:tuple(map(tuple,row['affine_tuple'])) for row in table['rows'] for label in row['labels']}
    for row in table['rows']:
        pr=row['profile'];label=','.join(row['labels'])
        assert '| '+label+' | '+row['tuple']+' | '+str(pr['final'])+' |' in text
        line='| '+' | '.join(map(str,[label,pr['u'],pr['q'],pr['minimum_exponent'],pr['r'],pr['EE'],pr['v'],pr['final']]))+' |'
        assert line in text,line
        print('PROFILE',label,row['tuple'],json.dumps(pr,sort_keys=True))
    assert [row['labels'] for row in table['rows'] if row['profile']['zero']]==[['drop']]
    def shift(pos,i,k):
        out=list(pos);out[i]=(1,k);return tuple(out)
    CF=shift(sym.tup(1,1,0,0,'d',0,1),4,1)
    R=shift(sym.tup(2,0,0,0,'d',0,1),4,1)
    F=sym.tup(2,1,0,0,'d',0,1);V=sym.tup(3,0,0,0,'d',0,1)
    edge_specs=[
        ('D1','M56',CF,'CF even d+1>=4'),
        ('D2','M56',R,'R even d+1>=4'),
        ('D5','M12',V,'V odd d>=3, separate R2 endpoint'),
        ('D6','M56',F,'F odd d>=3, separate CF2 endpoint'),
        ('M12','D4',V,'V odd d>=3'),
        ('M23','D4',F,'F odd d>=3'),
        ('M56','D1',CF,'CF even d+1>=4'),
        ('M67','drop',sym.tup(2,1,0,0,1,'d'),'old B odd d>=3')]
    edges=[]
    for child_label,reply,target,domain in edge_specs:
        source=rows[child_label];observed=dict(sym.moves(source))[reply]
        assert observed==target
        rec={'parent_row':child_label,'source':sym.fmt(source),'reply':reply,
             'target':sym.fmt(target),'target_value':2,'domain':domain}
        edges.append(rec);print('REPLY',json.dumps(rec))
    assert rows['D8']==sym.tup(2,1,0,0,1,'d',0,0)
    S=sym.tup(1,1,1,0,0,1,'d',0,1);O=sym.tup(1,1,1,0,0,1,'d',1,1)
    assert dict(sym.moves(O))['D8']==S
    assert dict(sym.moves(S))['M12']==E
    section=re.search(r'^## 34\..*?(?=^## 35\.)',old['CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'],re.M|re.S).group()
    criterion=re.search(r'^### 34\.3 .*?(?=^### 34\.4 )',section,re.M|re.S).group()
    old_residual={
        'D2':'(1,0,1,0,0,1,d,1,1)',
        'D8':'(1,1,1,0,0,1,d,0,1)',
        'M89':'(1,1,1,0,0,1,d,2)'}
    for label,pos in old_residual.items():assert '| '+label+' | '+pos+' |' in criterion
    new_residual={k:v for k,v in old_residual.items() if k!='D8'}
    for label,pos in new_residual.items():assert '| '+label+' | '+pos+' |' in text
    for needle in ['13/18','12/18','D3,D4,D5,M23,M45','O_(d-2)=2']:
        assert needle in criterion,needle
    central=shift(O,6,-1);pred=shift(O,6,-2)
    assert dict(sym.moves(central))['D7']==pred
    assert 'three pointwise conditions in general' in text
    assert 'only the two noncentral conditions remain' in text
    certificates={k:'avoids2_by_actual_reply' for k,_,_,_ in edge_specs}
    certificates.update({'D8':'exact1_old_U','drop':'exact0_DFA'})
    assert set(certificates)=={r['labels'][0] for r in table['rows']}
    result={'fixed_input':sym.PIN,'proof_sha256':PROOF_SHA,'companion_bindings':bound,
        'old_source_sha256':OLD,'complete_new_table':table,'actual_reply_edges':edges,
        'orientation_edges':[{'source':sym.fmt(O),'move':'D8','target':sym.fmt(S)},
                             {'source':sym.fmt(S),'move':'M12','target':sym.fmt(E)}],
        'mex':{'complete_rows':10,'zero_witness':'drop','one_witness':'D8',
               'certificates':certificates,'conclusion':2},
        'scope':{'newly_closed':'O-local D8','noncentral_residual':new_residual,
                 'general_pointwise_conditions':3,'d3_conditions':2,
                 'central_reply_requires':'O_(d-2)=2; actual O1 at d=3',
                 'original_parent_closed':{'odd_d_ge5':'13/18','d3':'12/18'}},
        'SG_evaluations':0,'recursive_expansions':0,'parameter_samples':0}
    a.output_dir.mkdir(parents=True,exist_ok=False)
    (a.output_dir/'observations.json').write_text(json.dumps(result,indent=2)+'\n')
    print('MEX E=2; exact O-D8 reply; two noncentral residuals with central premise retained.')
    print('COUNTS main 13 raw / 10 rows / 45 affine pairs / 10 EE profiles / 8 replies / 2 orientation edges.')


if __name__=='__main__':
    main()
