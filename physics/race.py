"""Ball League MAZE RACE (60fps). 4 to 8 balls bounce through a maze at the same constant speed.
Rule, same every time: first ball to touch the crown wins. Walls light up and play the next song note when hit;
balls that bump each other bounce off (clack) and wince. No steering, no boosts: the winner comes from the seed.
Usage: python3 physics/race.py config.json out.mp4
Config: title, rules, balls, winner (name or "any"), cols, rows, braid (0..1), ball_r, speed, finish_sec,
        min_lead_changes, seed, tries, song, end_line
"""
import json, math, sys, os
from collections import deque
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as K   # noqa: E402
from common import C, W, FPS  # noqa: E402
import songs as SG   # noqa: E402

AR = (60, 640, 1020, 1710)
WT = 10  # wall thickness (collision half-width = WT/2)


def make_maze(cols, rows, braid, rng):
    """Perfect maze by DFS, then knock out a share of the remaining inner walls so there are loops."""
    right = np.ones((rows, cols - 1), bool); down = np.ones((rows - 1, cols), bool)
    seen = np.zeros((rows, cols), bool); st = [(rows - 1, int(rng.integers(cols)))]; seen[st[0]] = True
    while st:
        r, c = st[-1]
        nb = [(r + dr, c + dc) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= r + dr < rows and 0 <= c + dc < cols and not seen[r + dr, c + dc]]
        if not nb:
            st.pop(); continue
        r2, c2 = nb[int(rng.integers(len(nb)))]
        if r2 == r: right[r, min(c, c2)] = False
        else: down[min(r, r2), c] = False
        seen[r2, c2] = True; st.append((r2, c2))
    for arr in (right, down):
        m = arr & (rng.random(arr.shape) < braid); arr[m] = False
    return right, down


def segments(cols, rows, right, down):
    cw, ch = (AR[2] - AR[0]) / cols, (AR[3] - AR[1]) / rows
    segs = [(AR[0], AR[1], AR[2], AR[1]), (AR[0], AR[3], AR[2], AR[3]), (AR[0], AR[1], AR[0], AR[3]), (AR[2], AR[1], AR[2], AR[3])]
    for r in range(rows):
        for c in range(cols - 1):
            if right[r, c]:
                x = AR[0] + (c + 1) * cw; segs.append((x, AR[1] + r * ch, x, AR[1] + (r + 1) * ch))
    for r in range(rows - 1):
        for c in range(cols):
            if down[r, c]:
                y = AR[1] + (r + 1) * ch; segs.append((AR[0] + c * cw, y, AR[0] + (c + 1) * cw, y))
    return np.array(segs, float), cw, ch


def bfs(cols, rows, right, down, goal):
    dist = np.full((rows, cols), 999); dist[goal] = 0; q = deque([goal])
    while q:
        r, c = q.popleft()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            r2, c2 = r + dr, c + dc
            if not (0 <= r2 < rows and 0 <= c2 < cols) or dist[r2, c2] < 999: continue
            if dr == 0 and right[r, min(c, c2)]: continue
            if dc == 0 and down[min(r, r2), c]: continue
            dist[r2, c2] = dist[r, c] + 1; q.append((r2, c2))
    return dist


def sim(cfg, seed, record=False):
    rng = np.random.default_rng(seed)
    N = len(cfg["balls"]); cols, rows = cfg["cols"], cfg["rows"]
    R, SP = cfg["ball_r"], cfg["speed"]
    right, down = make_maze(cols, rows, cfg.get("braid", .3), rng)
    S, cw, ch = segments(cols, rows, right, down)
    goal = (0, cols // 2)
    gx, gy = AR[0] + (goal[1] + .5) * cw, AR[1] + .5 * ch
    dist = bfs(cols, rows, right, down, goal)
    # start: spread across the bottom row, one ball per spot, random headings
    xs = np.linspace(AR[0] + 60, AR[2] - 60, N); rng.shuffle(xs)
    p = np.stack([xs, np.full(N, AR[3] - ch / 2) + rng.uniform(-20, 20, N)], 1)
    th = rng.uniform(np.pi * 1.1, np.pi * 1.9, N); v = np.stack([np.cos(th), np.sin(th)], 1) * SP
    A, B = S[:, :2], S[:, 2:]; AB = B - A; L2 = (AB ** 2).sum(1)
    events = []; frames = []; prog_hist = []; lead = None; changes = 0
    SUB = 3; lastwall = {}
    for f in range(int(cfg.get("max_sec", 110) * FPS)):
        for _ in range(SUB):
            p += v / SUB
            # balls vs walls (capsules), vectorized
            AP = p[:, None, :] - A[None]
            t = np.clip((AP * AB[None]).sum(2) / L2[None], 0, 1)
            Q = A[None] + t[..., None] * AB[None]
            D = p[:, None, :] - Q; dn = np.linalg.norm(D, axis=2)
            hit = dn < R + WT / 2
            for i, s in zip(*np.nonzero(hit)):
                n = D[i, s] / (dn[i, s] + 1e-9)
                p[i] += n * (R + WT / 2 - dn[i, s])
                vn = v[i] @ n
                if vn < 0:
                    v[i] -= 2 * vn * n
                    if f - lastwall.get((i, s), -99) > 3:
                        events.append((f, "wall", int(i), int(s)))
                    lastwall[(i, s)] = f
            # ball vs ball
            for i in range(N):
                for j in range(i + 1, N):
                    dv = p[j] - p[i]; d = np.linalg.norm(dv)
                    if d < 2 * R:
                        n = dv / (d + 1e-9); ov = 2 * R - d; p[i] -= n * ov / 2; p[j] += n * ov / 2
                        u = (v[j] - v[i]) @ n
                        if u < 0:
                            v[i] += u * n; v[j] -= u * n; events.append((f, "bump", i, j))
            v = v / np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-9) * SP  # everyone always the exact same speed
        # progress = maze steps to the crown (+ distance inside the cell); lower is better
        cc = np.clip(((p[:, 0] - AR[0]) // cw).astype(int), 0, cols - 1); rr_ = np.clip(((p[:, 1] - AR[1]) // ch).astype(int), 0, rows - 1)
        prog = dist[rr_, cc] + np.hypot(p[:, 0] - gx, p[:, 1] - gy) / 4000
        ld = int(np.argmin(prog))
        if lead is not None and ld != lead and f > 3 * FPS:
            changes += 1; events.append((f, "lead", ld, lead))
        lead = ld
        if record:
            frames.append((p.copy(), v.copy(), prog.copy()))
        touch = np.hypot(p[:, 0] - gx, p[:, 1] - gy) < R + 34
        if touch.any():
            w = int(np.nonzero(touch)[0][0])
            return dict(events=events, frames=frames, end=f, win=w, segs=S, goal=(gx, gy), cw=cw, ch=ch, changes=changes)
    return None


def main(cfg, out):
    names = cfg["balls"]; N = len(names)
    K.setup(cfg, names)
    want = None if cfg.get("winner", "any") == "any" else names.index(cfg["winner"])
    lo, hi = cfg["finish_sec"]
    found = None
    for seed in range(cfg.get("seed", 1), cfg.get("seed", 1) + cfg.get("tries", 200)):
        r = sim(cfg, seed)
        if cfg.get("debug"):
            print(seed, None if r is None else (round(r["end"] / FPS, 1), names[r["win"]], r["changes"]), flush=True)
        held_ok = False
        if r:
            # real lead swaps: at least 3 balls hold the lead for 3+ s, and the winner leads under 55% of the race
            held = {}; cur = None; t0 = 3 * FPS
            for e in [e for e in r["events"] if e[1] == "lead"] + [(r["end"], "lead", None, None)]:
                if cur is not None:
                    held[cur] = held.get(cur, 0) + e[0] - t0
                cur, t0 = e[2], e[0]
            held_ok = sum(1 for v in held.values() if v >= 3 * FPS) >= 3 and held.get(r["win"], 0) < .55 * r["end"]
        if r and held_ok and lo * FPS <= r["end"] <= hi * FPS and (want is None or r["win"] == want) and r["changes"] >= cfg.get("min_lead_changes", 4):
            found = seed; break
    if found is None:
        print("found None"); return
    r = sim(cfg, found, record=True)
    events, frames, end, win, S = r["events"], r["frames"], r["end"], r["win"], r["segs"]
    gx, gy = r["goal"]; R = cfg["ball_r"]
    TOT = end + 6 * FPS
    cols = [K.col01(n) for n in names]
    champ = K.champion()
    # ---------- audio
    sounds = []; nk = 0; lastn = -99
    for e in events:
        fr = e[0] / 2
        if e[1] == "wall" and e[0] - lastn >= 5:
            sounds.append((fr, SG.note(cfg.get("song", "twinkle"), nk, 1), .45)); nk += 1; lastn = e[0]
        if e[1] == "bump": sounds.append((fr, "clack", .7))
        if e[1] == "lead": sounds.append((fr, "whoosh", .35))
    sounds += [(end / 2, "coin", .9), (end / 2 + 3, "jingle", .9), (end / 2 + 9, "cheer", .6)]
    # ---------- static
    bg = K.background(AR, cfg["title"], cfg["rules"], None, rule_y=262)
    bg_s = K.to_surface(bg)
    L = K.Labels()
    wins_s = K.win_surfaces(names[win], K.end_line(cfg, names[win]))
    vid = K.Video(out, sounds, TOT); cr = vid.cr
    P = K.Particles(11)
    glow = np.zeros(len(S)); glow_c = [(.6, .75, 1)] * len(S)
    hurt = np.zeros(N); ei = 0; trail = [[] for _ in range(N)]; ranks = np.arange(N)
    for f in range(TOT):
        fs = min(f, end)
        pos, vel, prog = frames[fs]
        while ei < len(events) and events[ei][0] == f:
            e = events[ei]; ei += 1
            if e[1] == "wall":
                glow[e[3]] = 20; glow_c[e[3]] = cols[e[2]]
                P.burst(pos[e[2]][0], pos[e[2]][1], cols[e[2]], 5, (1, 4), (8, 14))
            elif e[1] == "bump":
                hurt[e[2]] = hurt[e[3]] = 12
                m = (pos[e[2]] + pos[e[3]]) / 2; P.burst(m[0], m[1], (1, .95, .6), 14, (2, 7))
        if f % 6 == 0 and f <= end:
            ranks = np.argsort(np.argsort(prog))
        cr.set_source_surface(bg_s[0], 0, 0); cr.paint()
        # walls (glow in the color of whoever last hit them)
        cr.set_line_cap(1)
        for s in range(len(S)):
            x0, y0, x1, y1 = S[s]
            if glow[s] > 0:
                cr.set_source_rgba(*glow_c[s], glow[s] / 20 * .55); cr.set_line_width(WT + 16); cr.move_to(x0, y0); cr.line_to(x1, y1); cr.stroke()
            k = glow[s] / 20
            c0 = (.55, .66, .95)
            cr.set_source_rgb(*[a * (1 - k) + b * k for a, b in zip(c0, glow_c[s])]); cr.set_line_width(WT)
            cr.move_to(x0, y0); cr.line_to(x1, y1); cr.stroke()
        glow = np.maximum(0, glow - 1)
        # crown goal, pulsing
        pul = 1 + .08 * math.sin(f / 9)
        cr.set_source_rgba(1, .85, .2, .18); cr.arc(gx, gy, 52 * pul, 0, 6.283); cr.fill()
        C.draw_crown(cr, gx, gy, 34 * pul)
        # trails + balls
        for i in range(N):
            if f > end and i != win: continue
            if f > end + 16: continue
            trail[i].append(pos[i].copy()); trail[i] = trail[i][-14:]
            for k in range(1, len(trail[i])):
                cr.set_source_rgba(*cols[i], .45 * k / len(trail[i])); cr.set_line_width(R * 1.2 * k / len(trail[i]))
                cr.move_to(*trail[i][k - 1]); cr.line_to(*trail[i][k]); cr.stroke()
        for i in range(N):
            if f > end and (i != win or f > end + 16): continue
            mood = "hurt" if hurt[i] > 0 else ("happy" if ranks[i] == 0 else "neutral")
            if f >= end: mood = "happy" if i == win else "neutral"
            C.paint(cr, names[i], pos[i][0], pos[i][1], R, mood, (vel[i][0], vel[i][1]), crown=(names[i] == champ))
        hurt = np.maximum(0, hurt - 1)
        P.draw(cr)
        # HUD: everyone's live place
        gap = 980 / N; rr = min(40, gap * .36)
        for i in (range(N) if f < end else ()):
            cx = 50 + gap * i + gap / 2
            C.paint(cr, names[i], cx, 350, rr, "happy" if ranks[i] == 0 else "neutral", crown=(names[i] == champ))
            L.put(cr, names[i], K.rd.fit_text(names[i], gap - 14, int(min(26, gap * .2))), cx, 412, tuple(int(c * 255) for c in cols[i]) + (255,), w=200)
            pl = ["1ST", "2ND", "3RD"][ranks[i]] if ranks[i] < 3 else f"{ranks[i] + 1}TH"
            L.put(cr, pl, 34, cx, 458, K.YELLOW if ranks[i] == 0 else (230, 235, 245, 255), w=160)
        if f < end:
            secs = f // FPS
            L.put(cr, f"LEADER: {names[int(np.argmin(prog))]}", 46, W / 2, 540, K.YELLOW, w=700)
        if f >= end:
            if f == end:
                P.confetti(gx, gy, [cols[win], (1, .83, .23), (1, 1, 1)])
            K.winner_finale(cr, f - end, names[win], AR, wins_s, crown=True)
        vid.push()
    vid.close()
    order = list(np.array(names)[np.argsort(frames[end][2])])
    print(json.dumps(dict(seed=found, end=round(end / FPS, 1), total=round(TOT / FPS, 1), winner=names[win],
                          lead_changes=r["changes"], final_order=order)))


if __name__ == "__main__":
    main(json.load(open(sys.argv[1])), sys.argv[2])
