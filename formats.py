"""More sportsballbreakout formats: paint war, ring escape, plinko race, battle royale.
Usage: python3 formats.py config.json out.mp4   (config has "format")
"""
import json, math, random, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw
import render_duel as rd
from render_duel import hexc, lighten, text, fit_text, font, make_ball

W, H, FPS, DUR = 1080, 1920, 30, 60
NF = FPS * DUR
TS = 1.0
WHITE = (255, 255, 255, 255)
GOLD = (255, 212, 59, 255)


# ---------------- shared ----------------
def field_bg(header_h=640):
    bg = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(bg)
    for i, y in enumerate(range(0, H, 120)):
        d.rectangle((0, y, W, y + 120), fill=(46, 128, 46, 255) if i % 2 else (52, 140, 52, 255))
        d.rectangle((0, y - 2, W, y + 2), fill=(255, 255, 255, 90))
    for y in range(0, H, 30):
        for x in (24, W - 54):
            d.rectangle((x, y, x + 30, y + 3), fill=(255, 255, 255, 120))
    bg.alpha_composite(Image.new("RGBA", (W, header_h), (14, 48, 22, 236)))
    d.rectangle((0, header_h - 4, W, header_h + 2), fill=(8, 28, 12, 255))
    return bg, d


def versus_header(d, cfg, y_names=345):
    L, Rr = cfg["left"], cfg["right"]
    text(d, (W // 2, 272), cfg["title"], 42, hexc("#FFD43B"))
    lc, rc = lighten(hexc(L["color"]), .25), lighten(hexc(Rr["color"]), .25)
    rd.versus_line(d, y_names, L["name"], Rr["name"], lc, rc)
    text(d, (W // 2, 420), cfg["subline"], fit_text(cfg["subline"], 800, 42), WHITE, stroke=5)
    if cfg.get("info"):
        text(d, (W // 2, 465), cfg["info"], fit_text(cfg["info"], 800, 30), hexc("#BFE8C4"), stroke=4)


def win_banner(d, f, f_win, spec, end_line, y=568):
    k = min(1, (f - f_win) / 8)
    wc = hexc(spec["color"])
    bw, bh = int(720 * (.85 + .15 * k)), int(132 * (.85 + .15 * k))
    d.rounded_rectangle((W // 2 - bw // 2, y - bh // 2, W // 2 + bw // 2, y + bh // 2), 26, fill=wc,
                        outline=(10, 14, 20, 255), width=8)
    t1 = spec.get("win_text") or spec["name"] + (" WIN!" if spec["kind"] == "logo" else " WINS!")
    text(d, (W // 2, y - 22), t1, fit_text(t1, bw - 60, 58), WHITE, stroke=7)
    text(d, (W // 2, y + 33), end_line, fit_text(end_line, bw - 60, 34), (255, 230, 120, 255), stroke=5)


def confetti(rng, x, y, cols, n=80):
    out = []
    for _ in range(n):
        a = rng.uniform(0, 2 * math.pi); s = rng.uniform(4, 22)
        out.append([x, y, math.cos(a) * s, math.sin(a) * s - 6, rng.randint(18, 40), rng.choice(cols)])
    return out


def step_particles(d, parts):
    for p in parts:
        p[0] += p[2]; p[1] += p[3]; p[3] += .6; p[4] -= 1
        if p[4] > 0:
            d.ellipse((p[0] - 8, p[1] - 8, p[0] + 8, p[1] + 8), fill=p[5])
    return [p for p in parts if p[4] > 0]


_PENTA = [0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24]
_sfx_cache = {}


def sfx_sound(name, k, sr=44100):
    """Satisfying bounce sounds, varied per bounce k (pitch walks a pentatonic scale up and down)."""
    walk = _PENTA + _PENTA[-2:0:-1]
    semi = walk[k % len(walk)]
    key = (name, semi)
    if key in _sfx_cache:
        return _sfx_cache[key]
    rg = np.random.default_rng(1000 + semi)
    r = 2 ** (semi / 12)
    def tt(sec):
        return np.arange(int(sr * sec)) / sr
    if name == "sfx_marble":  # BANNED by Carter Dec 14 (hurt his ears): play the soft wood knock instead
        name = "sfx_wood"
    if name == "sfx_marble":
        t = tt(.18); f0 = 2400 * r ** .5
        s = (np.sin(2 * np.pi * f0 * t) + .6 * np.sin(2 * np.pi * f0 * 1.51 * t) + .3 * np.sin(2 * np.pi * f0 * 2.37 * t)) * np.exp(-t * 38)
        s[:int(sr * .002)] += rg.standard_normal(int(sr * .002)) * .8
    elif name == "sfx_pop":
        t = tt(.09); f = (380 * r) * (1 + 2.2 * t / .09)
        s = np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t * 45) * np.minimum(1, t * 3000)
    elif name == "sfx_drop":
        t = tt(.22); f = (900 * r) * np.exp(-t * 9) + 500 * r
        s = np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t * 20) * np.minimum(1, t * 2000)
    elif name == "sfx_chime":
        t = tt(1.1); f0 = 880 * r
        s = sum(a * np.sin(2 * np.pi * f0 * m * t) * np.exp(-t * d) for m, a, d in ((1, 1, 4), (2.76, .45, 7), (5.4, .2, 11), (8.93, .08, 16)))
        s *= np.minimum(1, t * 800)
    elif name == "sfx_kalimba":
        t = tt(.7); f0 = 523 * r
        s = (np.sin(2 * np.pi * f0 * t) * np.exp(-t * 6) + .35 * np.sin(2 * np.pi * f0 * 3.9 * t) * np.exp(-t * 22)
             + .15 * np.sin(2 * np.pi * f0 * 6.2 * t) * np.exp(-t * 40)) * np.minimum(1, t * 1500)
    elif name == "sfx_wood":
        t = tt(.12); f0 = 760 * r ** .6
        s = (np.sin(2 * np.pi * f0 * t) + .4 * np.sin(2 * np.pi * f0 * 2.6 * t)) * np.exp(-t * 55)
        s[:int(sr * .003)] += rg.standard_normal(int(sr * .003)) * .6
    else:  # sfx_tap
        from scipy.signal import butter, lfilter as _lf2
        t = tt(.08); bb, aa = butter(2, [min(.95, 1800 * r / (sr / 2)), min(.99, 5200 * r / (sr / 2))], btype="band")
        s = _lf2(bb, aa, rg.standard_normal(len(t))) * np.exp(-t * 70)
    s = s / (np.abs(s).max() + 1e-9)
    _sfx_cache[key] = s.astype(np.float32)
    return _sfx_cache[key]


def write_audio(path, sounds, dur=None):
    dur = dur or DUR
    """sounds: list of (frame, kind, gain)"""
    sr = 44100
    out = np.zeros(int(sr * dur), dtype=np.float32)
    t = np.arange(int(sr * .4)) / sr
    rg = np.random.default_rng(1)
    bank = {
        "hit": np.sin(2 * np.pi * (140 * np.exp(-t * 9)) * t) * np.exp(-t * 14),
        "tick": np.sin(2 * np.pi * 900 * t) * np.exp(-t * 60),
        "pop": np.sin(2 * np.pi * (600 + 900 * t) * t) * np.exp(-t * 25),
        "whoosh": rg.standard_normal(len(t)) * np.exp(-((t - .12) / .07) ** 2),
        "coin": (np.sin(2 * np.pi * 988 * t) * (t < .07) + np.sin(2 * np.pi * 1319 * t) * (t >= .07)) * np.exp(-t * 9),
    }
    bt = np.arange(int(sr * 1.2)) / sr
    bank["boom"] = (np.sin(2 * np.pi * 55 * bt) + rg.standard_normal(len(bt)) * .5) * np.exp(-bt * 4)
    jt = np.arange(int(sr * .9)) / sr
    jing = np.zeros(len(jt))
    for k, fr in enumerate((523, 659, 784, 1047)):
        s = int(k * .12 * sr)
        jing[s:] += np.sin(2 * np.pi * fr * jt[:len(jt) - s]) * np.exp(-jt[:len(jt) - s] * 6)
    bank["jingle"] = jing
    zt = np.arange(int(sr * .45)) / sr
    buzz = np.sign(np.sin(2 * np.pi * 95 * zt)) * .5 + np.sign(np.sin(2 * np.pi * 143 * zt)) * .3
    crack = rg.standard_normal(len(zt)) * (rg.random(len(zt)) < .35)
    zap = (buzz * (1 + .8 * np.sin(2 * np.pi * 31 * zt)) * .5 + crack) * np.exp(-zt * 9)
    zap[:int(sr * .012)] += rg.standard_normal(int(sr * .012)) * 1.5
    bank["zap"] = zap
    ht = np.arange(int(sr * 2.4)) / sr
    horn = np.zeros(len(ht))
    for fr in (174.6, 220.0, 261.6, 349.2):
        for k in range(1, 9):
            horn += np.sin(2 * np.pi * fr * k * ht * (1 + .002 * np.sin(2 * np.pi * 5 * ht))) / k ** 1.1
    horn *= np.minimum(1, ht / .06) * np.clip((2.4 - ht) / .35, 0, 1)
    # arena goal horn: low, buzzy, distorted chord, 3.5s
    ht = np.arange(int(sr * 3.5)) / sr
    horn = np.zeros(len(ht))
    for fr in (110.0, 138.6, 164.8, 220.0):
        ph = 2 * np.pi * fr * ht * (1 + .004 * np.sin(2 * np.pi * 4.5 * ht))
        horn += 2 * ((ph / (2 * np.pi)) % 1) - 1          # sawtooth
    horn *= np.minimum(1, ht / .04) * np.clip((3.5 - ht) / .4, 0, 1)
    bank["horn"] = np.tanh(horn * 1.8) * .9
    # siren wail: sweeps up and down
    st = np.arange(int(sr * 3.5)) / sr
    sf = 750 + 450 * np.sin(2 * np.pi * 1.1 * st - np.pi / 2)
    sir = np.sign(np.sin(2 * np.pi * np.cumsum(sf) / sr)) * .6 + np.sin(2 * np.pi * np.cumsum(sf) / sr) * .4
    sir *= np.minimum(1, st / .1) * np.clip((3.5 - st) / .4, 0, 1)
    bank["siren"] = sir
    from scipy.signal import butter, lfilter as _lf
    ct = np.arange(int(sr * 3.2)) / sr
    bb, aa = butter(2, [350 / (sr / 2), 3200 / (sr / 2)], btype="band")
    cheer = _lf(bb, aa, rg.standard_normal(len(ct)))
    cheer *= np.minimum(1, ct / .5) * np.exp(-np.maximum(0, ct - 1.0) * 1.3) * (1 + .3 * np.sin(2 * np.pi * 3.1 * ct))
    bank["cheer"] = cheer / (np.abs(cheer).max() + 1e-9)
    pt = np.arange(int(sr * .18)) / sr
    bank["boards"] = (np.sin(2 * np.pi * (90 * np.exp(-pt * 6)) * pt) + .5 * rg.standard_normal(len(pt)) * np.exp(-pt * 60)) * np.exp(-pt * 22)
    bank["clack"] = (np.sin(2 * np.pi * 1400 * pt) * .6 + rg.standard_normal(len(pt))) * np.exp(-pt * 70)
    nt = np.arange(int(sr * .9)) / sr
    from scipy.signal import lfilter

    def yell(seed, power=1.0):
        r = np.random.default_rng(seed)
        dur = r.uniform(.38, .62) * (0.9 + .25 * power)
        tt = np.arange(int(sr * dur)) / sr
        base = r.uniform(115, 165)
        f0 = base * (1 + .35 * np.sin(np.pi * np.minimum(1, tt / dur * 1.1)) ** .7) * (1 + .03 * np.sin(2 * np.pi * 6 * tt))
        f0 *= 1 + .01 * r.standard_normal(len(tt)).cumsum() / np.sqrt(np.arange(1, len(tt) + 1))
        ph = np.cumsum(f0) / sr
        src = sum(np.sin(2 * np.pi * k * ph) / k ** .9 for k in range(1, 36))
        src += r.standard_normal(len(tt)) * .35
        y = np.zeros(len(tt))
        vowel = r.choice([(760, 1200, 2550), (700, 1100, 2450), (640, 1250, 2600)])
        for fc, bw, gain in ((vowel[0], 110, 1.0), (vowel[1], 140, .7), (vowel[2], 200, .35), (3400, 300, .15)):
            rr_ = np.exp(-np.pi * bw / sr); th = 2 * np.pi * fc / sr
            y += gain * lfilter([1 - rr_], [1, -2 * rr_ * np.cos(th), rr_ * rr_], src)
        env = np.minimum(1, tt / .025) * np.clip((dur - tt) / (dur * .45), 0, 1) ** 1.3
        y = np.tanh(y * env * (1.4 + .9 * power)) * env
        return y / (np.abs(y).max() + 1e-9)

    _fc = {}

    def file_snd(spec):
        if spec not in _fc:
            path, _, cut = spec.partition("@")
            w_ = wave.open(path); x_ = np.frombuffer(w_.readframes(w_.getnframes()), np.int16).astype(np.float32) / 32768
            if cut:
                n_ = int(float(cut) * sr); x_ = x_[:n_].copy(); fo = int(.35 * sr)
                x_[-fo:] *= np.linspace(1, 0, fo)
            _fc[spec] = x_ / (np.abs(x_).max() + 1e-9)
        return _fc[spec]

    for f, kind, g in sounds:
        if kind.startswith("file:"):
            snd = file_snd(kind[5:])
            i = int(f / FPS * sr); n = min(len(snd), len(out) - i)
            if n > 0:
                out[i:i + n] += snd[:n] * g
            continue
        if kind.startswith("yell:"):
            sd, pw = kind[5:].split(",")
            snd = yell(int(sd), float(pw))
            i = int(f / FPS * sr); n = min(len(snd), len(out) - i)
            if n > 0:
                out[i:i + n] += snd[:n] * g
            continue
        if kind.startswith("sfx:"):
            _, nm, kk = kind.split(":")
            snd = sfx_sound(nm, int(kk), sr)
            i = int(f / FPS * sr); n = min(len(snd), len(out) - i)
            if n > 0:
                out[i:i + n] += snd[:n] * g
            continue
        if kind.startswith("note:"):
            fr = float(kind[5:])
            snd = (np.sin(2 * np.pi * fr * nt) + .45 * np.sin(4 * np.pi * fr * nt) * np.exp(-nt * 6)
                   + .2 * np.sin(6 * np.pi * fr * nt) * np.exp(-nt * 9)) * np.exp(-nt * 4.5) * np.minimum(1, nt * 400)
        else:
            snd = bank[kind]
        i = int(f / FPS * sr); n = min(len(snd), len(out) - i)
        if n > 0:
            out[i:i + n] += snd[:n] * g
    out /= max(1e-6, np.abs(out).max()) / .8
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes((out * 32767).astype(np.int16).tobytes())


class Writer:
    def __init__(self, out_path, sounds, dur=None):
        dur = dur or DUR
        self.wav = out_path.replace(".mp4", ".wav")
        write_audio(self.wav, sounds, dur)
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                                   "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", self.wav,
                                   "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                                   "-c:a", "aac", "-b:a", "160k", "-t", str(dur), "-movflags", "+faststart", out_path],
                                  stdin=subprocess.PIPE)

    def put(self, im):
        self.p.stdin.write(im.convert("RGB").tobytes())

    def close(self):
        self.p.stdin.close(); self.p.wait()
        import os; os.remove(self.wav)


def timer_text(d, f, end_f, xy=(W // 2, 1440)):
    s = max(0, math.ceil((end_f - f) / FPS))
    text(d, xy, f"0:{s:02d}", 64, WHITE, stroke=7)


# ---------------- PAINT WAR ----------------
def paint_war(cfg, out):
    AR = tuple(cfg.get("arena", (120, 640, 960, 1480))); R = cfg.get("ball_r", 84); CELL = cfg.get("cell", 20)
    gw, gh = (AR[2] - AR[0]) // CELL, (AR[3] - AR[1]) // CELL
    winner = 0 if cfg["winner"] == "left" else 1
    END = int(cfg.get("play_sec", 54) * FPS); TOTAL = END + int(cfg.get("outro_sec", 6) * FPS)
    rd.R = R; rd.AR = AR; rd.NF = TOTAL + 5
    yy, xx = np.mgrid[0:gh, 0:gw]
    cx_cells = AR[0] + (xx + .5) * CELL; cy_cells = AR[1] + (yy + .5) * CELL

    def run(seed, bias):
        pos, hits, walls = rd.simulate(seed)
        own = -np.ones((gh, gw), np.int8)
        hist = []
        for f in range(END):
            for i in range(2):
                pr = (R + 18) * (bias if i == winner else 1.0)
                px, py = pos[f][i]
                own[(cx_cells - px) ** 2 + (cy_cells - py) ** 2 < pr * pr] = i
            hist.append(((own == 0).mean(), (own == 1).mean()))
        return pos, hits, walls, hist

    best = None
    # Dec 25: bias is ALWAYS 1.0 now (same brush size for both). The old search could give the winner a 6-12% bigger brush, a hidden boost
    # that breaks the equal-rules rule. The winner comes only from the seed.
    for seed in range(cfg.get("seed", 1), cfg.get("seed", 1) + cfg.get("tries", 400)):
        for bias in (1.0,):
            pos, hits, walls, hist = run(seed, bias)
            fw, fl = hist[-1][winner], hist[-1][1 - winner]
            led = any(hist[f][1 - winner] > hist[f][winner] + .03 for f in range(int(.25 * END), int(.75 * END)))
            if fw > fl and .52 <= fw / (fw + fl) <= .60 and led:
                best = (seed, bias); break
        if best:
            break
    seed, bias = best
    pos, hits, walls = rd.simulate(seed)
    sides = [cfg["left"], cfg["right"]]
    balls = [make_ball(s, R) for s in sides]
    pcols = [np.array(lighten(hexc(s["color"]), .1)[:3], np.uint8) for s in sides]
    v2 = cfg.get("layout") == "v2"
    neutral = np.array(([20, 20, 24] if cfg.get("bg") in ("court", "steel") else [30, 34, 48]) if v2 else [44, 120, 46], np.uint8)
    bgk = cfg.get("bg")
    if bgk == "court":
        bg, d = court_bg(header_h=600)
    elif bgk == "steel":
        bg, d = steel_bg(header_h=600)
    elif bgk == "darkfield":
        from PIL import ImageEnhance
        bg, d = field_bg(header_h=600)
        bg = ImageEnhance.Brightness(bg.convert("RGB")).enhance(.5).convert("RGBA"); d = ImageDraw.Draw(bg)
        d.rectangle((0, 0, W, 600), fill=(8, 10, 12, 255)); d.rectangle((0, 592, W, 600), fill=(200, 24, 36, 255))
    elif bgk == "plain":   # PPC: ppc.py patches field_bg to its violet background; also make the unpainted floor dark violet, not grass
        bg, d = field_bg(header_h=600 if v2 else 640); neutral = np.array([34, 18, 56], np.uint8)
    else:
        bg, d = field_bg(header_h=600 if v2 else 640)
    if v2:
        text(d, (W // 2, 205), cfg["title"], fit_text(cfg["title"], 880, 72), hexc("#FFD43B"), stroke=8, sfill=(0, 0, 0, 255))
        lc, rc = lighten(hexc(sides[0]["color"]), .2), lighten(hexc(sides[1]["color"]), .2)
        rd.versus_line(d, 295, sides[0]["name"], sides[1]["name"], lc, rc, maxw=880)
        text(d, (W // 2, 372), cfg["rules"], fit_text(cfg["rules"], 880, 46), WHITE, stroke=6, sfill=(0, 0, 0, 255))
    else:
        versus_header(d, cfg)
    d.rectangle((AR[0] - 12, AR[1] - 12, AR[2] + 12, AR[3] + 12), fill=(34, 38, 48, 255))  # Dec 25: lighter slate (TikTok blocking)
    sounds = [(f, "hit", .8) for f, _ in hits if f < END] + [(w, "tick", .1) for w in walls if w < END]
    sounds += [(END, "boom", .7), (END + 10, "jingle", .6)]
    wr = Writer(out, sounds, dur=TOTAL / FPS)
    own = -np.ones((gh, gw), np.int8)
    rng = random.Random(4); parts = []
    for f in range(TOTAL):
        ff = min(f, END - 1)
        if f < END:
            for i in range(2):
                pr = (R + 18) * (bias if i == winner else 1.0)
                px, py = pos[f][i]
                own[(cx_cells - px) ** 2 + (cy_cells - py) ** 2 < pr * pr] = i
        frame = bg.copy(); dd = ImageDraw.Draw(frame)
        img = np.where(own[..., None] == 0, pcols[0], np.where(own[..., None] == 1, pcols[1], neutral))
        frame.paste(Image.fromarray(img.astype(np.uint8)).resize((gw * CELL, gh * CELL), Image.NEAREST), AR[:2])
        if not v2:
            for y in range(AR[1], AR[3], 84):
                dd.line((AR[0], y, AR[2], y), fill=(255, 255, 255, 50), width=2)
        p0, p1 = (own == 0).mean() * 100, (own == 1).mean() * 100
        if v2:
            bx0, bx1, by, bh = AR[0] - 12, AR[2] + 12, 412, 74
            dd.rectangle((bx0, by, bx1, by + bh), fill=(8, 10, 14, 255))
            w0 = (bx1 - bx0) * p0 / 100; w1 = (bx1 - bx0) * p1 / 100
            dd.rectangle((bx0, by, bx0 + w0, by + bh), fill=tuple(pcols[0]) + (255,))
            dd.rectangle((bx1 - w1, by, bx1, by + bh), fill=tuple(pcols[1]) + (255,))
            text(dd, (bx0 + 20, by + bh / 2), f"{p0:.1f}%", 50, WHITE, anchor="lm", stroke=6, sfill=(0, 0, 0, 255))
            text(dd, (bx1 - 20, by + bh / 2), f"{p1:.1f}%", 50, WHITE, anchor="rm", stroke=6, sfill=(0, 0, 0, 255))
            if f < END + 12:
                secs = max(0, math.ceil((END - f) / FPS))
                text(dd, (W // 2, 548), f"{secs // 60}:{secs % 60:02d}", 84, hexc("#FFD43B"), stroke=8, sfill=(0, 0, 0, 255))
            else:
                win_banner(dd, f, END + 12, sides[winner], cfg["end_line"], y=540)
        elif f < END + 15:
            bx0, bx1, by = 140, 940, 500
            dd.rounded_rectangle((bx0, by, bx1, by + 70), 35, fill=(12, 16, 22, 255))
            tot = max(p0 + p1, 1e-6)
            mid = bx0 + 6 + (bx1 - bx0 - 12) * (p0 / tot)
            dd.rounded_rectangle((bx0 + 6, by + 6, max(bx0 + 40, mid), by + 64), 29, fill=tuple(pcols[0]) + (255,))
            dd.rounded_rectangle((min(bx1 - 40, mid), by + 6, bx1 - 6, by + 64), 29, fill=tuple(pcols[1]) + (255,))
            text(dd, (bx0 + 110, by + 35), f"{p0:.0f}%", 44, WHITE, stroke=5)
            text(dd, (bx1 - 110, by + 35), f"{p1:.0f}%", 44, WHITE, stroke=5)
            text(dd, (W // 2, 610), "MOST TURF WINS | %d:%02d" % divmod(max(0, math.ceil((END - f) / FPS)), 60), 42, GOLD, stroke=5)
        else:
            win_banner(dd, f, END + 15, sides[winner], cfg["end_line"])
        for i in range(2):
            if f >= END and i != winner:
                continue
            px, py = pos[ff][i] if f < END else pos[min(f, len(pos) - 1)][i]
            frame.alpha_composite(balls[i], (int(px - R), int(py - R)))
        if f == END:
            parts = confetti(rng, W // 2, (AR[1] + AR[3]) // 2, [GOLD, WHITE, tuple(pcols[winner]) + (255,)], 140)
        parts = step_particles(dd, parts)
        wr.put(frame)
    wr.close()
    return dict(seed=seed, bias=bias, total_sec=round(TOTAL / FPS, 1), final=(round(p0, 1), round(p1, 1)))


# ---------------- RING ESCAPE ----------------
def ring_escape(cfg, out):
    C = np.array([540., 1060.]); R = 50
    RADII = [185, 293, 400]
    winner = 0 if cfg["winner"] == "left" else 1
    G = 0.32

    def sim(seed, gap_deg, record=False):
        rng = random.Random(seed)
        spins = [rng.choice([-1, 1]) * rng.uniform(.010, .022) for _ in RADII]
        rot = [rng.uniform(0, 2 * math.pi) for _ in RADII]
        gh = math.radians(gap_deg) / 2
        p = [C + np.array([-60., -40.]), C + np.array([60., -40.])]
        v = [np.array([rng.uniform(-6, 6), rng.uniform(-3, 3)]) for _ in range(2)]
        esc = [None, None]; frames = []; bounces = []; passes = []
        for f in range(NF):
            rot = [r + s for r, s in zip(rot, spins)]
            for sub in range(2):
                for i in range(2):
                    if esc[i] is not None:
                        v[i][1] += G / 2; p[i] = p[i] + v[i] / 2; continue
                    v[i][1] += G / 2
                    p[i] = p[i] + v[i] / 2
                    rel = p[i] - C; dist = np.linalg.norm(rel); n = rel / dist
                    ang = math.atan2(rel[1], rel[0])
                    for k, Rk in enumerate(RADII):
                        da = (ang - rot[k] + math.pi) % (2 * math.pi) - math.pi
                        in_gap = abs(da) < gh - R / Rk
                        if in_gap and esc[0] is None and esc[1] is None:
                            continue
                        # inside ring k hitting it
                        if dist < Rk and dist + R > Rk:
                            vn = np.dot(v[i], n)
                            if vn > 0:
                                v[i] = v[i] - 2 * vn * n
                                v[i] *= 1.0
                                if np.linalg.norm(v[i]) < 9:
                                    v[i] = v[i] / np.linalg.norm(v[i]) * 9
                                bounces.append(f)
                            p[i] = C + n * (Rk - R)
                        elif dist > Rk and dist - R < Rk:
                            vn = np.dot(v[i], n)
                            if vn < 0:
                                v[i] = v[i] - 2 * vn * n
                                bounces.append(f)
                            p[i] = C + n * (Rk + R)
                    if np.linalg.norm(p[i] - C) > RADII[-1] + R + 2:
                        esc[i] = f
                    sp = np.linalg.norm(v[i])
                    if sp > 22:
                        v[i] *= 22 / sp
                # ball-ball
                if esc[0] is None and esc[1] is None:
                    dv = p[1] - p[0]; dist = np.linalg.norm(dv)
                    if dist < 2 * R:
                        n = dv / dist; ov = 2 * R - dist
                        p[0] -= n * ov / 2; p[1] += n * ov / 2
                        u = np.dot(v[1] - v[0], n)
                        if u < 0:
                            v[0] += u * n; v[1] -= u * n
            lv = [sum(1 for Rk in RADII if np.linalg.norm(p[i] - C) > Rk) for i in range(2)]
            if record:
                frames.append(([p[0].copy(), p[1].copy()], list(rot), lv))
            if esc[0] is not None or esc[1] is not None:
                if not record:
                    break
        return esc, frames, bounces, gh, lv

    found = None
    rng0 = cfg.get("seed", 1)
    for gap in (40, 46, 52, 34):
        for seed in range(rng0, rng0 + 400):
            esc, _, _, _, lv = sim(seed, gap)
            if esc[winner] is not None and esc[1 - winner] is None and 46 * FPS <= esc[winner] <= 55 * FPS and lv[1 - winner] >= 1:
                found = (seed, gap); break
        if found:
            break
    seed, gap = found
    esc, frames, bounces, gh, _ = sim(seed, gap, record=True)
    win_f = esc[winner]
    sides = [cfg["left"], cfg["right"]]
    balls = [make_ball(s, R) for s in sides]
    bg, d = field_bg()
    versus_header(d, cfg)
    d.ellipse((C[0] - 424, C[1] - 424, C[0] + 424, C[1] + 424), fill=(14, 22, 30, 200))
    ring_cols = [hexc("#FFD43B"), hexc("#FF8A3D"), hexc("#FF4D6D"), hexc("#B15CFF"), hexc("#3DB2FF")]
    sounds = [(b, "tick", .25) for b in sorted(set(bounces)) if b < win_f][::1]
    prev = frames[0][2]
    for f in range(1, win_f):
        for i in range(2):
            if frames[f][2][i] > prev[i]:
                sounds.append((f, "pop", .7))
        prev = frames[f][2]
    sounds += [(win_f, "boom", .6), (win_f + 6, "jingle", .7)]
    wr = Writer(out, sounds)
    rng = random.Random(5); parts = []; pops = []
    prev = frames[0][2]
    for f in range(NF):
        ps, rot, lv = frames[f]
        frame = bg.copy(); dd = ImageDraw.Draw(frame)
        for k, Rk in enumerate(RADII):
            a0 = math.degrees(rot[k] + gh); a1 = math.degrees(rot[k] - gh) + 360
            dd.arc((C[0] - Rk, C[1] - Rk, C[0] + Rk, C[1] + Rk), a0, a1, fill=ring_cols[k], width=10)
        for i in range(2):
            if lv[i] > prev[i] and f < win_f:
                pops.append(dict(f0=f, x=ps[i][0], y=ps[i][1] - 50, t="BREAKOUT!" if lv[i] < 5 else "ESCAPED!"))
        prev = lv
        for i in range(2):
            x, y = ps[i]
            if -100 < y < H + 100:
                frame.alpha_composite(balls[i], (int(x - R), int(y - R)))
        for p in pops:
            age = f - p["f0"]
            if age < 24:
                text(dd, (p["x"], p["y"] - age * 2), p["t"], 44, GOLD, stroke=5)
        pops = [p for p in pops if f - p["f0"] < 24]
        if f < win_f + 10:
            for i, x in ((0, 330), (1, 750)):
                left = len(RADII) - min(lv[i], len(RADII))
                dd.rounded_rectangle((x - 190, 505, x + 190, 570), 32, fill=(12, 16, 22, 255))
                for k in range(len(RADII)):
                    cc = hexc(sides[i]["color"]) if k < len(RADII) - left else (60, 66, 76, 255)
                    cx0 = x - (len(RADII) - 1) * 75 / 2 + k * 75
                    dd.ellipse((cx0 - 22, 515, cx0 + 22, 559), fill=cc, outline=WHITE, width=3)
                text(dd, (x, 610), f"{left} RINGS LEFT" if left else "FREE!", 38, lighten(hexc(sides[i]["color"]), .4), stroke=5)
        else:
            win_banner(dd, f, win_f + 10, sides[winner], cfg["end_line"])
        if f == win_f:
            parts = confetti(rng, *ps[winner], [GOLD, WHITE, hexc(sides[winner]["color"])], 120)
        parts = step_particles(dd, parts)
        wr.put(frame)
    wr.close()
    return dict(seed=seed, gap=gap, win_sec=round(win_f / FPS, 1))


# ---------------- PLINKO RACE ----------------
def plinko(cfg, out):
    R = 38; PR = 7; G = .45
    X0, X1 = 140, 940
    TOP, ROWS, SP = 760, 7, 104; VSP = 72
    pegs = []
    for r in range(ROWS):
        y = TOP + r * VSP
        off = 0 if r % 2 == 0 else SP / 2
        x = X0 + 40 + off
        while x < X1 - 20:
            pegs.append((x, y)); x += SP
    pegs = np.array(pegs)
    SLOT_Y = TOP + ROWS * VSP + 10
    NS = 9
    VALUES = cfg.get("values", [20, 10, 5, 3, 1, 3, 5, 10, 20])
    sw = (X1 - X0) / NS
    winner = 0 if cfg["winner"] == "left" else 1
    TARGET = cfg.get("target", 100)

    def drop(x_start, seed):
        rng = random.Random(seed)
        p = np.array([x_start, 700.]); v = np.array([rng.uniform(-1, 1), 0.])
        path = []
        for f in range(300):
            for _ in range(2):
                v[1] += G / 2; p = p + v / 2
                dv = p - pegs; dist = np.hypot(dv[:, 0], dv[:, 1])
                k = np.argmin(dist)
                if dist[k] < R + PR:
                    n = dv[k] / dist[k]
                    vn = np.dot(v, n)
                    if vn < 0:
                        v = v - 1.55 * vn * n
                        v[0] += rng.uniform(-1.4, 1.4)
                    p = pegs[k] + n * (R + PR)
                if p[0] < X0 + R: p[0] = X0 + R; v[0] = abs(v[0]) * .6
                if p[0] > X1 - R: p[0] = X1 - R; v[0] = -abs(v[0]) * .6
            path.append(p.copy())
            if p[1] > SLOT_Y + 40:
                slot = int(min(NS - 1, max(0, (p[0] - X0) // sw)))
                return path, slot
        return path, int(min(NS - 1, max(0, (p[0] - X0) // sw)))

    # library of drops by landing slot
    lib = {s: [] for s in range(NS)}
    for k in range(700):
        xs = 540 + random.Random(k).uniform(-300, 300)
        path, s = drop(xs, k)
        lib[s].append(path)
    counts = np.array([len(lib[s]) for s in range(NS)], float); print("slot counts", counts.tolist())
    probs = counts / counts.sum()
    # drop schedule: alternate, every 30 frames per team, offset 15
    drops = []
    f = 15
    while f < 57 * FPS * TS:
        drops.append((f, len(drops) % 2)); f += 34
    # plan slot sequence: winner hits TARGET as late as possible but before 55s
    rng = np.random.default_rng(cfg.get("seed", 1))
    plan = None
    for _ in range(200000):
        slots = rng.choice(NS, size=len(drops), p=probs)
        sc = [0, 0]; lead_swap = False; done = None; ok = True
        land_f = []
        for j, ((fd, team), s) in enumerate(zip(drops, slots)):
            sc[team] += VALUES[s]
            if sc[0] >= TARGET or sc[1] >= TARGET:
                if team == winner and sc[1 - team] < TARGET:
                    done = j
                else:
                    ok = False
                break
            if 12 * FPS * TS < fd < 40 * FPS * TS and sc[1 - winner] > sc[winner] + 8:
                lead_swap = True
        if ok and done is not None and lead_swap:
            fland = drops[done][0] + len(lib[slots[done]][0])
            if 47 * FPS * TS <= fland <= 55 * FPS * TS and sc[1 - winner] >= .62 * TARGET:
                plan = (slots[:done + 1], done); break
    slots, done = plan
    sides = [cfg["left"], cfg["right"]]
    balls = [make_ball(s, R) for s in sides]
    events = []  # (start_f, team, path, slot)
    used = {s: 0 for s in range(NS)}
    for (fd, team), s in zip(drops[:done + 1], slots):
        path = lib[s][used[s] % len(lib[s])]; used[s] += 1
        events.append((fd, team, path, s))
    win_f = events[-1][0] + len(events[-1][2])
    bg, d = court_bg(header_h=640) if cfg.get("bg") == "court" else field_bg()
    versus_header(d, cfg)
    d.rounded_rectangle((X0 - 14, 650, X1 + 14, SLOT_Y + 150), 26, fill=(14, 22, 30, 235))
    for x, y in pegs:
        d.ellipse((x - PR, y - PR, x + PR, y + PR), fill=(235, 240, 245, 255))
    vc = {20: "#FFD43B", 10: "#FF8A3D", 5: "#FF4D6D", 3: "#B15CFF", 1: "#3DB2FF"}
    for s in range(NS):
        x0 = X0 + s * sw
        d.rounded_rectangle((x0 + 5, SLOT_Y + 50, x0 + sw - 5, SLOT_Y + 135), 14, fill=hexc(vc.get(VALUES[s], "#3DB2FF")))
        text(d, (x0 + sw / 2, SLOT_Y + 92), str(VALUES[s]), 46, WHITE, stroke=5)
        if s:
            d.rectangle((x0 - 3, SLOT_Y - 10, x0 + 3, SLOT_Y + 50), fill=(235, 240, 245, 255))
    sounds = []
    for fd, team, path, s in events:
        sounds.append((fd + len(path), "coin", .6))
        for k in range(1, len(path), 9):
            sounds.append((fd + k, "tick", .05))
    sounds += [(win_f, "boom", .5), (win_f + 6, "jingle", .7)]
    wr = Writer(out, sounds)
    score = [0, 0]; flash = {}; pops = []; parts = []; rng2 = random.Random(3)
    for f in range(NF):
        frame = bg.copy(); dd = ImageDraw.Draw(frame)
        for idx, (fd, team, path, s) in enumerate(events):
            k = f - fd
            if 0 <= k < len(path):
                x, y = path[k]
                frame.alpha_composite(balls[team], (int(x - R), int(y - R)))
            if k == len(path):
                score[team] += VALUES[s]
                flash[s] = f
                pops.append(dict(f0=f, x=X0 + s * sw + sw / 2, y=SLOT_Y + 20, t=f"+{VALUES[s]}", c=lighten(hexc(sides[team]["color"]), .3)))
        for s, f0 in flash.items():
            if f - f0 < 8:
                x0 = X0 + s * sw
                dd.rounded_rectangle((x0 + 5, SLOT_Y + 50, x0 + sw - 5, SLOT_Y + 135), 14, outline=WHITE, width=6)
        for p in pops:
            age = f - p["f0"]
            if age < 24:
                text(dd, (p["x"], p["y"] - age * 2.5), p["t"], 54, p["c"], stroke=6)
        pops = [p for p in pops if f - p["f0"] < 24]
        if f < win_f + 10:
            for i, x in ((0, 330), (1, 750)):
                dd.rounded_rectangle((x - 190, 500, x + 190, 575), 30, fill=(12, 16, 22, 255))
                fw = int(372 * min(score[i], TARGET) / TARGET)
                if fw > 20:
                    dd.rounded_rectangle((x - 186, 504, x - 186 + fw, 571), 26, fill=hexc(sides[i]["color"]))
                text(dd, (x, 538), f"{score[i]} PTS", 50, WHITE, stroke=6)
            text(dd, (W // 2, 612), f"FIRST TO {TARGET} WINS", 42, GOLD, stroke=5)
        else:
            win_banner(dd, f, win_f + 10, sides[winner], cfg["end_line"])
        if f == win_f:
            parts = confetti(rng2, W // 2, SLOT_Y, [GOLD, WHITE, hexc(sides[winner]["color"])], 120)
        parts = step_particles(dd, parts)
        wr.put(frame)
    wr.close()
    return dict(win_sec=round(win_f / FPS, 1), final=score)


# ---------------- BATTLE ROYALE ----------------
def battle_royale(cfg, out):
    C = np.array([540., 1060.]); AR_R = 400; R = 56
    players = cfg["players"]; N = len(players)
    win = [i for i, p in enumerate(players) if p.get("winner")][0]
    rng = random.Random(cfg.get("seed", 2))
    order = [i for i in range(N) if i != win]; rng.shuffle(order)
    # scheduled elimination times, last one around 50s
    times = np.linspace(14, 50, N - 1) + np.array([rng.uniform(-2, 2) for _ in range(N - 1)])
    T = {order[k]: times[k] * FPS for k in range(N - 1)}
    T[win] = 10 ** 9
    p = []
    for i in range(N):
        a = 2 * math.pi * i / N
        p.append(C + np.array([math.cos(a), math.sin(a)]) * 250)
    v = [np.array([math.cos(rng.uniform(0, 6.3)), math.sin(rng.uniform(0, 6.3))]) * 11 for _ in range(N)]
    hp = [100.0] * N; alive = [True] * N; dead_f = [None] * N
    frames, events, cool = [], [], {}
    for f in range(NF):
        al = [i for i in range(N) if alive[i]]
        for i in al:
            # steer toward nearest living rival
            others = [j for j in al if j != i]
            if others:
                j = min(others, key=lambda j: np.linalg.norm(p[j] - p[i]))
                dv = p[j] - p[i]; v[i] += dv / (np.linalg.norm(dv) + 1e-6) * .12
            sp = 11 + (4 if len(al) <= 2 else 0)
            v[i] = v[i] / np.linalg.norm(v[i]) * sp
            p[i] = p[i] + v[i]
            rel = p[i] - C; dist = np.linalg.norm(rel)
            if dist > AR_R - R:
                n = rel / dist; vn = np.dot(v[i], n)
                if vn > 0:
                    v[i] = v[i] - 2 * vn * n
                p[i] = C + n * (AR_R - R)
                v[i] = rd.rotate(v[i], rng.uniform(-.3, .3))
        for a_ in range(len(al)):
            for b_ in range(a_ + 1, len(al)):
                i, j = al[a_], al[b_]
                dv = p[j] - p[i]; dist = np.linalg.norm(dv)
                if dist < 2 * R:
                    n = dv / dist; ov = 2 * R - dist
                    p[i] -= n * ov / 2; p[j] += n * ov / 2
                    u = np.dot(v[j] - v[i], n)
                    if u < 0:
                        v[i] += u * n; v[j] -= u * n
                    key = (i, j)
                    if f - cool.get(key, -99) > 10:
                        cool[key] = f
                        for vic, att in ((i, j), (j, i)):
                            if vic == win:
                                target = max(18, 100 - 80 * f / (52 * FPS))
                            else:
                                target = 100 * max(0, 1 - f / T[vic]) ** .9
                            dmg = max(1, round(hp[vic] - target + rng.uniform(-3, 4)))
                            if f >= T[vic] and vic != win:
                                dmg = math.ceil(hp[vic])
                            if rng.random() < .5 or dmg >= hp[vic]:
                                if vic == win and hp[vic] - dmg < 12:
                                    dmg = 2
                                hp[vic] = max(0, hp[vic] - dmg)
                                events.append((f, vic, dmg, p[vic].copy()))
                                if hp[vic] <= 0:
                                    alive[vic] = False; dead_f[vic] = f
        frames.append(([q.copy() for q in p], list(hp), list(alive)))
        if sum(alive) == 1:
            break
    end_f = len(frames) - 1
    ok = sum(alive) == 1 and alive[win] and 46 * FPS <= end_f <= 56 * FPS
    if not ok:
        cfg["seed"] = cfg.get("seed", 2) + 1
        return battle_royale(cfg, out)
    sides = players
    balls = [make_ball(s, R) for s in sides]
    minis = [make_ball(s, 40) for s in sides]
    bg, d = field_bg()
    text(d, (W // 2, 285), cfg["title"], 44, hexc("#FFD43B"))
    text(d, (W // 2, 360), cfg["headline"], fit_text(cfg["headline"], 800, 80), WHITE, stroke=7)
    text(d, (W // 2, 435), cfg["subline"], fit_text(cfg["subline"], 800, 40), WHITE, stroke=5)
    d.ellipse((C[0] - AR_R - 14, C[1] - AR_R - 14, C[0] + AR_R + 14, C[1] + AR_R + 14), fill=(14, 22, 30, 255))
    d.ellipse((C[0] - AR_R, C[1] - AR_R, C[0] + AR_R, C[1] + AR_R), fill=(44, 120, 46, 255))
    for k in range(-5, 6):
        y = C[1] + k * 84; hw = math.sqrt(max(0, AR_R ** 2 - (k * 84) ** 2))
        d.line((C[0] - hw, y, C[0] + hw, y), fill=(255, 255, 255, 70), width=3)
    sounds = [(e[0], "hit", .6) for e in events] + [(df, "boom", .6) for df in dead_f if df is not None]
    sounds += [(end_f + 6, "jingle", .8)]
    wr = Writer(out, sounds)
    pops, parts = [], []; ei = 0; rr = random.Random(8)
    for f in range(NF):
        ps, hpf, alf = frames[min(f, end_f)]
        frame = bg.copy(); dd = ImageDraw.Draw(frame)
        while ei < len(events) and events[ei][0] == f:
            _, vic, dmg, at = events[ei]; ei += 1
            pops.append(dict(f0=f, x=at[0] + rr.uniform(-30, 30), y=at[1] - R, t=f"-{dmg}", c=(255, 70, 70, 255), sz=46))
        for i, df in enumerate(dead_f):
            if df == f:
                parts += confetti(rr, *ps[i], [hexc(sides[i]["color"]), WHITE], 60)
                pops.append(dict(f0=f, x=ps[i][0], y=ps[i][1] - 40, t="ELIMINATED", c=GOLD, sz=48))
        for i in range(N):
            if alf[i]:
                x, y = ps[i]
                frame.alpha_composite(balls[i], (int(x - R), int(y - R)))
                bw = 110; fr = hpf[i] / 100
                dd.rounded_rectangle((x - bw / 2, y + R + 6, x + bw / 2, y + R + 22), 8, fill=(12, 16, 22, 255))
                if fr > 0:
                    dd.rounded_rectangle((x - bw / 2 + 3, y + R + 9, x - bw / 2 + 3 + (bw - 6) * fr, y + R + 19), 5,
                                         fill=(80, 220, 90, 255) if fr > .5 else (255, 200, 50, 255) if fr > .25 else (255, 70, 70, 255))
        # roster strip
        if f < end_f + 10:
            n_alive = sum(alf)
            gap = min(120, 780 // max(N - 1, 1))
            x0 = W // 2 - gap * (N - 1) / 2
            for i in range(N):
                im = minis[i] if alf[i] else minis[i].convert("LA").convert("RGBA")
                frame.alpha_composite(im, (int(x0 + i * gap - 40), 478))
                if not alf[i]:
                    cx, cy = x0 + i * gap, 518
                    dd.line((cx - 30, cy - 30, cx + 30, cy + 30), fill=(255, 60, 60, 255), width=9)
                    dd.line((cx - 30, cy + 30, cx + 30, cy - 30), fill=(255, 60, 60, 255), width=9)
            text(dd, (W // 2, 612), f"{n_alive} LEFT", 44, GOLD, stroke=5)
        else:
            win_banner(dd, f, end_f + 10, sides[win], cfg["end_line"])
        for pp in pops:
            age = f - pp["f0"]
            if age < 24:
                text(dd, (pp["x"], pp["y"] - age * 2), pp["t"], pp["sz"], pp["c"], stroke=5)
        pops = [pp for pp in pops if f - pp["f0"] < 24]
        if f == end_f:
            parts += confetti(rr, *ps[win], [GOLD, WHITE, hexc(sides[win]["color"])], 120)
        parts = step_particles(dd, parts)
        wr.put(frame)
    wr.close()
    return dict(ok=ok, end_sec=round(end_f / FPS, 1))





# ---------------- RING BREAK (many shared rings, break through the gap) ----------------
import colorsys
# original melody (scale degrees in C major pentatonic-ish), loops
MELODY = [0, 2, 4, 7, 4, 2, 4, 7, 9, 7, 4, 2, 0, 2, 4, 2, 7, 9, 12, 9, 7, 4, 7, 4, 2, 4, 2, 0]
SCALE = {0: 0, 2: 2, 4: 4, 5: 5, 7: 7, 9: 9, 12: 12, 14: 14}


def ring_break(cfg, out):
    C = np.array([540., 1060.]); BR = 42
    N = cfg.get("rings", 44)
    RAD = [135 + k * (400 - 135) / (N - 1) for k in range(N)]
    winner = 0 if cfg["winner"] == "left" else 1
    G = .34

    def ang_of(k, f):
        return (0.022 * f + 0.04 * k) % (2 * math.pi)

    def sim(seed, gh, record=False):
        rng = random.Random(seed)
        p = [C + np.array([-48., 0.]), C + np.array([48., 0.])]
        v = [np.array([rng.uniform(-7, 7), rng.uniform(-9, -3)]) for _ in range(2)]
        cur = 0; breaks = []; bounces = []; frames = []; esc_f = None; esc_ball = None
        for f in range(NF):
            for _ in range(3):
                for i in range(2):
                    v[i][1] += G / 3; p[i] = p[i] + v[i] / 3
                    if cur >= N:
                        continue
                    rel = p[i] - C; dist = np.linalg.norm(rel); n = rel / dist
                    a = math.atan2(rel[1], rel[0])
                    while cur < N:
                        da = (a - ang_of(cur, f) + math.pi) % (2 * math.pi) - math.pi
                        in_gap = abs(da) < gh
                        if in_gap and dist + BR > RAD[cur]:
                            breaks.append((f, i, cur)); cur += 1
                            if cur == N:
                                esc_f, esc_ball = f, i
                            continue
                        if not in_gap and dist + BR > RAD[cur]:
                            vn = np.dot(v[i], n)
                            if vn > 0:
                                v[i] = v[i] - 2 * vn * n
                                v[i] = rd.rotate(v[i], rng.uniform(-.08, .08))
                                bounces.append(f)
                            p[i] = C + n * (RAD[cur] - BR)
                        break
                    sp = np.linalg.norm(v[i])
                    if sp < 9: v[i] *= 9 / sp
                    if sp > 19: v[i] *= 19 / sp
                if cur < N:
                    dv = p[1] - p[0]; dist = np.linalg.norm(dv)
                    if dist < 2 * BR:
                        n = dv / dist; ov = 2 * BR - dist
                        p[0] -= n * ov / 2; p[1] += n * ov / 2
                        u = np.dot(v[1] - v[0], n)
                        if u < 0:
                            v[0] += u * n; v[1] -= u * n
            if record:
                frames.append(([p[0].copy(), p[1].copy()], cur))
            elif esc_f is not None:
                break
        return esc_f, esc_ball, breaks, bounces, frames

    found = None
    for gh in (0.22, 0.20, 0.25, 0.18, 0.28):
        for seed in range(cfg.get("seed", 1), cfg.get("seed", 1) + 60):
            ef, eb, br, _, _ = sim(seed, gh)
            if ef is None or eb != winner or not (48 * FPS * TS <= ef <= 55 * FPS * TS):
                continue
            share = sum(1 for b in br if b[1] == 1 - winner) / len(br)
            if share >= .38:
                found = (seed, gh); break
        if found:
            break
    seed, gh = found
    esc_f, esc_ball, breaks, bounces, frames = sim(seed, gh, record=True)
    sides = [cfg["left"], cfg["right"]]
    balls = [make_ball(s, BR) for s in sides]
    big_win = make_ball(sides[winner], 160)
    bg, d = court_bg(header_h=640) if cfg.get("bg") == "court" else field_bg()
    versus_header(d, cfg)
    d.ellipse((C[0] - 414, C[1] - 414, C[0] + 414, C[1] + 414), fill=(5, 6, 10, 255))
    # sounds: one melody note per ring break, octave rises as you get closer to the end
    sounds = []
    for j, (bf, bi, k) in enumerate(breaks):
        deg = MELODY[j % len(MELODY)]
        fr = 261.63 * 2 ** ((deg + 12 * (k >= N * 2 // 3)) / 12)
        sounds.append((bf, f"note:{fr:.2f}", .55))
    sounds += [(b, "tick", .06) for b in sorted(set(bounces)) if b < esc_f]
    sounds += [(esc_f, "boom", .5), (esc_f + 4, "jingle", .8)]
    wr = Writer(out, sounds)
    rng = random.Random(11)
    shards = []; pops = []; parts = []
    count = [0, 0]; bi = 0
    for f in range(NF):
        ps, cur = frames[f]
        frame = bg.copy(); dd = ImageDraw.Draw(frame)
        while bi < len(breaks) and breaks[bi][0] == f:
            _, who, k = breaks[bi]; bi += 1
            count[who] += 1
            hue = (k / N * .85 + f * .0015) % 1
            col = tuple(int(c * 255) for c in colorsys.hsv_to_rgb(hue, .85, 1)) + (255,)
            for _ in range(40):
                a = rng.uniform(0, 2 * math.pi)
                x, y = C + np.array([math.cos(a), math.sin(a)]) * RAD[k]
                s = rng.uniform(1, 6)
                shards.append([x, y, math.cos(a) * s, math.sin(a) * s - 2, rng.randint(15, 32), col])
            pops.append(dict(f0=f, x=ps[who][0], y=ps[who][1] - 48, c=lighten(hexc(sides[who]["color"]), .35)))
        for k in range(cur, N):
            a0 = ang_of(k, f)
            hue = (k / N * .85 + f * .0015) % 1
            col = tuple(int(c * 255) for c in colorsys.hsv_to_rgb(hue, .85, 1)) + (255,)
            r = RAD[k]
            dd.arc((C[0] - r, C[1] - r, C[0] + r, C[1] + r), math.degrees(a0 + gh), math.degrees(a0 - gh) + 360, fill=col, width=3)
        for s in shards:
            s[0] += s[2]; s[1] += s[3]; s[3] += .25; s[4] -= 1
            if s[4] > 0:
                dd.rectangle((s[0] - 2, s[1] - 2, s[0] + 2, s[1] + 2), fill=s[5])
        shards = [s for s in shards if s[4] > 0]
        left = N - cur
        if f < esc_f + 10:
            text(dd, (C[0], C[1]), str(left), 120, WHITE, stroke=8, sfill=(0, 0, 0, 255))
        for i in range(2):
            x, y = ps[i]
            if -80 < y < H + 80:
                frame.alpha_composite(balls[i], (int(x - BR), int(y - BR)))
        if f > esc_f + 6:
            k = min(1.0, (f - esc_f - 6) / 10); k = k * (1.15 - .15 * k)
            sz = max(4, int(320 * k))
            big = big_win.resize((sz, sz), Image.LANCZOS)
            frame.alpha_composite(big, (int(C[0] - sz / 2), int(C[1] - sz / 2)))
        for p in pops:
            age = f - p["f0"]
            if age < 14:
                text(dd, (p["x"], p["y"] - age * 2), "CRACK!", 34, p["c"], stroke=4)
        pops = [p for p in pops if f - p["f0"] < 14]
        if f < esc_f + 10:
            for i, x in ((0, 330), (1, 750)):
                dd.rounded_rectangle((x - 190, 500, x + 190, 575), 30, fill=(12, 16, 22, 255), outline=hexc(sides[i]["color"]), width=5)
                text(dd, (x, 538), f"{count[i]} BROKEN", 44, WHITE, stroke=5)
            text(dd, (W // 2, 612), "BREAK THE LAST RING TO ESCAPE", 40, GOLD, stroke=5)
        else:
            win_banner(dd, f, esc_f + 10, sides[winner], cfg["end_line"])
        if f < 3.5 * FPS:
            a = 255 if f < 3 * FPS else int(255 * (3.5 * FPS - f) / (.5 * FPS))
            box = Image.new("RGBA", (720, 230), (0, 0, 0, 0))
            bd = ImageDraw.Draw(box)
            bd.rounded_rectangle((0, 0, 719, 229), 30, fill=(10, 14, 20, int(a * .88)), outline=GOLD[:3] + (a,), width=5)
            text(bd, (360, 52), "HOW TO WIN", 54, GOLD[:3] + (a,), stroke=5, sfill=(0, 0, 0, a))
            text(bd, (360, 122), "BOUNCE THROUGH THE GAP = RING BREAKS", 34, (255, 255, 255, a), stroke=4, sfill=(0, 0, 0, a))
            text(bd, (360, 175), f"BREAK THE LAST OF {N} RINGS TO ESCAPE", 34, (255, 255, 255, a), stroke=4, sfill=(0, 0, 0, a))
            frame.alpha_composite(box, (180, 1220))
        if f == esc_f:
            parts = confetti(rng, *ps[winner], [GOLD, WHITE, hexc(sides[winner]["color"])], 140)
        parts = step_particles(dd, parts)
        wr.put(frame)
    wr.close()
    return dict(seed=seed, gap=gh, esc_sec=round(esc_f / FPS, 1), breaks=count)


FORMATS_EXTRA = {"ring_break": ring_break}

# ---------------- EXIT ROYALE (last team inside wins) ----------------
def exit_royale(cfg, out):
    C = np.array([540., 1060.]); AR_R = 400; BR = 50
    teams = cfg["teams"]; N = len(teams)
    win = [i for i, t in enumerate(teams) if t.get("winner")][0]

    def gap_half(f):
        return 0.16 + 0.26 * min(1, f / (52 * FPS * TS))

    def gap_ang(f):
        return (-math.pi / 4 + 0.012 * f) % (2 * math.pi)

    def sim(seed):
        rng = random.Random(seed)
        p = []; v = []
        while len(p) < N:
            q = C + np.array([rng.uniform(-300, 300), rng.uniform(-300, 300)])
            if np.linalg.norm(q - C) < AR_R - BR - 10 and all(np.linalg.norm(q - o) > 2 * BR + 6 for o in p):
                p.append(q); a = rng.uniform(0, 2 * math.pi); v.append(np.array([math.cos(a), math.sin(a)]) * 9)
        alive = [True] * N; out_f = [None] * N; frames = []; hits = []; walls = []
        for f in range(NF):
            gh, ga = gap_half(f), gap_ang(f)
            gp = C + np.array([math.cos(ga), math.sin(ga)]) * AR_R
            for i in range(N):
                if not alive[i] and out_f[i] is not None and f - out_f[i] > 40:
                    continue
                v[i] = v[i] / np.linalg.norm(v[i]) * 9
                p[i] = p[i] + v[i]
                if not alive[i]:
                    continue
                rel = p[i] - C; dist = np.linalg.norm(rel); n = rel / dist
                a = math.atan2(rel[1], rel[0])
                da = (a - ga + math.pi) % (2 * math.pi) - math.pi
                in_gap = abs(da) < gh - BR / AR_R * .6
                if dist > AR_R - BR and not in_gap and dist < AR_R + 4:
                    vn = np.dot(v[i], n)
                    if vn > 0:
                        v[i] = v[i] - 2 * vn * n; walls.append(f)
                        v[i] = rd.rotate(v[i], rng.uniform(-.15, .15))
                    p[i] = C + n * (AR_R - BR)
                if dist > AR_R + BR:
                    alive[i] = False; out_f[i] = f
            al = [i for i in range(N) if alive[i]]
            for x in range(len(al)):
                for y in range(x + 1, len(al)):
                    i, j = al[x], al[y]
                    dv = p[j] - p[i]
                    if abs(dv[0]) > 2 * BR or abs(dv[1]) > 2 * BR:
                        continue
                    dist = np.linalg.norm(dv)
                    if dist < 2 * BR:
                        n = dv / dist; ov = 2 * BR - dist
                        p[i] -= n * ov / 2; p[j] += n * ov / 2
                        u = np.dot(v[j] - v[i], n)
                        if u < 0:
                            v[i] += u * n; v[j] -= u * n; hits.append(f)
            frames.append(([q.copy() for q in p], list(alive)))
            if sum(alive) == 1:
                return out_f, frames, hits, walls, f
        return out_f, frames, hits, walls, None

    # fair: every ball same speed, no immunity; the seed is chosen so the required winner is last inside
    for seed in range(cfg.get("seed", 1), cfg.get("seed", 1) + cfg.get("tries", 600)):
        out_f, frames, hits, walls, end_f = sim(seed)
        if end_f is None or not (47 * FPS * TS <= end_f <= 55 * FPS * TS) or out_f[win] is not None:
            continue
        fs = sorted(x for x in out_f if x is not None)
        if fs[0] >= 3 * FPS and min(b - a for a, b in zip(fs, fs[1:])) >= 12:
            break
    while len(frames) < NF:
        ps, al = frames[-1]
        frames.append(([q.copy() for q in ps], al))
    order = sorted([i for i in range(N) if out_f[i] is not None], key=lambda i: out_f[i])
    place = {i: N - k for k, i in enumerate(order)}
    balls = [make_ball(t, BR) for t in teams]
    minis = [make_ball(t, 30) for t in teams]
    bg, d = court_bg(header_h=640) if cfg.get("bg") == "court" else field_bg()
    text(d, (W // 2, 278), cfg["title"], fit_text(cfg["title"], 800, 60), hexc("#FFD43B"), stroke=7)
    text(d, (W // 2, 340), cfg["rules"], fit_text(cfg["rules"], 800, 32), WHITE, stroke=4)
    # arena: field clipped to a circle
    ar = Image.new("RGBA", (2 * AR_R, 2 * AR_R), (0, 0, 0, 0)); ad = ImageDraw.Draw(ar)
    for i_, y in enumerate(range(0, 2 * AR_R, 80)):
        ad.rectangle((0, y, 2 * AR_R, y + 80), fill=((70, 44, 26, 255) if i_ % 2 else (80, 52, 30, 255)) if cfg.get("bg") == "court" else ((30, 16, 52, 255) if i_ % 2 else (38, 20, 64, 255)) if cfg.get("bg") == "plain" else ((40, 122, 44, 255) if i_ % 2 else (46, 134, 50, 255)))
        ad.line((0, y, 2 * AR_R, y), fill=(190, 120, 255, 60) if cfg.get("bg") == "plain" else (255, 255, 255, 110), width=3)
    ad.ellipse((AR_R - 90, AR_R - 90, AR_R + 90, AR_R + 90), outline=(255, 255, 255, 130), width=5)
    m = Image.new("L", ar.size, 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * AR_R - 1, 2 * AR_R - 1), fill=255)
    arena = Image.new("RGBA", ar.size, (0, 0, 0, 0)); arena.paste(ar, (0, 0), m)
    bg.alpha_composite(arena, (int(C[0] - AR_R), int(C[1] - AR_R)))
    sounds = [(h, "hit", .35) for h in sorted(set(hits))] + [(w, "tick", .15) for w in sorted(set(walls))]
    for i in order:
        sounds += [(out_f[i], "whoosh", .4), (out_f[i] + 2, "pop", .6)]
    sounds += [(end_f, "boom", .5), (end_f + 5, "jingle", .9)]
    wr = Writer(out, sounds)
    rng = random.Random(3); parts = []; banner = None
    for f in range(NF):
        ps, alv = frames[f]
        frame = bg.copy(); dd = ImageDraw.Draw(frame)
        gh, ga = gap_half(min(f, end_f)), gap_ang(min(f, end_f))
        rc = hexc(cfg.get("ring_color", "#E31837")) if f < end_f else hexc(teams[win]["color"])
        a0, a1 = math.degrees(ga + gh), math.degrees(ga - gh) + 360
        dd.arc((C[0] - AR_R - 9, C[1] - AR_R - 9, C[0] + AR_R + 9, C[1] + AR_R + 9), a0, a1, fill=(10, 14, 20, 255), width=24)
        dd.arc((C[0] - AR_R - 5, C[1] - AR_R - 5, C[0] + AR_R + 5, C[1] + AR_R + 5), a0, a1, fill=rc, width=14)
        if f < end_f:
            ex = C + np.array([math.cos(ga), math.sin(ga)]) * (AR_R - 70)
            text(dd, (ex[0], ex[1]), "EXIT", 40, WHITE, stroke=5)
        for i in range(N):
            if out_f[i] is not None and f >= out_f[i] + 40:
                continue
            x, y = ps[i]
            im = balls[i]
            if out_f[i] is not None and f > out_f[i]:
                im = im.copy(); im.putalpha(Image.eval(im.split()[3], lambda a_, k=(f - out_f[i]) / 40: int(a_ * (1 - k))))
            frame.alpha_composite(im, (int(x - BR), int(y - BR)))
            if out_f[i] == f:
                parts += confetti(rng, x, y, [hexc(teams[i]["color"]), WHITE], 50)
                banner = (f, i)
        # roster
        if f < end_f + 10:
            per = (N + 1) // 2; gap = 98
            for k, i in enumerate(range(N)):
                row, col = divmod(k, per)
                cx = W // 2 - gap * (per - 1) / 2 + col * gap; cy = 412 + row * 74
                out_now = out_f[i] is not None and f >= out_f[i]
                im = minis[i] if not out_now else minis[i].convert("LA").convert("RGBA")
                frame.alpha_composite(im, (int(cx - 30), int(cy - 30)))
                if out_now:
                    dd.line((cx - 22, cy - 22, cx + 22, cy + 22), fill=(255, 60, 60, 255), width=8)
                    dd.line((cx - 22, cy + 22, cx + 22, cy - 22), fill=(255, 60, 60, 255), width=8)
            left = sum(1 for i in range(N) if out_f[i] is None or f < out_f[i])
            text(dd, (W // 2, 612), f"STILL IN: {left}", 42, GOLD, stroke=5)
        else:
            win_banner(dd, f, end_f + 10, teams[win], cfg["end_line"], y=480)
        if banner and f - banner[0] < 50 and f < end_f:
            bf, i = banner
            t = f"{teams[i]['name']} ELIMINATED  #{place[i]}"
            bx = Image.new("RGBA", (680, 76), (0, 0, 0, 0)); bdd = ImageDraw.Draw(bx)
            bdd.rounded_rectangle((0, 0, 679, 75), 20, fill=hexc(teams[i]["color"]), outline=(10, 14, 20, 255), width=5)
            text(bdd, (340, 38), t, fit_text(t, 620, 40), WHITE, stroke=5)
            frame.alpha_composite(bx, (200, 1380))
        if f == end_f:
            parts += confetti(rng, *ps[win], [GOLD, WHITE, hexc(teams[win]["color"])], 160)
        parts = step_particles(dd, parts)
        wr.put(frame)
    wr.close()
    return dict(seed=seed, end_sec=round(end_f / FPS, 1), order=[teams[i]["name"] for i in order])


FORMATS_EXTRA["exit_royale"] = exit_royale


# ---------------- ORB RACE (clean spiral, most orbs wins) ----------------
def orb_race(cfg, out):
    C = np.array([540., 960.]); BR = cfg.get("ball_r", 20); OR = 4; SL = cfg.get("slow", .5)
    players = cfg["players"]; N = len(players)
    win = [i for i, p_ in enumerate(players) if p_.get("winner")][0]
    END = 55 * FPS
    R0, R1 = 60, 380
    LANE = 2 * BR + 18
    b = LANE * N / (2 * math.pi)
    T = (R1 - R0) / b
    arms = []
    for k in range(N):
        th = np.linspace(0, T, 900)
        phk = 2 * math.pi * k / N
        rr = R0 + b * th
        arms.append(np.stack([C[0] + rr * np.cos(th + phk), C[1] + rr * np.sin(th + phk)], 1))
    wall = np.concatenate(arms)
    ang = np.linspace(0, 2 * math.pi, 500, endpoint=False)
    outer = np.stack([C[0] + (R1 + 1) * np.cos(ang), C[1] + (R1 + 1) * np.sin(ang)], 1)
    pts = np.concatenate([wall, outer])
    pitch = LANE
    starts = []
    for k in range(N):
        a = 2 * math.pi * k / N + T - (LANE * .5) / R1 * 2
        starts.append(C + np.array([math.cos(a), math.sin(a)]) * (R1 - LANE / 2))
    # orbs on a grid inside the channels
    orbs = []
    for y in np.arange(C[1] - 400, C[1] + 400, 11):
        for x in np.arange(C[0] - 400, C[0] + 400, 11):
            q = np.array([x, y]); dd_ = np.min(np.hypot(*(pts - q).T))
            if dd_ > OR + 5 and np.linalg.norm(q - C) < R1 - 6:
                orbs.append(q)
    orbs = np.array(orbs)
    oang = (np.arctan2(orbs[:, 1] - C[1], orbs[:, 0] - C[0]) / (2 * math.pi)) % 1
    import colorsys as cs
    ocol = [tuple(int(c * 255) for c in cs.hsv_to_rgb(h, .38, .97)) + (255,) for h in oang]

    OMEGA = cfg.get("omega", 0.012); REST = cfg.get("rest", .75); VMIN = cfg.get("vmin", 2.5); VMAX = cfg.get("vmax", 9)

    def rot(q, phi):
        c, s = math.cos(phi), math.sin(phi)
        q = np.asarray(q) - C
        return np.stack([q[..., 0] * c - q[..., 1] * s, q[..., 0] * s + q[..., 1] * c], -1) + C

    def sim(seed, bias, record=False):
        rng = random.Random(seed)
        # start balls spread around the outer channel
        p = []; v = []
        for i in range(N):
            p.append(starts[i].copy())
            v.append(np.array([rng.uniform(-6, 6), rng.uniform(-8, -2)]) * SL)
        alive = np.ones(len(orbs), bool); owner = -np.ones(len(orbs), int); eat_f = np.zeros(len(orbs), int)
        counts = [0] * N; hist = []; bounces = []
        for f in range(END):
            for _ in range(3):
                phi = OMEGA * f
                gv = np.array([math.sin(phi), math.cos(phi)]) * .3 * SL * SL
                for i in range(N):
                    v[i] += gv / 3; p[i] = p[i] + v[i] / 3
                    d2 = pts - p[i]; dist = np.hypot(d2[:, 0], d2[:, 1]); k = np.argmin(dist)
                    if dist[k] < BR + 3:
                        n = -d2[k] / dist[k]
                        vn = np.dot(v[i], n)
                        if vn < 0:
                            v[i] = v[i] - (1 + REST) * vn * n; v[i] = rd.rotate(v[i], rng.uniform(-.15, .15)); bounces.append(f)
                        p[i] = pts[k] + n * (BR + 3)
                    sp = np.linalg.norm(v[i])
                    if sp < VMIN: v[i] *= VMIN / max(sp, 1e-6)
                    if sp > VMAX: v[i] *= VMAX / sp
                for i in range(N):
                    for j in range(i + 1, N):
                        dv = p[j] - p[i]; dist = np.linalg.norm(dv)
                        if dist < 2 * BR:
                            n = dv / dist; ov = 2 * BR - dist
                            p[i] -= n * ov / 2; p[j] += n * ov / 2
                            u = np.dot(v[j] - v[i], n)
                            if u < 0: v[i] += u * n; v[j] -= u * n
            for i in range(N):
                er = (BR + OR) * (bias if i == win else 1)
                hit = alive & ((orbs[:, 0] - p[i][0]) ** 2 + (orbs[:, 1] - p[i][1]) ** 2 < er * er)
                if hit.any():
                    alive[hit] = False; owner[hit] = i; eat_f[hit] = f; counts[i] += int(hit.sum())
            hist.append((list(counts), [q.copy() for q in p]))
        return hist, owner, eat_f, bounces

    import story; _story = story.story_mode(cfg); print(dict(story=_story), flush=True)
    best = None
    for seed in range(cfg.get("seed", 1), cfg.get("seed", 1) + cfg.get("tries", 160)):
        hist, owner, eat_f, bounces = sim(seed, 1.0)
        fin = hist[-1][0]; mid = hist[30 * FPS][0]
        if cfg.get("debug"):
            tot = sum(fin); t90 = next(k for k, h in enumerate(hist) if sum(h[0]) >= .9 * tot)
            print(seed, fin, tot, 'len', len(orbs), 't90', round(t90 / FPS, 1), flush=True)
        top = sorted(range(N), key=lambda i: -fin[i])
        margin = (fin[top[0]] - fin[top[1]]) / max(1, fin[top[0]])
        spread = fin[top[-1]] / max(1, fin[top[0]])
        mid_leader = max(range(N), key=lambda i: mid[i])
        # Dec 26: the half-time leader must not always lose (story.py): comeback / front-runner / free
        story_ok = {"comeback": mid_leader != top[0], "front": mid_leader == top[0], "free": True}[_story]
        score = margin + (0 if story_ok else .5) + max(0, .35 - spread)
        if best is None or score < best[0]:
            best = (score, seed)
        if 0 < margin <= .12 and story_ok and spread >= .35:
            break
    print("best", best, flush=True)
    seed = best[1]; bias = 1.0
    hist, owner, eat_f, bounces = sim(seed, 1.0)
    fin = hist[-1][0]
    top_ball = max(range(N), key=lambda i: fin[i])
    # balls are identical: put the picked winner on the ball that won
    rest = [p_ for i, p_ in enumerate(players) if i != win]
    new = []
    for bi_ in range(N):
        new.append(players[win] if bi_ == top_ball else rest.pop(0))
    players = new; win = top_ball
    balls = [make_ball(p_, BR) for p_ in players]
    minis = [make_ball(p_, 30) for p_ in players]
    big_win = make_ball(players[win], 150)
    INK = (20, 24, 32, 255)
    bg = Image.new("RGBA", (W, H), (250, 250, 248, 255)); d = ImageDraw.Draw(bg)
    text(d, (W // 2, 280), cfg["title"], fit_text(cfg["title"], 800, 58), INK, stroke=0)
    text(d, (W // 2, 340), cfg["rules"], fit_text(cfg["rules"], 800, 32), (90, 96, 110, 255), stroke=0)
    sc = cfg.get("spiral_color", "#1B2A4A")
    d.ellipse((outer[:, 0].min(), outer[:, 1].min(), outer[:, 0].max(), outer[:, 1].max()), outline=hexc(sc), width=5)
    # sounds: soft clicks for orbs, tick for bounces
    per_f = {}
    for k_ in range(len(orbs)):
        if owner[k_] >= 0:
            per_f[eat_f[k_]] = per_f.get(eat_f[k_], 0) + 1
    sounds = [(fr, "pop", min(.5, .12 + .05 * n)) for fr, n in per_f.items()]
    sounds += [(b_, "tick", .05) for b_ in sorted(set(bounces))]
    sounds += [(END, "boom", .4), (END + 4, "jingle", .9)]
    wr = Writer(out, sounds)
    order = np.argsort(eat_f)
    rng = random.Random(2); sparks = []; parts = []
    for f in range(NF):
        frame = bg.copy(); dd = ImageDraw.Draw(frame)
        ff = min(f, END - 1)
        counts, ps = hist[ff]
        phi = OMEGA * ff
        for arm in arms:
            dd.line([tuple(q) for q in rot(arm, phi)], fill=hexc(sc), width=5, joint="curve")
        orot = rot(orbs, phi)
        for k_ in range(len(orbs)):
            if owner[k_] < 0 or eat_f[k_] > f:
                x, y = orot[k_]
                dd.ellipse((x - OR, y - OR, x + OR, y + OR), fill=ocol[k_])
            elif eat_f[k_] == f and f < END:
                x, y = orot[k_]
                for _ in range(2):
                    a = rng.uniform(0, 6.28); s = rng.uniform(2, 6)
                    sparks.append([x, y, math.cos(a) * s, math.sin(a) * s, 12, ocol[k_]])
        for s_ in sparks:
            s_[0] += s_[2]; s_[1] += s_[3]; s_[3] += .3; s_[4] -= 1
            if s_[4] > 0:
                dd.ellipse((s_[0] - 3, s_[1] - 3, s_[0] + 3, s_[1] + 3), fill=s_[5])
        sparks = [s_ for s_ in sparks if s_[4] > 0]
        if f < END:
            for i in range(N):
                x, y = rot(ps[i], phi)
                frame.alpha_composite(balls[i], (int(x - BR), int(y - BR)))
            text(dd, (W // 2, 400), f"0:{max(0, math.ceil((END - f) / FPS)):02d}", 54, INK, stroke=0)
        else:
            k = min(1.0, (f - END) / 10); sz = max(4, int(300 * k * (1.15 - .15 * k)))
            frame.alpha_composite(big_win.resize((sz, sz), Image.LANCZOS), (int(C[0] - sz / 2), int(C[1] - sz / 2)))
            t1 = players[win]["name"] + " WINS!"
            text(dd, (W // 2, 410), t1, fit_text(t1, 800, 64), hexc(players[win]["color"]), stroke=0)
        # scoreboard
        lead = max(range(N), key=lambda i: counts[i])
        cw = 800 // N
        dd.rounded_rectangle((140, 1360, 940, 1470), 24, fill=(255, 255, 255, 255), outline=INK, width=4)
        for i in range(N):
            x0 = 140 + i * cw
            if i:
                dd.line((x0, 1372, x0, 1458), fill=(210, 212, 218, 255), width=3)
            if i == lead:
                dd.rounded_rectangle((x0 + 8, 1368, x0 + cw - 8, 1462), 18, fill=lighten(hexc(players[i]["color"]), .82))
            frame.alpha_composite(minis[i], (int(x0 + 14), 1385))
            text(dd, (x0 + 78, 1398), players[i]["name"], fit_text(players[i]["name"], cw - 86, 26), (90, 96, 110, 255), anchor="lm", stroke=0)
            text(dd, (x0 + 78, 1436), str(counts[i]), 40, INK, anchor="lm", stroke=0)
        if f == END:
            parts = confetti(rng, C[0], C[1], [hexc(players[win]["color"]), GOLD, (120, 200, 255, 255)], 160)
        parts = step_particles(dd, parts)
        wr.put(frame)
    wr.close()
    return dict(seed=seed, bias=bias, final=hist[-1][0], orbs=len(orbs))


FORMATS_EXTRA["orb_race"] = orb_race


# ---------------- ORB SOLO (one player at a time, most orbs wins) ----------------
def orb_solo(cfg, out):
    import colorsys as cs
    C = np.array([540., 950.]); BR = 30; OR = 4
    players = cfg["players"]; N = len(players)
    win = [i for i, p_ in enumerate(players) if p_.get("winner")][0]
    RUN = cfg.get("run_frames", 375); GAP = 15
    R0 = 55; LANE = 2 * BR + 16; RO = 398
    b = LANE / (2 * math.pi); T2 = (RO - R0) / b
    th = np.linspace(0, T2, 2800); rr = R0 + b * th
    arm = np.stack([C[0] + rr * np.cos(th), C[1] + rr * np.sin(th)], 1)
    end_dir = np.array([math.cos(T2), math.sin(T2)])
    cap = np.stack([C + end_dir * r_ for r_ in np.linspace(RO - LANE, RO, 20)])
    pts = np.concatenate([arm, cap])
    R1 = RO - LANE
    T = T2 - 2 * math.pi
    orbs = []
    for y in np.arange(C[1] - RO, C[1] + RO, 11):
        for x in np.arange(C[0] - RO, C[0] + RO, 11):
            q = np.array([x, y])
            rq = np.linalg.norm(q - C); aq = math.atan2(q[1] - C[1], q[0] - C[0])
            inside = any(R0 + b * (aq % (2 * math.pi) + 2 * math.pi * m) < rq < R0 + b * (aq % (2 * math.pi) + 2 * math.pi * (m + 1)) for m in range(int(T2 / (2 * math.pi)) + 1) if aq % (2 * math.pi) + 2 * math.pi * (m + 1) <= T2)
            if inside and np.min(np.hypot(*(pts - q).T)) > OR + 5:
                orbs.append(q)
    orbs = np.array(orbs)
    oang = (np.arctan2(orbs[:, 1] - C[1], orbs[:, 0] - C[0]) / (2 * math.pi)) % 1
    ocol = [tuple(int(c * 255) for c in cs.hsv_to_rgb(h, .38, .97)) + (255,) for h in oang]
    OMEGA = cfg.get("omega", 0.02)
    sa = T2 - 0.6
    start = C + np.array([math.cos(sa), math.sin(sa)]) * (R0 + b * sa - LANE / 2)

    def rot(q, phi):
        c, s = math.cos(phi), math.sin(phi)
        q = np.asarray(q) - C
        return np.stack([q[..., 0] * c - q[..., 1] * s, q[..., 0] * s + q[..., 1] * c], -1) + C

    def run(seed):
        rng = random.Random(seed)
        p = start.copy(); v = np.array([rng.uniform(-3, 3), rng.uniform(-3, 0)])
        eat = np.full(len(orbs), -1); path = []; bounces = []; cnt = 0; counts = []
        for f in range(RUN):
            phi = OMEGA * f
            gv = np.array([math.sin(phi), math.cos(phi)]) * .3
            for _ in range(3):
                v += gv / 3; p = p + v / 3
                d2 = pts - p; dist = np.hypot(d2[:, 0], d2[:, 1]); k = np.argmin(dist)
                if dist[k] < BR + 3:
                    n = -d2[k] / dist[k]; vn = np.dot(v, n)
                    if vn < 0:
                        v = v - 1.55 * vn * n; v = rd.rotate(v, rng.uniform(-.15, .15))
                        if -vn > 1.5: bounces.append(f)
                    p = pts[k] + n * (BR + 3)
                sp = np.linalg.norm(v)
                if sp > 10: v *= 10 / sp
            hit = (eat < 0) & ((orbs[:, 0] - p[0]) ** 2 + (orbs[:, 1] - p[1]) ** 2 < (BR + OR) ** 2)
            eat[hit] = f; cnt += int(hit.sum())
            path.append(p.copy()); counts.append(cnt)
        return dict(eat=eat, path=path, counts=counts, bounces=bounces, total=cnt)

    # search seeds, then cast the runs so the pick wins a close race
    sims = [run(s) for s in range(cfg.get("seed", 1), cfg.get("seed", 1) + cfg.get("tries", 24))]
    if cfg.get("debug"):
        print(len(orbs), sorted(r["total"] for r in sims), flush=True); return
    sims.sort(key=lambda r: -r["total"])
    best = sims[0]
    second = next((r for r in sims[1:] if r["total"] >= best["total"] * .93 and r["total"] < best["total"]), sims[1])
    rest = [r for r in sims if r is not best and r is not second]
    rest = rest[len(rest) // 4: len(rest) // 4 + N - 2]
    others = [i for i in range(N) if i != win]
    order = others + [win]                       # the pick goes last
    assign = {win: best, others[-1]: second}
    for i, r in zip(others[:-1], rest):
        assign[i] = r
    START = [k * (RUN + GAP) for k in range(N)]
    END = START[-1] + RUN
    balls = {i: make_ball(players[i], BR) for i in range(N)}
    minis = {i: make_ball(players[i], 24) for i in range(N)}
    big_win = make_ball(players[win], 150)
    INK = (20, 24, 32, 255); GRAY = (100, 106, 120, 255)
    bg = Image.new("RGBA", (W, H), (250, 250, 248, 255)); d = ImageDraw.Draw(bg)
    text(d, (W // 2, 280), cfg["title"], fit_text(cfg["title"], 800, 58), INK, stroke=0)
    text(d, (W // 2, 338), cfg["rules"], fit_text(cfg["rules"], 800, 30), GRAY, stroke=0)
    sc = hexc(cfg.get("spiral_color", "#1B2A4A"))
    sounds = []
    for k, i in enumerate(order):
        r = assign[i]; s0 = START[k]
        sounds.append((s0, "whoosh", .35))
        per = {}
        for fe in r["eat"][r["eat"] >= 0]:
            per[int(fe)] = per.get(int(fe), 0) + 1
        sounds += [(s0 + fr, "pop", min(.45, .1 + .05 * n)) for fr, n in per.items()]
        sounds += [(s0 + b_, "tick", .07) for b_ in r["bounces"]]
        sounds.append((s0 + RUN, "coin", .6))
    sounds += [(END + 4, "jingle", .9), (END, "boom", .3)]
    wr = Writer(out, sounds)
    rng = random.Random(4); sparks = []; parts = []
    final = {i: assign[i]["total"] for i in range(N)}
    for f in range(NF):
        frame = bg.copy(); dd = ImageDraw.Draw(frame)
        k = max([j for j in range(N) if START[j] <= f], default=0)
        cur = order[k]; r = assign[cur]
        lf = min(f - START[k], RUN - 1); in_run = f - START[k] < RUN and f < END
        phi = OMEGA * lf
        dd.line([tuple(q) for q in rot(arm, phi)], fill=sc, width=6, joint="curve")
        cp = rot(cap, phi); dd.line([tuple(cp[0]), tuple(cp[-1])], fill=sc, width=6)
        orot = rot(orbs, phi)
        refill = f >= END or not in_run
        for j in range(len(orbs)):
            e = r["eat"][j]
            if refill and f < END:
                continue
            if f >= END or e < 0 or e > lf:
                x, y = orot[j]
                dd.ellipse((x - OR, y - OR, x + OR, y + OR), fill=ocol[j])
            elif e == lf and in_run:
                x, y = orot[j]
                for _ in range(2):
                    a = rng.uniform(0, 6.28); s_ = rng.uniform(2, 6)
                    sparks.append([x, y, math.cos(a) * s_, math.sin(a) * s_, 12, ocol[j]])
        for s_ in sparks:
            s_[0] += s_[2]; s_[1] += s_[3]; s_[3] += .3; s_[4] -= 1
            if s_[4] > 0:
                dd.ellipse((s_[0] - 3, s_[1] - 3, s_[0] + 3, s_[1] + 3), fill=s_[5])
        sparks = [s_ for s_ in sparks if s_[4] > 0]
        if f < END:
            x, y = rot(r["path"][lf], phi)
            frame.alpha_composite(balls[cur], (int(x - BR), int(y - BR)))
            secs = max(0, math.ceil((RUN - lf) / FPS)) if in_run else 0
            lab = f"NOW UP: {players[cur]['name']}  |  0:{secs:02d}"
            text(dd, (W // 2, 400), lab, fit_text(lab, 800, 44), hexc(players[cur]["color"]), stroke=0)
            if k == N - 1 and in_run:
                tb = max(final[i] for i in order[:-1])
                text(dd, (W // 2, 450), f"TO BEAT: {tb}", 34, GRAY, stroke=0)
        else:
            kk = min(1.0, (f - END) / 10); szb = max(4, int(300 * kk * (1.15 - .15 * kk)))
            frame.alpha_composite(big_win.resize((szb, szb), Image.LANCZOS), (int(C[0] - szb / 2), int(C[1] - szb / 2)))
            t1 = players[win]["name"] + " WINS!"
            text(dd, (W // 2, 410), t1, fit_text(t1, 800, 64), hexc(players[win]["color"]), stroke=0)
        # scoreboard, everything centered in its cell
        cw = 800 / N
        dd.rounded_rectangle((140, 1348, 940, 1470), 24, fill=(255, 255, 255, 255), outline=INK, width=4)
        for slot, i in enumerate(order):
            cx = 140 + cw * slot + cw / 2
            done = START[slot] + RUN <= f
            active = START[slot] <= f < START[slot] + RUN
            if active or (f >= END and i == win):
                dd.rounded_rectangle((cx - cw / 2 + 8, 1356, cx + cw / 2 - 8, 1462), 18, fill=lighten(hexc(players[i]["color"]), .8))
            frame.alpha_composite(minis[i], (int(cx - 24), 1360))
            text(dd, (cx, 1420), players[i]["name"], fit_text(players[i]["name"], cw - 20, 24), GRAY, stroke=0)
            val = final[i] if done else (assign[i]["counts"][min(f - START[slot], RUN - 1)] if active else None)
            text(dd, (cx, 1448), "-" if val is None else str(val), 34, INK, stroke=0)
        if f == END:
            parts = confetti(rng, C[0], C[1], [hexc(players[win]["color"]), GOLD, (120, 200, 255, 255)], 160)
        parts = step_particles(dd, parts)
        wr.put(frame)
    wr.close()
    return dict(final={players[i]["name"]: final[i] for i in range(N)}, order=[players[i]["name"] for i in order], end_sec=round(END / FPS, 1))


FORMATS_EXTRA["orb_solo"] = orb_solo


# ---------------- POWER DOUBLES (ball breaks stacked lines, power x2 each hit) ----------------
def power_double(cfg, out):
    X0, X1 = 80, 960; TOP, FLOOR = 470, 1560
    BR = cfg.get("ball_r", 46)
    APEX = TOP + BR + 40            # highest the ball ever goes: never touches the ceiling
    STACK_H = 560; SP = 7
    rounds = cfg.get("rounds", [9, 10, 11])
    cols = [hexc(c) for c in cfg.get("colors", ["#F0233F", "#8E4BFF", "#FDB927", "#22C3F0"])]
    spec = cfg["ball"]
    if spec.get("kind") == "plain":
        D = BR * 2 * 3; big = Image.new("RGBA", (D, D)); bd = ImageDraw.Draw(big)
        bd.ellipse((0, 0, D - 1, D - 1), fill=hexc(spec["color"]), outline=(255, 255, 255, 255), width=12)
        text(bd, (D // 2, D // 2), spec.get("label", ""), int(D * .42), hexc(spec.get("label_color", "#FDB927")), stroke=8)
        ball = big.resize((BR * 2, BR * 2), Image.LANCZOS)
    else:
        ball = make_ball(spec, BR)

    def simulate(g):
        x, y = (X0 + X1) / 2, APEX; vx, vy = cfg.get("vx", 6.5), 0.0
        hits, path, f = [], [], 0
        for r, n in enumerate(rounds):
            U = 2 ** n - 1; rem = U; power = 1
            while rem > 0:
                top = FLOOR - STACK_H * rem / U
                vy += g; y += vy; x += vx
                if x < X0 + BR or x > X1 - BR:
                    vx = -vx; x = min(max(x, X0 + BR), X1 - BR)
                if y + BR >= top and vy > 0:
                    y = top - BR
                    take = min(power, rem); rem -= take
                    hits.append(dict(f=f, r=r, power=power, take=take, rem=rem, U=U, x=x, y_top=top))
                    power *= 2
                    vy = -math.sqrt(2 * g * max(1.0, y - APEX))
                path.append((x, y)); f += 1
                if f > NF: return None
            # round cleared: ball drops to the floor, the stack refills, bounce back up
            while True:
                vy += g; y += vy; x += vx
                if x < X0 + BR or x > X1 - BR:
                    vx = -vx; x = min(max(x, X0 + BR), X1 - BR)
                if y + BR >= FLOOR and vy > 0:
                    y = FLOOR - BR; vy = -math.sqrt(2 * g * (y - APEX)); hits.append(dict(f=f, r=r, power=power, take=0, rem=0, U=U, x=x, y_top=FLOOR, floor=True))
                    path.append((x, y)); f += 1
                    break
                path.append((x, y)); f += 1
            # refill happens while ball rises
        end = len(path)
        while len(path) < NF + 2:
            vy += g; y += vy; x += vx
            if x < X0 + BR or x > X1 - BR:
                vx = -vx; x = min(max(x, X0 + BR), X1 - BR)
            if y + BR >= FLOOR and vy > 0:
                y = FLOOR - BR; vy = -math.sqrt(2 * g * (y - APEX))
            path.append((x, y))
        return hits, path, end

    # pick gravity so the last round ends around 55s
    lo, hi = .5, 6.0
    for _ in range(30):
        g = (lo + hi) / 2
        res = simulate(g)
        if res is None or res[2] > 55 * FPS:
            lo = g
        else:
            hi = g
    g = hi; hits, path, END = simulate(g)
    while len(path) < NF:
        path.append(path[-1])
    # state over time
    sounds = []
    for h in hits:
        if h.get("floor"):
            sounds += [(h["f"], "boom", .6), (h["f"] + 3, "jingle", .7)]
        else:
            fr = 220 * 2 ** (min(h["power"], 4096).bit_length() / 3)
            sounds += [(h["f"], "hit", .7), (h["f"], f"note:{fr:.1f}", .35)]
            if h["power"] >= 64:
                sounds.append((h["f"], "whoosh", min(.6, .1 + h["power"] / 2048)))
    wr = Writer(out, sounds)
    INK = (240, 240, 245, 255)
    bg = Image.new("RGBA", (W, H), (24, 22, 26, 255)); d = ImageDraw.Draw(bg)
    text(d, (W // 2, 205), cfg["title"], fit_text(cfg["title"], 860, 54), INK, stroke=0)
    if cfg.get("subline"):
        text(d, (W // 2, 262), cfg["subline"], fit_text(cfg["subline"], 860, 32), (170, 170, 185, 255), stroke=0)
    falling = []; trail = []; hi_idx = 0
    cur_round, rem, U, power = 0, None, None, 1
    refill_f = -999; pop_f = -999; parts = []; rng = random.Random(5); shake = 0
    for f in range(NF):
        while hi_idx < len(hits) and hits[hi_idx]["f"] == f:
            h = hits[hi_idx]; hi_idx += 1
            if h.get("floor"):
                if h["r"] + 1 < len(rounds):
                    cur_round = h["r"] + 1; rem = None; power = 1; refill_f = f
                else:
                    parts = confetti(rng, h["x"], FLOOR - 40, [GOLD, WHITE, cols[h["r"] % len(cols)]], 160)
                    power = h["power"]
                continue
            Uh = h["U"]; old_rem = h["rem"] + h["take"]
            top_old = FLOOR - STACK_H * old_rem / Uh; top_new = FLOOR - STACK_H * h["rem"] / Uh
            n_lines = max(1, int((top_new - top_old) / SP))
            for k in range(min(n_lines, 90)):
                yy = top_old + (k + .5) * (top_new - top_old) / min(n_lines, 90)
                falling.append(dict(f0=f, y=yy, bx=h["x"], col=cols[h["r"] % len(cols)], k=k, n=min(n_lines, 90)))
            rem, U, power = h["rem"], Uh, h["power"] * 2
            pop_f = f; shake = min(14, 2 + h["power"].bit_length())
        frame = bg.copy(); dd = ImageDraw.Draw(frame)
        ox = rng.uniform(-shake, shake) if shake > 0 else 0; oy = rng.uniform(-shake, shake) if shake > 0 else 0
        shake = max(0, shake - 1.5)
        # power counter (never covers the box)
        sc = 1 + max(0, 6 - (f - pop_f)) * .06
        text(dd, (W // 2, 360), f"{power:,}", int(92 * sc), INK, stroke=0)
        text(dd, (W // 2, 430), "POWER", 30, (170, 170, 185, 255), stroke=0)
        # box
        bx0, by0, bx1, by1 = X0 + ox, TOP + oy, X1 + ox, FLOOR + oy
        dd.rectangle((bx0 - 3, by0 - 3, bx1 + 3, by1 + 3), outline=(235, 235, 240, 255), width=3)
        col = cols[cur_round % len(cols)]
        if rem is None:
            n0 = 2 ** rounds[cur_round] - 1
            k = min(1, (f - refill_f) / 20) if refill_f >= 0 else 1
            stack_top = FLOOR - STACK_H * k
        else:
            stack_top = FLOOR - STACK_H * rem / U
        y = FLOOR
        while y > stack_top + 1:
            dd.line((bx0, y + oy - 2, bx1, y + oy - 2), fill=col, width=4)
            y -= SP
        # broken lines swing down from the walls (clipped to the box)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        keep = []
        for L in falling:
            age = f - L["f0"]
            if age > 40:
                continue
            keep.append(L)
            a = min(1.25, .02 * age * age / 4 + .06 * age)
            fade = max(0, 1 - age / 40)
            c = L["col"][:3] + (int(255 * fade),)
            yy = L["y"] + oy + age * age * .15
            lx = L["bx"] - X0; rx = X1 - L["bx"]
            ld.line((bx0, yy, bx0 + lx * math.cos(a), yy + lx * math.sin(a)), fill=c, width=4)
            ld.line((bx1, yy, bx1 - rx * math.cos(a), yy + rx * math.sin(a)), fill=c, width=4)
        falling = keep
        if keep:
            box = (int(bx0), int(by0), int(bx1), int(by1))
            frame.alpha_composite(lay.crop(box), box[:2])
        # ball with comet trail
        x, yb = path[f]
        trail.append((x + ox, yb + oy)); trail = trail[-12:]
        for i, (tx, ty) in enumerate(trail[:-1]):
            r = BR * (i + 1) / len(trail) * .85
            dd.ellipse((tx - r, ty - r, tx + r, ty + r), fill=(120, 190, 255, int(90 * (i + 1) / len(trail))))
        frame.alpha_composite(ball, (int(x + ox - BR), int(yb + oy - BR)))
        parts = step_particles(dd, parts)
        if f >= END:
            t1 = cfg.get("end_text", f"POWER {power:,}!")
            text(dd, (W // 2, 1000), t1, fit_text(t1, 860, 90), GOLD, stroke=8, sfill=(0, 0, 0, 255))
        wr.put(frame)
    wr.close()
    return dict(g=round(g, 3), end_sec=round(END / FPS, 1), hits=len(hits))


FORMATS_EXTRA["power_double"] = power_double


# ---------------- POWER ZOOM (one continuous clip, camera zooms out as power doubles) ----------------
def power_zoom(cfg, out):
    BXW = 860; BX0 = (W - BXW) // 2; BX1 = BX0 + BXW
    CEIL, BOT = 520, 1580
    BR = cfg.get("ball_r", 52)
    NH = cfg.get("hits", 21)
    s = 1.0; h = 2.6
    T = [s * (2 ** j - 1) for j in range(NH + 2)]            # stack top depth before hit j
    A = [-h * 2 ** j for j in range(NH + 2)]                 # apex after hit j (negative = up)
    # early bounces start low and grow; apex screen y eases from ~1050 up to ~620
    def cam(j):
        lo = T[j + 1]; hi = A[j]
        prog = min(1, j / (NH - 1))
        apex_y = 1080 - 480 * prog ** .7
        top_y = 1200 + 220 * prog
        sc = (top_y - apex_y) / (lo - hi)
        off = top_y - lo * sc
        return sc, off
    # cycle lengths (frames): short low bounces early, then steady
    base = [0.9 + 1.55 * min(1, j / 6) for j in range(NH + 1)]
    k_ = 56 * FPS / (sum(base[:NH]) * FPS)
    cyc = [max(18, int(FPS * b_ * k_)) for b_ in base]
    starts = [sum(cyc[:j]) for j in range(NH + 1)]
    END = starts[NH]
    rng = random.Random(cfg.get("seed", 3))
    spec = cfg["ball"]; ball = make_ball(spec, BR)
    tcol = hexc(cfg.get("text_color", spec["color"])); acol = hexc(cfg.get("accent", "#FFC62F"))
    cord = hexc(cfg.get("cord_color", "#F0233F"))
    # horizontal motion in screen space
    xs = []; x = W / 2 - 120; vx = 7.5
    for f in range(NF):
        x += vx
        if x < BX0 + BR + 4 or x > BX1 - BR - 4:
            vx = -vx; x = min(max(x, BX0 + BR + 4), BX1 - BR - 4)
        xs.append(x)
    sounds = []
    for j in range(NH):
        lvl = min(1.0, .35 + j * .04)
        sounds += [(starts[j], "zap", lvl), (starts[j], "hit", .5)]
        land = starts[j] + int(cyc[j] * .78)
        sounds += [(land, "tick", .25), (land + 2, "note:110", .25)]
    sounds += [(END, "zap", 1.0), (END, "boom", .8), (END + 6, "jingle", .9)]
    wr = Writer(out, sounds)
    bg = Image.new("RGBA", (W, H), (22, 21, 25, 255)); d = ImageDraw.Draw(bg)
    snaps = []; trail = []; parts = []
    prev_cam = cam(0)
    def lerp_cam(c0, c1, k):
        k = k * k * (3 - 2 * k)
        return (math.exp(math.log(c0[0]) * (1 - k) + math.log(c1[0]) * k), c0[1] * (1 - k) + c1[1] * k)
    broken = 0
    for f in range(NF):
        j = max([i for i in range(NH + 1) if starts[i] <= f])
        jj = min(j, NH - 1)
        t = (f - starts[jj]) / cyc[jj] if j < NH else 1.0
        c_now = cam(jj); c_prev = cam(jj - 1) if jj > 0 else cam(0)
        sc, off = lerp_cam(c_prev, c_now, min(1, t / .35)) if j < NH else c_now
        if f == starts[j] and j < NH:
            broken += 2 ** j
            # cords between T[j] and T[j+1] snap at the ball
            y0 = T[j] * sc + off; y1 = min(BOT, T[j + 1] * sc + off)
            n = int(max(1, (y1 - y0) / 9))
            for k in range(min(n, 80)):
                snaps.append(dict(f0=f, y=y0 + (k + .5) * (y1 - y0) / min(n, 80), bx=xs[f]))
        # ball height: rise from the deepest point, fall, then sink smoothly into the cords
        SINK = cfg.get("sink", 90); dip = 0.0
        if j < NH:
            if t < .40:
                u = t / .40
                yw = A[jj] + (T[jj] - A[jj]) * (1 - u) ** 2; extra = SINK * (1 - u) ** 2
            elif t < .78:
                u = (t - .40) / .38
                yw = A[jj] + (T[jj + 1] - A[jj]) * u ** 2; extra = 0.0
            else:
                u = (t - .78) / .22
                yw = T[jj + 1]; extra = SINK * (1 - (1 - u) ** 3); dip = extra
        else:
            ff = (f - END) % 60 / 60
            yw = A[NH] + (T[NH] - A[NH]) * (1 - 2 * ff) ** 2 if ff < .5 else A[NH] + (T[NH] - A[NH]) * (2 * ff - 1) ** 2
            extra = 0.0
        yb = yw * sc + off + extra - BR
        frame = bg.copy(); dd = ImageDraw.Draw(frame)
        # header: all centered, in team colors
        power = 2 ** min(j, NH) if f >= starts[0] else 1
        text(dd, (W // 2, 205), cfg["title"], fit_text(cfg["title"], 900, 58), tcol, stroke=6, sfill=(0, 0, 0, 255))
        sz = 1 + max(0, 6 - (f - starts[min(j, NH)])) * .05
        text(dd, (W // 2, 320), f"{2 ** (min(j, NH) + 1) if f >= starts[0] else 1:,}" if False else f"{power:,}", int(110 * sz), (255, 255, 255, 255), stroke=7, sfill=(0, 0, 0, 255))
        text(dd, (W // 2, 410), f"POWER  |  CORDS BROKEN: {broken:,}", fit_text(f"POWER  |  CORDS BROKEN: {broken:,}", 900, 34), acol, stroke=4, sfill=(0, 0, 0, 255))
        # box
        dd.rectangle((BX0 - 4, CEIL - 4, BX1 + 4, BOT + 4), outline=(240, 240, 245, 255), width=4)
        stack_top = (T[min(j + (1 if t > 0 else 0), NH)] if j < NH else T[NH]) * sc + off
        stack_top = T[min(j + 1, NH)] * sc + off if f >= starts[min(j, NH)] else T[0] * sc + off
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ND = 12
        yy = max(stack_top, CEIL); i_ = 0
        bxs = xs[f]
        while yy < BOT:
            dpi = dip * max(0, 1 - .75 * i_ / ND) if (dip > 0 and i_ < ND) else 0
            if dpi > 1:
                w_ = BR * .75
                ld.line([(BX0, yy), (bxs - w_, yy + dpi), (bxs + w_, yy + dpi), (BX1, yy)], fill=cord, width=4, joint="curve")
            else:
                ld.line((BX0, yy, BX1, yy), fill=cord, width=4)
            yy += 9; i_ += 1
        keep = []
        for L in snaps:
            age = f - L["f0"]
            if age > 36:
                continue
            keep.append(L)
            a = min(1.3, .06 * age + .0025 * age * age)
            fade = max(0, 1 - age / 36)
            c = cord[:3] + (int(255 * fade),)
            yl = L["y"] + age * age * .12
            lx = L["bx"] - BX0; rx = BX1 - L["bx"]
            ld.line((BX0, yl, BX0 + lx * math.cos(a), yl + lx * math.sin(a)), fill=c, width=4)
            ld.line((BX1, yl, BX1 - rx * math.cos(a), yl + rx * math.sin(a)), fill=c, width=4)
            if age < 4:
                for _ in range(3):
                    sx = L["bx"] + rng.uniform(-40, 40)
                    ld.line((sx, yl, sx + rng.uniform(-30, 30), yl + rng.uniform(-30, 30)), fill=(170, 220, 255, 230), width=3)
        snaps = keep
        box = (BX0, CEIL, BX1, BOT)
        frame.alpha_composite(lay.crop(box), box[:2])
        # comet trail + ball
        bx = xs[f]; by = min(max(yb, CEIL + BR + 6), BOT - BR)
        trail.append((bx, by)); trail = trail[-14:]
        for i, (tx, ty) in enumerate(trail[:-1]):
            r = BR * (i + 1) / len(trail) * .8
            dd.ellipse((tx - r, ty - r, tx + r, ty + r), fill=acol[:3] + (int(110 * (i + 1) / len(trail)),))
        frame.alpha_composite(ball, (int(bx - BR), int(by - BR)))
        if f == END:
            parts = confetti(rng, bx, by, [acol, (255, 255, 255, 255), tcol], 160)
        parts = step_particles(dd, parts)
        if f >= END:
            t1 = cfg.get("end_text", f"{power:,} POWER!")
            text(dd, (W // 2, 470), t1, fit_text(t1, 900, 46), acol, stroke=5, sfill=(0, 0, 0, 255))
        wr.put(frame)
    wr.close()
    return dict(end_sec=round(END / FPS, 1), final_power=2 ** NH, broken=broken)


FORMATS_EXTRA["power_zoom"] = power_zoom


# ---------------- POWER PIERCE (cords snap one by one as the ball cuts through) ----------------
def power_pierce(cfg, out):
    BXW = 860; BX0 = (W - BXW) // 2; BX1 = BX0 + BXW
    CEIL, BOT = 520, 1580
    BR = cfg.get("ball_r", 52); NH = cfg.get("hits", 21)
    h = 2.6
    T = [2 ** j - 1.0 for j in range(NH + 2)]     # stack top depth before hit j (world)
    A = [-h * 2 ** j for j in range(NH + 2)]      # apex after hit j

    def cam(j):
        prog = min(1, max(0, j) / (NH - 1))
        apex_y = 1080 - 480 * prog ** .7
        top_y = 1130 + 120 * prog
        lo, hi = T[j + 1], A[j]
        sc = (top_y - apex_y) / (lo - hi)
        return sc, top_y - lo * sc

    def lerp_cam(c0, c1, k):
        k = max(0, min(1, k)); k = k * k * (3 - 2 * k)
        return (math.exp(math.log(c0[0]) * (1 - k) + math.log(c1[0]) * k), c0[1] * (1 - k) + c1[1] * k)

    base = [0.9 + 1.7 * min(1, j / 6) for j in range(NH + 1)]
    kk = 56 * FPS / (sum(base[:NH]) * FPS)
    cyc = [max(20, int(FPS * b_ * kk)) for b_ in base]
    starts = [sum(cyc[:j]) for j in range(NH + 1)]
    END = starts[NH]
    P = [0.30 + 0.25 * j / (NH - 1) for j in range(NH + 1)]   # share of each cycle spent cutting (grows)
    rng = random.Random(cfg.get("seed", 3))
    ball = make_ball(cfg["ball"], BR)
    tcol = hexc(cfg.get("text_color", cfg["ball"]["color"])); acol = hexc(cfg.get("accent", "#FFC62F"))
    cord = hexc(cfg.get("cord_color", "#F0233F"))
    xs = []; x = W / 2 - 120; vx = 7.5
    for f in range(NF):
        x += vx * (0.35 if False else 1)
        if x < BX0 + BR + 4 or x > BX1 - BR - 4:
            vx = -vx; x = min(max(x, BX0 + BR + 4), BX1 - BR - 4)
        xs.append(x)

    def cam_at(j, t, ph):
        c0 = cam(j - 1) if j else cam(0); c1 = cam(j)
        if ph == "cut":
            u = t / P[j]; k = .45 * max(0, (u - .7) / .3)
        else:
            ua = (t - P[j]) / (1 - P[j]); k = .45 + .55 * min(1, ua / .3)
        return lerp_cam(c0, c1, k)

    def ease_cut(u):            # fast at first, slows the deeper it goes
        return 1 - (1 - u) ** 2.6

    def ball_world(f):
        if f >= END:
            ff = (f - END) % 60 / 60
            return (A[NH] + (T[NH] - A[NH]) * (1 - 2 * ff) ** 2 if ff < .5 else A[NH] + (T[NH] - A[NH]) * (2 * ff - 1) ** 2), NH, 1.0, "air"
        j = max(i for i in range(NH) if starts[i] <= f)
        t = (f - starts[j]) / cyc[j]
        if t < P[j]:
            u = t / P[j]
            return T[j] + (T[j + 1] - T[j]) * ease_cut(u), j, t, "cut"
        u = (t - P[j]) / (1 - P[j])
        if u < .5:
            return A[j] + (T[j + 1] - A[j]) * (1 - 2 * u) ** 2, j, t, "air"
        return A[j] + (T[j + 1] - A[j]) * (2 * u - 1) ** 2, j, t, "air"

    # representative cords per chunk (each one stands for 2^j / n real cords)
    REPS = []
    for j in range(NH):
        n = int(min(2 ** j, 48))
        REPS.append([T[j] + (T[j + 1] - T[j]) * (k + .5) / n for k in range(n)])
    STRETCH = 30
    # precompute snap frames (ball bottom passes cord + stretch) for sound + counters
    snap_f = [[None] * len(REPS[j]) for j in range(NH)]
    for f in range(END):
        yw, j, t, ph = ball_world(f)
        if ph != "cut":
            continue
        s_, o_ = cam_at(j, t, ph)
        bb = yw * s_ + o_
        for k, cy in enumerate(REPS[j]):
            if snap_f[j][k] is None and bb >= cy * s_ + o_ + STRETCH * (1 if k < len(REPS[j]) - 1 else 0):
                snap_f[j][k] = f
    for j in range(NH):
        for k in range(len(REPS[j])):
            if snap_f[j][k] is None:
                snap_f[j][k] = starts[j] + int(cyc[j] * P[j]) - 1
    sounds = []; last_zap = -9
    for j in range(NH):
        for k, sf in enumerate(snap_f[j]):
            if sf - last_zap >= 2:
                sounds.append((sf, "zap", min(.55, .22 + .015 * j))); last_zap = sf
        sounds.append((starts[j], "hit", .5))
    sounds += [(END, "boom", .7), (END + 6, "jingle", .9)]
    wr = Writer(out, sounds)
    bg = Image.new("RGBA", (W, H), (22, 21, 25, 255))
    snaps = []; trail = []; parts = []; broken = 0
    for f in range(NF):
        yw, j, t, ph = ball_world(f)
        if f < END:
            sc, off = cam_at(j, t, ph)
        else:
            sc, off = cam(NH - 1)
        frame = bg.copy(); dd = ImageDraw.Draw(frame)
        bxs = xs[f]
        bb = yw * sc + off                      # ball bottom (screen)
        # newly snapped cords this frame
        if f < END:
            for k, sf in enumerate(snap_f[j]):
                if sf == f:
                    halves = []
                    for side, L_ in ((0, bxs - BX0), (1, BX1 - bxs)):
                        halves.append(dict(side=side, L=max(20.0, L_), th=0.0, om=rng.uniform(.004, .012), free=False, dy=0.0, vy=0.0))
                    snaps.append(dict(f0=f, yw=REPS[j][k], halves=halves))
                    broken += (2 ** j) / len(REPS[j])
        jn = j if f < END else NH
        power = 2 ** min(jn, NH)
        text(dd, (W // 2, 205), cfg["title"], fit_text(cfg["title"], 900, 58), tcol, stroke=6, sfill=(0, 0, 0, 255))
        hit_age = f - starts[min(j, NH - 1)] if f < END else 99
        szk = 1 + max(0, 6 - hit_age) * .05
        text(dd, (W // 2, 320), f"{power:,}", int(110 * szk), (255, 255, 255, 255), stroke=7, sfill=(0, 0, 0, 255))
        lab = f"POWER  |  CORDS BROKEN: {int(round(broken)):,}"
        text(dd, (W // 2, 410), lab, fit_text(lab, 900, 34), acol, stroke=4, sfill=(0, 0, 0, 255))
        dd.rectangle((BX0 - 4, CEIL - 4, BX1 + 4, BOT + 4), outline=(240, 240, 245, 255), width=4)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)

        def cordline(y, dip):
            if dip > 1:
                w_ = BR * .7
                ld.line([(BX0, y), (bxs - w_, y + dip), (bxs + w_, y + dip), (BX1, y)], fill=cord, width=4, joint="curve")
            else:
                ld.line((BX0, y, BX1, y), fill=cord, width=4)
        # remaining cords of the current chunk (not yet snapped)
        if f < END:
            for k, cyw in enumerate(REPS[j]):
                if snap_f[j][k] > f:
                    cy = cyw * sc + off
                    if cy > BOT:
                        break
                    dip = max(0.0, bb - cy) if ph == "cut" else 0.0
                    cordline(cy, min(dip, STRETCH + 4))
            deep_top = T[j + 1] * sc + off
        else:
            deep_top = T[NH] * sc + off
        # the solid stack below the current chunk
        yy = max(deep_top, CEIL)
        while yy < BOT:
            ld.line((BX0, yy, BX1, yy), fill=cord, width=4); yy += 9
        keep = []
        GR = cfg.get("rod_gravity", .55)
        for L in snaps:
            age = f - L["f0"]
            if age > 110:
                continue
            ypiv = L["yw"] * sc + off
            alive = False
            for hv in L["halves"]:
                # pinned rod swinging under gravity, then it lets go and falls
                if not hv["free"]:
                    hv["om"] += 1.5 * GR / hv["L"] * math.cos(hv["th"]); hv["om"] *= .995; hv["th"] += hv["om"]
                    if hv["th"] > 1.35 or age > 70:
                        hv["free"] = True
                else:
                    hv["vy"] += GR * .6; hv["dy"] += hv["vy"]; hv["th"] += hv["om"] * .6
                py = ypiv + hv["dy"]
                if py > BOT + 40:
                    continue
                alive = True
                fade = max(0.0, min(1.0, (110 - age) / 30))
                c = cord[:3] + (int(255 * fade),)
                if hv["side"] == 0:
                    x0_, x1_ = BX0, BX0 + hv["L"] * math.cos(hv["th"])
                else:
                    x0_, x1_ = BX1, BX1 - hv["L"] * math.cos(hv["th"])
                ld.line((x0_, py, x1_, py + hv["L"] * math.sin(hv["th"])), fill=c, width=4)
            if age < 3:
                bxp = L["halves"][0]["L"] + BX0
                for _ in range(3):
                    sx = bxp + rng.uniform(-35, 35)
                    ld.line((sx, ypiv, sx + rng.uniform(-28, 28), ypiv + rng.uniform(-28, 28)), fill=(170, 220, 255, 230), width=3)
            if alive:
                keep.append(L)
        snaps = keep
        box = (BX0, CEIL, BX1, BOT)
        frame.alpha_composite(lay.crop(box), box[:2])
        by = min(max(bb - BR, CEIL + BR + 6), BOT - BR)
        trail.append((bxs, by)); trail = trail[-14:]
        for i, (tx, ty) in enumerate(trail[:-1]):
            r = BR * (i + 1) / len(trail) * .8
            dd.ellipse((tx - r, ty - r, tx + r, ty + r), fill=acol[:3] + (int(110 * (i + 1) / len(trail)),))
        frame.alpha_composite(ball, (int(bxs - BR), int(by - BR)))
        if f == END:
            parts = confetti(rng, bxs, by, [acol, (255, 255, 255, 255), tcol], 160)
        parts = step_particles(dd, parts)
        if f >= END:
            t1 = cfg.get("end_text", f"{power:,} POWER!")
            text(dd, (W // 2, 470), t1, fit_text(t1, 900, 46), acol, stroke=5, sfill=(0, 0, 0, 255))
        wr.put(frame)
    wr.close()
    return dict(end_sec=round(END / FPS, 1), final_power=2 ** NH, broken=int(round(broken)))


FORMATS_EXTRA["power_pierce"] = power_pierce


def steel_bg(header_h=600):
    """Dark, gritty steel look: charcoal plates, rivets, diagonal scratches, red accent bars."""
    rng = np.random.default_rng(7)
    base = np.zeros((H, W, 3), np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    base[...] = 26 + 10 * np.exp(-((xx - W / 2) ** 2 + (yy - 1050) ** 2) / (2 * 620 ** 2))[..., None]
    base += rng.normal(0, 4.5, (H, W, 1))                     # grain
    for _ in range(260):                                        # brushed scratches
        x0, y0 = rng.uniform(0, W), rng.uniform(0, H); L = rng.uniform(40, 220)
        n = int(L); xs_ = (x0 + np.arange(n) * .87).astype(int); ys_ = (y0 + np.arange(n) * .5).astype(int)
        ok = (xs_ < W) & (ys_ < H)
        base[ys_[ok], xs_[ok]] += rng.uniform(6, 14)
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    for y in range(0, H, 240):                                  # plate seams + rivets
        d.line((0, y, W, y), fill=(12, 12, 14, 255), width=3)
        d.line((0, y + 2, W, y + 2), fill=(52, 52, 58, 255), width=1)
        for x in range(30, W, 150):
            d.ellipse((x - 6, y + 14, x + 6, y + 26), fill=(60, 60, 66, 255), outline=(14, 14, 16, 255), width=2)
    d.rectangle((0, 0, W, header_h), fill=(10, 10, 12, 230))
    d.rectangle((0, header_h - 8, W, header_h), fill=(190, 22, 34, 255))
    d.rectangle((0, header_h, W, header_h + 4), fill=(0, 0, 0, 255))
    return im, d


def court_bg(header_h=600):
    """Dark, moody hardwood court for NBA videos."""
    rng = np.random.default_rng(3)
    img = np.zeros((H, W, 3), np.float32)
    pw = 54
    for i, x in enumerate(range(0, W, pw)):
        tone = rng.uniform(.82, 1.0)
        img[:, x:x + pw] = np.array([92, 60, 36]) * tone
        for y in range(int(rng.uniform(0, 300)), H, 300):
            img[y:y + 2, x:x + pw] *= .6
        img[:, x:x + 2] *= .55
    img += rng.normal(0, 4, (H, W, 1))
    yy, xx = np.mgrid[0:H, 0:W]
    vig = np.exp(-((xx - W / 2) ** 2 / (2 * 700 ** 2) + (yy - 1050) ** 2 / (2 * 900 ** 2)))
    img *= (.45 + .55 * vig)[..., None]
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.rectangle((W // 2 - 250, 0, W // 2 + 250, H), fill=(90, 18, 22, 140))
    d.arc((W // 2 - 520, H - 1150, W // 2 + 520, H + 120), 180, 360, fill=(220, 220, 220, 160), width=8)
    d.rectangle((0, 0, W, header_h), fill=(8, 8, 10, 225))
    d.rectangle((0, header_h - 8, W, header_h), fill=(190, 22, 34, 255))
    return im, d


# ---------------- WEAPONS ROYALE (weapons orbit each ball; only weapon hits do damage) ----------------
WEAPONS = {
    #          dmg, reach, spin(rad/frame), head radius, knockback
    "SWORD":  dict(dmg=9,  reach=118, spin=.105, head=20, kb=5,  col="#D8DEE9"),
    "AXE":    dict(dmg=15, reach=108, spin=.070, head=24, kb=7,  col="#B0B7C3"),
    "HAMMER": dict(dmg=20, reach=104, spin=.052, head=28, kb=13, col="#9AA3AF"),
    "SPEAR":  dict(dmg=7,  reach=150, spin=.085, head=16, kb=4,  col="#E5C07B"),
    "MACE":   dict(dmg=12, reach=112, spin=.080, head=26, kb=8,  col="#A3A3A3"),
}


def draw_weapon(dd, kind, cx, cy, ang, R):
    W_ = WEAPONS[kind]; ca, sa = math.cos(ang), math.sin(ang)
    k = R / 58

    def P(a, b):  # a along weapon, b sideways (drawn at R=58 scale, then scaled)
        return (cx + k * (ca * a - sa * b), cy + k * (sa * a + ca * b))
    wood = (120, 78, 40, 255); steel = hexc(W_["col"]); dark = (40, 44, 52, 255)
    r0, rr = 52, W_["reach"]
    if kind == "SWORD":
        dd.line([P(r0, 0), P(r0 + 22, 0)], fill=wood, width=max(1, int(9 * k)))
        dd.line([P(r0 + 22, -16), P(r0 + 22, 16)], fill=dark, width=max(1, int(8 * k)))
        dd.polygon([P(r0 + 24, -9), P(rr + 6, -6), P(rr + 22, 0), P(rr + 6, 6), P(r0 + 24, 9)], fill=steel, outline=dark)
    elif kind == "AXE":
        dd.line([P(r0, 0), P(rr + 10, 0)], fill=wood, width=max(1, int(9 * k)))
        dd.polygon([P(rr - 18, 4), P(rr - 26, 30), P(rr + 4, 38), P(rr + 14, 6)], fill=steel, outline=dark)
    elif kind == "HAMMER":
        dd.line([P(r0, 0), P(rr, 0)], fill=wood, width=max(1, int(10 * k)))
        dd.polygon([P(rr - 10, -26), P(rr + 22, -26), P(rr + 22, 26), P(rr - 10, 26)], fill=steel, outline=dark)
    elif kind == "SPEAR":
        dd.line([P(r0, 0), P(rr - 6, 0)], fill=wood, width=max(1, int(7 * k)))
        dd.polygon([P(rr - 10, -9), P(rr + 22, 0), P(rr - 10, 9)], fill=steel, outline=dark)
    else:  # MACE
        dd.line([P(r0, 0), P(rr - 14, 0)], fill=wood, width=max(1, int(9 * k)))
        hx, hy = P(rr + 2, 0)
        for j_ in range(8):
            a = j_ * math.pi / 4
            dd.line([(hx, hy), (hx + math.cos(a) * 30 * k, hy + math.sin(a) * 30 * k)], fill=dark, width=max(1, int(6 * k)))
        dd.ellipse((hx - 19 * k, hy - 19 * k, hx + 19 * k, hy + 19 * k), fill=steel, outline=dark, width=max(1, int(3 * k)))


def weapons_royale(cfg, out):
    C = np.array([540., 1050.]); R0 = 420; BR = cfg.get("ball_r", 58); KW = BR / 58
    players = cfg["players"]; N = len(players)
    MAXF = 100 * FPS
    DM = cfg.get("dmg_mult", .6)
    LO, HI = cfg.get("fight_sec", (66, 84))

    def ring_r(f):
        return R0 - 150 * min(1, max(0, (f - 45 * FPS) / (40 * FPS)))

    def sim(seed):
        rng = random.Random(seed)
        p = [C + np.array([math.cos(2 * math.pi * i / N - math.pi / 2), math.sin(2 * math.pi * i / N - math.pi / 2)]) * 250 for i in range(N)]
        v = [rd.rotate(np.array([7.5, 0.]), rng.uniform(0, 6.28)) for _ in range(N)]
        ang = [rng.uniform(0, 6.28) for _ in range(N)]
        sdir = [rng.choice([-1, 1]) for _ in range(N)]
        hp = [100] * N; alive = [True] * N; dead_f = [None] * N
        cool = {}; frames = []; events = []; clangs = []
        for f in range(MAXF):
            rr_ = ring_r(f)
            al = [i for i in range(N) if alive[i]]
            for i in al:
                others = [j for j in al if j != i]
                if others:
                    j = min(others, key=lambda j: np.linalg.norm(p[j] - p[i]))
                    dv = p[j] - p[i]; v[i] += dv / (np.linalg.norm(dv) + 1e-6) * (.10 + .10 * (N - len(al)) / N)
                v[i] = v[i] / np.linalg.norm(v[i]) * (7.5 + 1.5 * (N - len(al)) / N)
                p[i] = p[i] + v[i]
                ang[i] += WEAPONS[players[i]["weapon"]]["spin"] * sdir[i]
                rel = p[i] - C; dist = np.linalg.norm(rel)
                if dist > rr_ - BR:
                    n = rel / dist; vn = np.dot(v[i], n)
                    if vn > 0:
                        v[i] = rd.rotate(v[i] - 2 * vn * n, rng.uniform(-.25, .25))
                    p[i] = C + n * (rr_ - BR)
            # ball-ball bumps (no damage)
            for a_ in range(len(al)):
                for b_ in range(a_ + 1, len(al)):
                    i, j = al[a_], al[b_]
                    dv = p[j] - p[i]; dist = np.linalg.norm(dv)
                    if dist < 2 * BR:
                        n = dv / dist; ov = 2 * BR - dist
                        p[i] -= n * ov / 2; p[j] += n * ov / 2
                        u = np.dot(v[j] - v[i], n)
                        if u < 0:
                            v[i] += u * n; v[j] -= u * n
            # weapon vs weapon clash: both bounce their spin
            heads = {}
            for i in al:
                Wi = WEAPONS[players[i]["weapon"]]
                heads[i] = p[i] + np.array([math.cos(ang[i]), math.sin(ang[i])]) * (Wi["reach"] * KW + 6)
            for a_ in range(len(al)):
                for b_ in range(a_ + 1, len(al)):
                    i, j = al[a_], al[b_]
                    Wi, Wj = WEAPONS[players[i]["weapon"]], WEAPONS[players[j]["weapon"]]
                    if np.linalg.norm(heads[i] - heads[j]) < (Wi["head"] + Wj["head"]) * KW and f - cool.get(("c", i, j), -99) > 10:
                        cool[("c", i, j)] = f; sdir[i] *= -1; sdir[j] *= -1
                        clangs.append((f, (heads[i] + heads[j]) / 2))
            # weapon hits on bodies: the only source of damage
            for i in al:
                Wi = WEAPONS[players[i]["weapon"]]
                for j in al:
                    if i == j or not alive[j]:
                        continue
                    if np.linalg.norm(heads[i] - p[j]) < BR + Wi["head"] * KW and f - cool.get((i, j), -99) > 14:
                        cool[(i, j)] = f
                        dmg = cfg["equal_dmg"] if cfg.get("equal_dmg") else max(2, int(round(Wi["dmg"] * DM)))
                        hp[j] = max(0, hp[j] - dmg)
                        n = (p[j] - p[i]); n = n / (np.linalg.norm(n) + 1e-6)
                        v[j] = v[j] + n * Wi["kb"]
                        sdir[i] *= -1
                        events.append(dict(f=f, att=i, vic=j, dmg=dmg, at=p[j].copy(), hp=hp[j]))
                        if hp[j] == 0:
                            alive[j] = False; dead_f[j] = f
            frames.append(([q.copy() for q in p], list(ang), list(hp), list(alive), rr_))
            if sum(alive) == 1:
                return frames, events, clangs, dead_f, f
        return None

    res = None
    for seed in range(cfg.get("seed", 1), cfg.get("seed", 1) + 400):
        res = sim(seed)
        if cfg.get("force_seed"):
            break
        if cfg.get("debug") and res:
            fs_ = sorted(x for x in res[3] if x is not None); hf_ = [0] + [e["f"] for e in res[1]] + [res[4]]
            print(seed, round(res[4] / FPS, 1), 'maxgap', round(max(b - a for a, b in zip(hf_, hf_[1:])) / FPS, 1), 'deaths', [round(x / FPS) for x in fs_], flush=True)
        if res and LO * FPS <= res[4] <= HI * FPS:
            fs = sorted(x for x in res[3] if x is not None)
            hf = [0] + [e["f"] for e in res[1]] + [res[4]]
            gap = max(b - a for a, b in zip(hf, hf[1:]))
            spread = max(b - a for a, b in zip([0] + fs, fs))
            if fs[0] > 10 * FPS and gap < 6 * FPS and (spread < 26 * FPS or N <= 2):
                break
    frames, events, clangs, dead_f, end_f = res
    win = [i for i in range(N) if frames[-1][3][i]][0]
    TOT = end_f + 5 * FPS
    balls = [make_ball(pl, BR) for pl in players]
    MR = 56 if N <= 2 else 36
    minis = [make_ball(pl, MR) for pl in players]
    # background: hardwood-ish? use football field to match the page, centered arena
    if cfg.get("style") == "steel":
        bg, d = steel_bg(header_h=600)
        text(d, (W // 2, 200), cfg["title"], fit_text(cfg["title"], 880, 62), WHITE, stroke=8, sfill=(150, 10, 20, 255))
        text(d, (W // 2, 262), cfg["subline"], fit_text(cfg["subline"], 880, 34), (235, 60, 60, 255), stroke=5, sfill=(0, 0, 0, 255))
    else:
        bg, d = field_bg(header_h=600)
        text(d, (W // 2, 200), cfg["title"], fit_text(cfg["title"], 880, 56), hexc("#FFD43B"), stroke=6)
        text(d, (W // 2, 258), cfg["subline"], fit_text(cfg["subline"], 880, 34), WHITE, stroke=4)
    cw = 880 / N
    for k, pl in enumerate(players):
        cx = 100 + cw * k + cw / 2
        Wk = WEAPONS[pl["weapon"]]
        if N <= 2:
            continue
        text(d, (cx, 393), pl["name"], fit_text(pl["name"], cw - 10, 28), lighten(hexc(pl["color"]), .45), stroke=4)
        wl = f"{pl['weapon']} {cfg['equal_dmg'] if cfg.get('equal_dmg') else max(2, int(round(Wk['dmg'] * cfg.get('dmg_mult', .6))))} DMG" if N <= 5 else pl['weapon']
        text(d, (cx, 422), wl, fit_text(wl, cw - 10, 22), (255, 230, 140, 255), stroke=3)
    sounds = []
    for k_, e in enumerate(events):
        sounds.append((e["f"], "hit", min(.9, .3 + e["dmg"] / 25)))
        sounds.append((e["f"] + 1, f"yell:{k_ * 7 + 3},{min(1.5, e['dmg'] / 12):.2f}", .55 + .02 * e["dmg"]))
    for cf, _ in clangs:
        sounds.append((cf, "tick", .35))
    for df in dead_f:
        if df is not None:
            sounds += [(df, "boom", .7), (df + 1, "whoosh", .4)]
    sounds += [(end_f + 4, "jingle", .9)]
    wr = Writer(out, sounds, dur=TOT / FPS)
    rng = random.Random(7); pops = []; parts = []; flash = [0] * N; drops = []; banner = None; ei = 0
    for f in range(TOT):
        ps, angs, hpf, alf, rr_ = frames[min(f, end_f)]
        frame = bg.copy(); dd = ImageDraw.Draw(frame)
        while ei < len(events) and events[ei]["f"] == f:
            e = events[ei]; ei += 1
            flash[e["vic"]] = 7
            big = e["dmg"] >= 15
            pops.append(dict(f0=f, x=e["at"][0] + rng.uniform(-25, 25), y=e["at"][1] - BR - 18, t=f"-{e['dmg']}", sz=64 if big else 52))
            parts += [[e["at"][0], e["at"][1], rng.uniform(-7, 7), rng.uniform(-9, 2), rng.randint(10, 20), (230, 40, 50, 255)] for _ in range(10 if big else 6)]
            if e["hp"] == 0:
                v_ = e["vic"]
                parts += confetti(rng, *e["at"], [hexc(players[v_]["color"]), WHITE], 60)
                drops.append(dict(f0=f, x=e["at"][0], y=e["at"][1], ang=angs[v_], kind=players[v_]["weapon"], vy=-6))
                banner = (f, f"{players[v_]['name']} {'ARE' if players[v_]['kind'] == 'logo' else 'IS'} OUT!  {players[e['att']]['name']} {players[e['att']]['weapon']} GOT {'THEM' if players[v_]['kind'] == 'logo' else 'HIM'}")
        # arena
        if cfg.get("style") == "steel":
            dd.ellipse((C[0] - rr_ - 22, C[1] - rr_ - 22, C[0] + rr_ + 22, C[1] + rr_ + 22), fill=(0, 0, 0, 255))
            dd.ellipse((C[0] - rr_ - 14, C[1] - rr_ - 14, C[0] + rr_ + 14, C[1] + rr_ + 14), fill=(185, 20, 32, 255))
            dd.ellipse((C[0] - rr_ - 4, C[1] - rr_ - 4, C[0] + rr_ + 4, C[1] + rr_ + 4), fill=(70, 72, 78, 255))
            dd.ellipse((C[0] - rr_, C[1] - rr_, C[0] + rr_, C[1] + rr_), fill=(36, 38, 46, 255))
            for k in range(12):
                a = k * math.pi / 6 + f * .004
                bx_, by_ = C[0] + math.cos(a) * (rr_ + 9), C[1] + math.sin(a) * (rr_ + 9)
                dd.ellipse((bx_ - 5, by_ - 5, bx_ + 5, by_ + 5), fill=(210, 210, 215, 255), outline=(0, 0, 0, 255), width=2)
        else:
            dd.ellipse((C[0] - rr_ - 12, C[1] - rr_ - 12, C[0] + rr_ + 12, C[1] + rr_ + 12), fill=(200, 30, 45, 255))
            dd.ellipse((C[0] - rr_, C[1] - rr_, C[0] + rr_, C[1] + rr_), fill=(34, 38, 52, 255))
        if R0 - rr_ > 2 and f < end_f:
            text(dd, (W // 2, C[1] + rr_ + 40), "RING CLOSING IN", 34, (255, 120, 120, 255), stroke=4)
        for c_f, at in clangs:
            if 0 <= f - c_f < 6:
                for _ in range(2):
                    a = rng.uniform(0, 6.28)
                    dd.line((at[0], at[1], at[0] + math.cos(a) * 26, at[1] + math.sin(a) * 26), fill=(255, 235, 140, 255), width=4)
        for dr in drops:
            age = f - dr["f0"]
            if age < 40:
                dr["vy"] += .7; dr["y"] += dr["vy"]; dr["ang"] += .15
                draw_weapon(dd, dr["kind"], dr["x"], dr["y"], dr["ang"], BR)
        for i in range(N):
            if not alf[i]:
                continue
            x, y = ps[i]
            draw_weapon(dd, players[i]["weapon"], x, y, angs[i], BR)
        for i in range(N):
            if not alf[i]:
                continue
            x, y = ps[i]
            b = balls[i]
            if flash[i] > 0:
                b = b.copy(); red = Image.new("RGBA", b.size, (255, 40, 40, 255))
                b.paste(red, (0, 0), Image.eval(b.split()[3], lambda a_, k=flash[i]: int(a_ * .09 * k)))
                flash[i] -= 1
            frame.alpha_composite(b, (int(x - BR), int(y - BR)))
            # clear HP bar with number
            bw_, bh_ = 128, 26; hpv = hpf[i]
            bx_, by_ = x - bw_ / 2, y + BR + 8
            dd.rounded_rectangle((bx_, by_, bx_ + bw_, by_ + bh_), 9, fill=(10, 12, 16, 255), outline=WHITE, width=2)
            fr = hpv / 100
            if fr > 0:
                colr = (70, 220, 90, 255) if fr > .5 else (255, 200, 40, 255) if fr > .25 else (240, 60, 60, 255)
                dd.rounded_rectangle((bx_ + 3, by_ + 3, bx_ + 3 + (bw_ - 6) * fr, by_ + bh_ - 3), 7, fill=colr)
            text(dd, (x, by_ + bh_ / 2), str(hpv), 22, WHITE, stroke=3)
        for pp in pops:
            age = f - pp["f0"]
            if age < 26:
                sc_ = 1 + max(0, 4 - age) * .1
                text(dd, (pp["x"], pp["y"] - age * 2.2), pp["t"], int(pp["sz"] * sc_), (255, 50, 50, 255), stroke=6, sfill=(255, 255, 255, 255))
        pops = [pp for pp in pops if f - pp["f0"] < 26]
        parts = step_particles(dd, parts)
        # roster with live HP
        for k, pl in enumerate(players):
            cx = 100 + cw * k + cw / 2
            im = minis[k] if alf[k] else minis[k].convert("LA").convert("RGBA")
            my = 300 if N > 2 else 290
            frame.alpha_composite(im, (int(cx - MR), my))
            bwr, bhr = (min(140, int(cw - 14)), 24) if N > 2 else (330, 38)
            bx_, by_ = cx - bwr / 2, (440 if N > 2 else 455)
            dd.rounded_rectangle((bx_, by_, bx_ + bwr, by_ + bhr), 8, fill=(10, 12, 16, 255), outline=WHITE, width=2)
            fr = hpf[k] / 100
            if fr > 0:
                colr = (70, 220, 90, 255) if fr > .5 else (255, 200, 40, 255) if fr > .25 else (240, 60, 60, 255)
                dd.rounded_rectangle((bx_ + 3, by_ + 3, bx_ + 3 + (bwr - 6) * fr, by_ + bhr - 3), 6, fill=colr)
            text(dd, (cx, by_ + bhr / 2), (f"{hpf[k]} HP" if N <= 5 else str(hpf[k])) if alf[k] else "OUT", 20 if N > 2 else 30, WHITE, stroke=3)
            if not alf[k]:
                cy_ = my + MR
                dd.line((cx - MR * .75, cy_ - MR * .75, cx + MR * .75, cy_ + MR * .75), fill=(255, 60, 60, 255), width=8)
                dd.line((cx - MR * .75, cy_ + MR * .75, cx + MR * .75, cy_ - MR * .75), fill=(255, 60, 60, 255), width=8)
        if f < end_f + 8:
            if banner and f - banner[0] < 50:
                text(dd, (W // 2, 520), banner[1], fit_text(banner[1], 880, 38), (255, 90, 90, 255), stroke=5)
            else:
                text(dd, (W // 2, 520), f"PLAYERS LEFT: {sum(alf)}" if N > 2 else f"{players[0]['weapon']} vs {players[1]['weapon']}  |  {cfg.get('equal_dmg', '')} DMG PER HIT", 44 if N > 2 else 36, GOLD, stroke=5)
        else:
            win_banner(dd, f, end_f + 8, players[win], f"{hpf[win]} HP LEFT. THE {players[win]['weapon']} SURVIVES", y=548)
        if f == end_f:
            parts += confetti(rng, *ps[win], [GOLD, WHITE, hexc(players[win]["color"])], 160)
        wr.put(frame)
    wr.close()
    return dict(seed=seed, winner=players[win]["name"], end_sec=round(end_f / FPS, 1), total_sec=round(TOT / FPS, 1),
                order=[players[i]["name"] for i in sorted([i for i in range(N) if dead_f[i] is not None], key=lambda i: dead_f[i])])


FORMATS_EXTRA["weapons_royale"] = weapons_royale


# ---------------- PUCK GOAL (spinning rink with a goal gap; scripted final score, real physics) ----------------
def ice_bg(header_h=620):
    rng = np.random.default_rng(11)
    img = np.zeros((H, W, 3), np.float32) + np.array([222, 233, 242], np.float32)
    img += rng.normal(0, 3.5, (H, W, 1))
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    for _ in range(420):
        x0, y0 = rng.uniform(0, W), rng.uniform(header_h, H); L = rng.uniform(30, 260); a = rng.uniform(-.6, .6) + rng.choice([0, math.pi / 2])
        d.line((x0, y0, x0 + L * math.cos(a), y0 + L * math.sin(a)), fill=(246, 250, 253, 255), width=int(rng.integers(1, 3)))
    for y, c in ((800, (40, 90, 200)), (1320, (40, 90, 200)), (1060, (200, 30, 40))):
        d.rectangle((0, y - 9, W, y + 9), fill=c + (255,))
    d.rectangle((0, 0, W, header_h), fill=(8, 10, 14, 255))
    d.rectangle((0, header_h - 8, W, header_h), fill=(200, 24, 36, 255))
    return im, d


def make_puck(img_path, R, leather=False):
    S = 3; D = R * 2 * S
    pk = Image.new("RGBA", (D, D), (0, 0, 0, 0)); d = ImageDraw.Draw(pk)
    d.ellipse((0, 0, D - 1, D - 1), fill=(120, 62, 28, 255) if leather else (14, 14, 16, 255))
    d.ellipse((S * 3, S * 3, D - 1 - S * 3, D - 1 - S * 3), outline=(250, 250, 250, 255) if leather else (70, 70, 76, 255), width=S * (2 if leather else 3))
    fr = int(R * .87 * S)
    c = D // 2
    d.ellipse((c - fr, c - fr, c + fr, c + fr), fill=(250, 250, 250, 255))
    logo = Image.open(img_path).convert("RGBA"); logo = logo.crop(logo.getbbox())
    diag = math.hypot(*logo.size); sc = 2 * fr * .95 / diag        # whole logo fits inside the face
    logo = logo.resize((max(1, int(logo.width * sc)), max(1, int(logo.height * sc))), Image.LANCZOS)
    pk.alpha_composite(logo, (c - logo.width // 2, c - logo.height // 2))
    return pk.resize((R * 2, R * 2), Image.LANCZOS)


def puck_goal(cfg, out):
    C = np.array([540., 1060.]); RR = cfg.get("rink_r", 352); PR = cfg.get("puck_r", 84)
    GH = cfg.get("gap_half", .36); OM = cfg.get("spin", .016); SP = cfg.get("speed", 10.5)
    POST_R = 13
    teams = cfg["teams"]                         # [away, home]
    seq = cfg["goals"]                           # list of periods, each a list of team indexes
    PF = int(cfg.get("period_sec", 17) * FPS); CEL = cfg.get("cel_frames", 84); INTRO = 32; ENDC = 45; OUTRO = 5 * FPS
    rng0 = random.Random(cfg.get("seed", 1))
    FB = cfg.get("theme") == "football"; WS = "hit" if FB else "boards"; HS = "pop" if FB else "clack"

    def wrap(a):
        return (a + math.pi) % (2 * math.pi) - math.pi

    def seg(seed, g0, nmax):
        rng = random.Random(seed)
        off = rng.uniform(-60, 60)
        p = [C + np.array([-120., off]), C + np.array([120., -off])]
        v = [rd.rotate(np.array([SP, 0.]), rng.uniform(0, 6.283)) for _ in range(2)]
        goal = None; scorer = None; fr = []; walls = []; hits = []
        for f in range(nmax):
            ga = (OM * (g0 + f)) % (2 * math.pi)
            for i in range(2):
                if scorer == i:
                    v[i] *= .9; p[i] = p[i] + v[i]; continue
                p[i] = p[i] + v[i]
                rel = p[i] - C; dist = np.linalg.norm(rel)
                da = wrap(math.atan2(rel[1], rel[0]) - ga)
                if abs(da) < GH:
                    # inside the opening: the only things to hit are the two posts (drawn as dots at the gap ends).
                    # Honest geometry (Carter, Dec 14): a ball whose center is in the opening is never stopped by an
                    # invisible wall; it either clips a post and deflects, or it goes through and scores.
                    for sgn in (-1, 1):
                        q = C + RR * np.array([math.cos(ga + sgn * GH), math.sin(ga + sgn * GH)])
                        dq = p[i] - q; dd = np.linalg.norm(dq)
                        if dd < PR + POST_R:
                            nq = dq / dd; vn = np.dot(v[i], nq)
                            if vn < 0:
                                v[i] = v[i] - 2 * vn * nq; walls.append(f)
                            p[i] = q + nq * (PR + POST_R)
                    rel = p[i] - C; dist = np.linalg.norm(rel)
                    if goal is None and dist > RR + PR * 0.15:
                        goal, scorer = f, i; continue
                elif dist > RR - PR:
                    n = rel / dist
                    vn = np.dot(v[i], n)
                    if vn > 0:
                        v[i] = rd.rotate(v[i] - 2 * vn * n, rng.uniform(-.22, .22)); walls.append(f)
                    p[i] = C + n * (RR - PR)
            if scorer is None:
                dv = p[1] - p[0]; dist = np.linalg.norm(dv)
                if dist < 2 * PR:
                    n = dv / dist; ov = 2 * PR - dist
                    p[0] -= n * ov / 2; p[1] += n * ov / 2
                    u = np.dot(v[1] - v[0], n)
                    if u < 0:
                        v[0] += u * n; v[1] -= u * n; hits.append(f)
                    v = [vv / np.linalg.norm(vv) * SP for vv in v]
            fr.append((p[0].copy(), p[1].copy(), scorer))
            if goal is not None and f >= goal + CEL - 1:
                break
        return fr, goal, scorer, walls, hits

    # build the timeline
    T = []      # per frame dict
    sounds = []
    score = [0, 0]
    g = 0
    for per, goals in enumerate(seq):
        n = len(goals)
        for k in range(INTRO):
            T.append(dict(kind="intro", per=per, pf=0, score=list(score), pos=(C + [-120, 0], C + [120, 0]), sc=None)); g += 1
        pf = 0
        targets = [int(PF * (k + .75) / (n + .45)) for k in range(n)]
        for k, who in enumerate(goals):
            L = targets[k] - pf
            best = None
            for s in range(rng0.randint(0, 10 ** 6), 10 ** 7):
                fr, gl, sc_, wl, ht = seg(s, g, L + 60 + CEL)
                if gl is not None and sc_ == who and abs(gl - L) <= 48 and gl >= 75 and len(wl) >= 3:
                    best = (fr, gl, wl, ht); break
            fr, gl, wl, ht = best
            for f_, (a_, b_, scf) in enumerate(fr):
                if f_ <= gl:
                    T.append(dict(kind="play", per=per, pf=pf + f_, score=list(score), pos=(a_, b_), sc=None))
                else:
                    T.append(dict(kind="cel", per=per, pf=pf + gl, score=list(score), pos=(a_, b_), sc=who, cf=f_ - gl))
            sounds += [(g + w, WS, .3) for w in wl if w < gl] + [(g + h, HS, .35) for h in ht if h < gl]
            hs = f"file:{cfg['horn_file']}@{cfg.get('horn_sec', 4.2)}" if cfg.get("horn_file") else "horn"
            sounds += ([(g + gl, "boom", .8), (g + gl, "cheer", .6)] if FB else [(g + gl, hs, 1.0), (g + gl + 3, "siren", .22), (g + gl, "cheer", .4)])
            score[who] += 1
            for f_ in range(gl + 1, len(fr)):
                T[g + f_]["score"] = list(score)
            g += len(fr); pf += gl + 1
        rem = PF - pf
        if rem > 0:
            for s in range(rng0.randint(0, 10 ** 6), 10 ** 7):
                fr, gl, sc_, wl, ht = seg(s, g, rem)
                if gl is None:
                    break
            for f_, (a_, b_, _) in enumerate(fr):
                T.append(dict(kind="play", per=per, pf=pf + f_, score=list(score), pos=(a_, b_), sc=None))
            sounds += [(g + w, WS, .3) for w in wl] + [(g + h, HS, .35) for h in ht]
            g += len(fr)
        last = T[-1]["pos"]
        sounds.append((g, "boom" if FB else "horn", .55))
        for k in range(ENDC if per < len(seq) - 1 else OUTRO):
            T.append(dict(kind="end" if per < len(seq) - 1 else "final", per=per, pf=PF, score=list(score), pos=last, sc=None, ef=k)); g += 1
    sounds.append((g - OUTRO + 6, "jingle", .8))
    TOT = len(T)
    win = 0 if score[0] > score[1] else 1
    pucks = [make_puck(t["img"], PR, FB) for t in teams]
    minis = [make_puck(t["img"], 46, FB) for t in teams]
    FB = cfg.get("theme") == "football"
    if FB:
        bg, d = field_bg(620)
        d.ellipse((C[0] - RR, C[1] - RR, C[0] + RR, C[1] + RR), fill=(40, 118, 44, 255))
        for k in range(-3, 4):
            x_ = C[0] + k * 96; hw = math.sqrt(max(0, RR ** 2 - (k * 96) ** 2))
            d.line((x_, C[1] - hw, x_, C[1] + hw), fill=(255, 255, 255, 150), width=4)
        d.ellipse((C[0] - 70, C[1] - 70, C[0] + 70, C[1] + 70), outline=(255, 255, 255, 200), width=5)
    else:
        bg, d = ice_bg()
        d.ellipse((C[0] - RR, C[1] - RR, C[0] + RR, C[1] + RR), fill=(238, 245, 250, 255))
        d.ellipse((C[0] - 140, C[1] - 140, C[0] + 140, C[1] + 140), outline=(200, 30, 40, 255), width=6)
        d.ellipse((C[0] - 12, C[1] - 12, C[0] + 12, C[1] + 12), fill=(200, 30, 40, 255))
        d.line((C[0] - RR, C[1], C[0] + RR, C[1]), fill=(200, 30, 40, 120), width=4)
    PTS = cfg.get("points", 7 if FB else 1)
    ACC = (255, 196, 30, 255) if FB else (200, 24, 36, 255)
    tc = [lighten(hexc(t["color"]), .15) for t in teams]
    rd.versus_line(d, 200, teams[0]["name"], teams[1]["name"], tc[0], tc[1], maxw=860)
    text(d, (W // 2, 272), cfg["info"], fit_text(cfg["info"], 860, 32), (200, 205, 215, 255), stroke=4, sfill=(0, 0, 0, 255))
    wr = Writer(out, sounds, dur=TOT / FPS)
    rng = random.Random(5); parts = []
    pname = ["1ST QUARTER", "2ND QUARTER", "3RD QUARTER", "4TH QUARTER"] if FB else ["1ST PERIOD", "2ND PERIOD", "3RD PERIOD"]
    for gi, st in enumerate(T):
        frame = bg.copy(); dd = ImageDraw.Draw(frame)
        ga = (OM * gi) % (2 * math.pi); a0, a1 = math.degrees(ga + GH), math.degrees(ga - GH) + 360
        # net behind the opening
        p1 = C + np.array([math.cos(ga - GH), math.sin(ga - GH)]) * RR
        p2 = C + np.array([math.cos(ga + GH), math.sin(ga + GH)]) * RR
        o = np.array([math.cos(ga), math.sin(ga)]) * 55
        net = [tuple(p1), tuple(p1 + o), tuple(p2 + o), tuple(p2)]
        goal_lit = st["kind"] == "cel" and (st["cf"] // 4) % 2 == 0
        if st["kind"] == "cel":
            gl_ = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(gl_)
            q = C + np.array([math.cos(ga), math.sin(ga)]) * (RR + 40)
            for rr_, al_ in ((260, 40), (180, 60), (110, 90)):
                gd.ellipse((q[0] - rr_, q[1] - rr_, q[0] + rr_, q[1] + rr_), fill=((255, 200, 40) if FB else (255, 30, 30)) + (al_ if goal_lit else al_ // 3,))
            sa = st["cf"] * .35
            for k_ in range(2):
                a_ = sa + k_ * math.pi
                gd.polygon([tuple(q), tuple(q + 420 * np.array([math.cos(a_ - .18), math.sin(a_ - .18)])), tuple(q + 420 * np.array([math.cos(a_ + .18), math.sin(a_ + .18)]))], fill=((255, 210, 60) if FB else (255, 40, 40)) + (70,))
            frame.alpha_composite(gl_)
        if FB:
            for q_ in (p1, p2):
                dd.line((tuple(q_), tuple(q_ + o * 1.6)), fill=(255, 205, 40, 255), width=12)
            dd.line((tuple(p1 + o * .5), tuple(p2 + o * .5)), fill=(255, 205, 40, 255), width=12)
        else:
          dd.polygon(net, fill=(255, 120, 110, 255) if goal_lit else (226, 232, 240, 255), outline=ACC, width=7)
        for k in (range(1, 6) if not FB else []):
            q1 = p1 + (p2 - p1) * k / 6; dd.line((tuple(q1), tuple(q1 + o)), fill=(150, 160, 175, 255), width=2)
        for k in (range(1, 3) if not FB else []):
            q = p1 + o * k / 3; dd.line((tuple(q), tuple(p2 + o * k / 3)), fill=(150, 160, 175, 255), width=2)
        # boards
        dd.arc((C[0] - RR - 26, C[1] - RR - 26, C[0] + RR + 26, C[1] + RR + 26), a0, a1, fill=(12, 12, 16, 255), width=30)
        dd.arc((C[0] - RR - 22, C[1] - RR - 22, C[0] + RR + 22, C[1] + RR + 22), a0, a1, fill=(250, 250, 252, 255), width=20)
        dd.arc((C[0] - RR - 8, C[1] - RR - 8, C[0] + RR + 8, C[1] + RR + 8), a0, a1, fill=ACC, width=6)
        for q in (p1, p2):
            dd.ellipse((q[0] - 13, q[1] - 13, q[0] + 13, q[1] + 13), fill=ACC, outline=(10, 10, 12, 255), width=3)
        # pucks
        for i in range(2):
            x, y = st["pos"][i]
            im = pucks[i]
            if st["kind"] == "cel" and st["sc"] == i and st["cf"] > 26:
                im = im.copy(); k = (st["cf"] - 26) / 16
                im.putalpha(Image.eval(im.split()[3], lambda a_, k=k: int(a_ * max(0, 1 - k))))
            frame.alpha_composite(im, (int(x - PR), int(y - PR)))
        # scoreboard
        bx0, bx1, by0, by1 = 100, 980, 318, 486
        dd.rounded_rectangle((bx0, by0, bx1, by1), 22, fill=(16, 16, 20, 255), outline=ACC, width=5)
        for i, (lx, sx) in enumerate(((180, 330), (900, 750))):
            frame.alpha_composite(minis[i], (lx - 46, (by0 + by1) // 2 - 46))
            pop = st["kind"] == "cel" and st["sc"] == i and st["cf"] < 10
            text(dd, (sx, (by0 + by1) // 2), str(st["score"][i] * PTS), 112 if pop else 96, tc[i] if not pop else GOLD, stroke=7, sfill=(0, 0, 0, 255))
        if st["kind"] == "final":
            text(dd, (W // 2, 372), "FINAL", 46, (220, 220, 228, 255), stroke=4, sfill=(0, 0, 0, 255))
            text(dd, (W // 2, 436), f"{st['score'][0] * PTS} - {st['score'][1] * PTS}", 50, GOLD, stroke=5, sfill=(0, 0, 0, 255))
        else:
            secs = int(round((900 if FB else 1200) * (1 - st["pf"] / PF)))
            text(dd, (W // 2, 372), pname[st["per"]], 40, (220, 220, 228, 255), stroke=4, sfill=(0, 0, 0, 255))
            text(dd, (W // 2, 436), f"{secs // 60}:{secs % 60:02d}", 62, GOLD, stroke=6, sfill=(0, 0, 0, 255))
        # callout line
        if st["kind"] == "cel":
            t1 = f"{teams[st['sc']]['name']} {'TOUCHDOWN' if FB else 'GOAL'}!"
            text(dd, (W // 2, 555), t1, int(fit_text(t1, 860, 74) * (1 + max(0, 6 - st["cf"]) * .04)), tc[st["sc"]], stroke=8, sfill=(0, 0, 0, 255))
        elif st["kind"] == "intro":
            text(dd, (W // 2, 555), (pname[st["per"]] + ": KICKOFF") if FB else pname[st["per"]].replace("PERIOD", "PERIOD: DROP THE PUCK"), 46, WHITE, stroke=6, sfill=(0, 0, 0, 255))
        elif st["kind"] == "end":
            text(dd, (W // 2, 555), f"END OF THE {pname[st['per']].split()[0]}", 52, WHITE, stroke=6, sfill=(0, 0, 0, 255))
        elif st["kind"] == "final":
            win_banner(dd, st["ef"], 0, teams[win], cfg["end_line"], y=560)
        else:
            text(dd, (W // 2, 555), cfg.get("rule_line", "PUCK IN THE NET = GOAL"), 40, (200, 205, 215, 255), stroke=5, sfill=(0, 0, 0, 255))
        if st["kind"] == "cel" and st["cf"] == 1:
            q = C + np.array([math.cos(ga), math.sin(ga)]) * (RR + 30)
            parts += confetti(rng, q[0], q[1], [hexc(teams[st["sc"]]["color"]), WHITE, (255, 60, 60, 255)], 50)
        if st["kind"] == "final" and st["ef"] == 0:
            parts += confetti(rng, C[0], C[1], [hexc(teams[win]["color"]), WHITE, GOLD], 160)
        parts = step_particles(dd, parts)
        wr.put(frame)
    wr.close()
    return dict(total_sec=round(TOT / FPS, 1), final=score)


FORMATS_EXTRA["puck_goal"] = puck_goal


# ---------------- DROP RACE (tall obstacle course, laps; full-screen layout) ----------------
def drop_race(cfg, out):
    X0, X1, TOP, BOT = 50, 1030, 470, 1730
    R = cfg.get("ball_r", 46); G = .42; REST = .62
    players = cfg["players"]; N = len(players)
    win = [i for i, p_ in enumerate(players) if p_.get("winner")][0]
    rngc = random.Random(4)
    pegs = []
    for r in range(4):
        y = TOP + 170 + r * 290
        off = 0 if r % 2 == 0 else 98
        x = X0 + 80 + off
        while x < X1 - 60:
            pegs.append((x, y)); x += 196
    pegs = np.array(pegs, float); PR = 16
    bars = [dict(c=(X0 + 245, TOP + 315), L=150, w=.03), dict(c=(X1 - 245, TOP + 315), L=150, w=-.03),
            dict(c=((X0 + X1) / 2, TOP + 605), L=190, w=.024), dict(c=(X0 + 245, TOP + 895), L=150, w=-.035),
            dict(c=(X1 - 245, TOP + 895), L=150, w=.035)]

    def bar_ends(b, f):
        a = b["w"] * f
        d = np.array([math.cos(a), math.sin(a)]) * b["L"]
        c = np.array(b["c"])
        return c - d, c + d

    def sim(seed, laps_goal=999, nmax=None):
        rng = random.Random(seed)
        p = [np.array([X0 + 120 + i * (X1 - X0 - 240) / max(1, N - 1), TOP + 60.]) for i in range(N)]
        v = [np.array([rng.uniform(-3, 3), 0.]) for _ in range(N)]
        laps = [0] * N; frames = []; hits = []; lapf = []
        for f in range(nmax or NF):
            for _ in range(3):
                for i in range(N):
                    v[i][1] += G / 3; p[i] = p[i] + v[i] / 3
                    if p[i][0] < X0 + R: p[i][0] = X0 + R; v[i][0] = abs(v[i][0]) * REST
                    if p[i][0] > X1 - R: p[i][0] = X1 - R; v[i][0] = -abs(v[i][0]) * REST
                    dv = p[i] - pegs; dist = np.hypot(dv[:, 0], dv[:, 1]); k = np.argmin(dist)
                    if dist[k] < R + PR:
                        n = dv[k] / dist[k]; vn = np.dot(v[i], n)
                        if vn < 0:
                            v[i] = v[i] - (1 + REST) * vn * n; v[i][0] += rng.uniform(-.8, .8)
                            if -vn > 2: hits.append(f)
                        p[i] = pegs[k] + n * (R + PR)
                    for b in bars:
                        a_, b_ = bar_ends(b, f)
                        ab = b_ - a_; t = np.clip(np.dot(p[i] - a_, ab) / np.dot(ab, ab), 0, 1)
                        q = a_ + ab * t; dq = p[i] - q; dd_ = np.linalg.norm(dq)
                        if dd_ < R + 8:
                            n = dq / (dd_ + 1e-6)
                            r_ = q - np.array(b["c"]); vs = b["w"] * np.array([-r_[1], r_[0]])
                            rel = v[i] - vs; vn = np.dot(rel, n)
                            if vn < 0:
                                v[i] = vs + rel - (1 + REST) * vn * n
                                if -vn > 2: hits.append(f)
                            p[i] = q + n * (R + 8)
                    sp = np.linalg.norm(v[i])
                    if sp > 22: v[i] *= 22 / sp
                    if p[i][1] > BOT + R:
                        laps[i] += 1; lapf.append((f, i))
                        p[i] = np.array([rng.uniform(X0 + 120, X1 - 120), TOP - R]); v[i] = np.array([rng.uniform(-3, 3), 2.])
                for i in range(N):
                    for j in range(i + 1, N):
                        dv = p[j] - p[i]; dist = np.linalg.norm(dv)
                        if dist < 2 * R:
                            n = dv / (dist + 1e-6); ov = 2 * R - dist
                            p[i] -= n * ov / 2; p[j] += n * ov / 2
                            u = np.dot(v[j] - v[i], n)
                            if u < 0: v[i] += u * n * .9; v[j] -= u * n * .9
            frames.append(([q.copy() for q in p], list(laps)))
            if max(laps) >= laps_goal:
                return frames, hits, lapf, f
        return frames, hits, lapf, None

    fr0, _, lf0, _ = sim(1, nmax=40 * FPS)
    per_lap = 40 * FPS / max(1, len(lf0) / N)
    LG = cfg.get("laps") or max(4, int(round(cfg.get("finish_sec", 72) * FPS / per_lap)))
    best = None
    for seed in range(cfg.get("seed", 1), cfg.get("seed", 1) + 300):
        frames, hits, lapf, end = sim(seed, LG)
        if cfg.get("debug"): print("drop", seed, LG, None if end is None else round(end / FPS, 1), frames[-1][1], flush=True)
        if end is None:
            continue
        laps = frames[-1][1]
        if laps[win] == LG and sorted(laps)[-2] == LG - 1 and (cfg["finish_sec"] - 8) * FPS <= end <= (cfg["finish_sec"] + 6) * FPS:
            mid = frames[end // 2][1]
            if max(range(N), key=lambda i: mid[i]) != win or mid.count(max(mid)) > 1:
                best = (frames, hits, lapf, end); break
    frames, hits, lapf, end = best
    TOT = end + 5 * FPS
    balls = [make_ball(p_, R) for p_ in players]
    minis = [make_ball(p_, 40) for p_ in players]
    bgk = cfg.get("bg")
    bg, d = (court_bg(header_h=450) if bgk == "court" else steel_bg(header_h=450))
    text(d, (W // 2, 215), cfg["title"], fit_text(cfg["title"], 980, 66), hexc("#FFD43B"), stroke=8, sfill=(0, 0, 0, 255))
    text(d, (W // 2, 282), cfg["rules"].replace("{L}", str(LG)), fit_text(cfg["rules"], 980, 32), WHITE, stroke=5, sfill=(0, 0, 0, 255))
    if N == 2:
        d.rectangle((0, 300, W, 449), fill=(10, 10, 12, 230))
        rd.versus_line(d, 375, players[0]["name"], players[1]["name"], lighten(hexc(players[0]["color"]), .2), lighten(hexc(players[1]["color"]), .2),
                       maxw=980, faces=[make_ball(p_, 60) for p_ in players], canvas=bg)
    d.rectangle((X0 - 8, TOP - 8, X1 + 8, BOT + 8), outline=(200, 24, 36, 255), width=6)
    d.rectangle((X0, TOP, X1, BOT), fill=(34, 36, 44, 255))
    for x, y in pegs:
        d.ellipse((x - PR, y - PR, x + PR, y + PR), fill=(225, 228, 235, 255), outline=(0, 0, 0, 255), width=3)
    d.rectangle((X0, BOT - 10, X1, BOT), fill=(255, 212, 59, 255))
    sounds = [(h, "tick", .12) for h in sorted(set(hits)) if h < end] + [(f_, "coin", .7) for f_, _ in lapf if f_ <= end]
    sounds += [(end, "boom", .6), (end + 4, "jingle", .9)]
    wr = Writer(out, sounds, dur=TOT / FPS)
    rng = random.Random(2); parts = []; pops = []
    for f in range(TOT):
        ff = min(f, end)
        ps, laps = frames[ff]
        frame = bg.copy(); dd = ImageDraw.Draw(frame)
        for b in bars:
            a_, b_ = bar_ends(b, ff)
            dd.line((tuple(a_), tuple(b_)), fill=(200, 24, 36, 255), width=16)
            dd.ellipse((b["c"][0] - 12, b["c"][1] - 12, b["c"][0] + 12, b["c"][1] + 12), fill=(235, 235, 240, 255))
        for f_, i in lapf:
            if f_ == f and f <= end:
                pops.append(dict(f0=f, x=ps[i][0], t=f"LAP {laps[i]}", c=lighten(hexc(players[i]["color"]), .3)))
                parts += confetti(rng, ps[i][0], BOT - 20, [hexc(players[i]["color"]), WHITE], 20)
        for i in range(N):
            x, y = ps[i]
            if TOP - R < y < BOT + R:
                frame.alpha_composite(balls[i], (int(x - R), int(y - R)))
        for pp in pops:
            age = f - pp["f0"]
            if age < 24:
                text(dd, (pp["x"], BOT - 50 - age * 3), pp["t"], 46, pp["c"], stroke=6, sfill=(0, 0, 0, 255))
        pops = [pp for pp in pops if f - pp["f0"] < 24]
        # lap board: centered row
        cw = 980 / N
        lead = max(laps)
        for k in (range(N) if N > 2 else []):
            cx = X0 + cw * k + cw / 2
            frame.alpha_composite(minis[k], (int(cx - 40), 318))
            colr = GOLD if laps[k] == lead and lead > 0 else WHITE
            text(dd, (cx, 420), f"{laps[k]}/{LG}", 34, colr, stroke=5, sfill=(0, 0, 0, 255))
        if N == 2:
            for k, x_ in ((0, 150), (1, 930)):
                text(dd, (x_, 520), f"{laps[k]}/{LG}", 52, GOLD if laps[k] == lead and lead > 0 else WHITE, stroke=6, sfill=(0, 0, 0, 255))
        if f >= end:
            win_banner(dd, f, end, players[win], cfg["end_line"], y=900)
            if f == end:
                parts += confetti(rng, W // 2, 900, [GOLD, WHITE, hexc(players[win]["color"])], 160)
        parts = step_particles(dd, parts)
        wr.put(frame)
    wr.close()
    return dict(laps=LG, end_sec=round(end / FPS, 1), final=frames[end][1])


FORMATS_EXTRA["drop_race"] = drop_race


# ---------------- BRICK RACE (split screen breakout, first to N bricks) ----------------
def brick_race(cfg, out):
    HALF = [(50, 530), (550, 1030)]; TOP, BOT = 470, 1730
    R = cfg.get("ball_r", 40); COLS, ROWS = 7, cfg.get("rows", 32); BW = (480 - 8) / COLS; BH = 26
    BY0 = TOP + 10
    players = [cfg["left"], cfg["right"]]
    win = 0 if cfg["winner"] == "left" else 1
    TARGET = cfg.get("target", 120)

    def sim(seed, speed, nmax):
        rng = random.Random(seed)
        x0, x1 = 0, 480
        p = np.array([240., BOT - TOP - 120]); a = rng.uniform(-2.4, -.7)
        v = np.array([math.cos(a), math.sin(a)]) * speed
        alive = np.ones((ROWS, COLS), bool); cnt = 0; ev = []; path = []
        for f in range(nmax):
            for _ in range(4):
                p = p + v / 4
                if p[0] < R: p[0] = R; v[0] = abs(v[0])
                if p[0] > 480 - R: p[0] = 480 - R; v[0] = -abs(v[0])
                if p[1] < R: p[1] = R; v[1] = abs(v[1])
                if p[1] > BOT - TOP - R: p[1] = BOT - TOP - R; v[1] = -abs(v[1]); v = rd.rotate(v, rng.uniform(-.12, .12))
                r0 = int((p[1] - R - 10) // BH); r1 = int((p[1] + R - 10) // BH)
                c0 = int((p[0] - R - 4) // BW); c1 = int((p[0] + R - 4) // BW)
                hit = None
                for r in range(max(0, r0), min(ROWS, r1 + 1)):
                    for c in range(max(0, c0), min(COLS, c1 + 1)):
                        if alive[r, c]:
                            bx0 = 4 + c * BW; by0 = 10 + r * BH
                            qx = min(max(p[0], bx0), bx0 + BW); qy = min(max(p[1], by0), by0 + BH)
                            if (p[0] - qx) ** 2 + (p[1] - qy) ** 2 < R * R:
                                alive[r, c] = False; cnt += 1; ev.append((f, r, c))
                                hit = (qx, qy)
                if hit:
                    n = p - np.array(hit); nn = np.linalg.norm(n)
                    if nn > 1e-6:
                        n /= nn; vn = np.dot(v, n)
                        if vn < 0: v = v - 2 * vn * n
                    v = rd.rotate(v, rng.uniform(-.05, .05))
                if abs(v[1]) < .25 * speed:
                    v[1] = math.copysign(.25 * speed, v[1] if v[1] else 1); v = v / np.linalg.norm(v) * speed
            path.append((p.copy(), cnt))
            if not alive.any():
                alive[:] = True
        return path, ev

    FIN = int(cfg.get("finish_sec", 72) * FPS)
    found = None
    for speed in cfg.get("speeds", (24, 21, 27, 18, 30, 33)):
        runs = [sim(s, speed, FIN + 10 * FPS) for s in range(cfg.get("seed", 1), cfg.get("seed", 1) + 40)]
        reach = []
        for path, ev in runs:
            hitf = next((k for k, (_, c) in enumerate(path) if c >= TARGET), None)
            reach.append(hitf)
        if cfg.get("debug"): print("brick", speed, [None if r is None else round(r / FPS) for r in reach][:12], max(pa[-1][1] for pa, _ in runs), flush=True)
        ok = [(i, r) for i, r in enumerate(reach) if r is not None and FIN - 8 * FPS <= r <= FIN + 5 * FPS]
        if len(ok) >= 2:
            ok.sort(key=lambda t: t[1])
            wi, wr_ = ok[0]
            li = next((i for i, r in ok[1:] if r - wr_ >= 25 and r - wr_ <= 4 * FPS), None)
            if li is None:
                li = next((i for i, r in enumerate(reach) if r is None or r > wr_ + 25), None)
            if li is not None and runs[li][0][wr_][1] >= TARGET * .85:
                found = (runs[wi], runs[li], wr_); break
    rw, rl, end = found
    R2 = [None, None]; R2[win] = rw; R2[1 - win] = rl
    TOT = end + 5 * FPS
    balls = [make_ball(p_, R) for p_ in players]
    tc = [lighten(hexc(p_["color"]), .2) for p_ in players]
    bg, d = (court_bg(header_h=450) if cfg.get("bg") == "court" else steel_bg(header_h=450))
    text(d, (W // 2, 210), cfg["title"], fit_text(cfg["title"], 980, 64), hexc("#FFD43B"), stroke=8, sfill=(0, 0, 0, 255))
    rd.versus_line(d, 292, players[0]["name"], players[1]["name"], tc[0], tc[1], maxw=980,
                   faces=[make_ball(p_, 60) for p_ in players], canvas=bg)
    for s, (x0, x1) in enumerate(HALF):
        d.rectangle((x0 - 6, TOP - 6, x1 + 6, BOT + 6), outline=hexc(players[s]["color"]), width=6)
        d.rectangle((x0, TOP, x1, BOT), fill=(34, 36, 44, 255))
    sounds = []
    for s in range(2):
        last = -9
        for (fe, r, c) in R2[s][1]:
            if fe <= end and fe - last >= 2:
                sounds.append((fe, f"note:{PENTA[(ROWS - 1 - r) * 12 // ROWS] * (1 if s == 0 else 1.5):.2f}", .2)); last = fe
    sounds += [(end, "boom", .6), (end + 4, "jingle", .9)]
    wr = Writer(out, sounds, dur=TOT / FPS)
    base = [np.array(hexc(p_["color"])[:3], float) for p_ in players]
    rng = random.Random(3); parts = []; ptr = [0, 0]; flashes = []
    alive = [np.ones((ROWS, COLS), bool), np.ones((ROWS, COLS), bool)]
    for f in range(TOT):
        ff = min(f, end)
        frame = bg.copy(); dd = ImageDraw.Draw(frame)
        for s in range(2):
            x0 = HALF[s][0]; path, ev = R2[s]
            while ptr[s] < len(ev) and ev[ptr[s]][0] <= ff:
                fe, r, c = ev[ptr[s]]; ptr[s] += 1
                alive[s][r, c] = False
                if not alive[s].any(): alive[s][:] = True
                if fe == f:
                    flashes.append((f, s, r, c))
                    bx = x0 + 4 + c * BW + BW / 2; by = TOP + 10 + r * BH + BH / 2
                    parts += [[bx, by, rng.uniform(-5, 5), rng.uniform(-6, 2), rng.randint(10, 18), tuple(base[s].astype(int)) + (255,)] for _ in range(5)]
            for r in range(ROWS):
                shade = .55 + .45 * (1 - r / ROWS)
                col = tuple(np.clip(base[s] * shade + 40, 0, 255).astype(int)) + (255,)
                for c in range(COLS):
                    if alive[s][r, c]:
                        bx0 = x0 + 4 + c * BW; by0 = TOP + 10 + r * BH
                        dd.rectangle((bx0 + 1, by0 + 1, bx0 + BW - 2, by0 + BH - 2), fill=col, outline=(0, 0, 0, 255))
            for (fl, s2, r, c) in flashes:
                if s2 == s and f - fl < 10:
                    a = 1 - (f - fl) / 10; bx0 = x0 + 4 + c * BW; by0 = TOP + 10 + r * BH
                    dd.rectangle((bx0 - 4 * a, by0 - 4 * a, bx0 + BW + 4 * a, by0 + BH + 4 * a), fill=(255, 255, 255, int(200 * a)))
            p_, cnt = path[ff]
            for q in range(1, 10):
                if ff - q >= 0:
                    tp = path[ff - q][0]; rr_ = R * (1 - q / 12)
                    dd.ellipse((x0 + tp[0] - rr_, TOP + tp[1] - rr_, x0 + tp[0] + rr_, TOP + tp[1] + rr_), fill=hexc(players[s]["color"])[:3] + (int(110 * (1 - q / 10)),))
            frame.alpha_composite(balls[s], (int(x0 + p_[0] - R), int(TOP + p_[1] - R)))
            cx = (HALF[s][0] + HALF[s][1]) / 2
            text(dd, (cx, 372), f"{min(cnt, TARGET)}", 64, GOLD if cnt >= TARGET else WHITE, stroke=7, sfill=(0, 0, 0, 255))
            bw_ = 420; frac = min(1, cnt / TARGET)
            dd.rounded_rectangle((cx - bw_ / 2, 418, cx + bw_ / 2, 444), 10, fill=(8, 8, 10, 255), outline=WHITE, width=2)
            if frac > 0:
                dd.rounded_rectangle((cx - bw_ / 2 + 3, 421, cx - bw_ / 2 + 3 + (bw_ - 6) * frac, 441), 8, fill=hexc(players[s]["color"]))
        text(dd, (W // 2, 372), f"FIRST TO {TARGET}", 30, (200, 205, 215, 255), stroke=4, sfill=(0, 0, 0, 255))
        parts = step_particles(dd, parts)
        if f >= end:
            win_banner(dd, f, end, players[win], cfg["end_line"], y=1000)
            if f == end:
                parts += confetti(rng, W // 2, 1000, [GOLD, WHITE, hexc(players[win]["color"])], 160)
        wr.put(frame)
    wr.close()
    return dict(end_sec=round(end / FPS, 1), final=[R2[0][0][end][1], R2[1][0][end][1]])


FORMATS_EXTRA["brick_race"] = brick_race


PENTA = [261.63, 293.66, 329.63, 392.0, 440.0, 523.25, 587.33, 659.25, 783.99, 880.0, 1046.5, 1174.66, 1318.5]

# ---------------- PLINKO ELIMINATION (many teams, OUT/SAFE slots, last one standing) ----------------
def plinko_elim(cfg, out):
    X0, X1 = 50, 1030; TOP = 560; R = cfg.get("ball_r", 46); PR = 9; G = cfg.get("gravity", .85)
    ROWS, HSP, VSP = 7, 140, 104
    pegs = []
    for r in range(ROWS):
        y = TOP + 70 + r * VSP; off = 0 if r % 2 == 0 else HSP / 2
        x = X0 + 70 + off
        while x < X1 - 40:
            pegs.append((x, y)); x += HSP
    pegs = np.array(pegs, float)
    SLOT_Y = TOP + 70 + ROWS * VSP + 10; NS = 7; sw = (X1 - X0) / NS
    PATTERN = cfg.get("pattern", "XSXSXSX")
    teams = cfg["teams"]; N = len(teams)
    elim_rounds = cfg["elim"]              # list of lists of team indexes eliminated each round
    rng = random.Random(cfg.get("seed", 1))

    def drop(xs, seed):
        rr = random.Random(seed)
        p = np.array([xs, TOP - 10.]); v = np.array([rr.uniform(-1.5, 1.5), 0.]); path = []; hits = []; phit = []
        for f in range(400):
            for _ in range(3):
                v[1] += G / 3; p = p + v / 3
                dv = p - pegs; dist = np.hypot(dv[:, 0], dv[:, 1]); k = np.argmin(dist)
                if dist[k] < R + PR:
                    n = dv[k] / dist[k]; vn = np.dot(v, n)
                    if vn < 0:
                        v = v - 1.5 * vn * n; v[0] += rr.uniform(-1.3, 1.3); hits.append(f)
                        if not phit or phit[-1][1] != k: phit.append((f, int(k)))
                    p = pegs[k] + n * (R + PR)
                if p[0] < X0 + R: p[0] = X0 + R; v[0] = abs(v[0]) * .6
                if p[0] > X1 - R: p[0] = X1 - R; v[0] = -abs(v[0]) * .6
                sp = np.linalg.norm(v)
                if sp > 24: v *= 24 / sp
            if p[1] > SLOT_Y + 30:
                # settle into the slot
                s = int(min(NS - 1, max(0, (p[0] - X0) // sw)))
                cx = X0 + s * sw + sw / 2
                for k in range(10):
                    p = np.array([p[0] + (cx - p[0]) * .3, min(p[1] + 6, SLOT_Y + 90)]); path.append(p.copy())
                return path, s, phit
            path.append(p.copy())
        return path, None, []
    lib = {"X": [], "S": []}
    for k in range(900):
        path, s, hits = drop(random.Random(k * 7).uniform(X0 + 90, X1 - 90), k)
        if s is not None:
            lib[PATTERN[s]].append((path, s, hits))
    STAG = cfg.get("stagger", 24); INTRO = 34; HOLD = 36
    alive = list(range(N)); timeline = []; t = 0; sounds = []; events = []
    for rnd, elim in enumerate(elim_rounds):
        order = alive[:]; rng.shuffle(order)
        start = t + INTRO
        used = set()
        for j, i in enumerate(order):
            kind = "X" if i in elim else "S"
            cand = [c for c in range(len(lib[kind])) if c not in used]
            c = rng.choice(cand); used.add(c)
            path, s, hits = lib[kind][c]
            f0 = start + j * STAG
            events.append(dict(team=i, f0=f0, path=path, slot=s, out=kind == "X", rnd=rnd, hits=[(f0 + hf, pk) for hf, pk in hits]))
            for (hf, pk) in hits:
                row = int(round((pegs[pk][1] - TOP - 70) / VSP))
                sounds.append((f0 + hf, f"note:{PENTA[min(12, row + (j % 3) * 2)]:.2f}", .16))
            e_hits = [(f0 + hf, pk) for hf, pk in hits]
            land = f0 + len(path)
            sounds += [(land, "boom", .55), (land + 1, "whoosh", .35)] if kind == "X" else [(land, "coin", .55)]
        end_r = max(e["f0"] + len(e["path"]) for e in events if e["rnd"] == rnd) + HOLD
        timeline.append(dict(rnd=rnd, start=t, drop=start, end=end_r, alive=alive[:], elim=elim))
        alive = [i for i in alive if i not in elim]; t = end_r
    win = alive[0]; END = t; TOT = END + 5 * FPS
    sounds += [(END, "boom", .4), (END + 4, "jingle", .9)]
    balls = [make_ball(tm, R) for tm in teams]
    minis = [make_ball(tm, 46) for tm in teams]
    bg, d = (steel_bg(header_h=540) if cfg.get("bg") != "court" else court_bg(header_h=540))
    text(d, (W // 2, 205), cfg["title"], fit_text(cfg["title"], 980, 66), hexc("#FFD43B"), stroke=8, sfill=(0, 0, 0, 255))
    d.rectangle((X0 - 8, TOP - 8, X1 + 8, SLOT_Y + 150), outline=(200, 24, 36, 255), width=6)
    d.rectangle((X0, TOP, X1, SLOT_Y + 142), fill=(34, 36, 44, 255))
    peg_lit = {}
    for s in range(NS):
        x0 = X0 + s * sw; ox = PATTERN[s] == "X"
        d.rectangle((x0 + 4, SLOT_Y + 40, x0 + sw - 4, SLOT_Y + 140), fill=(190, 20, 30, 255) if ox else (30, 150, 60, 255))
        text(d, (x0 + sw / 2, SLOT_Y + 118), "OUT" if ox else "SAFE", 30, WHITE, stroke=4, sfill=(0, 0, 0, 255))
        if s:
            d.rectangle((x0 - 3, SLOT_Y - 20, x0 + 3, SLOT_Y + 140), fill=(230, 232, 238, 255))
    wr = Writer(out, sounds, dur=TOT / FPS)
    out_f = {}
    for e in events:
        if e["out"]: out_f[e["team"]] = e["f0"] + len(e["path"])
    parts = []; banners = []
    for f in range(TOT):
        frame = bg.copy(); dd = ImageDraw.Draw(frame)
        for e in events:
            for hf, pk in e["hits"]:
                if hf == f: peg_lit[pk] = (f, hexc(teams[e["team"]]["color"]))
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
        for k_, (x, y) in enumerate(pegs):
            lit = peg_lit.get(k_)
            a = max(0, 1 - (f - lit[0]) / 18) if lit else 0
            if a > 0:
                c_ = lit[1]
                for rr_, al in ((PR * 4, .25), (PR * 2.5, .5)):
                    gd.ellipse((x - rr_, y - rr_, x + rr_, y + rr_), fill=c_[:3] + (int(255 * al * a),))
            col = tuple(int(230 + (lit[1][j_] - 230) * a) for j_ in range(3)) + (255,) if lit and a > 0 else (230, 232, 238, 255)
            rp = PR * (1 + .5 * a)
            gd.ellipse((x - rp, y - rp, x + rp, y + rp), fill=col)
        frame.alpha_composite(glow); dd = ImageDraw.Draw(frame)
        tl = next((x for x in timeline if x["start"] <= f < x["end"]), timeline[-1])
        for e in events:
            k = f - e["f0"]
            if 0 <= k < len(e["path"]) + 20 and (e["rnd"] == tl["rnd"] or f >= END) and not (f >= END and e["team"] != win):
                x, y = e["path"][min(k, len(e["path"]) - 1)]
                tc_ = hexc(teams[e["team"]]["color"])
                for q in range(1, 9):
                    kk = k - q * 2
                    if 0 <= kk < len(e["path"]):
                        tx, ty = e["path"][kk]; rr_ = R * (1 - q / 10)
                        dd.ellipse((tx - rr_, ty - rr_, tx + rr_, ty + rr_), fill=tc_[:3] + (int(90 * (1 - q / 9)),))
                b = balls[e["team"]]
                if e["out"] and k >= len(e["path"]):
                    b = b.convert("LA").convert("RGBA")
                frame.alpha_composite(b, (int(x - R), int(y - R)))
            if k == len(e["path"]) and e["out"]:
                parts += confetti(random.Random(f), e["path"][-1][0], e["path"][-1][1], [hexc(teams[e["team"]]["color"]), WHITE], 40)
                banners.append((f, e["team"]))
        if f >= END:
            frame.alpha_composite(balls[win].resize((300, 300), Image.LANCZOS), (W // 2 - 150, (TOP + SLOT_Y) // 2 - 150))
        # roster: 2 rows of 6
        per = (N + 1) // 2
        for k in range(N):
            row, col = divmod(k, per)
            cx = W / 2 - 162 * (per - 1) / 2 + col * 162; cy = 296 + row * 100
            gone = k in out_f and f >= out_f[k]
            im = minis[k].convert("LA").convert("RGBA") if gone else minis[k]
            frame.alpha_composite(im, (int(cx - 46), int(cy - 46)))
            if gone:
                dd.line((cx - 34, cy - 34, cx + 34, cy + 34), fill=(255, 50, 50, 255), width=10)
                dd.line((cx - 34, cy + 34, cx + 34, cy - 34), fill=(255, 50, 50, 255), width=10)
        left = sum(1 for k in range(N) if not (k in out_f and f >= out_f[k]))
        if f < END:
            text(dd, (W // 2, 500), f"ROUND {tl['rnd'] + 1}  |  {left} LEFT  |  {len(tl['elim'])} GOING OUT", 40, WHITE, stroke=5, sfill=(0, 0, 0, 255))
            if f - tl["start"] < INTRO:
                text(dd, (W // 2, (TOP + SLOT_Y) // 2), f"ROUND {tl['rnd'] + 1}", 110, GOLD, stroke=9, sfill=(0, 0, 0, 255))
            for bf, bt in banners:
                if 0 <= f - bf < 45:
                    t1 = f"{teams[bt]['name']} ELIMINATED"
                    text(dd, (W // 2, TOP + 40), t1, fit_text(t1, 900, 56), (255, 80, 80, 255), stroke=7, sfill=(0, 0, 0, 255))
        else:
            win_banner(dd, f, END, teams[win], cfg["end_line"], y=490)
            if f == END:
                parts += confetti(random.Random(1), W // 2, (TOP + SLOT_Y) // 2, [GOLD, WHITE, hexc(teams[win]["color"])], 180)
        parts = step_particles(dd, parts)
        wr.put(frame)
    wr.close()
    return dict(end_sec=round(END / FPS, 1), total=round(TOT / FPS, 1), lib={k: len(v) for k, v in lib.items()})


FORMATS_EXTRA["plinko_elim"] = plinko_elim


# ---------------- GROW RACE (ball grows every bounce, rainbow ghost rings, first to fill the circle) ----------------
def grow_race(cfg, out):
    import colorsys
    CEN = [np.array([540., 805.]), np.array([540., 1415.])]; CR = 290
    players = [cfg["left"], cfg["right"]]
    win = 0 if cfg["winner"] == "left" else 1
    R0 = 26; SPEED = cfg.get("speed", 11.0); FIN = int(cfg.get("finish_sec", 74) * FPS)

    def sim(seed, gr, nmax):
        rng = random.Random(seed)
        p = np.array([rng.uniform(-60, 60), rng.uniform(-60, 60)]); a = rng.uniform(0, 6.28)
        v = np.array([math.cos(a), math.sin(a)]) * SPEED; r = R0
        path = []; bounces = []
        for f in range(nmax):
            p = p + v
            d = np.linalg.norm(p)
            if d > CR - r:
                n = p / d; vn = np.dot(v, n)
                if vn > 0:
                    v = rd.rotate(v - 2 * vn * n, rng.uniform(-.06, .06)); r = min(CR - 2, r + gr); bounces.append((f, r))
                p = n * (CR - r)
            path.append((p.copy(), r))
            if r >= CR - 2:
                return path, bounces, f
        return path, bounces, None

    # growth so a typical run fills near FIN
    lo, hi = .5, 30.
    for _ in range(25):
        gr = (lo + hi) / 2
        _, _, e = sim(1, gr, FIN * 3)
        if e is None or e > FIN: lo = gr
        else: hi = gr
    gr = hi
    runs = []
    for sd in range(1, 80):
        path, bo, e = sim(sd, gr, FIN + 15 * FPS)
        if e is not None: runs.append((e, sd, path, bo))
    runs.sort(key=lambda t: abs(t[0] - FIN))
    wrun = runs[0]
    lrun = min((r for r in runs if 20 <= r[0] - wrun[0] <= 3 * FPS), key=lambda r: r[0] - wrun[0], default=None)
    if lrun is None:
        lrun = max(runs, key=lambda r: r[0])
    END = wrun[0]
    RUNS = [None, None]; RUNS[win] = wrun; RUNS[1 - win] = lrun
    TOT = END + 5 * FPS
    sounds = []
    for s in range(2):
        for k_, (bf, rr) in enumerate(RUNS[s][3]):
            if bf <= END:
                idx = min(12, int((rr - R0) / (CR - R0) * 13))
                sounds.append((bf, f"note:{PENTA[idx] * (1 if s == 0 else 1.5):.2f}", .22))
    sounds += [(END, "boom", .5), (END + 4, "jingle", .9)]
    wr = Writer(out, sounds, dur=TOT / FPS)
    bg, d = (court_bg(header_h=470) if cfg.get("bg") == "court" else steel_bg(header_h=470))
    tc = [lighten(hexc(p_["color"]), .2) for p_ in players]
    text(d, (W // 2, 205), cfg["title"], fit_text(cfg["title"], 980, 64), hexc("#FFD43B"), stroke=8, sfill=(0, 0, 0, 255))
    rd.versus_line(d, 290, players[0]["name"], players[1]["name"], tc[0], tc[1], maxw=980, faces=[make_ball(p_, 60) for p_ in players], canvas=bg)
    text(d, (W // 2, 372), "EVERY BOUNCE = BIGGER  |  FIRST TO FILL THE CIRCLE", 30, WHITE, stroke=4, sfill=(0, 0, 0, 255))
    src = []
    for p_ in players:
        big = make_ball(p_, CR); src.append(big)
    parts = []; rng = random.Random(4)
    for f in range(TOT):
        ff = min(f, END)
        frame = bg.copy()
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        for s in range(2):
            c = CEN[s]; path, bo = RUNS[s][2], RUNS[s][3]
            k = min(ff, len(path) - 1)
            ld.ellipse((c[0] - CR - 10, c[1] - CR - 10, c[0] + CR + 10, c[1] + CR + 10), fill=(8, 8, 10, 235), outline=hexc(players[s]["color"]), width=8)
            for q in range(26, 0, -2):
                kk = k - q * 3
                if kk >= 0:
                    tp, tr = path[kk]
                    hue = ((kk * .004) + s * .5) % 1
                    col = tuple(int(x * 255) for x in colorsys.hsv_to_rgb(hue, .8, 1)) + (int(200 * (1 - q / 27)),)
                    ld.ellipse((c[0] + tp[0] - tr, c[1] + tp[1] - tr, c[0] + tp[0] + tr, c[1] + tp[1] + tr), outline=col, width=4)
            pct = int(min(100, (path[k][1] - R0) / (CR - 2 - R0) * 100))
            tx = 140 if s == 0 else 940
            text(ld, (tx, c[1] - CR + 20), f"{pct}%", 48, GOLD if pct >= 100 else WHITE, stroke=6, sfill=(0, 0, 0, 255))
        frame.alpha_composite(lay); dd = ImageDraw.Draw(frame)
        for s in range(2):
            c = CEN[s]; path, bo = RUNS[s][2], RUNS[s][3]
            k = min(ff, len(path) - 1); tp, tr = path[k]
            hit = any(0 <= ff - bf < 4 for bf, _ in bo[-40:]) if f < END + 1 else False
            rr = int(tr * (1.04 if hit else 1))
            im = src[s].resize((2 * rr, 2 * rr), Image.LANCZOS)
            if s != win and f >= END:
                im = im.convert("LA").convert("RGBA")
            frame.alpha_composite(im, (int(c[0] + tp[0] - rr), int(c[1] + tp[1] - rr)))
        if f >= END:
            win_banner(dd, f, END, players[win], cfg["end_line"], y=CEN[1 - win][1] - CR - 10 if False else 440)
            if f == END:
                parts += confetti(rng, CEN[win][0], CEN[win][1], [GOLD, WHITE, hexc(players[win]["color"])], 180)
        parts = step_particles(dd, parts)
        wr.put(frame)
    wr.close()
    return dict(end_sec=round(END / FPS, 1), growth=round(gr, 2), loser_fill_gap=round((lrun[0] - wrun[0]) / FPS, 2))


FORMATS_EXTRA["grow_race"] = grow_race


# ---------------- STRING CUT (bounce ties a string; touch a string = snap; 0 strings = out) ----------------
def string_cut(cfg, out):
    C = np.array([540., 1100.]); CR = 470; R = cfg.get("ball_r", 42)
    players = cfg["players"]; N = len(players); SP = cfg.get("speed", 8.5); MAXS = cfg.get("max_strings", 45)
    MAXF = 110 * FPS; CUTGAP = cfg.get("cut_gap", 3)

    def seg_dist(P, A, B):
        AB = B - A; t = np.clip(((P - A) * AB).sum(1) / ((AB * AB).sum(1) + 1e-9), 0, 1)
        Q = A + AB * t[:, None]; return np.hypot(*(P - Q).T)

    def sim(seed):
        rng = random.Random(seed)
        p = []; v = []
        for i in range(N):
            a = 2 * math.pi * i / N + rng.uniform(-.3, .3)
            p.append(C + np.array([math.cos(a), math.sin(a)]) * 220)
            b = rng.uniform(0, 6.283); v.append(np.array([math.cos(b), math.sin(b)]) * SP)
        strings = []
        for i in range(N):
            for k in range(cfg.get("start_strings", 6)):
                a = math.atan2(*(p[i] - C)[::-1]) + rng.uniform(-.35, .35)
                strings.append([i, C + np.array([math.cos(a), math.sin(a)]) * CR, 0])
        alive = [True] * N; dead_f = [None] * N; ev = []; frames = []; lastcut = {}
        for f in range(MAXF):
            for i in range(N):
                if not alive[i]: continue
                p[i] = p[i] + v[i]
                rel = p[i] - C; d = np.linalg.norm(rel)
                if d > CR - R:
                    n = rel / d; vn = np.dot(v[i], n)
                    if vn > 0:
                        v[i] = rd.rotate(v[i] - 2 * vn * n, rng.uniform(-.12, .12))
                        anc = C + n * CR
                        own = [s for s in strings if s[0] == i]
                        if len(own) >= MAXS: strings.remove(own[0])
                        strings.append([i, anc, f]); ev.append(("tie", f, i))
                    p[i] = C + n * (CR - R)
            al = [i for i in range(N) if alive[i]]
            for a_ in range(len(al)):
                for b_ in range(a_ + 1, len(al)):
                    i, j = al[a_], al[b_]; dv = p[j] - p[i]; dd = np.linalg.norm(dv)
                    if dd < 2 * R:
                        n = dv / dd; p[i] -= n * (2 * R - dd) / 2; p[j] += n * (2 * R - dd) / 2
                        u = np.dot(v[j] - v[i], n)
                        if u < 0: v[i] += u * n; v[j] -= u * n
                        ev.append(("bump", f, i))
            # cuts: any ball touching another player's string snaps it
            if strings and f > 3 * FPS:
                A = np.array([s[1] for s in strings]); own = np.array([s[0] for s in strings])
                B = np.array([p[o] for o in own])
                cut = np.zeros(len(strings), bool); cutter = {}
                for j in al:
                    dist_ = seg_dist(p[j][None, :].repeat(len(strings), 0), A, B)
                    m = (own != j) & (dist_ < R * .55) & ~cut
                    if m.any() and f - lastcut.get(j, -99) >= CUTGAP:
                        k = int(np.where(m)[0][np.argmin(dist_[m])]); cutter[k] = j; cut[k] = True; lastcut[j] = f
                if cut.any():
                    for k in np.where(cut)[0]:
                        s = strings[k]; ev.append(("cut", f, s[0], cutter[k], tuple(s[1]), tuple(B[k])))
                    strings = [s for k, s in enumerate(strings) if not cut[k]]
                    for i in al:
                        if not any(s[0] == i for s in strings):
                            alive[i] = False; dead_f[i] = f; ev.append(("out", f, i, tuple(p[i])))
            for i in range(N):
                if alive[i]: v[i] = v[i] / np.linalg.norm(v[i]) * SP
            frames.append(([q.copy() for q in p], [(s[0], s[1].copy()) for s in strings], list(alive)))
            if sum(alive) == 1:
                return frames, ev, dead_f, f
        return None

    want = cfg.get("winner_name")
    for seed in range(cfg.get("seed", 1), cfg.get("seed", 1) + 500):
        res = sim(seed)
        if not res: continue
        frames, ev, dead_f, end = res
        if cfg.get("debug"): print(seed, round(end / FPS, 1), [round(x / FPS) for x in sorted(x for x in dead_f if x is not None)], flush=True)
        w_ = [i for i in range(N) if frames[-1][2][i]][0]
        ds = sorted(x for x in dead_f if x is not None)
        if 66 * FPS <= end <= 88 * FPS and ds[0] > 15 * FPS and (not want or players[w_]["name"] == want) and all(b - a > 5 * FPS for a, b in zip(ds, ds[1:])):
            break
    win = w_; TOT = end + 5 * FPS
    balls = [make_ball(p_, R) for p_ in players]; minis = [make_ball(p_, 44) for p_ in players]
    cols = [lighten(hexc(p_["color"]), .15) for p_ in players]
    sounds = []; lastsnap = -9
    for e in ev:
        if e[1] > end: continue
        if e[0] == "tie":
            cnt = sum(1 for x in ev if x[0] == "tie" and x[2] == e[2] and x[1] <= e[1])
            sounds.append((e[1], f"note:{PENTA[(cnt + e[2] * 2) % 13]:.2f}", .22))
        elif e[0] == "cut" and e[1] - lastsnap >= 2:
            sounds.append((e[1], "clack", .3)); lastsnap = e[1]
        elif e[0] == "out":
            sounds += [(e[1], "boom", .6), (e[1] + 1, "zap", .5)]
    sounds += [(end + 4, "jingle", .9)]
    wr = Writer(out, sounds, dur=TOT / FPS)
    bg = Image.new("RGBA", (W, H), (6, 6, 9, 255)); d = ImageDraw.Draw(bg)
    text(d, (W // 2, 200), cfg["title"], fit_text(cfg["title"], 980, 64), hexc("#FFD43B"), stroke=8, sfill=(0, 0, 0, 255))
    rule = "BOUNCE = NEW STRING  |  TOUCH A STRING = SNAP  |  0 STRINGS = OUT"
    text(d, (W // 2, 262), rule, fit_text(rule, 990, 30), WHITE, stroke=4, sfill=(0, 0, 0, 255))
    d.ellipse((C[0] - CR, C[1] - CR, C[0] + CR, C[1] + CR), outline=(235, 235, 240, 255), width=4)
    snaps = []; parts = []; rng = random.Random(5); pops = []; ei = 0
    evs = sorted([e for e in ev if e[1] <= end], key=lambda e: e[1])
    for f in range(TOT):
        ff = min(f, end); ps, strs, alv = frames[ff]
        while ei < len(evs) and evs[ei][1] == f:
            e = evs[ei]; ei += 1
            if e[0] == "cut":
                snaps.append(dict(f0=f, a=np.array(e[4]), b=np.array(e[5]), c=cols[e[2]]))
            elif e[0] == "out":
                parts += confetti(rng, e[3][0], e[3][1], [cols[e[2]], WHITE], 70)
                pops.append((f, f"{players[e[2]]['name']} IS OUT"))
        frame = bg.copy(); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        for (o, a) in strs:
            if alv[o]:
                ld.line((tuple(a), tuple(ps[o])), fill=cols[o][:3] + (90,), width=7)
                ld.line((tuple(a), tuple(ps[o])), fill=lighten(cols[o], .3)[:3] + (235,), width=3)
        keep = []
        for s in snaps:
            age = f - s["f0"]
            if age < 14:
                k = age / 14; mid = s["a"] + (s["b"] - s["a"]) * .5
                ld.line((tuple(s["a"]), tuple(s["a"] + (mid - s["a"]) * (1 - k) + np.array([0, 40 * k * k]))), fill=s["c"][:3] + (int(200 * (1 - k)),), width=2)
                ld.line((tuple(s["b"]), tuple(s["b"] + (mid - s["b"]) * (1 - k) + np.array([0, 40 * k * k]))), fill=s["c"][:3] + (int(200 * (1 - k)),), width=2)
                keep.append(s)
        snaps = keep
        frame.alpha_composite(lay); dd = ImageDraw.Draw(frame)
        for i in range(N):
            if alv[i]:
                frame.alpha_composite(balls[i], (int(ps[i][0] - R), int(ps[i][1] - R)))
        # roster with string counts
        cw = 980 / N
        for i in range(N):
            cx = 50 + cw * i + cw / 2; n_ = sum(1 for (o, _) in strs if o == i)
            im = minis[i] if alv[i] else minis[i].convert("LA").convert("RGBA")
            frame.alpha_composite(im, (int(cx - 44), 300))
            text(dd, (cx, 418), players[i]["name"], fit_text(players[i]["name"], cw - 14, 30), cols[i] if alv[i] else (120, 120, 120, 255), stroke=4, sfill=(0, 0, 0, 255))
            text(dd, (cx, 458), f"{n_} STRINGS" if alv[i] else "OUT", 28, WHITE if alv[i] else (255, 70, 70, 255), stroke=4, sfill=(0, 0, 0, 255))
            if not alv[i]:
                dd.line((cx - 32, 312, cx + 32, 376), fill=(255, 60, 60, 255), width=8); dd.line((cx - 32, 376, cx + 32, 312), fill=(255, 60, 60, 255), width=8)
        for pf, t in pops:
            if 0 <= f - pf < 50 and f < end:
                text(dd, (W // 2, 560), t, fit_text(t, 900, 60), (255, 80, 80, 255), stroke=7, sfill=(0, 0, 0, 255))
        if f >= end:
            win_banner(dd, f, end, players[win], cfg["end_line"], y=560)
            if f == end: parts += confetti(rng, ps[win][0], ps[win][1], [GOLD, WHITE, cols[win]], 160)
        parts = step_particles(dd, parts)
        wr.put(frame)
    wr.close()
    return dict(seed=seed, winner=players[win]["name"], end_sec=round(end / FPS, 1), outs=[round(x / FPS) for x in sorted(x for x in dead_f if x is not None)])


FORMATS_EXTRA["string_cut"] = string_cut



if __name__ == "__main__":
    cfg = __import__('teamcolors').load(sys.argv[1])
    if cfg.get("duration"):
        DUR = int(cfg["duration"]); NF = FPS * DUR; TS = DUR / 60
    fn = {"paint_war": paint_war, "ring_escape": ring_escape, "plinko": plinko, "battle_royale": battle_royale, **FORMATS_EXTRA}[cfg["format"]]
    print(fn(cfg, sys.argv[2]))
