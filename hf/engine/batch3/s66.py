T = lambda i: SENT[i][0]
RK = (20, 20, 22); RS = (165, 172, 175)
CHARS['fm'] = player('15', (225, 185, 155), RK, numcol=WHITE, stroke=RS, pants=RS, hair=(45, 32, 22), style='swoop', trim=RS)
CHARS['tt'] = player('1', (95, 62, 44), RK, numcol=WHITE, stroke=RS, pants=RS, hair=(20, 15, 10), trim=RS)
CHARS['d1'] = player('54', (200, 160, 125), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30))
CHARS['d2'] = player('31', (110, 72, 50), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30), beard='full')
SCENES = [dict(k='intro', t=0.0, title='THE BARBER'), dict(k='fm', t=T(1), title='THE QB'), dict(k='tt', t=T(5), title='THE WR'),
 dict(k='view', t=T(8), title='THE VIEW'), dict(k='think', t=T(11), title='OBSESSED'), dict(k='shave', t=T(12), title='THE FIRST SHAVE'),
 dict(k='strip', t=T(15), title='PERFECTION'), dict(k='daily', t=T(17), title='EVERY DAY'), dict(k='bag', t=T(22), title='THE BAG'),
 dict(k='slick', t=T(24), title='GAME DAY'), dict(k='tds', t=T(26), title='3 TDS'), dict(k='outro', t=T(27), title='YOU DECIDE')]
FIELD = stadium(RK, RS)
LR = lockerroom((50, 50, 55))
BG = dict(intro=LR, fm=FIELD, tt=FIELD, view=FIELD, think=LR, shave=LR, strip=LR, daily=LR, bag=LR, slick=FIELD, tds=FIELD, outro=FIELD)
TSK = (95, 62, 44); FUZZ = (235, 210, 120)
def lowback(img, cx, fb, sc, t, fuzz=1.0, cream=0.0, strip=0.0):
    d = backview(img, 'tt', cx, fb, sc, t); S = sc * 1.25
    x0, y0, _ = sp(cx, fb, sc, 325, 700); x1, y1, _ = sp(cx, fb, sc, 575, 835)
    d.rectangle((x0, y0, x1, y1), fill=TSK, outline=(20, 20, 20), width=max(2, int(5 * S)))
    rnd = random.Random(4)
    for i in range(int(60 * fuzz)):
        hx, hy = rnd.uniform(x0 + 8, x1 - 8), rnd.uniform(y0 + 8, y1 - 8)
        if strip and hx < x0 + (x1 - x0) * strip: continue
        d.line((hx, hy, hx + rnd.uniform(-4, 4) * S, hy - 10 * S), fill=FUZZ, width=max(2, int(3 * S)))
    if cream:
        for i in range(int(14 * cream)):
            cx2 = x0 + 20 + (i * 47) % (x1 - x0 - 40); cy2 = y0 + 25 + (i * 31) % (y1 - y0 - 50); d.ellipse((cx2 - 26 * S, cy2 - 20 * S, cx2 + 26 * S, cy2 + 20 * S), fill=WHITE)
    return d, (x0, y0, x1, y1)
def razor(d, x, y, s=1.0):
    d.rounded_rectangle((x - 14 * s, y, x + 14 * s, y + 140 * s), int(10 * s), fill=(245, 130, 180), outline=(20, 20, 20), width=4)
    d.rounded_rectangle((x - 50 * s, y - 24 * s, x + 50 * s, y + 6 * s), int(6 * s), fill=(245, 130, 180), outline=(20, 20, 20), width=4); d.line((x - 44 * s, y - 9 * s, x + 44 * s, y - 9 * s), fill=(200, 200, 210), width=4)
def can(d, x, y, s=1.0):
    d.rounded_rectangle((x - 34 * s, y - 100 * s, x + 34 * s, y + 70 * s), int(10 * s), fill=(60, 130, 220), outline=(20, 20, 20), width=4); d.rectangle((x - 14 * s, y - 130 * s, x + 14 * s, y - 100 * s), fill=WHITE, outline=(20, 20, 20), width=3)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'fm', 790, 0.74, mouth='laugh', eyes='side_l', arm_up=True); x, y, S = sp(790, FB, 0.74, 600, 260); razor(d, x, y - 30, 1.0)
        d, (x0, y0, x1, y1) = lowback(img, 360, FB, 0.6, t, cream=1.0 if t < 3 else 0.6, strip=0 if t < 3 else min(1, (t - 3) / 2.5))
        label(d, "MENDOZA SHAVES TUCKER", FUZZ, 880, 84)
    elif k == 'fm':
        d = P(img, 'fm', 760, 0.74, mouth='smile')
        x0 = 990; d.line((x0, FB, x0, FB - 1100 * 0.74 * 1.25 + 120), fill=WHITE, width=8)
        for j in range(7): yy = FB - j * 150; d.line((x0 - 20, yy, x0, yy), fill=WHITE, width=6)
        card(d, t, [(T(1), "FERNANDO MENDOZA"), (T(2), "RAIDERS QB #15"), (T(3), "#1 OVERALL PICK"), (T(4), "6 FOOT 5")], hl=RS, x=300, size=42, gap=72)
    elif k == 'tt':
        d = P(img, 'fm', 300, 0.74, mouth='smile'); d = P(img, 'tt', 780, 0.56, mouth='o', eyes='wide')
        card(d, t, [(T(5), "TRE TUCKER"), (T(6), "RAIDERS WR #1")], hl=RS, x=780, y0=880, size=40, gap=60)
        if t >= T(7): bubble(d, 700, 1120, 600, 140, "DIDN'T REALIZE\nHOW TALL HE WAS", 42)
    elif k == 'view':
        if t < T(9) + 1.0: d = P(img, 'fm', 540, 0.8, mouth='smug', eyes='side_l'); label(d, "NOW WE KNOW WHY", WHITE, 880, 84)
        else:
            img = grad((60, 40, 30), (110, 70, 50)); d = ImageDraw.Draw(img)
            rnd = random.Random(2)
            for i in range(80):
                hx, hy = rnd.uniform(100, 980), rnd.uniform(1000, 1800); d.line((hx, hy, hx + rnd.uniform(-10, 10), hy - 40), fill=FUZZ, width=6)
            for j in range(10): a = j * 0.63 + t; d.line((540 + math.cos(a) * 420, 1400 + math.sin(a) * 420, 540 + math.cos(a) * 470, 1400 + math.sin(a) * 470), fill=(255, 240, 150), width=6)
            label(d, "SOFT BLOND PEACH FUZZ", FUZZ, 880, 84)
    elif k == 'think':
        d = P(img, 'fm', 380, 0.7, mouth='flat', eyes='side_r'); d.ellipse((560, 900, 1000, 1200), fill=WHITE, outline=(20, 20, 20), width=6)
        for i in range(3): d.ellipse((520 - i * 40, 1230 + i * 30, 550 - i * 40, 1260 + i * 30), fill=WHITE, outline=(20, 20, 20), width=4)
        rnd = random.Random(3)
        for i in range(30): hx, hy = rnd.uniform(620, 940), rnd.uniform(960, 1140); d.line((hx, hy, hx + 4, hy - 20), fill=(200, 170, 80), width=5)
    elif k == 'shave':
        d, box = lowback(img, 380, FB, 0.62, t, cream=1.0 if t >= T(13) else 0)
        d = P(img, 'fm', 820, 0.74, mouth='smug', arm_up=True); x, y, S = sp(820, FB, 0.74, 600, 260)
        if t < T(13): can(d, x, y - 40, 1.0)
        else: razor(d, x, y - 30, 1.0)
        label(d, step(t, [(T(12), "SHAVING CREAM + PINK RAZOR"), (T(13), "TUCKER: FROZEN"), (T(14), "*SHHHK*")]), WHITE, 880, 70)
    elif k == 'strip':
        d, (x0, y0, x1, y1) = lowback(img, 540, FB + 130, 1.4, t, cream=0.0, strip=min(1, (t - T(15)) / 1.5))
        sx = x0 + (x1 - x0) * min(1, (t - T(15)) / 1.5); razor(d, sx, y0 + 40, 1.6)
        if t >= T(16): d = P(img, 'fm', 880, 0.4, fb=FB, mouth='flat', eyes='sleep'); tears(d, 880, FB, 0.4, t)
        label(d, "ONE PERFECT STRIP" if t < T(16) else "MENDOZA: ALMOST CRIES", FUZZ, 880, 80)
    elif k == 'daily':
        part = step(t, [(T(17), 0), (T(18), 0), (T(19), 1), (T(20), 2), (T(21), 3)])
        if part == 0: d, b = lowback(img, 540, FB, 0.7, t, cream=0.8)
        elif part == 1:
            d = P(img, 'tt', 540, 0.7, mouth='o', eyes='wide'); chest_skin(d, 540, FB, 0.7, TSK)
            for s in (-1, 1): x, y, S = chestpt(540, FB, 0.7, s); d.ellipse((x - 50 * S, y - 40 * S, x + 50 * S, y + 40 * S), fill=WHITE)
        elif part == 2:
            for i in range(4): d.ellipse((260 + i * 150, 1300, 380 + i * 150, 1460), fill=TSK, outline=(20, 20, 20), width=6); d.ellipse((290 + i * 150, 1330, 350 + i * 150, 1370), fill=WHITE)
        else:
            for i in range(5): d.rounded_rectangle((200 + i * 140, 1350, 320 + i * 140, 1550), 50, fill=TSK, outline=(20, 20, 20), width=6); d.ellipse((230 + i * 140, 1370, 290 + i * 140, 1420), fill=(240, 240, 240))
        if part >= 2: razor(d, 860, 1100, 1.2)
        label(d, step(t, [(T(17), "EVERY DAY"), (T(18), "THE LOWER BACK"), (T(19), "AROUND THE NIPPLES"), (T(20), "THE KNUCKLES"), (T(21), "TOPS OF HIS TOES")]), WHITE, 880, 84)
    elif k == 'bag':
        d = P(img, 'fm', 360, 0.68, mouth='smile', arm_up=True)
        d.rounded_rectangle((640, 1250, 960, 1650), 20, fill=(230, 240, 250), outline=(120, 140, 170), width=8); d.rectangle((640, 1250, 960, 1290), fill=(60, 130, 220))
        rnd = random.Random(8)
        for i in range(40): hx, hy = rnd.uniform(670, 930), rnd.uniform(1330, 1620); d.line((hx, hy, hx + 4, hy - 16), fill=FUZZ, width=5)
        label(d, "THE FUZZ: BAGGED" if t < T(23) else "'IT'S FOR LUCK'", FUZZ, 880, 84)
    elif k == 'slick':
        x = 540 + math.sin(t * 3) * 100; d = P(img, 'tt', x, 0.6, mouth='laugh', eyes='angry')
        for j in range(6): a = j * 1.05 + t * 4; d.line((x + math.cos(a) * 200, 1500 + math.sin(a) * 300, x + math.cos(a) * 230, 1500 + math.sin(a) * 340), fill=WHITE, width=6)
        for i, (dx, kk) in enumerate(((180, 'd1'), (900, 'd2'))): d = P(img, kk, dx, 0.5, fb=FB + 30, angle=70 if (t + i) % 1.4 > 0.7 else -70, mouth='o', eyes='wide')
        label(d, "TOO SMOOTH TO GRAB" if t < T(25) else "LIKE A GREASED PIG", WHITE, 880, 84)
    elif k == 'tds':
        board(d, [("TOUCHDOWNS: 3", (120, 220, 120))], y0=860, w=560)
        d = P(img, 'tt', 360, 0.6, mouth='laugh', arm_up=True); d = P(img, 'fm', 780, 0.72, mouth='smile')
        d.rounded_rectangle((560, 1500, 680, 1720), 20, fill=(250, 240, 220), outline=(20, 20, 20), width=6); text(d, (620, 1620), "LOTION", F(FL, 26), fill=(20, 20, 20), stroke=0)
    elif k == 'outro':
        d, b = lowback(img, 360, FB, 0.55, t, cream=0.6); d = P(img, 'fm', 800, 0.66, mouth='laugh', arm_up=True); x, y, S = sp(800, FB, 0.66, 600, 260); razor(d, x, y - 30, 0.9)
        vote(d, "LET YOUR QB SHAVE YOUR BACK?")
