"""Reproduce the printed Miracle tunings: TOP and pure-octave minimax.

Run: python3 tune.py

Mapping (11-limit Miracle), as period and generator counts per prime:
2 -> (1, 0), 3 -> (1, 6), 5 -> (3, -7), 7 -> (3, -2), 11 -> (2, 15).
TOP: minimize the largest prime error weighted by 1/log2(p), with the period
and generator both free. Pure-octave minimax: period fixed at 1200 cents,
minimize the largest unweighted error over the odd-limit intervals.
Only the standard library is used.
"""
import math
from fractions import Fraction

MAP = {2: (1, 0), 3: (1, 6), 5: (3, -7), 7: (3, -2), 11: (2, 15)}


def cents(x):
    return 1200 * math.log2(x)


def mapped(f):
    """Period and generator counts for a ratio built from primes up to 11."""
    a = b = 0
    for value, sign in ((f.numerator, 1), (f.denominator, -1)):
        for p, (pa, pb) in MAP.items():
            while value % p == 0:
                a, b, value = a + sign * pa, b + sign * pb, value // p
        assert value == 1, f
    return a, b


def top(primes):
    """TOP period and generator by shrinking-grid search on the minimax."""
    def worst(per, gen):
        return max(abs(MAP[p][0] * per + MAP[p][1] * gen - cents(p)) / math.log2(p)
                   for p in primes)
    per, gen, step = 1200.0, 116.7, 1.0
    for _ in range(60):
        _, per, gen = min((worst(per + i * step, gen + j * step), per + i * step, gen + j * step)
                          for i in range(-5, 6) for j in range(-5, 6))
        step /= 2
    return per, gen, worst(per, gen)


def odd_limit(n):
    out = set()
    for a in range(1, n + 1, 2):
        for b in range(1, n + 1, 2):
            f = Fraction(a, b)
            while f >= 2:
                f /= 2
            while f < 1:
                f *= 2
            if f != 1:
                out.add(f)
    return out


def errors(n, gen, per=1200.0):
    return sorted(((abs(per * mapped(f)[0] + gen * mapped(f)[1] - cents(f)), f)
                   for f in odd_limit(n)), reverse=True)


def pure_octave_minimax(n):
    """Ternary search; the worst error is convex in the generator."""
    lo, hi = 116.0, 117.5
    for _ in range(200):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if errors(n, m1)[0][0] < errors(n, m2)[0][0]:
            hi = m2
        else:
            lo = m1
    return lo


if __name__ == "__main__":
    print("TOP tuning (period, generator, max weighted error in cents):")
    for primes in ([2, 3, 5], [2, 3, 5, 7], [2, 3, 5, 7, 11]):
        per, gen, err = top(primes)
        print(f"  {max(primes):>2}-limit: {per:.3f}  {gen:.3f}  {err:.3f}")
    print("Pure-octave minimax (generator, max error, binding intervals):")
    for n in (7, 9, 11):
        g = pure_octave_minimax(n)
        errs = errors(n, g)
        bind = sorted(str(f) for e, f in errs if e > errs[0][0] - 1e-6)
        print(f"  {n:>2}-odd-limit: {g:.3f}  {errs[0][0]:.3f}  {', '.join(bind)}")
    print(f"(18/5)^(1/19) = {cents(Fraction(18, 5)) / 19:.3f} cents")
    print("EDO generators, max 11-odd-limit error with pure octaves:")
    for edo, steps in ((72, 7), (113, 11), (41, 4), (31, 3)):
        g = 1200 * steps / edo
        print(f"  {steps}\\{edo}: {g:.3f}  {errors(11, g)[0][0]:.2f}")
