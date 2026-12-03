"""Original score for the registration Reel, synthesised from scratch (no samples, nothing to license).

  python reel_sound.py   -> _build/reel-sound.wav (48 kHz stereo, 24.0 s)

112.5 BPM. A bar of 6/8 lasts 3 beats (1.6 s), so every montage cut lands on a downbeat.
  0.00  desert wind, footsteps in the sand, a Hijaz pluck under «POV», a riser
  2.13  DROP: boom + darbouka groove + drone + an oud-like melody, a whoosh on every cut
  6.93  the sand ripples: the drums stop, a darbouka roll
  8.00  night: the fire crackles, the groove comes back filtered, high plucks under the stars
 11.20  full groove again for «ونعود بحكايات جديدة»
 12.80  the facts: a tick on each row, a bright chord when the price lands, a riser
 17.07  the call to action: big hit, the groove at full, a chime for the QR code, cadence
 24.00  the wind returns so the end flows back into the start
The instruments come from ../../teaser/source/sound.py; event times match reel.js and reel_plan.py.
"""
import sys, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'teaser' / 'source'))
import sound as S                                    # noqa: E402
from reel_plan import BEAT, END                      # noqa: E402
from sound import SR, Mix, tt, lp, hp, bp, boom, whoosh, wind, doum, tek, pluck, woodblock, paper, drone, riser, HJ  # noqa: E402

rng = np.random.default_rng(7)
b = lambda n: n * BEAT                               # beats -> seconds
E = BEAT / 2                                         # an eighth note
BAR = 3 * BEAT                                       # one bar of 6/8
HJ.update({'G4': 392.0, 'A4': 440.0, 'C5': 523.25, 'D5': 587.33, 'G2': 98.0})

def crackle(d, g=1.0):
    """Fire: sparse pops over a soft roar."""
    n = int(d * SR); out = lp(hp(rng.standard_normal(n), 80), 500) * .12
    for t0 in np.sort(rng.uniform(0, d, int(d * 26))):
        k = int(t0 * SR); m = int(.012 * SR)
        if k + m < n: out[k:k+m] += hp(rng.standard_normal(m), 1500) * np.exp(-np.arange(m) / (.002 * SR)) * rng.uniform(.2, 1)
    return out * g

def shaker(g=1.0):
    t = tt(.09); return bp(rng.standard_normal(len(t)), 5000, 12000) * np.minimum(1, t / .01) * np.exp(-t / .03) * g

def sub(d, f=36.7, g=1.0):
    t = tt(d); return np.sin(2*np.pi*f*t) * np.exp(-t / (d * .45)) * np.minimum(1, t / .005) * g

def chime(g=1.0):
    t = tt(1.6)
    s = sum(a * np.sin(2*np.pi*f*t) * np.exp(-t / dcy) for f, a, dcy in [(1174.7, 1, .7), (1760, .5, .45), (2349.3, .3, .3), (2637, .2, .2)])
    return s * np.minimum(1, t / .002) * g

# the 6/8 darbouka bar (as in the teaser): D . T K D T  +  a shaker on every eighth
GROOVE = [('D', 1), (None, 0), ('T', .7), ('K', .45), ('D', .7), ('T', .6)]

def groove_bar(m, t0, g=1.0, filt=False, until=99):
    for k, (kind, gg) in enumerate(GROOVE):
        tk = t0 + k * E
        if tk >= until: break
        if kind:
            x = doum(gg) if kind == 'D' else tek(gg, 1.0 if kind == 'T' else .8)
            if filt: x = lp(x, 1400)
            m.add(tk, x, .72 * g, .15 if kind == 'K' else -.1)
        if not filt: m.add(tk, shaker(.6 if k % 2 else 1), .16 * g, .45)

def phrase(m, t0, notes, g=.3, pan=.25, step=E, d=1.3):
    for j, nm in enumerate(notes):
        if nm: m.add(t0 + j * step, pluck(HJ[nm], d, bright=.5), g, pan)

def cut_whoosh(m, t):
    m.add(t - .16, whoosh(.3, 900, 9000), .32)

def build():
    m = Mix(END)
    T = {k: b(n) for k, n in dict(caravan=4, girls=7, palms=10, ripples=13, fire=15, stars=18, sunset=21, info=24, cta=32).items()}

    # ---- hook (0 -> 2.13): wind, footsteps, POV pluck, caption scribble, riser into the drop
    w = wind(T['caravan'] + .4); fo = np.minimum(1, (T['caravan'] + .4 - tt(T['caravan'] + .4)) / .4)
    m.add(0, w * np.minimum(1, tt(len(w) / SR) / .25) * fo, 1.5)
    m.add(0, lp(drone(T['caravan'] + .3), 500), .55)
    for k in range(4): m.add(b(k) + .05, lp(paper(.8), 900), .8, -.3 if k % 2 else .3)
    m.add(.12, woodblock(.8), .32); m.add(.12, pluck(HJ['D3'], 2.2, bright=.45), .36, -.2)
    m.add(.45, whoosh(.55, 1500, 6000), .14)
    phrase(m, .9, ['F#3', 'G3', 'A3'], g=.24, pan=.2, step=E, d=1.4)
    m.add(T['caravan'] - 1.25, riser(1.25), .5)
    m.add(T['caravan'] - .12, whoosh(.12, 6000, 600), .25)

    # ---- montage (2.13 -> 6.93): three bars, cuts on the downbeats
    m.add(T['caravan'], boom(1.5, 96, 34), 1.0); m.add(T['caravan'], sub(1.4), .6)
    m.add(T['caravan'], drone(T['ripples'] - T['caravan'] + .6), .5)
    mel = [['D4', None, 'C4', 'Bb3', 'A3', None], ['A3', None, 'Bb3', 'C4', 'D4', None], ['F#4', None, 'Eb4', 'D4', 'C4', 'D4']]
    bass = ['D2', 'G2', 'A2']
    for i in range(3):
        t0 = T['caravan'] + i * BAR
        groove_bar(m, t0)
        m.add(t0, pluck(HJ[bass[i]], 1.6, bright=.35), .5, -.1); m.add(t0, sub(.6, HJ[bass[i]] / 2), .35)
        phrase(m, t0 + .02, mel[i], g=.27, pan=.25)
        if i: cut_whoosh(m, t0)
    # ripples (6.93 -> 8.0): drums out, a darbouka roll that speeds up into the night
    cut_whoosh(m, T['ripples']); m.add(T['ripples'], boom(.9, 120, 50), .45)
    m.add(T['ripples'], whoosh(1.0, 300, 2500), .25, -.3)
    roll = np.cumsum(np.linspace(.13, .045, 16)); roll = roll[roll < T['fire'] - T['ripples'] - .03]
    for k, r in enumerate(roll): m.add(T['ripples'] + .1 + r, tek(.35 + .65 * k / len(roll), .9), .5, (-1) ** k * .3)
    m.add(T['fire'] - .55, riser(.55), .35)

    # ---- night (8.0 -> 11.2): fire, a filtered groove, high plucks under the stars
    m.add(T['fire'], boom(1.6, 85, 32), .85); m.add(T['fire'], sub(1.6), .5)
    m.add(T['fire'], crackle(T['sunset'] - T['fire'] + .3), .55, .2)
    m.add(T['fire'], lp(drone(T['sunset'] - T['fire'] + .4), 400), .55)
    for i in range(2):
        t0 = T['fire'] + i * BAR
        groove_bar(m, t0, g=.8, filt=True)
        m.add(t0, pluck(HJ['D2'], 1.8, bright=.3), .45)
    phrase(m, T['fire'] + .05, ['D3', None, 'Eb3', None, 'D3', None], g=.26, pan=-.2, d=1.6)
    cut_whoosh(m, T['stars'])
    phrase(m, T['stars'] + .05, ['D5', None, 'A4', None, 'F#4', None], g=.18, pan=.35, d=1.8)
    phrase(m, T['stars'] + BAR / 2 + .05, ['G4', None, 'Eb4'], g=.15, pan=-.35, d=1.8)
    m.add(T['stars'], chime(.5), .12, .4)

    # ---- sunset (11.2 -> 12.8): full groove again
    cut_whoosh(m, T['sunset']); m.add(T['sunset'], boom(.9, 110, 45), .55)
    groove_bar(m, T['sunset']); m.add(T['sunset'], pluck(HJ['D2'], 1.6, bright=.35), .5)
    phrase(m, T['sunset'] + .02, ['A3', 'Bb3', 'C4', 'Bb3', 'A3', 'F#3'], g=.27, pan=.25)
    m.add(T['info'] - .5, whoosh(.5, 400, 7000), .35)

    # ---- facts (12.8 -> 17.07): groove continues lighter, a tick per row, a chord on the price
    m.add(T['info'], boom(1.3, 100, 40), .8); m.add(T['info'], sub(1.2), .45)
    m.add(T['info'], drone(T['cta'] - T['info'] + .3), .42)
    for i in range(int((T['cta'] - T['info']) / BAR) + 1):
        groove_bar(m, T['info'] + i * BAR, g=.6, until=T['cta'] - .55)
    m.add(T['info'] + .05, pluck(HJ['D3'], 1.8, bright=.45), .3)
    m.add(T['info'] + .4, paper(1), .3)
    for k in range(4):
        st = T['info'] + .7 + k * BEAT
        m.add(st, woodblock(1), .42, -.3 + .2 * k); m.add(st, pluck(HJ[['D4', 'F#4', 'A4', 'C5'][k]], .9, bright=.55), .2, .2)
    ps = T['info'] + .7 + 4 * BEAT
    m.add(ps, boom(.8, 140, 60), .55)
    for j, nm in enumerate(['D3', 'F#3', 'A3', 'D4']): m.add(ps + j * .025, pluck(HJ[nm], 1.6, bright=.5), .28, -.3 + .2 * j)
    m.add(ps, chime(1), .14, .2)
    m.add(T['cta'] - 1.07, riser(1.07), .6)
    m.add(T['cta'] - .1, whoosh(.1, 7000, 800), .3)

    # ---- call to action (17.07 -> 24.0): the big hit, groove at full, QR chime, cadence, wind
    m.add(T['cta'], boom(2.2, 110, 30), 1.1); m.add(T['cta'], sub(2.0, 36.7), .7)
    m.add(T['cta'], hp(whoosh(.8, 6000, 2000), 3000), .25)
    m.add(T['cta'] + .2, boom(.8, 160, 70), .45)                      # «سجّل توّا!» pops
    m.add(T['cta'], drone(END - T['cta']), .5)
    n_bars = int((END - T['cta']) / BAR) + 1
    cad = [['D4', None, 'C4', 'Bb3', 'A3', None], ['A3', 'Bb3', 'C4', 'D4', None, None],
           ['F#4', None, 'Eb4', 'D4', 'C4', 'Bb3'], ['A3', None, 'F#3', 'Eb3', 'D3', None], [None] * 6]
    for i in range(n_bars):
        t0 = T['cta'] + i * BAR
        if t0 > END - 1.2: break
        groove_bar(m, t0, g=1.0 if i < 3 else .7, until=END - 1.25)
        m.add(t0, pluck(HJ[['D2', 'G2', 'A2', 'D2', 'D2'][i]], 1.6, bright=.35), .5, -.1)
        phrase(m, t0 + .02, cad[i], g=.26, pan=.25)
    m.add(T['cta'] + .85, chime(1), .2, .1); m.add(T['cta'] + .85, woodblock(1), .35)   # the QR code lands
    m.add(T['cta'] + 1.45, whoosh(.4, 700, 5000), .25, -.2); m.add(T['cta'] + 1.5, paper(1), .3)
    # final cadence: the last downbeat rings out
    last = T['cta'] + 4 * BAR
    m.add(last, boom(1.8, 90, 32), .7)
    for j, nm in enumerate(['D2', 'A2', 'D3', 'F#3', 'A3', 'D4']): m.add(last + j * .03, pluck(HJ[nm], 2.4, bright=.45), .3, -.3 + .12 * j)
    wd = END - last + .2; w = wind(wd); m.add(last + .2, w * np.minimum(1, tt(wd) / 1.0), .8)   # the wind of the opening returns

    L, R = m.L[:int(END * SR)], m.R[:int(END * SR)]
    st = np.stack([L, R], 1)
    st = np.tanh(st / (np.abs(st).max() * .6)); st /= np.abs(st).max(); st *= .89
    fi = np.minimum(1, tt(END)[:len(st)] / .02)[:, None]; st *= fi
    return st

def main():
    st = build()
    out = HERE / '_build' / 'reel-sound.wav'
    with wave.open(str(out), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype('<i2').tobytes())
    print('wrote', out.name, f'{len(st)/SR:.2f}s')

if __name__ == '__main__':
    main()
