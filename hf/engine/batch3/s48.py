T = lambda i: SENT[i][0]
TB = (75, 146, 219); TRD = (200, 30, 40); TNV = (12, 35, 64)
CHARS['ea'] = player('5', (80, 52, 36), TB, numcol=WHITE, stroke=TRD, beard='stubble', trim=TNV)
CHARS['cw'] = player('1', (110, 72, 50), TB, numcol=WHITE, stroke=TRD, trim=TNV)
CHARS['lb'] = player('54', (200, 160, 125), (235, 235, 235), numcol=(60, 60, 70), stroke=(60, 60, 70), pants=(120, 120, 130), big=True)
SCENES = [dict(k='intro', t=0.0, title='THE CORD'), dict(k='ea', t=T(1), title='THE RECEIVER'), dict(k='cord', t=T(6), title='STILL ATTACHED'),
 dict(k='grow', t=T(11), title='THE GROWTH'), dict(k='w8', t=T(16), title='WEEK 8'), dict(k='trip', t=T(19), title='DEFENDERS'),
 dict(k='leash', t=T(21), title='THE LEASH'), dict(k='posts', t=T(23), title='THE DELAY'), dict(k='canada', t=T(26), title='SEASON END'), dict(k='outro', t=T(27), title='YOU DECIDE')]
FIELD = stadium(TB, TRD)
def canada():
    im = grad((150, 200, 240), (220, 240, 250)); d = ImageDraw.Draw(im)
    for i, (x, h) in enumerate([(150, 350), (500, 480), (860, 400)]): d.polygon([(x - 300, 1450), (x, 1450 - h), (x + 300, 1450)], fill=(110, 115, 130)); d.polygon([(x - 70, 1450 - h + 90), (x, 1450 - h), (x + 70, 1450 - h + 90)], fill=WHITE)
    d.rectangle((0, 1440, W, H), fill=(90, 150, 80)); return im
BG = dict(intro=FIELD, ea=FIELD, cord=FIELD, grow=FIELD, w8=FIELD, trip=FIELD, leash=FIELD, posts=FIELD, canada=canada(), outro=FIELD)
CC = (200, 120, 150)
def cord(d, cx, fb, sc, t, length=200, trail=-1, end=None, junk=False):
    x, y, S = sp(cx, fb, sc, 450, 900); pts = []
    if end is None:
        n = 40
        for i in range(n + 1):
            f = i / n; px = x + trail * f * length; py = y + min(1, f * 4) * (fb - y - 10) + math.sin(f * 14 + t * 4) * 14 * min(1, f * 3)
            pts.append((px, py))
    else:
        ex, ey = end
        for i in range(31):
            f = i / 30; pts.append((x + (ex - x) * f + math.sin(f * 12 + t * 3) * 20, y + (ey - y) * f + math.sin(f * 7) * 40))
    d.line(pts, fill=(110, 50, 80), width=max(8, int(26 * S))); d.line(pts, fill=CC, width=max(5, int(18 * S)))
    if junk:
        for i, c in enumerate([(120, 90, 60), (240, 120, 170), (240, 230, 180)]):
            px, py = pts[10 + i * 8]; d.ellipse((px - 18, py - 14, px + 18, py + 14), fill=c, outline=(20, 20, 20), width=3)
    return pts
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        bob = abs(math.sin(t * 9)) * 20; cord(d, 800, FB - bob, 0.62, t, length=800, trail=-1)
        d = P(img, 'ea', 800, 0.62, fb=FB - bob, mouth='laugh', arm_up=True); cord(d, 800, FB - bob, 0.62, t, length=800, trail=-1)
        label(d, "UMBILICAL CORD: ATTACHED", CC, 960, 66)
    elif k == 'ea':
        d = P(img, 'ea', 760, mouth='smile'); card(d, t, [(T(1), "ELIC AYOMANOR"), (T(2), "TITANS WR"), (T(3), "#5"), (T(4), "MEDICINE HAT, ALBERTA"), (T(5), "VERY POLITE")], size=42, gap=72)
    elif k == 'cord':
        d = P(img, 'ea', 540, 0.66, mouth='smile' if t < T(9) else 'smug', eyes='side_l'); L = 120 if t < T(9) else 60
        cord(d, 540, FB, 0.66, t, length=L, trail=-1)
        label(d, step(t, [(T(6), "STILL ATTACHED"), (T(7), "SINCE BIRTH"), (T(8), "WET GARDEN HOSE"), (T(9), "1 FOOT LONG"), (T(10), "TUCKED IN")]), CC, 980, 76)
    elif k == 'grow':
        L = 100 + max(0, t - T(12)) * 80
        d = P(img, 'ea', 760, 0.62, mouth='laugh' if t >= T(12) else 'o', eyes='wide', arm_up=t >= T(12)); cord(d, 760, FB, 0.62, t, length=min(700, L), trail=-1)
        if t >= T(12): x, y, S = sp(760, FB, 0.62, 600, 290); ball(img, x + 20, y - 130, 1.1, -30); d = ImageDraw.Draw(img)
        lab = step(t, [(T(11), "SOMETHING STRANGE"), (T(12), "IT GROWS"), (T(13), "1 INCH PER YARD"), (T(14), "20 YARDS = 20 INCHES"), (T(15), "50 YARDS = 50 INCHES")])
        label(d, lab, CC, 980, 70)
    elif k == 'w8':
        cord(d, 900, FB, 0.55, t, length=1100, trail=-1, junk=t >= T(18)); d = P(img, 'ea', 900, 0.55, mouth='laugh'); cord(d, 900, FB, 0.55, t, length=1100, trail=-1, junk=t >= T(18))
        if t < T(18): counter(d, "CORD: 300 FEET", CC, y0=860)
        else: label(d, "DIRT. GUM. HOT DOG WRAPPER.", WHITE, 980, 60)
    elif k == 'trip':
        pts = cord(d, 1000, FB, 0.5, t, length=1100, trail=-1)
        if t < T(20):
            for i in range(2): d = P(img, 'lb', 300 + i * 300, 0.5, angle=-70 + i * 20, mouth='o', eyes='wide')
            label(d, "DEFENDERS: TRIPPING", WHITE, 980, 76)
        else:
            d = P(img, 'lb', 420, 0.55, angle=90, fb=1750, mouth='yell', eyes='wide')
            for i in range(4): d.arc((260 + i * 60, 1500, 420 + i * 60, 1750), 0, 360, fill=CC, width=16)
            label(d, "HOG-TIED LIKE A RODEO CALF", WHITE, 980, 60)
    elif k == 'leash':
        ex = 820 + math.sin(t * 1.5) * 120 if t < T(22) else 820 - min(1, (t - T(22)) / 1.5) * 300
        d = P(img, 'cw', 220, 0.58, mouth='smug', arm_up=True); hx, hy, S = sp(220, FB, 0.58, 600, 300)
        d = P(img, 'ea', ex, 0.58, mouth='o' if t >= T(22) else 'laugh', eyes='side_l'); cord(d, ex, FB, 0.58, t, end=(hx, hy))
        label(d, "CAM: HOLDING THE LEASH" if t < T(22) else "*REELED BACK IN*", WHITE, 980, 66)
    elif k == 'posts':
        for x in (380, 700): d.rectangle((x - 10, 950, x + 10, 1400), fill=(250, 210, 40))
        d.rectangle((370, 1380, 710, 1400), fill=(250, 210, 40)); d.rectangle((530, 1400, 550, 1700), fill=(250, 210, 40))
        for i in range(5): d.arc((330 + i * 40, 1000 + i * 70, 760 - i * 40, 1200 + i * 70), 0, 360, fill=CC, width=14)
        if t < T(25):
            d = P(img, 'ea', 850, 0.5, mouth='o', eyes='side_l')
            if t >= T(24): counter(d, "DELAY: 40 MIN", (255, 200, 60), y0=800)
            else: label(d, "TANGLED IN THE GOALPOSTS", WHITE, 860, 62)
        else:
            d = P(img, 'ea', 850, 0.5, mouth='smile', eyes='side_l'); bubble(d, 720, 900, 520, 110, "SORRY ABOUT THAT, EH.", 44)
    elif k == 'canada':
        d = P(img, 'ea', 860, 0.5, mouth='smile'); cord(d, 860, FB, 0.5, t, length=1200, trail=-1)
        d.rectangle((40, 1100, 380, 1240), fill=WHITE, outline=(200, 30, 30), width=8); text(d, (210, 1170), "CANADA", F(FL, 60), fill=(200, 30, 30), stroke=0)
        label(d, "IT REACHES CANADA", WHITE, 960, 76)
    elif k == 'outro':
        d = P(img, 'ea', 760, 0.5, fb=FB + 60, mouth='laugh'); cord(d, 760, FB + 60, 0.5, t, length=600, trail=-1); vote(d, "KEEP YOUR CORD TO BE BETTER?")
