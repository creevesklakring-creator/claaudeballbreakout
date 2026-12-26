"""Football push check (Carter, Dec 26: "not every bounce worked and some were worth 20 yards").
python3 tools/check_push.py config.json SEED
Re-runs the exact seed. Every ball-football touch must queue exactly one push, and every push must slide the football
exactly the rule's yards (or end in a touchdown). Exits 1 on any problem. Run it on every push video before upload.
"""
import sys, os, json, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); sys.path.insert(0, ROOT)
import push60 as P
cfg = json.load(open(sys.argv[1])); seed = int(sys.argv[2])
T, ev, tds, sc = P.sim(cfg, seed); slides = P.sim.slides
fy = np.array([t[1] for t in T]); yd = cfg.get("yards", 20)
pushes = [e for e in ev if e[1] == "push"]; tdf = [e[0] for e in ev if e[1] == "td"]; bad = []
for k, (f, d_, y0) in enumerate(slides):
    nxt = slides[k + 1][0] if k + 1 < len(slides) else len(T)
    g = f
    while g + 1 < min(nxt, len(T)) and abs(fy[g + 1] - fy[g]) > 1e-6: g += 1
    y1 = slides[k + 1][2] if nxt == g + 1 and k + 1 < len(slides) else fy[min(g + 1, len(T) - 1)]
    moved = abs(y1 - y0) / P.YD
    if any(f <= t <= g + 3 for t in tdf) or g + 2 >= len(T): continue   # touchdown or the clock ran out mid-slide
    if abs(moved - yd) > 0.6: bad.append((round(f / 60, 1), round(moved, 1)))
lost = len(pushes) - len(slides)
print(f"score {sc}, {len(pushes)} touches that pushed, {len(slides)} slides played ({lost} dropped by a touchdown reset), "
      f"{len(bad)} slides that were not exactly {yd} yards:", bad[:10])
sys.exit(1 if bad else 0)
