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
