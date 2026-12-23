"""Short sound effects only (no music, no drone), placed on the cues the scene reports.

    python sfx.py <reel-folder> <duration-seconds>
"""
import json
import sys
import wave
from pathlib import Path

import numpy as np

SR = 48000
rng = np.random.default_rng(8)


def t_(sec):
    return np.arange(int(SR * sec)) / SR


def noise(sec):
    return rng.standard_normal(int(SR * sec))


def band(x, lo, hi):
    f = np.fft.rfft(x)
    freq = np.fft.rfftfreq(len(x), 1 / SR)
    f[(freq < lo) | (freq > hi)] = 0
    return np.fft.irfft(f, len(x))


def env(sec, attack, decay):
    t = t_(sec)
    return np.clip(t / attack, 0, 1) * np.exp(-np.maximum(t - attack, 0) / decay)


def norm(x, peak):
    return x / (np.max(np.abs(x)) + 1e-9) * peak


def paper():
    grain = band(noise(.38), 1500, 9000) * (.6 + .4 * np.sin(t_(.38) * 2 * np.pi * 23) ** 2)
    return norm(grain * env(.38, .06, .1), .22)


def whoosh():
    t = t_(.55)
    return norm(band(noise(.55), 180, 2600) * np.sin(np.pi * t / .55) ** 2.2, .26)


def page():
    return norm(band(noise(.45), 700, 7000) * np.sin(np.pi * t_(.45) / .45) ** 3, .24)


def stamp():
    t = t_(.4)
    low = np.sin(2 * np.pi * (95 - 70 * t) * t) * np.exp(-t / .09)
    hit = band(noise(.4), 300, 3500) * np.exp(-t / .018)
    return norm(low * 1.3 + hit * .5, .62)


def tick():
    t = t_(.07)
    return norm(np.sin(2 * np.pi * 1700 * t) * np.exp(-t / .008) + band(noise(.07), 2000, 6000) * np.exp(-t / .006), .16)


def pop():
    t = t_(.16)
    return norm(np.sin(2 * np.pi * (520 + 900 * t) * t) * env(.16, .004, .04), .2)


def key():
    t = t_(.05)
    click = band(noise(.05), 1800 + rng.uniform(-300, 500), 5200) * np.exp(-t / .005)
    body = np.sin(2 * np.pi * rng.uniform(180, 240) * t) * np.exp(-t / .012)
    return norm(click + body * .5, rng.uniform(.09, .14))


def draw():
    t = t_(.9)
    scratch = band(noise(.9), 2500, 7500) * (.55 + .45 * np.sin(2 * np.pi * 11 * t))
    return norm(scratch * env(.9, .08, .42), .1)


def wings():
    t = t_(1.3)
    x = band(noise(1.3), 70, 600) * np.clip(np.sin(2 * np.pi * 2.6 * t), 0, 1) ** 2
    return norm(x * np.sin(np.pi * t / 1.3), .3)


def bell():
    t = t_(1.5)
    x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in ((1318.5, 1, .42), (1975.5, .5, .3), (2637, .22, .2)))
    return norm(x * np.clip(t / .004, 0, 1), .2)


def rip():
    grain = band(noise(.5), 1200, 8000) * (rng.random(int(SR * .5)) ** 3)
    return norm(grain * env(.5, .02, .16), .3)


def drop():
    t = t_(.14)
    return norm(np.sin(2 * np.pi * (900 + 2600 * t) * t) * env(.14, .002, .025), .12)


def thunder():
    t = t_(1.6)
    rumble = band(noise(1.6), 30, 220) * (.6 + .4 * np.sin(2 * np.pi * 5.3 * t))
    return norm(rumble * env(1.6, .03, .45), .45)


MAKE = {f.__name__: f for f in (paper, whoosh, page, stamp, tick, pop, key, draw, wings, bell, rip, drop, thunder)}


def main(folder, duration):
    folder = Path(folder)
    mix = np.zeros(int(SR * duration))
    for cue in json.loads((folder / 'sfx.json').read_text(encoding='utf-8')):
        maker = MAKE.get(cue['type'])
        a = int(cue['t'] * SR)
        if maker is None or a >= len(mix) or a < 0:
            continue
        s = maker()[: len(mix) - a]
        mix[a:a + len(s)] += s
    mix = np.clip(mix, -.89, .89)
    with wave.open(str(folder / 'sfx.wav'), 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())


if __name__ == '__main__':
    main(sys.argv[1], float(sys.argv[2]))
