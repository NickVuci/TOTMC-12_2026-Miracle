# Miracle tunings: TOP, minimax, least squares and related mappings

**Areas:** tuning mathematics, history.

**Question:** Do the Miracle tunings printed by Erlich (Middle Path, TOP) and Keenan (pure-octave minimax) follow from the Miracle mapping?

## Method

Use the 11-limit Miracle mapping, counted in periods and generators: 2 = (1, 0), 3 = (1, 6), 5 = (3, −7), 7 = (3, −2), 11 = (2, 15). For TOP, free both period and generator and minimize the largest prime error weighted by 1/log₂ p. For pure-octave minimax, fix the period at 1200 cents and minimize the largest unweighted error over all intervals of the odd limit, reduced to one octave.

Run `python3 tune.py` in this directory. It uses only the Python standard library.

A second script, `objectives.py` (added 2026-12-16), covers the 13-limit extensions, the Euclidean and least-squares tunings, the related mappings Revelation and semimiracle, EDO-specific commas and stretched octaves. TE, CTE and CWE use Tenney weights 1/log₂ p on the primes; POTE scales the TE generator to a pure octave; CTE fixes the octave and minimizes the weighted Euclidean norm; CWE does the same with the Weil (k = 1) norm. Least squares, minimax and RMS are measured on the 28 ratios of the 11-odd-limit diamond other than 1/1, unweighted. Run `python3 objectives.py`; it takes a few seconds.

## Findings

| Tuning | Period (cents) | Generator (cents) | Largest error | Binding intervals | Printed value |
|---|---|---|---|---|---|
| TOP, 5-, 7- or 11-limit | 1200.631 | 116.721 | 0.631 c per octave (weighted) | primes 2, 3, 5 | 1200.63 / 116.72 (Middle Path, Table 2) |
| Pure-octave minimax, 7-odd-limit | 1200 | 116.588 | 2.428 c | 3/2, 4/3, 5/4, 8/5 | 116.59 (Keenan, Table 1) |
| Pure-octave minimax, 9- and 11-odd-limit | 1200 | 116.716 | 3.323 c | 5/4, 8/5, 9/8, 16/9 | 116.72 (Keenan, Table 1); 116.716 (Keenan, msg 25593) |

- The TOP values are the same for the 5-, 7- and 11-limit, because only primes 2, 3 and 5 bind. So the limit left blank in [M.03](../../mathematics/M.03.md)'s table does not change the figures.
- The 9- and 11-odd-limit generator is (18/5)^(1/19), about 116.716 cents, where 19 generators make 18/5 pure (an octave above 9/5). Bannerman, Emington and Venkatesh (2017) give the same value for Secor's 3 × 22 keyboard.
- With pure octaves, the largest 11-odd-limit errors of EDO generators are: 7\72, 3.91 c; 11\113, 4.91 c; 4\41, 10.61 c; 3\31, 11.14 c.

### Second pass, 2026-12-16

| Tuning (11-limit unless stated) | Period (cents) | Generator (cents) | Diamond largest / RMS error |
|---|---|---|---|
| Pure-octave minimax | 1200 | 116.716 | 3.32 / 1.98 c |
| CTE | 1200 | 116.711 | 3.38 / 1.96 c |
| CWE | 1200 | 116.647 | 4.15 / 1.93 c |
| POTE | 1200 | 116.633 | 4.32 / 1.96 c |
| Least squares on the diamond | 1200 | 116.672 | 3.84 / 1.90 c |
| 7\72 | 1200 | 116.667 | 3.91 / 1.90 c |
| TE | 1200.764 | 116.707 | 4.95 / 2.01 c |
| TE, 7-limit | 1200.822 | 116.755 | |
| Realm of Possibility (Herman Miller, as the wiki gives it) | 1200.53 | 116.72 | 4.33 / 1.93 c |

- **13-limit** (pure-octave 13-odd-limit minimax): Manna, 13 at 38 generators, 116.760 c with largest error 3.723 c, matching Keenan's 116.76 c and his mapping [6 −7 −2 15 38]; Benediction 116.595 c, 4.767 c; Miraculous 116.716 c, 12.648 c. 13-limit TOP: 1200.717 / 116.786 c (Manna) and 1199.348 / 116.596 c (Miraculous); TE 1200.758 / 116.813 and 1200.135 / 116.760 c.
- **Revelation** (11 at 5 periods − 16 generators): POTE 116.277 c; pure-octave minimax 116.164 c with largest error 10.480 c over a 56-generator diamond span, against Miracle's 3.323 c over 44. At POTE its 11/8 is 11.7 c flat (Miracle 1.8 c). The wiki's 116.268 c is for its 13-limit extension, so the 116.277 c here is a computation, not a printed value.
- **Semimiracle** (half-octave period): POTE generator 116.624 c; largest 13-odd-limit error 7.28 c, on 13/8 (833.25 c).
- **EDO commas**: each Miracle EDO adds one comma class, the gap where its chain closes: 31edo +18.18 c, 41edo −14.66 c, 72edo +3.52 c, 113edo −11.14 c at the minimax generator.
- **Free octave on the diamond**: minimax keeps a pure octave; least squares gives 1199.997 / 116.672 c.

## Limitations

Keenan's 13-limit value is checked in the second pass. The TOP search is numerical (a shrinking grid), not an exact linear program; its result agrees with the exact pure-octave values to the printed precision. Minimax and Euclidean optima are found by ternary search, so they are exact to the printed decimals only. Why Miller chose a 1200.53 c octave is unknown; a typo for TOP's 1200.63 c is one possibility (hypothesis). His SoundCloud page could not be read.

## Sources

S05 (Middle Path), S06 (Keenan's guitar paper), S23 (msg 25593), S45 (Bannerman, Emington and Venkatesh) in the [source register](../../sources/README.md). S09, S32, S54, S57 and S58. Basket entries XB-20261216-01, -02, -04, -13, -14 and -17 to -19.
