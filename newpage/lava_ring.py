"""SHRINKING ARENA (Physics Pop Clash new format, Dec 26).
Rule on screen: TOUCH THE LAVA = -3 HP | THE LAVA GROWS EVERY 10 S | LAST ONE ALIVE WINS
- A round arena with a ring of lava around the edge. Every 10 seconds the lava creeps 34 px inward (drawn, animated), so the floor shrinks.
- A ball that touches the lava edge bounces off it and loses 3 HP (shown on its HP bar and as a floating -3). At 0 HP it is out.
- Balls bounce off each other with a sound (no damage). Same speed and same damage for everyone; the winner comes only from the seed.
Usage: python3 newpage/lava_ring.py config.json out.mp4   (config: title, end_line, players[], seed, tries, play_sec)
"""
import sys, os, math, numpy as np, cairo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import ppc, kit
from kit import Vid, new, text, W, H, FPS
from hot_potato import surf, sbb_fonts
CX, CY, RA = 540, 1130, 470
STEP, EVERY, DMG = 34, 10, 3
kit.S["sizzle"] = kit.sweep(900, 200, .18, .05) * .5
kit.S["clash"] = kit.sweep(700, 300, .15, .06) * .5

def lava_w(f):
    t = f / FPS; k = int(t // EVERY); frac = min(1, (t - k * EVERY) / 1.0)
    return STEP * (k - 1 + frac) if k >= 1 else 0.0

def sim(cfg, seed):
    rng = np.random.default_rng(seed); N = len(cfg["players"]); R = cfg.get("ball_r", 46); SP = cfg.get("speed", 8.0)
    ang = np.linspace(0, 2 * np.pi, N, endpoint=False) + rng.uniform(0, 1)
    p = np.stack([np.cos(ang), np.sin(ang)], 1) * (RA * .55) + (CX, CY); th = rng.uniform(0, 2 * np.pi, N)
    v = np.stack([np.cos(th), np.sin(th)], 1) * SP
    hp = np.full(N, 100.0); alive = np.ones(N, bool); T = int(cfg.get("max_sec", 100) * FPS)
    F, ev, outs = [], [], []; touch = set(); onlava = np.zeros(N, bool)
    for f in range(T):
        safe = RA - lava_w(f)
        for _ in range(3):
            p[alive] += v[alive] / 3
            for i in np.where(alive)[0]:
                d = p[i] - (CX, CY); r = np.hypot(*d)
                if r > safe - R:
                    n = d / r; u = v[i] @ n
                    if u > 0:
                        v[i] -= 2 * u * n
                        if lava_w(f) > 0 and not onlava[i]:
                            hp[i] -= DMG; ev.append((f, "lava", i))
                            if hp[i] <= 0: alive[i] = False; outs.append((f, i)); ev.append((f, "out", i))
                        elif lava_w(f) <= 0: ev.append((f, "wall", i))
                    p[i] = (CX, CY) + n * (safe - R)
                    onlava[i] = True
                elif r < safe - R - 6: onlava[i] = False   # one touch = one hit: a ball pinned on the edge only loses HP again after it leaves
            now = set(); A = np.where(alive)[0]
            for a in range(len(A)):
                for b in range(a + 1, len(A)):
                    i, j = A[a], A[b]; q = p[j] - p[i]; h = np.hypot(*q)
                    if h < 2 * R:
                        now.add((i, j)); n = q / max(h, 1e-6); p[i] -= n * (2 * R - h) / 2; p[j] += n * (2 * R - h) / 2
                        u = (v[j] - v[i]) @ n
                        if u < 0: v[i] += u * n; v[j] -= u * n
                        if (i, j) not in touch: ev.append((f, "hit", i))
            touch = now; nv = np.linalg.norm(v, axis=1, keepdims=True); v = v / np.where(nv == 0, 1, nv) * SP
        F.append((p.copy(), hp.copy(), alive.copy(), safe))
        if alive.sum() <= 1: break
    win = int(np.argmax(alive)) if alive.sum() == 1 else -1
    return F, ev, win, outs, R

def main(cfg, out):
    pl = cfg["players"]; want = next((i for i, q in enumerate(pl) if q.get("winner")), None); lo, hi = cfg.get("finish_sec", [64, 80])
    found = None
    for s in range(cfg.get("seed", 1), cfg.get("seed", 1) + cfg.get("tries", 400)):
        F, ev, win, outs, R = sim(cfg, s)
        if win < 0 or (want is not None and win != want): continue
        end = len(F) / FPS
        if not lo <= end <= hi: continue
        if outs[0][0] / FPS < cfg.get("first_out", 30): continue
        gaps = np.diff([0] + [o[0] / FPS for o in outs]);
        if max(gaps[1:]) > 18: continue
        found = s; break
    if found is None: raise SystemExit("no seed found, raise tries")
    print("seed", found, "winner", pl[win]["name"], "end", round(len(F) / FPS, 1), "outs", [(pl[i]["name"], round(f / FPS, 1)) for f, i in outs])
    OUT = 6 * FPS; TOT = len(F)
    balls = [surf(ppc.make_ball(q, R)) for q in pl]; big = surf(ppc.make_ball(pl[win], 220)); mini = [surf(ppc.make_ball(q, 34)) for q in pl]
    cols = [kit.rgb(q["color"]) for q in pl]
    snd = []; pops = []
    for e in ev:
        tt = e[0] / FPS
        if e[1] == "wall": snd.append((tt, "tock", .12))
        if e[1] == "hit": snd.append((tt, "pop", .3))
        if e[1] == "lava": snd.append((tt, "sizzle", .45)); pops.append((e[0], e[2]))
        if e[1] == "out": snd.append((tt, "clash", .8))
    snd += [(TOT / FPS, "good", 1), (TOT / FPS, "big", .9)]
    # STYLE (Dec 27): "style": "sbb" gives the Sports Ball Breakout look (Lilita One, gold title, dark slate floor, red header line).
    sbb = cfg.get("style") == "sbb"
    FT, TITLE, ACC, BG0, BG1, GRID, FL0, FL1 = "Anton", (1, .31, .85), (.24, .91, 1), (.18, .09, .31), (.12, .06, .21), (.6, .3, 1, .07), (.26, .17, .40), (.20, .12, .32)
    if sbb:
        sbb_fonts(); FT, TITLE, ACC = "Lilita One", (1, .831, .231), (1, 1, 1)
        BG0, BG1, GRID, FL0, FL1 = (.17, .19, .22), (.13, .14, .16), (1, 1, 1, .04), (.30, .32, .36), (.23, .25, .28)
    v = Vid(out)
    for f in range(TOT + OUT):
        P, hp, alive, safe = F[min(f, TOT - 1)]; done = f >= TOT
        sf, c = new()
        g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *BG0); g.add_color_stop_rgb(1, *BG1); c.set_source(g); c.paint()
        if sbb: c.rectangle(0, 0, W, 560); c.set_source_rgb(.03, .04, .05); c.fill(); c.rectangle(0, 552, W, 8); c.set_source_rgb(.78, .09, .14); c.fill()
        c.set_source_rgba(*GRID); c.set_line_width(2)
        for x in range(0, W, 90): c.move_to(x, 600); c.line_to(x, H); c.stroke()
        for y in range(600, H, 90): c.move_to(0, y); c.line_to(W, y); c.stroke()
        text(c, W / 2, 205, cfg["title"], 66 if not sbb else 60, TITLE, maxw=900, font=FT, stroke=5)
        text(c, W / 2, 272, "TOUCH THE LAVA = -3 HP  |  THE LAVA GROWS EVERY 10 S  |  LAST ONE ALIVE WINS", 27, (.92, .92, 1), maxw=930, font=FT)
        k = len(pl); gap = min(150, 960 / k)
        for i in range(k):
            x = W / 2 + (i - (k - 1) / 2) * gap
            c.set_source_surface(mini[i], x - 34, 320); c.paint()
            c.rectangle(x - 46, 364, 92, 14); c.set_source_rgb(.15, .1, .2); c.fill()
            c.rectangle(x - 46, 364, 92 * max(0, hp[i]) / 100, 14); c.set_source_rgb(*cols[i]); c.fill()
            if not alive[i]:
                c.set_source_rgb(1, .2, .25); c.set_line_width(7); c.move_to(x - 26, 328); c.line_to(x + 26, 380); c.move_to(x + 26, 328); c.line_to(x - 26, 380); c.stroke()
        if not done:
            tl = (TOT - f) / FPS; text(c, W / 2, 470, f"ALIVE: {int(alive.sum())}", 60, (1, 1, 1), font=FT, stroke=6)
        # lava ring, then the safe floor
        c.arc(CX, CY, RA + 10, 0, 7); c.set_source_rgb(*ACC); c.set_line_width(8); c.stroke()
        lg = cairo.RadialGradient(CX, CY, safe, CX, CY, RA); lg.add_color_stop_rgb(0, 1, .55, .1); lg.add_color_stop_rgb(1, .85, .15, .05)
        c.arc(CX, CY, RA, 0, 7); c.set_source(lg); c.fill()
        for b in range(14):   # bubbles in the lava
            a = b * 2.1 + f * .01; rr = safe + (RA - safe) * (.3 + .4 * ((b * 37) % 10) / 10)
            if RA - safe > 8: c.arc(CX + math.cos(a) * rr, CY + math.sin(a) * rr, 4 + 3 * math.sin(f * .2 + b), 0, 7); c.set_source_rgba(1, .9, .3, .8); c.fill()
        c.arc(CX, CY, safe, 0, 7); gr = cairo.RadialGradient(CX, CY, 40, CX, CY, safe); gr.add_color_stop_rgb(0, *FL0); gr.add_color_stop_rgb(1, *FL1); c.set_source(gr); c.fill()
        c.arc(CX, CY, safe, 0, 7); c.set_source_rgb(1, .75, .2); c.set_line_width(5); c.stroke()
        t_ = f / FPS
        if not done and t_ % EVERY > EVERY - 1.5 and t_ > 5: text(c, CX, CY - safe - 40 if safe < 400 else 560, "LAVA RISING!", 48, (1, .6, .2), font=FT, stroke=5)
        if not done:
            for i in range(k):
                if not alive[i]: continue
                x, y = P[i]; c.set_source_surface(balls[i], x - R, y - R); c.paint()
            for pf, i in pops:
                if 0 <= f - pf < 24 and f < TOT:
                    x, y = F[pf][0][i]; a = 1 - (f - pf) / 24
                    c.set_source_rgba(1, .3, .3, a); text(c, x, y - R - 20 - (f - pf) * 2, "-3", 40, (1, .35, .35), font=FT, stroke=4)
        else:
            u = min(1, (f - TOT + 1) / 10); u = u * (1.12 - .12 * u)
            c.save(); c.translate(CX, CY); c.scale(u, u); c.set_source_surface(big, -220, -220); c.paint(); c.restore()
            text(c, W / 2, 470, pl[win]["win_text"], 84 if not sbb else 58, TITLE, maxw=920, font=FT, stroke=7)
            text(c, W / 2, 1720, cfg.get("end_line", "WHO SHOULD BE IN NEXT? COMMENT IT"), 46, ACC, maxw=900, font=FT, stroke=5)
        v.add(sf)
    v.close(snd)
if __name__ == "__main__": main(__import__('teamcolors').load(sys.argv[1]), sys.argv[2])
