T = lambda i: SENT[i][0]
GG = (24, 48, 40); GY = (255, 184, 28); BL = (230, 205, 150)
CHARS['ms'] = coach((240, 212, 190), (240, 230, 215), hair=BL, style='short', pants=(200, 185, 160))
CHARS['mb'] = player('74', (95, 62, 44), GG, numcol=WHITE, stroke=GY, pants=GY, hair=(20, 15, 10), beard='full', big=True, trim=GY)
CHARS['mbc'] = coach((95, 62, 44), (200, 40, 40), hair=(20, 15, 10), beard='full', pants=(60, 60, 70))
CHARS['fed'] = civ((215, 175, 145), hair=(40, 30, 20), outfit='suit')
CHARS['fed2'] = civ((120, 82, 58), hair=(20, 15, 10), outfit='suit')
SCENES = [dict(k='intro', t=0.0, title='BESTIES'), dict(k='mkt', t=T(1), title='THE FARMERS MARKET'), dict(k='eat', t=T(3), title='THE PIE CONTEST'),
 dict(k='meet', t=T(4), title='THE MEETING'), dict(k='match', t=T(5), title='INSEPARABLE'), dict(k='tart', t=T(9), title='THE LEMON TART'),
 dict(k='lock', t=T(10), title='THE LOCKER ROOM'), dict(k='money', t=T(11), title='TWO WEEKS LATER'), dict(k='feds', t=T(13), title='THE FEDS'),
 dict(k='tea', t=T(15), title='MARTHA'), dict(k='arrest', t=T(17), title='HOUSE ARREST'), dict(k='field', t=T(20), title='SUNDAYS'), dict(k='outro', t=T(21), title='YOU DECIDE')]
def market():
    im = grad((150, 200, 240), (210, 230, 245)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(120, 160, 90))
    for i, c in enumerate([(220, 70, 70), (70, 140, 220), (240, 190, 60)]):
        x = 60 + i * 340; d.rectangle((x, 900, x + 300, 960), fill=c)
        for j in range(5): d.rectangle((x + j * 60, 900, x + j * 60 + 30, 960), fill=WHITE)
        d.line((x + 10, 960, x + 10, 1550), fill=(120, 90, 60), width=10); d.line((x + 290, 960, x + 290, 1550), fill=(120, 90, 60), width=10)
    return im
def kitchen():
    im = grad((250, 240, 225), (230, 215, 195)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(170, 130, 90))
    d.rectangle((0, 1350, W, 1560), fill=(240, 240, 240), outline=(180, 180, 180), width=6); return im
MKT = market(); KIT = kitchen(); LOCK = lockerroom((30, 70, 55)); FIELD = stadium(GG, GY)
def sea():
    im = grad((140, 200, 240), (200, 230, 250)); d = ImageDraw.Draw(im); d.rectangle((0, 1450, W, H), fill=(40, 110, 170)); return im
SEA = sea()
BG = dict(intro=KIT, mkt=MKT, eat=MKT, meet=MKT, match=KIT, tart=KIT, lock=LOCK, money=SEA, feds=KIT, tea=KIT, arrest=KIT, field=FIELD, outro=KIT)
def bob(d, cx, fb, sc):
    for s in (-1, 1):
        x0, y0, S = sp(cx, fb, sc, 450 + s * 175 - 45, 170); x1, y1, _ = sp(cx, fb, sc, 450 + s * 175 + 45, 440)
        d.rounded_rectangle((x0, y0, x1, y1), int(40 * S), fill=BL, outline=(170, 145, 90), width=max(2, int(5 * S)))
    x0, y0, S = sp(cx, fb, sc, 270, 60); x1, y1, _ = sp(cx, fb, sc, 630, 300); d.chord((x0, y0, x1, y1), 180, 360, fill=BL, outline=(170, 145, 90))
def apron(d, cx, fb, sc, col=(250, 250, 250)):
    x0, y0, S = sp(cx, fb, sc, 360, 620); x1, y1, _ = sp(cx, fb, sc, 540, 1000); d.rounded_rectangle((x0, y0, x1, y1), int(20 * S), fill=col, outline=(150, 150, 150), width=max(2, int(4 * S)))
    hx, hy, _ = sp(cx, fb, sc, 450, 820); d.ellipse((hx - 30 * S, hy - 30 * S, hx + 30 * S, hy + 30 * S), outline=(220, 80, 80), width=max(2, int(6 * S)))
def MS(img, x, sc=0.6, fb=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'ms', x, sc, fb=fb, **kw); bob(d, x, fb, sc); return d
def phone(d, x, y, s=1.0, col=(30, 30, 35)):
    d.rounded_rectangle((x - 45 * s, y - 80 * s, x + 45 * s, y + 80 * s), int(12 * s), fill=col); d.rectangle((x - 35 * s, y - 62 * s, x + 35 * s, y + 62 * s), fill=(140, 200, 255))
def tart(d, x, y, s=1.0, note=True):
    d.polygon([(x - 120 * s, y + 60 * s), (x + 120 * s, y + 60 * s), (x, y - 100 * s)], fill=(250, 225, 90), outline=(200, 150, 60)); d.line((x - 120 * s, y + 60 * s, x + 120 * s, y + 60 * s), fill=(200, 150, 70), width=int(20 * s))
    if note: d.rectangle((x - 50 * s, y - 10 * s, x + 50 * s, y + 40 * s), fill=WHITE, outline=(120, 120, 120)); text(d, (x, y + 15 * s), "BUY", F(FL, int(26 * s)), fill=(40, 160, 60), stroke=0)
def cash(d, t, n=20):
    for i in range(n):
        x = (i * 131) % 1040 + 20; y = (i * 197 + t * 300) % 1700 + 200; d.rectangle((x, y, x + 90, y + 45), fill=(110, 190, 100), outline=(40, 110, 40), width=3); text(d, (x + 45, y + 22), "$", F(FL, 30), fill=(40, 110, 40), stroke=0)
def monitor(d, cx, fb, sc, t):
    x, y, S = sp(cx, fb, sc, 400, 1070); d.rectangle((x - 60 * S, y - 35 * S, x + 60 * S, y + 35 * S), fill=(40, 40, 45), outline=(200, 200, 200), width=3)
    if int(t * 3) % 2: d.ellipse((x - 10, y - 10, x + 10, y + 10), fill=(255, 60, 60))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img); cash(d, t, 12) if k == 'intro' else None
    if k == 'intro':
        d = P(img, 'mb', 740, 0.62, mouth='laugh'); d = MS(img, 320, 0.55, mouth='smug', eyes='side_l'); phone(d, 470, 1350, 1.0)
        label(d, "MARTHA STEWART + MEKHI BECTON", (255, 215, 60), 880, 70)
    elif k == 'mkt':
        d = MS(img, 400, 0.55, mouth='smile'); d.rectangle((560, 1500, 1000, 1560), fill=WHITE, outline=(150, 150, 150), width=4)
        for i in range(3): d.ellipse((600 + i * 130, 1430, 700 + i * 130, 1510), fill=(200, 120, 60), outline=(120, 70, 30), width=4)
        label(d, "GREEN BAY FARMERS MARKET" if t < T(2) else "JUDGING THE PIE CONTEST", WHITE, 880, 74)
    elif k == 'eat':
        d = P(img, 'mb', 540, 0.66, mouth='o', eyes='sleep'); x, y, S = mouthpt(540, FB, 0.66)
        for i in range(14): cx = x + math.sin(i * 2 + t * 6) * 120; cy = y + 60 + (i * 40 + t * 200) % 600; d.ellipse((cx - 10, cy - 8, cx + 10, cy + 8), fill=(220, 170, 100))
        label(d, "ATE THE WHOLE TABLE", (255, 215, 60), 880, 84)
    elif k == 'meet':
        d = P(img, 'mb', 760, 0.66, mouth='o', eyes='wide'); d = MS(img, 340, 0.46, mouth='smug', eyes='side_l')
        bubble(d, 420, 980, 720, 150, "\"YOU'RE GOING TO HELP\nME WITH SOMETHING.\"", 46)
    elif k == 'match':
        d = P(img, 'mbc', 760, 0.66, mouth='laugh'); apron(d, 760, FB, 0.66); d = MS(img, 330, 0.55, mouth='smile'); apron(d, 330, FB, 0.55)
        lab = step(t, [(T(5), "INSEPARABLE"), (T(6), "MATCHING APRONS"), (T(7), "MATCHING SWEATERS"), (T(8), "MATCHING BURNER PHONES")])
        if t >= T(8): phone(d, 540, 1300, 1.2, (240, 120, 160)); phone(d, 660, 1300, 1.2, (240, 120, 160))
        label(d, lab, WHITE, 880, 76)
    elif k == 'tart':
        tart(d, 540, 1350, 2.2); d = MS(img, 220, 0.4, fb=1850, mouth='smug'); label(d, "A STOCK TIP IN EVERY SLICE", (250, 225, 90), 880, 72)
    elif k == 'lock':
        d = P(img, 'mb', 540, 1.2, fb=FB + 480, mouth='smile', eyes='side_l'); phone(d, 700, 1500, 2.0)
        for i in range(12): px = 640 + (i * 37) % 120; py = 1380 + (i * 53) % 240; d.ellipse((px - 10, py - 8, px + 10, py + 8), fill=(250, 220, 90))
        label(d, "TEXTING HIS BROKER", WHITE, 900, 84)
    elif k == 'money':
        if t < T(12):
            cash(d, t, 30); counter(d, "PROFIT: $" + str(min(40, int((t - T(11)) * 14))) + ",000,000", (110, 220, 100), 880, 760)
        else:
            d.polygon([(200, 1400), (900, 1400), (820, 1560), (280, 1560)], fill=WHITE, outline=(60, 60, 70)); d.rectangle((380, 1250, 700, 1400), fill=(230, 230, 235), outline=(60, 60, 70), width=5)
            text(d, (560, 1490), "BIG TICKET", F(FL, 56), fill=GG, stroke=0); d = P(img, 'mb', 540, 0.3, fb=1260, mouth='laugh', arm_up=True); label(d, "THE YACHT", WHITE, 880, 90)
    elif k == 'feds':
        if t < T(14):
            d = P(img, 'fed', 760, 0.6, mouth='flat', eyes='angry'); d = P(img, 'fed2', 980, 0.6, mouth='flat', eyes='angry'); d = P(img, 'mbc', 300, 0.64, mouth='o', eyes='wide')
            label(d, "THE FEDS SHOWED UP", (255, 90, 90), 880, 84)
        else:
            d = P(img, 'mbc', 540, 1.2, fb=FB + 480, mouth='o', eyes='wide'); x, y, S = mouthpt(540, FB + 480, 1.2)
            for i in range(4): ph = ((t - T(14)) * 1.5 + i * 0.25) % 1; d.rectangle((x - 40 + (1 - ph) * 300, y - 30 - (1 - ph) * 300, x + 40 + (1 - ph) * 300, y + 20 - (1 - ph) * 300), fill=WHITE, outline=(120, 120, 120), width=3)
            label(d, "PAPER AND ALL", WHITE, 900, 90)
    elif k == 'tea':
        d = P(img, 'fed', 820, 0.55, mouth='o', eyes='wide'); d = MS(img, 380, 0.58, mouth='smug', eyes='side_l', arm_up=True); x, y, S = sp(380, FB, 0.58, 680, 200); mug(d, x, y + 30, 1.2, (170, 110, 60))
        if t >= T(16) + 1.6: bubble(d, 440, 960, 760, 150, "\"I'VE DONE THIS BEFORE, BOYS.\"", 50)
        else: label(d, "MARTHA STAYED CALM", WHITE, 880, 84)
    elif k == 'arrest':
        if t < T(18):
            d = P(img, 'mbc', 760, 0.6, mouth='flat'); monitor(d, 760, FB, 0.6, t); d = MS(img, 320, 0.55, mouth='flat'); monitor(d, 320, FB, 0.55, t); label(d, "HOUSE ARREST", (255, 90, 90), 880, 90)
        elif t < T(19):
            d = MS(img, 540, 0.62, mouth='smile', arm_up=True); x, y, S = sp(540, FB, 0.62, 680, 200); tart(d, x + 40, y + 60, 0.8, False)
            d.rectangle((80, 820, 380, 940), fill=(220, 60, 60)); text(d, (230, 880), "ON AIR", F(FL, 52), fill=WHITE, stroke=0); label(d, "THE COOKING SHOW", WHITE, 1000, 70)
        else:
            d = P(img, 'mbc', 540, 1.2, fb=FB + 480, mouth='o', eyes='sleep')
            for i in range(5): tart(d, 220 + i * 160, 1820, 0.6, False)
            d.rectangle((80, 820, 380, 940), fill=(220, 60, 60)); text(d, (230, 880), "LIVE", F(FL, 52), fill=WHITE, stroke=0); label(d, "THE MUKBANG", WHITE, 1000, 70)
    elif k == 'field':
        d = P(img, 'mb', 540, 0.68, mouth='flat', eyes='side_l'); monitor(d, 540, FB, 0.68, t)
        if int(t * 3) % 2: text(d, (760, 1500), "*BEEP*", F(FL, 80), fill=(255, 60, 60), stroke=8)
        label(d, "BLOCKING IN AN ANKLE MONITOR", WHITE, 880, 64)
    elif k == 'outro':
        d = P(img, 'mb', 720, 0.5, mouth='smile'); d = MS(img, 340, 0.45, mouth='smug'); vote(d, "SHOULD THEY OPEN A HEDGE FUND?")
