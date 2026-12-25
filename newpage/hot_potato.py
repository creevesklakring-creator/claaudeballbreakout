"""HOT POTATO v2 (Physics Pop Clash, Dec 21; rebuilt after Carter: "make it satisfying, make sense, look good").
Rule on screen: TOUCH SOMEONE = THE BOMB JUMPS TO THEM | HOLDING IT AT 0 = OUT
- The holder's ball glows and a fuse ring around it burns down; the bomb itself sits on top of the holder.
- Touch another ball = the bomb flies over to them (no instant pass-backs, shown on screen).
- 0 = explosion: flash, shockwave, shake, the ball shatters. Then a NEW bomb drops in the middle and rolls; the first ball it touches holds it.
Everyone moves at the same speed; winner comes only from the seed. Usage: python3 newpage/hot_potato.py config.json out.mp4
"""
import sys, os, json, math, numpy as np, cairo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import ppc, kit
from kit import Vid, new, text, W, H, FPS
CX, CY, RA = 540, 1080, 480
kit.S["fizz"] = kit.noise(.16, .08, 2) * .35
kit.S["beep"] = kit.tone(1760, .05, .09) * .7
kit.S["fwip"] = kit.sweep(500, 1400, .18, .07) * .6
kit.S["crack"] = kit.add(kit.noise(.5, .12, 1) * 1.2, kit.sweep(90, 30, 1.0, .35) * 1.3)
KEEP = []
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def sbb_fonts():   # Sports Ball Breakout look uses Lilita One like every other SBB renderer (cairo needs it installed)
    import shutil, subprocess
    d = os.path.expanduser("~/.local/share/fonts"); os.makedirs(d, exist_ok=True)
    if not os.path.exists(os.path.join(d, "LilitaOne.ttf")):
        shutil.copy(os.path.join(ROOT, "fonts", "LilitaOne.ttf"), d); subprocess.run(["fc-cache", "-f", d], check=False)
def surf(im):
    a = np.array(im.convert("RGBA")).astype(np.uint16); al = a[..., 3:]
    b = np.concatenate([a[..., 2::-1] * al // 255, al], 2).astype(np.uint8).copy(order="C"); KEEP.append(b)
    return cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, im.width, im.height)
def sim(cfg, seed):
    rng = np.random.default_rng(seed); N = len(cfg["players"]); R = cfg.get("ball_r", 64 if N > 8 else 80 if N > 5 else 100); SP = cfg.get("speed", 9.5)
    ang = np.linspace(0, 2 * np.pi, N, endpoint=False) + rng.uniform(0, 1)
    p = np.stack([np.cos(ang), np.sin(ang)], 1) * (RA - R - 40) + (CX, CY); th = rng.uniform(0, 2 * np.pi, N)
    v = np.stack([np.cos(th), np.sin(th)], 1) * SP
    fuse = cfg.get("fuse", 64.0 / (N - 1)) * FPS
    al = np.ones(N, bool); hold = -1; last = -1; t = fuse
    # EVERY new touch with the holder passes the bomb (default). Optional "passback_sec" blocks pass-backs for that long and shows it on screen (Carter, Dec 24: with 2 left, the old rule blocked the
    # pass-back FOREVER, so Lamar was touched 7 times and the bomb never moved). "blocked" logs every touch that did not pass.
    PB = int(cfg.get("passback_sec", 0) * FPS); pf = -10 ** 9
    bp = np.array([CX, CY], float); a0 = rng.uniform(0, 2 * np.pi); bv = np.array([math.cos(a0), math.sin(a0)]) * SP; BR = 34
    F, ev, touch, f = [], [], set(), 0
    while al.sum() > 1 and f < 130 * FPS:
        for _ in range(3):
            p += v / 3 * al[:, None]
            if hold < 0: bp += bv / 3
            for i in np.where(al)[0]:
                d = p[i] - (CX, CY); r = np.hypot(*d)
                if r > RA - R:
                    n = d / r; u = v[i] @ n
                    if u > 0: v[i] -= 2 * u * n; ev.append((f, "wall", i))
                    p[i] = (CX, CY) + n * (RA - R)
            if hold < 0:
                d = bp - (CX, CY); r = np.hypot(*d)
                if r > RA - BR:
                    n = d / r; u = bv @ n
                    if u > 0: bv -= 2 * u * n
                    bp = (CX, CY) + n * (RA - BR)
                for i in np.where(al)[0]:
                    if np.hypot(*(p[i] - bp)) < R + BR: hold = i; last = -1; pf = -10 ** 9; t = fuse; ev.append((f, "grab", i)); break
            now = set(); I = np.where(al)[0]
            for a in range(len(I)):
                for b in range(a + 1, len(I)):
                    i, j = I[a], I[b]; q = p[j] - p[i]; h = np.hypot(*q)
                    if h < 2 * R:
                        now.add((i, j)); n = q / h; p[i] -= n * (2 * R - h) / 2; p[j] += n * (2 * R - h) / 2
                        u = (v[j] - v[i]) @ n
                        if u < 0: v[i] += u * n; v[j] -= u * n; ev.append((f, "hit", i))
                        if (i, j) not in touch and hold in (i, j):
                            o = j if hold == i else i
                            if o != last or f - pf >= PB: last, hold = hold, o; pf = f; ev.append((f, "pass", o, last))
                            else: ev.append((f, "blocked", o))
            touch = now; v = v / np.linalg.norm(v, axis=1, keepdims=True) * SP
        if hold >= 0:
            t -= 1
            if t <= 0:
                al[hold] = False; ev.append((f, "boom", hold, tuple(p[hold]))); bp = np.array([CX, CY], float)
                a0 = rng.uniform(0, 2 * np.pi); bv = np.array([math.cos(a0), math.sin(a0)]) * SP; hold = -1; last = -1; pf = -10 ** 9; t = fuse
        F.append((p.copy(), al.copy(), hold, t / FPS, bp.copy(), R)); f += 1
    return F, ev, int(np.where(al)[0][0]), fuse / FPS
def main(cfg, out):
    for s in range(cfg.get("seed", 1), cfg.get("seed", 1) + cfg.get("tries", 400)):
        F, ev, win, FU = sim(cfg, s)
        passes = sum(1 for e in ev if e[1] == "pass"); n = len(cfg["players"])
        nm = cfg["players"][win]["name"]
        if cfg.get("want_winner") and nm != cfg["want_winner"]: continue   # Carter's pick: only seed choice, physics unchanged
        if nm in cfg.get("not_winner", []): continue
        if 68 <= len(F) / FPS <= 84 and passes >= 5 * n: break
    PB = int(cfg.get("passback_sec", 0) * FPS); lastpass = {}
    for e in ev:
        if e[1] == "pass": lastpass = {"f": e[0]}
        if e[1] == "blocked": assert e[0] - lastpass.get("f", -10 ** 9) < PB, "a touch on the bomb holder did not pass the bomb"
    print("seed", s, "winner", cfg["players"][win]["name"], round(len(F) / FPS + 5, 1), "passes", passes, "blocked", sum(e[1] == "blocked" for e in ev))
    pl = cfg["players"]; R = F[0][5]; OUT = 5 * FPS
    # STYLE (Carter, Dec 23): on Sports Ball Breakout set "style": "sbb" (+ "bg": "court" or "field") so the font and colors
    # match the other SBB videos: Lilita One, gold #FFD43B title, white rules, dark header with red line, court/field floor.
    sbb = cfg.get("style") == "sbb"
    FT = "Anton"; TITLE = (1, .31, .85); ACC = (.24, .91, 1); WINC = TITLE; ENDC = ACC; SUB = (.6, .62, .75)
    if sbb:
        sbb_fonts(); import render_duel as rd; rd.FONT = os.path.join(ROOT, "fonts", "LilitaOne.ttf")
        FT = "Lilita One"; TITLE = (1, .831, .231); ACC = (.92, .92, .94); WINC = TITLE; ENDC = (1, 1, 1); SUB = (.78, .78, .8)
        sys.path.insert(0, ROOT); import formats as FM
        from PIL import ImageEnhance, Image as PI, ImageDraw as PD
        if cfg.get("bg", "court") == "field": bgi, _ = FM.field_bg(header_h=560)
        else: bgi, _ = FM.court_bg(header_h=560)
        bgi = bgi.convert("RGBA"); dk = PD.Draw(bgi)
        floor = ImageEnhance.Brightness(bgi.convert("RGB")).enhance(.45).convert("RGBA"); bgi = floor
        dk = PD.Draw(bgi); dk.rectangle((0, 0, W, 560), fill=(8, 10, 12, 255)); dk.rectangle((0, 552, W, 560), fill=(200, 24, 36, 255))
        BGS = surf(bgi)
    balls = [surf(ppc.make_ball(q, R)) for q in pl]; big = surf(ppc.make_ball(pl[win], 230)); mini = [surf(ppc.make_ball(q, 36)) for q in pl]
    cols = [kit.rgb(q["color"]) for q in pl]
    booms = [e for e in ev if e[1] == "boom"]; passes = [e for e in ev if e[1] == "pass"]
    rng = np.random.default_rng(7); parts = []
    snd = []
    for e in ev:
        tt = e[0] / FPS
        if e[1] == "wall": snd.append((tt, "tock", .12))
        if e[1] == "hit": snd.append((tt, "pop", .25))
        if e[1] in ("pass", "grab"): snd += [(tt, "fwip", .8), (tt, "n%d" % (len(snd) % 10 + 4), .35)]
        if e[1] == "boom": snd += [(tt, "crack", 1.3), (tt, "boom", 1.1), (tt + .08, "wil", .55)]
    for f, fr in enumerate(F):
        if fr[2] >= 0:
            if f % 8 == 0: snd.append((f / FPS, "fizz", .5))
            tl = fr[3]; per = 1.0 if tl > 3 else .5 if tl > 1.5 else .25
            if (round(tl * FPS) % max(1, int(per * FPS))) == 0 and tl <= 5: snd.append((f / FPS, "beep", .5 + (5 - tl) * .1))
    snd += [(len(F) / FPS, "good", 1), (len(F) / FPS, "big", .9)]
    v = Vid(out)
    for f in range(len(F) + OUT):
        P, al, hold, tl, bp, _ = F[min(f, len(F) - 1)]; done = f >= len(F)
        sh = [(f - b[0]) for b in booms if 0 <= f - b[0] < 12]; shake = (12 - sh[0]) * 1.6 if sh else 0
        dx, dy = (rng.uniform(-shake, shake), rng.uniform(-shake, shake)) if shake else (0, 0)
        sf, c = new()
        if sbb: c.set_source_surface(BGS, 0, 0); c.paint()
        else: g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, .086, .04, .17); g.add_color_stop_rgb(1, .02, .015, .06); c.set_source(g); c.paint()
        danger = hold >= 0 and tl < 3 and not done
        if danger: c.set_source_rgba(1, .1, .15, .10 + .10 * math.sin(f * .9)); c.paint()
        text(c, W / 2, 215, cfg["title"], 60 if sbb else 66, TITLE, maxw=840 if sbb else 900, font=FT, stroke=8 if sbb else 5)
        text(c, W / 2, 285, "TOUCH SOMEONE = THE BOMB JUMPS TO THEM  |  HOLD IT AT 0 = OUT", 30, (1, 1, 1) if sbb else (.92, .92, 1), maxw=840 if sbb else 900, font=FT, stroke=6 if sbb else 0)
        if cfg.get("passback_sec"): text(c, W / 2, 322, f"NO PASS-BACK FOR {cfg['passback_sec']:g} SEC", 24, SUB, font=FT, stroke=4 if sbb else 0)
        k = len(pl); gap = min(116, 920 / k)
        for i in range(k):
            x = W / 2 + (i - (k - 1) / 2) * gap; c.set_source_surface(mini[i], x - 36, 352); c.paint_with_alpha(1 if al[i] else .22)
            if not al[i]:
                c.set_source_rgb(1, .25, .3); c.set_line_width(7); c.move_to(x - 26, 362); c.line_to(x + 26, 414); c.stroke(); c.move_to(x + 26, 362); c.line_to(x - 26, 414); c.stroke()
            if i == hold and not done: c.arc(x, 388, 41, 0, 7); c.set_source_rgb(1, .45, .1); c.set_line_width(5); c.stroke()
        if not done and hold >= 0:
            text(c, W / 2, 490, f"{tl:0.1f}", 92, (1, .25, .3) if danger else (1, 1, 1), font=FT, stroke=7)
        elif not done: text(c, W / 2, 490, "NEW BOMB!", 72, TITLE if sbb else (1, .7, .2), font=FT, stroke=7)
        c.save(); c.translate(dx, dy)
        if sbb:   # same arena edge as the other SBB renderers: plain white line, floor shows through
            c.arc(CX, CY, RA, 0, 7); c.set_source_rgba(0, 0, 0, .22); c.fill()
            c.arc(CX, CY, RA + 5, 0, 7); c.set_source_rgb(.92, .92, .94); c.set_line_width(6); c.stroke()
        else:
            c.arc(CX, CY, RA + 16, 0, 7); c.set_source_rgba(.24, .91, 1, .25); c.set_line_width(26); c.stroke()
            c.arc(CX, CY, RA + 8, 0, 7); c.set_source_rgb(.24, .91, 1); c.set_line_width(7); c.stroke()
            c.arc(CX, CY, RA, 0, 7); g = cairo.RadialGradient(CX, CY, 40, CX, CY, RA); g.add_color_stop_rgb(0, .13, .07, .24); g.add_color_stop_rgb(1, .05, .03, .1); c.set_source(g); c.fill()
        for e in passes:   # the bomb flying from passer to receiver
            k_ = f - e[0]
            if 0 <= k_ < 7:
                a, b = F[e[0]][0][e[3]], F[e[0]][0][e[2]]; u = (k_ + 1) / 7; x, y = a + (b - a) * u
                c.set_source_rgba(1, .55, .15, .8 * (1 - u)); c.set_line_width(10); c.move_to(*a); c.line_to(x, y); c.stroke()
        if not done:
            for i in np.where(al)[0]:
                x, y = P[i]
                if i == hold:
                    gl = cairo.RadialGradient(x, y, R * .8, x, y, R * 1.9); gl.add_color_stop_rgba(0, 1, .35, .05, .55 if not danger else .8); gl.add_color_stop_rgba(1, 1, .3, 0, 0)
                    c.set_source(gl); c.arc(x, y, R * 1.9, 0, 7); c.fill()
                c.set_source_surface(balls[i], x - R, y - R); c.paint()
                if i == hold:   # fuse ring burning down
                    fr_ = max(0, tl / FU); c.set_line_width(12); c.set_source_rgba(0, 0, 0, .5); c.arc(x, y, R + 12, 0, 7); c.stroke()
                    c.set_source_rgb(1, .75 * fr_ + .15, .1); c.arc(x, y, R + 12, -math.pi / 2, -math.pi / 2 + 2 * math.pi * fr_); c.stroke()
                    ex, ey = x + (R + 12) * math.cos(-math.pi / 2 + 2 * math.pi * fr_), y + (R + 12) * math.sin(-math.pi / 2 + 2 * math.pi * fr_)
                    for _ in range(4): parts.append([ex, ey, rng.uniform(-4, 4), rng.uniform(-5, 2), rng.integers(6, 14), (1, rng.uniform(.6, 1), .2), 4])
            bx, by = (P[hold] + (0, -R * .15)) if hold >= 0 else bp
            if hold >= 0: bx, by = P[hold][0] + R * .62, P[hold][1] - R * .62
            bs = 34 * (1 + (.12 * math.sin(f * (1.2 if danger else .4))))
            c.arc(bx, by, bs, 0, 7); g = cairo.RadialGradient(bx - bs * .35, by - bs * .4, 2, bx, by, bs); g.add_color_stop_rgb(0, .45, .45, .5); g.add_color_stop_rgb(1, .05, .05, .07); c.set_source(g); c.fill()
            c.rectangle(bx - 9, by - bs - 8, 18, 12); c.set_source_rgb(.55, .55, .6); c.fill()
            c.move_to(bx, by - bs - 8); c.curve_to(bx + 6, by - bs - 22, bx + 16, by - bs - 20, bx + 18, by - bs - 30); c.set_source_rgb(.85, .7, .45); c.set_line_width(5); c.stroke()
            c.arc(bx + 18, by - bs - 30, 8 + 3 * math.sin(f * 1.7), 0, 7); c.set_source_rgba(1, .85, .25, .95); c.fill()
            parts.append([bx + 18, by - bs - 30, rng.uniform(-3, 3), rng.uniform(-6, -1), rng.integers(6, 12), (1, .8, .3), 3])
        for b in booms:
            k_ = f - b[0]; x, y = b[3]; i = b[2]
            if k_ == 0:
                for _ in range(70):
                    a = rng.uniform(0, 2 * np.pi); s_ = rng.uniform(5, 26)
                    parts.append([x, y, math.cos(a) * s_, math.sin(a) * s_, rng.integers(18, 40), rng.choice([cols[i], (1, .6, .1), (1, .9, .4), (1, 1, 1)]), rng.uniform(5, 13)])
            if 0 <= k_ < 18:
                u = k_ / 18
                for rr_, al_ in ((60 + 420 * u, 1 - u), (30 + 260 * u, .7 * (1 - u))):
                    c.arc(x, y, rr_, 0, 7); c.set_source_rgba(1, .55, .15, al_); c.set_line_width(18 * (1 - u) + 2); c.stroke()
                if k_ < 8:
                    gl = cairo.RadialGradient(x, y, 0, x, y, 300); gl.add_color_stop_rgba(0, 1, 1, .85, 1 - k_ / 8); gl.add_color_stop_rgba(1, 1, .5, 0, 0); c.set_source(gl); c.arc(x, y, 300, 0, 7); c.fill()
        keep = []
        for q in parts:
            q[0] += q[2]; q[1] += q[3]; q[3] += .35; q[4] -= 1
            if q[4] > 0: c.set_source_rgba(*q[5][:3], min(1, q[4] / 10)); c.arc(q[0], q[1], q[6], 0, 7); c.fill(); keep.append(q)
        parts = keep
        if done:
            k_ = min(1, (f - len(F) + 1) / 10); k_ = k_ * (1.12 - .12 * k_)
            c.save(); c.translate(CX, CY); c.scale(k_, k_); c.set_source_surface(big, -230, -230); c.paint(); c.restore()
        c.restore()
        if any(0 <= f - b[0] < 3 for b in booms): c.set_source_rgba(1, 1, 1, .35); c.paint()
        if done:
            text(c, W / 2, 490, pl[win]["win_text"], 88, WINC, maxw=840 if sbb else 920, font=FT, stroke=8)
            text(c, W / 2, 1680, cfg.get("end_line", "WHO SHOULD BE IN NEXT? COMMENT IT"), 46, ENDC, maxw=840 if sbb else 900, font=FT, stroke=6 if sbb else 5)
        v.add(sf)
    v.close(snd)
if __name__ == "__main__": main(__import__('teamcolors').load(sys.argv[1]), sys.argv[2])
