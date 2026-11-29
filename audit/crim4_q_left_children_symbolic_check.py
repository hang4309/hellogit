#!/usr/bin/env python3
"""Symbolic one-step/DFA checks for the final two Q continuation notes.

No SG evaluation, recursive game traversal, or parameter sweep is used.
The already-reviewed portable checker supplies only its symbolic move and
DFA primitives; its run/main functions are not invoked.
"""
from pathlib import Path
from hashlib import sha256
import argparse
import importlib.util
import json
import sys


CORE='audit/crim4_q_boundary_replies_symbolic_check.py'
EXPECTED={
    CORE:'e324d768b79d5f6503e26b931bd53a36f5e66f1d383f2257d84ff92e78a09803',
    'research/CRIM4_Q_FIRST_LEFT_MERGE.md':'8b5e83a54f9a343a70f56cdedcabc22eb7d27a097023e1c886658c52ea764617',
    'research/CRIM4_Q_LEFT_ZERO_BOUNDARY.md':'1bbc1afc79d0ce1acc5e6e6691e2c081e5d17b44677a9890f1676b67018f14d6',
    'research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md':'39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126',
    'research/CRIM4_Q_TERMINAL_TWO_SUPPORT.md':'63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f',
}


def run(repo):
    result={'hashes':[],'option_sets':[],'protected_families':[],
            'one_step_replies':[],'uniform_dfa':[],'prefix_states':[],
            'explicit_boundary_counts':[],'remaining_child_partition':[]}
    for rel,expected in EXPECTED.items():
        actual=sha256((repo/rel).read_bytes()).hexdigest()
        assert actual==expected,(rel,actual,expected)
        result['hashes'].append({'path':rel,'sha256':actual})
    spec=importlib.util.spec_from_file_location('q_checked_symbolic_primitives',repo/CORE)
    core=importlib.util.module_from_spec(spec)
    sys.modules[spec.name]=core
    spec.loader.exec_module(core)
    c,d=core.c,core.d
    options,moves,dfa,word,display=core.options,core.moves,core.dfa,core.word,core.display

    main=(2,1,1,d,1,1)
    ctwo=(1,1,0,0,d,2)
    z=(1,1,1,0,d,1,1)
    listed_sets=[
        ('Internal 4 twelve children',main,[(1,1,1,d,1,1),(2,0,1,d,1,1),(2,1,0,d,1,1),(2,1,1,d-1,1,1),(2,1,1,d,0,1),(2,1,1,d,1,0),(3,1,d,1,1),(2,2,d,1,1),(2,1,d+1,1,1),(2,1,1,d+1,1),(2,1,1,d,2),(2,1,1,d,1)]),
        ('Both notes C-prefix complete mex',ctwo,[(1,0,0,d,2),(1,0,0,0,d,2),(2,0,0,d,2),(1,1,0,d,2),(1,1,0,0,d-1,2),(1,1,0,0,d,1),(1,1,0,0,d+2),(1,1,0,0,d)]),
        ('Zero 2 T_d',(3,0,d,1),[(2,0,d,1),(3,0,d-1,1),(3,0,d,0),(3,d,1),(3,0,d+1),(3,0,d)]),
        ('Zero 3 M_d',(1,2,0,d,1),[(2,0,d,1),(1,1,0,d,1),(1,2,0,d-1,1),(1,2,0,d,0),(3,0,d,1),(1,2,d,1),(1,2,0,d+1),(1,2,0,d)]),
        ('Zero 6 Z_d',z,[(1,1,0,d,1,1),(1,0,1,0,d,1,1),(1,1,0,0,d,1,1),(1,1,1,0,d-1,1,1),(1,1,1,0,d,0,1),(1,1,1,0,d,1,0),(2,1,0,d,1,1),(1,2,0,d,1,1),(1,1,1,d,1,1),(1,1,1,0,d+1,1),(1,1,1,0,d,2),(1,1,1,0,d,1)]),
    ]
    for label,parent,expected in listed_sets:
        actual=options(parent)
        assert actual==set(expected),(label,actual-set(expected),set(expected)-actual)
        result['option_sets'].append({'label':label,'parent':display(parent),'count':len(actual),'children':sorted(display(x) for x in actual)})

    def length(p):
        return sum(p)+len(p)

    def parity(x):
        return (({'c':0,'d':1}[x.name]+x.offset) if isinstance(x,core.Affine) else x)%2

    def difference(a,b):
        if isinstance(a,core.Affine) and isinstance(b,core.Affine):
            assert a.name==b.name
            return a.offset-b.offset
        assert isinstance(a,int) and isinstance(b,int)
        return a-b

    def minimum(x):
        return core.LOWER_BOUNDS[x.name]+x.offset if isinstance(x,core.Affine) else x

    guarded=[
        ('Internal B1 Y',(2,1,0,d,1,0),{(1,1,0,d,1,0),(2,1,0,d,1)}),
        ('Internal B2 Y',(2,2,d,1,0),{(1,2,d,1,0),(2,2,d,1)}),
        ('Internal A double zero',(2,1,1,d,0,0),{(1,1,1,d,0,0)}),
        ('Internal L_d',(2,1,d,0,0),{(1,1,d,0,0)}),
        ('Internal even A terminal zero',(2,1,1,c,0),{(1,1,1,c,0),(2,1,1,c)}),
        ('Zero T auxiliary',(3,d,0),{(3,d)}),
    ]
    for label,parent,exceptions in guarded:
        actual=options(parent)
        assert exceptions<=actual
        assert parity(length(parent))==1 and minimum(parent[0])>=2 and parent[-1]==0
        observations=[]
        for child in actual:
            assert difference(length(parent),length(child))==1,(label,'trimming mismatch',parent,child)
            protected=child not in exceptions
            if protected:
                assert minimum(child[0])>=2 and child[-1]==0 and parity(length(child))==0,(label,child)
            observations.append({'child':display(child),'protected_even':protected})
        assert actual-exceptions
        result['protected_families'].append({'label':label,'parent':display(parent),'word_length':str(length(parent)),
                                            'exceptions':sorted(display(x) for x in exceptions),'children':sorted(observations,key=lambda x:x['child'])})

    replies=[
        ('Internal B1 first E',(1,1,0,d,1,0),(1,1,d,1,0)),
        ('Internal B2 first E',(1,2,d,1,0),(1,1,d,1,0)),
        ('Internal B1 zero',(2,1,0,d,1,1),(2,1,0,d,1)),
        ('Internal B1 one',(2,1,0,d,1,1),(2,1,0,d,1,0)),
        ('Internal B2 zero',(2,2,d,1,1),(2,2,d,1)),
        ('Internal B2 one',(2,2,d,1,1),(2,2,d,1,0)),
        ('Internal J to L',(1,1,1,d,0,0),(2,1,d,0,0)),
        ('Internal A double-zero zero',(2,1,1,d,0,0),(2,1,1,d,0)),
        ('Internal A zero-one zero',(2,1,1,d,0,1),(2,1,1,d,0)),
        ('Internal A zero-one one',(2,1,1,d,0,1),(2,1,1,d,0,0)),
        ('Internal even exceptional zero',(1,1,1,c,0),(1,1,c,0)),
        ('Internal even exceptional one',(1,1,1,c,0),(2,1,c,0)),
        ('Internal even exceptional two',(1,1,1,c,0),(1,1,c+1,0)),
        ('Internal even A-one zero',(2,1,1,c,1),(2,1,1,c)),
        ('Internal even A-one one',(2,1,1,c,1),(2,1,1,c,0)),
        ('Internal even A-one additional two',(2,1,1,c,1),(1,1,1,c,1)),
        ('Internal shorter odd exclusion',(2,1,1,d,1),(1,1,1,d,1)),
        ('Internal R zero',(3,1,d,1,1),(3,1,d,1)),
        ('Internal R one',(3,1,d,1,1),(3,1,d,1,0)),
        ('Internal assigned move',(1,1,1,1,d,1,1),main),
        ('C prefix E1',(1,0,0,d,2),(d,2)),
        ('C prefix E2',(1,0,0,0,d,2),(d,2)),
        ('C prefix N1',(2,0,0,d,2),(2,0,d,2)),
        ('C prefix N2',(1,1,0,d,2),(2,0,d,2)),
        ('C prefix N3/N4',(1,1,0,d,2),(1,1,d,2)),
        ('Internal C failed route',(1,1,0,0,d,1,1),ctwo),
        ('Internal even route a',(1,0,1,1,c,1),(1,1,1,c,1)),
        ('Internal even route b',(1,1,1,0,c,1),(1,1,1,c,1)),
        ('Internal even route c',(2,1,1,c,1),(1,1,1,c,1)),
        ('Internal even route d',(1,1,2,c,1),(1,1,1,c,1)),
        ('Zero T exceptional reply',(3,d,1),(3,d,0)),
        ('Zero M reply a',(1,1,0,d,1),(1,0,d,1)),
        ('Zero M reply b',(1,2,0,d-1,1),(3,0,d-1,1)),
        ('Zero M reply c',(1,2,d,1),(2,d,1)),
        ('Zero M reply d',(1,2,0,d+1),(2,0,d+1)),
        ('Zero K zero',(1,1,1,0,d,1),(1,1,1,0,d,0)),
        ('Zero K one',(1,1,1,0,d,1),(1,1,1,d,1)),
        ('Zero K two',(1,1,1,0,d,1),(1,2,0,d,1)),
        ('Zero failed deletion',z,(1,1,1,0,d,1)),
        ('Zero boundary C reply',(1,1,0,0,d,1,1),ctwo),
        ('Zero boundary M reply',(1,2,0,d,1,1),(1,2,0,d,1)),
        ('Zero boundary even E reply',(1,1,1,0,d+1,1),(1,1,1,d+1,1)),
        ('Zero boundary left decrement reply',(1,1,1,0,d,2),ctwo),
    ]
    for label,parent,child in replies:
        evidence=[(kind,index) for kind,index,target in moves(parent) if target==child]
        assert evidence,(label,parent,child)
        result['one_step_replies'].append({'label':label,'parent':display(parent),'child':display(child),'moves':evidence})

    dfa_positions=[
        ('B1 final-N exception',(2,1,0,d,1),2),('B2 final-N exception',(2,2,d,1),2),
        ('J_d explicitly rejecting',(1,1,1,d,0,0),9),('L first-E exception',(1,1,d,0,0),2),
        ('Even A row',(2,1,1,c),2),('Main first child',(1,1,1,d,1,1),14),
        ('Main second child',(2,0,1,d,1,1),2),('Main central decrement',(2,1,1,d-1,1,1),2),
        ('Main left interface',(2,1,d+1,1,1),2),('Main terminal two',(2,1,1,d,2),2),
        ('Main final decrement',(2,1,1,d,1,0),2),('R zero witness',(3,1,d,1),2),
        ('C suffix first decrement',(1,1,0,0,d-1,2),2),('C suffix last decrement',(1,1,0,0,d,1),2),
        ('Zero T first child',(2,0,d,1),2),('Zero T protected child',(3,0,d,0),2),
        ('Zero T even row',(3,0,d+1),2),('Zero T last-N exception',(3,d),2),
        ('Zero M final child',(1,2,0,d),14),('Zero K zero witness',(1,1,1,0,d,0),2),
        ('Zero Z central decrement',(1,1,1,0,d-1,1,1),2),('Zero Z final decrement',(1,1,1,0,d,1,0),2),
    ]
    for label,p,expected in dfa_positions:
        indices=[i for i,x in enumerate(p) if isinstance(x,core.Affine)]
        assert len(indices)==1
        i=indices[0]
        variable=p[i]
        prefix=word(p[:i])
        initial=minimum(variable)
        entry=dfa('E'*initial,dfa(prefix))
        assert dfa('EE',entry)==entry,(label,'no EE loop')
        suffix='N'+word(p[i+1:])
        final=dfa(suffix,entry)
        assert final==expected,(label,final,expected)
        result['uniform_dfa'].append({'label':label,'position':display(p),'prefix':prefix,'prefix_state':dfa(prefix),
                                      'minimum_run':initial,'EE_loop_state':entry,'suffix':suffix,'final_state':final,'accepting':final in core.ACCEPTING})
    for prefix,expected in [('EENENN',2),('EENEEN',2),('EENENEN',5),('EENNEN',8),('EENEN',5),('ENENEN',3),('ENENENN',7),('ENEENN',9)]:
        actual=dfa(prefix)
        assert actual==expected,(prefix,actual,expected)
        result['prefix_states'].append({'word':prefix,'state':actual})
    assert [dfa('N'*n,11) for n in (0,1,2,3)]==[11,14,12,9]
    assert dfa('ENEN',2)==2
    assert [8,dfa('N',8),dfa('NEN',8),dfa('NENN',8)]==[8,5,5,2]

    def at_boundary(p):
        return tuple(minimum(x) for x in p)
    for label,parent in [('Internal explicit d=3 noncollision',main),('Zero explicit d=3 noncollision',z)]:
        fixed=at_boundary(parent)
        actual=options(fixed)
        assert len(actual)==12
        result['explicit_boundary_counts'].append({'label':label,'parent':fixed,'count':len(actual),'children':sorted(actual)})
    unresolved={(1,1,0,d,1,1),(1,0,1,0,d,1,1),(1,1,1,0,d,0,1),(2,1,0,d,1,1)}
    known={
        (1,1,0,0,d,1,1):'has C-prefix value-2 reply',
        (1,1,1,0,d-1,1,1):'P by DFA',
        (1,1,1,0,d,1,0):'P by DFA',
        (1,2,0,d,1,1):'has M_d value-2 reply',
        (1,1,1,d,1,1):'odd-spike P',
        (1,1,1,0,d+1,1):'has even E value-2 reply',
        (1,1,1,0,d,2):'has C-prefix value-2 reply',
        (1,1,1,0,d,1):'K_d has explicit 0,1,2 witnesses',
    }
    assert len(unresolved)==4 and len(known)==8 and not(unresolved & known.keys())
    assert unresolved | known.keys()==options(z)
    result['remaining_child_partition'].append({'parent':display(z),'unresolved':sorted(display(p) for p in unresolved),
                                                'outside_four':[{'child':display(p),'proof_role':reason} for p,reason in known.items()]})
    result['counts']={key:len(value) for key,value in result.items()}
    result['scope']='Symbolic one-step transcriptions, protected-word classification, finite DFA identities, and two expressly stated d=3 collision checks only. No SG values are evaluated; no parameter sweep or recursive game traversal.'
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo',type=Path,default=Path.cwd())
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    result=run(args.repo.resolve())
    if args.output:
        args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'result':'All stated symbolic checks matched.','counts':result['counts'],'scope':result['scope']},ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()
