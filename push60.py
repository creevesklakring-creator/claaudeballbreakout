"""FOOTBALL PUSH, 60fps cairo. A football sits on the 50. Every time a ball touches it (any side, one touch = one push), it moves
20 yards toward the toucher's rival end zone (Dec 26). Reach the end zone = touchdown (7), back to midfield. Most points at 0:00 wins.
Rule is applied to every touch, same for both sides. Equal constant speed. Winner comes from picking a seed only.
Usage: python3 push60.py config.json out.mp4
"""
import json, math, random, subprocess, sys, os
import numpy as np
import cairo
from PIL import Image, ImageDraw, ImageEnhance
import formats as F
import songs as SG
import render_duel as rd
from render_duel import make_ball, hexc, text, fit_text
from turf60 import to_surface

W, H, FPS = 1080, 1920, 60
AR = (60, 640, 1020, 1710)
EZ = 95                                   # end zone depth
MID = (AR[1] + AR[3]) / 2
YD = (AR[3] - AR[1] - 2 * EZ) / 100.0     # drawn yard lines and pushes use the same scale; touchdown = football reaches the goal line
FA, FB = 112, 66                          # football half width / half height (same ellipse is drawn and collided)
CEL = 84
_a = np.linspace(0, 2 * np.pi, 180, endpoint=False)
RIM = np.stack([FA * np.cos(_a), FB * np.sin(_a)], 1)


def sim(cfg, seed, record=False):
    rng = np.random.default_rng(seed)
    R, SP, END = cfg["ball_r"], cfg["speed"], int(cfg["play_sec"] * FPS)
    step = cfg.get("yards", 20) * YD; FV = cfg.get("football_speed", 24.0)   # Dec 26: 20 yards a push (one clean touch each), so scores vary

    def kickoff():
        p = np.array([[AR[0] + 200., AR[3] - 230.], [AR[2] - 200., AR[1] + 230.]]) + rng.uniform(-60, 60, (2, 2))
        while True:
            th = rng.uniform(0, 2 * np.pi, 2)
            if all(.3 < abs(math.sin(t)) < .95 for t in th): break
        return p, np.stack([np.cos(th), np.sin(th)], 1) * SP
    p, v = kickoff(); fy = ty = MID
    score = [0, 0]; T = []; ev = []; tds = []; f = 0
    cel = 0; who = None
    queue = []; slides = []     # Dec 26 pm: pushes play one after another, each a full 20-yard slide (two hits at once no longer cancel or merge)
    touching = [False, False]   # Dec 26: one push per touch (comment: 'moved the Titans 30 yards from one hit')
    while f < END:
        if cel:
            cel -= 1
            T.append((p.copy(), fy, tuple(score), f, who, CEL - cel))
            if cel == 0:
                p, v = kickoff(); fy = ty = MID; who = None; touching = [False, False]; queue = []
            continue
        for _ in range(3):
            p += v / 3
            fvy = 0.
            if abs(ty - fy) <= 1e-6 and queue:
                d_ = queue.pop(0); ty = fy + d_; slides.append([len(T), d_, fy])
            if abs(ty - fy) > 1e-6:
                mv = np.clip(ty - fy, -FV / 3, FV / 3); fy += mv; fvy = mv * 3
            for i in range(2):
                for ax, lo, hi in ((0, AR[0], AR[2]), (1, AR[1], AR[3])):
                    if p[i][ax] - R < lo:
                        p[i][ax] = lo + R
                        if v[i][ax] < 0: v[i][ax] *= -1; ev.append((len(T), "wall", i))
                    if p[i][ax] + R > hi:
                        p[i][ax] = hi - R
                        if v[i][ax] > 0: v[i][ax] *= -1; ev.append((len(T), "wall", i))
                rim = RIM + (W / 2, fy); dv = p[i] - rim; dd = np.hypot(dv[:, 0], dv[:, 1]); k = int(np.argmin(dd))
                inside = ((p[i][0] - W / 2) / FA) ** 2 + ((p[i][1] - fy) / FB) ** 2 < 1
                if dd[k] < R or inside:
                    n = dv[k] / (dd[k] + 1e-9) * (-1 if inside else 1)
                    p[i] = rim[k] + n * R
                    rel = (v[i] - (0, fvy)) @ n
                    if rel < 0:
                        # the ball bounces every time (nothing passes through), but only a NEW touch by a ball that is
                        # itself moving into the football pushes it. A sliding football running into a ball, or a ball
                        # still in contact from its last push, used to chain 2 to 3 pushes into one visible hit.
                        # Dec 26: it only counts when the ball is heading toward the RIVAL end zone as it hits (Titans up,
                        # Raiders down). A ball hitting from the wrong side, or pinned between the football and the back
                        # wall, just bounces off. The rule line on screen says exactly this.
                        # Dec 26 (Carter, after Saquon vs CMC: "not every bounce worked"): EVERY new touch pushes, from any side,
                        # always 10 yards toward the toucher's rival end zone. Only a ball still in contact from the same touch
                        # (pinned, sliding along the football) does not push again: one touch = one push, never a chain.
                        new_touch = not touching[i]
                        nv = v[i] - 2 * rel * n; v[i] = nv / np.linalg.norm(nv) * SP
                        if new_touch:
                            queue.append(-step if i == 0 else step)
                            ev.append((len(T), "push", i))
                        else:
                            ev.append((len(T), "clash", -1))
                    elif not touching[i]:   # contact with no approach speed (the football slid into a resting contact): still a touch
                        queue.append(-step if i == 0 else step); ev.append((len(T), "push", i))
                    touching[i] = True
                elif dd[k] > R + 10:   # a scramble (knocked straight back in by the other ball, pinned) is one touch
                    touching[i] = False
            dv = p[1] - p[0]; d = np.linalg.norm(dv)
            if d < 2 * R:
                n = dv / d; ov = 2 * R - d
                p[0] -= n * ov / 2; p[1] += n * ov / 2
                u = (v[1] - v[0]) @ n
                if u < 0:
                    v[0] += u * n; v[1] -= u * n; ev.append((len(T), "clash", -1))
                    v = v / np.linalg.norm(v, axis=1, keepdims=True) * SP
        f += 1
        lim = 50 * YD - 1
        if abs(fy - MID) >= lim:
            who = 0 if fy < MID else 1
            score[who] += 7; tds.append((f, who)); cel = CEL; ev.append((len(T), "td", who))
        T.append((p.copy(), fy, tuple(score), f, None, 0))
    sim.slides = slides
    return T, ev, tds, score


def main(cfg, out):
    if cfg.get("rule1", "").startswith(("TOUCH THE FOOTBALL", "HIT THE FOOTBALL")):   # Dec 26 rule (see sim): spell out the direction
        cfg["rule1"] = f"TOUCH THE FOOTBALL = PUSH IT {cfg.get("yards", 20)} YARDS TOWARD THEIR END ZONE"
    S = [cfg["left"], cfg["right"]]; any_ = cfg["winner"] == "any"; win = 0 if cfg["winner"] == "left" else 1  # "any" = first fair seeded run decides
    # CHOKE (Carter, Dec 23): "choke": "left"/"right" = that side leads at the half and the 3/4 mark, then loses. Seed choice only. Rare (~1 in 200 seeds): tries 6000.
    ch = cfg.get("choke")
    if ch: any_ = False; win = 1 if ch == "left" else 0
    END = int(cfg["play_sec"] * FPS); best = None
    import story
    mode = story.story_mode(cfg); target = story.push_target(cfg, mode)
    print(dict(story=mode, target_tds=target), flush=True)
    fallback = None
    for seed in range(cfg["seed"], cfg["seed"] + cfg.get("tries", 6000 if cfg.get("choke") else 4000)):
        T, ev, tds, sc = sim(cfg, seed)
        dur = len(T) / FPS + 6
        if cfg.get("debug"):
            print(seed, sc, tds, len([e for e in ev if e[1] == "push"]), round(dur, 1), flush=True)
        if any_: win = 0 if sc[0] > sc[1] else 1
        if not 72 <= dur <= 89: continue
        if ch:
            if not (0 < sc[win] - sc[1 - win] <= 14) or not cfg.get('min_td', 5) <= len(tds) <= 8: continue
        elif (sc[win] // 7, sc[1 - win] // 7) not in story.PUSH_SCORES or sc[win] <= sc[1 - win]: continue   # Dec 26: varied final scores
        if tds[0][0] > 16 * FPS or tds[-1][0] < END * .7: continue
        s = [0, 0]; trail = False
        for _, w_ in tds:
            s[w_] += 1; trail |= s[1 - win] > s[win]
        if not ch:   # Dec 26: the team that scores first must not always lose (see story.py)
            trail = {"comeback": trail, "front": tds[0][1] == win, "free": True}[mode]
        if ch:  # choke side ahead at the half-way and 3/4 marks of the clock, then loses
            def at(fr):
                s_ = [0, 0]
                for f_, w_ in tds:
                    if f_ <= fr: s_[w_] += 7
                return s_
            a, b = at(int(.5 * END)), at(int(.75 * END))
            trail = a[1 - win] > a[win] and b[1 - win] > b[win]
        if trail:
            if ch or (sc[win] // 7, sc[1 - win] // 7) == target: best = seed; break
            if fallback is None and (sc[win] // 7, sc[1 - win] // 7) != (2, 1) and [sc[win] // 7, sc[1 - win] // 7] not in cfg.get('avoid_tds', []): fallback = seed   # Dec 28: avoid_tds keeps a fallback off scores already used that week
    best = best if best is not None else fallback
    if best is None: print("found None"); return
    T, ev, tds, sc = sim(cfg, best)
    R = cfg["ball_r"]; N = len(T); OUT = 6 * FPS; TOT = N + OUT
    cols = [rd.lighten(hexc(s["color"]), .08) for s in S]; pc = [tuple(c / 255 for c in cc[:3]) for cc in cols]
    snd = []; nk = 0
    for fr, k, i in ev:
        if k == "wall": snd.append((fr // 2, SG.note(cfg.get("song", "sfx_tap"), nk, 1), .45)); nk += 1
        if k == "push": snd.append((fr // 2, "hit", .9))
        if k == "clash": snd.append((fr // 2, "clack", .7))
        if k == "td": snd += [(fr // 2, "boom", .8), (fr // 2, "cheer", .6)]
    snd += [(N // 2, "jingle", .9), (N // 2 + 6, "cheer", .6)]
    wav = out.replace(".mp4", ".wav"); F.write_audio(wav, snd, dur=TOT / FPS)
    bg, d = F.field_bg(header_h=600)
    bg = ImageEnhance.Brightness(bg.convert("RGB")).enhance(.4).convert("RGBA"); d = ImageDraw.Draw(bg)
    d.rectangle((0, 0, W, 600), fill=(8, 10, 12, 255)); d.rectangle((0, 592, W, 600), fill=(200, 24, 36, 255))
    text(d, (W // 2, 222), cfg["title"], fit_text(cfg["title"], 840, 58), hexc("#FFD43B"), stroke=8, sfill=(0, 0, 0, 255))
    rd.versus_line(d, 300, S[0]["name"], S[1]["name"], cols[0], cols[1], maxw=840, faces=[make_ball(s, 60) for s in S], canvas=bg)
    for y, r_ in ((370, cfg["rule1"]), (412, cfg["rule2"])):
        text(d, (W // 2, y), r_, fit_text(r_, 840, 34), (255, 255, 255, 255), stroke=6, sfill=(0, 0, 0, 255))
    d.rectangle((AR[0], AR[1], AR[2], AR[3]), fill=(30, 92, 38, 255))
    for k in range(11):
        y = AR[1] + EZ + k * (AR[3] - AR[1] - 2 * EZ) / 10
        if k % 2 == 0 and k < 10: d.rectangle((AR[0], y, AR[2], y + (AR[3] - AR[1] - 2 * EZ) / 10), fill=(36, 106, 44, 255))
    for k in range(11):
        y = AR[1] + EZ + k * (AR[3] - AR[1] - 2 * EZ) / 10
        d.line((AR[0], y, AR[2], y), fill=(225, 235, 225, 255), width=6 if k in (0, 5, 10) else 3)
        n_ = [0, 10, 20, 30, 40, 50, 40, 30, 20, 10, 0][k]
        if n_:
            for x in (AR[0] + 50, AR[2] - 50): text(d, (x, y), str(n_), 34, (225, 235, 225, 255), stroke=4, sfill=(20, 60, 26, 255))
    for (y0, y1), s, c, a in (((AR[1], AR[1] + EZ), S[1], cols[1], 0), ((AR[3] - EZ, AR[3]), S[0], cols[0], 1)):
        dk = tuple(int(q * .5) for q in c[:3]) + (255,)
        d.rectangle((AR[0], y0, AR[2], y1), fill=dk)
        text(d, (W // 2, (y0 + y1) // 2), s["name"] + " END ZONE", 50, (255, 255, 255, 255), stroke=6, sfill=(0, 0, 0, 255))
    d.rectangle((AR[0] - 8, AR[1] - 8, AR[2] + 8, AR[3] + 8), outline=(235, 235, 240, 255), width=8)
    bg_s = to_surface(bg)
    q = 3; fo = Image.new("RGBA", (2 * FA * q, 2 * FB * q), (0, 0, 0, 0)); fd = ImageDraw.Draw(fo)
    fd.ellipse((0, 0, 2 * FA * q - 1, 2 * FB * q - 1), fill=(126, 66, 30, 255), outline=(20, 10, 5, 255), width=5 * q)
    cx, cy = FA * q, FB * q
    for x in (-74, 74): fd.rectangle((cx + x * q - 6 * q, cy - 42 * q, cx + x * q + 6 * q, cy + 42 * q), fill=(245, 245, 240, 255))
    fd.rectangle((cx - 44 * q, cy - 4 * q, cx + 44 * q, cy + 4 * q), fill=(245, 245, 240, 255))
    for x in range(-36, 37, 18): fd.rectangle((cx + (x - 3) * q, cy - 17 * q, cx + (x + 3) * q, cy + 17 * q), fill=(245, 245, 240, 255))
    ball_s = to_surface(fo.resize((2 * FA, 2 * FB), Image.LANCZOS))
    balls = [to_surface(make_ball(s, R)) for s in S]; big = to_surface(make_ball(S[win], 210)); cache = {}

    def lab(s, size, col, w=900):
        key = (s, size, col)
        if key not in cache:
            im = Image.new("RGBA", (w, int(size * 1.8)), (0, 0, 0, 0))
            text(ImageDraw.Draw(im), (w // 2, int(size * .9)), s, size, col, stroke=7, sfill=(0, 0, 0, 255)); cache[key] = to_surface(im)
        return cache[key][0]

    def put(s, x, y, size, col, al=1):
        cr.set_source_surface(lab(s, size, col), x - 450, y - size * .9); cr.paint_with_alpha(al)
    wins = []
    for k in range(9):
        im = Image.new("RGBA", (W, 260), (0, 0, 0, 0)); F.win_banner(ImageDraw.Draw(im), k, 0, S[win], cfg["end_line"], y=130); wins.append(to_surface(im))
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(TOT / FPS),
                           "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
    pops = []; parts = []; rng = random.Random(5); E = {}
    for e in ev: E.setdefault(e[0], []).append(e)
    W_ = (255, 255, 255, 255); G_ = (255, 212, 59, 255)

    def burst(x, y, c, n):
        for _ in range(n):
            a = rng.uniform(0, 6.283); s = rng.uniform(4, 19)
            parts.append([x, y, math.cos(a) * s, math.sin(a) * s - 4, rng.randint(25, 55), rng.choice([c, (1, .83, .23), (1, 1, 1)])])
    for g in range(TOT):
        P, fy, sc, pf, who, ck = T[min(g, N - 1)]; fin = g >= N
        cr.set_source_surface(bg_s[0], 0, 0); cr.paint()
        cr.set_source_rgb(1, .83, .23); cr.rectangle(AR[0], fy - 3, AR[2] - AR[0], 6); cr.fill()
        for e in E.get(g, []):
            if e[1] == "push": pops.append([W / 2, fy - 100, 0, e[2]])
            if e[1] == "td": burst(W / 2, fy, pc[e[2]], 90)
        cr.set_source_surface(ball_s[0], W / 2 - FA, fy - FB); cr.paint()
        for i in range(2):
            cr.set_source_surface(balls[i][0], P[i][0] - R, P[i][1] - R); cr.paint_with_alpha(1 if not fin or i == win else max(0, 1 - (g - N) / 20))
        for o in pops:
            o[2] += 1; put(f"{S[o[3]]['name']} +{cfg.get("yards", 20)}", o[0], max(AR[1] + 40, o[1] - o[2]), 46, cols[o[3]], max(0, 1 - o[2] / 45))
        pops = [o for o in pops if o[2] < 45]
        if not fin:
            put(str(sc[0]), 220, 510, 110, cols[0]); put(str(sc[1]), 860, 510, 110, cols[1])
            s_ = math.ceil((END - pf) / FPS); put(f"{s_ // 60}:{s_ % 60:02d}", W / 2, 510, 72, G_)
        if who is not None and not fin: put(f"{S[who]['name']} TOUCHDOWN!", W / 2, MID, int(fit_text(f"{S[who]['name']} TOUCHDOWN!", 820, 84) * (1 + max(0, 8 - ck) * .04)), cols[who])
        if fin:
            k = g - N; z = min(1, k / 16); z *= 1.15 - .15 * z
            if z > 0:
                cr.save(); cr.translate(W / 2, MID); cr.scale(z, z); cr.set_source_surface(big[0], -210, -210); cr.paint(); cr.restore()
            put(f"{sc[0]} - {sc[1]}", W / 2, MID + 300, 110, G_)
            if k == 0: burst(W / 2, MID, pc[win], 160)
            cr.set_source_surface(wins[min(8, k // 2)][0], 0, 385); cr.paint()
        keep = []
        for o in parts:
            o[0] += o[2]; o[1] += o[3]; o[3] += .45; o[4] -= 1
            if o[4] > 0: cr.set_source_rgba(*o[5], min(1, o[4] / 15)); cr.rectangle(o[0] - 4, o[1] - 4, 8, 8); cr.fill(); keep.append(o)
        parts = keep; surf.flush(); ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait(); os.remove(wav)
    print(dict(seed=best, total=round(TOT / FPS, 1), final=sc, tds=tds, pushes=sum(e[1] == "push" for e in ev)))


if __name__ == "__main__":
    main(__import__('teamcolors').load(sys.argv[1]), sys.argv[2])
