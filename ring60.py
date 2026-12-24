"""Ring escape v2 (rebuild of the kineticsimulations rainbow-rings reference).
60fps, anti-aliased (cairo). Shared concentric rings with one aligned, rotating gap.
Rule, applied the same way every time: a ball that touches the innermost ring INSIDE the gap breaks it;
touching it anywhere else bounces. Whoever breaks the last ring wins.
Usage: python3 ring60.py config.json out.mp4
"""
import colorsys, json, math, random, subprocess, sys
import numpy as np
import cairo
from PIL import Image, ImageDraw
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import formats as F
import render_duel as rd
from render_duel import make_ball, hexc, text, fit_text

W, H, FPS = 1080, 1920, 60
C = np.array([540., 1080.])


def to_surface(im):
    a = np.array(im.convert("RGBA")).astype(np.float32)
    a[..., :3] *= a[..., 3:4] / 255
    bgra = a[..., [2, 1, 0, 3]].astype(np.uint8).copy()
    return cairo.ImageSurface.create_for_data(memoryview(bgra), cairo.FORMAT_ARGB32, im.width, im.height, im.width * 4), bgra


def sim(cfg, seed, record=False):
    rng = random.Random(seed)
    NR, R0, SPC = cfg["rings"], cfg["r0"], cfg["spacing"]
    RAD = [R0 + k * SPC for k in range(NR)]
    BR, GH, OM, G = cfg["ball_r"], cfg["gap"], cfg["spin"], cfg["gravity"]; TW = cfg.get("twist", 0)
    N = len(cfg["teams"])
    p = [C + np.array([math.cos(2 * math.pi * i / N), math.sin(2 * math.pi * i / N)]) * (R0 * .4) for i in range(N)]
    v = [np.array([rng.uniform(-4, 4), rng.uniform(-6, -2)]) for _ in range(N)]
    cur = 0; breaks = []; frames = []; SUB = 3
    for f in range(cfg["max_sec"] * FPS):
        ga = (OM * f) % (2 * math.pi)
        for _ in range(SUB):
            for i in range(N):
                v[i][1] += G / SUB; p[i] = p[i] + v[i] / SUB
                if cur >= NR:
                    continue
                rel = p[i] - C; d = np.linalg.norm(rel)
                if d + BR >= RAD[cur]:
                    n = rel / d
                    da = (math.atan2(rel[1], rel[0]) - ga - TW * cur + math.pi) % (2 * math.pi) - math.pi
                    if abs(da) < GH:
                        breaks.append((f, i, cur)); cur += 1
                    else:
                        vn = np.dot(v[i], n)
                        if vn > 0:
                            v[i] = v[i] - 2 * vn * n
                        p[i] = C + n * (RAD[cur] - BR)
                sp = np.linalg.norm(v[i])
                if sp < cfg["vmin"]: v[i] *= cfg["vmin"] / max(sp, 1e-6)
                if sp > cfg["vmax"]: v[i] *= cfg["vmax"] / sp
            for i in range(N):
                for j in range(i + 1, N):
                    dv = p[j] - p[i]; d = np.linalg.norm(dv)
                    if 1e-6 < d < 2 * BR:
                        n = dv / d; ov = 2 * BR - d
                        p[i] -= n * ov / 2; p[j] += n * ov / 2
                        u = np.dot(v[j] - v[i], n)
                        if u < 0: v[i] += u * n; v[j] -= u * n
        if record:
            frames.append(([q.copy() for q in p], cur))
        if cur >= NR:
            return breaks, frames, f
    return breaks, frames, None


def main(cfg, out):
    teams = cfg["teams"]; N = len(teams); win = cfg["winner"]
    lo, hi = cfg["finish_sec"]
    found = None
    for seed in range(cfg.get("seed", 1), cfg.get("seed", 1) + cfg.get("tries", 400)):
        br, _, end = sim(cfg, seed)
        if cfg.get("debug"):
            print(seed, None if end is None else round(end / FPS, 1), None if not br else br[-1][1], len(br), [round(b[0]/FPS) for b in br[::20]], flush=True)
        if end is not None and br[-1][1] == win and lo * FPS <= end <= hi * FPS:
            found = seed; break
    if cfg.get("debug") and found is None:
        return
    breaks, frames, end = sim(cfg, found, record=True)
    TOT = end + 5 * FPS
    NR, R0, SPC = cfg["rings"], cfg["r0"], cfg["spacing"]
    RAD = [R0 + k * SPC for k in range(NR)]
    BR, GH, OM = cfg["ball_r"], cfg["gap"], cfg["spin"]; TW = cfg.get("twist", 0)
    # audio: one melody note per ring (frame times converted to the 30fps audio writer)
    MEL = F.MELODY
    sounds = []
    for k, (bf, bi, ri) in enumerate(breaks):
        deg = MEL[k % len(MEL)] + (12 if ri > NR * .66 else 0)
        sounds.append((bf / 2, f"note:{261.63 * 2 ** (deg / 12):.2f}", .45))
    sounds += [(end / 2, "boom", .6), (end / 2 + 3, "jingle", .9)]
    wav = out.replace(".mp4", ".wav")
    F.write_audio(wav, [(int(a), b, c) for a, b, c in sounds], dur=TOT / FPS)
    # sprites
    balls = [to_surface(make_ball(t, BR)) for t in teams]
    big = to_surface(make_ball(teams[win], 210))
    hdr = Image.new("RGBA", (W, 520), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hdr)
    for y in range(520):
        a = 255 if y < 400 else int(255 * (520 - y) / 120)
        hd.line((0, y, W, y), fill=(0, 0, 0, a))
    text(hd, (W // 2, 205), cfg["title"], fit_text(cfg["title"], 980, 70), hexc("#FFD43B"), stroke=8, sfill=(0, 0, 0, 255))
    cw = 980 / N
    for i, t in enumerate(teams):
        cx = 50 + cw * i + cw / 2
        m = make_ball(t, 46); hdr.alpha_composite(m, (int(cx - 46), 262))
        text(hd, (cx, 382), t["name"], fit_text(t["name"], cw - 10, 32), rd.lighten(hexc(t["color"]), .25), stroke=5, sfill=(0, 0, 0, 255))
    text(hd, (W // 2, 440), cfg["rule"], fit_text(cfg["rule"], 980, 34), (255, 255, 255, 255), stroke=5, sfill=(0, 0, 0, 255))
    hdr_s = to_surface(hdr)
    num_cache = {}

    def num_surface(n):
        if n not in num_cache:
            im = Image.new("RGBA", (360, 180), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            text(d, (180, 90), str(n), 130, (255, 255, 255, 255), stroke=8, sfill=(0, 0, 0, 255))
            num_cache[n] = to_surface(im)
        return num_cache[n]

    def win_surface(k):
        im = Image.new("RGBA", (W, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        F.win_banner(d, k, 0, teams[win], cfg["end_line"], y=130)
        return to_surface(im)
    win_s = [win_surface(k) for k in range(9)]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-t", str(TOT / FPS), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
    cr.set_antialias(cairo.ANTIALIAS_BEST)
    dust = np.zeros((0, 7))  # x y vx vy life r g b packed
    dust = []
    rng = random.Random(9); bi_ = 0
    for f in range(TOT):
        fs = min(f, end)
        ps, cur = frames[fs]
        ga = (OM * fs) % (2 * math.pi)
        while bi_ < len(breaks) and breaks[bi_][0] == f:
            _, who, ri = breaks[bi_]; bi_ += 1
            hue = (ri / NR * .55 + .75 + fs * .0004) % 1
            col = colorsys.hsv_to_rgb(hue, .8, 1)
            for _ in range(int(60 + RAD[ri] * .12)):
                a = ga + TW * ri + GH + rng.uniform(0, 2 * math.pi - 2 * GH)
                x, y = C + np.array([math.cos(a), math.sin(a)]) * RAD[ri]
                s = rng.uniform(.3, 2.2)
                dust.append([x, y, math.cos(a) * s + rng.uniform(-.5, .5), math.sin(a) * s + rng.uniform(-.5, .5), rng.randint(35, 80), col])
        cr.set_source_rgb(0, 0, 0); cr.paint()
        cr.set_line_width(4.2)
        for k in range(cur, NR):
            hue = (k / NR * .55 + .75 + fs * .0004) % 1
            r, g, b = colorsys.hsv_to_rgb(hue, .8, 1)
            cr.set_source_rgb(r, g, b)
            gk = ga + TW * k
            cr.new_sub_path(); cr.arc(C[0], C[1], RAD[k], gk + GH, gk - GH + 2 * math.pi); cr.stroke()
        keep = []
        for dd in dust:
            dd[0] += dd[2]; dd[1] += dd[3]; dd[3] += .03; dd[4] -= 1
            if dd[4] > 0:
                r, g, b = dd[5]; cr.set_source_rgba(r, g, b, min(1, dd[4] / 30))
                cr.rectangle(dd[0] - 1.2, dd[1] - 1.2, 2.4, 2.4); cr.fill(); keep.append(dd)
        dust = keep
        if f < end + 10:
            ns, _ = num_surface(NR - cur)
            cr.set_source_surface(ns, C[0] - 180, C[1] - 90); cr.paint()
        for i in range(N):
            s_, _ = balls[i]
            cr.set_source_surface(s_, ps[i][0] - BR, ps[i][1] - BR); cr.paint()
        if f >= end:
            k = f - end
            sc = min(1.0, k / 14); sc = sc * (1.15 - .15 * sc)
            if sc > 0:
                cr.save(); cr.translate(C[0], C[1]); cr.scale(sc, sc)
                cr.set_source_surface(big[0], -210, -210); cr.paint(); cr.restore()
        cr.set_source_surface(hdr_s[0], 0, 0); cr.paint()
        if f >= end:
            cr.set_source_surface(win_s[min(8, (f - end) // 2)][0], 0, 1450); cr.paint()
        surf.flush()
        ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait()
    import os; os.remove(wav)
    print(dict(seed=found, end_sec=round(end / FPS, 1), rings=NR, breaks_by_team={teams[i]["name"]: sum(1 for b in breaks if b[1] == i) for i in range(N)}))


if __name__ == "__main__":
    main(__import__('teamcolors').load(sys.argv[1]), sys.argv[2])
