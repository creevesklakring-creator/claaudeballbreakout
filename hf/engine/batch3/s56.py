T = lambda i: SENT[i][0]
RB = (0, 53, 148); GD = (255, 209, 0); NOG = (243, 228, 170)
CHARS['pk'] = player('12', (165, 115, 82), RB, numcol=WHITE, stroke=GD, pants=GD, hair=(25, 18, 12), beard='stubble', trim=GD)
CHARS['ms'] = player('9', (225, 185, 160), RB, numcol=WHITE, stroke=GD, pants=GD, hair=(110, 80, 55), beard='full', trim=GD)
CHARS['ol'] = player('70', (200, 160, 125), RB, numcol=WHITE, stroke=GD, pants=GD, big=True, beard='full', hair=(90, 60, 35))
CHARS['mv'] = coach((232, 196, 170), RB, hair=(80, 60, 40), style='swoop')
CHARS['fan'] = civ((200, 150, 110), hair=(40, 30, 20))
CHARS['fan2'] = civ((235, 200, 175), hair=(170, 120, 60))
SCENES = [dict(k='intro', t=0.0, title='EGGNOG NIPPLES'), dict(k='bio', t=T(1), title='THE RECEIVER'), dict(k='dec', t=T(6), title='DECEMBER'),
 dict(k='nog', t=T(10), title='THE NOG'), dict(k='hide', t=T(14), title='THE COVER-UP'), dict(k='fest', t=T(17), title='THE SMELL'),
 dict(k='huddle', t=T(19), title='THE RAMS'), dict(k='candle', t=T(22), title='THE STADIUM'), dict(k='city', t=T(23), title='LOS ANGELES'),
 dict(k='mugs', t=T(26), title='THE LINE'), dict(k='wk17', t=T(28), title='WEEK 17'), dict(k='outro', t=T(30), title='YOU DECIDE')]
FIELD = stadium(RB, GD)
def city_bg():
    im = grad((250, 170, 110), (255, 220, 160)); d = ImageDraw.Draw(im)
    for i in range(8): d.rectangle((i * 140, 900 - (i * 53 % 4) * 90, i * 140 + 110, 1400), fill=(90, 90, 110))
    d.rectangle((0, 1400, W, H), fill=(70, 70, 75))
    for i in range(6): d.rectangle((i * 200 + 40, 1640, i * 200 + 140, 1660), fill=(240, 220, 60))
    return im
BG = dict(intro=FIELD, bio=FIELD, dec=FIELD, nog=grad((60, 30, 20), (120, 60, 40)), hide=lockerroom((60, 80, 140)), fest=FIELD, huddle=FIELD,
 candle=FIELD, city=city_bg(), mugs=city_bg(), wk17=FIELD, outro=FIELD)
def spots(d, cx, fb, sc, t, r=40, drips=True):
    for s in (-1, 1):
        x, y, S = chestpt(cx, fb, sc, s); R = r * S
        d.ellipse((x - R, y - R, x + R, y + R), fill=NOG, outline=(200, 180, 120), width=max(2, int(4 * S)))
        for i in range(4): d.ellipse((x - R * 0.5 + i * R * 0.3, y - R * 0.3 + (i % 2) * R * 0.4, x - R * 0.5 + i * R * 0.3 + 6 * S, y - R * 0.3 + (i % 2) * R * 0.4 + 6 * S), fill=(150, 90, 40))
        if drips: drip(d, x, y + R * 0.6, t, NOG, S)
def PK(img, x, sc=0.62, fb=None, t=0, wet=True, r=40, **kw):
    fb = FB if fb is None else fb; d = P(img, 'pk', x, sc, fb=fb, **kw)
    if wet: spots(d, x, fb, sc, t, r)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = PK(img, 540, 0.7, t=t, r=55, mouth='o', eyes='wide'); snow(d, t, 30)
        label(d, "PUKA'S NIPPLES: EGGNOG", NOG, 960, 76)
    elif k == 'bio':
        d = PK(img, 770, wet=False, mouth='smile')
        card(d, t, [(T(1), "PUKA NACUA"), (T(2), "RAMS WR"), (T(3), "#12"), (T(4), "5TH ROUND PICK"), (T(5), "STAFFORD'S FAVORITE")], hl=GD, size=44, gap=72)
    elif k == 'dec':
        d = PK(img, 540, wet=t >= T(9), t=t, mouth='smile' if t < T(8) else 'o', eyes='normal' if t < T(8) else 'side_l')
        if T(7) <= t < T(8): x, y, S = sp(540, FB, 0.62, 450, 760); ball(img, x, y, 0.9); d = ImageDraw.Draw(img)
        snow(d, t, 30); label(d, step(t, [(T(6), "DECEMBER"), (T(7), "CATCHES A SLANT"), (T(8), "LOOKS DOWN..."), (T(9), "TWO WET SPOTS")]), WHITE, 960, 80)
    elif k == 'nog':
        d = PK(img, 540, 1.6, fb=FB + 650, t=t, r=50, mouth='o', eyes='side_l')
        label(d, step(t, [(T(10), "IT'S EGGNOG"), (T(11), "THICK"), (T(12), "WARM"), (T(13), "NUTMEG FLECKS")]), NOG, 1780, 96)
    elif k == 'hide':
        n = 1 + min(2, int((t - T(15)) / 0.5)) if t >= T(15) else 0
        d = PK(img, 540, 0.66, t=t, wet=t >= T(16), r=60, mouth='flat', eyes='side_r')
        if n: board(d, [(f"UNDERSHIRTS: {n}", WHITE)], y0=880, w=560)
        if t < T(15): label(d, "HIDE IT", WHITE, 960, 90)
        elif t >= T(16): label(d, "SOAKED THROUGH ALL 3", NOG, 1120, 70)
    elif k == 'fest':
        d = PK(img, 540, 0.62, t=t, mouth='smile')
        for i in range(12):
            a = i * 0.52 + t; x, y = 540 + math.cos(a) * 380, 1400 + math.sin(a) * 300
            d.polygon([(x, y - 22), (x + 8, y - 6), (x + 24, y), (x + 8, y + 6), (x, y + 22), (x - 8, y + 6), (x - 24, y), (x - 8, y - 6)], fill=(255, 230, 80) if i % 2 else (230, 60, 60))
        stink(d, 420, 1350, t, (240, 220, 160)); stink(d, 660, 1350, t + 0.5, (240, 220, 160))
        label(d, "SOMETHING STRANGE..." if t < T(18) else "EVERYONE GETS FESTIVE", (120, 220, 120), 960, 74)
    elif k == 'huddle':
        if t < T(20):
            for x in (230, 540, 850): d = P(img, 'ol', x, 0.5, mouth='laugh', eyes='sleep'); santa(d, x, FB, 0.5)
            notes(d, t); label(d, "O-LINE: CHRISTMAS CAROLS", WHITE, 960, 70)
        elif t < T(21):
            d = P(img, 'mv', 540, 0.66, mouth='laugh', headset=True); santa(d, 540, FB, 0.66); label(d, "MCVAY: SANTA HAT", WHITE, 960, 80)
        else:
            d = P(img, 'ms', 540, 0.66, mouth='smile'); x, y, S = sp(540, FB, 0.66, 450, 330)
            for i in range(9):
                a = math.pi * (0.9 + i * 0.15); d.line((x + math.cos(a) * 230 * S, y + math.sin(a) * 140 * S + 120 * S, x + math.cos(a + 0.15) * 230 * S, y + math.sin(a + 0.15) * 140 * S + 120 * S), fill=(80, 220, 120) if i % 2 else (255, 215, 0), width=18)
            label(d, "STAFFORD: TINSEL FACEMASK", WHITE, 960, 70)
    elif k == 'candle':
        d.ellipse((780, 380, 960, 560), fill=(255, 230, 90))
        h = 300 - (t - T(22)) * 40; d.rectangle((420, 1600 - h, 660, 1600), fill=(200, 40, 40), outline=(20, 20, 20), width=6)
        d.ellipse((380, 1560, 700, 1660), fill=(200, 40, 40)); d.line((540, 1600 - h, 540, 1560 - h), fill=(20, 20, 20), width=6)
        d.polygon([(540, 1490 - h), (520, 1545 - h), (560, 1545 - h)], fill=(255, 170, 40)); stink(d, 540, 1450 - h, t, (240, 220, 160))
        label(d, "SMELLS LIKE A CANDLE IN THE SUN", NOG, 960, 62)
    elif k == 'city':
        if t < T(25):
            for i, x in enumerate((180, 540, 900)): car(d, x, 1600, [(60, 120, 200), (200, 60, 60), (240, 240, 240)][i])
            text(d, (540, 1250), "405", F(FL, 120), fill=WHITE, stroke=10); label(d, "TRAFFIC ON THE 405: STOPPED", WHITE, 960, 68)
        else:
            for x in (180, 900): car(d, x, 1700, (60, 120, 200), 0.8)
            d = P(img, 'fan', 450, 0.55, mouth='laugh', eyes='sleep', arm_up=True); d = P(img, 'fan2', 630, 0.55, mouth='laugh', eyes='sleep')
            text(d, (540, 1150), "<3", F(FL, 110), fill=(240, 80, 100), stroke=10); label(d, "EVERYONE HUGS", WHITE, 960, 90)
    elif k == 'mugs':
        for i, x in enumerate((560, 720, 880, 1040)): d = P(img, 'fan' if i % 2 else 'fan2', x, 0.42, fb=FB - 20, mouth='smile'); x2, y2, S = sp(x, FB - 20, 0.42, 300, 830); mug(d, x2, y2, 0.8)
        d = PK(img, 240, 0.58, t=t, r=50, mouth='smile', eyes='sleep')
        label(d, "MUGS UP" if t < T(27) else "ONE AT A TIME", NOG, 960, 90)
    elif k == 'wk17':
        board(d, [("HOLIDAY CHEER: #1", (120, 220, 120))] + ([("DEHYDRATION: #1", (240, 80, 80))] if t >= T(29) else []), y0=860, w=760)
        d = PK(img, 540, 0.55, t=t, r=40, angle=0 if t < T(29) else 8, mouth='smile' if t < T(29) else 'o', eyes='normal' if t < T(29) else 'sleep')
        if t >= T(29): sweat(d, 540, FB, 0.55, t)
    elif k == 'outro':
        d = PK(img, 330, 0.55, t=t, r=45, mouth='smile'); mug(d, 760, 1600, 1.6); snow(d, t, 30)
        vote(d, "DRINK A MUG OF PUKA'S EGGNOG?")
