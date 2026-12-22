"""HOT POTATO (Physics Pop Clash format, Dec 21). Every ball bounces at the same speed in a round arena.
One ball holds the bomb. Touch another ball = the bomb jumps to them (it can't go straight back to whoever just passed it).
When the fuse hits 0, whoever holds it is OUT. Last one left wins. Same fuse every round, shown on screen.
Usage (repo root): python3 newpage/hot_potato.py config.json out.mp4
config: {"title": "...", "players": [ppc ball specs], "seed": 1, "fuse": 8.0}
"""
import sys, os, json, math, numpy as np, cairo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ppc
from kit import Vid, new, text, W, H, FPS
from PIL import Image
CX, CY, RA = 540, 1020, 470
def surf(im):
    a = np.array(im.convert("RGBA")).astype(np.uint16); al = a[..., 3:]
    b = np.concatenate([a[..., 2::-1] * al // 255, al], 2).astype(np.uint8).copy(order="C")
    s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, im.width, im.height); pass
    KEEP.append(b); return s
KEEP = []
def sim(cfg, seed):
    rng = np.random.default_rng(seed); N = len(cfg["players"]); R = cfg.get("ball_r", 62 if N > 8 else 78 if N > 5 else 98); SP = cfg.get("speed", 9.0)
    ang = np.linspace(0, 2 * np.pi, N, endpoint=False) + rng.uniform(0, 1)
    p = np.stack([np.cos(ang), np.sin(ang)], 1) * (RA - 160) + (CX, CY); th = rng.uniform(0, 2 * np.pi, N)
    v = np.stack([np.cos(th), np.sin(th)], 1) * SP
    al = np.ones(N, bool); bomb = int(rng.integers(N)); last = -1; fuse = cfg.get("fuse", 68.0 / (N - 1)) * FPS; t = fuse + 1.5 * FPS
    F = []; ev = []; f = 0; touch = set()
    while al.sum() > 1 and f < 120 * FPS:
        for _ in range(3):
            p += v / 3 * al[:, None]
            for i in np.where(al)[0]:
                d = p[i] - (CX, CY); r = np.hypot(*d)
                if r > RA - R:
                    n = d / r; u = v[i] @ n
                    if u > 0: v[i] -= 2 * u * n; ev.append((f, "wall", i))
                    p[i] = (CX, CY) + n * (RA - R)
            now = set(); I = np.where(al)[0]
            for a in range(len(I)):
                for b in range(a + 1, len(I)):
                    i, j = I[a], I[b]; q = p[j] - p[i]; h = np.hypot(*q)
                    if h < 2 * R:
                        now.add((i, j)); n = q / h; p[i] -= n * (2 * R - h) / 2; p[j] += n * (2 * R - h) / 2
                        u = (v[j] - v[i]) @ n
                        if u < 0: v[i] += u * n; v[j] -= u * n; ev.append((f, "hit", i))
                        if (i, j) not in touch and bomb in (i, j):
                            o = j if bomb == i else i
                            if o != last: last, bomb = bomb, o; ev.append((f, "pass", o))
            touch = now
            v = v / np.linalg.norm(v, axis=1, keepdims=True) * SP
        t -= 1
        if t <= 0:
            al[bomb] = False; ev.append((f, "boom", bomb)); left = np.where(al)[0]
            if len(left) > 1:
                bomb = int(left[np.argmin(np.hypot(*(p[left] - p[bomb]).T))]) if False else int(rng.choice(left)); last = -1; t = fuse
        F.append((p.copy(), al.copy(), bomb, t / FPS, R)); f += 1
    return F, ev, int(np.where(al)[0][0])
def main(cfg, out):
    for s in range(cfg.get("seed", 1), cfg.get("seed", 1) + 300):
        F, ev, win = sim(cfg, s)
        if 66 <= len(F) / FPS <= 84 and sum(1 for e in ev if e[1] == "pass") >= 6 * len(cfg["players"]): break
    print("seed", s, "winner", cfg["players"][win]["name"], round(len(F) / FPS + 5, 1))
    pl = cfg["players"]; R = F[0][4]
    balls = [surf(ppc.make_ball(q, R)) for q in pl]; big = surf(ppc.make_ball(pl[win], 210)); mini = [surf(ppc.make_ball(q, 34)) for q in pl]
    v = Vid(out); snd = []; OUT = 5 * FPS
    for f, k, i in ev:
        snd.append((f / FPS, {"wall": "tock", "hit": "pop", "pass": "whoosh", "boom": "boom"}[k], {"wall": .15, "hit": .3, "pass": .5, "boom": 1.0}[k]))
        if k == "boom": snd.append((f / FPS + .05, "wil", .6))
    for b in range(len(F)):
        if F[b][3] < 3 and F[b][3] * FPS % FPS < 1: snd.append((b / FPS, "tick", .5))
    snd += [(len(F) / FPS, "good", 1), (len(F) / FPS, "big", .9)]
    booms = [e for e in ev if e[1] == "boom"]
    for f in range(len(F) + OUT):
        P, al, bomb, t, _ = F[min(f, len(F) - 1)]; done = f >= len(F)
        sf, c = new(); g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, .086, .04, .17); g.add_color_stop_rgb(1, .02, .015, .06); c.set_source(g); c.paint()
        text(c, W / 2, 225, cfg["title"], 64, (1, .31, .85), maxw=900, font="Anton", stroke=5)
        text(c, W / 2, 295, "TOUCH SOMEONE = THE BOMB IS THEIRS  |  HOLDING IT AT 0 = OUT", 30, (.9, .9, 1), maxw=900, font="Anton")
        for i in range(len(pl)):   # roster strip
            x = W / 2 + (i - (len(pl) - 1) / 2) * min(110, 900 / len(pl)); c.set_source_surface(mini[i], x - 34, 330); c.paint_with_alpha(1 if al[i] else .25)
            if not al[i]: c.set_source_rgb(1, .2, .3); c.set_line_width(6); c.move_to(x - 26, 340); c.line_to(x + 26, 392); c.stroke()
        c.arc(CX, CY, RA + 14, 0, 7); c.set_source_rgb(.24, .91, 1); c.set_line_width(8); c.stroke()
        c.arc(CX, CY, RA, 0, 7); c.set_source_rgb(.07, .04, .14); c.fill()
        if not done:
            text(c, W / 2, 470, f"{math.ceil(max(t, 0))}", 96, (1, .25, .3) if t < 3 else (1, 1, 1), font="Anton", stroke=6)
        for i in (np.where(al)[0] if not done else []):
            c.set_source_surface(balls[i], P[i][0] - R, P[i][1] - R); c.paint()
        if not done and al[bomb]:
            x, y = P[bomb]; pulse = .5 + .5 * math.sin(f * (0.6 if t < 3 else .25))
            c.arc(x, y, R + 10 + 6 * pulse, 0, 7); c.set_source_rgba(1, .3, .1, .9); c.set_line_width(8); c.stroke()
            bx, by = x + R * .7, y - R * .7; c.arc(bx, by, 26, 0, 7); c.set_source_rgb(.1, .1, .12); c.fill_preserve(); c.set_source_rgb(1, .5, .2); c.set_line_width(4); c.stroke()
            c.move_to(bx + 14, by - 18); c.line_to(bx + 26, by - 32); c.set_line_width(5); c.stroke(); c.arc(bx + 28, by - 35, 7 + 3 * pulse, 0, 7); c.set_source_rgb(1, .85, .2); c.fill()
        for fb, _, i in booms:   # blast ring
            if 0 <= f - fb < 14: k = (f - fb) / 14; c.arc(*F[fb][0][i], 60 + 260 * k, 0, 7); c.set_source_rgba(1, .5, .1, 1 - k); c.set_line_width(16 * (1 - k) + 2); c.stroke()
        if done:
            k = min(1, (f - len(F) + 1) / 10); c.save(); c.translate(CX, CY); c.scale(k, k); c.set_source_surface(big, -210, -210); c.paint(); c.restore()
            text(c, W / 2, 470, pl[win]["win_text"], 84, (1, .31, .85), maxw=900, font="Anton", stroke=7)
            text(c, W / 2, 1620, cfg.get("end_line", "WHO SHOULD BE NEXT? COMMENT IT"), 44, (.24, .91, 1), maxw=900, font="Anton", stroke=5)
        v.add(sf)
    v.close(snd)
if __name__ == "__main__": main(json.load(open(sys.argv[1])), sys.argv[2])
