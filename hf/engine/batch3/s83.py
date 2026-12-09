T = lambda i: SENT[i][0]
PB = (0, 133, 202); PK = (20, 20, 25); PS = (165, 172, 175)
CHARS['kp'] = player('12', (238, 205, 180), PB, numcol=WHITE, stroke=PK, pants=PS, hair=(120, 85, 50), style='short', trim=PK)
CHARS['kpn'] = coach((238, 205, 180), (25, 25, 30), hair=(120, 85, 50), style='short', pants=(25, 25, 30))
CHARS['tm'] = player('4', (170, 120, 85), PB, numcol=WHITE, stroke=PK, pants=PS, hair=(30, 22, 15), style='swoop', trim=PK)
CHARS['tmb'] = civ((170, 120, 85), hair=(30, 22, 15), style='swoop', outfit='shirt')
CHARS['r1'] = player('14', (110, 72, 50), PB, numcol=WHITE, stroke=PK, pants=PS, trim=PK)
CHARS['r2'] = player('17', (225, 190, 160), PB, numcol=WHITE, stroke=PK, pants=PS, hair=(90, 60, 35), trim=PK)
CHARS['by'] = player('9', (100, 66, 46), PB, numcol=WHITE, stroke=PK, pants=PS, trim=PK)
SCENES = [dict(k='intro', t=0.0, title='THE NIPPLE BANDIT'), dict(k='sleep', t=T(1), title='THE SLEEPOVER'), dict(k='pluck', t=T(3), title='ONE HAIR'),
 dict(k='window', t=T(6), title='WEEK 6'), dict(k='bald', t=T(7), title='THE RECEIVERS'), dict(k='sus', t=T(8), title='THE BACKUP QB'),
 dict(k='bag', t=T(9), title='THE EVIDENCE'), dict(k='knit', t=T(11), title='THE BASEMENT'), dict(k='door', t=T(13), title='CHRISTMAS EVE'),
 dict(k='wear', t=T(15), title='THE GOWN'), dict(k='prac', t=T(19), title='PRACTICE'), dict(k='lock', t=T(20), title='NOW'), dict(k='outro', t=T(21), title='YOU DECIDE')]
def bedroom():
    im = grad((25, 30, 60), (12, 15, 35)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(50, 45, 60))
    d.rectangle((720, 500, 980, 800), fill=(40, 60, 110), outline=(90, 90, 110), width=10); d.ellipse((820, 560, 900, 640), fill=(240, 240, 210))
    return im
def basement():
    im = grad((70, 65, 60), (40, 38, 35)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(80, 75, 70)); d.line((540, 300, 540, 500), fill=(30, 30, 30), width=4); d.ellipse((510, 490, 570, 550), fill=(255, 240, 150)); return im
def porch():
    im = grad((20, 25, 55), (10, 12, 30)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(230, 235, 245))
    d.rectangle((640, 700, 1000, 1560), fill=(150, 30, 30), outline=(60, 10, 10), width=8); d.ellipse((900, 1100, 930, 1130), fill=(230, 200, 80))
    d.ellipse((740, 780, 900, 940), outline=(40, 120, 50), width=24)
    for i in range(30): x = (i * 97) % 1080; y = (i * 173) % 1500; d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=WHITE)
    return im
BED = bedroom(); BAS = basement(); POR = porch(); FIELD = stadium(PB, PK); LOCK = lockerroom((0, 100, 160))
BG = dict(intro=BED, sleep=BED, pluck=BED, window=BED, bald=LOCK, sus=LOCK, bag=LOCK, knit=BAS, door=POR, wear=POR, prac=FIELD, lock=BED, outro=FIELD)
def bed(d, x=540, y=1600, w=760):
    d.rectangle((x - w / 2, y - 60, x + w / 2, y + 80), fill=(110, 80, 55), outline=(50, 35, 20), width=6)
    d.rounded_rectangle((x - w / 2 + 20, y - 120, x + w / 2 - 20, y - 40), 20, fill=(230, 230, 240), outline=(120, 120, 140), width=4)
def sleeper(img, key, x=540, y=1560, sc=0.5):
    d = P(img, key, x, sc, fb=y, angle=-90, mouth='o', eyes='sleep'); return d
def tweezers(d, x, y, s=1.0):
    d.line((x, y, x - 60 * s, y + 140 * s), fill=(190, 190, 200), width=int(10 * s)); d.line((x + 14 * s, y, x + 70 * s, y + 135 * s), fill=(190, 190, 200), width=int(10 * s))
def goggles(d, cx, fb, sc):
    for s in (-1, 1):
        x, y, S = sp(cx, fb, sc, 450 + s * 70, 300); d.ellipse((x - 50 * S, y - 40 * S, x + 50 * S, y + 40 * S), fill=(60, 220, 80), outline=(20, 20, 20), width=max(3, int(8 * S)))
def KN(img, x, sc=0.62, fb=None, g=True, **kw):
    fb = FB if fb is None else fb; d = P(img, 'kpn', x, sc, fb=fb, **kw)
    if g: goggles(d, x, fb, sc)
    return d
def curls(d, x0, y0, x1, y1, n=40, seed=1, col=(60, 40, 25)):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(x0, x1); y = rnd.uniform(y0, y1); r = rnd.uniform(8, 16)
        d.arc((x - r, y - r, x + r, y + r), rnd.randint(0, 180), rnd.randint(200, 400), fill=col, width=4)
def gown(d, cx, fb, sc, t=0):
    pts = [sp(cx, fb, sc, 330, 560)[:2], sp(cx, fb, sc, 570, 560)[:2], sp(cx, fb, sc, 700, 1110)[:2], sp(cx, fb, sc, 200, 1110)[:2]]
    d.polygon(pts, fill=(95, 65, 40), outline=(40, 25, 15))
    x0, y0, S = sp(cx, fb, sc, 260, 600); x1, y1, _ = sp(cx, fb, sc, 640, 1100); curls(d, x0, y0, x1, y1, 70, 3, (55, 35, 20))
def bag(d, x, y, s=1.0):
    d.rounded_rectangle((x - 120 * s, y - 150 * s, x + 120 * s, y + 150 * s), int(16 * s), fill=(230, 240, 250), outline=(120, 140, 170), width=5)
    d.rectangle((x - 120 * s, y - 150 * s, x + 120 * s, y - 120 * s), fill=(60, 140, 220)); curls(d, x - 100 * s, y - 100 * s, x + 100 * s, y + 130 * s, 50, 5)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        bed(d, 600, 1400); d = sleeper(img, 'r1', 600, 1560, 0.5); d = KN(img, 260, 0.6, mouth='smug', arm_up=True); x, y, S = sp(260, FB, 0.6, 680, 200); tweezers(d, x, y - 60, 1.2)
        label(d, "KENNY PICKETT: NIPPLE HAIR THIEF", (60, 220, 80), 880, 62)
    elif k == 'sleep':
        for i, kk in enumerate(['r1', 'r2']): d = P(img, kk, 300 + i * 420, 0.45, fb=1700, angle=-90, mouth='o', eyes='sleep')
        x = 200 + (t - T(1)) * 70; d = P(img, 'kp', x, 0.42, fb=1820, angle=-75, mouth='smug', eyes='side_l')
        if t >= T(2): tweezers(d, x + 140, 1560, 0.9)
        label(d, "KENNY COULDN'T SLEEP", WHITE, 880, 84)
    elif k == 'pluck':
        d = P(img, 'r2', 540, 1.2, fb=FB + 480, mouth='o', eyes='sleep'); x, y, S = chestpt(540, FB + 480, 1.2, 1)
        n = 1 if t < T(4) else (2 if t < T(5) else 3 + int((t - T(5)) * 6))
        for i in range(min(n, 12)): hx = x - 20 + (i % 4) * 14; d.arc((hx - 15, y - 60, hx + 15, y - 20), 180, 360, fill=(60, 40, 25), width=4)
        tweezers(d, x + 40, y - 220 + 30 * math.sin(t * 12), 1.6)
        label(d, step(t, [(T(3), "ONE HAIR"), (T(4), "TWO"), (T(5), "HE COULDN'T STOP")]), WHITE, 900, 90)
    elif k == 'window':
        d = KN(img, 840, 0.5, fb=1000 + min(1, (t - T(6)) / 2) * 400, mouth='smug'); bed(d, 400, 1450, 600); d = sleeper(img, 'r1', 400, 1610, 0.4)
        label(d, step(t, [(T(6), "3 AM"), (T(6) + 1.5, "ALL BLACK"), (T(6) + 3.0, "NIGHT VISION GOGGLES")]), (60, 220, 80), 880, 80)
    elif k == 'bald':
        for i, kk in enumerate(['r1', 'r2', 'tm']):
            d = P(img, kk, 200 + i * 340, 0.52, mouth='o', eyes='wide')
            for s2 in (-1, 1): x, y, S = chestpt(200 + i * 340, FB, 0.52, s2); d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=(235, 90, 90))
        label(d, "SORE. BALD. RED.", (255, 110, 110), 880, 90)
    elif k == 'sus':
        d = P(img, 'kp', 540, 0.68, mouth='smile', eyes='normal')
        text(d, (540, 1000), "*INNOCENT WHISTLING*", F(FL, 60), fill=WHITE, stroke=8); label(d, "NOBODY SUSPECTED HIM", WHITE, 880, 80)
    elif k == 'bag':
        d = P(img, 'kp', 330, 0.62, mouth='o', eyes='wide'); bag(d, 780, 1450, 1.3)
        label(d, "THE EVIDENCE" if t < T(10) else "EVERY. SINGLE. HAIR.", (255, 220, 80), 880, 84)
    elif k == 'knit':
        d = KN(img, 330, 0.6, g=False, mouth='smug', eyes='sleep'); x0, y0 = 600, 1150
        d.polygon([(700, 1150), (860, 1150), (960, 1750), (600, 1750)], fill=(95, 65, 40), outline=(40, 25, 15)); curls(d, 620, 1170, 940, 1740, 60, 2)
        d.line((540, 1450, 620, 1350), fill=(200, 200, 210), width=8); d.line((560, 1470, 650, 1380), fill=(200, 200, 210), width=8)
        if t >= T(12): label(d, "A FULL LENGTH GOWN", (200, 150, 100), 880, 80)
        else: counter(d, "MONTHS KNITTING: " + str(min(4, 1 + int((t - T(11)) * 1.2))), (200, 150, 100), 880, 700)
    elif k == 'door':
        d = P(img, 'kp', 380, 0.6, mouth='smile', eyes='sleep', arm_up=True); x, y, S = sp(380, FB, 0.6, 680, 200)
        x += 200; d.line((x - 60, y, x + 60, y), fill=(160, 160, 170), width=8); d.polygon([(x - 120, y + 20), (x + 120, y + 20), (x + 170, y + 400), (x - 170, y + 400)], fill=(95, 65, 40), outline=(40, 25, 15)); curls(d, x - 150, y + 40, x + 150, y + 390, 40, 6)
        if t < T(14): label(d, "FOR TETAIROA MCMILLAN", (200, 150, 100), 880, 80)
        else: bubble(d, 420, 960, 700, 140, "\"I MADE YOU SOMETHING.\"", 54)
    elif k == 'wear':
        d = P(img, 'tm', 540, 0.68, mouth='flat' if t < T(17) else 'smile', eyes='side_l'); gown(d, 540, FB, 0.68, t)
        label(d, step(t, [(T(15), "HE DIDN'T WANT TO BE RUDE"), (T(16), "ITCHY"), (T(17), "WARM"), (T(18), "SMELLS LIKE OLD DEODORANT")]), WHITE, 880, 70)
        if t >= T(18):
            for i in range(3): stink(d, 400 + i * 120, 1150, t + i * 0.4, (200, 200, 140))
    elif k == 'prac':
        d = P(img, 'r1', 200, 0.5, mouth='o', eyes='wide'); d = P(img, 'tm', 600, 0.62, mouth='smile'); gown(d, 600, FB, 0.62, t)
        label(d, "WORE IT TO PRACTICE ANYWAY", WHITE, 880, 70)
    elif k == 'lock':
        if t < T(20) + 2.6:
            for i, kk in enumerate(['r1', 'r2', 'tm']):
                d = P(img, kk, 200 + i * 340, 0.5, mouth='flat', eyes='side_l'); x0, y0, S = sp(200 + i * 340, FB, 0.5, 320, 470); x1, y1, _ = sp(200 + i * 340, FB, 0.5, 580, 960); d.rounded_rectangle((x0, y0, x1, y1), 12, fill=(80, 80, 95), outline=(30, 30, 40), width=4)
            label(d, "EVERYONE SLEEPS IN TURTLENECKS", WHITE, 880, 64)
        else:
            d.rectangle((640, 700, 1000, 1560), fill=(150, 110, 70), outline=(60, 40, 20), width=8)
            for j in range(3): d.rounded_rectangle((680, 900 + j * 160, 760, 960 + j * 160), 10, fill=(190, 190, 200), outline=(60, 60, 70), width=4)
            d = P(img, 'by', 330, 0.6, mouth='flat', eyes='angry'); label(d, "BRYCE: 3 DEADBOLTS", WHITE, 880, 80)
    elif k == 'outro':
        d = P(img, 'tm', 420, 0.55, mouth='smile'); gown(d, 420, FB, 0.55, t); vote(d, "WOULD YOU WEAR THE DRESS?")
