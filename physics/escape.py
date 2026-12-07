"""Ball League RING ESCAPE (60fps). One ball inside nested spinning rings, each with one gap.
Rule, same every time: slip through a gap and that ring breaks. Break every ring before 0:00 to escape.
The ball always moves at the same speed (no gravity, no boosts); every ring spins at the same speed, alternating direction.
Hitting a ring plays the next song note and lights that ring up. The result (escape or trapped) comes from the seed.
Usage: python3 physics/escape.py config.json out.mp4
Config: title, rules, ball (name), entities, rings, gap (radians), spin, speed, ball_r, clock_sec,
        result ("escape" | "trapped" | "any"), escape_window [lo, hi] seconds on the clock used, seed, tries, song
"""
import json, math, sys, os, colorsys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as K   # noqa: E402
from common import C, W, FPS  # noqa: E402
import songs as SG   # noqa: E402

CX, CY = W / 2, 1185
R_OUT = 470
AR = (CX - R_OUT, CY - R_OUT, CX + R_OUT, CY + R_OUT)


def gaps(cfg):
    """Gap angle per ring. gap_px keeps the opening the same size in pixels on every ring (same rule for all)."""
    RS = radii(cfg)
    return cfg["gap_px"] / RS if "gap_px" in cfg else np.full(len(RS), cfg["gap"])


def radii(cfg):
    n = cfg["rings"]; r0 = cfg.get("r0", 95)
    return np.linspace(r0, R_OUT - 10, n)


def sim(cfg, seed, record=False):
    rng = np.random.default_rng(seed)
    RS = radii(cfg); n = len(RS); BR, SP = cfg["ball_r"], cfg["speed"]
    GAP, SPIN = gaps(cfg), cfg["spin"]
    ph = rng.uniform(0, 2 * np.pi, n); dirs = np.array([1 if k % 2 == 0 else -1 for k in range(n)], float)
    th = rng.uniform(0, 2 * np.pi); p = np.array([CX, CY]) + rng.uniform(-15, 15, 2); v = np.array([math.cos(th), math.sin(th)]) * SP
    k = 0  # innermost unbroken ring
    events = []; frames = []; END = int(cfg["clock_sec"] * FPS)
    SUB = 3
    for f in range(END):
        for _ in range(SUB):
            ph += SPIN * dirs / SUB
            p += v / SUB
            if k < n:
                d = p - (CX, CY); dist = np.linalg.norm(d)
                if dist + BR > RS[k]:
                    a = math.atan2(d[1], d[0])
                    off = (a - ph[k] + math.pi) % (2 * math.pi) - math.pi
                    half = GAP[k] / 2 - math.asin(min(1, BR / RS[k]))
                    if abs(off) < half:
                        if dist > RS[k]:  # fully through the gap: ring breaks
                            events.append((f, "break", k)); k += 1
                    else:
                        nrm = d / dist
                        if v @ nrm > 0:
                            v -= 2 * (v @ nrm) * nrm; events.append((f, "wall", k, a))
                            # the spinning ring drags the ball along with it (same rule every bounce):
                            # this is what keeps the path from ping-ponging on one straight line
                            tang = np.array([-nrm[1], nrm[0]])
                            v += cfg.get("drag", .6) * SPIN * dirs[k] * RS[k] * tang
                        p = np.array([CX, CY]) + nrm * (RS[k] - BR)
            v = v / np.linalg.norm(v) * SP
        if record:
            frames.append((p.copy(), v.copy(), ph.copy(), k))
        if k >= n:
            return dict(events=events, frames=frames, end=f, escaped=True, left=0)
    return dict(events=events, frames=frames, end=END - 1, escaped=False, left=n - k)


def main(cfg, out):
    name = cfg["ball"]; K.setup(cfg, [name])
    lo, hi = cfg.get("escape_window", [cfg["clock_sec"] - 14, cfg["clock_sec"] - 1])
    want = cfg.get("result", "any")
    found = None
    for seed in range(cfg.get("seed", 1), cfg.get("seed", 1) + cfg.get("tries", 300)):
        r = sim(cfg, seed)
        ok_esc = r["escaped"] and lo * FPS <= r["end"] <= hi * FPS
        ok_trap = (not r["escaped"]) and r["left"] == 1
        brk = [e[0] for e in r["events"] if e[1] == "break"]
        # path variety: in every 10 s window the ball must hit the rings in at least 7 of 24 different directions
        walls = [(e[0], e[3]) for e in r["events"] if e[1] == "wall"]
        dull = False
        for w0 in range(0, max(1, r["end"] - 10 * FPS), 5 * FPS):
            bins = {int(((a + np.pi) / (2 * np.pi)) * 24) % 24 for fr, a in walls if w0 <= fr < w0 + 10 * FPS}
            if len(bins) < cfg.get("min_spread", 7):
                dull = True; break
        quiet = np.diff([0] + brk + [r["end"]]).max() / FPS  # longest stretch with no ring breaking
        ok_esc = ok_esc and quiet <= cfg.get("max_gap", 22); ok_trap = ok_trap and quiet <= cfg.get("max_gap", 22) + 6
        ok_esc = ok_esc and not dull; ok_trap = ok_trap and not dull
        ok = (want == "escape" and ok_esc) or (want == "trapped" and ok_trap) or (want == "any" and (ok_esc or ok_trap))
        if cfg.get("debug"):
            print(seed, round(r["end"] / FPS, 1), r["escaped"], r["left"], flush=True)
        if ok:
            found = seed; break
    if found is None:
        print("found None"); return
    r = sim(cfg, found, record=True)
    events, frames, end, escaped = r["events"], r["frames"], r["end"], r["escaped"]
    RS = radii(cfg); n = len(RS); BR = cfg["ball_r"]; GAP = gaps(cfg)
    TOT = end + 6 * FPS
    col = K.col01(name)
    rc = [colorsys.hsv_to_rgb(k / n * .85, .75, 1) for k in range(n)]
    # ---------- audio
    sounds = []; nk = 0; lastn = -99
    for e in events:
        fr = e[0] / 2
        if e[1] == "wall" and e[0] - lastn >= 4:
            sounds.append((fr, SG.note(cfg.get("song", "twinkle"), nk, 1), .45)); nk += 1; lastn = e[0]
        if e[1] == "break":
            sounds += [(fr, "pop", .9), (fr, "coin", .6)]
    sounds += [(end / 2 + 2, "jingle" if escaped else "boom", .9)] + ([(end / 2 + 8, "cheer", .6)] if escaped else [(end / 2, "horn", .7)])
    # ---------- static
    bg = K.background(AR, cfg["title"], cfg["rules"], None, shape="open", rule_y=262)
    from PIL import ImageDraw
    bg_s = K.to_surface(bg)
    L = K.Labels()
    end_line = cfg.get("end_line") or ("DID YOU THINK IT WOULD MAKE IT?" if escaped else "SO CLOSE. DID YOU CALL IT?")
    sp = C.spec(name); sp["win_text"] = f"{name} ESCAPED!" if escaped else f"{name} IS TRAPPED!"
    wins = []
    from PIL import Image
    for kk in range(9):
        im = Image.new("RGBA", (W, 260), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
        K.F.win_banner(dd, kk, 0, sp, end_line, y=130); wins.append(K.to_surface(im))
    vid = K.Video(out, sounds, TOT); cr = vid.cr
    P = K.Particles(3)
    flash = np.zeros(n); hurt = 0; ei = 0; trail = []
    for f in range(TOT):
        fs = min(f, end)
        pos, vel, ph, k = frames[fs]
        while ei < len(events) and events[ei][0] == f:
            e = events[ei]; ei += 1
            if e[1] == "wall":
                flash[e[2]] = 14; hurt = 8
                P.burst(pos[0], pos[1], rc[e[2]], 6, (1, 4), (8, 14))
            else:  # ring breaks into pieces all the way around
                rr = RS[e[2]]
                for t in np.linspace(0, 2 * np.pi, 46, endpoint=False):
                    P.burst(CX + math.cos(t) * rr, CY + math.sin(t) * rr, rc[e[2]], 2, (2, 6), (18, 34))
        cr.set_source_surface(bg_s[0], 0, 0); cr.paint()
        # rings
        cr.set_line_cap(1)
        for j in range(k, n):
            a0 = ph[j] + GAP[j] / 2; a1 = ph[j] - GAP[j] / 2 + 2 * np.pi
            fl = flash[j] / 14
            if fl > 0:
                cr.set_source_rgba(*rc[j], .5 * fl); cr.set_line_width(22); cr.arc(CX, CY, RS[j], a0, a1); cr.stroke()
            cr.set_source_rgb(*[c * (1 - fl) + fl for c in rc[j]]); cr.set_line_width(9); cr.arc(CX, CY, RS[j], a0, a1); cr.stroke()
        flash = np.maximum(0, flash - 1)
        # ball + trail
        if f <= end + (16 if escaped else 10):
            trail.append(pos.copy()); trail = trail[-14:]
            for t in range(1, len(trail)):
                cr.set_source_rgba(*col, .45 * t / len(trail)); cr.set_line_width(BR * 1.3 * t / len(trail))
                cr.move_to(*trail[t - 1]); cr.line_to(*trail[t]); cr.stroke()
            mood = "hurt" if hurt > 0 else ("happy" if (f >= end and escaped) else "neutral")
            if f >= end and not escaped: mood = "ko"
            C.paint(cr, name, pos[0], pos[1], BR, mood, (vel[0], vel[1]))
        hurt = max(0, hurt - 1)
        P.draw(cr)
        # HUD: clock + rings left
        if f < end or not escaped:
            secs = max(0, math.ceil((cfg["clock_sec"] * FPS - fs) / FPS)) if f < end else 0
            urgent = secs <= 10
            L.put(cr, f"{secs // 60}:{secs % 60:02d}", 96, W / 2, 400, (255, 80, 70, 255) if urgent else K.YELLOW, w=500)
        if f < end:
            L.put(cr, f"RINGS LEFT: {n - k}", 46, W / 2, 520, w=600)
        if f >= end:
            kk = f - end
            if kk == 0 and escaped:
                P.confetti(CX, CY, [col, (1, .83, .23), (1, 1, 1)])
            sc = min(1.0, kk / 16); sc = sc * (1.15 - .15 * sc)
            if sc > 0:
                cr.save(); cr.translate(CX, CY); cr.scale(sc, sc)
                C.paint(cr, name, 0, 0, 190, "happy" if escaped else "ko"); cr.restore()
            cr.set_source_rgb(9 / 255, 11 / 255, 20 / 255); cr.rectangle(0, 240, W, 330); cr.fill()
            cr.set_source_surface(wins[min(8, kk // 2)][0], 0, 270); cr.paint()
        vid.push()
    vid.close()
    print(json.dumps(dict(seed=found, end=round(end / FPS, 1), total=round(TOT / FPS, 1), escaped=escaped, rings_left=r["left"])))


if __name__ == "__main__":
    main(json.load(open(sys.argv[1])), sys.argv[2])
