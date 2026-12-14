from array import array
from itertools import combinations
from math import sin, tau, sqrt
from pathlib import Path
from sys import byteorder
import wave

FULL = (0,2,7,9,14,16,21,23,28,30,35,37,42,44,49,51,56,58,63,65,70)
A, B = (-7,16,35,51), (-7,14,37,51)
ROOT, SR = 220.0, 48000

def roots(scale, offsets):
    return [root for root in sorted(scale)
            if all((root+s)%72 in scale for s in offsets)]

def analyze():
    sevenths, neutrals = (0,23,42,58), (0,21,42)
    full = set(FULL)
    def score(scale):
        return len(roots(scale,sevenths)), len(roots(scale,neutrals))
    assert score(full) == (8,15)
    candidates = [(score(full-set(drop)),drop) for drop in combinations(FULL,2)]
    top = max(rating for rating,_ in candidates)
    assert len(candidates)==210 and top==(7,12)
    assert [drop for rating,drop in candidates if rating==top]==[(16,35)]
    small=full-{16,35}
    assert set(roots(full,sevenths))-set(roots(small,sevenths))=={65}
    assert set(s%72 for s in A).issubset(full) and not set(s%72 for s in A).issubset(small)
    assert set(s%72 for s in B).issubset(small)
    assert [b-a for a,b in zip(A,B)]==[0,-2,2,0]
    return small

def render(chord):
    buf = array('h')
    fs = [ROOT*2**(s/72) for s in chord]
    for i in range(2*SR):
        t=i/SR
        env=max(0,min(1,t/.035,(1.85-t)/.09))
        y=.13*env*sum(sin(tau*f*t)+.16*sin(2*tau*f*t) for f in fs)
        buf.append(round(32767*y))
    assert all(s==0 for s in buf[round(1.85*SR):])
    return buf

def scala(path, pitchclasses, title):
    values=[f"{s*1200/72:.8f}" for s in sorted(pitchclasses) if s]+["2/1"]
    assert len(values)==len(pitchclasses)
    path.write_text(f"! {path.name}\n! 72edo steps; reference pitch is set in the player\n{title}\n{len(values)}\n!\n"+"\n".join(values)+"\n",encoding="ascii")
    for x,s in zip(values[:-1],sorted(pitchclasses)[1:]):
        assert abs(float(x)*72/1200-s)<1e-7

def main():
    small=analyze()
    a,b=render(A),render(B)
    peak=max(max(map(abs,a)),max(map(abs,b)))/32768
    rms=[sqrt(sum(s*s for s in ch)/len(ch))/32768 for ch in (a,b)]
    assert 0.45<peak<.75 and abs(rms[0]/rms[1]-1)<.01
    out=a+b+a+b
    if byteorder!='little': out.byteswap()
    path=Path('Blackjack-A-B.wav')
    with wave.open(str(path),'wb') as w:
        w.setparams((1,2,SR,0,'NONE','not compressed'))
        w.writeframes(out.tobytes())
    with wave.open(str(path),'rb') as w:
        assert (w.getframerate(),w.getnframes(),w.getsampwidth())==(SR,8*SR,2)
        assert w.readframes(8*SR)==out.tobytes()
    scala(Path('blackjack-21-in-72edo.scl'),FULL,'Blackjack[21] in 72edo (Erlich rotation)')
    scala(Path('blackjack-19-selection.scl'),small,'19-note Blackjack subset in 72edo (remove steps 16,35)')
    print(f'ABAB; 8 seconds; peak {peak:.3f}; RMS A/B {rms[0]:.4f}/{rms[1]:.4f}')

if __name__=='__main__':
    main()
