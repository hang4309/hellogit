#!/usr/bin/env python3
"""Independent literal one-layer review. No SG evaluator or recursive game tree."""
import argparse
import ast
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import re
import subprocess

PIN='ad41ccec394051a4014da064dd8f3180041d728f'
SYMBOL='d'
HASHES={
 'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
 'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
 'CRIM4_Q_D4_U1_OBSTRUCTION.md':'144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0',
 'CRIM4_Q_D4_U2_OBSTRUCTION.md':'20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975',
 'CRIM4_Q_D4_CGAP_OBSTRUCTION.md':'b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1',
 'CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md':'ddb094e50841ac84e5438e7b5b6831f7afdec4f5c57c2919f15314f6ccb873f3',
 'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md':'8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1',
 'CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md':'dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d',
 'CRIM4_Q_LEFT_ZERO_C_REPLY.md':'0afa86c6772847d0ad2301007e89831c67b931c30282121686f103f1b3e41055',
 'CRIM4_Q_O_M12_RIGHT_SUPPORT.md':'2f4b251fc9b079013973df963b32f37c3a8da6894d59528adf9608e74194ff8b',
 'CRIM4_Q_O_M67_EVEN_REPLY.md':'11c0e70a7e360f92a2c1b205c3940a149fb2dd3d3deb2c0a37fcf9dc248b3c64',
 'CRIM4_Q_O_D8_THREE_ZERO_REPLY.md':'742657471d4409ef2ef7f6284030e8d9b20270d0cbbb51de87df48aa74e825bd',
 'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':'9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
 'CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md':'ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9',
 'CRIM4_Q_O_EVEN_GAP_REPLY.md':'c62f4451e8ac4c433fd30b945264b3b877ffc04c55fd32c23f17a481606dcd15',
 'CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md':'75333c4d70e74372b119adac680fef6c2a1173ad9a48351a5b22f847e082275a',
 'CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md':'2da770257b61926ac3518d2f1a475204778395ef75dd502443b0885d4c69e33f',
 'CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md':'2db86ea053bc54048948511baf8a24b08c41e0a856fe58185e09147032bb58d0',
 'CRIM4_Q_D4_O_TWO_REDUCTION.md':'0ce8f97fe5323fb878505c2af6c4003e5564085a0224ab976818241a150edc87',
 'CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md':'dc9b7050a17783d48e0124fdb9ebe2b8d0d8e9ba2460f8eac09e0bdbc829ab05',
}
PROOFS={
 'short':('CRIM4_Q_O_D2_SHORT_SUPPORT.md','010a6b0f083f142b83b39054c09d0133a617c84b51c1d75964efdbf08ade5255'),
 'left':('CRIM4_Q_O_D2_D3_REPLY_OBSTRUCTION.md','559f9a6d2c9c91f379cb48b38581c58a8b1b7b63e0e8e6128012b3601ffe0391'),
 'right':('CRIM4_Q_O_D2_EVEN_ZERO_REPLY.md','9372f88dfb1516cec7349852c307e02362d61035a25fa73fbd771ee4819d8622'),
 'terminal':('CRIM4_Q_O_D2_C_TERMINAL_SUPPORTS.md','ed8c80556cfb3ccb4a1163ad4457cb6c964fc349ec29ea0469248e17d1b96d15'),
 'central':('CRIM4_Q_O_D2_EVEN_CENTRAL_SUPPORT.md','4524fce4387efacec804437093eaf8b45012af2f8389ed60ebb807b3ed27c9be'),
 'main':('CRIM4_Q_O_D2_REPLY_TWO.md','1a9a1a23a74ad23bdc236e14f5f195ec6804eb0b337b092e7caa54ddd72d3d16'),
}

@dataclass(frozen=True)
class Aff:
    a:int=0
    b:int=0
    def __add__(self,other):
        other=aff(other);return Aff(self.a+other.a,self.b+other.b)
    def __sub__(self,other):
        other=aff(other);return Aff(self.a-other.a,self.b-other.b)
    def at(self,d):return self.a*d+self.b
    def sub(self,arg):
        arg=aff(arg);return Aff(self.a*arg.a,self.a*arg.b+self.b)
    def __str__(self):
        if not self.a:return str(self.b)
        head=SYMBOL if self.a==1 else str(self.a)+SYMBOL
        return head+(('+'+str(self.b)) if self.b>0 else (str(self.b) if self.b<0 else ''))

def aff(x):return x if isinstance(x,Aff) else Aff(0,x)
def pos(*x):return tuple(map(aff,x))
def display(t):return '('+','.join(map(str,t))+')'
def substitute(t,arg):return tuple(x.sub(arg) for x in t)
d=Aff(1,0)

def minimum_nonnegative(x,lower):
    assert x.a>=0, 'A decreasing affine coordinate needs a separate domain proof'
    return x.at(lower)>=0

def operation(source,label,lower=3):
    assert source and source[0].at(lower)>0
    assert all(minimum_nonnegative(x,lower) for x in source)
    if label=='drop':return source[:-1]
    if label.startswith('D'):
        i=int(label[1:])-1
        assert source[i].at(lower)>0, (label,display(source))
        r=list(source);r[i]=r[i]-1
        if i==0:
            while r and r[0]==Aff():r.pop(0)
        assert not r or r[0].at(lower)>0
        return tuple(r)
    assert label.startswith('M')
    # All assigned sources have at most nine coordinates.
    assert len(label)==3
    i,j=int(label[1])-1,int(label[2])-1
    assert j==i+1 and j<len(source)
    return source[:i]+(source[i]+source[j],)+source[j+1:]

def one_layer(source,lower=3):
    labels=['D'+str(i+1) for i,x in enumerate(source) if x.at(lower)>0]
    labels+=['M'+str(i+1)+str(i+2) for i in range(len(source)-1)]+['drop']
    groups={}
    for label in labels:groups.setdefault(operation(source,label,lower),[]).append(label)
    return labels,[(tuple(ops),t) for t,ops in groups.items()]

def collision(t,u,lower=3,residue=1,step=2):
    if len(t)!=len(u):return {'lengths':[len(t),len(u)],'solution':'none; different lengths'}
    eq=[(x.a-y.a,x.b-y.b) for x,y in zip(t,u)]
    imposed=[];contradictions=[]
    for i,(a,b) in enumerate(eq,1):
        if a:imposed.append(Fraction(-b,a))
        elif b:contradictions.append(i)
    if contradictions or len(set(imposed))>1:
        return {'equations_A_parameter_plus_B_zero':eq,'solution':'none; inconsistent equations','constant_contradiction_coordinates':contradictions}
    if not imposed:return {'equations_A_parameter_plus_B_zero':eq,'solution':'all','collision_in_domain':True}
    x=imposed[0]
    ok=x.denominator==1 and x>=lower and (int(x)-residue)%step==0
    return {'equations_A_parameter_plus_B_zero':eq,'solution':str(x),'collision_in_domain':ok}

def word(t):
    assert all(x.a==0 and x.b>=0 for x in t)
    return ''.join('E'*x.b+'N' for x in t)

def tables(text):
    out=[];cur=[]
    for line in text.splitlines()+['']:
        if line.startswith('|'):
            cur.append([x.strip().replace('`','') for x in line.strip().strip('|').split('|')])
        elif cur:
            out.append((cur[0],cur[2:]));cur=[]
    return out

def parse_ops(s):return tuple(re.findall(r'D\d+|M\d+|drop',s))

def parse_pos(s):
    m=re.search(r'\(((?:[0-9]+|[dct](?:[+-][0-9]+)?)(?:,(?:[0-9]+|[dct](?:[+-][0-9]+)?))*)\)',s)
    assert m, s
    out=[]
    for term in m.group(1).split(','):
        if term[0] in 'dct':out.append(Aff(1,int(term[1:] or 0)))
        else:out.append(Aff(0,int(term)))
    return tuple(out)

class Review:
    def __init__(self,a):
        self.args=a;self.out=Path(a.output_dir);self.out.mkdir(parents=True,exist_ok=False)
        self.events=[];self.sources={};self.ledger=[];self.contracts=[];self.edges=[];self.results=[]
        name,expected=PROOFS[a.scope]
        raw=(Path(a.proof_dir)/name).read_bytes();actual=hashlib.sha256(raw).hexdigest()
        assert actual==expected, (name,actual,expected) # Before decoding or inspecting the proof.
        self.proof=raw.decode();self.name=name
        self.proof_identity={'name':name,'sha256':actual,'expected':expected,'bytes':len(raw)}
        (self.out/name).write_bytes(raw)
        self.md_tables=tables(self.proof)
        source=self.source('crim4_family_automaton_check.py')
        assigned={}
        for n in ast.parse(source).body:
            if not isinstance(n,ast.Assign):continue
            for target in n.targets:
                if not isinstance(target,ast.Name):continue
                if target.id=='TRANSITIONS':assigned[target.id]=ast.literal_eval(n.value)
                if target.id=='ACCEPTING':
                    assert isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name) and n.value.func.id=='frozenset'
                    assigned[target.id]=ast.literal_eval(n.value.args[0])
        self.trans=assigned['TRANSITIONS'];self.accept=assigned['ACCEPTING']
        assert len(self.trans)==17 and self.accept=={0,1,2,4,10,14,16}
        self.contract('move_rules','CRIM4_COMPOSITION_GAME.md',[
            'Its canonical boundary word is exactly\n`E^(c_1) N E^(c_2) N ... E^(c_r) N`.',
            '1. Decrease any positive increment by one, trimming leading zeros if the first increment becomes zero.',
            '2. Merge any adjacent pair of increments by replacing them with their sum.',
            '3. Delete the last increment.'
        ])

    def source(self,name):
        if name in self.sources:return self.sources[name]
        command=['git','show',PIN+':research/'+name]
        r=subprocess.run(command,cwd=self.args.repo,capture_output=True)
        assert r.returncode==0,(command,r.stderr)
        digest=hashlib.sha256(r.stdout).hexdigest();assert digest==HASHES[name],(name,digest)
        self.ledger.append({'source':'research/'+name,'pin':PIN,'sha256':digest,'expected':HASHES[name],
                            'command':command,'exit':r.returncode,'stderr':r.stderr.decode(),'bytes':len(r.stdout)})
        self.sources[name]=r.stdout.decode();return self.sources[name]

    def contract(self,name,source,excerpts):
        s=self.source(source)
        for excerpt in excerpts:assert excerpt in s,(name,excerpt)
        self.contracts.append({'name':name,'source':'research/'+source,'excerpts':excerpts})

    def advance(self,state,letters):
        for x in letters:
            assert x in 'EN';state=self.trans[state][0 if x=='E' else 1]
        return state

    def profile(self,t,lower=3):
        variable=[i for i,x in enumerate(t) if x.a]
        if not variable:
            w=word(t);return {'fixed_word':w,'final':self.advance(0,w)}
        assert len(variable)==1
        i=variable[0];assert t[i].a==1
        u=word(t[:i]);v='N'+word(t[i+1:]);q=self.advance(0,u);exponent=lower+t[i].b
        assert exponent>=0
        r=self.advance(q,'E'*exponent);ee=self.advance(r,'EE');final=self.advance(r,v)
        assert ee==r,(display(t),q,exponent,r,ee)
        return {'u':u,'q':q,'minimum_exponent':exponent,'r':r,'EE(r)':ee,'v':v,'final':final,
                'domain_identity':f'{SYMBOL}={lower}+2n; n>=0; exponent=({lower}+b)+2n'}

    def check_table(self,name,source,child_heading,profile_index=0,expected_counts=None,lower=3,residue=1,table_index=0):
        labels,groups=one_layer(source,lower)
        found=[rows for head,rows in self.md_tables if head[0]==child_heading and head[1]=='Complete child']
        assert table_index<len(found),child_heading
        manuscript=found[table_index]
        assert len(manuscript)==len(groups)
        for row,(ops,t) in zip(manuscript,groups):
            assert parse_ops(row[0])==ops,(name,row[0],ops)
            assert parse_pos(row[1])==t,(name,row[1],display(t))
        if self.args.scope in ['short','right','terminal']:
            pf=[rows for head,rows in self.md_tables if head[0]=='Operations' and head[1]=='u'][profile_index]
        else:
            pf=[rows for head,rows in self.md_tables if head[0]==child_heading and head[1]=='u'][0]
        assert len(pf)==len(groups)
        profiles=[]
        for row,(ops,t) in zip(pf,groups):
            assert parse_ops(row[0])==ops
            actual=self.profile(t,lower)
            if 'fixed_word' in actual:
                assert row[1] in ['fixed word '+actual['fixed_word'],'fixed '+actual['fixed_word']] and int(row[-1])==actual['final'],(name,ops,row,actual)
            elif len(row)==7:
                expected={'u':row[1],'q':int(row[2]),'minimum_exponent':int(row[3]),'r':int(row[4]),'v':row[5],'final':int(row[6])}
                assert all(actual[k]==v for k,v in expected.items()),(name,ops,expected,actual)
            else:
                expected={'u':row[1],'q':int(row[2]),'minimum_exponent':int(row[3]),'r':int(row[4]),'EE(r)':int(row[5]),'v':row[6],'final':int(row[7])}
                assert all(actual[k]==v for k,v in expected.items()),(name,ops,expected,actual)
            profiles.append({'operations':list(ops),'position':display(t),**actual,'P':actual['final'] in self.accept})
        collisions=[]
        for (i,(ops,t)),(j,(ops2,u)) in itertools.combinations(enumerate(groups),2):
            result=collision(t,u,lower,residue);assert not result.get('collision_in_domain',False),(name,i,j,result)
            collisions.append({'rows':[i+1,j+1],**result})
        result={'name':name,'source':display(source),'domain':{'parameter':SYMBOL,'minimum':lower,'residue_mod2':residue},'raw_operations':len(labels),'rows':len(groups),'affine_pairs':len(collisions),'fixed_pairs':0,
                'EE_profiles':sum('u' in r for r in profiles),'fixed_words':sum('fixed_word' in r for r in profiles),
                'raw_labels':labels,'profiles':profiles,'collisions':collisions}
        if expected_counts:assert [result[k] for k in ['raw_operations','rows','affine_pairs','EE_profiles','fixed_words']]==expected_counts
        self.results.append(result)
        print(json.dumps({k:result[k] for k in ['name','source','raw_operations','rows','affine_pairs','EE_profiles','fixed_words']}))
        return dict((ops[0],(t,p)) for (ops,t),p in zip(groups,profiles))

    def check_fixed_table(self,name,source,heading,counts):
        labels,groups=one_layer(source)
        found=[rows for head,rows in self.md_tables if head[0]==heading and head[1]=='Complete fixed child']
        assert len(found)==1 and len(found[0])==len(groups)
        profiles=[]
        for row,(ops,t) in zip(found[0],groups):
            assert parse_ops(row[0])==ops and parse_pos(row[1])==t
            actual=self.profile(t)
            assert actual['fixed_word']==row[3] and actual['final']==int(row[4]),(name,ops,row,actual)
            profiles.append({'operations':list(ops),'position':display(t),**actual,'P':actual['final'] in self.accept})
        pairs=[]
        for (i,(_,t)),(j,(_,u)) in itertools.combinations(enumerate(groups),2):
            assert all(x.a==0 for x in t+u) and t!=u
            result=collision(t,u)
            assert not result.get('collision_in_domain',False)
            pairs.append({'rows':[i+1,j+1],**result})
        result={'name':name,'source':display(source),'domain':'one actual fixed source','raw_operations':len(labels),'rows':len(groups),
                'affine_pairs':0,'fixed_pairs':len(pairs),'EE_profiles':0,'fixed_words':len(profiles),
                'raw_labels':labels,'profiles':profiles,'collisions':pairs}
        assert [result[k] for k in ['raw_operations','rows','fixed_pairs','fixed_words']]==counts
        self.results.append(result)
        print(json.dumps({k:result[k] for k in ['name','source','raw_operations','rows','affine_pairs','fixed_pairs','EE_profiles','fixed_words']}))
        return dict((ops[0],(t,p)) for (ops,t),p in zip(groups,profiles))

    def edge(self,name,source,label,target,lower=3):
        actual=operation(source,label,lower)
        assert actual==target,(name,display(actual),display(target))
        row={'name':name,'source':display(source),'operation':label,'target':display(target),'domain_minimum':lower,
             'decrement_minimum':source[int(label[1:])-1].at(lower) if label.startswith('D') else None}
        self.edges.append(row);return row

    def domain(self,name,arg,min_allowed,parity,source_min=3,source_parity=1):
        assert arg.a>=0
        actual_min=arg.at(source_min)
        assert actual_min>=min_allowed and (arg.a*source_parity+arg.b)%2==parity
        row={'name':name,'argument':str(arg),'source_domain':{'minimum':source_min,'parity':source_parity},
             'minimum_argument':actual_min,'target_domain':{'minimum':min_allowed,'parity':parity}}
        self.events.append(row)

    def exact_zero(self,row):assert row[1]['P'],row
    def fixed_conjugate(self,t,target):
        w=word(t);tw=word(target);actual=w[::-1].translate(str.maketrans('EN','NE'))
        assert actual==tw,(w,actual,tw)
        self.events.append({'fixed_conjugation':display(t),'word':w,'target':display(target),'target_word':tw,'reverse_exchange':actual})

    def check_short(self):
        L=pos(1,0,0,0,0,1,d);K=pos(1,0,1,0,0,1,d)
        lt=self.check_table('short.L',L,'Operation(s) in L',0,[10,6,15,5,1])
        kt=self.check_table('short.K',K,'Operation(s) in K',1,[11,8,28,7,1])
        self.contract('actual L1','CRIM4_Q_D4_U1_OBSTRUCTION.md',[
            '| F4(1)=(1,0,0,0,0,1,1) | (1,1,5) | 1 |',
            'These are theorem applications and explicit conjugations, not computed\nSG lookups.'
        ])
        self.contract('Short E','CRIM4_Q_D4_U2_OBSTRUCTION.md',[
            '$$E(c)=(1,0,0,0,1,c),\\qquad c\\ge0.$$',
            '$$\\boxed{G(E(c))=2\\ (c\\text{ odd}),\\qquad\nG(E(c))=0\\ (c\\text{ even}),\\quad c\\ge0.}\\tag{3}$$'
        ])
        self.contract('Hook','CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',[
            'Hooks (1,0^k,c), k>=0,c>=1, have value 3 when k+c is even and 0 when\nk+c is odd.',
            'partition has width c+1 and height k+2, both at least 2'
        ])
        self.contract('Old H','CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',[
            'First define P_c=(1,0,1,c) and H_c=(1,0,0,1,c).',
            'G(H_c)=1\\ (c\\text{ odd}),\\quad G(H_c)=2\\ (c\\text{ even}).\\tag{2.2}'
        ])
        self.contract('Old row L','CRIM4_Q_D4_CGAP_OBSTRUCTION.md',[
            'Define `L_d=(1,1,0,0,0,d)` for positive odd d.',
            '$$\\boxed{G(L_d)=2\\quad(d\\ge1\\text{ odd}).}\\tag{6}$$'
        ])
        self.contract('Q-star','CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md',[
            'Q_*=(1,0,1,0,0)\\cong(3,2).$$',
            '$$G(A_1)=G(Q_*)=2.\\tag{3}$$'
        ])
        self.contract('old actual conjugate values','CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md',[
            'Define $R^*_c=\\widehat{(c)}=(1,1,c)$.',
            '\\boxed{G(R^*_c)=1\\ (c\\text{ odd}),\\qquad\nG(R^*_c)=2\\ (c\\text{ even}),\\quad c\\ge1.}\\tag{2.2}',
            'For odd c>=3, the bare position $(c,2)$ has SG 2:'
        ])
        self.fixed_conjugate(substitute(L,1),pos(1,1,5))
        self.fixed_conjugate(pos(1,0,1,0,0),pos(3,2))
        self.domain('actual L1 conjugate source parameter',Aff(0,5),1,1)
        self.domain('actual Q-star conjugate source parameter',Aff(0,3),3,1)
        for tag in ['Short E','Old H','Old row L']:
            self.domain(tag,d,1,1)
        for k,t in [(5,d),(4,d+1)]:
            assert k>=0 and t.at(3)>=1 and (k+t.at(3))%2==0
            self.events.append({'hook':{'k':k,'t':str(t),'minimum_t':t.at(3),'width_min':t.at(3)+1,'height':k+2,'k_plus_t_parity':'even'},'value':3})
        assert lt['D6'][0]==pos(1,*([0]*5),d)
        assert lt['M67'][0]==pos(1,*([0]*4),d+1)
        assert lt['M12'][0]==pos(1,0,0,0,1,d)
        assert kt['D1'][0]==pos(1,0,0,1,d) and kt['D3'][0]==L
        for x in ['D1','drop']:self.exact_zero(lt[x])
        for x in ['D7','M12','M34','M67']:self.exact_zero(kt[x])
        central=lt['D7'][0]
        self.edge('strict L induction',central,'D7',substitute(L,d-2))
        self.domain('L induction target',d-2,1,1)
        assert substitute(operation(central,'D7'),3)==substitute(L,1)
        # Rank decrease is algebraic: ((d-1)-(d-3))/2=1.
        rank_twice_source=d-1;rank_twice_target=d-3
        assert rank_twice_source-rank_twice_target==Aff(0,2)
        self.events.append({'L_induction':{'base':display(substitute(L,1)),'base_value':1,'rank':'(d-1)/2',
                             'target_rank':'(d-3)/2','strict_rank_drop':1,'first_step_target':display(substitute(L,1)),
                             'central_decrement_minimum':central[6].at(3),'new_table_domain':'odd d>=3'}})
        self.edge('K D6 child reply',kt['D6'][0],'M12',pos(1,1,0,0,0,d))
        self.edge('K drop child reply',kt['drop'][0],'drop',pos(1,0,1,0,0))
        H=pos(1,0,1,0,0,1,d,1)
        self.edge('H exclusion',H,'drop',K)
        self.edge('J_even exclusion',H,'M78',substitute(K,d+1),lower=2)
        self.domain('J_even K reply',d+1,3,1,source_min=2,source_parity=0)
        A=pos(1,0,1,0,0,1,d,1,1)
        self.edge('A drop candidate',A,'drop',H)
        self.edge('A M78 candidate',A,'M78',substitute(H,d+1))
        self.domain('A M78 J_even parameter',d+1,2,0)
        C=pos(1,0,1,0,0,1,d,0,1)
        for label in ['M78','M89']:self.edge('C terminal merge '+label,C,label,H)
        self.edge('context O D2',pos(1,1,1,0,0,1,d,1,1),'D2',A)
        self.events.append({'mex_arguments':[
            {'source':'L odd d>=3','options':{'D1':0,'D6':3,'D7':'has direct option of value 1 by strict induction','M12':2,'M67':3,'drop':0},'mex':1},
            {'source':'K odd d>=3','options':{'D1':1,'D3':1,'D6':'has direct option of value 2 by Old row L','D7':0,'M12':0,'M34':0,'M67':0,'drop':'has direct option Q-star of value 2'},'mex':2}
        ]})

    def check_left(self):
        J=pos(1,0,0,0,0,1,d,2);C=pos(1,0,0,0,0,1,d,1,1)
        jt=self.check_table('left.J',J,'J operation(s)',expected_counts=[12,8,28,8,0])
        ct=self.check_table('left.C',C,'C operation(s)',expected_counts=[14,10,45,10,0])
        self.contract('BareTwo','CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md',[
            'For odd c>=3, the bare position $(c,2)$ has SG 2:'
        ])
        self.contract('EvenA','CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md',[
            'Let c>=2 be even and put `A_c=(1,0,0,0,0,c,2)`.',
            '$$\\boxed{G(A_c)=1\\quad(c\\ge2\\text{ even}).}\\tag{3}$$'
        ])
        self.contract('OldE','CRIM4_Q_D4_U2_OBSTRUCTION.md',[
            '$$E(c)=(1,0,0,0,1,c),\\qquad c\\ge0.$$',
            '$$\\boxed{G(E(c))=2\\ (c\\text{ odd}),\\qquad\nG(E(c))=0\\ (c\\text{ even}),\\quad c\\ge0.}\\tag{3}$$'
        ])
        self.domain('BareTwo(d)',d,3,1)
        self.domain('EvenA(d+1)',d+1,2,0)
        self.domain('OldE(d)',d,1,1)
        self.domain('OldE(d+2)',d+2,1,1)
        self.edge('J D1 child reply',jt['D1'][0],'D1',pos(d,2))
        self.edge('J M78 child reply',jt['M78'][0],'M12',pos(1,0,0,0,1,d+2))
        self.edge('J drop child reply',jt['drop'][0],'M12',pos(1,0,0,0,1,d))
        assert jt['M67'][0]==pos(1,0,0,0,0,d+1,2)
        for x in ['D6','D7','D8','M12']:self.exact_zero(jt[x])
        assert jt['D7'][1]['minimum_exponent']==2
        A=pos(1,0,1,0,0,1,d,1,1)
        self.edge('A D3 candidate',A,'D3',C)
        self.edge('C M89 obstruction',C,'M89',J)
        assert ct['M89'][0]==J
        for x in ['D1','drop']:self.exact_zero(ct[x])
        # Compare the claimed C inventory state column as well as its full profile table.
        childrows=[r for h,r in self.md_tables if h[0]=='C operation(s)' and h[1]=='Complete child'][0]
        for row,actual in zip(childrows,self.results[-1]['profiles']):assert int(row[2])==actual['final']
        self.edge('context O D2',pos(1,1,1,0,0,1,d,1,1),'D2',A)
        self.events.append({'mex_arguments':[
            {'source':'J odd d>=3','options':{'D1':'has BareTwo(d) value-two option','D6':0,'D7':0,'D8':0,'M12':0,'M67':1,'M78':'has OldE(d+2) value-two option','drop':'has OldE(d) value-two option'},'mex':2}
        ],'consequence':'C has direct M89 option J=2, so C!=2; no C mex inference'})

    def check_right(self):
        global SYMBOL
        N=pos(1,0,1,0,d);T=pos(1,0,1,0,d,0,0);P=pos(1,0,1,0,d,0,1)
        nt=self.check_table('right.N',N,'Operation(s)',0,[8,6,15,5,1],lower=4,residue=0,table_index=0)
        tt=self.check_table('right.T',T,'Operation(s)',1,[10,6,15,6,0],lower=4,residue=0,table_index=1)
        pt=self.check_table('right.P',P,'Operation(s)',2,[11,8,28,8,0],lower=4,residue=0,table_index=2)
        self.contract('Row pair','CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',[
            'Set M_c=(2,0,0,c) and N_c=(1,1,0,c), c>=1.',
            'G(N_c)=2 for odd c and 1 for even c, by induction.'
        ])
        self.contract('First zero rectangle','CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',[
            'Next set A_c=(1,0,c,0). Odd c is P by that same transition.\nFor positive even c, its complete options are',
            'with values 0,0,1,0, so G(A_c)=2.'
        ])
        self.contract('Three-zero rectangle','CRIM4_Q_D4_U1_OBSTRUCTION.md',[
            'R3(c)=(1,0,0,0,c,0)',
            '$$\\boxed{G(R_3(c))=0\\ (c\\text{ odd}),\\qquad\nG(R_3(c))=2\\ (c\\text{ even}),\\quad c\\ge1.}\\tag{2}$$'
        ])
        self.contract('Odd gap rectangle','CRIM4_Q_LEFT_ZERO_C_REPLY.md',[
            'T_d=(1,0,1,0,d,0)\\qquad(d\\ge3\\text{ odd}).',
            '\\boxed{G(T_d)=2.}\n\\tag{3}'
        ])
        self.contract('S2 F and its particular one-valued decrement witness','CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md',[
            '$\\widehat W=S_2\\diamond W=(1,1,W)$; meld is boundary-word',
            'For $F_{d,k}(q)=(d,1^q,0^k,1)$, we prove only the two domains needed',
            '\\boxed{G(\\widehat{F_{c,1}(q)})=2\n\\quad(c\\ge4\\text{ even},\\ q\\ge0),}\\tag{3.1}',
            'Decrementing that final 1 gives\n$\\widehat{(d,1^q,0^{k+1})}$ of value 1 by the all-P suffix lift:',
            '**First q=0 base, even c and k=1.**'
        ])
        self.domain('Row pair odd',d-1,1,1,source_min=4,source_parity=0)
        self.domain('Row pair even',d,1,0,source_min=4,source_parity=0)
        self.domain('First zero rectangle',d,1,0,source_min=4,source_parity=0)
        self.domain('Three-zero rectangle',d,1,0,source_min=4,source_parity=0)
        self.domain('Odd gap rectangle',d-1,3,1,source_min=4,source_parity=0)
        self.domain('S2 restricted F and terminal-zero witness',d,4,0,source_min=4,source_parity=0)
        # Substitute q=0, k=1 into the literal S2 suffix and its fixed prefix.
        suffix=pos(d,0,1);prefix=pos(1,1)
        exact_F=prefix+suffix
        exact_one=prefix+pos(d,0,0)
        assert exact_F==pos(1,1,d,0,1) and exact_one==pos(1,1,d,0,0)
        self.events.append({'S2_instantiation':{'prefix':'(1,1)','q':0,'k':1,'minimum_c':4,
                                             'F_value_two':display(exact_F),'specific_terminal_decrement_value_one':display(exact_one)}})
        for x in ['D1','D3','M34','drop']:self.exact_zero(nt[x])
        assert nt['M12'][0]==pos(1,1,0,d)
        self.edge('N central reply',nt['D5'][0],'M12',pos(1,1,0,d-1),lower=4)
        for x in ['D1','D3','D5','M34','M56']:self.exact_zero(tt[x])
        self.edge('T exceptional reply',tt['M12'][0],'M23',exact_one,lower=4)
        self.edge('P D1 reply',pt['D1'][0],'drop',pos(1,0,d,0),lower=4)
        self.edge('P D3 reply',pt['D3'][0],'drop',pos(1,0,0,0,d,0),lower=4)
        self.edge('P D5 reply',pt['D5'][0],'drop',pos(1,0,1,0,d-1,0),lower=4)
        assert pt['D7'][0]==T
        self.edge('P M12 reply',pt['M12'][0],'M23',exact_F,lower=4)
        self.edge('P M34 reply',pt['M34'][0],'M12',exact_F,lower=4)
        self.edge('P M56 reply',pt['M56'][0],'drop',N,lower=4)
        self.exact_zero(pt['drop'])
        SYMBOL='d'
        G=pos(1,0,1,0,1,d,0,1)
        self.edge('G application; variable is odd d',G,'M56',substitute(P,d+1),lower=3)
        self.domain('G odd d -> P even c=d+1',d+1,4,0,source_min=3,source_parity=1)
        C=pos(1,0,1,0,0,1,d,0,1)
        for op in ['M34','M45','M56']:self.edge('context C zero merge '+op,C,op,G,lower=3)
        SYMBOL='c'
        self.events.append({'mex_arguments':[
            {'source':'N even c>=4','zero_rows':['D1','D3','M34','drop'],'one_rows':['M12'],
             'remaining_rows':{'D5':'has direct option of old row pair value 2'},'mex':2},
            {'source':'T even c>=4','zero_rows':['D1','D3','D5','M34','M56'],
             'remaining_rows':{'M12':'has direct option of the particular accepted S2 value 1'},'mex':1},
            {'source':'P even c>=4','zero_rows':['drop'],'one_rows':['D7'],
             'remaining_rows':['D1','D3','D5','M12','M34','M56'],'all_remaining_have_named_value_two_options':True,'mex':2}
        ],'scope':'Three exact support families and G!=2; no positive-prefix preservation principle inferred'})

    def check_terminal(self):
        T=pos(1,0,1,0,0,1,d,0,0);J0=pos(1,0,0,1,d,0);J4=pos(1,0,0,0,0,1,d,0)
        tt=self.check_table('terminal.T1',T,'Operation(s)',0,[13,8,28,8,0],table_index=0)
        j0t=self.check_table('terminal.J0',J0,'Operation(s)',1,[9,6,15,6,0],table_index=1)
        j4t=self.check_table('terminal.J4',J4,'Operation(s)',2,[11,6,15,6,0],table_index=2)
        self.contract('Old R','CRIM4_Q_O_M12_RIGHT_SUPPORT.md',[
            '\\boxed{G(2,0,0,1,d,0,0)=1\\quad(d\\ge3\\text{ odd}).}\\tag{4}'
        ])
        self.contract('Odd L','CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md',[
            'Set $I_c=(1,c)$, $\\bar I_c=(c,1)$, $L_c=(1,c,0)$ and $K_c=(1,c,1)$,\nfor c>=1.',
            'G(L_c)&3&1'
        ])
        self.contract('Two-zero even rectangle','CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',[
            'Set B_c=(1,0,0,c,0). Its complete options are',
            'G(B_c)=3\\ (c\\text{ odd}),\\qquad G(B_c)=1\\ (c\\text{ even}).\\tag{2.3}'
        ])
        self.contract('Short H','CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',[
            'First define P_c=(1,0,1,c) and H_c=(1,0,0,1,c).',
            'G(H_c)=1\\ (c\\text{ odd}),\\quad G(H_c)=2\\ (c\\text{ even}).\\tag{2.2}'
        ])
        self.contract('Four-zero even rectangle','CRIM4_Q_D4_U1_OBSTRUCTION.md',[
            'R4(c-1)=(1,0,0,0,0,c-1,0)',
            '$$\\boxed{G(R_4(c))=3\\ (c\\text{ odd}),\\qquad\nG(R_4(c))=1\\ (c\\text{ even}),\\quad c\\ge1.}\\tag{3}$$'
        ])
        name,expected=PROOFS['short']
        raw=(Path(self.args.proof_dir)/name).read_bytes();digest=hashlib.sha256(raw).hexdigest()
        assert digest==expected # Before accessing companion mathematical text.
        source=raw.decode()
        assert '$$L_d=(1,0,0,0,0,1,d),$$' in source
        assert 'G(L_d)=1\\ (d\\ge1\\text{ odd})' in source
        self.events.append({'new_companion':name,'sha256':digest,'used_contract':{'tuple':'(1,0,0,0,0,1,d)','value':1,'domain':'positive odd d'},
                            'actual_argument':'unchanged d>=3 odd','review_status':'separately accepted in this reviewer assignment','dependency_cycle':False})
        self.domain('Old R(d)',d,3,1)
        self.domain('Odd L and Short H(d)',d,1,1)
        self.domain('Two/four-zero even rectangle(d+1)',d+1,1,0)
        self.domain('New companion L(d)',d,1,1)
        self.edge('T1 exceptional reply',tt['M12'][0],'M12',pos(2,0,0,1,d,0,0))
        for x in ['D1','D3','D6','D7','M34','M67','M78']:self.exact_zero(tt[x])
        assert tt['M12'][1]['final']==9 and not tt['M12'][1]['P']
        for t in [j0t,j4t]:
            for x in list(t):
                if x not in ['D1','M45','M56','M67','M78']:self.exact_zero(t[x])
        assert j0t['D1'][0]==j4t['D1'][0]==pos(1,d,0)
        assert j0t['M45'][0]==pos(1,0,0,d+1,0)
        assert j0t['M56'][0]==pos(1,0,0,1,d)
        assert j4t['M67'][0]==pos(1,0,0,0,0,d+1,0)
        assert j4t['M78'][0]==pos(1,0,0,0,0,1,d)
        assert j0t['D5'][1]['minimum_exponent']==j4t['D7'][1]['minimum_exponent']==2
        C=pos(1,0,1,0,0,1,d,0,1)
        self.edge('C terminal decrement',C,'D9',T)
        first=pos(1,0,0,1,d,0,1);third=pos(1,0,0,0,0,1,d,0,1)
        self.edge('C D1 child drop',first,'drop',J0)
        self.edge('C D3 child drop',third,'drop',J4)
        self.edge('context C D1',C,'D1',first)
        self.edge('context C D3',C,'D3',third)
        self.events.append({'mex_arguments':[
            {'source':'T1 odd d>=3','zero_rows':['D1','D3','D6','D7','M34','M67','M78'],
             'remaining_row':'M12 has direct Old R=1 option','mex':1},
            {'source':'J0 odd d>=3','exact_option_values':{'D1':3,'D4':0,'D5':0,'M12':0,'M45':1,'M56':1},'mex':2},
            {'source':'J4 odd d>=3','exact_option_values':{'D1':3,'D6':0,'D7':0,'M12':0,'M67':1,'M78':1},'mex':2}
        ],'scope':'T1,J0 independent of new companion; J4 uses separately accepted L only; no C mex here'})

    def check_central(self):
        global SYMBOL
        Z=pos(1,0,1,0,0,0,d,0,0);T=pos(1,0,1,0,0,0,d,0,1);E2=pos(1,0,1,0,0,0,2)
        zt=self.check_table('central.Z',Z,'Z operation(s)',expected_counts=[12,6,15,6,0],lower=2,residue=0)
        et=self.check_fixed_table('central.E2',E2,'E2 operation(s)',[10,6,15,6])
        tt=self.check_table('central.T',T,'T operation(s)',expected_counts=[13,8,28,8,0],lower=2,residue=0)
        self.contract('R3 even','CRIM4_Q_D4_U1_OBSTRUCTION.md',[
            'R3(c)=(1,0,0,0,c,0)',
            'G(R_3(c))=2\\ (c\\text{ even}),\\quad c\\ge1.}\\tag{2}'
        ])
        self.contract('Bare F','CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md',[
            'F_{d,k}(q)=(d,1^q,0^k,1).',
            'G(F_{d,k}(q))=2\n\\quad(d\\ge3,\\ k\\ge1,\\ q\\ge0,\\ d+k\\text{ odd}).'
        ])
        self.contract('CF restricted prefix','CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',[
            'the new prefixes are (c even >=4,k=1) and (d odd >=5,k=2),\nwith q>=0.',
            'S=S2=(1,1), D=(2,0), R=(3,1), C=(1,1,0,0), and A=S4=(1,1,1,1).',
            'Hence both restricted C-prefix F families are SG 2 for every q>=0.'
        ])
        self.contract('Actual CF2','CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md',[
            '### 3.6 The K base: $(1,1,0,0,2,0,1)$',
            'G(S\\diamond W)=G(D\\diamond W)=G(R\\diamond W)=G(K\\diamond W)=2.',
            'There is a zero option, a one option, and no two option. Thus the last\nidentity of (3.0) follows.'
        ])
        self.contract('Old E-even','CRIM4_Q_O_EVEN_GAP_REPLY.md',[
            'For every even integer c>=4, define',
            'Let `E_c=(1,0,1,0,0,0,c)`.',
            '$$\\boxed{G(E_c)=2.}\\tag{3}$$'
        ])
        self.contract('S-even','CRIM4_Q_O_M67_EVEN_REPLY.md',[
            '$$S_c=(2,0,0,0,c,0,0).$$',
            '$$\\boxed{G(S_c)=1\\quad(c\\ge4\\text{ even}).}\\tag{2}$$'
        ])
        self.contract('Actual S2','CRIM4_Q_O_D8_THREE_ZERO_REPLY.md',[
            '| S2 | (2,0,0,0,2,0,0) | `EENNNNEENNN` | (3,0,4,0) | `EEENNEEEENN` | 1, Four I.4.1 at c=4 |'
        ])
        self.contract('L-odd actual one','CRIM4_Q_D4_CGAP_OBSTRUCTION.md',[
            'Define `L_d=(1,1,0,0,0,d)` for positive odd d.',
            '$$L_1=(1,1,0,0,0,1)\\cong(1,4,1),\\qquad G(L_1)=2.$$',
            '$$\\boxed{G(L_d)=2\\quad(d\\ge1\\text{ odd}).}\\tag{6}$$'
        ])
        self.contract('L-even actual two','CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md',[
            'Put R_c=(2,0,0,0,c) and L_c=(1,1,0,0,0,c).',
            'G(R_c)=2,\\qquad G(L_c)=1\\qquad(c\\ge2\\text{ even}).'
        ])
        self.contract('D-row actual six','CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',[
            'G(2,0,c)=1 for odd c, and 2 for even c>=2.'
        ])
        self.contract('Two-terminal-two actual four','CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md',[
            '### 3.1 G(2,c,2)=2 for even c>=2',
            'and the Interface parity formula. Hence the mex is 2.'
        ])
        # Domain checks keep c=2 boundary inputs separate from c>=4 families.
        self.domain('R3 at c>=2',d,1,0,source_min=2,source_parity=0)
        for label in ['Bare F parameter a=c','CF(c)','Old E-even(c)','S-even(c)']:
            self.domain(label,d,4,0,source_min=4,source_parity=0)
        assert (d.at(4)+1)%2==1
        self.events.append({'Bare_F_instantiation':{'a':'c>=4 even','q':0,'k':1,'a_plus_k':'odd','target':'(c,0,1)'}})
        self.domain('actual L-odd(1)',Aff(0,1),1,1)
        self.domain('actual L-even(2)',Aff(0,2),2,0)
        self.domain('actual D-row(6)',Aff(0,6),2,0)
        self.domain('actual two-terminal-two(4)',Aff(0,4),2,0)
        for label,t,value in [('CF2',pos(1,1,0,0,2,0,1),2),('S2',pos(2,0,0,0,2,0,0),1)]:
            self.events.append({'separate_old_fixed_input':label,'tuple':display(t),'value':value,'parameter':2,'not_an_extension_of_c_ge4_contract':True})
        self.fixed_conjugate(pos(2,0,0,0,2,0,0),pos(3,0,4,0))
        H1=pos(1,0,0,0,0,0,2,0);H2=pos(1,0,1,0,0,0,1,0)
        fixedtargets=[rows for head,rows in self.md_tables if head[0]=='Name' and head[1]=='Complete fixed target'][0]
        for row,source,target in zip(fixedtargets,[H1,H2],[pos(2,0,6),pos(2,4,2)]):
            assert parse_pos(row[1])==source and row[2]==word(source)
            assert parse_pos(row[3])==target and row[4]==word(target)
            self.fixed_conjugate(source,target)
        self.edge('Z exceptional reply',zt['M12'][0],'M12',pos(2,0,0,0,d,0,0),lower=2)
        for op in ['D1','D3','D7','M34','M78']:self.exact_zero(zt[op])
        assert zt['M12'][1]['final']==9 and zt['D7'][1]['minimum_exponent']==1
        self.edge('E2 central reply',et['D7'][0],'M12',pos(1,1,0,0,0,1))
        for op in ['D1','D3','M34','drop']:self.exact_zero(et[op])
        assert et['M12'][0]==pos(1,1,0,0,0,2)
        self.edge('T D1 reply',tt['D1'][0],'drop',pos(1,0,0,0,d,0),lower=2)
        self.edge('T D3 reply, c>=4',tt['D3'][0],'D1',pos(d,0,1),lower=4)
        self.edge('T D3 reply, actual c=2',substitute(tt['D3'][0],2),'drop',H1,lower=2)
        self.edge('T D7 strict induction reply, c>=4',tt['D7'][0],'D7',substitute(T,d-2),lower=4)
        self.edge('T D7 reply, actual c=2',substitute(tt['D7'][0],2),'drop',H2,lower=2)
        assert tt['D9'][0]==Z
        self.edge('T M12 reply; exact CF boundary split',tt['M12'][0],'M23',pos(1,1,0,0,d,0,1),lower=2)
        self.edge('T M34 reply; exact CF boundary split',tt['M34'][0],'M12',pos(1,1,0,0,d,0,1),lower=2)
        self.edge('T M78 reply; exact E boundary split',tt['M78'][0],'drop',pos(1,0,1,0,0,0,d),lower=2)
        self.exact_zero(tt['drop'])
        self.domain('strict T induction target',d-2,2,0,source_min=4,source_parity=0)
        assert (d-2)-(d-4)==Aff(0,2)
        # Specialize every already-generated move at the actual base, without generating another table.
        base_rows=[]
        for ops,t in one_layer(T,2)[1]:
            base=substitute(t,2)
            for op in ops:assert operation(substitute(T,2),op,lower=2)==base
            base_rows.append({'operations':list(ops),'actual_c2_child':display(base)})
        assert len({x['actual_c2_child'] for x in base_rows})==8
        self.events.append({'T_actual_base':{'source':display(substitute(T,2)),'rows':base_rows,
            'certificates':{'D1':'old R3(2)=2 option','D3':'H1=2 option','D7':'H2=2 option','D9':'Z2=1',
                            'M12':'old actual CF2=2 option','M34':'old actual CF2=2 option','M78':'new fixed E2=2 option','drop':'DFA zero'},
            'mex':2,'additional_table_count':0},
            'T_induction':{'rank':'(c-2)/2','target_rank':'(c-4)/2','decrease':1,'step_min_c':4,
                           'minimum_decremented_coordinate':3,'first_step_target':'actual T2','no_T0_call':True}})
        SYMBOL='d'
        C=pos(1,0,1,0,0,1,d,0,1);child6=pos(1,0,1,0,0,0,d,0,1);child7=pos(1,0,1,0,0,1,d-1,0,1)
        self.edge('C D6 context',C,'D6',child6)
        self.edge('C D7 context',C,'D7',child7)
        self.edge('C D6 child reply',child6,'D7',substitute(T,d-1))
        self.edge('C D7 child reply',child7,'D6',substitute(T,d-1))
        self.domain('application T(d-1)',d-1,2,0)
        assert substitute(substitute(T,d-1),3)==substitute(T,2)
        SYMBOL='c'
        self.events.append({'mex_arguments':[
            {'source':'Z even c>=2','zero_rows':['D1','D3','D7','M34','M78'],
             'remaining_row':'M12 has old S=1 option, using separate actual S2 at c=2','mex':1},
            {'source':'actual fixed E2','zero_rows':['D1','D3','M34','drop'],'one_row':'M12',
             'remaining_row':'D7 has old L1=2 option','mex':2},
            {'source':'T even c>=2','zero_row':'drop','one_row':'D9','other_six_rows':'each has certified direct value-two reply, with actual base and strict induction split','mex':2}
        ],'scope':'Three complete mex proofs; fixed E2 is not an even family; T2 is one boundary specialization, not a fourth table'})

    def check_main(self):
        C=pos(1,0,1,0,0,1,d,0,1);A=pos(1,0,1,0,0,1,d,1,1)
        O=pos(1,1,1,0,0,1,d,1,1);B=pos(1,1,1,0,0,1,d-1,1,1);V=pos(1,1,1,0,0,1,d,2)
        ct=self.check_table('main.C',C,'C operation(s)',expected_counts=[14,10,45,10,0])
        self.contract('CF exact restricted prefix','CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',[
            'the new prefixes are (c even >=4,k=1) and (d odd >=5,k=2),\nwith q>=0.',
            'S=S2=(1,1), D=(2,0), R=(3,1), C=(1,1,0,0), and A=S4=(1,1,1,1).',
            'Hence both restricted C-prefix F families are SG 2 for every q>=0.'
        ])
        companions={
            'short':[('K(d)',pos(1,0,1,0,0,1,d),2,3,1)],
            'central':[('T(c)',pos(1,0,1,0,0,0,d,0,1),2,2,0)],
            'right':[('P(c)',pos(1,0,1,0,d,0,1),2,4,0)],
            'terminal':[('T1(d)',pos(1,0,1,0,0,1,d,0,0),1,3,1),
                        ('J0(d)',pos(1,0,0,1,d,0),2,3,1),
                        ('J4(d)',pos(1,0,0,0,0,1,d,0),2,3,1)],
        }
        companion_rows=[]
        for scope,claims in companions.items():
            name,expected=PROOFS[scope]
            raw=(Path(self.args.proof_dir)/name).read_bytes();digest=hashlib.sha256(raw).hexdigest()
            assert digest==expected # Before reading companion mathematics.
            source=raw.decode()
            assert name in self.proof and expected in self.proof
            claimsout=[]
            for label,t,value,lower,parity in claims:
                tuple_text=display(t)
                # A c-domain companion writes c where the review's generic affine variable is d.
                if scope in ['central','right']:tuple_text=tuple_text.replace('d','c')
                assert tuple_text in source,(name,label,tuple_text)
                claimsout.append({'name':label,'full_tuple':tuple_text,'value':value,'minimum_parameter':lower,'residue_mod2':parity})
            companion_rows.append({'name':name,'sha256':digest,'claims':claimsout,'separately_reviewed_in_this_assignment':True})
        self.events.append({'direct_companions':companion_rows,'dependency_edges':[
            ['old inputs','short.L'],['short.L','short.K'],['short.L','terminal.J4'],
            ['old inputs','terminal.T1'],['old inputs','terminal.J0'],
            ['old inputs','central.Z'],['old inputs','central.E2'],['central.Z/E2/fixed inputs','central.T'],
            ['old inputs','right.N/T'],['right.N/T','right.P'],
            ['short.K/central.T/right.P/terminal.T1/J0/J4/old CF','main.C'],['main.C','A!=2']],
            'not_a_dependency':'separate D3 candidate obstruction','no_C_or_O_recursion_in_C_proof':True})
        J0=pos(1,0,0,1,d,0);J4=pos(1,0,0,0,0,1,d,0)
        T=pos(1,0,1,0,0,0,d,0,1);P=pos(1,0,1,0,d,0,1);K=pos(1,0,1,0,0,1,d)
        CF=pos(1,1,0,0,d+1,0,1)
        self.edge('C D1 reply',ct['D1'][0],'drop',J0)
        self.edge('C D3 reply',ct['D3'][0],'drop',J4)
        self.edge('C D6 reply',ct['D6'][0],'D7',substitute(T,d-1))
        self.edge('C D7 reply',ct['D7'][0],'D6',substitute(T,d-1))
        assert ct['D9'][0]==pos(1,0,1,0,0,1,d,0,0)
        self.edge('C M12 reply',ct['M12'][0],'M56',CF)
        self.edge('C M34 reply',ct['M34'][0],'M56',substitute(P,d+1))
        self.edge('C M67 reply',ct['M67'][0],'M12',CF)
        self.edge('C M78 reply',ct['M78'][0],'drop',K)
        self.exact_zero(ct['drop'])
        assert sum(x['P'] for x in self.results[0]['profiles'])==1
        self.domain('unchanged odd d in K/T1/J0/J4',d,3,1)
        self.domain('T(d-1)',d-1,2,0)
        self.domain('P(d+1) and CF(d+1)',d+1,4,0)
        self.events.append({'actual_least_calls':{'K/T1/J0/J4':3,'T':2,'P/CF':4},'T2_companion_has_real_independent_base':True})
        self.edge('context O D2',O,'D2',A)
        self.edge('context A D8',A,'D8',C)
        self.edge('context old central B D7',B,'D7',substitute(O,d-2))
        assert C!=B and C[1]==Aff(0,0) and B[1]==Aff(0,1)
        # Verify inherited scope at the fixed pin, without executing or regenerating old proofs.
        self.contract('current Q residual and original-parent ledger','CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md',[
            '### 35.3 Two noncentral residuals and the retained central condition',
            'Exactly two universal noncentral O exclusions remain:',
            '| D2 | (1,0,1,0,0,1,d,1,1) |',
            '| M89 | (1,1,1,0,0,1,d,2) |',
            '$$G(O_d)=2\\iff G(C_d)\\ne2,\\quad\nG(1,0,1,0,0,1,d,1,1)\\ne2,\\quad\nG(1,1,1,0,0,1,d,2)\\ne2.$$',
            'The original parent X_d(6,2) remains 13/18 closed for odd d>=5,\nwith D3,D4,D5,M23,M45 open. At d=3 original D7 is also open,\nso it remains 12/18.'
        ])
        self.contract('old actual O1 and conditional central reduction','CRIM4_Q_D4_O_TWO_REDUCTION.md',[
            '$$O_1=(1,1,1,0,0,1,1,1,1).$$',
            '$$\\boxed{G(O_1)=2.}\\tag{4}$$',
            '$$C_d=(1,1,1,0,0,1,d-1,1,1)\n\\xrightarrow{D7}(1,1,1,0,0,1,d-2,1,1)=O_{d-2}.\\tag{5}$$',
            '$$\\boxed{G(C_3)\\ne2.}\\tag{6}$$',
            '$$G(O_{d-2})=2\\quad\\Longrightarrow\\quad G(C_d)\\ne2.\\tag{7}$$',
            'This establishes the equivalence (8), not either side of it.'
        ])
        self.contract('old original-parent scope','CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md',[
            '13/18 for odd d>=5 with D3,D4,D5,M23,M45 open; d=3 also\nkeeps original D7 open, hence 12/18.'
        ])
        self.fixed_conjugate(substitute(O,1),pos(1,1,1,1,3,1,1))
        assert operation(O,'M89')==V and operation(O,'D7')==B
        old_unsettled={A,B,V};newly_closed={A};remaining=old_unsettled-newly_closed
        assert remaining=={B,V}
        self.domain('inherited O induction target',d-2,1,1)
        assert substitute(operation(B,'D7'),3)==substitute(O,1)
        assert (d-1)-(d-3)==Aff(0,2)
        assert 'G(O_d)=2\\iff\n\\bigl(G(B_d)\\ne2\\ \\text{and}\\ G(V_d)\\ne2\\bigr)' in self.proof
        assert '\\bigl[\\forall d\\ge3\\text{ odd},\\ G(O_d)=2\\bigr]' in self.proof
        assert '\\bigl[\\forall d\\ge3\\text{ odd},\\ G(V_d)\\ne2\\bigr]' in self.proof
        self.events.append({'inherited_scope_reduction':{'old_unknown_full_tuples':sorted(map(display,old_unsettled)),
            'newly_closed_full_tuple':display(A),'remaining_pointwise':sorted(map(display,remaining)),
            'new_C_distinct_from_old_B_coordinate_2':[0,1],
            'pointwise_general_condition_count':2,'pointwise_d3_condition_count':1,
            'universal_noncentral_remaining':{'operation':'M89','tuple':display(V),'still_unproved':True},
            'global_equivalence':{'forward':'V is an O option','reverse_assumption':'all odd d>=3 V_d!=2',
                'actual_base':display(substitute(O,1)),'base_value':2,'rank':'(d-1)/2','target_rank':'(d-3)/2',
                'strict_drop':1,'central_reply_minimum_decremented_coordinate':2,'proves_neither_side':True},
            'original_parent':{'odd_d_ge5':{'closed':13,'total':18,'open':['D3','D4','D5','M23','M45']},
                               'd3':{'closed':12,'total':18,'open':['D3','D4','D5','D7','M23','M45']}}}})
        self.events.append({'mex_arguments':[{'source':'C odd d>=3','zero_row':'drop','one_row':'D9',
            'other_eight_rows':'have the separately checked direct value-two replies','mex':2}],
            'consequence':'A has D8 to C=2, so A!=2, closing exactly O-local D2'})
        # Isolate the only observed manuscript defect; it is a non-premise naming cross-reference.
        if 'its J4 ending in 2 is not the J4' in self.proof:
            other_name,other_hash=PROOFS['left'];raw=(Path(self.args.proof_dir)/other_name).read_bytes()
            assert hashlib.sha256(raw).hexdigest()==other_hash
            other=raw.decode();assert 'J_d=(1,0,0,0,0,1,d,2)' in other and 'J4' not in other
            self.events.append({'finding':{'severity':'P2','location':'Section 1, non-premise cross-reference',
                'exact_claim':'its J4 ending in 2 is not the J4 ending in 0 used here',
                'observed_source_name':'The cited D3 manuscript defines J_d, not J4',
                'effect':'No mathematical dependency or tuple is changed; advisory naming correction only'}})
        else:
            assert 'its J_d=(1,0,0,0,0,1,d,2) is not the J4' in self.proof
            self.events.append({'resolved_P2':'non-premise D3 cross-reference now uses its actual J_d symbol and full tuple'})

    def finish(self):
        getattr(self,'check_'+self.args.scope)()
        counts={k:sum(r.get(k,0) for r in self.results) for k in ['raw_operations','rows','affine_pairs','fixed_pairs','EE_profiles','fixed_words']}
        result={'pin':PIN,'proof_identity':self.proof_identity,'source_ledger':self.ledger,'literal_DFA':{'transitions':self.trans,'accepting':sorted(self.accept)},
                'contracts':self.contracts,'tables':self.results,'specified_edges_and_context':self.edges,'domain_base_mex_checks':self.events,
                'proof_object_counts':{'complete_tables':len(self.results),**counts},
                'review_scope':'literal affine one-layer tables, full-domain collisions, actual profiles, named edges, exact old contracts, and proof logic'}
        (self.out/'independent_observations.json').write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps({'scope':self.args.scope,'counts':counts,'specified_edges_plus_context':len(self.edges),'contract_count':len(self.contracts),
                          'result':'all independently implemented assertions passed'}))

def main():
    global SYMBOL
    p=argparse.ArgumentParser();p.add_argument('--repo',required=True);p.add_argument('--proof-dir',required=True)
    p.add_argument('--output-dir',required=True);p.add_argument('--scope',choices=PROOFS,required=True)
    a=p.parse_args()
    if a.scope in ['right','central']:SYMBOL='c'
    Review(a).finish()

if __name__=='__main__':main()
