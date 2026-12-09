T = lambda i: SENT[i][0]
KR = (227, 24, 55); KY = (255, 184, 28); PMS = (205, 150, 112); SWB = (150, 210, 255)
CHARS['ar'] = player('', (240, 200, 180), (220, 40, 60), pants=(200, 180, 140), hair=(240, 240, 240), style='short', beard='mustache', big=True, trim=(220, 40, 60))
CHARS['pm'] = player('15', PMS, KR, numcol=WHITE, stroke=(20, 20, 20), pants=WHITE, hair=(60, 40, 25), style='short', beard='stubble', trim=KY)
CHARS['tk'] = player('87', (235, 200, 175), KR, numcol=WHITE, stroke=(20, 20, 20), pants=WHITE, hair=(115, 80, 50), style='swoop', beard='full', trim=KY)
CHARS['tr'] = coach((200, 150, 110), KR, hair=(40, 30, 20), style='short', pants=(40, 40, 45))
CHARS['judge'] = civ((230, 195, 170), hair=(150, 150, 150), style='balding', outfit='robe')
CHARS['law'] = civ((120, 80, 55), hair=(20, 15, 10), style='short', outfit='suit')
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop'), ((240, 210, 190), (200, 170, 90), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
SCENES = [dict(k='intro', t=0.0, title="ANDY'S CANDIES"), dict(k='sweat', t=T(1), title='CHIEFS PRACTICE'), dict(k='lick', t=T(3), title='THE DISCOVERY'),
 dict(k='shop', t=T(5), title='GRAND OPENING'), dict(k='flav', t=T(7), title='THE MENU'), dict(k='pm', t=T(8), title='PATRICK MAHOMES'),
 dict(k='tk', t=T(9), title='TRAVIS KELCE'), dict(k='copy', t=T(10), title='COPYCATS'), dict(k='line', t=T(11), title='THE LINE'),
 dict(k='court', t=T(12), title='GATORADE SUES'), dict(k='hydr', t=T(14), title='OPEN YEAR ROUND'), dict(k='outro', t=T(15), title='YOU DECIDE')]
FIELD = stadium(KR, KY)
CT = Image.new('RGBA', (W, H), (110, 80, 60, 255)); _d = ImageDraw.Draw(CT); _d.rectangle((0, 1450, W, H), fill=(80, 55, 40))
for _i in range(6): _d.rectangle((60 + _i * 170, 300, 120 + _i * 170, 1450), fill=(130, 95, 70))
BG = dict(intro=FIELD, sweat=FIELD, lick=FIELD, shop=FIELD, flav=FIELD, pm=FIELD, tk=FIELD, copy=FIELD, line=FIELD, court=CT, hydr=FIELD, outro=FIELD)
LCOL = [(120, 200, 255), (200, 120, 60), (255, 120, 160), (140, 230, 140)]
def AR(img, x, sc=0.62, fb=None, t=0, sw=True, crystals=False, **kw):
    fb = FB if fb is None else fb; d = P(img, 'ar', x, sc, fb=fb, **kw)
    if kw.get('angle'): return d
    hawaiian(d, x, fb, sc)
    if sw: sweat(d, x, fb, sc, t, SWB, n=8)
    if crystals:
        for i in range(5): cx_, cy_, S = sp(x, fb, sc, 390 + i * 30, 430); d.polygon([(cx_, cy_ - 14 * S), (cx_ + 9 * S, cy_), (cx_, cy_ + 14 * S), (cx_ - 9 * S, cy_)], fill=(220, 245, 255), outline=(120, 170, 220))
    return d
def PM(img, x, sc=0.6, fb=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'pm', x, sc, fb=fb, **kw)
    if not kw.get('angle'): curly_top(d, x, fb, sc)
    return d
def store(d, x=540, y=1600, w=820):
    d.rectangle((x - w / 2, y - 560, x + w / 2, y), fill=(250, 240, 245), outline=(20, 20, 20), width=8)
    d.rectangle((x - w / 2 - 20, y - 660, x + w / 2 + 20, y - 540), fill=KR, outline=(20, 20, 20), width=8)
    text(d, (x, y - 600), "ANDY'S CANDIES", F(FL, 72), fill=KY, stroke=6)
    for i in range(9): d.polygon([(x - w / 2 + i * w / 9, y - 540), (x - w / 2 + (i + 1) * w / 9, y - 540), (x - w / 2 + (i + 0.5) * w / 9, y - 480)], fill=WHITE if i % 2 else KR)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = AR(img, 400, 0.62, t=t, mouth='smile', arm_up=True); lollipop(d, 790, 1080, 1.6, LCOL[0]); label(d, "ANDY REID'S SWEAT LOLLIPOPS", WHITE, 880, 66)
    elif k == 'sweat':
        d = AR(img, 540, 0.66, t=t * 1.6, crystals=t >= T(2) + 2.0, mouth='o')
        label(d, "AUGUST PRACTICE" if t < T(2) else ("CRYSTALS ON THE MUSTACHE" if t >= T(2) + 2.0 else "SWEATING THROUGH THE HAWAIIAN SHIRT"), WHITE, 880, 60 if T(2) <= t < T(2) + 2.0 else 76)
    elif k == 'lick':
        if t < T(3) + 2.0: d = AR(img, 330, 0.6, t=t, crystals=True, mouth='flat', eyes='side_r'); d = P(img, 'tr', 780, 0.56, mouth='o', arm_up=True); label(d, "A TRAINER LICKS ONE", WHITE, 880, 80)
        elif t < T(4):
            p = min(1, (t - T(3) - 2.0) / 1.5); P(img, 'tr', int(150 + p * 800), 0.56, mouth='laugh'); d = ImageDraw.Draw(img); speedlines(d, int(150 + p * 800) - 200, 1400, t)
            board(d, [("40 YARD DASH", WHITE), ("4.3", (255, 200, 60))], 980)
        else: d = AR(img, 540, 0.64, t=t, crystals=True, mouth='smug', eyes='side_r'); label(d, "REID KNOWS HE HAS SOMETHING", WHITE, 880, 70)
    elif k == 'shop':
        store(d); d = AR(img, 540, 0.44, fb=1860, t=t, mouth='smile', arm_up=True)
        label(d, "RIGHT OUTSIDE ARROWHEAD" if t < T(6) else "100% ANDY", WHITE, 880, 76)
    elif k == 'flav':
        for i, (nm, c_) in enumerate([("ORIGINAL", LCOL[0]), ("CHEESEBURGER", LCOL[1]), ("4TH QUARTER\nTIMEOUT", LCOL[2])]):
            if t >= T(7) + 1.2 * i:
                x = 220 + i * 320; lollipop(d, x, 1250, 1.5, c_)
                for j, ln in enumerate(nm.split('\n')): text(d, (x, 1530 + j * 60), ln, F(FL, 46), fill=WHITE, stroke=6)
        label(d, "FLAVORS", KY, 880, 90)
    elif k == 'pm':
        if t < T(8) + 2.0: d = PM(img, 540, 0.64, mouth='o'); lollipop(d, 720, 1150, 1.2, LCOL[0]); label(d, "MAHOMES EATS ONE", WHITE, 880, 84)
        else: p = (t - T(8) - 2.0) / 3.0; PM(img, int(150 + (p % 1) * 800), 0.6, mouth='laugh', arm_up=True); d = ImageDraw.Draw(img); speedlines(d, int(150 + (p % 1) * 800) - 200, 1400, t); label(d, "SCRAMBLING LIKE HE'S 19", WHITE, 880, 76)
    elif k == 'tk':
        d = P(img, 'tk', 330, 0.6, mouth='laugh', arm_up=True); d.rectangle((640, 1500, 960, 1760), fill=(200, 160, 110), outline=(20, 20, 20), width=6); text(d, (800, 1630), "CANDY", F(FL, 60), fill=KR, stroke=0)
        if t >= T(9) + 2.2: counter(d, "TOUCHDOWNS: %d" % min(3, 1 + int((t - T(9) - 2.2) / 0.6)), (80, 230, 120), y0=1000)
        label(d, "KELCE BUYS A WHOLE CASE", WHITE, 880, 72)
    elif k == 'copy':
        for i, x in enumerate((220, 540, 860)):
            P(img, 'tr', x, 0.42, fb=1880, mouth='flat'); d = ImageDraw.Draw(img); hx, hy, S = sp(x, 1880, 0.42, 450, 300); text(d, (hx, hy - 220 * S), "?", F(FL, 60), fill=WHITE, stroke=6)
        label(d, "NOBODY SWEATS LIKE ANDY REID", WHITE, 880, 68)
    elif k == 'line':
        store(d, 760, 1800, 420)
        for i in range(9):
            x = 560 - i * 115 + ((t * 40) % 115); P(img, 'f%d' % (i % 4), int(x), 0.3, fb=1860, mouth='smile'); d = ImageDraw.Draw(img)
        label(d, "AROUND THE STADIUM. TWICE.", WHITE, 880, 70)
    elif k == 'court':
        d.rectangle((300, 1260, 780, 1460), fill=(80, 50, 30), outline=(20, 20, 20), width=6)
        d = P(img, 'judge', 540, 0.4, fb=1440, mouth='flat')
        if t < T(13): d = P(img, 'law', 250, 0.5, fb=1900, mouth='yell', arm_up=True); d.rectangle((650, 1500, 950, 1750), fill=WHITE, outline=(20, 20, 20), width=5); text(d, (800, 1580), "LAWSUIT", F(FL, 48), fill=(200, 40, 40), stroke=0); text(d, (800, 1660), "GATORADE", F(FL, 40), fill=(20, 20, 20), stroke=0); label(d, "GATORADE FILES A LAWSUIT", WHITE, 880, 70)
        else:
            d = AR(img, 820, 0.5, fb=1900, t=t * 2, mouth='smug', arm_up=True)
            for i in range(6): xx = 480 + i * 30; drip(d, xx, 1160 + (i % 2) * 40, t + i * 0.3, SWB, 1.2)
            if t >= T(13) + 2.5: stamp(img, "CASE DISMISSED", 540, 1100, T(13) + 2.5, t, size=80); d = ImageDraw.Draw(img)
            label(d, "SWEATS ON THE JUDGE", WHITE, 880, 80)
    elif k == 'hydr':
        store(d); d = AR(img, 540, 0.44, fb=1860, t=t, mouth='laugh', arm_up=True)
        label(d, "OPEN YEAR ROUND" if t < T(14) + 2.4 else "MOST HYDRATED MAN IN AMERICA", WHITE, 880, 66)
    elif k == 'outro':
        d = AR(img, 330, 0.56, t=t, mouth='smug'); lollipop(d, 790, 1150, 1.5, LCOL[0])
        vote2(d, "HOW MANY RINGS ARE THEY WORTH?", "ONE", "THREE")
