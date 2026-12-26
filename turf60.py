"""Turf war, 60fps cairo rebuild. Two balls bounce in an arena and paint every spot they touch.
Rule, same every time: whatever your ball touches turns your color (including the other guy's paint).
Most turf at the buzzer wins. No bias, no hidden boosts: the winner comes from picking a random start (seed).
Usage: python3 turf60.py config.json out.mp4
"""
import json, math, random, subprocess, sys
import numpy as np
import cairo
from PIL import Image, ImageDraw
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import formats as F
import songs as SG
import render_duel as rd
from render_duel import make_ball, hexc, text, fit_text

W, H, FPS = 1080, 1920, 60
AR = (60, 640, 1020, 1710)
CELL = 2
GW, GH = (AR[2] - AR[0]) // CELL, (AR[3] - AR[1]) // CELL


def to_surface(im):
    a = np.array(im.convert("RGBA")).astype(np.float32)
    a[..., :3] *= a[..., 3:4] / 255
    bgra = a[..., [2, 1, 0, 3]].astype(np.uint8).copy()
    return cairo.ImageSurface.create_for_data(memoryview(bgra), cairo.FORMAT_ARGB32, im.width, im.height, im.width * 4), bgra


def stamp(R):
    r = int(math.ceil(R / CELL))
    yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
    return r, (xx * CELL) ** 2 + (yy * CELL) ** 2 <= R * R


def sim(cfg, seed, record=False):
    rng = np.random.default_rng(seed)
    R, SP, END = cfg["ball_r"], cfg["speed"], int(cfg["play_sec"] * FPS)
    sr, sm = stamp(R)
    p = np.array([[AR[0] + 250., AR[1] + 300.], [AR[2] - 250., AR[3] - 300.]])
    p += rng.uniform(-90, 90, (2, 2))
    th = rng.uniform(0, 2 * np.pi, 2)
    v = np.stack([np.cos(th), np.sin(th)], 1) * SP
    own = -np.ones((GH, GW), np.int8)
    hist, events, frames = [], [], []
    SUB = 3
    for f in range(END):
        for _ in range(SUB):
            p += v / SUB
            for i in range(2):
                for ax, lo, hi in ((0, AR[0], AR[2]), (1, AR[1], AR[3])):
                    if p[i][ax] - R < lo and v[i][ax] < 0:
                        v[i][ax] *= -1; p[i][ax] = lo + R; events.append((f, "wall", i))
                    if p[i][ax] + R > hi and v[i][ax] > 0:
                        v[i][ax] *= -1; p[i][ax] = hi - R; events.append((f, "wall", i))
            dv = p[1] - p[0]; d = np.linalg.norm(dv)
            if d < 2 * R:
                n = dv / d; ov = 2 * R - d
                p[0] -= n * ov / 2; p[1] += n * ov / 2
                u = (v[1] - v[0]) @ n
                if u < 0:
                    v[0] += u * n; v[1] -= u * n; events.append((f, "clash", -1))
                    v = v / np.linalg.norm(v, axis=1, keepdims=True) * SP  # both always move at the exact same speed
            for i in range(2):
                cx = int((p[i][0] - AR[0]) / CELL); cy = int((p[i][1] - AR[1]) / CELL)
                y0, y1, x0, x1 = cy - sr, cy + sr + 1, cx - sr, cx + sr + 1
                m = sm[max(0, -y0):sm.shape[0] - max(0, y1 - GH), max(0, -x0):sm.shape[1] - max(0, x1 - GW)]
                own[max(0, y0):min(GH, y1), max(0, x0):min(GW, x1)][m] = i
        s0, s1 = (own == 0).mean(), (own == 1).mean()
        hist.append((s0, s1))
        if record:
            frames.append((p.copy(), own.copy()))
    return hist, events, frames


def main(cfg, out):
    sides = [cfg["left"], cfg["right"]]
    wins = [0, 1] if cfg["winner"] == "any" else [0 if cfg["winner"] == "left" else 1]
    # CHOKE (Carter, Dec 23): "choke": "left"/"right" = that side is clearly ahead most of the game, then gets passed late. Seed choice only.
    ch = cfg.get("choke")
    if ch: wins = [1 if ch == "left" else 0]
    END = int(cfg["play_sec"] * FPS); TOT = END + int(cfg.get("outro_sec", 6) * FPS)
    lo, hi = cfg.get("win_share", (.52, .60))
    found = None
    import story; mode = story.story_mode(cfg); print(dict(story=mode), flush=True)
    for seed in range(cfg.get("seed", 1), cfg.get("seed", 1) + cfg.get("tries", 3000 if cfg.get("choke") else 200)):
        hist, _, _ = sim(cfg, seed)
        win = 0 if hist[-1][0] > hist[-1][1] else 1
        if win not in wins: continue
        fw, fl = hist[-1][win], hist[-1][1 - win]
        share = fw / max(fw + fl, 1e-9)
        led = any(hist[f][1 - win] > hist[f][win] + .04 for f in range(int(.3 * END), int(.8 * END)))
        # Dec 26 (comment: "the team that scores first loses"): a comeback only about a third of the time, see story.py
        if mode == "front":
            led = sum(hist[f][win] > hist[f][1 - win] for f in range(int(.3 * END), int(.8 * END), 30)) >= .7 * len(range(int(.3 * END), int(.8 * END), 30))
        elif mode == "free":
            led = True
        if cfg.get("debug"):
            print(seed, round(share, 3), led, flush=True)
        if ch:
            a, b = int(.2 * END), int(.8 * END)
            ahead = sum(hist[f][1 - win] > hist[f][win] for f in range(a, b)) / (b - a)
            big = max(hist[f][1 - win] - hist[f][win] for f in range(a, b))
            led = ahead >= .75 and big >= cfg.get("choke_lead", .10)
        if fw > fl and lo <= share <= hi and led:
            found = seed; break
    if found is None or cfg.get("debug"):
        print("found", found); return
    hist, events, frames = sim(cfg, found, record=True)
    win = 0 if hist[-1][0] > hist[-1][1] else 1
    R = cfg["ball_r"]
    cols = [np.array(rd.lighten(hexc(s["color"]), .05)[:3], np.float32) for s in sides]
    # ---- audio
    sounds = []; lastn = -99; nk = 0; lead = None
    for k, (fr, kind, i) in enumerate(events):
        if kind == "wall" and fr - lastn >= 5:
            sounds.append((fr / 2, SG.note(cfg.get("song", "twinkle"), nk, 1), .45)); lastn = fr; nk += 1
        if kind == "clash":
            sounds.append((fr / 2, "clack", .8))
    for f, (a, b) in enumerate(hist):
        cur = 0 if a > b + .005 else 1 if b > a + .005 else lead
        if lead is not None and cur != lead and f > 2 * FPS:
            sounds.append((f / 2, "whoosh", .5))
        lead = cur
    sounds += [(END / 2, "horn", .7), (END / 2 + 6, "jingle", .9), (END / 2 + 12, "cheer", .6)]
    wav = out.replace(".mp4", ".wav")
    F.write_audio(wav, [(int(a), b, c) for a, b, c in sounds], dur=TOT / FPS)
    # ---- static
    field = cfg.get("bg", "court") not in ("court", "plain")  # "plain": no court or field lines (Physics Pop Clash)
    if field:
        from PIL import ImageEnhance
        bg, d = F.field_bg(header_h=600)
        bg = ImageEnhance.Brightness(bg.convert("RGB")).enhance(.5).convert("RGBA"); d = ImageDraw.Draw(bg)
        d.rectangle((0, 0, W, 600), fill=(8, 10, 12, 255)); d.rectangle((0, 592, W, 600), fill=(200, 24, 36, 255))
    else:
        bg, d = F.court_bg(header_h=600)
    text(d, (W // 2, 228), cfg["title"], fit_text(cfg["title"], 840, 60), hexc("#FFD43B"), stroke=8, sfill=(0, 0, 0, 255))
    faces = [make_ball(s, 60) for s in sides]
    rd.versus_line(d, 308, sides[0]["name"], sides[1]["name"], rd.lighten(hexc(sides[0]["color"]), .2), rd.lighten(hexc(sides[1]["color"]), .2),
                   maxw=840, faces=faces, canvas=bg)
    text(d, (W // 2, 382), cfg["rules"], fit_text(cfg["rules"], 840, 34), (255, 255, 255, 255), stroke=6, sfill=(0, 0, 0, 255))
    floor = bg.crop(AR).copy()
    from PIL import ImageEnhance
    floor = ImageEnhance.Brightness(floor.convert("RGB")).enhance(.42).convert("RGBA")
    bg.paste(floor, AR[:2])
    bd = ImageDraw.Draw(bg)
    bd.rectangle((AR[0] - 8, AR[1] - 8, AR[2] + 8, AR[3] + 8), outline=(235, 235, 240, 255), width=6)
    bg_s = to_surface(bg)
    lines = Image.new("RGBA", (AR[2] - AR[0], AR[3] - AR[1]), (0, 0, 0, 0)); ld = ImageDraw.Draw(lines)
    aw, ah = lines.size; lc = (255, 255, 255, 70)
    if field:
        for y in range(0, ah + 1, 107):
            ld.line((0, y, aw, y), fill=lc, width=5)
            for x in (aw * .35, aw * .65):
                for yy in range(y + 21, min(ah, y + 107), 21):
                    ld.line((x - 12, yy, x + 12, yy), fill=(255, 255, 255, 45), width=3)
    lines_court = not field and cfg.get("bg") != "plain"
    if lines_court: ld.line((0, ah / 2, aw, ah / 2), fill=lc, width=5)
    if lines_court: ld.ellipse((aw / 2 - 130, ah / 2 - 130, aw / 2 + 130, ah / 2 + 130), outline=lc, width=5)
    for top in ((True, False) if lines_court else ()):
        y0 = 0 if top else ah; s_ = 1 if top else -1
        ld.rectangle((aw / 2 - 160, min(y0, y0 + s_ * 300), aw / 2 + 160, max(y0, y0 + s_ * 300)), outline=lc, width=5)
        ld.arc((aw / 2 - 400, y0 - 400, aw / 2 + 400, y0 + 400), 0 if top else 180, 180 if top else 360, fill=lc, width=5)
    lines_s = to_surface(lines)
    balls = [to_surface(make_ball(s, R)) for s in sides]
    big = to_surface(make_ball(sides[win], 210))
    cache = {}

    def label(s, size, col=(255, 255, 255, 255), w=400, anchor="mm"):
        key = (s, size, col, anchor)
        if key not in cache:
            im = Image.new("RGBA", (w, int(size * 1.8)), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
            x = {"mm": w // 2, "lm": 10, "rm": w - 10}[anchor]
            text(dd, (x, int(size * .9)), s, size, col, anchor=anchor, stroke=6, sfill=(0, 0, 0, 255))
            cache[key] = to_surface(im)
        return cache[key]

    def win_surface(k):
        im = Image.new("RGBA", (W, 260), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
        F.win_banner(dd, k, 0, sides[win], cfg["end_line"], y=130)
        return to_surface(im)
    win_s = [win_surface(k) for k in range(9)]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-t", str(TOT / FPS), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
    cr.set_antialias(cairo.ANTIALIAS_BEST)
    rng = random.Random(5); parts = []
    pc = [tuple(c / 255) for c in cols]
    for f in range(TOT):
        fs = min(f, END - 1)
        P, own = frames[fs]
        cr.set_source_surface(bg_s[0], 0, 0); cr.paint()
        # paint layer
        rgba = np.zeros((GH, GW, 4), np.uint8)
        for i in range(2):
            m = own == i
            rgba[m, 0] = cols[i][2]; rgba[m, 1] = cols[i][1]; rgba[m, 2] = cols[i][0]; rgba[m, 3] = 255
        ps = cairo.ImageSurface.create_for_data(memoryview(rgba), cairo.FORMAT_ARGB32, GW, GH, GW * 4)
        cr.save(); cr.translate(AR[0], AR[1]); cr.scale(CELL, CELL)
        pat = cairo.SurfacePattern(ps); pat.set_filter(cairo.FILTER_BILINEAR)
        cr.set_source(pat); cr.rectangle(0, 0, GW, GH); cr.clip(); cr.paint(); cr.restore()
        cr.set_source_surface(lines_s[0], AR[0], AR[1]); cr.paint()
        # bar + clock
        s0, s1 = hist[fs]
        bx0, bx1, by, bh = AR[0] - 8, AR[2] + 8, 430, 72
        cr.set_source_rgb(.03, .04, .06); cr.rectangle(bx0, by, bx1 - bx0, bh); cr.fill()
        cr.set_source_rgb(*pc[0]); cr.rectangle(bx0, by, (bx1 - bx0) * s0, bh); cr.fill()
        cr.set_source_rgb(*pc[1]); cr.rectangle(bx1 - (bx1 - bx0) * s1, by, (bx1 - bx0) * s1, bh); cr.fill()
        cr.set_source_rgb(1, 1, 1); cr.set_line_width(3); cr.rectangle(bx0, by, bx1 - bx0, bh); cr.stroke()
        l0 = label(f"{s0 * 100:.1f}%", 40, anchor="lm")[0]; cr.set_source_surface(l0, bx0 + 10, by + bh / 2 - 36); cr.paint()
        l1 = label(f"{s1 * 100:.1f}%", 40, anchor="rm")[0]; cr.set_source_surface(l1, bx1 - 410, by + bh / 2 - 36); cr.paint()
        if f < END:
            secs = math.ceil((END - f) / FPS)
            cl = label(f"{secs // 60}:{secs % 60:02d}", 64, (255, 212, 59, 255))[0]
            cr.set_source_surface(cl, W / 2 - 200, 560 - 58); cr.paint()
        # balls
        for i in range(2):
            if f >= END and i != win and f - END > 20:
                continue
            al = 1 if f < END else max(0, 1 - (f - END) / 20) if i != win else 1
            cr.set_source_surface(balls[i][0], P[i][0] - R, P[i][1] - R); cr.paint_with_alpha(al)
        if f >= END:
            k = f - END; sc = min(1.0, k / 16); sc = sc * (1.15 - .15 * sc)
            if sc > 0:
                cx, cy = (AR[0] + AR[2]) / 2, (AR[1] + AR[3]) / 2
                cr.save(); cr.translate(cx, cy); cr.scale(sc, sc); cr.set_source_surface(big[0], -210, -210); cr.paint(); cr.restore()
            if f == END:
                for _ in range(160):
                    a = rng.uniform(0, 2 * math.pi); s = rng.uniform(4, 20)
                    parts.append([W / 2, (AR[1] + AR[3]) / 2, math.cos(a) * s, math.sin(a) * s - 5, rng.randint(25, 55), rng.choice([pc[win], (1, .83, .23), (1, 1, 1)])])
            cr.set_source_surface(win_s[min(8, k // 2)][0], 0, 560 - 130 - 25); cr.paint()
        keep = []
        for q in parts:
            q[0] += q[2]; q[1] += q[3]; q[3] += .45; q[4] -= 1
            if q[4] > 0:
                cr.set_source_rgba(*q[5], min(1, q[4] / 15)); cr.rectangle(q[0] - 4, q[1] - 4, 8, 8); cr.fill(); keep.append(q)
        parts = keep
        surf.flush(); ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait()
    import os; os.remove(wav)
    print(dict(seed=found, total=round(TOT / FPS, 1), final=[round(x * 100, 1) for x in hist[-1]]))


if __name__ == "__main__":
    main(__import__('teamcolors').load(sys.argv[1]), sys.argv[2])
