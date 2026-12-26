"""HP ball duel renderer for sportsballbreakout.
Usage: python3 render_duel.py config.json out.mp4
1080x1920, 30fps, exactly 60s. The picked winner always wins.
"""
import json, math, random, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, DUR = 1080, 1920, 30, 60
NF = FPS * DUR
import os
ROOT = os.path.dirname(os.path.abspath(__file__))
FONT = f"{ROOT}/fonts/LilitaOne.ttf"
AR = (140, 660, 940, 1460)         # arena box inside TikTok/Reels safe zone
R = 80                             # ball radius
KO_FRAME_RANGE = (51 * FPS, 55 * FPS)


def font(sz):
    return ImageFont.truetype(FONT, sz)


def hexc(h, a=255):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)


def lighten(c, f):
    try:
        from teamcolors import OFFICIAL
        if tuple(c[:3]) in OFFICIAL: return tuple(c[:3]) + (255,)   # real team colors stay exact (Carter, Dec 23)
    except ImportError: pass
    return tuple(int(v + (255 - v) * f) for v in c[:3]) + (255,)


def text(d, xy, s, sz, fill, anchor="mm", stroke=6, sfill=(10, 20, 10, 255)):
    d.text(xy, s, font=font(sz), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sfill)


def fit_text(s, maxw, start):
    sz = start
    while sz > 20 and font(sz).getlength(s) > maxw:
        sz -= 2
    return sz


def versus_line(d, y, ln, rn, lc, rc, maxw=800, faces=None, canvas=None):
    """Draw 'LEFT vs RIGHT' as one group centered on the screen, optional face balls beside the names."""
    sz = 70  # Dec 9: smaller header text (Carter)
    while True:
        wl, wv, wr = font(sz).getlength(ln), font(int(sz * .62)).getlength("vs"), font(sz).getlength(rn)
        gap = sz * .28
        fd = int(sz * 1.25) if faces else 0
        tot = wl + wv + wr + 2 * gap + (2 * (fd + gap) if faces else 0)
        if tot <= maxw or sz <= 30:
            break
        sz -= 2
    x = W / 2 - tot / 2
    if faces:
        f0 = faces[0].resize((fd, fd), Image.LANCZOS); f1 = faces[1].resize((fd, fd), Image.LANCZOS)
        canvas.alpha_composite(f0, (int(x), int(y - fd / 2)))
        x += fd + gap
    text(d, (x, y), ln, sz, lc, anchor="lm", stroke=7)
    text(d, (x + wl + gap, y), "vs", int(sz * .62), (255, 255, 255, 255), anchor="lm", stroke=6)
    text(d, (x + wl + gap + wv + gap, y), rn, sz, rc, anchor="lm", stroke=7)
    if faces:
        canvas.alpha_composite(f1, (int(x + wl + gap + wv + gap + wr + gap), int(y - fd / 2)))


# ---------- ball art ----------
def head_crop(path):
    # Dec 26 (Carter: "look how terribly centered this face is"): find the actual face first and center on it.
    # The silhouette guess below is only the fallback when OpenCV finds no face.
    try:
        import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "newpage")); import facecrop
        sq = facecrop.face_square(path, zoom=.5, cy_at=.5)
        if sq is not None: return sq
    except Exception as e: print("facecrop failed", path, e)
    im = Image.open(path).convert("RGBA")
    a = np.array(im)[:, :, 3] > 40
    rows = np.where(a.any(1))[0]
    top, bot = rows[0], rows[-1]
    hh = bot - top
    widths, mids = [], []
    for y in range(int(top + .12 * hh), int(top + .38 * hh)):
        xs = np.where(a[y])[0]
        if len(xs):
            widths.append(xs[-1] - xs[0]); mids.append((xs[-1] + xs[0]) / 2)
    hw = float(np.median(widths)); cx = float(np.median(mids))
    side = hw * 1.85                    # zoomed out: whole head + a bit of jersey, face centered
    cy = top + side * .48
    crop = im.crop((int(cx - side / 2), int(cy - side / 2), int(cx + side / 2), int(cy + side / 2)))
    try:   # the guess may still be off: if a face shows up in the guessed crop, re-center on it
        sq = facecrop.face_square(crop, zoom=.5, cy_at=.5)
        if sq is not None: return sq
    except Exception: pass
    return crop


def make_ball(spec, r):
    D = r * 2
    S = 3  # supersample
    big = D * S
    col = hexc(spec["color"])
    base = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    mask = Image.new("L", (big, big), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, big - 1, big - 1), fill=255)
    if spec["kind"] == "player":
        fill = Image.new("RGBA", (big, big), col)
        if spec.get("logo_bg"):
            # team logo big behind the player, player cutout in front
            lg = Image.open(spec["logo_bg"]).convert("RGBA"); lg = lg.crop(lg.getbbox())
            sc = big * .92 / max(lg.size)
            lg = lg.resize((int(lg.width * sc), int(lg.height * sc)), Image.LANCZOS)
            lg.putalpha(Image.eval(lg.split()[3], lambda a: int(a * .9)))
            fill.alpha_composite(lg, ((big - lg.width) // 2, (big - lg.height) // 2))
            hd = head_crop(spec["img"])
            hs = int(big * .74)
            hd = hd.resize((hs, hs), Image.LANCZOS)
            fill.alpha_composite(hd, ((big - hs) // 2, big - hs))
        else:
            head = head_crop(spec["img"]).resize((big, big), Image.LANCZOS)
            fill.alpha_composite(head)
    else:
        fill = Image.new("RGBA", (big, big), (250, 250, 250, 255))
        logo = Image.open(spec["img"]).convert("RGBA")
        logo = logo.crop(logo.getbbox())
        sc = big * 0.68 / max(logo.size)
        logo = logo.resize((int(logo.width * sc), int(logo.height * sc)), Image.LANCZOS)
        fill.alpha_composite(logo, ((big - logo.width) // 2, (big - logo.height) // 2))
    base.paste(fill, (0, 0), mask)
    d = ImageDraw.Draw(base)
    ring = int(big * 0.055)
    d.ellipse((ring // 2, ring // 2, big - ring // 2, big - ring // 2), outline=col, width=ring)
    d.ellipse((0, 0, big - 1, big - 1), outline=(12, 22, 40, 255), width=int(big * 0.025))
    return base.resize((D, D), Image.LANCZOS)


# ---------- background ----------
def make_background(cfg):
    bg = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(bg)
    stripe = 120
    for i, y in enumerate(range(0, H, stripe)):
        d.rectangle((0, y, W, y + stripe), fill=(20, 52, 22, 255) if i % 2 else (24, 60, 26, 255))
    for y in range(0, H, 30):  # hash marks on both sides
        for x in (24, W - 54):
            d.rectangle((x, y, x + 30, y + 3), fill=(255, 255, 255, 120))
    for y in range(stripe, H, stripe):
        d.rectangle((0, y - 2, W, y + 2), fill=(255, 255, 255, 90))
    # header band
    hdr = Image.new("RGBA", (W, 640), (8, 10, 12, 245))
    bg.alpha_composite(hdr)
    d.rectangle((0, 634, W, 642), fill=(200, 24, 36, 255))
    text(d, (W // 2, 272), cfg["title"], 42, hexc("#FFD43B"))
    L, Rr = cfg["left"], cfg["right"]
    lc, rc = lighten(hexc(L["color"]), .25), lighten(hexc(Rr["color"]), .25)
    versus_line(d, 345, L["name"], Rr["name"], lc, rc)
    text(d, (W // 2, 420), cfg["subline"], fit_text(cfg["subline"], 800, 42), (255, 255, 255, 255), stroke=5)
    if cfg.get("info"):
        text(d, (W // 2, 465), cfg["info"], fit_text(cfg["info"], 800, 30), hexc("#BFE8C4"), stroke=4)
    # arena
    x0, y0, x1, y1 = AR
    d.rounded_rectangle((x0 - 14, y0 - 14, x1 + 14, y1 + 14), 26, fill=(14, 22, 30, 255))
    d.rectangle((x0, y0, x1, y1), fill=(26, 66, 28, 255))
    for i, y in enumerate(range(y0, y1, 84)):
        if i % 2:
            d.rectangle((x0, y, x1, min(y + 84, y1)), fill=(22, 58, 24, 255))
        d.line((x0, y, x1, y), fill=(255, 255, 255, 70), width=3)
    return bg


# ---------- physics + script ----------
def simulate(seed):
    rng = random.Random(seed)
    x0, y0, x1, y1 = AR
    p = [np.array([x0 + 180., y0 + 220.]), np.array([x1 - 180., y1 - 220.])]
    sp = 15.0
    v = []
    for _ in range(2):
        a = rng.uniform(0, 2 * math.pi)
        v.append(np.array([math.cos(a), math.sin(a)]) * sp)
    pos, hits, walls = [], [], []
    cool = 0
    for f in range(NF):
        for i in range(2):
            # gentle pull toward the other ball keeps the action going
            dvec = p[1 - i] - p[i]
            v[i] += dvec / (np.linalg.norm(dvec) + 1e-6) * 0.18
            v[i] = v[i] / np.linalg.norm(v[i]) * sp
            p[i] = p[i] + v[i]
            for k, lo, hi in ((0, x0 + R, x1 - R), (1, y0 + R, y1 - R)):
                if p[i][k] < lo or p[i][k] > hi:
                    p[i][k] = min(max(p[i][k], lo), hi)
                    v[i][k] *= -1
                    v[i] = rotate(v[i], rng.uniform(-.25, .25))
                    walls.append(f)
        dvec = p[1] - p[0]
        dist = np.linalg.norm(dvec)
        if dist < 2 * R:
            n = dvec / dist
            ov = 2 * R - dist
            p[0] -= n * ov / 2; p[1] += n * ov / 2
            for i, s in ((0, -1), (1, 1)):
                vn = np.dot(v[i], n)
                if vn * s < 0:
                    v[i] = v[i] - 2 * vn * n
                v[i] = rotate(v[i], rng.uniform(-.35, .35))
            if cool <= 0:
                hits.append((f, (p[0] + p[1]) / 2))
                cool = 12
        cool -= 1
        pos.append((p[0].copy(), p[1].copy()))
    return pos, hits, walls


def rotate(v, a):
    c, s = math.cos(a), math.sin(a)
    return np.array([v[0] * c - v[1] * s, v[0] * s + v[1] * c])


def script(hits, winner, seed):
    """Assign who takes damage on each hit so the loser hits 0 on the KO hit."""
    rng = random.Random(seed + 7)
    loser = 1 - winner
    ko_idx = max(i for i, (f, _) in enumerate(hits) if f <= KO_FRAME_RANGE[1])
    seq = hits[:ko_idx + 1]
    n = len(seq)
    victims, weights, ability = [], [], []
    for i in range(n):
        t = i / max(n - 1, 1)
        # early: the eventual winner takes more hits, late: comeback
        p_loser = 0.35 + 0.4 * t
        vic = loser if (i == n - 1 or rng.random() < p_loser) else winner
        ab = rng.random() < 0.22 or i == n - 1
        victims.append(vic); ability.append(ab)
        weights.append(rng.uniform(.7, 1.3) * (2.2 if ab else 1))
    tot = {winner: rng.uniform(68, 86), loser: 100.0}
    sums = {0: 0, 1: 0}
    for vic, w in zip(victims, weights):
        sums[vic] += w
    events, cum = [], {0: 0.0, 1: 0.0}
    shown = {0: 0, 1: 0}
    for (f, at), vic, w, ab in zip(seq, victims, weights, ability):
        cum[vic] += tot[vic] * w / sums[vic]
        new = min(100, round(cum[vic]))
        dmg = max(1, new - shown[vic]); shown[vic] = new
        events.append(dict(f=f, at=at, vic=vic, dmg=dmg, ability=ab))
    events[-1]["dmg"] = 100 - sum(e["dmg"] for e in events[:-1] if e["vic"] == loser)
    return events, seq[-1][0]


# ---------- audio ----------
def make_audio(path, events, walls, ko_f):
    sr = 44100
    out = np.zeros(sr * DUR, dtype=np.float32)
    t = np.arange(int(sr * .35)) / sr

    def add(f, snd, g):
        i = int(f / FPS * sr)
        n = min(len(snd), len(out) - i)
        if n > 0:
            out[i:i + n] += snd[:n] * g
    thud = np.sin(2 * np.pi * (140 * np.exp(-t * 9)) * t) * np.exp(-t * 14)
    tick = np.sin(2 * np.pi * 900 * t) * np.exp(-t * 60)
    rngn = np.random.default_rng(1)
    whoosh = rngn.standard_normal(len(t)) * np.exp(-((t - .12) / .07) ** 2)
    boom_t = np.arange(int(sr * 1.2)) / sr
    boom = (np.sin(2 * np.pi * 55 * boom_t) + rngn.standard_normal(len(boom_t)) * .5) * np.exp(-boom_t * 4)
    for w in walls[::2]:
        if w < ko_f:
            add(w, tick, .12)
    for e in events:
        add(e["f"], thud, .8)
        if e["ability"]:
            add(e["f"], whoosh, .25)
    add(ko_f, boom, .9)
    jt = np.arange(int(sr * .18)) / sr
    for k, fr in enumerate((523, 659, 784, 1047)):
        add(ko_f + 20 + k * 5, np.sin(2 * np.pi * fr * jt) * np.exp(-jt * 8), .3)
    out /= max(1e-6, np.abs(out).max()) / .8
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes((out * 32767).astype(np.int16).tobytes())


# ---------- render ----------
def hp_bar(d, x, y, w, h, hp, col):
    d.rounded_rectangle((x, y, x + w, y + h), h // 2, fill=(12, 16, 22, 255))
    if hp > 0:
        fw = max(h, int(w * hp / 100))
        d.rounded_rectangle((x + 4, y + 4, x + fw - 4, y + h - 4), (h - 8) // 2, fill=col)
    text(d, (x + w // 2, y + h // 2), f"{hp} HP", 34, (255, 255, 255, 255), stroke=4)


def render(cfg, out_path):
    seed = cfg.get("seed", 3)
    winner = 0 if cfg["winner"] == "left" else 1
    for s in range(seed, seed + 50):
        pos, hits, walls = simulate(s)
        if any(KO_FRAME_RANGE[0] <= f <= KO_FRAME_RANGE[1] for f, _ in hits) and len(hits) > 22:
            break
    events, ko_f = script(hits, winner, s)
    sides = [cfg["left"], cfg["right"]]
    balls = [make_ball(sp, R) for sp in sides]
    bg = make_background(cfg)
    cols = [lighten(hexc(sp["color"]), .15) for sp in sides]
    wav = out_path.replace(".mp4", ".wav")
    make_audio(wav, events, walls, ko_f)

    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "160k", "-t", str(DUR), "-movflags", "+faststart", out_path],
                          stdin=subprocess.PIPE)
    hp = [100, 100]
    ei = 0
    pops, flashes, particles = [], [0, 0], []
    rng = random.Random(9)
    loser = 1 - winner
    for f in range(NF):
        while ei < len(events) and events[ei]["f"] == f:
            e = events[ei]; ei += 1
            v = e["vic"]
            hp[v] = max(0, hp[v] - e["dmg"])
            flashes[v] = 6
            vp = pos[f][v]
            pops.append(dict(txt=f"-{e['dmg']}", x=vp[0] + rng.uniform(-40, 40), y=vp[1] - R - 10, f0=f, col=(255, 60, 60, 255), sz=54))
            if e["ability"]:
                ap = pos[f][1 - v]
                pops.append(dict(txt=sides[1 - v]["ability"] + "!", x=ap[0], y=ap[1] - R - 50, f0=f, col=(255, 212, 59, 255), sz=56, ring=1 - v))
            if f == ko_f:
                for _ in range(70):
                    a = rng.uniform(0, 2 * math.pi); s_ = rng.uniform(4, 22)
                    particles.append([pos[f][loser][0], pos[f][loser][1], math.cos(a) * s_, math.sin(a) * s_, rng.randint(14, 30), hexc(sides[loser]["color"]) if rng.random() < .7 else (255, 255, 255, 255)])
        frame = bg.copy()
        d = ImageDraw.Draw(frame)
        # header dynamic
        if f < ko_f + 15:
            hp_bar(d, 140, 505, 380, 60, hp[0], cols[0])
            hp_bar(d, 560, 505, 380, 60, hp[1], cols[1])
            text(d, (330, 605), sides[0]["ability"], fit_text(sides[0]["ability"], 370, 38), lighten(cols[0], .35), stroke=4)
            text(d, (750, 605), sides[1]["ability"], fit_text(sides[1]["ability"], 370, 38), lighten(cols[1], .35), stroke=4)
        else:
            k = min(1, (f - ko_f - 15) / 8)
            wc = hexc(sides[winner]["color"])
            bw, bh = int(800 * (.85 + .15 * k)), int(150 * (.85 + .15 * k))
            d.rounded_rectangle((W // 2 - bw // 2, 568 - bh // 2, W // 2 + bw // 2, 568 + bh // 2), 26, fill=wc, outline=(10, 14, 20, 255), width=8)
            sw = sides[winner]
            t1 = sw.get("win_text") or sw["name"] + (" WIN!" if sw["kind"] == "logo" else " WINS!")
            text(d, (W // 2, 542), t1, fit_text(t1, bw - 60, 70), (255, 255, 255, 255), stroke=7)
            text(d, (W // 2, 606), cfg["end_line"], fit_text(cfg["end_line"], bw - 60, 42), (255, 230, 120, 255), stroke=5)
        # balls
        for i in range(2):
            if i == loser and f >= ko_f:
                continue
            px, py = pos[min(f, NF - 1)][i]
            if i == winner and f > ko_f:
                pass
            b = balls[i]
            if flashes[i] > 0:
                b = Image.blend(b, Image.new("RGBA", b.size, (255, 255, 255, 0)).convert("RGBA"), 0)
                wh = Image.new("RGBA", b.size, (255, 255, 255, 140))
                m = b.split()[3]
                b = b.copy(); b.paste(wh, (0, 0), Image.eval(m, lambda a: int(a * flashes[i] / 10)))
                flashes[i] -= 1
            frame.alpha_composite(b, (int(px - R), int(py - R)))
        for p in pops:
            age = f - p["f0"]
            if "ring" in p and age < 14:
                rp = pos[f][p["ring"]]
                rr = R + 6 + age
                d.ellipse((rp[0] - rr, rp[1] - rr, rp[0] + rr, rp[1] + rr), outline=(255, 212, 59, 255 - age * 15), width=8)
        for p in pops:
            age = f - p["f0"]
            if age < 26:
                sc = 1 + max(0, (4 - age)) * .08
                text(d, (p["x"], p["y"] - age * 2.2), p["txt"], int(p["sz"] * sc), p["col"], stroke=6)
        pops = [p for p in pops if f - p["f0"] < 26]
        for pt in particles:
            pt[0] += pt[2]; pt[1] += pt[3]; pt[3] += .6; pt[4] -= 1
            if pt[4] > 0:
                d.ellipse((pt[0] - 9, pt[1] - 9, pt[0] + 9, pt[1] + 9), fill=pt[5])
        particles = [pt for pt in particles if pt[4] > 0]
        ff.stdin.write(frame.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()
    return dict(seed=s, hits=len(events), ko_sec=round(ko_f / FPS, 1))


if __name__ == "__main__":
    cfg = json.load(open(sys.argv[1]))
    if cfg.get("duration"):
        DUR = int(cfg["duration"]); NF = FPS * DUR
        KO_FRAME_RANGE = ((DUR - 9) * FPS, (DUR - 5) * FPS)
    print(render(cfg, sys.argv[2]))
