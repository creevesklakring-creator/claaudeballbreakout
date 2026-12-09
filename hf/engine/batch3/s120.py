T = lambda i: SENT[i][0]
BO = (251, 79, 20); BK = (20, 20, 20); CBS = (95, 62, 44)
CHARS['cb'] = player('30', CBS, BO, numcol=BK, stroke=WHITE, pants=BK, hair=(20, 15, 10), style='short', beard='mustache', trim=BK)
CHARS['ch'] = player('1', (85, 55, 38), BO, numcol=BK, stroke=WHITE, pants=BK, hair=(20, 15, 10), style='short', beard='full', trim=BK)
CHARS['jb'] = player('9', (235, 200, 175), BO, numcol=BK, stroke=WHITE, pants=BK, hair=(110, 80, 50), style='short', trim=BK)
CHARS['zt'] = coach((235, 200, 180), BK, hair=(110, 80, 50), style='short', pants=BK)
CHARS['op'] = player('55', (200, 150, 110), (60, 80, 140), numcol=WHITE, stroke=BK, pants=(200, 200, 205), hair=(40, 30, 20), style='short', beard='stubble')
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop'), ((240, 210, 190), (200, 170, 90), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
SCENES = [dict(k='intro', t=0.0, title='CHASE BROWN IS GOOD?'), dict(k='wake', t=T(1), title='OVERNIGHT'), dict(k='hole', t=T(3), title='THE HOLE'),
 dict(k='beng', t=T(6), title='THE BENGALS'), dict(k='td', t=T(7), title='FIRST PLAY'), dict(k='fake', t=T(8), title='JOE BURROW'),
 dict(k='check', t=T(9), title='ZAC TAYLOR'), dict(k='game', t=T(14), title='GAME ONE'), dict(k='jc', t=T(15), title="JA'MARR CHASE"),
 dict(k='fans', t=T(16), title='THE FANS'), dict(k='fant', t=T(19), title='FANTASY MANAGERS'), dict(k='best', t=T(20), title='END OF THE SEASON'), dict(k='outro', t=T(21), title='YOU DECIDE')]
FIELD = stadium(BO, BK); LOCK = lockerroom((120, 50, 20))
BED = Image.new('RGBA', (W, H), (70, 80, 120, 255)); _d = ImageDraw.Draw(BED); _d.rectangle((0, 1550, W, H), fill=(90, 70, 60)); _d.rectangle((640, 300, 960, 620), fill=(255, 220, 140), outline=BK, width=10)
BG = dict(intro=FIELD, wake=BED, hole=FIELD, beng=LOCK, td=FIELD, fake=FIELD, check=LOCK, game=FIELD, jc=FIELD, fans=FIELD, fant=FIELD, best=FIELD, outro=FIELD)
def CB(img, x, sc=0.62, fb=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'cb', x, sc, fb=fb, **kw)
    if not kw.get('angle'):
        a, b, S = sp(x, fb, sc, 450, 470); d.chord((a - 34 * S, b - 26 * S, a + 34 * S, b + 30 * S), 0, 180, fill=(20, 15, 10))
    return d
def oline(d, gap=True, t=0, open_=1.0):
    for i in range(5):
        x = 180 + i * 180 + (0 if i < 2 else 0); xx = x + (-70 * open_ if i == 1 else 70 * open_ if i == 2 else 0) * gap
        d.rounded_rectangle((xx - 60, 1350, xx + 60, 1560), 30, fill=BO, outline=BK, width=6); d.ellipse((xx - 45, 1270, xx + 45, 1360), fill=BK)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = CB(img, 540, 0.66, mouth='smile', arm_up=True); ball(img, 760, 1020, 0.9, 30); d = ImageDraw.Draw(img); label(d, "CHASE BROWN. ACTUALLY GOOD?", WHITE, 880, 76)
    elif k == 'wake':
        d.rounded_rectangle((80, 1450, 700, 1640), 30, fill=(240, 240, 250), outline=BK, width=8)
        d = CB(img, 540, 0.6, mouth='o' if t < T(2) + 2.5 else 'smile', eyes='wide' if t >= T(2) + 2.5 else 'normal')
        if t >= T(2) + 2.5: d.ellipse((760, 1000, 900, 1140), fill=(255, 230, 80), outline=BK, width=6); d.rectangle((805, 1140, 855, 1180), fill=(160, 160, 160))
        label(d, "IT HAPPENED OVERNIGHT" if t < T(2) else "HE JUST UNDERSTANDS FOOTBALL", WHITE, 880, 74)
    elif k == 'hole':
        oline(d, open_=1.0); p = 0 if t < T(4) else min(1, (t - T(4)) / 1.0) if t < T(5) else 1
        d = CB(img, 450, 0.42, fb=int(1860 - p * 700) if t >= T(5) else 1860, mouth='smile')
        label(d, step(t, [(T(3), "HE FOUND THE HOLE"), (T(4), "HE HIT THE HOLE"), (T(5), "HE WENT THROUGH THE HOLE")]), WHITE, 880, 80)
    elif k == 'beng':
        for i, x in enumerate((200, 540, 880)): P(img, ['jb', 'ch', 'zt'][i], x, 0.46, fb=1880, mouth='o', eyes='wide')
        d = ImageDraw.Draw(img); label(d, "THE BENGALS HAVE NO IDEA WHAT TO DO", WHITE, 880, 58)
    elif k == 'td':
        p = min(1, (t - T(7)) / 4.5); d = CB(img, int(150 + p * 750), 0.6, mouth='laugh'); ball(img, int(150 + p * 750) + 130, 1300, 0.6, 0); d = ImageDraw.Draw(img); speedlines(d, int(150 + p * 750) - 200, 1400, t)
        if p >= 1: label(d, "TOUCHDOWN", (80, 230, 120), 880, 100)
        else: counter(d, "%d YARDS" % int(p * 80), (255, 200, 60), y0=860)
    elif k == 'fake':
        d = P(img, 'jb', 540, 0.66, mouth='o', eyes='wide', arm_up=True); label(d, "BURROW: STILL HOLDING THE FAKE", WHITE, 880, 66)
    elif k == 'check':
        if t < T(10): d = P(img, 'zt', 540, 0.62, mouth='yell', arm_up=True); label(d, "TIMEOUT. IS IT THE REAL ONE?", WHITE, 880, 70)
        else:
            d = P(img, 'zt', 250, 0.5, fb=1880, mouth='flat', eyes='side_r'); d = CB(img, 760, 0.6, mouth='laugh' if t >= T(12) else 'flat')
            if t >= T(13): stamp(img, "IT'S HIM", 540, 1100, T(13), t, size=110); d = ImageDraw.Draw(img)
            else: label(d, step(t, [(T(10), "CHECK THE HELMET"), (T(11), "CHECK THE JERSEY"), (T(12), "CHECK THE TEETH")]), WHITE, 880, 84)
    elif k == 'game':
        d = CB(img, 540, 0.64, mouth='laugh', arm_up=True); counter(d, "RUSHING: 200 YARDS", (80, 230, 120), y0=860)
    elif k == 'jc':
        d = P(img, 'ch', 300, 0.58, mouth='yell', arm_up=True); d = CB(img, 790, 0.56, mouth='smile'); ball(img, 920, 1200, 0.6, 0); d = ImageDraw.Draw(img)
        bubble(d, 330, 1010, 440, 120, "\"HAND IT TO ME!\"", 52); label(d, "JA'MARR IS JEALOUS", WHITE, 880, 80)
    elif k == 'fans':
        for i in range(4): P(img, 'f%d' % i, 140 + i * 265, 0.38, fb=1880, mouth='yell' if t >= T(17) else 'o', eyes='wide', arm_up=t >= T(17))
        d = ImageDraw.Draw(img)
        if t >= T(17): bubble(d, 540, 1150, 520, 140, "\"WHO IS THAT?!\"", 64)
        label(d, "THE FANS DON'T BELIEVE IT", WHITE, 880, 74)
    elif k == 'fant':
        P(img, 'f0', 330, 0.56, mouth='o', eyes='wide'); d = ImageDraw.Draw(img); tears(d, 330, FB, 0.56, t)
        d.rounded_rectangle((600, 1200, 980, 1600), 30, fill=(20, 20, 25), outline=(90, 90, 100), width=8); d.rectangle((630, 1240, 950, 1560), fill=(240, 240, 245))
        text(d, (790, 1320), "DROPPED:", F(FA, 44), fill=(200, 40, 40), stroke=0); text(d, (790, 1400), "CHASE BROWN", F(FA, 48), fill=BK, stroke=0); text(d, (790, 1480), "WEEK 2", F(FA, 44), fill=(120, 120, 130), stroke=0)
        label(d, "CRYING IN PUBLIC", WHITE, 880, 90)
    elif k == 'best':
        d = CB(img, 540, 0.64, mouth='laugh', arm_up=True)
        if t < T(20) + 2.8: label(d, "BEST RUNNING BACK IN THE LEAGUE", (255, 200, 60), 880, 70)
        else: label(d, "NOBODY CAN EXPLAIN IT", WHITE, 880, 76)
    elif k == 'outro':
        d = CB(img, 330, 0.56, mouth='smile'); d = P(img, 'f1', 790, 0.5, fb=1880, mouth='o', eyes='side_l')
        vote2(d, "WOULD YOU RECOGNIZE HIM?", "YES", "WHO?")
