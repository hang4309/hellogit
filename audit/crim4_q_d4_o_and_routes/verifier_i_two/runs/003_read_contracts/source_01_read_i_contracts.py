#!/usr/bin/env python3
import pathlib
ROOT=pathlib.Path(__file__).resolve().parent
ranges={
 'CRIM4_COMPOSITION_GAME.md':[(6,47)],
 'CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md':[(12,35)],
 'CRIM4_Q_D4_U2_OBSTRUCTION.md':[(15,36)],
 'CRIM4_Q_SECOND_ZERO_LAST_REPLY.md':[(1,23),(112,157)],
 'CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md':[(302,344)],
 'CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md':[(14,32)],
 'CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md':[(14,38),(460,498),(580,605)],
 'CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md':[(1,27)],
 'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':[(309,357)],
 'CRIM4_Q_SIX_LEFT_EVEN_BASE.md':[(1,19)],
}
for name,parts in ranges.items():
    lines=(ROOT/'inputs'/name).read_text().splitlines()
    for start,end in parts:
        print('\nSOURCE',name,'LINES',start,end)
        for n in range(start-1,min(end,len(lines))):print(f'{n+1}: {lines[n]}')
