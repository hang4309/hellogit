#!/usr/bin/env python3
import pathlib
ROOT=pathlib.Path(__file__).resolve().parent
ranges={
 'CRIM4_Q_FOUR_LEFT_BASE_D3.md':[(1,66),(100,111)],
 'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md':[(174,187)],
 'CRIM4_Q_D4_O_TERMINAL_REPLY.md':[(1,32)],
 'CRIM4_Q_ORIGINAL_D4_REDUCTION.md':[(7,14),(321,331)],
}
for name,parts in ranges.items():
    lines=(ROOT/'inputs'/name).read_text().splitlines()
    for start,end in parts:
        print('\nSOURCE',name,'LINES',start,end)
        for n in range(start-1,min(end,len(lines))):print(f'{n+1}: {lines[n]}')
