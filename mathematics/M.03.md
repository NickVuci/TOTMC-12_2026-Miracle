# M.03 — Tuning optimization

Status: in progress

## Reference values to reproduce

Printed values from the research basket, 2026-12-14. Label: documented as printed; not yet reproduced from explicit mappings.

| Source | Limit | Period (cents) | Generator (cents) | Basket ID |
|---|---|---|---|---|
| [Erlich, Middle Path](https://sethares.engr.wisc.edu/paperspdf/Erlich-MiddlePath.pdf), Table 2, p. 177 (TOP) | not yet recorded | 1200.63 | 116.72 | XB-20261214-01 |
| [Keenan, guitar paper](https://dkeenan.com/Music/MicroGuitar.pdf), Table 1 | 7 | 1200 (pure octave) | 116.59 | XB-20261214-03 |
| Keenan, Table 1 | 9 | 1200 (pure octave) | 116.72 | XB-20261214-03 |
| Keenan, Table 1 | 11 | 1200 (pure octave) | 116.72 | XB-20261214-03 |
| Keenan, Table 1 | 13 | 1200 (pure octave) | 116.76 | XB-20261214-03 |

Keenan gives each period as one pure octave (the paper does not consider tempering the octave) and represents each generator as 7 steps of 72-equal. The 9- and 11-limit value matches the Middle Path TOP generator as printed.

## Reproduced from the research basket, 2026-12-16

Label: independently reproduced (XB-20261216-01). Method, script and full table: [Miracle tunings study](../research/miracle-tunings/README.md).

- **TOP:** period 1200.631 c, generator 116.721 c, largest weighted error 0.631 c per octave. This matches Middle Path's 1200.63 / 116.72. The 5-, 7- and 11-limit versions give the same values, because only primes 2, 3 and 5 bind, so the blank limit in the table above does not change the figures.
- **Pure-octave minimax:** 7-odd-limit generator 116.588 c (largest error 2.428 c, at 3/2, 4/3, 5/4 and 8/5); 9- and 11-odd-limit generator 116.716 c (largest error 3.323 c, at 5/4, 8/5, 9/8 and 16/9). These match Keenan's Table 1 (116.59, 116.72) and his 116.716 c of msg 25593. The 116.716 c value is (18/5)^(1/19).
- **EDO generators with pure octaves**, largest 11-odd-limit error: 7\72, 3.91 c; 11\113, 4.91 c; 4\41, 10.61 c; 3\31, 11.14 c.
- **Same optimum in a 2017 paper** (XB-20261216-02; documented). Bannerman, Emington and Venkatesh, "Optimal Tuning of Two-Dimensional Keyboards" ([arXiv 1711.05260](https://arxiv.org/abs/1711.05260), S45), Table 5, give Secor's 3 × 22 keyboard the generator (18/5)^(1/19) = 116.716 c with deviation 3.322 c.
- Keenan's 13-limit 116.76 c is now checked: see XB-20261216-04 below.

## From the research basket, 2026-12-16 (second round)

Reproduced by `objectives.py` in the [Miracle tunings study](../research/miracle-tunings/README.md).

- **Keenan's 13-limit generator** (XB-20261216-04; reproduced). Keenan's Table 1 prints the 13-limit row as "1 oct 116.76 c 45 3.7 c miracle [6 -7 -2 15 38] 7/72" (S06): 13 at 38 generators, the extension the wiki calls Manna (S54). Pure-octave 13-odd-limit minimax: Manna 116.760 c, largest error 3.723 c; Benediction 116.595 c, 4.767 c; Miraculous 116.716 c, 12.648 c. These match the wiki's minimax figures.
- **Least-squares and weighted tunings, 11-limit** (XB-20261216-17; reproduced). TE 1200.764 / 116.707 c; POTE 116.633 c; CTE 116.711 c; CWE 116.647 c; unweighted least squares over the diamond with pure octaves 116.672 c, 0.006 c from 7\72. CTE and CWE match the wiki's table as read; the copy read showed no TE or POTE figure, so those two are computed here only. On the 28 non-unison intervals of the 11-odd-limit diamond (largest / RMS error): minimax 3.32 / 1.98 c, CTE 3.38 / 1.96, CWE 4.15 / 1.93, POTE 4.32 / 1.96, least squares 3.84 / 1.90, 72edo 3.91 / 1.90, TE with its stretched octave 4.95 / 2.01. The diamond keeps its just order for every generator strictly between 3\31 and 4\41; at those two endpoints some intervals coincide.
- **EDO-specific additional commas** (XB-20261216-18; reproduced). 31, 41, 72 and 113 equal use their patent vals, each Miracle with the secor chain closed after that many notes. Each adds one comma class: 31edo 81/80, 99/98, 121/120, 126/125, 176/175 (−3 periods + 31 generators); 41edo 100/99, 245/243, 896/891 (4, −41); 72edo 4000/3993, 4375/4374 (the ragisma, S58), 8019/8000 (7, −72); 113edo 109375/107811 (11, −113), nothing smaller found. At the minimax generator the chain overshoots 3 octaves by 18.18 c (31), falls 14.66 c short of 4 (41), overshoots 7 by 3.52 c (72) and falls 11.14 c short of 11 (113). The 72edo wiki page's own comma list was not read.
- **Stretched octaves** (XB-20261216-19; reproduced). TOP is the same in the 7- and 11-limit, 1200.631 / 116.721 c. TE 7-limit 1200.822 / 116.755 c. 13-limit TOP 1200.717 / 116.786 c with 13 at 38 generators, 1199.348 / 116.596 c with 13 at 4 periods − 3; 13-limit TE 1200.758 / 116.813 and 1200.135 / 116.760 c. Free-octave least squares on the diamond gives 1199.997 / 116.672 c, and free-octave minimax settles on a pure octave. Herman Miller's *Realm of Possibility* tuning (116.72 / 1200.53 c, as the wiki gives it) matches TOP's generator but no standard optimum's octave; on the diamond it gives 4.33 / 1.93 c. See [M.09](../repertoire/M.09.md).

## Research and implementation

Reproduce historical pure-octave minimax; compare 31edo, 41edo, 72edo, 113edo and optimized non-EDO tunings. Compare RMS and weighted objectives, stretched octaves and EDO-specific additional commas.

## Deliverables

Error tables, tuning plots, Scala files, matched audio comparisons.

## Completion criteria

- [ ] Record sources and their verification status.
- [ ] Complete and independently check applicable analytical work.
- [ ] Produce musical or educational examples where applicable.
- [ ] Document uncertainties and limitations.
- [ ] Update the progress tracker.
