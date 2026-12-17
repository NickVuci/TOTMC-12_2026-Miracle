# Miracle chord counts and Keenan's 2001 sets

**Areas:** harmony, scale theory, history.

**Questions:** How many 7-limit tetrads and 11-limit hexads fit in Blackjack, Canasta and Miracle[41]? Is Erlich's 2001 claim that the 31-note scale has "more 7-limit tetrads than notes" right? How do the sets in Keenan's message of April 29, 2001 sit on the generator chain?

## Method

Map primes to generator steps with the 11-limit Miracle mapping and a pure-octave period: 3 = +6, 5 = −7, 7 = −2, 9 = +12, 11 = +15. Take the generator as 7 steps of 72-EDO. A chord fits a run of consecutive generators wherever all its offsets land in the run. Convert Keenan's 72-EDO degrees to generator steps by multiplying by the inverse of 7 modulo 72.

Run `python3 count_chords.py` in this directory.

## Findings

| Scale | Notes | 4:5:6:7 tetrads (otonal + utonal) | 4:5:6:7:9:11 hexads (otonal + utonal) |
|---|---|---|---|
| Blackjack, Miracle[21] | 21 | 8 + 8 | 0 + 0 |
| Canasta, Miracle[31] | 31 | 18 + 18 | 9 + 9 |
| Miracle[41] | 41 | 28 + 28 | 19 + 19 |
| Keenan's 19-note set, April 29, 2001 | 19 | 6 + 6 | 1 + 1 |

- Erlich's claim holds for Canasta (36 tetrads, 31 notes) and not for Blackjack (16 tetrads, 21 notes).
- Keenan's 31-note "periodicity block" ([msg 21805](https://yahootuninggroupsultimatebackup.github.io/tuning/topicId_21636.html)) is exactly the generator chain −15 to +15.
- His 19-note set lies inside that chain but inside no 21-note chain, so it is not a Blackjack subset. Compare the [Blackjack 19 study](../blackjack-19/README.md).

## Limitations

These counts use one mapping and count only chords whose notes all sit in the scale. They do not count other voicings, essentially tempered chords or chords that need the 13-limit. The [wiki's chord catalogue](https://en.xen.wiki/w/Miracle/Chords) is the baseline for those and has not been checked here. Update 2026-12-16: the catalogue's counts, including essentially tempered chords, are reproduced in the [Miracle structure study](../miracle-structure/README.md).

## Sources

S10, S17, S20 and S28 in the [source register](../../sources/README.md). Basket entries XB-20261215-11 and XB-20261215-16.
