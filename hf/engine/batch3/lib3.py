FB = 1850
def player(num, skin, shirt, numcol=WHITE, stroke=(20, 20, 20), pants=WHITE, hair=(25, 18, 12), style='short', beard='none', big=False, trim=None):
    return dict(skin=skin, hair=hair, hairstyle=style, beard=beard, outfit='jersey', num=num, big=big, shirt=shirt, pants=pants, numcol=numcol, numstroke=stroke, trim=trim or stroke)
def civ(skin, hair=(60, 45, 30), style='short', beard='none', outfit='shirt'):
    return dict(skin=skin, hair=hair, hairstyle=style, beard=beard, outfit=outfit, num='')
def coach(skin, shirt, hair=(60, 45, 30), style='short', beard='none', pants=(60, 60, 70)):
    return dict(skin=skin, hair=hair, hairstyle=style, beard=beard, outfit='jersey', num='', big=False, shirt=shirt, pants=pants, numcol=WHITE, numstroke=shirt, trim=shirt)
def P(img, key, x, sc=0.62, fb=None, angle=0, **kw):
    put(img, ch(key, **kw), x, FB if fb is None else fb, sc, angle=angle); return ImageDraw.Draw(img)
def beat(t, seq):
    cur = seq[0][1]
    for tt, f in seq:
        if t >= tt: cur = f
    return cur
def clinic_bg():
    im = grad((225, 240, 245), (195, 215, 225)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(160, 175, 185)); return im
def office_bg():
    im = grad((150, 120, 95), (110, 85, 65)); d = ImageDraw.Draw(im)
    for i in range(6): d.rectangle((i * 190 + 20, 880, i * 190 + 170, 1500), outline=(95, 70, 50), width=6)
    d.rectangle((0, 1560, W, H), fill=(70, 45, 30)); return im
def night_bg(ground=(40, 50, 40)):
    im = grad((15, 18, 40), (35, 40, 75)); d = ImageDraw.Draw(im)
    for i in range(60): d.ellipse(((i * 131) % W, (i * 71) % 850, (i * 131) % W + 5, (i * 71) % 850 + 5), fill=(240, 240, 255))
    d.ellipse((800, 760, 940, 900), fill=(245, 240, 210))
    d.rectangle((0, 1500, W, H), fill=ground); return im
def hotel_bg():
    im = grad((200, 180, 160), (170, 150, 130)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1560, W, H), fill=(120, 90, 80)); return im
def sweat(d, cx, fb, sc, t, col=(170, 210, 250), n=6):
    hx, hy, S = sp(cx, fb, sc, 450, 300)
    for i in range(n):
        ph = (t * 1.2 + i / n) % 1; x = hx + (-150 + i * 60) * S
        d.ellipse((x - 8, hy + ph * 260 * S, x + 8, hy + ph * 260 * S + 20), fill=col, outline=(90, 130, 180), width=2)
def heat(d, cx, fb, sc, t, col=(255, 120, 60)):
    hx, hy, S = sp(cx, fb, sc, 450, 80)
    for i in range(4):
        ph = (t * 1.5 + i / 4) % 1; x = hx + (i - 1.5) * 70 * S
        d.line([(x + math.sin(ph * 8 + j) * 12, hy - ph * 120 - j * 22) for j in range(6)], fill=col, width=7)
def flies(d, x, y, t, n=5):
    for i in range(n):
        a = t * 4 + i * 1.3; fx, fy = x + math.cos(a) * 70, y + math.sin(a * 1.3) * 40
        d.ellipse((fx - 6, fy - 6, fx + 6, fy + 6), fill=(20, 20, 20)); d.ellipse((fx - 10, fy - 12, fx, fy - 2), fill=(220, 230, 240))
def frog(d, x, y, s=1.0, t=0, bandage=False, col=(70, 170, 70)):
    y += math.sin(t * 3 + x) * 4 * s
    d.ellipse((x - 60 * s, y - 30 * s, x + 60 * s, y + 40 * s), fill=col, outline=(30, 80, 30), width=max(2, int(4 * s)))
    for ex in (-30, 30):
        d.ellipse((x + ex * s - 20 * s, y - 55 * s, x + ex * s + 20 * s, y - 15 * s), fill=col, outline=(30, 80, 30), width=max(2, int(3 * s)))
        d.ellipse((x + ex * s - 10 * s, y - 45 * s, x + ex * s + 10 * s, y - 25 * s), fill=WHITE); d.ellipse((x + ex * s - 5 * s, y - 40 * s, x + ex * s + 5 * s, y - 30 * s), fill=(20, 20, 20))
    d.arc((x - 30 * s, y - 10 * s, x + 30 * s, y + 20 * s), 20, 160, fill=(30, 80, 30), width=max(2, int(4 * s)))
    if bandage: d.rectangle((x - 20 * s, y + 20 * s, x + 20 * s, y + 34 * s), fill=(240, 210, 180), outline=(150, 120, 90))
def bee(d, x, y, s=1.0):
    d.ellipse((x - 18 * s, y - 12 * s, x + 18 * s, y + 12 * s), fill=(250, 200, 30), outline=(20, 20, 20), width=2)
    for k in (-6, 4): d.line((x + k * s, y - 11 * s, x + k * s, y + 11 * s), fill=(20, 20, 20), width=max(2, int(4 * s)))
    d.ellipse((x - 10 * s, y - 26 * s, x + 6 * s, y - 8 * s), fill=(220, 235, 250))
def jar(d, x, y, s=1.0, col=(240, 170, 30), lab="HONEY"):
    d.rounded_rectangle((x - 60 * s, y - 80 * s, x + 60 * s, y + 70 * s), int(20 * s), fill=col, outline=(120, 80, 10), width=max(2, int(5 * s)))
    d.rectangle((x - 50 * s, y - 100 * s, x + 50 * s, y - 78 * s), fill=(150, 100, 40))
    if lab: text(d, (x, y), lab, F(FA, int(28 * s)), fill=(90, 50, 0), stroke=0)
def cooler(d, x, y, s=1.0, col=(240, 120, 30)):
    d.rounded_rectangle((x - 120 * s, y - 80 * s, x + 120 * s, y + 80 * s), int(14 * s), fill=col, outline=(90, 40, 10), width=max(2, int(6 * s)))
    d.rectangle((x - 125 * s, y - 95 * s, x + 125 * s, y - 70 * s), fill=WHITE, outline=(90, 40, 10), width=4)
def couch(d, x, y, w=600, col=(110, 80, 60)):
    d.rounded_rectangle((x - w / 2, y - 60, x + w / 2, y + 40), 20, fill=col, outline=(50, 35, 25), width=6)
def bench(d, y=1640):
    d.rectangle((60, y, 1020, y + 50), fill=(130, 90, 55), outline=(60, 40, 20), width=5)
def flag(d, x, y, t, k=0):
    yy = y + ((t * 2 + k * 0.3) % 1) * 200
    d.rectangle((x - 30, yy - 20, x + 30, yy + 20), fill=(250, 210, 0), outline=(120, 100, 0), width=3)
def speedlines(d, x, y, t):
    for i in range(6):
        yy = y + i * 50; ph = (t * 4 + i * 0.3) % 1; d.line((x - 120 - ph * 200, yy, x - 30 - ph * 200, yy), fill=WHITE, width=8)
def counter(d, s, col=(80, 230, 120), y0=880, w=700):
    board(d, [(s, col)], y0=y0, w=w)
def rip(d, x, y, t):
    for i in range(6):
        a = i * 1.05 + t; d.line((x + math.cos(a) * 30, y + math.sin(a) * 30, x + math.cos(a) * 80, y + math.sin(a) * 80), fill=(255, 230, 90), width=6)
def chest_skin(d, cx, fb, sc, skin, hair=None, nips=True, t=0):
    x0, y0, S = sp(cx, fb, sc, 450 - 160, 600); x1, y1, _ = sp(cx, fb, sc, 450 + 160, 900)
    d.rectangle((x0, y0, x1, y1), fill=skin)
    pts = [((x0 + x1) / 2 - 75 * S, y0 + 110 * S), ((x0 + x1) / 2 + 75 * S, y0 + 110 * S)]
    if nips:
        for (nx, ny) in pts: d.ellipse((nx - 14 * S, ny - 14 * S, nx + 14 * S, ny + 14 * S), fill=(150, 90, 80))
    return pts
DREADS = {}
def dread_hair(d, cx, fb, sc, t=0, tip=None, length=360, n=9, col=(40, 26, 16)):
    S = sc * 1.25; hx, hy, _ = sp(cx, fb, sc, 450, 330)
    for i in range(n):
        a = math.radians(195 + i * (150 / (n - 1)))
        x0, y0 = hx + math.cos(a) * 205 * S, hy + math.sin(a) * 190 * S
        side = -1 if i < n / 2 else 1
        L = length * S
        pts = [(x0 + side * (abs(math.cos(a)) * 30 * S + f * 45 * S) + math.sin(f * 4 + t * 2 + i) * 6 * S, y0 + f * L) for f in [q / 8 for q in range(9)]]
        d.line(pts, fill=(15, 10, 5), width=int(34 * S)); d.line(pts, fill=col, width=int(26 * S))
        tx, ty = pts[-1]
        d.ellipse((tx - 16 * S, ty - 26 * S, tx + 16 * S, ty + 12 * S), fill=tip or col, outline=(15, 10, 5), width=max(2, int(3 * S)))
def P(img, key, x, sc=0.62, fb=None, angle=0, **kw):
    fb = FB if fb is None else fb
    if key in DREADS and angle == 0:
        o = DREADS[key]; dread_hair(ImageDraw.Draw(img), x, fb, sc, tip=o.get('tip'), length=o.get('len', 360), col=o.get('col', (40, 26, 16)))
    put(img, ch(key, **kw), x, fb, sc, angle=angle); return ImageDraw.Draw(img)
def stethoscope(d, cx, fb, sc):
    x, y, S = sp(cx, fb, sc, 450, 600)
    d.arc((x - 110 * S, y - 60 * S, x + 110 * S, y + 160 * S), 200, 340, fill=(60, 60, 70), width=max(3, int(10 * S)))
    d.line((x + 90 * S, y + 20 * S, x + 70 * S, y + 180 * S), fill=(60, 60, 70), width=max(3, int(10 * S)))
    d.ellipse((x + 45 * S, y + 170 * S, x + 100 * S, y + 225 * S), fill=(190, 190, 200), outline=(60, 60, 70), width=max(2, int(5 * S)))
def nightcap(d, cx, fb, sc, col):
    x, y, S = sp(cx, fb, sc, 450, 170)
    d.polygon([(x - 210 * S, y + 30 * S), (x + 210 * S, y + 30 * S), (x + 260 * S, y - 180 * S)], fill=col, outline=(20, 20, 20))
    d.ellipse((x + 230 * S, y - 210 * S, x + 290 * S, y - 150 * S), fill=WHITE, outline=(20, 20, 20), width=3)
    d.rounded_rectangle((x - 220 * S, y + 10 * S, x + 220 * S, y + 60 * S), int(20 * S), fill=WHITE, outline=(20, 20, 20), width=3)
def santa(d, cx, fb, sc):
    nightcap(d, cx, fb, sc, (210, 30, 40))
def mug(d, x, y, s=1.0, col=(240, 225, 170)):
    d.rounded_rectangle((x - 40 * s, y - 50 * s, x + 40 * s, y + 50 * s), int(10 * s), fill=(200, 40, 40), outline=(20, 20, 20), width=4)
    d.arc((x + 25 * s, y - 25 * s, x + 70 * s, y + 25 * s), 270, 90, fill=(20, 20, 20), width=int(10 * s)); d.ellipse((x - 36 * s, y - 58 * s, x + 36 * s, y - 42 * s), fill=col)
def car(d, x, y, col=(60, 120, 200), s=1.0):
    d.rounded_rectangle((x - 120 * s, y - 50 * s, x + 120 * s, y + 30 * s), int(20 * s), fill=col, outline=(20, 20, 20), width=5)
    d.rounded_rectangle((x - 70 * s, y - 95 * s, x + 70 * s, y - 40 * s), int(16 * s), fill=(170, 210, 240), outline=(20, 20, 20), width=5)
    for k in (-1, 1): d.ellipse((x + k * 75 * s - 30 * s, y + 5 * s, x + k * 75 * s + 30 * s, y + 65 * s), fill=(20, 20, 20))
def notes(d, t, y=1130, n=5, x0=360, gap=140):
    for i in range(n):
        nx, ny = x0 + i * gap, y + math.sin(t * 4 + i) * 40
        d.ellipse((nx - 26, ny - 18, nx + 26, ny + 18), fill=WHITE, outline=(20, 20, 20), width=4); d.line((nx + 22, ny, nx + 22, ny - 90), fill=WHITE, width=8); d.line((nx + 22, ny - 90, nx + 55, ny - 60), fill=WHITE, width=8)
def chestpt(cx, fb, sc, s):
    return sp(cx, fb, sc, 450 + s * 75, 690)
def drip(d, x, y, t, col, S=1.0, n=3):
    for i in range(n):
        ph = (t * 1.2 + i / n) % 1; d.ellipse((x - 9 * S, y + ph * 160 * S, x + 9 * S, y + ph * 160 * S + 22 * S), fill=col)
def snow(d, t, n=50):
    for i in range(n):
        x = (i * 137 + math.sin(t + i) * 30) % W; y = (i * 211 + t * 150) % H; d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=WHITE)
def vote2(d, q, a, b):
    d.rounded_rectangle((60, 860, 1020, 1110), 30, fill=WHITE, outline=(20, 20, 20), width=6)
    f = 54
    while d.textlength(q, font=F(FL, f)) > 900: f -= 2
    text(d, (540, 920), q, F(FL, f), fill=(20, 20, 20), stroke=0)
    d.rounded_rectangle((90, 980, 520, 1080), 20, fill=(40, 170, 70)); text(d, (305, 1030), a, F(FL, 46), fill=WHITE, stroke=0)
    d.rounded_rectangle((560, 980, 990, 1080), 20, fill=(210, 40, 50)); text(d, (775, 1030), b, F(FL, 46), fill=WHITE, stroke=0)
def backview(img, key, cx, fb, sc, t=0, sag=0.0, hairy=False, censor=False, shake=False):
    d = ImageDraw.Draw(img); S = sc * 1.25; c = CHARS[key]; sk = c['skin']
    if shake: cx += math.sin(t * 9) * 6 * S
    P_ = lambda sx, sy: sp(cx, fb, sc, sx, sy)[:2]
    O = (20, 20, 20); w = max(2, int(6 * S)); top = 820 + sag * 110
    for sx in (-1, 1):
        x0, y0 = P_(450 + sx * 65 - 48, 900); x1, y1 = P_(450 + sx * 65 + 48, 1060); d.rounded_rectangle((x0, y0, x1, y1), int(30 * S), fill=c['pants'], outline=O, width=w)
        x0, y0 = P_(450 + sx * 65 - 62, 1040); x1, y1 = P_(450 + sx * 65 + 66, 1092); d.rounded_rectangle((x0, y0, x1, y1), int(22 * S), fill=(20, 20, 20))
    if sag > 0:
        for sx in (-1, 1):
            x0, y0 = P_(450 + sx * 62 - 85, 780); x1, y1 = P_(450 + sx * 62 + 85, 980); d.ellipse((x0, y0, x1, y1), fill=sk, outline=O, width=w)
        if hairy:
            rnd = random.Random(9)
            for _ in range(30):
                hx, hy = P_(450 + rnd.choice([-1, 1]) * rnd.uniform(20, 120), rnd.uniform(790, top)); d.line((hx, hy, hx + rnd.uniform(-8, 8) * S, hy - 14 * S), fill=(40, 30, 20), width=max(2, int(4 * S)))
    if sag > 0:
        x0, y0 = P_(450, 800); x1, y1 = P_(450, top); d.line((x0, y0, x1, y1), fill=O, width=max(3, int(7 * S)))
    x0, y0 = P_(318, top); x1, y1 = P_(582, 1000); d.rounded_rectangle((x0, y0, x1, y1), int(30 * S), fill=c['pants'], outline=O, width=w)
    if censor and sag > 0.5:
        x0, y0 = P_(330, 800); x1, y1 = P_(570, 850); d.rectangle((x0, y0, x1, y1), fill=(10, 10, 10)); text(d, ((x0 + x1) / 2, (y0 + y1) / 2), "CENSORED", F(FA, max(12, int(36 * S))), fill=WHITE, stroke=0)
    x0, y0 = P_(320, 560); x1, y1 = P_(580, 790); d.rounded_rectangle((x0, y0, x1, y1), int(60 * S), fill=c['shirt'], outline=O, width=w)
    for sx in (-1, 1):
        x0, y0 = P_(450 + sx * 140 - 40, 580); x1, y1 = P_(450 + sx * 140 + 40, 770); d.rounded_rectangle((x0, y0, x1, y1), int(38 * S), fill=c['shirt'], outline=O, width=w)
        x0, y0 = P_(450 + sx * 140 - 42, 740); x1, y1 = P_(450 + sx * 140 + 42, 820); d.ellipse((x0, y0, x1, y1), fill=sk, outline=O, width=w)
        x0, y0 = P_(450 + sx * 140 - 40, 690); x1, y1 = P_(450 + sx * 140 + 40, 710); d.rectangle((x0, y0, x1, y1), fill=c.get('trim', WHITE))
    if c.get('num'):
        nx, ny = P_(450, 675); text(d, (nx, ny), c['num'], F(FA, max(12, int(160 * S))), fill=c.get('numcol', WHITE), stroke=max(1, int(6 * S)), sfill=c.get('numstroke', (20, 20, 20)))
    x0, y0 = P_(395, 480); x1, y1 = P_(505, 580); d.rounded_rectangle((x0, y0, x1, y1), int(25 * S), fill=sk)
    for sx in (-1, 1):
        x0, y0 = P_(450 + sx * 205 - 40, 300); x1, y1 = P_(450 + sx * 205 + 40, 390); d.ellipse((x0, y0, x1, y1), fill=sk, outline=O, width=w)
    x0, y0 = P_(250, 120); x1, y1 = P_(650, 540); d.ellipse((x0, y0, x1, y1), fill=sk, outline=O, width=w)
    x0, y0 = P_(258, 120); x1, y1 = P_(642, 480); d.chord((x0, y0, x1, y1), 180, 360, fill=c['hair'])
    return d
def tvframe(d, live=True):
    d.rounded_rectangle((30, 820, 1050, 1880), 30, outline=(20, 20, 20), width=24)
    if live: d.rounded_rectangle((70, 860, 250, 940), 14, fill=(210, 30, 40)); text(d, (160, 900), "LIVE", F(FL, 56), fill=WHITE, stroke=0)
def podium_bg(col=(40, 40, 50), wall=(70, 80, 100)):
    im = grad(wall, (40, 45, 60)); d = ImageDraw.Draw(im)
    for i in range(0, W, 180):
        for j in range(200, 1300, 180): d.rounded_rectangle((i + 20, j, i + 160, j + 140), 10, outline=(110, 120, 140), width=4)
    return im
def podium(d, x=540, y=1500, col=(40, 40, 50), w=360):
    d.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2 - 30, H), (x - w / 2 + 30, H)], fill=col, outline=(20, 20, 20))
    for k in (-1, 1): d.line((x + k * 40, y, x + k * 70, y - 120), fill=(30, 30, 30), width=8); d.ellipse((x + k * 70 - 18, y - 150, x + k * 70 + 18, y - 110), fill=(30, 30, 30))
def navelpt(cx, fb, sc): return sp(cx, fb, sc, 450, 870)
def cordhand(d, cx, fb, sc, t, tx, ty, col=(235, 190, 190), skin=(245, 225, 215)):
    x0, y0, S = navelpt(cx, fb, sc); pts = []
    for i in range(30):
        f = i / 29; x = x0 + (tx - x0) * f + math.sin(f * 9 + t * 4) * 30 * S * (1 - abs(f - 0.5) * 1.2); y = y0 + (ty - y0) * f + math.sin(f * 3.14) * 120 * S
        pts.append((x, y))
    d.line(pts, fill=(120, 70, 80), width=max(4, int(30 * S))); d.line(pts, fill=col, width=max(3, int(22 * S)))
    r = 34 * S; d.ellipse((tx - r, ty - r, tx + r, ty + r), fill=skin, outline=(20, 20, 20), width=max(2, int(4 * S)))
    for k in range(4):
        a = -2.4 + k * 0.45; fx, fy = tx + math.cos(a) * r * 1.6, ty + math.sin(a) * r * 1.6
        d.line((tx + math.cos(a) * r * 0.6, ty + math.sin(a) * r * 0.6, fx, fy), fill=(20, 20, 20), width=max(3, int(16 * S))); d.line((tx + math.cos(a) * r * 0.6, ty + math.sin(a) * r * 0.6, fx, fy), fill=skin, width=max(2, int(11 * S)))
        d.ellipse((fx - 6 * S, fy - 6 * S, fx + 6 * S, fy + 6 * S), fill=(230, 210, 120))

# ---- helpers added for hf113-117 ----
def curly_top(d, cx, fb, sc, col=(55, 35, 22), n=14, rows=2):
    hx, hy, S = sp(cx, fb, sc, 450, 330)
    for r_ in range(rows):
        for i in range(n):
            a = math.radians(200 + i * (140 / (n - 1))); rr = (205 + r_ * 26) * S
            x, y = hx + math.cos(a) * rr, hy + math.sin(a) * rr * 1.02 - r_ * 18 * S; q = (30 - r_ * 4) * S
            d.ellipse((x - q, y - q, x + q, y + q), fill=col, outline=(15, 10, 5), width=max(1, int(3 * S)))
            d.arc((x - q * 0.5, y - q * 0.5, x + q * 0.5, y + q * 0.5), 30, 300, fill=(15, 10, 5), width=max(1, int(3 * S)))
def twists_top(d, cx, fb, sc, col=(25, 18, 12), n=11):
    hx, hy, S = sp(cx, fb, sc, 450, 330)
    for i in range(n):
        a = math.radians(205 + i * (130 / (n - 1))); x, y = hx + math.cos(a) * 200 * S, hy + math.sin(a) * 205 * S
        ex, ey = x + math.cos(a) * 55 * S, y + math.sin(a) * 55 * S
        d.line((x, y, ex, ey), fill=(10, 8, 5), width=max(2, int(26 * S))); d.line((x, y, ex, ey), fill=col, width=max(2, int(18 * S)))
def kim_hair(d, cx, fb, sc):
    x0, y0, S = sp(cx, fb, sc, 330, 95); x1, y1, _ = sp(cx, fb, sc, 570, 190)
    d.rounded_rectangle((x0, y0, x1, y1), int(40 * S), fill=(15, 15, 18), outline=(5, 5, 5), width=max(2, int(4 * S)))
    for s2 in (-1, 1):
        a, b, _ = sp(cx, fb, sc, 450 + s2 * 185, 250); c_, e, _ = sp(cx, fb, sc, 450 + s2 * 205, 320)
        d.rectangle((min(a, c_), b, max(a, c_), e), fill=(232, 202, 178))
def mao_buttons(d, cx, fb, sc):
    for i in range(5):
        x, y, S = sp(cx, fb, sc, 450, 610 + i * 60); d.ellipse((x - 9 * S, y - 9 * S, x + 9 * S, y + 9 * S), fill=(150, 150, 160))
    a, b, S = sp(cx, fb, sc, 390, 560); c_, e, _ = sp(cx, fb, sc, 510, 600); d.rectangle((a, b, c_, e), fill=(28, 28, 36))
def belly(d, cx, fb, sc, skin, hair_len=1.0, t=0):
    x0, y0, S = sp(cx, fb, sc, 330, 770); x1, y1, _ = sp(cx, fb, sc, 570, 915)
    d.rounded_rectangle((x0, y0, x1, y1), int(20 * S), fill=skin, outline=(20, 20, 20), width=max(2, int(5 * S)))
    nx, ny, _ = sp(cx, fb, sc, 450, 820); d.ellipse((nx - 10 * S, ny - 8 * S, nx + 10 * S, ny + 8 * S), fill=(120, 70, 50))
    if hair_len > 0:
        rnd = random.Random(3)
        for k in range(int(26 * hair_len)):
            yy = 832 + k * 3.2; xx = 450 + rnd.uniform(-12, 12)
            if yy > 912: break
            a, b, _ = sp(cx, fb, sc, xx, yy); d.line((a, b, a + rnd.uniform(-6, 6) * S, b + 10 * S), fill=(40, 25, 15), width=max(1, int(4 * S)))
def basket(d, x, y, w, h, col=(200, 150, 80), handle=True):
    d.rounded_rectangle((x - w / 2, y - h, x + w / 2, y), int(h * 0.2), fill=col, outline=(90, 60, 25), width=5)
    for i in range(1, 6): yy = y - h + i * h / 6; d.line((x - w / 2 + 6, yy, x + w / 2 - 6, yy), fill=(150, 105, 50), width=3)
    for i in range(1, 8): xx = x - w / 2 + i * w / 8; d.line((xx, y - h + 4, xx, y - 4), fill=(150, 105, 50), width=3)
    if handle: d.arc((x - w * 0.4, y - h - h * 0.7, x + w * 0.4, y - h + h * 0.7), 180, 360, fill=(120, 80, 35), width=10)
def loom(d, x, y, s=1.0):
    d.rectangle((x - 70 * s, y - 50 * s, x + 70 * s, y + 50 * s), outline=(120, 80, 40), width=int(10 * s))
    for i in range(-3, 4): d.line((x + i * 18 * s, y - 50 * s, x + i * 18 * s, y + 50 * s), fill=(60, 40, 25), width=2)
def lollipop(d, x, y, s=1.0, col=(120, 200, 255)):
    d.line((x, y, x, y + 130 * s), fill=WHITE, width=max(3, int(10 * s)))
    d.ellipse((x - 50 * s, y - 50 * s, x + 50 * s, y + 50 * s), fill=col, outline=(20, 20, 20), width=max(2, int(5 * s)))
    d.arc((x - 30 * s, y - 30 * s, x + 30 * s, y + 30 * s), 0, 300, fill=WHITE, width=max(2, int(7 * s)))
def hawaiian(d, cx, fb, sc, base=(220, 40, 60)):
    rnd = random.Random(4)
    for _ in range(9):
        x, y, S = sp(cx, fb, sc, rnd.uniform(345, 555), rnd.uniform(620, 880)); r = 22 * S
        for k in range(5):
            a = k * 1.256; d.ellipse((x + math.cos(a) * r - r * 0.6, y + math.sin(a) * r - r * 0.6, x + math.cos(a) * r + r * 0.6, y + math.sin(a) * r + r * 0.6), fill=(255, 240, 120))
        d.ellipse((x - r * 0.4, y - r * 0.4, x + r * 0.4, y + r * 0.4), fill=(255, 150, 40))
def ringlight(d, x, y, r=170):
    d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 255, 240), width=int(r * 0.22)); d.ellipse((x - r - 6, y - r - 6, x + r + 6, y + r + 6), outline=(20, 20, 20), width=4)
def lashes(d, cx, fb, sc):
    for s2 in (-1, 1):
        x, y, S = sp(cx, fb, sc, 450 + s2 * 80, 300)
        for k in range(4): d.line((x - 24 * S + k * 16 * S, y, x - 30 * S + k * 18 * S, y - 22 * S), fill=(10, 10, 10), width=max(2, int(4 * S)))
def seagull(d, x, y, s=1.0, t=0):
    d.ellipse((x - 50 * s, y - 28 * s, x + 50 * s, y + 28 * s), fill=WHITE, outline=(20, 20, 20), width=4)
    d.ellipse((x + 30 * s, y - 55 * s, x + 75 * s, y - 15 * s), fill=WHITE, outline=(20, 20, 20), width=4)
    d.polygon([(x + 72 * s, y - 38 * s), (x + 100 * s, y - 32 * s), (x + 72 * s, y - 28 * s)], fill=(250, 180, 40)); d.ellipse((x + 55 * s, y - 45 * s, x + 63 * s, y - 37 * s), fill=(20, 20, 20))
    wy = math.sin(t * 10) * 25 * s; d.polygon([(x - 20 * s, y - 10 * s), (x - 70 * s, y - 60 * s - wy), (x + 10 * s, y - 15 * s)], fill=(200, 200, 205), outline=(20, 20, 20))
def coin(d, x, y, s=1.0, edge=False):
    if edge: d.rounded_rectangle((x - 9 * s, y - 45 * s, x + 9 * s, y + 45 * s), int(5 * s), fill=(230, 190, 60), outline=(120, 90, 20), width=4)
    else: d.ellipse((x - 45 * s, y - 45 * s, x + 45 * s, y + 45 * s), fill=(230, 190, 60), outline=(120, 90, 20), width=5)
def shades(d, cx, fb, sc):
    for s2 in (-1, 1):
        x, y, S = sp(cx, fb, sc, 450 + s2 * 80, 340); d.rounded_rectangle((x - 60 * S, y - 30 * S, x + 60 * S, y + 30 * S), int(14 * S), fill=(15, 15, 20))
    a, b, S = sp(cx, fb, sc, 430, 335); c_, e, _ = sp(cx, fb, sc, 470, 335); d.line((a, b, c_, e), fill=(15, 15, 20), width=max(2, int(8 * S)))
def missile(d, x, y, s=1.0, col=(240, 120, 160)):
    d.rounded_rectangle((x - 90 * s, y - 22 * s, x + 70 * s, y + 22 * s), int(20 * s), fill=col, outline=(20, 20, 20), width=4)
    d.polygon([(x + 70 * s, y - 22 * s), (x + 120 * s, y), (x + 70 * s, y + 22 * s)], fill=(250, 230, 120), outline=(20, 20, 20))
    d.polygon([(x - 90 * s, y - 22 * s), (x - 120 * s, y - 50 * s), (x - 70 * s, y - 22 * s)], fill=col, outline=(20, 20, 20))
def scoreboard(d, txt, sub='', y=1160, col=(255, 200, 60)):
    d.rounded_rectangle((180, y - 170, 900, y + 110), 20, fill=(20, 20, 25), outline=(80, 80, 90), width=10)
    text(d, (540, y - 40), txt, F(FA, 120), fill=col, stroke=0)
    if sub: text(d, (540, y + 60), sub, F(FA, 54), fill=WHITE, stroke=0)
def court(c1, c2, floor=(214, 160, 100), name=''):
    im = grad((28, 28, 38), (55, 55, 70)); d = ImageDraw.Draw(im)
    for r_ in range(6):
        y = 900 + r_ * 58; d.rectangle((0, y, W, y + 50), fill=(40 + r_ * 4, 40 + r_ * 4, 52 + r_ * 4))
        for i in range(26):
            x = (i * 43 + r_ * 19) % W; col = [c1, c2, (235, 235, 235), (60, 60, 70)][(i + r_) % 4]
            d.ellipse((x, y + 4, x + 26, y + 30), fill=(200, 160, 130) if (i * 7 + r_) % 3 else (110, 75, 55)); d.rectangle((x - 4, y + 28, x + 30, y + 50), fill=col)
    d.rectangle((0, 1250, W, 1290), fill=c1)
    if name: text(d, (540, 1270), name, F(FA, 34), fill=WHITE, stroke=0)
    d.rectangle((0, 1290, W, H), fill=floor)
    for i in range(14): d.line((0, 1290 + i * 48, W, 1290 + i * 48), fill=tuple(max(0, c - 22) for c in floor), width=2)
    for i in range(30): x = (i * 97) % W; y = 1290 + (i % 13) * 48; d.line((x, y, x, y + 48), fill=tuple(max(0, c - 22) for c in floor), width=2)
    d.polygon([(330, 1290), (750, 1290), (820, H), (260, H)], fill=c1)
    d.line((330, 1290, 260, H), fill=WHITE, width=8); d.line((750, 1290, 820, H), fill=WHITE, width=8)
    d.arc((300, 1500, 780, 1820), 180, 360, fill=WHITE, width=8)
    return im
def nip_big(d, x, y, S, r=60, t=0, glare=False):
    d.ellipse((x - r * S, y - r * S, x + r * S, y + r * S), fill=(175, 105, 90), outline=(20, 20, 20), width=max(2, int(5 * S)))
    d.ellipse((x - r * 0.4 * S, y - r * 0.4 * S, x + r * 0.4 * S, y + r * 0.4 * S), fill=(140, 75, 65))
    if glare:
        for s2 in (-1, 1): d.line((x + s2 * r * 0.75 * S, y - r * 1.15 * S, x + s2 * r * 0.2 * S, y - r * 0.85 * S), fill=(20, 20, 20), width=max(3, int(10 * S)))
def comb(d, x, y, s=1.0):
    d.rectangle((x - 50 * s, y - 12 * s, x + 50 * s, y), fill=(40, 40, 45))
    for i in range(11): xx = x - 48 * s + i * 9.6 * s; d.line((xx, y, xx, y + 26 * s), fill=(40, 40, 45), width=max(1, int(4 * s)))
def mirror(d, x, y, s=1.0):
    d.ellipse((x - 60 * s, y - 80 * s, x + 60 * s, y + 80 * s), fill=(200, 230, 245), outline=(200, 160, 60), width=int(12 * s)); d.line((x - 25 * s, y - 40 * s, x - 5 * s, y - 60 * s), fill=WHITE, width=int(8 * s))
    d.rectangle((x - 12 * s, y + 80 * s, x + 12 * s, y + 170 * s), fill=(200, 160, 60))
def burst(d, x, y, s, txt, col=(255, 220, 60)):
    pts = []
    for i in range(16): a = math.radians(i * 22.5); r = (110 if i % 2 == 0 else 62) * s; pts.append((x + math.cos(a) * r, y + math.sin(a) * r))
    d.polygon(pts, fill=col, outline=(20, 20, 20)); text(d, (x, y), txt, F(FA, int(48 * s)), fill=(220, 30, 40), stroke=int(4 * s))
def durag(d, cx, fb, sc, t=0, col=(20, 20, 24)):
    S = sc * 1.25; hx, hy, _ = sp(cx, fb, sc, 450, 262)
    d.chord((hx - 166 * S, hy - 150 * S, hx + 166 * S, hy + 150 * S), 180, 360, fill=col)
    d.rectangle((hx - 166 * S, hy - 4 * S, hx + 166 * S, hy + 10 * S), fill=col)
    d.line((hx - 140 * S, hy - 50 * S, hx + 140 * S, hy - 50 * S), fill=tuple(min(255, c + 30) for c in col), width=max(2, int(6 * S)))
    for k in (0, 1):
        sw = math.sin(t * 4 + k) * 14 * S; x0 = hx + (148 - k * 20) * S
        d.polygon([(x0, hy - 10 * S), (x0 + 22 * S, hy - 5 * S), (x0 + 40 * S + sw, hy + 200 * S), (x0 + 14 * S + sw, hy + 205 * S)], fill=col)
def box(d, x, y, s=1.0, open_=False):
    d.rectangle((x - 80 * s, y - 60 * s, x + 80 * s, y + 60 * s), fill=(190, 140, 85), outline=(20, 20, 20), width=max(2, int(5 * s)))
    d.line((x - 80 * s, y - 20 * s, x + 80 * s, y - 20 * s), fill=(160, 115, 65), width=max(2, int(4 * s)))
    if open_:
        d.polygon([(x - 80 * s, y - 60 * s), (x - 120 * s, y - 110 * s), (x - 30 * s, y - 100 * s), (x, y - 60 * s)], fill=(205, 155, 100), outline=(20, 20, 20))
        d.polygon([(x + 80 * s, y - 60 * s), (x + 120 * s, y - 110 * s), (x + 30 * s, y - 100 * s), (x, y - 60 * s)], fill=(205, 155, 100), outline=(20, 20, 20))
def turd(d, x, y, s=1.0):
    for i, (w, h) in enumerate(((70, 26), (54, 22), (36, 18))):
        yy = y - i * 22 * s; d.ellipse((x - w * s, yy - h * s, x + w * s, yy + h * s), fill=(110, 70, 35), outline=(60, 35, 15), width=max(2, int(4 * s)))
    d.polygon([(x - 8 * s, y - 70 * s), (x + 8 * s, y - 70 * s), (x, y - 95 * s)], fill=(110, 70, 35))
def cheesehead(d, cx, fb, sc):
    S = sc * 1.25; hx, hy, _ = sp(cx, fb, sc, 450, 250)
    d.polygon([(hx - 190 * S, hy + 20 * S), (hx + 190 * S, hy + 20 * S), (hx + 120 * S, hy - 150 * S), (hx - 120 * S, hy - 110 * S)], fill=(255, 200, 40), outline=(20, 20, 20))
    for (ox, oy, r) in ((-80, -40, 22), (30, -80, 18), (100, -10, 16), (-20, 0, 12)): d.ellipse((hx + (ox - r) * S, hy + (oy - r) * S, hx + (ox + r) * S, hy + (oy + r) * S), fill=(230, 170, 20))
def il_flag(d, x, y, w):
    h = w * 0.72; B = (0, 56, 184)
    d.rectangle((x - w / 2, y - h / 2, x + w / 2, y + h / 2), fill=WHITE, outline=(20, 20, 20), width=4)
    d.rectangle((x - w / 2, y - h / 2 + h * 0.1, x + w / 2, y - h / 2 + h * 0.25), fill=B); d.rectangle((x - w / 2, y + h / 2 - h * 0.25, x + w / 2, y + h / 2 - h * 0.1), fill=B)
    r = h * 0.2
    for rot in (-90, 90):
        pts = [(x + math.cos(math.radians(rot + k * 120)) * r, y + math.sin(math.radians(rot + k * 120)) * r) for k in range(3)]; d.polygon(pts, outline=B, width=max(3, int(w / 60)))
def sombrero(d, cx, fb, sc, col=(220, 40, 60)):
    S = sc * 1.25; hx, hy, _ = sp(cx, fb, sc, 450, 235); w = max(2, int(5 * S))
    d.ellipse((hx - 340 * S, hy - 44 * S, hx + 340 * S, hy + 64 * S), fill=col, outline=(20, 20, 20), width=w)
    for i, c in enumerate(((250, 200, 40), (40, 160, 80), (40, 110, 220), (250, 130, 30))):
        r = 315 - i * 42; d.ellipse((hx - r * S, hy - (38 - i * 4) * S, hx + r * S, hy + (52 - i * 5) * S), outline=c, width=max(2, int(9 * S)))
    d.chord((hx - 125 * S, hy - 235 * S, hx + 125 * S, hy + 60 * S), 180, 360, fill=col, outline=(20, 20, 20), width=w)
    for i, c in enumerate(((250, 200, 40), (40, 160, 80), (40, 110, 220))):
        y = hy - (40 + i * 45) * S; half = (120 - i * 22) * S; pts = []
        for j in range(9): pts.append((hx - half + j * (2 * half / 8), y + (10 * S if j % 2 else -10 * S)))
        d.line(pts, fill=c, width=max(2, int(8 * S)))
