def stink(d, x, y, t, col=(140, 180, 70)):
    for i in range(3):
        xx = x - 50 + i * 50; yy = y - ((t * 80 + i * 30) % 110)
        d.arc((xx - 18, yy - 36, xx + 18, yy + 36), 270, 90, fill=col, width=7)
def splat(d, x, y, s=1.0):
    C = (110, 70, 35); O = (60, 35, 15)
    for (ox, oy, r) in ((0, 0, 46), (-50, -20, 22), (48, -26, 20), (-36, 36, 18), (44, 34, 16), (0, -52, 14), (64, 6, 10), (-66, 4, 10)):
        d.ellipse((x + (ox - r) * s, y + (oy - r) * s, x + (ox + r) * s, y + (oy + r) * s), fill=C, outline=O, width=max(2, int(3 * s)))
def throw(d, x0, y0, x1, y1, t, t0, dur=0.7, s=0.6, arc=260):
    if t < t0: return False
    if t >= t0 + dur: splat(d, x1, y1, s * 1.3); return True
    f = (t - t0) / dur; x = x0 + (x1 - x0) * f; y = y0 + (y1 - y0) * f - arc * 4 * f * (1 - f)
    turd(d, x, y, s); return False
def bench(d, y=1640, col=(60, 60, 70)):
    d.rectangle((60, y, 1020, y + 60), fill=col, outline=BK, width=6)
    for x in (120, 960): d.rectangle((x - 14, y + 60, x + 14, y + 200), fill=col, outline=BK, width=4)
def head(x, sc, fb=None): return sp(x, FB if fb is None else fb, sc, 450, 160)[:2]
def chest(x, sc, fb=None): return sp(x, FB if fb is None else fb, sc, 450, 640)[:2]
