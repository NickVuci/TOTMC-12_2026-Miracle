# M.03 — Tuning optimization

Status: planned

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
- Keenan's 13-limit 116.76 c is not yet checked; it depends on which 13-limit mapping he used.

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
