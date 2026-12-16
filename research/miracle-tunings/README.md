# Miracle tunings: TOP and pure-octave minimax

**Areas:** tuning mathematics, history.

**Question:** Do the Miracle tunings printed by Erlich (Middle Path, TOP) and Keenan (pure-octave minimax) follow from the Miracle mapping?

## Method

Use the 11-limit Miracle mapping, counted in periods and generators: 2 = (1, 0), 3 = (1, 6), 5 = (3, −7), 7 = (3, −2), 11 = (2, 15). For TOP, free both period and generator and minimize the largest prime error weighted by 1/log₂ p. For pure-octave minimax, fix the period at 1200 cents and minimize the largest unweighted error over all intervals of the odd limit, reduced to one octave.

Run `python3 tune.py` in this directory. It uses only the Python standard library.

## Findings

| Tuning | Period (cents) | Generator (cents) | Largest error | Binding intervals | Printed value |
|---|---|---|---|---|---|
| TOP, 5-, 7- or 11-limit | 1200.631 | 116.721 | 0.631 c per octave (weighted) | primes 2, 3, 5 | 1200.63 / 116.72 (Middle Path, Table 2) |
| Pure-octave minimax, 7-odd-limit | 1200 | 116.588 | 2.428 c | 3/2, 4/3, 5/4, 8/5 | 116.59 (Keenan, Table 1) |
| Pure-octave minimax, 9- and 11-odd-limit | 1200 | 116.716 | 3.323 c | 5/4, 8/5, 9/8, 16/9 | 116.72 (Keenan, Table 1); 116.716 (Keenan, msg 25593) |

- The TOP values are the same for the 5-, 7- and 11-limit, because only primes 2, 3 and 5 bind. So the limit left blank in [M.03](../../mathematics/M.03.md)'s table does not change the figures.
- The 9- and 11-odd-limit generator is (18/5)^(1/19), about 116.716 cents, where 19 generators make 18/5 pure (an octave above 9/5). Bannerman, Emington and Venkatesh (2017) give the same value for Secor's 3 × 22 keyboard.
- With pure octaves, the largest 11-odd-limit errors of EDO generators are: 7\72, 3.91 c; 11\113, 4.91 c; 4\41, 10.61 c; 3\31, 11.14 c.

## Limitations

Keenan's 13-limit value (116.76 c) is not checked, because it depends on which 13-limit mapping he used. The TOP search is numerical (a shrinking grid), not an exact linear program; its result agrees with the exact pure-octave values to the printed precision.

## Sources

S05 (Middle Path), S06 (Keenan's guitar paper), S23 (msg 25593), S45 (Bannerman, Emington and Venkatesh) in the [source register](../../sources/README.md). Basket entries XB-20261216-01 and XB-20261216-02.
