T = lambda i: SENT[i][0]
NR = (170, 0, 0); NG = (173, 153, 93); SKC = (235, 200, 175); DH = (110, 75, 45)
CHARS['cmc'] = player('23', SKC, NR, numcol=WHITE, stroke=NG, pants=NG, hair=DH, style='short', trim=NG)
CHARS['cmb'] = player('23', SKC, NR, numcol=WHITE, stroke=NG, pants=NG, hair=(200, 170, 140), style='balding', trim=NG)
CHARS['bp'] = player('13', (235, 200, 175), NR, numcol=WHITE, stroke=NG, pants=NG, hair=(120, 85, 55), style='short', trim=NG)
CHARS['ks'] = coach((235, 200, 175), NR, hair=(205, 175, 115), style='swoop', pants=(40, 40, 45))
for i, sk in enumerate([(110, 72, 50), (235, 200, 175), (150, 100, 70)]):
    CHARS['df%d' % i] = player(str(40 + i * 11), sk, WHITE, numcol=(30, 30, 120), stroke=(30, 30, 120), pants=(30, 30, 120), beard='stubble' if i else 'none', trim=(30, 30, 120))
SCENES = [dict(k='intro', t=0.0, title='THE DREAD'), dict(k='luck', t=T(1), title='THE HOT STREAK'), dict(k='weeks', t=T(3), title='THE PROCESS'),
 dict(k='weigh', t=T(6), title='THE WEIGH-IN'), dict(k='stuck', t=T(7), title='CONTENTS'), dict(k='swing', t=T(12), title='THE WRECKING BALL'),
 dict(k='purdy', t=T(13), title='FRIENDLY FIRE'), dict(k='smell', t=T(14), title='THE SMELL'), dict(k='plane', t=T(16), title='THE TEAM PLANE'),
 dict(k='grab', t=T(17), title='THE TACKLE'), dict(k='outro', t=T(19), title='YOU DECIDE')]
FIELD = stadium(NR, NG); LOCK = lockerroom((120, 20, 20))
def plane():
    im = grad((215, 215, 220), (180, 180, 190)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(90, 90, 110))
    for i in range(3): d.rounded_rectangle((90 + i * 330, 760, 230 + i * 330, 880), 50, fill=(150, 200, 240), outline=(120, 120, 130), width=8)
    return im
PL = plane()
BG = dict(intro=LOCK, luck=LOCK, weeks=LOCK, weigh=LOCK, stuck=LOCK, swing=FIELD, purdy=FIELD, smell=LOCK, plane=PL, grab=FIELD, outro=FIELD)
def rope(d, pts, w, col=(90, 60, 35)):
    d.line(pts, fill=(25, 15, 8), width=int(w + 12), joint='curve'); d.line(pts, fill=col, width=int(w), joint='curve')
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        for f in (0.33, 0.66):
            x, y = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f; d.line((x - w * 0.4, y - w * 0.15, x + w * 0.4, y + w * 0.15), fill=(60, 38, 20), width=max(2, int(w * 0.12)))
    x, y = pts[-1]; d.ellipse((x - w * 0.6, y - w * 0.6, x + w * 0.6, y + w * 0.6), fill=col, outline=(25, 15, 8), width=6)
def dread(d, cx, fb, sc, t=0, L=1.0, swing=0.0):
    hx, hy, S = sp(cx, fb, sc, 610, 230); base = [(0, 0), (130, 120), (230, 330), (260, 560), (250, 790), (270, 1000), (300, 1180)]
    pts = []
    for i, (bx, by) in enumerate(base):
        f = i / (len(base) - 1); by *= L; bx *= max(0.5, L); ang = -(swing * f + math.sin(t * 3) * 0.06 * f)
        pts.append((hx + (bx * math.cos(ang) - by * math.sin(ang)) * S, hy + (bx * math.sin(ang) + by * math.cos(ang)) * S))
    rope(d, pts, 110 * S); return pts
def CMC(img, x, sc=0.62, fb=None, t=0, L=1.0, swing=0.0, **kw):
    fb = FB if fb is None else fb; d = P(img, 'cmc', x, sc, fb=fb, **kw); pts = dread(d, x, fb, sc, t, L, swing); return d, pts[-1], pts
def fry(d, x, y): d.rectangle((x - 16, y - 80, x + 16, y + 80), fill=(245, 200, 60), outline=(20, 20, 20), width=3)
def guard(d, x, y): d.chord((x - 80, y - 60, x + 80, y + 60), 0, 180, fill=(60, 140, 230), outline=(20, 20, 20), width=4)
def keys(d, x, y):
    d.ellipse((x - 36, y - 36, x + 36, y + 36), outline=(150, 150, 160), width=10); d.rectangle((x + 20, y - 12, x + 120, y + 12), fill=(200, 200, 60), outline=(20, 20, 20), width=2)
def moth(d, x, y, t):
    w = 36 + math.sin(t * 20) * 14; d.ellipse((x - w, y - 24, x, y + 24), fill=(200, 190, 160), outline=(20, 20, 20), width=2); d.ellipse((x, y - 24, x + w, y + 24), fill=(200, 190, 160), outline=(20, 20, 20), width=2)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d, e, pts = CMC(img, 420, 0.64, t=t, mouth='smug'); flies(d, e[0], e[1] - 60, t); label(d, "ONE GIANT DREAD", (200, 150, 90), 880, 90)
    elif k == 'luck':
        d.rounded_rectangle((640, 960, 980, 1560), 20, fill=(200, 225, 240), outline=(20, 20, 20), width=6); d.ellipse((760, 990, 860, 1040), fill=(150, 150, 160))
        d.line((660, 980, 960, 1540), fill=(220, 30, 40), width=26); d.line((960, 980, 660, 1540), fill=(220, 30, 40), width=26)
        d = P(img, 'cmc', 330, 0.62, mouth='flat', eyes='side_r'); label(d, "HOT STREAK. NO WASHING.", WHITE, 880, 76)
    elif k == 'weeks':
        if t < T(4): d = P(img, 'cmc', 540, 1.1, fb=FB + 420, mouth='flat'); x, y, S = sp(540, FB + 420, 1.1, 450, 140); drip(d, x - 120, y + 20, t, (230, 220, 120), S); drip(d, x + 130, y + 10, t + 0.5, (230, 220, 120), S)
        elif t < T(5):
            d = P(img, 'cmc', 540, 1.1, fb=FB + 420, mouth='o')
            for i in range(10): x, y, S = sp(540, FB + 420, 1.1, 270 + i * 40, 150 + (i % 2) * 30); d.line((x, y, x + 10, y - 40), fill=(80, 55, 30), width=8)
        else: d, e, pts = CMC(img, 420, 0.64, t=t, L=min(1.0, 0.3 + (t - T(5)) / 3), mouth='smug')
        label(d, step(t, [(T(3), "WEEK 1: GREASY"), (T(4), "WEEK 3: CRUNCHY"), (T(5), "WEEK 6: ONE GIANT DREAD")]), (200, 150, 90), 880, 80)
    elif k == 'weigh':
        d.rectangle((560, 1600, 900, 1660), fill=(200, 200, 210), outline=(20, 20, 20), width=6); d.rounded_rectangle((640, 1460, 820, 1580), 16, fill=(40, 40, 45)); text(d, (730, 1520), "11 LBS", F(FA, 50), fill=(80, 230, 120), stroke=0)
        d = P(img, 'cmc', 320, 0.62, mouth='smug'); x, y, S = sp(320, FB, 0.62, 610, 230); rope(d, [(x, y), (x + 110, y + 150), (x + 170, y + 400), (650, 1480), (730, 1590)], 110 * S)
        label(d, "IT WEIGHED 11 POUNDS", WHITE, 880, 80)
    elif k == 'stuck':
        d, e, pts = CMC(img, 330, 0.64, t=t, mouth='flat', eyes='side_r')
        if t >= T(8): fry(d, *pts[2])
        if t >= T(9): guard(d, *pts[3])
        if t >= T(10): keys(d, *pts[4])
        if t >= T(11):
            for i in range(4): moth(d, pts[5][0] + math.sin(t * 3 + i) * 90, pts[5][1] - 150 + i * 80, t + i)
        label(d, step(t, [(T(7), "THINGS GOT STUCK IN IT"), (T(8), "A FRENCH FRY"), (T(9), "A MOUTHGUARD"), (T(10), "A ROOKIE'S CAR KEYS"), (T(11), "A FAMILY OF MOTHS")]), WHITE, 880, 76)
    elif k == 'swing':
        sw = math.sin((t - T(12)) * 2.2) * 1.3
        for i, (key, x) in enumerate([('df0', 860), ('df1', 1000)]): P(img, key, x + 80 * max(0, sw), 0.48, fb=1880, angle=-50 * max(0, sw), mouth='yell', eyes='wide')
        d, e, pts = CMC(img, 330, 0.6, t=t, swing=0.9 + sw * 0.5, mouth='laugh'); speedlines(d, 200, 1300, t)
        label(d, "A WRECKING BALL", (200, 150, 90), 880, 90)
    elif k == 'purdy':
        d, e, pts = CMC(img, 300, 0.6, t=t, swing=1.2, mouth='flat', eyes='side_r')
        P(img, 'bp', 800, 0.6, angle=-20, mouth='o', eyes='sleep'); d = ImageDraw.Draw(img)
        for i in range(5): a = t * 3 + i * 1.25; text(d, (800 + math.cos(a) * 140, 1120 + math.sin(a) * 40), "*", F(FL, 90), fill=(250, 220, 60), stroke=5)
        label(d, "BROCK PURDY: HIT IN THE FACE", WHITE, 880, 70)
    elif k == 'smell':
        d, e, pts = CMC(img, 400, 0.64, t=t, mouth='smile')
        for i in range(4): stink(d, e[0] - 120 + i * 80, e[1] - 300, t + i * 0.3, (170, 190, 90))
        flies(d, e[0], e[1] - 150, t)
        if t < T(15): label(d, "THE SMELL WAS UNREAL", (170, 200, 90), 880, 84)
        else: board(d, [("WET DOG", (200, 150, 90)), ("+ A BOWL OF RANCH", (240, 240, 220))], y0=820, w=720)
    elif k == 'plane':
        for i in range(3):
            for j in range(3): d.rounded_rectangle((70 + j * 120, 1150 + i * 140, 170 + j * 120, 1290 + i * 140), 16, fill=(60, 70, 120), outline=(20, 20, 20), width=4)
        d = P(img, 'ks', 260, 0.42, fb=1880, mouth='flat', eyes='side_r'); d, e, pts = CMC(img, 800, 0.5, fb=1880, t=t, mouth='flat', eyes='side_l')
        stink(d, 800, 1150, t, (170, 190, 90)); label(d, "SHANAHAN: SEPARATE ROW", WHITE, 880, 76)
    elif k == 'grab':
        if t < T(17) + 2.5:
            d, e, pts = CMC(img, 330, 0.6, t=t, swing=0.45, mouth='o', eyes='wide'); d = P(img, 'df1', 880, 0.5, fb=1880, mouth='yell', arm_up=True)
            label(d, "A DEFENDER GRABBED IT", WHITE, 880, 80)
        else:
            d = P(img, 'cmb', 300, 0.6, mouth='o', eyes='wide'); d = P(img, 'df1', 800, 0.55, mouth='yell', eyes='wide', arm_up=True)
            x, y, S = sp(800, FB, 0.55, 680, 200); rope(d, [(x, y - 20), (x + 60, y + 200), (x + 20, y + 420), (x + 90, y + 600)], 80)
            if t >= T(18): counter(d, "SCREAMING: 1:00", (230, 60, 60), 860, 640)
            else: label(d, "IT CAME OFF IN HIS HANDS", (230, 60, 60), 880, 76)
    elif k == 'outro':
        d.rectangle((640, 1200, 960, 1640), fill=(200, 230, 240), outline=(20, 20, 20), width=6); rope(d, [(800, 1240), (760, 1400), (830, 1590)], 80)
        d = P(img, 'cmc', 330, 0.55, mouth='smug'); vote(d, "PUT THE DREAD IN THE 49ERS MUSEUM?")
