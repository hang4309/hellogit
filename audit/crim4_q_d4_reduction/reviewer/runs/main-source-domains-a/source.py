"""Display only fixed accepted theorem text relevant to the main proof."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent/"accepted_main"
GROUPS={
"a":[
 ("CRIM4_Q_SIX_LEFT_D4_ODD_B.md",[(1,37),(187,210)]),
 ("CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md",[(1,39),(207,232)]),
 ("CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md",[(136,181),(226,268)]),
 ("CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md",[(329,366)]),
 ("CRIM4_Q_TERMINAL_TWO_SUPPORT.md",[(73,132)]),
 ("CRIM4_Q_SECOND_ZERO_LAST_REPLY.md",[(1,24),(52,89),(112,158)]),
 ("CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md",[(232,279),(324,358)]),
],
"b":[
 ("CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md",[(1,35)]),
 ("CRIM4_Q_SIX_LEFT_V2_ZERO_REPLY_OBSTRUCTION.md",[(1,24),(77,100)]),
 ("CRIM4_Q_SIX_LEFT_EVEN_ROW.md",[(47,101)]),
 ("CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md",[(1,42),(207,228)]),
 ("CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md",[(1,32),(299,347),(458,473)]),
 ("CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md",[(67,125)]),
 ("CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md",[(1,34)]),
 ("CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md",[(1,121)]),
]}
for name,ranges in GROUPS[sys.argv[1]]:
    lines=(ROOT/name).read_text().splitlines()
    print("SOURCE",name)
    for start,end in ranges:
        for number in range(start,end):
            print(f"{number}: {lines[number-1]}")
