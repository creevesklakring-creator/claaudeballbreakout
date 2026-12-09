T = lambda i: SENT[i][0]
BR = (224, 58, 62); BB = (20, 20, 20); BK = (20, 20, 20); SHS = (118, 78, 54); WET = (150, 200, 235)
CHARS['sh'] = player('00', SHS, BB, numcol=WHITE, stroke=BR, pants=BB, hair=(20, 15, 10), style='short', beard='mustache', trim=BR)
CHARS['dl'] = player('', (85, 56, 40), BB, numcol=WHITE, stroke=BR, pants=BB, hair=(20, 15, 10), style='short', beard='full', trim=BR)
CHARS['jm'] = player('', (130, 88, 62), BB, numcol=WHITE, stroke=BR, pants=BB, hair=(20, 15, 10), style='short', beard='mustache', trim=BR)
CHARS['jh'] = player('5', (88, 58, 40), BB, numcol=WHITE, stroke=BR, pants=BB, hair=(20, 15, 10), style='short', beard='full', trim=BR)
CHARS['op'] = player('8', (200, 150, 110), (0, 90, 160), numcol=WHITE, stroke=BK, pants=(0, 90, 160), hair=(25, 18, 12), style='short')
CHARS['ref'] = civ((225, 190, 165), hair=(120, 90, 60), style='balding', outfit='shirt')
CHARS['bb'] = civ((200, 150, 110), hair=(40, 30, 20), style='short', outfit='shirt')
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
for _k in ('sh', 'dl', 'jm', 'jh', 'op'): CHARS[_k]['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='TOOT HENDERSON'), dict(k='bench', t=T(1), title='THE BENCH'), dict(k='scoot', t=T(3), title='THE FIRST SCOOT'),
 dict(k='froze', t=T(5), title='THE BENCH'), dict(k='three', t=T(6), title='THREE STRAIGHT'), dict(k='every', t=T(7), title='EVERY TIME'),
 dict(k='toot', t=T(11), title='THE TOOT'), dict(k='mop', t=T(15), title='THE BALL BOYS'), dict(k='ja', t=T(16), title='JA MORANT'),
 dict(k='dame', t=T(17), title='DAMIAN LILLARD'), dict(k='chant', t=T(18), title='PORTLAND'), dict(k='jersey', t=T(21), title='THE TEAM STORE'),
 dict(k='screens', t=T(22), title='THE OPPONENTS'), dict(k='jrue', t=T(24), title='JRUE HOLIDAY'), dict(k='xmas', t=T(25), title='BY CHRISTMAS'), dict(k='outro', t=T(26), title='YOU DECIDE')]
CT = court(BB, BR, name='PORTLAND'); BG = {s['k']: CT for s in SCENES}
def SH(img, x, sc=0.62, fb=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'sh', x, sc, fb=fb, **kw); twists_top(d, x, fb, sc); return d
def trail(d, x0, x1, y=1760):
    if x1 < x0: x0, x1 = x1, x0
    d.rounded_rectangle((x0, y - 14, x1, y + 14), 14, fill=WET)
    for x in range(int(x0) + 30, int(x1), 90): d.ellipse((x - 10, y - 30, x + 10, y - 10), fill=WET)
def cloud(d, x, y, s=1.0, txt="TOOT"):
    for (ox, oy, r) in ((0, 0, 60), (-55, 15, 45), (55, 15, 45), (-25, -35, 40), (30, -35, 40)):
        d.ellipse((x + (ox - r) * s, y + (oy - r) * s, x + (ox + r) * s, y + (oy + r) * s), fill=(200, 220, 150), outline=(120, 150, 80), width=4)
    text(d, (x, y + 5 * s), txt, F(FA, int(42 * s)), fill=BK, stroke=0)
def scooting(img, x, t, toot=False):
    d = ImageDraw.Draw(img); backview(img, 'sh', x, 1820, 0.5, t, sag=1.0, censor=True); d = ImageDraw.Draw(img); twists_top(d, x, 1820, 0.5)
    if toot: cloud(d, x - 260, 1600, 1.4)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        x = 300 + (t % 3) * 150; trail(d, 120, x); d = scooting(img, x, t, toot=True); label(d, "SCOOT. TOOT. HENDERSON.", WHITE, 880, 80)
    elif k == 'bench':
        d.rectangle((60, 1700, 1020, 1760), fill=BR, outline=BK, width=6)
        P(img, 'dl', 230, 0.48, fb=1800, mouth='smile'); P(img, 'jm', 500, 0.48, fb=1800, mouth='smile'); d = SH(img, 820, 0.5, fb=1800, mouth='flat')
        label(d, "BACK FROM THE HAMSTRING" if t < T(2) else "BENCHED BEHIND DAME AND JA. BORED.", WHITE, 880, 60)
    elif k == 'scoot':
        x = 150 + (t - T(3)) * 120; trail(d, 100, x); d = scooting(img, min(900, x), t); label(d, "BARE CHEEKS DOWN THE SIDELINE" if t < T(4) else "LIKE A DOG ON A CARPET", WHITE, 880, 66)
    elif k == 'froze':
        P(img, 'dl', 300, 0.56, mouth='o', eyes='wide'); d = P(img, 'jm', 780, 0.56, mouth='o', eyes='wide'); label(d, "THE WHOLE BENCH FROZE", WHITE, 880, 80)
    elif k == 'three':
        d = SH(img, 540, 0.62, mouth='laugh', arm_up=True); counter(d, "3 STRAIGHT BUCKETS", (255, 200, 60), 900)
    elif k == 'every':
        lab = ["HE COULD NOT STOP", "EVERY TIMEOUT", "EVERY FREE THROW", "EVERY SUB"][sum(t >= T(i) for i in (8, 9, 10))]
        x = 150 + ((t - T(7)) * 200) % 750; trail(d, 100, x); d = scooting(img, x, t); label(d, lab, WHITE, 880, 84)
    elif k == 'toot':
        x = 200 + ((t - T(11)) * 150) % 700; on = t >= T(12) + 1.2; trail(d, 100, x) if t >= T(14) else None; d = scooting(img, x, t, toot=on)
        lab = ["THEN IT GOT WORSE", "HALFWAY THROUGH... A TOOT", "A LOUD ONE", "A TRAIL OF MOISTURE"][sum(t >= T(i) for i in (12, 13, 14))]; label(d, lab, WHITE, 880, 76)
    elif k == 'mop':
        trail(d, 100, 980); d = P(img, 'bb', 300, 0.5, fb=1840, mouth='flat'); d = P(img, 'bb', 760, 0.5, fb=1840, mouth='flat')
        for x in (300, 760): d.line((x + 110, 1400, x + 160, 1800), fill=(140, 100, 60), width=12); d.rectangle((x + 120, 1790, x + 220, 1830), fill=(220, 220, 230))
        label(d, "BALL BOYS WITH MOPS", WHITE, 880, 84)
    elif k == 'ja':
        trail(d, 100, 980); x = 200 + (t - T(16)) * 250; d = P(img, 'jm', min(900, x), 0.56, mouth='o', eyes='wide', angle=-25); speedlines(d, min(900, x) - 200, 1400, t)
        label(d, "JA SLIPS. INTO THE SECOND ROW.", WHITE, 880, 68)
    elif k == 'dame':
        d = P(img, 'dl', 540, 0.62, mouth='smug')
        for s2 in (-1, 1): fx, fy = sp(540, FB, 0.62, 450 + s2 * 70, 1300)[:2]; [d.polygon([(fx - 50 + i * 25, fy + 20), (fx - 40 + i * 25, fy + 50), (fx - 30 + i * 25, fy + 20)], fill=(200, 200, 205)) for i in range(4)]
        label(d, "DAME WEARS CLEATS", WHITE, 880, 90)
    elif k == 'chant':
        for i, x in enumerate((220, 540, 860)): P(img, 'f%d' % i, x, 0.44, fb=1900, mouth='yell', arm_up=True)
        d = ImageDraw.Draw(img); label(d, "A NEW NAME..." if t < T(19) else "TOOT HENDERSON!", BR if t >= T(19) else WHITE, 880, 96)
    elif k == 'jersey':
        d.rounded_rectangle((300, 1150, 780, 1700), 30, fill=BB, outline=BR, width=10); text(d, (540, 1260), "TOOT", F(FA, 80), fill=WHITE, stroke=4); text(d, (540, 1420), "00", F(FA, 140), fill=WHITE, stroke=6); cloud(d, 540, 1600, 0.8, "")
        label(d, "TOOT HENDERSON JERSEYS", WHITE, 880, 78)
    elif k == 'screens':
        if t < T(23): d = SH(img, 300, 0.56, mouth='smug'); d = P(img, 'op', 800, 0.56, mouth='o', eyes='wide'); label(d, "NO SCREENS NEAR HIM", WHITE, 880, 84)
        else: trail(d, 100, 980); d = P(img, 'op', 540, 0.58, fb=1880, mouth='o', eyes='wide', angle=-70); bubble(d, 540, 990, 420, 110, "TRADE ME.", 60)
    elif k == 'jrue':
        d = P(img, 'ref', 780, 0.54, fb=1880, mouth='o'); d = P(img, 'jh', 320, 0.6, mouth='laugh'); label(d, "JRUE CAN'T STOP LAUGHING", WHITE, 880, 78)
    elif k == 'xmas':
        if t < T(25) + 3.2: d = SH(img, 540, 0.62, mouth='laugh', arm_up=True); counter(d, "CLEANEST FLOOR BURNS", (255, 200, 60), 900)
        else: board(d, [("MODA CENTER:", WHITE), ("WET DOG SMELL", (150, 200, 120))], 1000)
    elif k == 'outro':
        d = SH(img, 540, 0.6, mouth='smug'); vote2(d, "CHANGE HIS NAME FOR REAL?", "TOOT", "SCOOT")
