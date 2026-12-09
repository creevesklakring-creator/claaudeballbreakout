import re
T = lambda i: SENT[i][0]
CH = (226, 172, 70); SPOT = (70, 40, 15)
TSK = (85, 55, 38)
CHARS['th'] = player('10', TSK, CH, numcol=(20, 20, 20), stroke=WHITE, pants=(30, 30, 30), hair=(20, 15, 10), style='short', beard='stubble', trim=SPOT)
CHARS['cb'] = player('21', (200, 160, 125), (235, 235, 235), numcol=(60, 60, 70), stroke=(60, 60, 70), pants=(120, 120, 130))
CHARS['cb2'] = player('31', (110, 72, 50), (235, 235, 235), numcol=(60, 60, 70), stroke=(60, 60, 70), pants=(120, 120, 130))
CHARS['k'] = player('3', (232, 196, 170), (235, 235, 235), numcol=(60, 60, 70), stroke=(60, 60, 70), pants=(120, 120, 130), hair=(170, 130, 80), style='swoop')
CHARS['cam'] = civ((210, 170, 140), hair=(70, 50, 35), beard='full')
CHARS['chef'] = civ((230, 195, 170), hair=(60, 45, 30), beard='mustache')
SCENES = [dict(k='intro', t=0.0, title='FART POWERED'), dict(k='bio', t=T(1), title='THE CHEETAH'), dict(k='butt', t=T(5), title='THE SECRET'),
 dict(k='bfast', t=T(7), title='BREAKFAST'), dict(k='cannon', t=T(8), title='KICKOFF'), dict(k='snap', t=T(9), title='THE SNAP'),
 dict(k='launch', t=T(11), title='LIFTOFF'), dict(k='cam', t=T(14), title='THE BROADCAST'), dict(k='peace', t=T(16), title='THE PEACE SIGN'),
 dict(k='stop', t=T(19), title='THE COUNTERS'), dict(k='more', t=T(23), title='THE FIX'), dict(k='salad', t=T(25), title='THE SALAD'),
 dict(k='slow', t=T(27), title='THE 40'), dict(k='chef', t=T(28), title='THE CHEF'), dict(k='outro', t=T(29), title='YOU DECIDE')]
FIELD = stadium((30, 30, 30), CH)
def kitchen():
    im = grad((245, 230, 200), (220, 200, 165)); d = ImageDraw.Draw(im)
    for i in range(0, W, 90):
        for j in range(1500, H, 90): d.rectangle((i, j, i + 88, j + 88), fill=(235, 235, 235) if (i // 90 + j // 90) % 2 else (200, 60, 50))
    return im
KIT = kitchen()
BG = dict(intro=FIELD, bio=FIELD, butt=FIELD, bfast=KIT, cannon=FIELD, snap=FIELD, launch=FIELD, cam=FIELD, peace=FIELD, stop=FIELD, more=KIT, salad=KIT, slow=FIELD, chef=KIT, outro=FIELD)
def spots(d, cx, fb, sc):
    rnd = random.Random(3); S = sc * 1.25
    for _ in range(40):
        sx, sy = rnd.uniform(300, 600), rnd.uniform(575, 905)
        if abs(sx - 450) < 105 and 640 < sy < 860: continue
        x, y, _ = sp(cx, fb, sc, sx, sy); r = rnd.uniform(9, 15) * S
        d.ellipse((x - r, y - r * 0.8, x + r, y + r * 0.8), fill=SPOT)
def TH(img, x, sc=0.62, fb=None, angle=0, **kw):
    fb = FB if fb is None else fb
    d = P(img, 'th', x, sc, fb=fb, angle=angle, **kw)
    if angle == 0: spots(d, x, fb, sc)
    return d
def cloud(d, x, y, t, s=1.0, n=7, col=(140, 190, 70), dirx=-1):
    for i in range(n):
        ph = (t * 1.5 + i / n) % 1; r = (40 + ph * 80) * s
        cx = x + dirx * ph * 380 * s + math.sin(i * 2.1) * 30 * s; cy = y + math.cos(i * 1.7) * 50 * s - ph * 40 * s
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline=(90, 130, 40), width=4)
def peace(d, cx, fb, sc):
    x, y, S = sp(cx, fb, sc, 450 + 150, 300)
    for a in (0.15, 0.7):
        e = (x + math.sin(a) * 170 * S, y - math.cos(a) * 170 * S)
        d.line((x, y, *e), fill=(20, 20, 20), width=int(46 * S)); d.line((x, y, *e), fill=(150, 105, 75), width=int(34 * S))
        d.ellipse((e[0] - 17 * S, e[1] - 17 * S, e[0] + 17 * S, e[1] + 17 * S), fill=(150, 105, 75))
def mask(d, cx, fb, sc):
    x, y, S = sp(cx, fb, sc, 450, 360)
    for s in (-1, 1): d.ellipse((x + s * 75 * S - 50 * S, y - 60 * S, x + s * 75 * S + 50 * S, y + 40 * S), fill=(120, 170, 200), outline=(30, 30, 30), width=max(3, int(10 * S)))
    d.ellipse((x - 70 * S, y + 50 * S, x + 70 * S, y + 170 * S), fill=(50, 55, 50), outline=(20, 20, 20), width=4); d.ellipse((x - 35 * S, y + 130 * S, x + 35 * S, y + 210 * S), fill=(110, 120, 100), outline=(20, 20, 20), width=4)
def singe(d, cx, fb, sc, t):
    x, y, S = sp(cx, fb, sc, 450, 270)
    for s in (-1, 1):
        d.rectangle((x + s * 75 * S - 45 * S, y - 10 * S, x + s * 75 * S + 45 * S, y + 10 * S), fill=(20, 20, 20))
    for i in range(3):
        ph = (t + i / 3) % 1; d.line([(x - 60 * S + i * 60 * S + math.sin(ph * 8 + j) * 10, y - 30 * S - ph * 120 - j * 15) for j in range(5)], fill=(150, 150, 150), width=6)
def pot(d, x, y, s=1.0):
    d.rounded_rectangle((x - 110 * s, y - 70 * s, x + 110 * s, y + 70 * s), int(30 * s), fill=(90, 90, 100), outline=(20, 20, 20), width=6)
    d.ellipse((x - 105 * s, y - 90 * s, x + 105 * s, y - 50 * s), fill=(160, 50, 30), outline=(20, 20, 20), width=5)
    for i in range(5): d.ellipse((x - 80 * s + i * 38 * s, y - 80 * s, x - 62 * s + i * 38 * s, y - 64 * s), fill=(110, 60, 30))
def eggs(d, x, y, s=1.0):
    for i in range(3): d.ellipse((x - 90 * s + i * 60 * s, y - 40 * s, x - 40 * s + i * 60 * s, y + 30 * s), fill=(250, 248, 240), outline=(60, 60, 60), width=4)
def milk(d, x, y, s=1.0):
    d.rounded_rectangle((x - 60 * s, y - 120 * s, x + 60 * s, y + 80 * s), int(14 * s), fill=(245, 245, 240), outline=(30, 30, 30), width=5)
    d.rectangle((x - 60 * s, y - 40 * s, x + 60 * s, y + 30 * s), fill=(110, 65, 35)); text(d, (x, y - 5 * s), "CHOC", F(FL, int(36 * s)), fill=WHITE, stroke=0)
def salad(d, x, y, s=1.0):
    d.chord((x - 140 * s, y - 70 * s, x + 140 * s, y + 90 * s), 0, 180, fill=(240, 240, 240), outline=(30, 30, 30), width=6)
    for i in range(7): d.ellipse((x - 120 * s + i * 35 * s, y - 40 * s - (i % 2) * 20 * s, x - 70 * s + i * 35 * s, y + 10 * s), fill=(80, 170, 60) if i % 3 else (220, 60, 50), outline=(30, 90, 30), width=3)
def table(d, y=1480):
    d.rectangle((80, y, 1000, y + 40), fill=(140, 95, 60), outline=(60, 40, 20), width=5)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        x = 420 + math.sin(t * 2) * 30
        cloud(d, x - 120, 1640, t, 1.2); speedlines(d, x - 160, 1300, t)
        d = TH(img, x, 0.64, mouth='laugh', eyes='wide'); d = P(img, 'cb', 900, 0.45, fb=FB - 60, angle=25, mouth='o', eyes='wide')
        label(d, "TYREEK HILL: FART POWERED", (160, 230, 80), 960, 70)
    elif k == 'bio':
        d = TH(img, 770, mouth='smile' if t < T(4) else 'smug')
        card(d, t, [(T(1), "TYREEK HILL"), (T(2), "THE CHEETAH"), (T(3), "5X ALL-PRO"), (T(4), "FASTEST IN FOOTBALL")], hl=CH, size=46, gap=74)
    elif k == 'butt':
        d = TH(img, 540, 0.7, mouth='smug', eyes='side_l')
        if t < T(6):
            x, y, S = sp(540, FB, 0.7, 450, 1000); text(d, (x, y - 40), "X", F(FL, 220), fill=(230, 40, 40), stroke=10); label(d, "NOT HIS LEGS", WHITE, 960, 84)
        else:
            x, y, S = sp(540, FB, 0.7, 450, 900); d.polygon([(x + 260, y - 30), (x + 160, y), (x + 260, y + 30)], fill=(255, 220, 0), outline=(20, 20, 20)); d.rectangle((x + 250, y - 12, x + 380, y + 12), fill=(255, 220, 0), outline=(20, 20, 20))
            label(d, "IT'S HIS BUTT", (160, 230, 80), 960, 96)
    elif k == 'bfast':
        table(d); d = TH(img, 540, 0.55, fb=1480, mouth='o')
        dt = t - T(7); pot(d, 220, 1420, 1.0)
        if dt > 2.6: eggs(d, 820, 1440)
        if dt > 4.2: milk(d, 900, 1380, 0.9)
        label(d, "1 POT CHILI" if dt < 2.6 else ("3 EGGS" if dt < 4.2 else "1 GALLON CHOCOLATE MILK"), WHITE, 1640, 76)
    elif k == 'cannon':
        sh = math.sin(t * 40) * 8; d = TH(img, 540 + sh, 0.7, mouth='flat', eyes='wide')
        x, y, S = sp(540, FB, 0.7, 450, 950); text(d, (x + 280, y - 300), "*RUMBLE*", F(FL, 60), fill=(160, 230, 80), stroke=8)
        stink(d, x - 160, y, t); stink(d, x + 160, y, t + 0.5)
        label(d, "LOADED CANNON", (255, 140, 60), 960, 90)
    elif k == 'snap':
        d.line((0, 1700, W, 1700), fill=(70, 110, 230), width=10)
        d = P(img, 'cb', 870, 0.55, mouth='flat'); d = TH(img, 360, 0.58, angle=-15 if t < T(10) else -20, mouth='smug' if t < T(10) else 'laugh', eyes='side_r')
        if t >= T(10):
            cloud(d, 180, 1650, t, 1.3); text(d, (540, 1050), "BRRRRRRAP", F(FL, 110 + int(abs(math.sin(t * 12)) * 12)), fill=(160, 230, 80), stroke=12)
        else: label(d, "LEANS FORWARD...", WHITE, 960, 80)
    elif k == 'launch':
        x = 260 + ((t - T(11)) * 160) % 260
        cloud(d, x - 220, 1560, t, 1.4, n=9); speedlines(d, x - 120, 1300, t)
        d = TH(img, x, 0.55, fb=1700, angle=-70, mouth='laugh', eyes='wide')
        for i, cx in enumerate((760, 960)):
            d = P(img, 'cb' if i else 'cb2', cx, 0.45, fb=FB + 30, angle=-30 if t >= T(12) else 0, mouth='o', eyes='wide')
            if t >= T(13) and t >= 0: pass
        if t >= T(13):
            for cx in (760, 960):
                x2, y2, S = sp(cx, FB + 30, 0.45, 450, 270); text(d, (x2 + 60, y2 - 80), "*SIZZLE*", F(FL, 40), fill=(255, 140, 60), stroke=6)
        label(d, step(t, [(T(11), "LIKE A JET SKI"), (T(12), "CBS BLOWN BACK"), (T(13), "EYEBROWS: GONE")]), WHITE, 960, 80)
    elif k == 'cam':
        if t < T(15):
            d.rounded_rectangle((560, 1300, 760, 1420), 16, fill=(40, 40, 45), outline=(10, 10, 10), width=6); d.ellipse((740, 1320, 820, 1400), fill=(80, 80, 90), outline=(10, 10, 10), width=6)
            d = P(img, 'cam', 420, 0.55, fb=1880, angle=80, mouth='o', eyes='sleep'); cloud(d, 900, 1300, t, 1.0)
            text(d, (420, 1450), "X_X", F(FL, 70), fill=WHITE, stroke=8); label(d, "CAMERAMAN: DOWN", WHITE, 960, 80)
        else:
            img = grad((30, 30, 60), (10, 10, 20)); d = ImageDraw.Draw(img)
            d.rounded_rectangle((80, 1000, 1000, 1600), 30, fill=(240, 220, 120), outline=(20, 20, 20), width=14)
            text(d, (540, 1220), "WE'LL BE", F(FL, 110), fill=(20, 20, 20), stroke=0); text(d, (540, 1360), "RIGHT BACK", F(FL, 110), fill=(20, 20, 20), stroke=0)
            label(d, "CUT TO COMMERCIAL", WHITE, 880, 80)
    elif k == 'peace':
        x = 300 + ((t - T(16)) * 120) % 400
        cloud(d, x - 200, 1640, t, 1.1); d = TH(img, x, 0.6, mouth='laugh', eyes='normal', arm_up=True); peace(d, x, FB, 0.6)
        if t >= T(18):
            d.polygon([(860, 1150), (1000, 1400), (720, 1400)], fill=(255, 220, 0), outline=(20, 20, 20)); text(d, (860, 1320), "!", F(FL, 140), fill=(20, 20, 20), stroke=0)
        label(d, step(t, [(T(16), "THE PEACE SIGN"), (T(17), "NOT A TAUNT"), (T(18), "IT'S A WARNING")]), WHITE, 960, 84)
    elif k == 'stop':
        d = TH(img, 360, 0.6, mouth='smug')
        if t >= T(20): d = P(img, 'cb', 800, 0.55, mouth='flat'); mask(d, 800, FB, 0.55)
        if t >= T(21):
            d.ellipse((620, 1100, 820, 1300), fill=(200, 200, 210), outline=(30, 30, 30), width=8)
            for a in range(4):
                aa = a * 1.57 + t * 20; d.line((720, 1200, 720 + math.cos(aa) * 85, 1200 + math.sin(aa) * 85), fill=(30, 30, 30), width=18)
        if t >= T(22):
            for i in range(8):
                ph = (t * 0.7 + i / 8) % 1; x = 160 + i * 50 + math.sin(t * 3 + i) * 40; y = 1200 + ph * 500
                d.rectangle((x - 30, y - 20, x + 30, y + 20), fill=WHITE, outline=(170, 170, 200), width=3)
        label(d, step(t, [(T(19), "HOW DO YOU STOP IT?"), (T(20), "GAS MASKS"), (T(21), "FANS"), (T(22), "DRYER SHEETS IN HIS PANTS")]), WHITE, 960, 76)
    elif k == 'more':
        table(d); pot(d, 760, 1420, 1.0); d = TH(img, 360, 0.55, fb=1480, mouth='laugh' if t >= T(24) else 'smug')
        x, y, S = mouthpt(360, 1480, 0.55); d.line((x + 20, y + 10, x + 380, y + 80), fill=(150, 150, 160), width=10)
        label(d, "NOTHING WORKS" if t < T(24) else "MORE CHILI", (255, 140, 60) if t >= T(24) else WHITE, 1640, 90)
    elif k == 'salad':
        table(d)
        if t < T(26):
            salad(d, 760, 1430); d = TH(img, 360, 0.55, fb=1480, mouth='o', eyes='wide'); label(d, "A SALAD. BY ACCIDENT.", (120, 220, 90), 1640, 80)
        else:
            sh = math.sin(t * 30) * 5; d = TH(img, 540 + sh, 0.62, fb=1480, mouth='flat', eyes='angry')
            text(d, (800, 1150), "...", F(FL, 120), fill=WHITE, stroke=8); label(d, "NOTHING COMES OUT", WHITE, 1640, 84)
    elif k == 'slow':
        board(d, [("40 YD DASH", WHITE), ("5.9", (240, 60, 60))], y0=880, w=520)
        if t < T(27) + 2.4: d = TH(img, 540, 0.55, mouth='o', eyes='wide')
        else:
            d = TH(img, 480, 0.55, fb=1850, angle=60, mouth='yell', eyes='wide'); d = P(img, 'k', 720, 0.5, fb=1850, angle=40, mouth='laugh', eyes='angry')
            text(d, (600, 1450), "TACKLED BY THE KICKER", F(FL, 56), fill=(255, 220, 0), stroke=8)
    elif k == 'chef':
        d = P(img, 'chef', 540, 0.62, mouth='o', eyes='wide')
        x, y, S = sp(540, FB, 0.62, 450, 120); d.rounded_rectangle((x - 140, y - 160, x + 140, y + 20), 50, fill=WHITE, outline=(20, 20, 20), width=6)
        salad(d, 860, 1500, 0.8)
        stamp(img, "FIRED", 540, 1000, T(28) + 0.3, t, size=150)
    elif k == 'outro':
        cloud(d, 280, 1640, t, 1.1); d = TH(img, 420, 0.5, mouth='laugh', arm_up=True); peace(d, 420, FB, 0.5)
        vote(d, "PLAY CB VS TYREEK'S FARTS?")
