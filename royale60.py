"""Sword fight, 60fps cairo. Works for a 1v1 duel or a royale.
Rules, the same for everyone, every time:
  - every ball moves at the exact same speed and every sword spins at the exact same speed
  - your sword touches another ball = they lose the same damage (one hit per touch)
  - swords touch each other = clang, both spin directions flip, no damage
  - optional "grow": every hit you land makes YOUR sword longer by the same amount (shown on screen)
  - 0 HP = out. Last one standing wins.
Usage: python3 weapon60.py config.json out.mp4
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

SND = __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'library', 'sounds')
W, H, FPS = 1080, 1920, 60


def to_surface(im):
    a = np.array(im.convert("RGBA")).astype(np.float32)
    a[..., :3] *= a[..., 3:4] / 255
    bgra = a[..., [2, 1, 0, 3]].astype(np.uint8).copy()
    return cairo.ImageSurface.create_for_data(memoryview(bgra), cairo.FORMAT_ARGB32, im.width, im.height, im.width * 4), bgra


def seg_point(a, b, p):
    ab = b - a; t = np.clip((p - a) @ ab / (ab @ ab), 0, 1)
    return np.linalg.norm(a + ab * t - p)


def seg_seg(a, b, c, d):
    def ccw(x, y, z): return (z[1] - x[1]) * (y[0] - x[0]) > (y[1] - x[1]) * (z[0] - x[0])
    return ccw(a, c, d) != ccw(b, c, d) and ccw(a, b, c) != ccw(a, b, d)


def blade(p, ang, r, L):
    u = np.array([math.cos(ang), math.sin(ang)])
    return p + u * (r + 2), p + u * (r + L)


def sim(cfg, seed, record=False):
    """Circle-arena royale. Same speed, same spin, same damage for everyone.
    Each team's starting HP is shown on screen (cfg players[i]["hp"], e.g. higher seed = more HP)."""
    rng = np.random.default_rng(seed)
    pl = cfg["players"]; N = len(pl); AR = cfg["arena"]
    BR, SP, WS, DMG = cfg["ball_r"], cfg["speed"], cfg["spin"], cfg["dmg"]
    L = np.full(N, float(cfg["sword"]))
    C = np.array([(AR[0] + AR[2]) / 2, (AR[1] + AR[3]) / 2]); RA = min(AR[2] - AR[0], AR[3] - AR[1]) / 2
    off = rng.uniform(0, 2 * np.pi); order = rng.permutation(N)
    p = np.array([C + (RA - BR - 60) * np.array([math.cos(off + 2 * math.pi * k / N), math.sin(off + 2 * math.pi * k / N)]) for k in order], float)
    th = rng.uniform(0, 2 * np.pi, N); v = np.stack([np.cos(th), np.sin(th)], 1) * SP
    ang = rng.uniform(0, 2 * np.pi, N); sd = rng.choice([-1, 1], N).astype(float)
    hp = np.array([q.get("hp", 100) for q in pl]); alive = np.ones(N, bool)
    touching = np.zeros((N, N), bool); clashing = np.zeros((N, N), bool)
    events = []; frames = []; SUB = 2; eye = np.eye(N, dtype=bool); sk = cfg.get("seek", 0)
    for f in range(cfg["max_sec"] * FPS):
        for _ in range(SUB):
            A = alive
            ang += WS * sd / SUB
            p[A] += v[A] / SUB
            rel = p - C; d = np.linalg.norm(rel, axis=1)
            for i in np.where(A & (d + BR > RA))[0]:
                n = rel[i] / d[i]; vn = v[i] @ n
                if vn > 0: v[i] -= 2 * vn * n; events.append((f, "wall", int(i), -1, None))
                p[i] = C + n * (RA - BR)
            D = p[None] - p[:, None]; dist = np.linalg.norm(D, axis=2)
            ii, jj = np.where(np.triu((dist < 2 * BR) & A[:, None] & A[None], 1))
            for i, j in zip(ii, jj):
                dv = p[j] - p[i]; dd = np.linalg.norm(dv)
                if dd < 1e-6: continue
                n = dv / dd; ov = 2 * BR - dd; p[i] -= n * ov / 2; p[j] += n * ov / 2
                u = (v[j] - v[i]) @ n
                if u < 0: v[i] += u * n; v[j] -= u * n
            U = np.stack([np.cos(ang), np.sin(ang)], 1)
            S0 = p + U * (BR + 2); S1 = p + U * (BR + L[:, None])
            # sword vs sword (vectorized segment intersection)
            def ccw(a, b, c): return (c[..., 1] - a[..., 1]) * (b[..., 0] - a[..., 0]) > (b[..., 1] - a[..., 1]) * (c[..., 0] - a[..., 0])
            a0, a1 = S0[:, None], S1[:, None]; b0, b1 = S0[None], S1[None]
            X = (ccw(a0, b0, b1) != ccw(a1, b0, b1)) & (ccw(a0, a1, b0) != ccw(a0, a1, b1))
            X &= A[:, None] & A[None] & ~eye
            newc = np.triu(X & ~clashing, 1)
            for i, j in zip(*np.where(newc)):
                sd[i] *= -1; sd[j] *= -1; events.append((f, "clash", int(i), int(j), tuple((S1[i] + S1[j]) / 2)))
            clashing = X
            # sword i vs body j
            ab = S1 - S0
            t = np.clip(((p[None] - S0[:, None]) * ab[:, None]).sum(2) / (ab * ab).sum(1)[:, None], 0, 1)
            cp = S0[:, None] + ab[:, None] * t[..., None]
            T = (np.linalg.norm(cp - p[None], axis=2) < BR) & A[:, None] & A[None] & ~eye
            for i, j in zip(*np.where(T & ~touching)):
                if not (alive[i] and alive[j]): continue
                hp[j] = max(0, hp[j] - DMG)
                n = p[j] - p[i]; n /= np.linalg.norm(n) + 1e-9; v[j] = n * SP
                events.append((f, "hit", int(i), int(j), tuple(p[j])))
                if hp[j] == 0:
                    alive[j] = False; events.append((f, "out", int(j), int(i), tuple(p[j])))
            touching = T
            if sk and alive.sum() > 1:
                Dm = np.where(alive[None] & ~eye, dist, 1e9); nn = Dm.argmin(1)
                dv = p[nn] - p; v[alive] += (dv / (np.linalg.norm(dv, axis=1, keepdims=True) + 1e-9) * SP * sk / SUB)[alive]
            v = v / np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-9) * SP
        if record:
            frames.append((p.copy(), ang.copy(), hp.copy(), alive.copy(), L.copy()))
        if alive.sum() == 1:
            return events, frames, f, int(np.where(alive)[0][0])
    return events, frames, None, None


def draw_sword(cr, p, ang, r, L, col):
    u = np.array([math.cos(ang), math.sin(ang)]); n = np.array([-u[1], u[0]])
    base = p + u * (r - 4); g = p + u * (r + 16); tip = p + u * (r + L)
    w = max(7, r * .14)
    cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.set_source_rgb(*col); cr.set_line_width(w * 1.2); cr.move_to(*base); cr.line_to(*g); cr.stroke()  # handle
    cr.set_source_rgb(.85, .7, .25); cr.set_line_width(5)
    a, b = g + n * w * 1.8, g - n * w * 1.8; cr.move_to(*a); cr.line_to(*b); cr.stroke()  # guard
    cr.move_to(*(g + n * w)); cr.line_to(*(tip - u * w * 2 + n * w)); cr.line_to(*tip); cr.line_to(*(tip - u * w * 2 - n * w)); cr.line_to(*(g - n * w)); cr.close_path()
    cr.set_source_rgb(.86, .89, .94); cr.fill_preserve()
    cr.set_source_rgb(.15, .17, .22); cr.set_line_width(2.5); cr.stroke()
    cr.set_source_rgba(1, 1, 1, .9); cr.set_line_width(2); cr.move_to(*(g + u * 4)); cr.line_to(*(tip - u * w * 2.2)); cr.stroke()


def main(cfg, out):
    pl = cfg["players"]; N = len(pl)
    want = next((i for i, q in enumerate(pl) if q.get("winner")), None)
    lo, hi = cfg["finish_sec"]
    found = None
    for seed in range(cfg.get("seed", 1), cfg.get("seed", 1) + cfg.get("tries", 300)):
        ev, _, end, w = sim(cfg, seed)
        if end is None:
            if cfg.get("debug"): print(seed, None, flush=True)
            continue
        hits = [e[0] for e in ev if e[1] == "hit"]; outs = [e[0] for e in ev if e[1] == "out"]
        gaps = np.diff([0] + hits + [end]).max() / FPS
        if cfg.get("debug"):
            print(seed, round(end / FPS, 1), w, "gap", round(gaps, 1), "outs", [round(o / FPS) for o in outs], flush=True)
        ok = lo * FPS <= end <= hi * FPS and (want is None or w == want) and gaps <= cfg.get("max_gap", 7)
        if N > 2: ok = ok and outs[0] >= cfg.get("first_out", 12) * FPS
        if ok and cfg.get("min_rank_corr") is not None:
            order = [e[2] for e in ev if e[1] == "out"] + [w]  # first out ... winner
            place = {j: k for k, j in enumerate(order)}
            rk = np.array([q.get("rank", i) for i, q in enumerate(pl)]); pc = np.array([place.get(i, 0) for i in range(N)])
            corr = np.corrcoef(-rk, pc)[0, 1]
            if cfg.get("debug"): print("  corr", round(corr, 2), flush=True)
            ok = corr >= cfg["min_rank_corr"]
        if ok: found = seed; break
    if found is None or cfg.get("debug"):
        print("found", found); return
    events, frames, end, win = sim(cfg, found, record=True)
    TOT = end + 6 * FPS
    AR = cfg["arena"]; BR = cfg["ball_r"]
    cols = [tuple(c / 255 for c in rd.lighten(hexc(q["color"]), .05)[:3]) for q in pl]
    # ---- audio
    sounds = []; nk = 0; lastn = -99
    for k, e in enumerate(events):
        if e[1] == "wall" and e[0] - lastn >= 5:
            sounds.append((e[0] / 2, SG.note(cfg.get("song", "twinkle"), nk, 1), .45)); nk += 1; lastn = e[0]
        fr = e[0] / 2
        if e[1] == "hit": sounds += [(fr, "hit", .5), (fr, f"file:{SND}/oof.wav", .8)]  # Carter, Dec 7: oof on hits
        if e[1] == "clash": sounds.append((fr, "clack", .6))
        if e[1] == "out": sounds += [(fr, "boom", .5), (fr, f"file:{SND}/wilhelm.wav", 1.0)]  # Wilhelm scream on knockouts
    sounds += [(end / 2 + 4, "jingle", .9), (end / 2 + 10, "cheer", .6)]
    wav = out.replace(".mp4", ".wav")
    F.write_audio(wav, [(int(a), b, c) for a, b, c in sounds], dur=TOT / FPS)
    # ---- static
    if cfg.get("bg") == "court":
        bg, d = F.court_bg(header_h=600)
    else:
        from PIL import ImageEnhance
        bg, d = F.field_bg(header_h=600)
        bg = ImageEnhance.Brightness(bg.convert("RGB")).enhance(.45).convert("RGBA"); d = ImageDraw.Draw(bg)
        d.rectangle((0, 0, W, 600), fill=(8, 10, 12, 255)); d.rectangle((0, 592, W, 600), fill=(200, 24, 36, 255))
    CX, CY = (AR[0] + AR[2]) / 2, (AR[1] + AR[3]) / 2; RAD = min(AR[2] - AR[0], AR[3] - AR[1]) / 2
    d.ellipse((CX - RAD, CY - RAD, CX + RAD, CY + RAD), fill=(14, 16, 22, 240)); d.ellipse((CX - RAD - 6, CY - RAD - 6, CX + RAD + 6, CY + RAD + 6), outline=(235, 235, 240, 255), width=6)
    text(d, (W // 2, 175), cfg["title"], fit_text(cfg["title"], 960, 72), hexc("#FFD43B"), stroke=8, sfill=(0, 0, 0, 255))
    if N == 2:
        faces = [make_ball(q, 58) for q in pl]
        rd.versus_line(d, 272, pl[0]["name"], pl[1]["name"], rd.lighten(hexc(pl[0]["color"]), .2), rd.lighten(hexc(pl[1]["color"]), .2), maxw=940, faces=faces, canvas=bg)
        text(d, (W // 2, 352), cfg["rules"], fit_text(cfg["rules"], 960, 40), (255, 255, 255, 255), stroke=6, sfill=(0, 0, 0, 255))
    else:
        text(d, (W // 2, 250), cfg["rules"], fit_text(cfg["rules"], 960, 38), (255, 255, 255, 255), stroke=6, sfill=(0, 0, 0, 255))
    bg_s = to_surface(bg)
    balls = [to_surface(make_ball(q, BR)) for q in pl]
    minis = [to_surface(make_ball(q, 44)) for q in pl]
    big = to_surface(make_ball(pl[win], 210))
    cache = {}

    def label(s, size, col=(255, 255, 255, 255), w=400):
        key = (s, size, col)
        if key not in cache:
            im = Image.new("RGBA", (w, int(size * 1.8)), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
            text(dd, (w // 2, int(size * .9)), s, size, col, stroke=6, sfill=(0, 0, 0, 255))
            cache[key] = to_surface(im)
        return cache[key]

    def win_surface(k):
        im = Image.new("RGBA", (W, 260), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
        F.win_banner(dd, k, 0, pl[win], cfg["end_line"], y=130)
        return to_surface(im)
    win_s = [win_surface(k) for k in range(9)]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-t", str(TOT / FPS), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
    cr.set_antialias(cairo.ANTIALIAS_BEST)
    rng = random.Random(7); parts = []; pops = []; flash = np.zeros(N); callouts = []; ei = 0
    trail = [[] for _ in range(N)]
    for f in range(TOT):
        fs = min(f, end)
        P, ANG, HP, AL, LL = frames[fs]
        while ei < len(events) and events[ei][0] == f:
            e = events[ei]; ei += 1
            if e[1] == "hit":
                flash[e[3]] = 12
                pops.append([e[4][0], e[4][1] - BR - 20, f"-{cfg['dmg']}", 40])
                for _ in range(18):
                    a = rng.uniform(0, 6.283); s = rng.uniform(2, 8)
                    parts.append([e[4][0], e[4][1], math.cos(a) * s, math.sin(a) * s, rng.randint(12, 24), (1, .3, .25)])
            elif e[1] == "wall":
                pass
            elif e[1] == "clash":
                for _ in range(14):
                    a = rng.uniform(0, 6.283); s = rng.uniform(2, 7)
                    parts.append([e[4][0], e[4][1], math.cos(a) * s, math.sin(a) * s, rng.randint(8, 16), (1, .9, .5)])
            else:
                callouts.append([pl[e[2]]["name"] + " IS OUT", e[2], 75])
                for _ in range(80):
                    a = rng.uniform(0, 6.283); s = rng.uniform(2, 11)
                    parts.append([e[4][0], e[4][1], math.cos(a) * s, math.sin(a) * s, rng.randint(25, 50), cols[e[2]]])
        cr.set_source_surface(bg_s[0], 0, 0); cr.paint()
        # sword glow trails
        for i in range(N):
            if not AL[i] or f >= end: trail[i] = []; continue
            u = np.array([math.cos(ANG[i]), math.sin(ANG[i])]); trail[i].append(P[i] + u * (BR + LL[i]))
            trail[i] = trail[i][-8:]
            for k in range(1, len(trail[i])):
                cr.set_source_rgba(*cols[i], .5 * k / len(trail[i])); cr.set_line_width(6 * k / len(trail[i]))
                cr.move_to(*trail[i][k - 1]); cr.line_to(*trail[i][k]); cr.stroke()
        for i in range(N):
            if not AL[i]: continue
            if f >= end and i != win: continue
            draw_sword(cr, P[i], ANG[i], BR, LL[i], cols[i])
            cr.set_source_surface(balls[i][0], P[i][0] - BR, P[i][1] - BR); cr.paint()
            if flash[i] > 0:
                cr.set_source_rgba(1, .15, .1, flash[i] / 12 * .55); cr.arc(P[i][0], P[i][1], BR, 0, 6.283); cr.fill()
            if f < end:
                hl = label(str(int(HP[i])), 38, (255, 255, 255, 255), w=160)[0]
                cr.set_source_rgba(0, 0, 0, .75); cr.arc(P[i][0], P[i][1] + BR + 2, 26, 0, 6.283); cr.fill()
                cr.set_source_surface(hl, P[i][0] - 80, P[i][1] + BR + 2 - 34); cr.paint()
        flash = np.maximum(0, flash - 1)
        keep = []
        for q in parts:
            q[0] += q[2]; q[1] += q[3]; q[2] *= .95; q[3] *= .95; q[4] -= 1
            if q[4] > 0:
                cr.set_source_rgba(*q[5], min(1, q[4] / 12)); cr.arc(q[0], q[1], 3, 0, 6.283); cr.fill(); keep.append(q)
        parts = keep
        keep = []
        for q in pops:
            q[1] -= 1.2; q[3] -= 1
            if q[3] > 0:
                s_ = label(q[2], 40, (255, 70, 60, 255), w=200)[0]; cr.set_source_surface(s_, q[0] - 100, q[1] - 36); cr.paint_with_alpha(min(1, q[3] / 15)); keep.append(q)
        pops = keep
        # HUD
        if N == 2:
            for i in range(2):
                x0 = 60 if i == 0 else 560; y0 = 410
                cr.set_source_rgb(.04, .05, .07); cr.rectangle(x0, y0, 460, 56); cr.fill()
                cr.set_source_rgb(*cols[i]); cr.rectangle(x0 if i == 0 else x0 + 460 * (1 - HP[i] / 100), y0, 460 * HP[i] / 100, 56); cr.fill()
                cr.set_source_rgb(1, 1, 1); cr.set_line_width(3); cr.rectangle(x0, y0, 460, 56); cr.stroke()
                s_ = label(f"{int(HP[i])} HP", 40, w=300)[0]; cr.set_source_surface(s_, x0 + 80, y0 - 8); cr.paint()
                if cfg.get("grow"):
                    hits_ = round((LL[i] - cfg["sword"]) / cfg["grow"])
                    s_ = label(f"HITS LANDED: {hits_}", 32, (255, 212, 59, 255), w=460)[0]; cr.set_source_surface(s_, x0, y0 + 60); cr.paint()
        else:
            per = (N + 1) // 2; gap = 980 / per; HMAX = max(q.get("hp", 100) for q in pl)
            for i in range(N):
                row, col = divmod(i, per); cx = 50 + gap * col + gap / 2; y0 = 285 + row * 128
                cr.set_source_surface(minis[i][0], cx - 44, y0); cr.paint_with_alpha(1 if AL[i] else .3)
                bw = gap - 22
                cr.set_source_rgb(.04, .05, .07); cr.rectangle(cx - bw / 2, y0 + 94, bw, 16); cr.fill()
                cr.set_source_rgb(*cols[i]); cr.rectangle(cx - bw / 2, y0 + 94, bw * HP[i] / HMAX, 16); cr.fill()
                cr.set_source_rgb(1, 1, 1); cr.set_line_width(2); cr.rectangle(cx - bw / 2, y0 + 94, bw, 16); cr.stroke()
                if not AL[i]:
                    cr.set_source_rgb(1, .2, .2); cr.set_line_width(7)
                    cr.move_to(cx - 28, y0 + 16); cr.line_to(cx + 28, y0 + 72); cr.move_to(cx + 28, y0 + 16); cr.line_to(cx - 28, y0 + 72); cr.stroke()
            s_ = label(f"TEAMS LEFT: {int(AL.sum())}", 40, (255, 212, 59, 255), w=600)[0]; cr.set_source_surface(s_, W / 2 - 300, 535); cr.paint()
        keep = []
        for co in callouts:
            co[2] -= 1
            if co[2] > 0 and f < end:
                s_ = label(co[0], 64, tuple(int(c * 255) for c in rd.lighten(hexc(pl[co[1]]["color"]), .3)[:3]) + (255,), w=1000)[0]
                cr.set_source_surface(s_, W / 2 - 500, AR[1] + 30); cr.paint_with_alpha(min(1, co[2] / 15)); keep.append(co)
        callouts = keep
        if f >= end:
            k = f - end; sc = min(1.0, k / 16); sc = sc * (1.15 - .15 * sc)
            cx, cy = (AR[0] + AR[2]) / 2, (AR[1] + AR[3]) / 2
            if sc > 0:
                cr.save(); cr.translate(cx, cy); cr.scale(sc, sc); cr.set_source_surface(big[0], -210, -210); cr.paint(); cr.restore()
            cr.set_source_rgb(8 / 255, 10 / 255, 12 / 255); cr.rectangle(0, 400, W, 190); cr.fill()
            cr.set_source_surface(win_s[min(8, k // 2)][0], 0, 365); cr.paint()
        surf.flush(); ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait()
    import os; os.remove(wav)
    print(dict(seed=found, end=round(end / FPS, 1), total=round(TOT / FPS, 1), winner=pl[win]["name"],
               outs=[pl[e[2]]["name"] + f"@{e[0] / FPS:.0f}" for e in events if e[1] == "out"]))


if __name__ == "__main__":
    main(__import__('teamcolors').load(sys.argv[1]), sys.argv[2])
