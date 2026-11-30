# Author contribution: a short even reply for the M34 interface

Fixed accepted input: `9b1535a18da79a7b65d1c0bd6d3033e035957f87`.
This is a drafting contribution, not an independent review.

Let Eshort_c=(3,1,1,c), for every even c>=2. Its complete one-step
table has eight different children:

| Move | Child | Exclusion of value one |
|---|---|---|
| D1 | (2,1,1,c) | P |
| D2 | (3,0,1,c) | P |
| D3 | (3,1,0,c) | P |
| D4 | (3,1,1,c-1) | P |
| M12 | (4,1,c) | P |
| M23 | (3,2,c) | P |
| M34 | (3,1,c+1) | D3 reaches (3,1,c)=1 by Four Part III.4, even c>=2 |
| drop | (3,1,1) | D3 reaches (3,1,0)=Y_3(1)=1 by Old Lemma 2 |

For the first, second, third, fifth and sixth children, the prefix
before E^c reaches DFA state 5. At the exact seed c=2, EE fixes 5;
the final N reaches accepting state 2. This identity holds for
c=2+2k. For the fourth child, the prefix reaches state 8; the
exponent c-1=1+2k starts with E taking 8 to 5, EE fixes 5, and
the final N again reaches 2. The c=2 endpoint is included directly.

All four coordinates of the parent are positive, so four decrements,
three merges and final deletion exhaust the operations. The four
length-four children differ by their first coordinate, by the
locations of the zero, or by having no zero. The length-three
children differ by initial 4, second coordinate 2, or the last
coordinate c+1 versus 1. Their only possible last-coordinate
collision would require c=0, outside the domain. Thus all eight
remain distinct throughout the entire even domain.

Both remaining children have a literal SG-1 option. They therefore
avoid SG 1; six P children supply zero. The complete mex gives
G(Eshort_c)=1 for every even c>=2. This is direct, with no new
induction or use of an M34/A-interface value.

The required interface child Y_c=(1,2,1,1,c), even c>=4, has the
single legal reply M12 to Eshort_c. Hence G(Y_c)!=1 on the required
domain. All source calls stay in their exact stated domains.

The new script constructs only this named parent's complete one-step
table and applies the two prescribed replies and the single Y edge.
It reads accepted DFA literals through AST and never runs old code,
evaluates SG, expands a game tree or samples parameter values.
Execution records, when produced, are author provenance only.
