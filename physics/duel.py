"""Ball League SWORD DUEL (2 balls, every hit makes your sword longer) and SWORD ROYALE (3 to 8 balls, last one standing).
Physics are weapon60.sim: equal speed, equal spin, equal damage, same rule for everyone, every time.
Usage: python3 physics/duel.py config.json out.mp4
Config: title, rules, balls ([names]), winner (name or "any"), arena, ball_r, sword, grow, spin, speed, dmg, seek,
        max_sec, finish_sec, max_gap, first_out, seed, tries, song, league, end_line
"""
import json, math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as K   # noqa: E402
from common import C, W, FPS  # noqa: E402
import songs as SG   # noqa: E402
import weapon60      # noqa: E402

# Carter, Dec 7: "oof" on every hit, Wilhelm scream when a ball bursts / is knocked out
OOF = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "library", "sounds", "oof.wav")
SCREAM = OOF.replace("oof.wav", "wilhelm.wav")


def main(cfg, out):
    names = cfg["balls"]; N = len(names)
    K.setup(cfg, names)
    cfg = dict(cfg); cfg["players"] = [{"name": n} for n in names]
    want = None if cfg.get("winner", "any") == "any" else names.index(cfg["winner"])
    lo, hi = cfg["finish_sec"]
    found = None
    for seed in range(cfg.get("seed", 1), cfg.get("seed", 1) + cfg.get("tries", 300)):
        ev, _, end, w = weapon60.sim(cfg, seed)
        if end is None:
            continue
        hits = [e[0] for e in ev if e[1] == "hit"]; outs = [e[0] for e in ev if e[1] == "out"]
        gaps = np.diff([0] + hits + [end]).max() / FPS
        ok = lo * FPS <= end <= hi * FPS and (want is None or w == want) and gaps <= cfg.get("max_gap", 8)
        if N > 2:
            ok = ok and outs[0] >= cfg.get("first_out", 12) * FPS
        if cfg.get("debug"):
            print(seed, round(end / FPS, 1), names[w], round(gaps, 1), ok, flush=True)
        if ok:
            found = seed; break
    if found is None:
        print("found None"); return
    events, frames, end, win = weapon60.sim(cfg, found, record=True)
    TOT = end + 6 * FPS
    AR = cfg["arena"]; BR = cfg["ball_r"]
    cols = [K.col01(n) for n in names]
    champ = K.champion()
    # ---------- audio
    sounds = []; nk = 0; lastn = -99
    for k, e in enumerate(events):
        fr = e[0] / 2
        if e[1] == "wall" and e[0] - lastn >= 5:
            sounds.append((fr, SG.note(cfg.get("song", "twinkle"), nk, 1), .45)); nk += 1; lastn = e[0]
        if e[1] == "hit":
            sounds.append((fr, "hit", .8))
            sounds.append((fr, f"file:{OOF}", .8))
        if e[1] == "clash": sounds.append((fr, "clack", .6))
        if e[1] == "out": sounds += [(fr, "boom", .5), (fr, f"file:{SCREAM}", 1.0)]
    sounds += [(end / 2 + 4, "jingle", .9), (end / 2 + 10, "cheer", .6)]
    # ---------- static
    if N == 2:
        bg = K.background(AR, cfg["title"], cfg["rules"], names)
    else:
        bg = K.background(AR, cfg["title"], cfg["rules"], None, rule_y=262)
    bg_s = K.to_surface(bg)
    L = K.Labels()
    loser = names[1 - win] if N == 2 else None
    wins_s = K.win_surfaces(names[win], K.end_line(cfg, names[win], loser))
    vid = K.Video(out, sounds, TOT); cr = vid.cr
    P = K.Particles(7)
    hurt = np.zeros(N); grin = np.zeros(N); ghost = np.zeros(N); ghost_pos = {}
    pops = []; callouts = []; ei = 0; trail = [[] for _ in range(N)]
    for f in range(TOT):
        fs = min(f, end)
        pos, ANG, HP, AL, LL = frames[fs]
        prev = frames[max(0, fs - 1)][0]
        while ei < len(events) and events[ei][0] == f:
            e = events[ei]; ei += 1
            if e[1] == "hit":
                hurt[e[3]] = 14; grin[e[2]] = 24
                pops.append([e[4][0], e[4][1] - BR - 20, f"-{cfg['dmg']}", 40])
                P.burst(e[4][0], e[4][1], (1, .3, .25), 18)
            elif e[1] == "clash":
                P.burst(e[4][0], e[4][1], (1, .9, .5), 14, (2, 7), (8, 16))
            elif e[1] == "wall":
                P.burst(pos[e[2]][0], pos[e[2]][1], cols[e[2]], 5, (1, 4), (8, 14))
            elif e[1] == "out":
                ghost[e[2]] = 40; ghost_pos[e[2]] = e[4]
                callouts.append([f"{names[e[2]]} IS OUT", e[2], 75])
                P.burst(e[4][0], e[4][1], cols[e[2]], 70, (2, 11), (25, 50))
        cr.set_source_surface(bg_s[0], 0, 0); cr.paint()
        # knocked-out balls fade out with X eyes where they fell
        for i in range(N):
            if ghost[i] > 0 and f < end:
                gx, gy = ghost_pos[i]
                C.paint(cr, names[i], gx, gy, BR, "ko", alpha=ghost[i] / 40 * .8)
        ghost = np.maximum(0, ghost - 1)
        for i in range(N):
            if not AL[i] or f >= end:
                trail[i] = []; continue
            u = np.array([math.cos(ANG[i]), math.sin(ANG[i])]); trail[i].append(pos[i] + u * (BR + LL[i])); trail[i] = trail[i][-8:]
            cr.save(); cr.rectangle(AR[0], AR[1], AR[2] - AR[0], AR[3] - AR[1]); cr.clip()
            for k in range(1, len(trail[i])):
                cr.set_source_rgba(*cols[i], .5 * k / len(trail[i])); cr.set_line_width(6 * k / len(trail[i]))
                cr.move_to(*trail[i][k - 1]); cr.line_to(*trail[i][k]); cr.stroke()
            cr.restore()
        for i in range(N):
            if not AL[i]:
                continue
            if f >= end and (i != win or f - end > 16):
                continue
            cr.save(); cr.rectangle(AR[0], AR[1], AR[2] - AR[0], AR[3] - AR[1]); cr.clip()  # blades never poke through the wall
            weapon60.draw_sword(cr, pos[i], ANG[i], BR, LL[i], cols[i]); cr.restore()
            mood = "hurt" if hurt[i] > 0 else "happy" if grin[i] > 0 else "neutral"
            if f >= end: mood = "happy"
            lk = pos[i] - prev[i]
            C.paint(cr, names[i], pos[i][0], pos[i][1], BR, mood, (lk[0], lk[1]), crown=(names[i] == champ))
            if hurt[i] > 0:
                cr.set_source_rgba(1, .15, .1, hurt[i] / 14 * .4); cr.arc(pos[i][0], pos[i][1], BR, 0, 6.283); cr.fill()
            if f < end:
                cr.set_source_rgba(0, 0, 0, .78); cr.arc(pos[i][0], pos[i][1] + BR + 4, 27, 0, 6.283); cr.fill()
                L.put(cr, str(int(HP[i])), 36, pos[i][0], pos[i][1] + BR + 4, w=160)
        hurt = np.maximum(0, hurt - 1); grin = np.maximum(0, grin - 1)
        P.draw(cr)
        keep = []
        for q in pops:
            q[1] -= 1.2; q[3] -= 1
            if q[3] > 0:
                L.put(cr, q[2], 40, q[0], q[1], (255, 70, 60, 255), w=200, alpha=min(1, q[3] / 15)); keep.append(q)
        pops = keep
        # ---------- HUD
        if N == 2:
            for i in range(2):
                x0 = 60 if i == 0 else 560; y0 = 468
                cr.set_source_rgb(.04, .05, .07); cr.rectangle(x0, y0, 460, 56); cr.fill()
                cr.set_source_rgb(*cols[i]); cr.rectangle(x0 if i == 0 else x0 + 460 * (1 - HP[i] / 100), y0, 460 * HP[i] / 100, 56); cr.fill()
                cr.set_source_rgb(1, 1, 1); cr.set_line_width(3); cr.rectangle(x0, y0, 460, 56); cr.stroke()
                L.put(cr, f"{int(HP[i])} HP", 40, x0 + 230, y0 + 28, w=300)
                if cfg.get("grow"):
                    hits_ = round((LL[i] - cfg["sword"]) / cfg["grow"])
                    L.put(cr, f"HITS LANDED: {hits_}", 32, x0 + 230, y0 + 92, K.YELLOW, w=460)
        else:
            gap = 980 / N; rr = min(40, gap * .36)
            for i in range(N):
                cx = 50 + gap * i + gap / 2
                C.paint(cr, names[i], cx, 350, rr, "neutral" if AL[i] else "ko", crown=(names[i] == champ), alpha=1 if AL[i] else .35)
                L.put(cr, names[i], K.rd.fit_text(names[i], gap - 14, int(min(26, gap * .2))), cx, 412, tuple(int(c * 255) for c in cols[i]) + (255,), w=200, alpha=1 if AL[i] else .4)
                bw = gap - 22
                cr.set_source_rgb(.04, .05, .07); cr.rectangle(cx - bw / 2, 438, bw, 18); cr.fill()
                cr.set_source_rgb(*cols[i]); cr.rectangle(cx - bw / 2, 438, bw * HP[i] / 100, 18); cr.fill()
                cr.set_source_rgb(1, 1, 1); cr.set_line_width(2); cr.rectangle(cx - bw / 2, 438, bw, 18); cr.stroke()
            L.put(cr, f"BALLS LEFT: {int(AL.sum())}", 44, W / 2, 520, K.YELLOW, w=600)
        keep = []
        for co in callouts:
            co[2] -= 1
            if co[2] > 0 and f < end:
                L.put(cr, co[0], 64, W / 2, AR[1] + 60, tuple(int(c * 255) for c in cols[co[1]]) + (255,), w=1000, alpha=min(1, co[2] / 15)); keep.append(co)
        callouts = keep
        if f >= end:
            if f == end:
                P.confetti(W / 2, (AR[1] + AR[3]) / 2, [cols[win], (1, .83, .23), (1, 1, 1)])
            K.winner_finale(cr, f - end, names[win], AR, wins_s, crown=(names[win] == champ))
        vid.push()
    vid.close()
    order = [names[e[2]] for e in events if e[1] == "out"] + [names[win]]
    print(json.dumps(dict(seed=found, end=round(end / FPS, 1), total=round(TOT / FPS, 1), winner=names[win],
                          loser=loser, finish_order_last_to_first=order)))


if __name__ == "__main__":
    main(json.load(open(sys.argv[1])), sys.argv[2])
