"""Reviewer transcription of exact, human-read, pinned mathematical contracts."""
from review_core import position, subst, domain, fmt

FOUR='CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md'
CLOSURE='CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md'
CGAP='CRIM4_Q_D4_CGAP_OBSTRUCTION.md'
SIX='CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md'
POSITIVE='CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md'
TERMINAL='CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md'
OLD_EVEN='CRIM4_Q_O_EVEN_GAP_REPLY.md'
OLD_M67='CRIM4_Q_O_M67_EVEN_REPLY.md'

# (tuple, exact value, minimum, parity, accepted source, source location)
FAMILIES={
 'Crect':('(1,1,0,0,x,0)',2,3,1,FOUR,'Part I Section 6'),
 'Kold':('(2,0,0,0,x,0)',2,3,1,CGAP,'Section 4 equation (7)'),
 'CF':('(1,1,0,0,x,0,1)',2,4,0,FOUR,'Part I Section 7, restricted c even >=4, q=0 k=1'),
 'Wold':('(3,0,x,0,1)',2,3,1,FOUR,'Part I Section 4.3'),
 'Wj':('(2,1,0,0,x,1)',1,3,1,SIX,'Section 4.2 equation (4)'),
 'BareF':('(x,0,1)',2,4,0,POSITIVE,'Theorem 4, d>=3 k=1 q=0 d+k odd'),
 'OldS':('(2,0,0,0,x,0,0)',1,4,0,OLD_M67,'Section 2 equation (2)'),
 'OldF':('(2,0,0,x,0)',2,4,0,OLD_EVEN,'Section 2.3 equation (5), global c even >=4'),
 'OldA':('(2,0,0,0,x+1)',2,3,1,TERMINAL,'Section 2 equation (2), odd index x>=3'),
 'RectangleHelper':('(2,x,0)',2,2,0,FOUR,'Part I Section 4.2'),
 'ZeroGapHelper':('(1,0,x,0)',2,2,0,FOUR,'Part III Section 2'),
 'TerminalZeroHelper':('(3,0,x,0)',1,2,0,FOUR,'Part I Section 4.1'),
 'Bold':('(3,0,0,0,x,1)',1,3,1,TERMINAL,'Section 4 equation (4)'),
}
FIXED={
 'CF2':('(1,1,0,0,2,0,1)',2,CLOSURE,'Section 3.6, fourth identity of (3.0)'),
 'ActualGapBase':('(1,0,0,0,2,0)',2,CLOSURE,'Section 3.5 equation (3.1)'),
 'ActualDPrefixBase':('(2,0,2,0,1)',2,CLOSURE,'Section 3.2'),
}

def use(name,target,argument,minimum,expected_value):
    template,value,least,parity,source,location=FAMILIES[name]
    assert value==expected_value
    assert subst(position(template),argument)==target,(name,fmt(target),template,argument)
    checked=domain(argument,minimum,least,parity)
    return {'contract':name,'source':source,'location':location,'template':template,
            'value':value,'actual_target':fmt(target),**checked}

def fixed(name,target,expected_value):
    template,value,source,location=FIXED[name]
    assert value==expected_value and position(template)==target,(name,fmt(target),template)
    return {'contract':name,'source':source,'location':location,'actual_target':fmt(target),'value':value}

def ledger():
    return {'families':{name:{'tuple':row[0],'value':row[1],'minimum':row[2],'parity':row[3],
                              'source':row[4],'location':row[5]} for name,row in FAMILIES.items()},
            'fixed':{name:{'tuple':row[0],'value':row[1],'source':row[2],'location':row[3]}
                     for name,row in FIXED.items()},
            'protected_terminal_one':{'source':POSITIVE,'location':'Corollary 1.1',
               'hypotheses':['canonical','odd word length','begins EEE','ends NNN'],'value':1},
            'status':'Old accepted premises, not freshly reproved by this checker; exact text independently read.'}
