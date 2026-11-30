#!/usr/bin/env python3
import pathlib
ROOT=pathlib.Path(__file__).resolve().parent
ranges={
 'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':[(1,28),(165,223)],
 'CRIM4_Q_FIRST_ZERO_LAST_REPLY.md':[(1,76),(160,190)],
 'CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md':[(1,77),(118,134)],
 'CRIM4_Q_D4_TERMINAL_SUPPORTS.md':[(1,44),(67,94)],
 'CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md':[(71,84),(160,189)],
 'CRIM4_Q_D4_U2_OBSTRUCTION.md':[(187,216)],
}
for filename,parts in ranges.items():
    lines=(ROOT/'inputs'/filename).read_text().splitlines()
    for start,end in parts:
        print('\nSOURCE',filename,'LINES',start,end)
        for n in range(start-1,min(end,len(lines))): print(f'{n+1}: {lines[n]}')
