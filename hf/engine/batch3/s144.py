T = lambda i: SENT[i][0]
BK = (20, 20, 20); NB = (40, 50, 80)
CHARS['cc'] = coach((240, 205, 185), (50, 55, 70), hair=(200, 200, 205), style='swoop', pants=(50, 55, 70)); CHARS['cc']['big'] = True
CHARS['mt'] = coach((172, 124, 92), (30, 35, 50), hair=(60, 55, 52), style='short', pants=(30, 35, 50)); CHARS['mt']['glasses'] = True
CHARS['ms'] = civ((240, 210, 190), hair=(230, 200, 120), style='swoop', outfit='shirt')
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop'), ((240, 210, 190), (200, 170, 90), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
SCENES = [dict(k='intro', t=0.0, title='THE GLOW'), dict(k='booth', t=T(1), title='SUNDAY NIGHT FOOTBALL'), dict(k='glow', t=T(4), title='THE GLOW'),
 dict(k='live', t=T(8), title='THE BROADCAST'), dict(k='talk', t=T(9), title='CRIS COLLINSWORTH'), dict(k='nog', t=T(12), title='THE EGGNOG'),
 dict(k='relief', t=T(15), title='RELIEF'), dict(k='weekly', t=T(19), title='EVERY WEEK'), dict(k='fridge', t=T(21), title='NBC'),
 dict(k='fans', t=T(22), title='THE VIEWERS'), dict(k='stark', t=T(24), title='THE SIDELINE'), dict(k='outro', t=T(25), title='YOU DECIDE')]
def booth_bg():
    im = grad((30, 35, 55), (50, 55, 80)); d = ImageDraw.Draw(im)
    d.rectangle((60, 950, 1020, 1350), fill=(60, 150, 70), outline=(15, 15, 20), width=14)
    for i in range(6): d.line((60, 1000 + i * 60, 1020, 1000 + i * 60), fill=WHITE, width=3)
    d.rectangle((60, 940, 1020, 990), fill=(90, 95, 110)); d.rectangle((0, 1600, W, H), fill=(80, 60, 45)); d.rectangle((0, 1560, W, 1620), fill=(120, 90, 60))
    text(d, (540, 1590), "SUNDAY NIGHT FOOTBALL", F(FA, 34), fill=(255, 220, 120), stroke=0); return im
BOOTH = booth_bg(); FLD = stadium(NB, (200, 170, 60))
BG = {s['k']: (FLD if s['k'] in ('fans', 'stark') else BOOTH) for s in SCENES}
def glow(img, x, fb, sc, t, k=1.0):
    bx, by, S = sp(x, fb, sc, 450, 860); ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for r, a in ((200, 50), (130, 100), (70, 200)): q = r * S * k * (1 + 0.1 * math.sin(t * 20)); od.ellipse((bx - q, by - q, bx + q, by + q), fill=(255, 40, 30, a))
    img.alpha_composite(ov)
def CC(img, x, sc=0.6, fb=None, back=False, g=0.0, t=0, **kw):
    fb = FB if fb is None else fb; vib = math.sin(t * 50) * 6 * g
    if back:
        d = backview(img, 'cc', x + vib, fb, sc, t=t, sag=0.0)
        if g > 0: glow(img, x + vib, fb, sc, t, g); d = ImageDraw.Draw(img); bx, by, S = sp(x + vib, fb, sc, 450, 860); d.rectangle((bx - 130 * S, by - 28 * S, bx + 130 * S, by + 28 * S), fill=BK); text(d, (bx, by), "CENSORED", F(FA, int(30 * S)), fill=WHITE, stroke=0)
        return d
    d = P(img, 'cc', x + vib, sc, fb=fb, **kw)
    if g > 0:
        for i in range(3): rx = x + 130 + i * 30; d.arc((rx - 20, fb - 420 - i * 20, rx + 20, fb - 380 - i * 20), 300, 60, fill=(255, 80, 60), width=6)
    return d
def jug(d, x, y, s=1.0, tilt=0):
    d.rounded_rectangle((x - 50 * s, y - 70 * s, x + 50 * s, y + 70 * s), int(16 * s), fill=(250, 240, 200), outline=BK, width=5)
    d.rectangle((x - 20 * s, y - 100 * s, x + 20 * s, y - 70 * s), fill=(220, 40, 40), outline=BK, width=4); text(d, (x, y), "NOG", F(FA, int(32 * s)), fill=(180, 120, 40), stroke=0)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = CC(img, 700, 0.58, back=True, g=1.0, t=t); P(img, 'mt', 280, 0.56, mouth='o', eyes='wide'); d = ImageDraw.Draw(img); jug(d, 380, 1480, 0.8); label(d, "CRIS COLLINSWORTH. MIKE TIRICO.", WHITE, 880, 64)
    elif k == 'booth':
        g = 0.0 if t < T(3) else 0.3; d = CC(img, 700, 0.58, g=g, t=t, mouth='yell'); P(img, 'mt', 290, 0.56, mouth='smile'); d = ImageDraw.Draw(img)
        label(d, "BREAKING DOWN A REPLAY" if t < T(2) + 2 else ("THE BOOTH SHAKES" if t < T(3) else "A LOW HUM"), WHITE, 880, 80)
    elif k == 'glow':
        g = 0.5 if t < T(6) else (0.8 if t < T(7) else 1.1); d = CC(img, 700, 0.58, back=True, g=g, t=t); P(img, 'mt', 290, 0.56, mouth='o', eyes='wide' if t >= T(5) else 'normal'); d = ImageDraw.Draw(img)
        label(d, "A BRIGHT RED GLOW" if t < T(5) else ("TIRICO TURNS HIS HEAD" if t < T(6) else ("BRIGHTER" if t < T(7) else "LOUDER")), WHITE, 880, 86)
    elif k == 'live':
        d.rounded_rectangle((60, 940, 1020, 1840), 16, outline=(220, 30, 40), width=10); text(d, (170, 990), "LIVE", F(FA, 50), fill=(220, 30, 40), stroke=0)
        d = CC(img, 540, 0.6, back=True, g=1.0, t=t); label(d, "CENSOR BAR, LIVE", WHITE, 880, 90)
    elif k == 'talk':
        d = CC(img, 700, 0.58, g=1.0, t=t, mouth='yell' if int(t * 3) % 2 else 'smile'); P(img, 'mt', 290, 0.56, mouth='o', eyes='wide'); d = ImageDraw.Draw(img)
        if t < T(10): label(d, "LIKE NOTHING IS HAPPENING", WHITE, 880, 78)
        elif t < T(11): bubble(d, 700, 1000, 560, 120, "HERE'S A GUY WHO KNOWS\nHOW TO FINISH A PLAY", 36)
        else: label(d, "HIS CHAIR VIBRATES ACROSS THE FLOOR", WHITE, 880, 60)
    elif k == 'nog':
        if t < T(14): d = P(img, 'mt', 400, 0.6, mouth='o', arm_up=True); jug(d, 560, 1220, 1.0); CC(img, 820, 0.54, g=1.0, t=t, mouth='smile'); d = ImageDraw.Draw(img); label(d, "EGGNOG FROM THE CHRISTMAS PARTY", WHITE, 880, 62)
        else:
            d = CC(img, 680, 0.58, back=True, g=1.0, t=t); P(img, 'mt', 330, 0.6, fb=FB - 80, mouth='flat', arm_up=True); d = ImageDraw.Draw(img); jug(d, 560, 1250, 0.9)
            for i in range(6): yy = 1330 + ((t * 300 + i * 40) % 220); d.ellipse((600 + i * 4, yy, 624 + i * 4, yy + 24), fill=(250, 240, 200), outline=(200, 180, 120))
            label(d, "POURED THE WHOLE THING DOWN", WHITE, 880, 68)
    elif k == 'relief':
        d = CC(img, 540, 0.62, t=t, mouth='smile', eyes='sleep'); P(img, 'mt', 180, 0.46, fb=1880, mouth='flat'); d = ImageDraw.Draw(img); jug(d, 300, 1700, 0.7)
        if t < T(16): label(d, "THE GLOW FIZZLES OUT" if t < T(15) + 1.2 else "THE HUMMING STOPS", WHITE, 880, 84)
        elif t < T(18): text(d, (800, 1100), "AHHHH", F(FA, 80), fill=WHITE, stroke=8); label(d, "A SIGH ON THE BROADCAST", WHITE, 880, 80)
        else: bubble(d, 540, 1000, 480, 110, "THAT WAS OUTSTANDING.", 40)
    elif k == 'weekly':
        d = CC(img, 700, 0.58, back=True, g=1.0, t=t); P(img, 'mt', 290, 0.56, mouth='flat', arm_up=True); d = ImageDraw.Draw(img); jug(d, 400, 1220, 0.8)
        label(d, "EVERY WEEK" if t < T(20) else "SECOND QUARTER: REACH FOR THE NOG", WHITE, 880, 64)
    elif k == 'fridge':
        d.rounded_rectangle((300, 1000, 780, 1840), 20, fill=(225, 230, 235), outline=BK, width=8); d.line((300, 1300, 780, 1300), fill=BK, width=6)
        for r in range(3):
            for c in range(4): jug(d, 370 + c * 115, 1420 + r * 140, 0.55)
        label(d, "A FRIDGE FULL OF EGGNOG", WHITE, 880, 84)
    elif k == 'fans':
        for i, x in enumerate((160, 420, 680, 930)): P(img, 'f%d' % i, x, 0.44, fb=1880, mouth='laugh')
        d = ImageDraw.Draw(img)
        if t < T(23): label(d, "WATCHING FOR THE GLOW", WHITE, 880, 84)
        else: board(d, [("THE EGGNOG BREAK", WHITE), ("PRESENTED BY...", (255, 220, 120))], 920)
    elif k == 'stark':
        d = P(img, 'ms', 540, 0.6, mouth='smile', arm_up=True); dread_hair(d, 540, FB, 0.6, 0, length=170, n=13, col=(230, 200, 120)); jug(d, 700, 1240, 0.9)
        label(d, "MELISSA STARK'S BACKUP JUG", WHITE, 880, 76)
    elif k == 'outro':
        d = CC(img, 700, 0.58, back=True, g=1.0, t=t); P(img, 'mt', 290, 0.56, mouth='o'); d = ImageDraw.Draw(img); vote2(d, "WHAT HAPPENS AFTER CHRISTMAS?", "MILK", "MELTDOWN")
