# Blackjack: from 21 notes to 19

**Areas:** history, scale theory, harmony, and listening practice.

**Research question:** If we cut two notes from the historical Blackjack rotation, which cut preserves the most harmonic-seventh roots, and how can we revoice a chord we lose?

## Listening comparison

[Listen to the eight-second A/B (MP3)](Blackjack-21-vs-19.mp3) · [Lossless WAV](Blackjack-A-B.wav)

| Time | Chord | 72edo steps relative to 220 Hz |
|---|---|---|
| 0:00 and 0:04 | A: 72edo approximation of 4:5:6:7, using full Blackjack | −7, 16, 35, 51 |
| 0:02 and 0:06 | B: one revoicing for the 19-note subset | −7, 14, 37, 51 |

The lower inner voice moves down 33⅓ cents and the upper inner voice moves up 33⅓ cents. The outer voices, timbre, gain, and duration are unchanged. Step −7 is pitch class 65. The 220 Hz reference is for this demonstration only. This is a new experiment, not audio or a transcription from Pehrson’s piece.

## What the cut preserves

Starting from the [archived Blackjack rotation](https://scalelibrary.org/scales/mailing-lists/blackjack/), enumerate all 210 pairs of pitches to remove. Count harmonic-seventh roots using offsets [0, 23, 42, 58] and neutral-triad roots using [0, 21, 42], modulo 72. Rank first by sevenths, then by neutral triads. Removing steps 16 and 35 is the unique winner under that ranking: 7 of the original 8 sevenths and 12 of the original 15 neutral triads remain. The largest gap grows from 5 to 7 steps. This is not a search of all 19-note subsets of 72edo or a claim of musical superiority.

## Try it

- [Blackjack[21] Scala file](blackjack-21-in-72edo.scl)
- [19-note comparison Scala file](blackjack-19-selection.scl)
- Run `python3 make_blackjack_ab.py` in this directory to check the enumeration and regenerate the WAV and both Scala files. Scala does not set the reference frequency; set that in the instrument.

See [M.01](../../history/M.01.md) for the Tuning List exchange and [M.09](../../repertoire/M.09.md) for the 2002 performance.
