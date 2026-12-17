"""Miracle's structure from its mapping: commas, kernel, diamond, chords, scales.

Run: python3 structure.py

Reproduces the M.02, M.04, M.05 and M.06 figures of the research basket
entries XB-20261216-05 to -07, -11 to -16 and -20 to -23. Only the standard
library is used. Mappings are given as rows of period and generator counts
per prime; the 11-limit Miracle mapping is
    period    <1 1 3 3 2]
    generator <0 6 -7 -2 15]   (generator = secor, ~16/15 ~ 15/14).
"""
import math
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations

PRIMES = (2, 3, 5, 7, 11, 13)
MIRACLE = ((1, 1, 3, 3, 2), (0, 6, -7, -2, 15))
REVELATION = ((1, 1, 3, 3, 5), (0, 6, -7, -2, -16))
SEMIMIRACLE = ((2, 2, 6, 6, 4, 7), (0, 6, -7, -2, 15, 2))  # period = half-octave
MINIMAX = 1200 * math.log2(18 / 5) / 19                       # pure-octave optimum


def monzo(f, n=5):
    f = Fraction(f)
    num, den, out = f.numerator, f.denominator, []
    for p in PRIMES[:n]:
        e = 0
        while num % p == 0:
            num, e = num // p, e + 1
        while den % p == 0:
            den, e = den // p, e - 1
        out.append(e)
    assert num == den == 1, f"{f} is not {PRIMES[n - 1]}-limit"
    return out


def mapped(f, m=MIRACLE):
    v = monzo(f, len(m[0]))
    return tuple(sum(a * b for a, b in zip(row, v)) for row in m)


def cents(x):
    return 1200 * math.log2(x)


def octave_reduce(f):
    f = Fraction(f)
    while f >= 2:
        f /= 2
    while f < 1:
        f *= 2
    return f


def diamond(odds, unison=False):
    out = {octave_reduce(Fraction(a, b)) for a in odds for b in odds}
    if not unison:
        out.discard(Fraction(1))
    return out


def eleven_smooth(n):
    for p in (3, 5, 7, 11):
        while n % p == 0:
            n //= p
    return n == 1


def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def lattice_index(ratios):
    """gcd of the maximal minors; 0 means the ratios are dependent."""
    rows = [monzo(r) for r in ratios]
    k, g = len(rows), 0
    for cols in combinations(range(5), k):
        sub = [[r[c] for c in cols] for r in rows]
        d = sub[0][0] * sub[1][1] - sub[0][1] * sub[1][0] if k == 2 else det3(sub)
        g = math.gcd(g, abs(d))
    return g


def section(title):
    print(f"\n== {title}")


# ---------------------------------------------------------------- commas
section("Comma relations (XB-20261216-05)")
for r in ("225/224", "1029/1024", "2401/2400", "243/242", "385/384", "441/440",
          "540/539", "3025/3024", "81/80", "126/125", "32805/32768"):
    print(f"  {r:>12} -> (periods, generators) {mapped(r)}")

# ---------------------------------------------------------------- kernel
section("Integer kernel (XB-20261216-15)")
g2 = 0
for a, b in combinations(range(5), 2):
    g2 = math.gcd(g2, abs(MIRACLE[0][a] * MIRACLE[1][b] - MIRACLE[0][b] * MIRACLE[1][a]))
print(f"  gcd of 2x2 minors of the mapping: {g2} (1 = saturated, no torsion)")
LIMIT = 300000
smooth = set()


def grow(x, i):
    if i == 5:
        smooth.add(x)
        return
    while x <= LIMIT + 1:
        grow(x, i + 1)
        x *= PRIMES[i]


grow(1, 0)
kernel = [Fraction(n + 1, n) for n in sorted(smooth) if n + 1 in smooth and mapped(Fraction(n + 1, n)) == (0, 0)]
print(f"  superparticular kernel commas, n+1/n with n <= {LIMIT}:")
print("   ", ", ".join(f"{k} ({cents(k):.3f} c)" for k in kernel))
idx = {t: lattice_index(t) for t in combinations(kernel, 3)}
print(f"  index of the 35 triples: {dict(sorted(Counter(idx.values()).items()))} (0 = dependent)")
for t, v in idx.items():
    if v == 2:
        print("    index 2:", ", ".join(map(str, t)))
print("  7-limit pairs:", {p: lattice_index(p) for p in combinations(("225/224", "1029/1024", "2401/2400"), 2)})
for r in ("1375/1372", "34171875/33554432", "4000/3993", "9801/9800", "19712/19683", "3388/3375"):
    print(f"  {r:>18}: {'in kernel' if mapped(r) == (0, 0) else 'maps to ' + str(mapped(r))}")

# ---------------------------------------------------------------- diamond
section("11-odd-limit diamond (XB-20261216-06, -16)")
D11 = diamond((1, 3, 5, 7, 9, 11), unison=True)
counts = sorted((mapped(f)[1], f) for f in D11)
print(f"  {len(D11)} ratios with unison; generator counts {counts[0][0]} to {counts[-1][0]};"
      f" all different: {len({g for g, _ in counts}) == len(D11)}")
print("  " + ", ".join(f"{f} ({mapped(f)[0]}, {g:+d})" for g, f in counts))
errs = sorted(((abs(mapped(f)[0] * 1200 + mapped(f)[1] * MINIMAX - cents(f)), f) for f in D11), reverse=True)
print(f"  at {MINIMAX:.4f} c, pure octave: largest error {errs[0][0]:.3f} c at",
      ", ".join(str(f) for e, f in errs if e > errs[0][0] - 1e-6),
      f"; 10/9 error {abs(2 * 1200 - 19 * MINIMAX - cents(Fraction(10, 9))):.4f} c")

section("Interval equivalence (XB-20261216-16)")
for odds in ((1, 3, 5, 7, 9, 11, 15), tuple(o for o in range(1, 56, 2) if eleven_smooth(o))):
    d = diamond(odds, unison=True)
    classes = defaultdict(list)
    for f in d:
        classes[mapped(f)[1]].append(f)
    merged = [sorted(v) for v in classes.values() if len(v) > 1]
    print(f"  odd numbers {odds[-1]} and below ({len(odds)} of them): {len(d)} intervals with unison"
          f" on {len(classes)} Miracle intervals")
    if odds[-1] == 15:
        print("    merged:", "; ".join(" = ".join(map(str, m)) for m in merged))
    else:
        print("    +3 secors:", " = ".join(map(str, sorted(classes[3]))),
              "| small step:", " = ".join(map(str, sorted(classes[mapped(Fraction(50, 49))[1]]))))

section("Lower-limit restrictions (XB-20261216-16)")
for name, cols in (("2.3", (0, 1)), ("2.3.5", (0, 1, 2)), ("2.3.7", (0, 1, 3)),
                   ("2.3.11", (0, 1, 4)), ("2.5.7", (0, 2, 3))):
    gen_col = [MIRACLE[1][c] for c in cols]
    g = 0
    for x in gen_col:
        g = math.gcd(g, abs(x))
    print(f"  {name:>7}: generator column {gen_col}, contorsion {g}")
for r in ("34171875/33554432", "819200/823543", "1029/1024", "243/242"):
    print(f"  {r} -> {mapped(r)}, monzo {monzo(r)}")

# ---------------------------------------------------------------- Fokker
section("Fokker's 1969 block (XB-20261216-11, -12)")
vecs = [monzo(r, 4)[1:] for r in ("81/80", "225/224", "1029/1024")]
print(f"  3-5-7 vectors {vecs}, determinant {det3(vecs)}")
M7 = tuple(row[:4] for row in MIRACLE)
FOKKER = ("64/63 21/20 16/15 35/32 9/8 8/7 7/6 6/5 128/105 5/4 9/7 21/16 4/3 48/35 7/5 10/7 "
          "35/24 3/2 32/21 14/9 8/5 105/64 5/3 12/7 7/4 16/9 64/35 15/8 40/21 63/32 2/1").split()
pos = sorted(mapped(r, M7)[1] for r in FOKKER)
print(f"  fokker-m.scl: {len(FOKKER)} ratios on generators {pos[0]}..{pos[-1]}, all distinct: {len(set(pos)) == 31}")
fe = sorted(((abs(mapped(r, M7)[0] * 1200 + mapped(r, M7)[1] * MINIMAX - cents(Fraction(r))), r) for r in FOKKER), reverse=True)
print("  largest gaps to Canasta at the minimax generator:", ", ".join(f"{r} {e:.2f} c" for e, r in fe[:6]))
print("  31edo val <31 49 72 87] on the three commas:",
      [sum(a * b for a, b in zip((31, 49, 72, 87), monzo(r, 4))) for r in ("81/80", "225/224", "1029/1024")])

# ---------------------------------------------------------------- chords
section("Dyadic chords of 11-limit Miracle (XB-20261216-06, -07)")
DG = {mapped(f)[1] for f in D11} - {0}
chords = defaultdict(list)


def extend(ch):
    for x in range(ch[-1] + 1, 23):
        if all(x - y in DG for y in ch):
            chords[len(ch) + 1].append(ch + [x])
            extend(ch + [x])


extend([0])
print("  counts:", {k: len(v) for k, v in sorted(chords.items()) if k > 2}, "(no heptads)" if 7 not in chords else "")
print("  hexads:", "; ".join("-".join(map(str, h)) for h in chords[6]))
for n, name in ((21, "Blackjack"), (31, "Canasta"), (41, "Miracle[41]")):
    print(f"  {name}: positions of hexads {sum(max(0, n - h[-1]) for h in chords[6])},"
          f" pentads {sum(max(0, n - h[-1]) for h in chords[5])}, tetrads {sum(max(0, n - h[-1]) for h in chords[4])}")
OT = {1: 0, 3: 6, 5: -7, 7: -2, 9: 12, 11: 15}
for ids in ((1, 3, 5, 7), (1, 3, 5, 7, 9), (1, 3, 5, 7, 9, 11)):
    gs = sorted(OT[i] for i in ids)
    span = gs[-1] - gs[0]
    print(f"  {':'.join(map(str, ids))} spans {span} secors; otonal = utonal placements in 21/31/41-note chains:",
          [max(0, n - span) for n in (21, 31, 41)])

# ---------------------------------------------------------------- related temperaments
section("Related mappings (XB-20261216-13, -14)")
for r in ("99/98", "176/175", "243/242", "385/384", "441/440", "540/539"):
    print(f"  {r:>8}: Miracle {mapped(r)}, Revelation {mapped(r, REVELATION)}")
for r in ("169/168", "676/675", "225/224", "243/242", "385/384", "441/440", "540/539"):
    print(f"  semimiracle {r:>8} -> {mapped(r, SEMIMIRACLE)}")
print(f"  semimiracle 13/8 -> {mapped('13/8', SEMIMIRACLE)}, 13/12 -> {mapped('13/12', SEMIMIRACLE)} (half-octaves, generators)")

# ---------------------------------------------------------------- scales
section("Secor chain: MOS, propriety, constant structure (XB-20261216-20, -21)")


def chain(n, g, start=0):
    return sorted((k * g) % 1200 for k in range(start, start + n))


def steps(ps):
    q = ps + [1200.0]
    return [b - a for a, b in zip(q, q[1:])]


def spans(ps):
    n, q = len(ps), ps + [p + 1200 for p in ps]
    return {k: [q[i + k] - q[i] for i in range(n)] for k in range(1, n)}


def propriety(ps):
    sp, n, strict = spans(ps), len(ps), True
    for k in range(1, n - 1):
        hi, lo = max(sp[k]), min(sp[k + 1])
        if hi > lo + 1e-9:
            return "improper"
        if hi > lo - 1e-9:
            strict = False
    return "strictly proper" if strict else "proper"


def ambiguous(ps):
    seen = defaultdict(set)
    for k, v in spans(ps).items():
        for x in v:
            seen[round(x, 6)].add(k)
    return sum(1 for s in seen.values() if len(s) > 1)


def mos_sizes(g, top):
    return [n for n in range(2, top) if len({round(s, 6) for s in steps(chain(n, g))}) == 2]


print("  MOS sizes at 116.69 c:", mos_sizes(116.69, 80))
TOP_PO = 116.7206423 * 1200 / 1200.6310138
for label, g in (("3\\31", 1200 * 3 / 31), ("7\\72", 1200 * 7 / 72), ("116.70", 116.70),
                 ("minimax", MINIMAX), ("TOP per pure octave", TOP_PO), ("4\\41", 1200 * 4 / 41)):
    row = []
    for n in (10, 11, 21, 31, 41):
        ps = chain(n, g, -(n // 2))
        st = sorted({round(s, 6) for s in steps(ps)})
        distinct = len({round(p, 6) % 1200 for p in ps})
        if distinct < n:
            row.append(f"{n}: collapsed to {distinct} distinct pitches")
            continue
        if len(st) == 1:
            row.append(f"{n}: equal")
            continue
        cs = "CS" if ambiguous(ps) == 0 else f"not CS ({ambiguous(ps)})"
        row.append(f"{n}: L:s {st[-1] / st[0]:.3f} {propriety(ps)}, {cs}")
    print(f"  {label} ({g:.4f} c): " + "; ".join(row))


def modes(n, g):
    out = []
    for k in range(n):
        ps = sorted(((j - k) * g) % 1200 for j in range(n))
        st = steps(ps)
        s = min(st)
        out.append((n - 1 - k, "".join("L" if x > s + 1e-6 else "s" for x in st)))
    return out


for n in (21, 31):
    m = modes(n, MINIMAX)
    print(f"  {n} modes: brightest {m[0][1]} ({m[0][0]} secors up), darkest {m[-1][1]}")

section("Neutral-third MOS (XB-20261216-22)")
for edo, k in ((31, 9), (41, 12), (72, 21)):
    for n in (7, 10):
        st = sorted({round(s / (1200 / edo)) for s in steps(chain(n, 1200 * k / edo))})
        print(f"  {k}\\{edo} chain of {n}: steps {st[-1]}:{st[0]}")
print("  MOS sizes of a 3-secor chain at 116.69 c:", mos_sizes(3 * 116.69, 30))

section("Dudon's septimal Shur, 2010 (XB-20261216-23)")
gd = 1200 / (5 + 2 * math.sqrt(7))
print(f"  generator 1200/(5 + 2 sqrt 7) = {gd:.4f} c")
for x in (0, 150.59050, 315.81350, 466.40400, 699.60600, 816.20734, 966.79800):
    k = min(range(-40, 41), key=lambda j: abs(((j * gd - x + 600) % 1200) - 600))
    print(f"  {x:>10.5f} c -> chain position {k:+d} (off by {((k * gd - x + 600) % 1200) - 600:+.4f} c)")
