"""Miracle tunings, second pass: 13-limit, least-squares objectives, EDO commas,
stretched octaves.

Run: python3 objectives.py

Reproduces the M.03 figures of research basket entries XB-20261216-04,
-13, -14 and -17 to -19. Only the standard library is used.
Mappings: rows of period and generator counts per prime (2, 3, 5, 7, 11, 13).
"""
import math
from fractions import Fraction

PRIMES = (2, 3, 5, 7, 11, 13)
JUST = [1200 * math.log2(p) for p in PRIMES]
MIRACLE = ((1, 1, 3, 3, 2), (0, 6, -7, -2, 15))
REVELATION = ((1, 1, 3, 3, 5), (0, 6, -7, -2, -16))
SEMIMIRACLE = ((2, 2, 6, 6, 4, 7), (0, 6, -7, -2, 15, 2))   # half-octave period
EXT13 = {  # prime 13 as (periods, generators)
    "Manna (Keenan's [6 -7 -2 15 38])": (0, 38),
    "Benediction": (7, -34),
    "Miraculous": (4, -3),
}


def ext(p13):
    return (MIRACLE[0] + (p13[0],), MIRACLE[1] + (p13[1],))


def monzo(f, n):
    f = Fraction(f)
    num, den, out = f.numerator, f.denominator, []
    for p in PRIMES[:n]:
        e = 0
        while num % p == 0:
            num, e = num // p, e + 1
        while den % p == 0:
            den, e = den // p, e - 1
        out.append(e)
    assert num == den == 1, f
    return out


def mapped(f, m):
    v = monzo(f, len(m[0]))
    return tuple(sum(a * b for a, b in zip(row, v)) for row in m)


def cents(x):
    return 1200 * math.log2(x)


def diamond(n, odds=None):
    odds = odds or range(1, n + 1, 2)
    out = set()
    for a in odds:
        for b in odds:
            f = Fraction(a, b)
            while f >= 2:
                f /= 2
            while f < 1:
                f *= 2
            if f != 1:
                out.add(f)
    return sorted(out)


D11 = diamond(11)
D13 = diamond(13)


def tempered(f, m, gen, per):
    a, b = mapped(f, m)
    return a * per + b * gen


def worst(ints, m, gen, per=1200.0):
    return max(abs(tempered(f, m, gen, per) - cents(f)) for f in ints)


def rms(ints, m, gen, per=1200.0):
    return math.sqrt(sum((tempered(f, m, gen, per) - cents(f)) ** 2 for f in ints) / len(ints))


def ternary(fn, lo, hi, it=200):
    for _ in range(it):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if fn(a) < fn(b):
            hi = b
        else:
            lo = a
    return lo


def te(m):
    """Tenney-Euclidean: least squares on primes weighted by 1/log2 p, both rows free."""
    n = len(m[0])
    w = [1 / math.log2(p) for p in PRIMES[:n]]
    rows = [(m[0][i] * w[i], m[1][i] * w[i], JUST[i] * w[i]) for i in range(n)]
    a11 = sum(r[0] * r[0] for r in rows)
    a12 = sum(r[0] * r[1] for r in rows)
    a22 = sum(r[1] * r[1] for r in rows)
    b1 = sum(r[0] * r[2] for r in rows)
    b2 = sum(r[1] * r[2] for r in rows)
    d = a11 * a22 - a12 * a12
    return (b1 * a22 - b2 * a12) / d, (a11 * b2 - a12 * b1) / d


def pure_octave_ke(m, k):
    """CTE (k = 0) and CWE (k = 1): Tenney-weighted prime errors with the octave held pure.
    For k = 1 the Weil-Euclidean norm subtracts (sum of weighted errors)^2 / (n + 1)."""
    n = len(m[0])
    w = [1 / math.log2(p) for p in PRIMES[:n]]

    def norm(g):
        e = [(m[0][i] * 1200 + m[1][i] * g - JUST[i]) * w[i] for i in range(n)]
        return sum(x * x for x in e) - k * k * sum(e) ** 2 / (1 + n * k * k)
    return ternary(norm, 115, 118)


def top(m):
    """TOP: minimize the largest Tenney-weighted prime error, both rows free (shrinking grid)."""
    n = len(m[0])

    def f(per, gen):
        return max(abs(m[0][i] * per + m[1][i] * gen - JUST[i]) / math.log2(PRIMES[i]) for i in range(n))
    per, gen, step = 1200.0, 116.7, 1.0
    for _ in range(80):
        _, per, gen = min((f(per + i * step, gen + j * step), per + i * step, gen + j * step)
                          for i in range(-4, 5) for j in range(-4, 5))
        step /= 2
    return per, gen


def section(t):
    print(f"\n== {t}")


section("13-limit extensions, pure-octave 13-odd-limit minimax (XB-20261216-04)")
for name, p13 in EXT13.items():
    m = ext(p13)
    g = ternary(lambda x: worst(D13, m, x), 115.5, 118)
    print(f"  {name}: {g:.3f} c, largest error {worst(D13, m, g):.3f} c")

section("Least-squares and weighted tunings, 11-limit (XB-20261216-17)")
per, gen = te(MIRACLE)
pote = gen * 1200 / per
cte = pure_octave_ke(MIRACLE, 0)
cwe = pure_octave_ke(MIRACLE, 1)
num = sum(mapped(f, MIRACLE)[1] * (cents(f) - 1200 * mapped(f, MIRACLE)[0]) for f in D11)
den = sum(mapped(f, MIRACLE)[1] ** 2 for f in D11)
ls = num / den
minimax = 1200 * math.log2(18 / 5) / 19
print(f"  TE {per:.3f} / {gen:.3f} c; POTE {pote:.4f}; CTE {cte:.4f}; CWE {cwe:.4f};"
      f" diamond least squares (pure octave) {ls:.4f} c; 7\\72 = {1200 * 7 / 72:.4f} c")
print("  on the 28 intervals of the 11-odd-limit diamond (largest / RMS error):")
for name, g, p in (("pure-octave minimax", minimax, 1200), ("CTE", cte, 1200), ("CWE", cwe, 1200),
                   ("POTE", pote, 1200), ("least squares", ls, 1200), ("72edo", 1200 * 7 / 72, 1200),
                   ("TE (stretched octave)", gen, per)):
    print(f"    {name:<22} {worst(D11, MIRACLE, g, p):.2f} / {rms(D11, MIRACLE, g, p):.2f} c")
order = sorted(D11, key=cents)


def monotone(g):
    t = [tempered(f, MIRACLE, g, 1200) for f in order]
    return all(a < b for a, b in zip(t, t[1:]))


print("  diamond keeps its just order for 116.1295 c:", monotone(116.1295), "| 116.1290 c (3\\31):",
      monotone(1200 * 3 / 31), "| 117.0730 c:", monotone(117.073), "| 117.0732 c (4\\41):", monotone(1200 * 4 / 41))

section("Related mappings (XB-20261216-13, -14)")
for name, m in (("Miracle", MIRACLE), ("Revelation", REVELATION)):
    p, g = te(m)
    gm = ternary(lambda x: worst(D11, m, x), 115.5, 118)
    span = max(mapped(f, m)[1] for f in D11) - min(mapped(f, m)[1] for f in D11)
    e118 = tempered(Fraction(11, 8), m, g * 1200 / p, 1200) - cents(11 / 8)
    print(f"  {name}: POTE {g * 1200 / p:.3f} c; 11-odd-limit minimax {gm:.4f} c,"
          f" largest error {worst(D11, m, gm):.3f} c; diamond spans {span} generators; 11/8 at POTE {e118:+.1f} c")
p, g = te(SEMIMIRACLE)  # p is the half-octave
gs = g * 600 / p
e = sorted(((abs(tempered(f, SEMIMIRACLE, gs, 600) - cents(f)), f) for f in D13), reverse=True)[0]
print(f"  semimiracle: POTE generator {gs:.3f} c on a 600 c period; largest 13-odd-limit error {e[0]:.2f} c at {e[1]};"
      f" 13/8 = {tempered(Fraction(13, 8), SEMIMIRACLE, gs, 600):.2f} c")

section("EDO-specific additional commas (XB-20261216-18)")
for edo, k, commas in ((31, 3, ("81/80", "99/98", "121/120", "126/125", "176/175")),
                       (41, 4, ("100/99", "245/243", "896/891")),
                       (72, 7, ("4000/3993", "4375/4374", "8019/8000")),
                       (113, 11, ("109375/107811",))):
    val = [edo * a + k * b for a, b in zip(*MIRACLE)]
    patent = [round(edo * math.log2(q)) for q in PRIMES[:5]]
    print(f"  {edo}edo = {edo} periods + {k} secors: val {val}, patent: {val == patent};"
          f" chain closes {edo * minimax - 1200 * k:+.2f} c from {k} octaves")
    for c in commas:
        print(f"    {c:>14} -> Miracle {mapped(c, MIRACLE)}, {cents(Fraction(c)):.2f} c")

section("Stretched octaves (XB-20261216-19)")
print("  TOP 7- and 11-limit: %.3f / %.4f c" % top(tuple(r[:4] for r in MIRACLE)), "| %.3f / %.4f c" % top(MIRACLE))
print("  TE 7-limit: %.3f / %.3f c; TE 11-limit: %.3f / %.3f c" % (te(tuple(r[:4] for r in MIRACLE)) + te(MIRACLE)))
for name, p13 in (("13 at 38 secors", (0, 38)), ("13 at 4 octaves - 3 secors", (4, -3))):
    print(f"  13-limit, {name}: TOP %.3f / %.3f c; TE %.3f / %.3f c" % (top(ext(p13)) + te(ext(p13))))
for name, g, p in (("Realm of Possibility, 116.72 / 1200.53", 116.72, 1200.53), ("TOP", 116.7206, 1200.631),
                   ("pure-octave minimax", minimax, 1200)):
    print(f"  {name}: diamond {worst(D11, MIRACLE, g, p):.2f} / {rms(D11, MIRACLE, g, p):.2f} c")
print("  Realm of Possibility prime errors:",
      ", ".join(f"{q}: {MIRACLE[0][i] * 1200.53 + MIRACLE[1][i] * 116.72 - JUST[i]:+.2f}" for i, q in enumerate(PRIMES[:5])))


def best_gen(p):
    g = ternary(lambda x: worst(D11, MIRACLE, x, p), 116.0, 117.5, 100)
    return g, worst(D11, MIRACLE, g, p)


p = ternary(lambda x: best_gen(x)[1], 1198.0, 1202.0, 100)
print(f"  free-octave minimax on the diamond: octave {p:.3f} c, generator {best_gen(p)[0]:.3f} c, error {best_gen(p)[1]:.3f} c")
rows = [(mapped(f, MIRACLE), cents(f)) for f in D11]
a11 = sum(a * a for (a, b), c in rows)
a12 = sum(a * b for (a, b), c in rows)
a22 = sum(b * b for (a, b), c in rows)
b1 = sum(a * c for (a, b), c in rows)
b2 = sum(b * c for (a, b), c in rows)
d = a11 * a22 - a12 * a12
print(f"  free-octave least squares on the diamond: {(b1 * a22 - b2 * a12) / d:.3f} / {(a11 * b2 - a12 * b1) / d:.3f} c")
