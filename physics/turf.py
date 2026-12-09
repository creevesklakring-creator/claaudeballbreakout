"""Ball League TURF WAR (60fps). Two characters paint whatever they touch; most turf at 0:00 wins.
Same physics as turf60.py (shared sim), league look: reactive faces, records, crown on the champ.
Usage: python3 physics/turf.py config.json out.mp4
Config: title, rules, left, right (roster names), winner (any|left|right), play_sec, outro_sec, ball_r, speed,
        seed, tries, win_share, song, league (true = counts in standings), end_line (optional)
"""
import json, math, sys, os
import numpy as np
import cairo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as K   # noqa: E402
from common import C, F, rd, W, FPS  # noqa: E402
import songs as SG   # noqa: E402
import turf60        # noqa: E402

AR = turf60.AR
GW, GH, CELL = turf60.GW, turf60.GH, turf60.CELL


def angles_ok(seed, min_deg):
    """Same rng draws as turf60.sim: start angles must be at least min_deg away from both axes."""
    import numpy as np
    rng = np.random.default_rng(seed)
    rng.uniform(-90, 90, (2, 2))
    th = np.degrees(rng.uniform(0, 2 * np.pi, 2)) % 90
    return all(min_deg <= a <= 90 - min_deg for a in th)


def main(cfg, out):
    names = [cfg["left"], cfg["right"]]
    K.setup(cfg, names)
    wins = [0, 1] if cfg.get("winner", "any") == "any" else [0 if cfg["winner"] == "left" else 1]
    END = int(cfg["play_sec"] * FPS); TOT = END + int(cfg.get("outro_sec", 6) * FPS)
    lo, hi = cfg.get("win_share", (.52, .60))
    found = None
    for seed in range(cfg.get("seed", 1), cfg.get("seed", 1) + cfg.get("tries", 200)):
        if not angles_ok(seed, cfg.get("min_angle_deg", 25)):
            continue  # motion check: skip near-horizontal/vertical starts that ping-pong on one line
        hist, _, _ = turf60.sim(cfg, seed)
        win = 0 if hist[-1][0] > hist[-1][1] else 1
        if win not in wins:
            continue
        fw, fl = hist[-1][win], hist[-1][1 - win]
        share = fw / max(fw + fl, 1e-9)
        led = any(hist[f][1 - win] > hist[f][win] + .04 for f in range(int(.3 * END), int(.8 * END)))
        if fw > fl and lo <= share <= hi and led:
            found = seed; break
    if found is None:
        print("found None"); return
    hist, events, frames = turf60.sim(cfg, found, record=True)
    win = 0 if hist[-1][0] > hist[-1][1] else 1
    R = cfg["ball_r"]
    cols8 = [np.array(rd.lighten(rd.hexc(C.ROSTER[n]["color"]), .05)[:3], np.float32) for n in names]
    pc = [tuple(c / 255) for c in cols8]
    champ = K.champion()
    # ---------- audio: one song note per wall bounce, clack on clashes, whoosh on lead changes
    sounds = []; lastn = -99; nk = 0; lead = None
    for fr, kind, i in events:
        if kind == "wall" and fr - lastn >= 5:
            sounds.append((fr / 2, SG.note(cfg.get("song", "twinkle"), nk, 1), .45)); lastn = fr; nk += 1
        if kind == "clash":
            sounds.append((fr / 2, "clack", .8))
    lead_changes = []
    for f, (a, b) in enumerate(hist):
        cur = 0 if a > b + .005 else 1 if b > a + .005 else lead
        if lead is not None and cur != lead and f > 2 * FPS:
            sounds.append((f / 2, "whoosh", .5)); lead_changes.append(f)
        lead = cur
    sounds += [(END / 2, "horn", .7), (END / 2 + 6, "jingle", .9), (END / 2 + 12, "cheer", .6)]
    # ---------- static
    bg = K.background(AR, cfg["title"], cfg["rules"], names)
    bg_s = K.to_surface(bg)
    L = K.Labels()
    wins_s = K.win_surfaces(names[win], K.end_line(cfg, names[win], names[1 - win]))
    vid = K.Video(out, sounds, TOT); cr = vid.cr
    P = K.Particles()
    hurt = np.zeros(2); ev_i = 0
    for f in range(TOT):
        fs = min(f, END - 1)
        pos, own = frames[fs]
        prev = frames[max(0, fs - 1)][0]
        while ev_i < len(events) and events[ev_i][0] <= fs and f < END:
            fr, kind, i = events[ev_i]; ev_i += 1
            if kind == "clash":
                hurt[:] = 14
                mid = (pos[0] + pos[1]) / 2
                P.burst(mid[0], mid[1], (1, .95, .6), 22, (3, 9))
            elif kind == "wall":
                P.burst(pos[i][0], pos[i][1], pc[i], 6, (1, 4), (8, 14))
        cr.set_source_surface(bg_s[0], 0, 0); cr.paint()
        rgba = np.zeros((GH, GW, 4), np.uint8)
        for i in range(2):
            m = own == i
            rgba[m, 0] = cols8[i][2]; rgba[m, 1] = cols8[i][1]; rgba[m, 2] = cols8[i][0]; rgba[m, 3] = 255
        ps = cairo.ImageSurface.create_for_data(memoryview(rgba), cairo.FORMAT_ARGB32, GW, GH, GW * 4)
        cr.save(); cr.translate(AR[0], AR[1]); cr.scale(CELL, CELL)
        pat = cairo.SurfacePattern(ps); pat.set_filter(cairo.FILTER_BILINEAR)
        cr.set_source(pat); cr.rectangle(0, 0, GW, GH); cr.clip(); cr.paint_with_alpha(.85); cr.restore()
        # share bar + clock
        s0, s1 = hist[fs]
        bx0, bx1, by, bh = AR[0] - 8, AR[2] + 8, 468, 64
        cr.set_source_rgb(.03, .04, .06); cr.rectangle(bx0, by, bx1 - bx0, bh); cr.fill()
        cr.set_source_rgb(*pc[0]); cr.rectangle(bx0, by, (bx1 - bx0) * s0, bh); cr.fill()
        cr.set_source_rgb(*pc[1]); cr.rectangle(bx1 - (bx1 - bx0) * s1, by, (bx1 - bx0) * s1, bh); cr.fill()
        cr.set_source_rgb(1, 1, 1); cr.set_line_width(3); cr.rectangle(bx0, by, bx1 - bx0, bh); cr.stroke()
        cr.set_source_surface(L(f"{s0 * 100:.1f}%", 38, anchor="lm"), bx0 + 6, by + bh / 2 - 34); cr.paint()
        cr.set_source_surface(L(f"{s1 * 100:.1f}%", 38, anchor="rm"), bx1 - 406, by + bh / 2 - 34); cr.paint()
        if f < END:
            secs = math.ceil((END - f) / FPS)
            L.put(cr, f"{secs // 60}:{secs % 60:02d}", 52, W / 2, 582, K.YELLOW)
        # balls with live faces
        for i in range(2):
            if f >= END and ((i != win and f - END > 20) or (i == win and f - END > 16)):
                continue
            al = 1 if (f < END or i == win) else max(0, 1 - (f - END) / 20)
            mine, theirs = hist[fs][i], hist[fs][1 - i]
            mood = "hurt" if hurt[i] > 0 else ("happy" if mine > theirs + .01 else "neutral")
            if f >= END:
                mood = "happy" if i == win else "ko"
            look = pos[i] - prev[i]
            C.paint(cr, names[i], pos[i][0], pos[i][1], R, mood, (look[0], look[1]), crown=(names[i] == champ), alpha=al)
        hurt = np.maximum(0, hurt - 1)
        P.draw(cr)
        if f >= END:
            if f == END:
                P.confetti(W / 2, (AR[1] + AR[3]) / 2, [pc[win], (1, .83, .23), (1, 1, 1)])
            K.winner_finale(cr, f - END, names[win], AR, wins_s, crown=(names[win] == champ))
        vid.push()
    vid.close()
    print(json.dumps(dict(seed=found, total=round(TOT / FPS, 1), winner=names[win], loser=names[1 - win],
                          final=[round(x * 100, 1) for x in hist[-1]], lead_changes=len(lead_changes))))


if __name__ == "__main__":
    main(json.load(open(sys.argv[1])), sys.argv[2])
