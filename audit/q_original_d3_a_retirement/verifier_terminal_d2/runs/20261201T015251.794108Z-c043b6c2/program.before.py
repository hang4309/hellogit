#!/usr/bin/env python3
"""Independent one-layer affine/DFA verifier. No SG evaluation or game recursion.

--output denotes a new JSON file. Only the named manuscript and four fixed
Git blobs are read. All arithmetic involving d is affine and exact. DFA
computations use the actual seed d=3 followed by a proved EE fixed point.
"""
import argparse
import ast
from collections import OrderedDict
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import re
import subprocess

PIN = 'afde3ffa4f9a7a2ece4b8443ca409950665c5148'
DRAFT = 'CRIM4_Q_ORIGINAL_D3_TERMINAL_D2_ONE_REDUCTION.md'
DRAFT_SHA = '90938081c567fd7e56dc7a329d634bb79154fb6f6cecd4256b75351198abf05f'
SOURCES = {
 'research/CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'research/crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
 'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':'9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
 'research/CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md':'0b17e2660d89c2273a60a7b4dcda1410dc9707442ef96568c3658e851c992583',
}

def demand(condition, description):
    if not condition:
        raise AssertionError(description)

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def term(s):
    s=s.strip()
    if re.fullmatch(r'-?\d+',s):
        return (0,int(s))
    m=re.fullmatch(r'd([+-]\d+)?',s)
    demand(m is not None,'Unsupported affine term '+s)
    return (1,int(m.group(1) or 0))

def tup(s):
    m=re.search(r'\(([^()]*)\)',s)
    demand(m is not None,'Tuple missing in '+s)
    return tuple(term(x) for x in m.group(1).split(','))

def fmt_term(x):
    a,b=x
    if a==0:
        return str(b)
    demand(a==1,'Unexpected coefficient')
    return 'd'+('+'+str(b) if b>0 else str(b) if b<0 else '')

def fmt(x):
    return '('+','.join(map(fmt_term,x))+')'

def lower_bound(x):
    a,b=x
    demand(a>=0,'Affine value not monotone on the domain')
    return 3*a+b

def valid(x):
    demand(bool(x),'Unexpected empty tuple')
    demand(lower_bound(x[0])>0,'Initial increment must be positive')
    demand(all(lower_bound(z)>=0 for z in x),'Negative increment')

def one_move(x,op):
    valid(x)
    if op.startswith('D'):
        i=int(op[1:])-1
        demand(0<=i<len(x),'Invalid decrement index '+op)
        demand(lower_bound(x[i])>0,'Nonpositive decrement '+op)
        y=list(x)
        a,b=y[i]
        y[i]=(a,b-1)
        if i==0:
            while y and y[0]==(0,0):
                y.pop(0)
    elif op.startswith('M'):
        m=re.fullmatch(r'M([1-9])([1-9])',op)
        demand(m is not None,'Unsupported merge notation '+op)
        i,j=(int(z)-1 for z in m.groups())
        demand(0<=i<j<len(x) and j==i+1,'Nonadjacent merge '+op)
        y=list(x[:i])+[(x[i][0]+x[j][0],x[i][1]+x[j][1])]+list(x[j+1:])
    else:
        demand(op=='drop','Unknown move '+op)
        y=list(x[:-1])
    if y:
        valid(tuple(y))
    return tuple(y)

def complete_moves(x):
    # No child is expanded: only the complete single layer of this x.
    operations=['D'+str(i+1) for i,z in enumerate(x) if lower_bound(z)>0]
    operations+=['M'+str(i+1)+str(i+2) for i in range(len(x)-1)]
    operations+=['drop']
    return [(op,one_move(x,op)) for op in operations]

def collision(x,y):
    if len(x)!=len(y):
        return {'collision_in_domain':False,'reason':'different_lengths',
                'lengths':[len(x),len(y)],'equations':[]}
    eq=[(a-c,b-e) for (a,b),(c,e) in zip(x,y)]
    candidates=[]
    for a,b in eq:
        if a==0 and b!=0:
            return {'collision_in_domain':False,'reason':'inconsistent_constant',
                    'equations':eq,'witness':[a,b]}
        if a:
            candidates.append(Fraction(-b,a))
    if not candidates:
        return {'collision_in_domain':True,'reason':'identically_equal','equations':eq}
    if len(set(candidates))>1:
        return {'collision_in_domain':False,'reason':'inconsistent_candidates',
                'equations':eq,'candidates':[str(c) for c in candidates]}
    c=candidates[0]
    inside=c.denominator==1 and c.numerator>=3 and c.numerator%2==1
    return {'collision_in_domain':inside,'reason':'single_candidate',
            'equations':eq,'candidate':str(c),
            'is_integer':c.denominator==1,
            'is_at_least_3':c>=3,
            'is_odd_integer':c.denominator==1 and c.numerator%2==1}

def data_literal(node):
    if isinstance(node,ast.Call):
        demand(isinstance(node.func,ast.Name) and node.func.id in {'set','frozenset'},
               'Unapproved literal wrapper')
        demand(not node.keywords and len(node.args)==1,'Bad literal wrapper')
        return frozenset(ast.literal_eval(node.args[0]))
    return ast.literal_eval(node)

def dfa_data(raw):
    data={}
    for node in ast.parse(raw).body:
        targets=(node.targets if isinstance(node,ast.Assign) else
                 [node.target] if isinstance(node,ast.AnnAssign) else [])
        for target in targets:
            if isinstance(target,ast.Name) and target.id in {'TRANSITIONS','ACCEPTING'}:
                demand(target.id not in data,'Repeated DFA assignment')
                data[target.id]=data_literal(node.value)
    demand(set(data)=={'TRANSITIONS','ACCEPTING'},'Incomplete literal DFA')
    trans=tuple(tuple(row) for row in data['TRANSITIONS'])
    acc=frozenset(data['ACCEPTING'])
    demand(len(trans)==17 and all(len(r)==2 for r in trans),'DFA dimension')
    demand(all(type(s) is int and 0<=s<17 for r in trans for s in r),'DFA states')
    demand(acc=={0,1,2,4,10,14,16},'Accepting set')
    return trans,acc

def read_word(trans,state,word):
    for letter in word:
        demand(letter in 'EN','Bad alphabet')
        state=trans[state][0 if letter=='E' else 1]
    return state

def profile(trans,acc,x):
    variable=[i for i,z in enumerate(x) if z[0]]
    demand(len(variable)==1,'Expected unique variable increment')
    i=variable[0]
    a,b=x[i]
    demand(a==1,'Expected d+b')
    def fixedword(zs):
        demand(all(a==0 and b>=0 for a,b in zs),'Bad fixed word')
        return ''.join('E'*b+'N' for a,b in zs)
    u=fixedword(x[:i])
    v='N'+fixedword(x[i+1:])
    e=3+b
    demand(e>=0,'Negative seed exponent')
    q=read_word(trans,0,u)
    r=read_word(trans,q,'E'*e)
    r2=read_word(trans,r,'EE')
    s=read_word(trans,r,v)
    demand(r==r2,'EE is not fixed')
    return {'u':u,'q':q,'e':e,'r':r,'EE':r2,'v':v,'s':s,
            'accepted':s in acc,'variable_offset':b,
            'domain_identity':'d=3+2n, n>=0; delta(r,EE)=r'}

def table(block):
    result=[]
    for line in block.splitlines():
        if line.startswith('|'):
            cells=[s.strip().replace('`','') for s in line.strip().strip('|').split('|')]
            if not cells or cells[0].startswith('---') or cells[0].startswith('Operation') or cells[0].startswith('H operation') or cells[0].startswith('U operation'):
                continue
            result.append(cells)
    return result

def operations(cell):
    cell=cell.replace(' with leading trim','').replace(' ','')
    return cell.split(',')

def section(text,start,end):
    demand(text.count(start)==1,'Section marker missing or duplicated: '+start)
    part=text.split(start,1)[1]
    return part.split(end,1)[0]

def prefix_shape(x):
    demand(all(a==0 for a,b in x),'Prefix not fixed')
    running=0
    rows=[]
    for a,b in x:
        running+=b
        rows.append(running)
    rows=list(reversed(rows))
    cols=[sum(r>=j for r in rows) for j in range(1,max(rows,default=0)+1)]
    oae=all(z%2==0 for z in rows[::2]+cols[::2])
    return {'increments':fmt(x),'word':''.join('E'*b+'N' for a,b in x),
            'rows_top_to_bottom':rows,'columns_left_to_right':cols,'OAE':oae}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--repo',required=True)
    ap.add_argument('--proof-dir',required=True)
    ap.add_argument('--output',required=True,help='New JSON output file, not directory')
    a=ap.parse_args()
    out=Path(a.output)
    demand(not out.exists(),'Refusing to overwrite output')
    raw=(Path(a.proof_dir)/DRAFT).read_bytes()
    demand(sha(raw)==DRAFT_SHA,'Frozen manuscript hash mismatch')
    manuscript=raw.decode()
    sources={}
    hashes={}
    for path,wanted in SOURCES.items():
        source=subprocess.check_output(['git','-C',a.repo,'show',PIN+':'+path])
        demand(sha(source)==wanted,'Pinned source hash mismatch: '+path)
        sources[path]=source
        hashes[path]={'sha256':wanted,'bytes':len(source)}
    trans,acc=dfa_data(sources['research/crim4_family_automaton_check.py'])
    positive=sources['research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md'].decode()
    oldv=sources['research/CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md'].decode()
    # These checks bind exact source contracts. Their theorem status is an
    # explicitly inherited input, never a new assumption silently introduced.
    lemma2=section(positive,'## 2. A terminal-zero SG-1 lemma','## 3.')
    theorem3=section(positive,'### 3.3 The SG-1 lifting theorem','**Corollary 3.1')
    vsection=section(oldv,'## 3. V:','## 4.')
    demand('odd $d\\ge3$ and odd $n\\ge1$' in lemma2,'BareY domain contract')
    demand('G(Y_d(n))=1' in lemma2,'BareY value contract')
    demand('If $\\mu$ is OAE' in theorem3,'S2Y OAE condition')
    demand('d\\ge3\\text{ odd}' in theorem3 and 'n\\ge1\\text{ odd}' in theorem3,
           'S2Y parameter domain')
    demand('G\\bigl(\\mu\\diamond Y_d(n)\\bigr)=1' in theorem3,'S2Y value contract')
    demand('`(1,0,1,0,d,1,0)`' in vsection,'V tuple contract')
    demand('Domain: odd d>=3.' in vsection and 'G(V_d)=1 for every odd d>=3' in vsection,
           'V exact value/domain contract')

    parents={
        'H':tup('(1,0,0,1,0,0,d,1,0)'),
        'U':tup('(1,0,0,1,1,1,d,1,0)'),
    }
    J=tup('(1,0,0,2,1,d,1,0)')
    E=tup('(1,0,0,1,1,d+1,1,0)')
    old_contracts={
        'BareY':tup('(d,1,0)'),
        'S2Y':tup('(1,1,d,1,0)'),
        'V':tup('(1,0,1,0,d,1,0)'),
    }
    pshape=prefix_shape(tup('(1,1)'))
    demand(pshape['OAE'],'The actual S2 prefix is not OAE')
    demand(pshape['rows_top_to_bottom']==[2,1] and pshape['columns_left_to_right']==[2,1],
           'S2 prefix shape mismatch')
    demand(pshape['word']=='ENEN','S2 word mismatch')
    demand(old_contracts['S2Y']==tup('(1,1)')+old_contracts['BareY'],
           'The OAE theorem was not called on exact suffix Y_d(1)')
    replies={
        ('H','D1'):('D1','BareY'),
        ('H','M45'):('M12','V'),
        ('U','D1'):('D1','S2Y'),
        ('U','D5'):('D6','H'),
    }
    target_values={**old_contracts,'H':parents['H']}
    raw_tables={}
    all_tables={}
    parsed_tables={
        'H':table(section(manuscript,'## 2. Complete H table','## 3. Complete U table')),
        'U':table(section(manuscript,'## 3. Complete U table','## 4. Whole-domain DFA profiles')),
    }
    parsed_profiles={
        'H':table(section(manuscript,'### H\n','### U\n')),
        'U':table(section(manuscript,'### U\n','## 5. Completeness')),
    }
    response_edges=[]
    counts={'complete_one_layer_tables':0,'raw_operations':0,'distinct_rows':0,
            'pair_systems':0,'EE_profiles':0,'prescribed_responses':0,
            'orientation_edges':0,'new_positive_mex_proofs':0,'conditional_mex_reductions':0}
    for family,x in parents.items():
        raw_moves=complete_moves(x)
        raw_tables[family]=dict(raw_moves)
        grouped=OrderedDict()
        for op,child in raw_moves:
            grouped.setdefault(child,[]).append(op)
        draft_rows=parsed_tables[family]
        draft_profiles=parsed_profiles[family]
        demand(len(grouped)==len(draft_rows)==len(draft_profiles),'Table length '+family)
        profile_lookup={tuple(operations(row[0])):row for row in draft_profiles}
        rows=[]
        for child,ops in grouped.items():
            matches=[row for row in draft_rows if operations(row[0])==ops]
            demand(len(matches)==1,'Missing or duplicate operation group '+str((family,ops)))
            claimed=matches[0]
            demand(tup(claimed[1])==child,'Manuscript child mismatch '+str((family,ops)))
            p=profile(trans,acc,child)
            pp=profile_lookup[tuple(ops)]
            computed=[p['u'],str(p['q']),str(p['e']),str(p['r']),p['v'],str(p['s'])]
            demand(pp[1:]==computed,'Profile transcription mismatch '+str((family,ops)))
            status=None
            if p['accepted']:
                demand(claimed[2]=='0','Zero row not recorded as zero '+str((family,ops)))
                status='exact_zero'
            else:
                reply_keys=[key for key in replies if key[0]==family and key[1] in ops]
                if reply_keys:
                    demand(len(reply_keys)==1,'Ambiguous reply')
                    key=reply_keys[0]
                    reply,target=replies[key]
                    actual=one_move(child,reply)
                    demand(actual==target_values[target],'Reply target mismatch')
                    # The response is computed from the child tuple, never from x.
                    edge={'family':family,'first_operation':key[1],
                          'source_child':fmt(child),'reply':reply,
                          'target_name':target,'target_tuple':fmt(actual),
                          'target_value':1,
                          'basis':'previously_verified_H' if target=='H' else 'fixed_old_contract',
                          'parameter':'unchanged odd d>=3'}
                    response_edges.append(edge)
                    status='excludes_one_by_legal_reply'
                else:
                    demand(family=='U' and child in {J,E},'Unaccounted nonzero row')
                    demand('OPEN' in claimed[2],'Residual was not left open')
                    status='residual_J' if child==J else 'residual_E'
            rows.append({'operations':ops,'tuple':fmt(child),'affine_coordinates':child,
                         'dfa_profile':p,'classification':status})
        pair_ledger=[]
        for (i,left),(j,right) in itertools.combinations(enumerate(grouped),2):
            answer=collision(left,right)
            demand(not answer['collision_in_domain'],'Unlisted collision '+family)
            pair_ledger.append({'left_row':i+1,'right_row':j+1,
                                'left':fmt(left),'right':fmt(right),**answer})
        nzeros=sum(row['classification']=='exact_zero' for row in rows)
        nexcluded=sum(row['classification']=='excludes_one_by_legal_reply' for row in rows)
        residuals=[row['classification'] for row in rows if row['classification'].startswith('residual_')]
        demand(nzeros>0,'Mex-one proof has no zero witness')
        if family=='H':
            demand(not residuals and nzeros+nexcluded==len(rows),'H exclusion is incomplete')
            counts['new_positive_mex_proofs']+=1
        else:
            demand(set(residuals)=={'residual_J','residual_E'} and len(residuals)==2,
                   'Conditional reduction residual set is not exact')
            counts['conditional_mex_reductions']+=1
        all_tables[family]={'parent':fmt(x),'raw_operations':[{'op':op,'child':fmt(child)} for op,child in raw_moves],
                            'rows':rows,'pair_systems':pair_ledger,
                            'counts':{'raw_operations':len(raw_moves),'distinct_rows':len(rows),
                                      'pair_systems':len(pair_ledger),'zero_rows':nzeros,
                                      'one_excluded_rows':nexcluded,'residual_rows':len(residuals)}}
        counts['complete_one_layer_tables']+=1
        counts['raw_operations']+=len(raw_moves)
        counts['distinct_rows']+=len(rows)
        counts['pair_systems']+=len(pair_ledger)
        counts['EE_profiles']+=len(rows)

    counts['prescribed_responses']=len(response_edges)
    R=tup('(1,1,0,1,1,1,d,1,0)')
    demand(one_move(R,'D2')==parents['U'],'Wrong R-to-U orientation')
    orientation={'from':fmt(R),'operation':'D2','to':fmt(parents['U'])}
    counts['orientation_edges']=1
    boundary=[]
    for family in parents:
        central=next(row for row in all_tables[family]['rows'] if row['operations']==['D7'])
        p=central['dfa_profile']
        demand(p['e']==2 and p['s'] in acc,'Actual d=3 central-two endpoint was not proved zero')
        boundary.append({'family':family,'row':'D7','tuple':central['tuple'],
                         'q':p['q'],'seed_E_exponent':p['e'],'r':p['r'],
                         'EE':p['EE'],'tail':p['v'],'s':p['s'],'exact_zero':True})
    # A truth table of the logical reduction, not SG evaluation or a d sweep.
    truth=[]
    for j_one,e_one in itertools.product([False,True],repeat=2):
        one_is_option=j_one or e_one
        u_is_one=not one_is_option # zero is already an option, all other rows avoid 1.
        truth.append({'J_is_one':j_one,'E_is_one':e_one,
                      'one_belongs_to_U_option_values':one_is_option,
                      'U_is_one_by_mex_criterion':u_is_one,
                      'both_residuals_avoid_one':not j_one and not e_one})
        demand(u_is_one==(not j_one and not e_one),'Logical iff mismatch')
    invalid_extensions={
        'J_prefix':prefix_shape(tup('(1,0,0,2,1)')),
        'E_prefix':prefix_shape(tup('(1,0,0,1,1)')),
        'E_central_increment':{'expression':'d+1','parity':'even','minimum':4,
                               'satisfies_odd_Y_parameter':False},
        'rejection_state_implies_only_nonzero':True,
        'J_or_E_value_one_is_not_ruled_out':True,
    }
    demand(not invalid_extensions['J_prefix']['OAE'] and not invalid_extensions['E_prefix']['OAE'],
           'Unexpected OAE residual prefix')
    payload={
        'schema':'fresh-terminal-d2-affine-dfa-v1','domain':'all odd integers d>=3',
        'fixed_pin':PIN,'manuscript_sha256':DRAFT_SHA,'source_hashes':hashes,
        'dfa':{'start':0,'transitions':trans,'accepting':sorted(acc)},
        'old_contracts':{
            'BareY':{'tuple':fmt(old_contracts['BareY']),'value':1,'domain':'odd d>=3; n=1',
                     'source':'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md, Lemma 2'},
            'S2Y':{'tuple':fmt(old_contracts['S2Y']),'value':1,'domain':'odd d>=3; n=1',
                   'source':'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md, Theorem 3',
                   'prefix':pshape,'suffix':fmt(old_contracts['BareY'])},
            'V':{'tuple':fmt(old_contracts['V']),'value':1,'domain':'odd d>=3',
                 'source':'CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md, equation (1) and Section 3'},
        },
        'tables':all_tables,'response_edges':response_edges,'orientation_edge':orientation,
        'actual_central_two_endpoints':boundary,'logical_truth_table':truth,
        'invalid_positive_extensions':invalid_extensions,'counts':counts,
        'mathematical_conclusions':{
            'H_exact_one':True,
            'U_exact_one_iff_J_and_E_not_one':True,
            'U_not_one_iff_J_or_E_one':True,
            'J_not_one_proved':False,'E_not_one_proved':False,
            'U_exact_one_proved':False,'U_not_two_proved':False,
            'R_exact_two_proved':False,'original_parent_D3_closed':False,
        },
        'method_limits':{'SG_evaluations':0,'recursive_game_tree_calls':0,
                         'numerical_parameter_sweeps':0,'old_Python_executions':0,
                         'only_new_parent_layers':['H','U'],
                         'old_theorem_status':'accepted fixed inputs, not reproved here'},
    }
    mathematical_bytes=json.dumps(payload,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
    result={'verdict':'ACCEPT_WITH_EXPLICIT_SCOPE','mathematical_payload_sha256':sha(mathematical_bytes),
            'mathematics':payload,
            'execution_metadata':{'repo_path':str(Path(a.repo).resolve()),
                                  'proof_dir':str(Path(a.proof_dir).resolve()),
                                  'output_path':str(out.resolve())}}
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({'verdict':result['verdict'],'counts':counts,
                      'table_counts':{f:all_tables[f]['counts'] for f in all_tables},
                      'boundary':boundary,'responses':response_edges,
                      'mathematical_payload_sha256':result['mathematical_payload_sha256'],
                      'accepted':'H=1 and pointwise U=1 iff J!=1 and E!=1',
                      'not_accepted':'J!=1, E!=1, U=1, U!=2, R=2, original D3 closure'},
                     indent=2,ensure_ascii=False))
    return 0

if __name__=='__main__':
    raise SystemExit(main())
