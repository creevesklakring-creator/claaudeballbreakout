"""Original stand-in sound effects (synthesized, no samples): a short cartoon 'oof' grunt for sword hits
and a falling cartoon scream for knockouts. Replace with Carter's own oof.wav / wilhelm.wav if he supplies them."""
import numpy as np, wave, os, sys
from scipy.signal import lfilter
SR = 44100
def reson(x, f, bw):
    r = np.exp(-np.pi * bw / SR); th = 2 * np.pi * f / SR
    return lfilter([1 - r], [1, -2 * r * np.cos(th), r * r], x)
def voice(f0, formants, dur, breath=0.05, seed=0):
    n = int(dur * SR); t = np.arange(n) / SR
    f0 = np.interp(t, np.linspace(0, dur, len(f0)), f0)
    ph = np.cumsum(f0) / SR
    src = 2 * (ph % 1) - 1                      # sawtooth glottal source
    src += breath * np.random.default_rng(seed).standard_normal(n)
    y = sum(a * reson(src, f, bw) for f, bw, a in formants)
    return y
def save(name, y):
    y = y / (np.abs(y).max() + 1e-9) * 0.9
    with wave.open(os.path.join(os.path.dirname(__file__), name), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype(np.int16).tobytes())
# oof: quick low "oo" grunt, pitch drops
d = 0.32; n = int(d * SR); t = np.arange(n) / SR
y = voice([170, 150, 115, 95], [(320, 80, 1.0), (800, 120, .5), (2300, 200, .12)], d, .08, 1)
env = np.minimum(t / .012, 1) * np.exp(-np.maximum(t - .06, 0) * 9)
save("oof.wav", np.tanh(2.2 * y / (np.abs(y).max() + 1e-9)) * env)
# scream: rising then long falling "aaah" with vibrato
d = 1.15; n = int(d * SR); t = np.arange(n) / SR
f0 = np.interp(t, [0, .12, .35, 1.15], [420, 820, 760, 300]) * (1 + .035 * np.sin(2 * np.pi * 6.5 * t))
y = voice(f0, [(850, 110, 1.0), (1250, 130, .7), (2600, 220, .3), (3400, 300, .12)], d, .12, 2)
env = np.minimum(t / .04, 1) * np.clip((d - t) / .35, 0, 1)
save("wilhelm.wav", np.tanh(1.6 * y / (np.abs(y).max() + 1e-9)) * env)
