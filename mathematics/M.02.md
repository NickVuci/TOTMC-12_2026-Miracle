# M.02 — Mathematical reconstruction

Status: in progress

## Research and implementation

Construct the 11-odd-limit diamond; derive octave–secor mapping independently; verify comma relations, integer kernel, interval equivalence and lower-limit restrictions. Compare related temperaments.

## From the research basket, 2026-12-16 (second round)

Reproduced with exact arithmetic in the [Miracle structure study](../research/miracle-structure/README.md) (`structure.py`) and, for tunings, the [Miracle tunings study](../research/miracle-tunings/README.md) (`objectives.py`). Mapping: 2 = (1, 0), 3 = (1, 6), 5 = (3, −7), 7 = (3, −2), 11 = (2, 15) in periods and generators.

- **Comma relations** (XB-20261216-05; reproduced). 225/224, 1029/1024, 2401/2400, 243/242, 385/384, 441/440, 540/539 and 3025/3024 are tempered out, in line with the wiki's bases (S09). 81/80 and 126/125 map to −3 periods + 31 generators and the schisma to −4 + 41, so neither appears inside Blackjack or Canasta.
- **Integer kernel** (XB-20261216-15; reproduced). The mapping is saturated. Seven superparticular commas up to n = 300,000 are in the kernel: 225/224, 243/242, 385/384, 441/440, 540/539, 2401/2400, 3025/3024. Of their 35 triples, 24 are bases, 7 are dependent and 4 have index 2; every basis contains 385/384, 441/440 or 540/539, the commas with a single factor of 11.
- **Diamond** (XB-20261216-06; reproduced). The 11-odd-limit diamond's 29 ratios (with 1/1) take 29 different generator counts from −22 (20/11) to +22 (11/10). Identities: 3 = +6, 5 = −7, 7 = −2, 9 = +12, 11 = +15 generators. The 1:3:5:7 tetrad spans 13 generators, the 1:3:5:7:9 pentad 19 and the 1:3:5:7:9:11 hexad 22. At the pure-octave minimax generator 5/4, 8/5, 9/8 and 16/9 share the largest error, 3.323 c, and 10/9 is exact. (The basket's 3.324 c, 3.322 c and 0.002 c came from rounding the generator to 116.7155 c.) Largest unweighted diamond error at TOP 4.52 c, at 72edo 3.91 c.
- **Interval equivalence** (XB-20261216-16; reproduced). No two 11-odd-limit intervals merge. The first merges are at the 15-odd limit: 16/15 = 15/14 and 15/8 = 28/15.
- **Lower-limit restrictions** (XB-20261216-16; reproduced, with S55 and S56). 2.3 is untempered. 2.3.5 tempers out the ampersand comma 34171875/33554432 (31.57 c). 2.3.7 is slendric with contorsion 2; 2.3.11 is rastmic with contorsion 3; 2.5.7 tempers out 819200/823543.
- **Fokker's block** (XB-20261216-11, -12; reproduced). 81/80, 225/224 and 1029/1024 have 3-5-7 determinant 31; Miracle tempers out the last two and keeps 81/80, and the 31 ratios of fokker-m.scl sit on generators −15 to +15. (The basket said 81:80 maps to 6 generators; it maps to −3 periods + 31 generators.)
- **Related temperaments** (XB-20261216-04, -13, -14; reproduced, with S54). Keenan's 13-limit mapping [6 −7 −2 15 38] is the Manna extension (13 = 38 generators); Benediction maps 13 to 7 periods − 34 generators and Miraculous to 4 periods − 3. Revelation (31&21) maps 11 to 5 periods − 16 generators, tempers out 99/98 and 176/175 instead of 243/242, 385/384, 441/440 and 540/539, and has a larger error and a longer diamond span (56 against 44 generators). Semimiracle (62&72) halves the period, tempers out 169/168 and 676/675, and puts 13 on the second chain. Who first proposed semimiracle is unresolved.

## Deliverables

Executable derivations, exact-ratio datasets and tests.

## Completion criteria

- [ ] Record sources and their verification status.
- [ ] Complete and independently check applicable analytical work.
- [ ] Produce musical or educational examples where applicable.
- [ ] Document uncertainties and limitations.
- [ ] Update the progress tracker.
