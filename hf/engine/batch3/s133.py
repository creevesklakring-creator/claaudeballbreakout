T = lambda i: SENT[i][0]
AR = (167, 25, 48); BK = (20, 20, 20)
CHARS['kp'] = player('8', (100, 65, 46), AR, numcol=WHITE, stroke=BK, pants=WHITE, hair=(20, 15, 10), style='short', beard='stubble', big=True, trim=BK)
CHARS['bj'] = player('7', (112, 74, 52), AR, numcol=WHITE, stroke=BK, pants=WHITE, hair=(20, 15, 10), style='short', beard='stubble', trim=BK)
CHARS['dl'] = player('5', (100, 66, 46), AR, numcol=WHITE, stroke=BK, pants=WHITE, hair=(20, 15, 10), style='short', beard='stubble', big=True, trim=BK)
CHARS['ks'] = coach((238, 205, 182), BK, hair=(110, 78, 50), style='short', pants=(40, 40, 45))
CHARS['mp'] = player('9', (108, 70, 50), AR, numcol=WHITE, stroke=BK, pants=WHITE, hair=(20, 15, 10), style='bald', beard='full', trim=BK)
CHARS['ot'] = player('85', (230, 195, 170), (0, 60, 120), numcol=WHITE, stroke=BK, pants=(200, 200, 205), hair=(120, 80, 40), style='short', big=True)
CHARS['zk'] = civ((225, 190, 160), hair=(90, 70, 50), style='short', outfit='shirt')
SCENES = [dict(k='intro', t=0.0, title='PRIMETIME FUEL'), dict(k='cool', t=T(1), title='SUNDAY NIGHT'), dict(k='eat', t=T(7), title='DINNER IS SERVED'),
 dict(k='team', t=T(8), title='THE TEAMMATES'), dict(k='ks', t=T(10), title='KEVIN STEFANSKI'), dict(k='game', t=T(12), title='NATIONAL TV'),
 dict(k='rit', t=T(16), title='THE RITUAL'), dict(k='ape', t=T(20), title='THE TRANSFORMATION'), dict(k='zoo', t=T(22), title='THE ZOO'),
 dict(k='ot', t=T(23), title='THE COPYCATS'), dict(k='mp', t=T(24), title='MICHAEL PENIX JUNIOR'), dict(k='outro', t=T(25), title='YOU DECIDE')]
FLD = stadium(AR, BK); LR = lockerroom(AR)
BG = {s['k']: (LR if s['k'] in ('cool', 'eat', 'team', 'ks', 'rit', 'ot') else FLD) for s in SCENES}
def KP(img, x, sc=0.62, fb=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'kp', x, sc, fb=fb, **kw); twists_top(d, x, fb, sc); return d
def plac(d, x, y, s=1.0, bites=0):
    d.ellipse((x - 140 * s, y - 30 * s, x + 140 * s, y + 40 * s), fill=WHITE, outline=BK, width=5)
    d.ellipse((x - 100 * s, y - 70 * s, x + 100 * s, y + 20 * s), fill=(140, 30, 45), outline=(70, 10, 20), width=max(2, int(5 * s)))
    for i in range(5): a = i * 1.25; d.line((x, y - 25 * s, x + math.cos(a) * 85 * s, y - 25 * s + math.sin(a) * 38 * s), fill=(90, 20, 80), width=max(2, int(5 * s)))
    for i in range(bites): bx = x + 100 * s - i * 34 * s; d.ellipse((bx - 26 * s, y - 75 * s, bx + 26 * s, y - 30 * s), fill=(235, 220, 200) if False else (0, 0, 0, 0))
def cooler(d, x, y, s=1.0, open_=False):
    d.rounded_rectangle((x - 110 * s, y - 70 * s, x + 110 * s, y + 70 * s), int(16 * s), fill=(40, 110, 200), outline=BK, width=6)
    if open_: d.polygon([(x - 110 * s, y - 70 * s), (x + 110 * s, y - 70 * s), (x + 90 * s, y - 170 * s), (x - 130 * s, y - 150 * s)], fill=WHITE, outline=BK)
    else: d.rectangle((x - 116 * s, y - 86 * s, x + 116 * s, y - 60 * s), fill=WHITE, outline=BK, width=5)
def utens(d, x, y, s=1.0):
    fx, kx = x - 260, x + 260; yy = 1700
    d.line((fx, yy, fx, yy - 150), fill=(190, 190, 200), width=12)
    for i in range(3): d.line((fx - 14 + i * 14, yy - 150, fx - 14 + i * 14, yy - 190), fill=(190, 190, 200), width=6)
    d.line((kx, yy, kx, yy - 120), fill=(190, 190, 200), width=12); d.polygon([(kx - 14, yy - 120), (kx + 16, yy - 120), (kx + 2, yy - 200)], fill=(190, 190, 200))
def napkin(d, x, fb, sc):
    cx, cy, S = sp(x, fb, sc, 450, 600); d.polygon([(cx - 90 * S, cy - 40 * S), (cx + 90 * S, cy - 40 * S), (cx, cy + 120 * S)], fill=WHITE, outline=BK)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = KP(img, 540, 0.62, mouth='laugh'); utens(d, 540, 1470, 0.8); plac(d, 540, 1560, 1.0); label(d, "KYLE PITTS", WHITE, 880, 90)
    elif k == 'cool':
        op = t >= T(4) + 0.6; d = KP(img, 380, 0.6, mouth='smug'); cooler(d, 780, 1700, 1.2, open_=op)
        if t >= T(5): plac(d, 780, 1560, 0.9)
        if t < T(3): label(d, "NUMBER 8 BRINGS A COOLER", WHITE, 880, 76)
        elif t < T(4): label(d, "SNACKS?", WHITE, 880, 110)
        elif t < T(6): label(d, "A GORILLA PLACENTA", (255, 120, 120), 880, 86)
        else: label(d, "FRESH.", (255, 120, 120), 880, 120)
    elif k == 'eat':
        d = KP(img, 540, 0.62, mouth='laugh'); napkin(d, 540, FB, 0.62); plac(d, 540, 1600, 1.1); utens(d, 540, 1520, 0.8); label(d, "FORK. KNIFE. NAPKIN.", WHITE, 880, 84)
    elif k == 'team':
        if t < T(9): x = 540 + (t - T(8)) * 160; d = P(img, 'bj', x, 0.6, mouth='flat'); dread_hair(d, x, FB, 0.6, t, length=140, n=11); label(d, "BIJAN WALKS OUT", WHITE, 880, 90)
        else:
            d = P(img, 'dl', 640, 0.6, fb=FB + 40, mouth='o', eyes='sleep'); d.rounded_rectangle((260, 1520, 460, 1840), 20, fill=(90, 95, 105), outline=BK, width=6)
            for i in range(6): px = 460 - (t * 120 + i * 30) % 160; d.ellipse((px - 14, 1420 + i * 14, px + 14, 1448 + i * 14), fill=(170, 200, 90))
            label(d, "DRAKE LONDON THROWS UP", WHITE, 880, 78)
    elif k == 'ks':
        d = P(img, 'ks', 300, 0.6, mouth='o', eyes='wide'); KP(img, 760, 0.6, mouth='smug'); d = ImageDraw.Draw(img)
        if t < T(11): bubble(d, 300, 980, 460, 120, "WHERE DID YOU\nGET THAT?", 46)
        else: bubble(d, 760, 980, 460, 120, "I GOT A GUY\nAT THE ZOO", 46)
    elif k == 'game':
        d = KP(img, 540, 0.6, mouth='laugh', arm_up=True)
        if t < T(13): label(d, "HE CATCHES EVERYTHING", WHITE, 880, 80)
        elif t < T(15): board(d, [("12 CATCHES", WHITE), ("2 TOUCHDOWNS", (255, 200, 60))], 900)
        else: d.rounded_rectangle((60, 940, 1020, 1840), 16, outline=(220, 30, 40), width=10); text(d, (170, 990), "LIVE", F(FA, 50), fill=(220, 30, 40), stroke=0); label(d, "ON NATIONAL TELEVISION", WHITE, 880, 76)
    elif k == 'rit':
        d = KP(img, 540, 0.6, mouth='laugh'); n = 2 if t >= T(19) else 1
        for i in range(n): plac(d, 540 + (i - (n - 1) / 2) * 260, 1640, 0.85)
        lab = "PRIMETIME RITUAL" if t < T(17) else ("SUNDAY NIGHT" if t < T(18) else ("MONDAY NIGHT" if t < T(19) else "THURSDAY: DOUBLE"))
        label(d, lab, WHITE, 880, 90)
    elif k == 'ape':
        if t < T(21): d = KP(img, 540, 0.62, mouth='yell', arm_up=(int(t * 6) % 2 == 0)); text(d, (540, 1080), "THUMP THUMP", F(FA, 80), fill=(255, 200, 60), stroke=8); label(d, "BEATING HIS CHEST", WHITE, 880, 84)
        else: x = 250 + ((t - T(21)) * 150) % 500; d = KP(img, x, 0.58, fb=FB + 120, mouth='smug'); label(d, "KNUCKLE WALKING TO THE HUDDLE", WHITE, 880, 66)
    elif k == 'zoo':
        d = KP(img, 700, 0.6, mouth='laugh'); P(img, 'zk', 280, 0.54, mouth='smile', arm_up=True); d = ImageDraw.Draw(img)
        d.rounded_rectangle((380, 1150, 560, 1290), 10, fill=(230, 40, 50), outline=BK, width=5); text(d, (470, 1220), "XMAS", F(FA, 40), fill=WHITE, stroke=3)
        label(d, "A CHRISTMAS CARD FROM THE ZOO", WHITE, 880, 66)
    elif k == 'ot':
        d = P(img, 'ot', 540, 0.62, mouth='o', eyes='wide'); sweat(d, 540, FB, 0.62, t); plac(d, 540, 1620, 1.0); label(d, "NOBODY CAN FINISH A WHOLE ONE", WHITE, 880, 66)
    elif k == 'mp':
        d = P(img, 'mp', 300, 0.6, mouth='smile', arm_up=True); durag(d, 300, FB, 0.6, t); KP(img, 760, 0.6, mouth='laugh'); d = ImageDraw.Draw(img)
        p = ((t - T(24)) % 1.2) / 1.2; ball(img, 380 + p * 330, 1250 - math.sin(p * 3.14) * 180, 0.9, p * 360); d = ImageDraw.Draw(img)
        label(d, "EVERY SINGLE PLAY", WHITE, 880, 90)
    elif k == 'outro':
        d = KP(img, 540, 0.6, mouth='smug'); cooler(d, 840, 1720, 0.9); vote2(d, "WHAT IS HE EATING BEFORE THE PLAYOFFS?", "WHOLE GORILLA", "TWO PLACENTAS")
