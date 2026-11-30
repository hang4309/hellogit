"""Author-only complete one-layer bookkeeping for T1, J0 and J4."""
from pathlib import Path
import hashlib,json,subprocess
import proof_layers as p

ROOT=Path(__file__).resolve().parent
SOURCES={
 'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
 'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
 'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md':'8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1',
 'CRIM4_Q_D4_U1_OBSTRUCTION.md':'144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0',
 'CRIM4_Q_O_M12_RIGHT_SUPPORT.md':'2f4b251fc9b079013973df963b32f37c3a8da6894d59528adf9608e74194ff8b',
}
for path,expected in SOURCES.items():
    raw=subprocess.check_output(['git','show',p.PIN+':research/'+path],cwd=p.REPO)
    assert hashlib.sha256(raw).hexdigest()==expected
COMPANION=Path('/workspace/scratch/41e6a1a96562/draft_od2_root/CRIM4_Q_O_D2_SHORT_SUPPORT.md')
COMPANION_SHA='010a6b0f083f142b83b39054c09d0133a617c84b51c1d75964efdbf08ade5255'
assert hashlib.sha256(COMPANION.read_bytes()).hexdigest()==COMPANION_SHA

x=(1,0);xm=(1,-1);xp=(1,1)
T1=(1,0,1,0,0,1,x,0,0)
J0=(1,0,0,1,x,0)
J4=(1,0,0,0,0,1,x,0)
manual=[
 ('T1_odd',T1,[
  (['D1'],(1,0,0,1,x,0,0),True),
  (['D3'],(1,0,0,0,0,1,x,0,0),True),
  (['D6'],(1,0,1,0,0,0,x,0,0),True),
  (['D7'],(1,0,1,0,0,1,xm,0,0),True),
  (['M12','M23'],(1,1,0,0,1,x,0,0),False),
  (['M34','M45','M56'],(1,0,1,0,1,x,0,0),True),
  (['M67'],(1,0,1,0,0,xp,0,0),True),
  (['M78','M89','drop'],(1,0,1,0,0,1,x,0),True),
 ]),
 ('J0_odd',J0,[
  (['D1'],(1,x,0),False),
  (['D4'],(1,0,0,0,x,0),True),
  (['D5'],(1,0,0,1,xm,0),True),
  (['M12','M23','M34'],(1,0,1,x,0),True),
  (['M45'],(1,0,0,xp,0),False),
  (['M56','drop'],(1,0,0,1,x),False),
 ]),
 ('J4_odd',J4,[
  (['D1'],(1,x,0),False),
  (['D6'],(1,0,0,0,0,0,x,0),True),
  (['D7'],(1,0,0,0,0,1,xm,0),True),
  (['M12','M23','M34','M45','M56'],(1,0,0,0,1,x,0),True),
  (['M67'],(1,0,0,0,0,xp,0),False),
  (['M78','drop'],(1,0,0,0,0,1,x),False),
 ]),
]
tables=[]
for name,source,expected in manual:
    source=p.pos(source);ops=p.moves(source,3);groups={}
    for label,t in ops:groups.setdefault(t,[]).append(label)
    rows=list(groups)
    assert [(groups[t],t) for t in rows]==[(ops,p.pos(t)) for ops,t,_ in expected]
    observed=[]
    for child,(_,_,is_P) in zip(rows,expected,strict=True):
        profile=p.profile(child,3)
        assert profile['all_P']==is_P,(name,p.text(child),profile,is_P)
        assert 'fixed_word' not in profile
        assert len(profile['actual_seeds'])==1 and profile['actual_seeds']==profile['EE_images']
        assert profile['minimum_exponent']>=2
        observed.append({'operations':groups[child],'tuple':p.text(child),'affine_tuple':child,'profile':profile})
    pairs=[{'i':i,'j':j,**p.distinct_equations(rows[i],rows[j],3)} for i in range(len(rows)) for j in range(i+1,len(rows))]
    tables.append({'name':name,'source':p.text(source),'variable':'d','minimum':3,'step':2,'raw_operations':len(ops),'distinct_rows':len(rows),'pairs':pairs,'rows':observed})

def edge(name,source,op,target):
    source=p.pos(source);target=p.pos(target)
    assert dict(p.moves(source,3))[op]==target
    return {'name':name,'source':p.text(source),'operation':op,'target':p.text(target),'minimum':3,'step':2}

edges=[
 edge('T1_exceptional_reply',(1,1,0,0,1,x,0,0),'M12',(2,0,0,1,x,0,0)),
 edge('C_D1_child_reply',(1,0,0,1,x,0,1),'drop',J0),
 edge('C_D3_child_reply',(1,0,0,0,0,1,x,0,1),'drop',J4),
 edge('C_terminal_one',(1,0,1,0,0,1,x,0,1),'D9',T1),
]
summary={'author_only':True,'nimbers_computed':False,'tables':len(tables),'raw_operations':sum(t['raw_operations'] for t in tables),'rows_summed_within_tables':sum(t['distinct_rows'] for t in tables),'affine_pairs':sum(len(t['pairs']) for t in tables),'EE_profiles':sum(len(t['rows']) for t in tables),'fixed_child_words':0,'literal_edges':len(edges)}
out={'pin':p.PIN,'old_source_hashes':SOURCES,'new_frozen_companion':{'path':str(COMPANION),'sha256':COMPANION_SHA,'exact_import':'G(1,0,0,0,0,1,d)=1 for every positive odd d; used at d>=3 only'},'summary':summary,'tables':tables,'edges':edges,'domain_checks':['odd d>=3 in old R1 and H1 contracts','d+1>=4 even in old two-zero and four-zero rectangle contracts','new companion L4 uses unchanged odd d>=3','central d-1>=2 is only classified by its exact DFA profile']}
(ROOT/'c_support_final_observations.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
