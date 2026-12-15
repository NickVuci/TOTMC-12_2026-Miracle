"""Count tetrads and hexads in Miracle MOS scales, and check Keenan's 2001 sets.

Run: python3 count_chords.py

Miracle (11-limit) maps primes to generator steps, with a period of one octave:
3 -> +6, 5 -> -7, 7 -> -2, 11 -> +15 (so 9 -> +12). The generator (secor) is
taken as 7 steps of 72-EDO. A chord fits a chain of consecutive generators when
all its generator offsets fit, so a chain of n notes holds n - span copies.
"""

GEN = {3: 6, 5: -7, 7: -2, 9: 12, 11: 15}
TETRAD = [0, GEN[5], GEN[3], GEN[7]]                # 4:5:6:7
HEXAD = [0, GEN[5], GEN[3], GEN[7], GEN[9], GEN[11]]  # 4:5:6:7:9:11


def fits(chain, chord):
    """Roots r (in generator steps) where every note of chord sits in chain."""
    s = set(chain)
    return [r for r in range(min(chain) - 30, max(chain) + 31)
            if all(r + x in s for x in chord)]


def count(chain):
    return {
        "otonal tetrads": len(fits(chain, TETRAD)),
        "utonal tetrads": len(fits(chain, [-x for x in TETRAD])),
        "otonal hexads": len(fits(chain, HEXAD)),
        "utonal hexads": len(fits(chain, [-x for x in HEXAD])),
    }


def check_72edo():
    from math import log2
    for p, g in GEN.items():
        print(f"  {p:>2}: {g:+d} generators = {(7 * g) % 72 * 1200 / 72:7.2f} c"
              f" (just {1200 * log2(p) % 1200:7.2f} c)")


# Tuning List msg 21805 (Keenan, April 29, 2001), degrees of 72-EDO.
KEENAN_31 = [0, 2, 5, 7, 9, 12, 14, 16, 19, 21, 23, 26, 28, 30, 33, 35, 37, 39,
             42, 44, 46, 49, 51, 53, 56, 58, 60, 63, 65, 67, 70]
KEENAN_19 = [0, 7, 12, 14, 16, 19, 23, 30, 33, 35, 37, 39, 42, 49, 53, 56, 58,
             60, 65]


def to_generators(degrees):
    """Map 72-EDO degrees to generator steps in -35..36 (7 is invertible mod 72)."""
    inv = pow(7, -1, 72)
    out = []
    for d in degrees:
        g = (d * inv) % 72
        out.append(g - 72 if g > 36 else g)
    return sorted(out)


if __name__ == "__main__":
    print("Mapping check against 72-EDO:")
    check_72edo()
    for n, name in ((21, "Blackjack, Miracle[21]"), (31, "Canasta, Miracle[31]"),
                    (41, "Miracle[41]")):
        print(f"{name}: {count(list(range(n)))}")
    g31 = to_generators(KEENAN_31)
    print("Keenan 31 as generators:", g31)
    print("  consecutive chain:", g31 == list(range(-15, 16)))
    g19 = to_generators(KEENAN_19)
    print("Keenan 19 as generators:", g19)
    print("  inside the 31 chain:", set(g19) <= set(g31))
    print("  inside some 21-note chain:",
          any(set(g19) <= set(range(a, a + 21)) for a in range(-15, 0)))
    print("Keenan 19:", count(g19))
