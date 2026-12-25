"""KING OF THE CIRCLE (Physics Pop Clash new format, Dec 25).
Rule on screen: ALONE IN THE GOLD CIRCLE = YOUR CLOCK RUNS | MOST TIME AT 0:00 WINS
- A gold circle sits in the middle of the arena. While exactly ONE ball is inside it, that ball is king: the circle turns its color,
  a crown sits on it, and its clock counts up. Two or more inside = CONTESTED, nobody's clock runs.
- Balls bounce off each other and the wall (sound on every contact). Same speed for everyone; the winner comes only from the seed.
Usage: python3 newpage/king_circle.py config.json out.mp4   (config: title, end_line, players[], seed, play_sec)
"""
import sys, os, math, numpy as np, cairo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import ppc, kit
from kit import Vid, new, text, W, H, FPS
from hot_potato import surf
CX, CY, RA, ZR = 540, 1110, 470, 150
kit.S["ding"] = kit.tone(1320, .12, .25) * .5
kit.S["clash"] = kit.sweep(700, 300, .15, .06) * .5

def sim(cfg, seed):
    rng = np.random.default_rng(seed); N = len(cfg["players"]); R = cfg.get("ball_r", 62 if N > 6 else 74); SP = cfg.get("speed", 9.0)
    ang = np.linspace(0, 2 * np.pi, N, endpoint=False) + rng.uniform(0, 1)
    p = np.stack([np.cos(ang), np.sin(ang)], 1) * (RA - R - 30) + (CX, CY); th = rng.uniform(0, 2 * np.pi, N)
    v = np.stack([np.cos(th), np.sin(th)], 1) * SP
    T = int(cfg.get("play_sec", 76) * FPS); sc = np.zeros(N); F, ev = [], []; king = -1; touch = set()
    for f in range(T):
        for _ in range(3):
            p += v / 3
            for i in range(N):
                d = p[i] - (CX, CY); r = np.hypot(*d)
                if r > RA - R:
                    n = d / r; u = v[i] @ n
                    if u > 0: v[i] -= 2 * u * n; ev.append((f, "wall", i))
                    p[i] = (CX, CY) + n * (RA - R)
            now = set()
            for i in range(N):
                for j in range(i + 1, N):
                    q = p[j] - p[i]; h = np.hypot(*q)
                    if h < 2 * R:
                        now.add((i, j)); n = q / h; p[i] -= n * (2 * R - h) / 2; p[j] += n * (2 * R - h) / 2
                        u = (v[j] - v[i]) @ n
                        if u < 0: v[i] += u * n; v[j] -= u * n
                        if (i, j) not in touch: ev.append((f, "hit", i))
            touch = now; v = v / np.linalg.norm(v, axis=1, keepdims=True) * SP
        inside = [i for i in range(N) if np.hypot(*(p[i] - (CX, CY))) < ZR]
        k = inside[0] if len(inside) == 1 else (-2 if inside else -1)
        if k >= 0: sc[k] += 1 / FPS
        if k != king:
            if k >= 0: ev.append((f, "king", k))
            elif k == -2: ev.append((f, "contest", -1))
        king = k; F.append((p.copy(), sc.copy(), k, R))
    return F, ev, int(np.argmax(sc))

def leads(F):
    ch, last = 0, -1
    for fr in F[FPS * 10:]:
        l = int(np.argmax(fr[1]))
        if l != last: ch += 1; last = l
    return ch

def main(cfg, out):
    pl = cfg["players"]; want = next((i for i, q in enumerate(pl) if q.get("winner")), None)
    for s in range(cfg.get("seed", 1), cfg.get("seed", 1) + cfg.get("tries", 300)):
        F, ev, win = sim(cfg, s); fin = sorted(F[-1][1])[::-1]
        if want is not None and win != want: continue
        if fin[0] - fin[1] < 3.5 and fin[0] - fin[1] > .3 and leads(F) >= 3: break
    print("seed", s, "winner", pl[win]["name"], "scores", [round(x, 1) for x in F[-1][1]], "lead changes", leads(F))
    R = F[0][3]; OUT = 6 * FPS
    balls = [surf(ppc.make_ball(q, R)) for q in pl]; big = surf(ppc.make_ball(pl[win], 220)); mini = [surf(ppc.make_ball(q, 34)) for q in pl]
    cols = [kit.rgb(q["color"]) for q in pl]
    snd = []
    for e in ev:
        tt = e[0] / FPS
        if e[1] == "wall": snd.append((tt, "tock", .12))
        if e[1] == "hit": snd.append((tt, "pop", .3))
        if e[1] == "king": snd += [(tt, "ding", .7), (tt, "n%d" % (e[2] % 8 + 4), .4)]
        if e[1] == "contest": snd.append((tt, "clash", .6))
    snd += [(len(F) / FPS, "good", 1), (len(F) / FPS, "big", .9)]
    v = Vid(out); TOT = len(F)
    for f in range(TOT + OUT):
        P, sc, king, _ = F[min(f, TOT - 1)]; done = f >= TOT
        sf, c = new()
        g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, .086, .04, .17); g.add_color_stop_rgb(1, .02, .015, .06); c.set_source(g); c.paint()
        c.set_source_rgba(.6, .3, 1, .06); c.set_line_width(2)
        for x in range(0, W, 90): c.move_to(x, 600); c.line_to(x, H); c.stroke()
        for y in range(600, H, 90): c.move_to(0, y); c.line_to(W, y); c.stroke()
        text(c, W / 2, 205, cfg["title"], 66, (1, .31, .85), maxw=900, font="Anton", stroke=5)
        text(c, W / 2, 272, "ALONE IN THE GOLD CIRCLE = YOUR CLOCK RUNS  |  MOST TIME AT 0:00 WINS", 28, (.92, .92, 1), maxw=920, font="Anton")
        k = len(pl); gap = min(126, 960 / k); lead = int(np.argmax(sc))
        for i in range(k):
            x = W / 2 + (i - (k - 1) / 2) * gap
            if i == lead and sc[i] > 0: c.arc(x, 360, 42, 0, 7); c.set_source_rgb(1, .8, .2); c.set_line_width(5); c.stroke()
            c.set_source_surface(mini[i], x - 34, 326); c.paint()
            text(c, x, 425, f"{sc[i]:0.1f}", 30, (1, .85, .3) if i == king else (1, 1, 1), font="Anton")
        if not done:
            tl = max(0, (TOT - f) / FPS); text(c, W / 2, 515, f"0:{int(tl):02d}" if tl < 60 else f"1:{int(tl) - 60:02d}", 76, (1, .3, .35) if tl < 10 else (1, 1, 1), font="Anton", stroke=6)
        c.arc(CX, CY, RA + 16, 0, 7); c.set_source_rgba(.24, .91, 1, .25); c.set_line_width(26); c.stroke()
        c.arc(CX, CY, RA + 8, 0, 7); c.set_source_rgb(.24, .91, 1); c.set_line_width(7); c.stroke()
        c.arc(CX, CY, RA, 0, 7); gr = cairo.RadialGradient(CX, CY, 40, CX, CY, RA); gr.add_color_stop_rgb(0, .13, .07, .24); gr.add_color_stop_rgb(1, .05, .03, .1); c.set_source(gr); c.fill()
        # the circle: gold when empty, the king's color while held, flashing red when contested
        zc = (1, .8, .2) if king == -1 else cols[king] if king >= 0 else (1, .2, .25)
        pulse = .5 + .5 * math.sin(f * .25)
        c.arc(CX, CY, ZR, 0, 7); c.set_source_rgba(*zc, .16 + (.12 * pulse if king >= 0 else 0)); c.fill()
        c.arc(CX, CY, ZR, 0, 7); c.set_source_rgba(*zc, .95); c.set_line_width(8 if king != -2 else 6 + 4 * pulse); c.stroke()
        if king == -2 and not done: text(c, CX, CY - ZR - 30, "CONTESTED!", 44, (1, .3, .35), font="Anton", stroke=5)
        if not done:
            for i in range(k):
                x, y = P[i]
                if i == king:
                    gl = cairo.RadialGradient(x, y, R * .8, x, y, R * 1.8); gl.add_color_stop_rgba(0, 1, .8, .2, .6); gl.add_color_stop_rgba(1, 1, .8, .2, 0)
                    c.set_source(gl); c.arc(x, y, R * 1.8, 0, 7); c.fill()
                c.set_source_surface(balls[i], x - R, y - R); c.paint()
                if i == king:   # crown
                    cy_ = y - R - 6; c.move_to(x - 34, cy_); c.line_to(x - 40, cy_ - 34); c.line_to(x - 18, cy_ - 16); c.line_to(x, cy_ - 42); c.line_to(x + 18, cy_ - 16); c.line_to(x + 40, cy_ - 34); c.line_to(x + 34, cy_); c.close_path()
                    c.set_source_rgb(1, .8, .15); c.fill_preserve(); c.set_source_rgb(.45, .3, 0); c.set_line_width(3); c.stroke()
        else:
            u = min(1, (f - TOT + 1) / 10); u = u * (1.12 - .12 * u)
            c.save(); c.translate(CX, CY); c.scale(u, u); c.set_source_surface(big, -220, -220); c.paint(); c.restore()
            text(c, W / 2, 515, pl[win]["win_text"], 84, (1, .31, .85), maxw=920, font="Anton", stroke=7)
            text(c, W / 2, 1700, cfg.get("end_line", "WHO SHOULD BE IN NEXT? COMMENT IT"), 46, (.24, .91, 1), maxw=900, font="Anton", stroke=5)
        v.add(sf)
    v.close(snd)
if __name__ == "__main__": main(__import__('teamcolors').load(sys.argv[1]), sys.argv[2])
