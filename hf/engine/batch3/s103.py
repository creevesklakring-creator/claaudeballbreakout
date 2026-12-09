T = lambda i: SENT[i][0]
TB = (100, 170, 225); TR = (200, 16, 46); TN = (12, 35, 64); SKW_ = (120, 80, 55)
CHARS['cw1'] = player('1', SKW_, TB, numcol=WHITE, stroke=TR, pants=WHITE, hair=(25, 18, 12), style='short', beard='mustache', trim=TR)
CHARS['rs'] = coach((205, 160, 120), TN, hair=(45, 38, 32), style='bald', beard='full', pants=(40, 40, 45))
CHARS['bd'] = coach((238, 180, 150), TN, hair=(140, 115, 90), style='bald', beard='full', pants=(40, 40, 45))
for i, sk in enumerate([(110, 72, 50), (150, 100, 70)]):
    CHARS['dfe%d' % i] = player(str(91 + i * 4), sk, WHITE, numcol=(20, 20, 20), stroke=(20, 20, 20), pants=(20, 20, 20), big=True, beard='stubble', trim=(20, 20, 20))
SCENES = [dict(k='intro', t=0.0, title='THE DEFENSIVE BBL'), dict(k='line', t=T(1), title='THE O-LINE'), dict(k='miami', t=T(4), title='BYE WEEK'),
 dict(k='woke', t=T(5), title='THE RESULTS'), dict(k='sunday', t=T(7), title='SUNDAY'), dict(k='stands', t=T(10), title='THE STANDS'),
 dict(k='pocket', t=T(11), title='NO PRESSURE'), dict(k='daboll', t=T(13), title='THE PLAYBOOK'), dict(k='saleh', t=T(16), title='ROBERT SALEH'),
 dict(k='bench', t=T(17), title='THE BENCH'), dict(k='outro', t=T(19), title='YOU DECIDE')]
FIELD = stadium(TB, TR); LOCK = lockerroom((20, 60, 100)); CL = clinic_bg()
BG = dict(intro=FIELD, line=FIELD, miami=CL, woke=CL, sunday=FIELD, stands=FIELD, pocket=FIELD, daboll=LOCK, saleh=LOCK, bench=FIELD, outro=FIELD)
def twists(d, cx, fb, sc, back=False):
    S = sc * 1.25; hx, hy, _ = sp(cx, fb, sc, 450, 330)
    for i in range(11):
        a = math.radians(200 + i * 14); r0 = 175 * S
        x0, y0 = hx + math.cos(a) * r0, hy + math.sin(a) * r0 * (1.0 if back else 0.95)
        x1, y1 = hx + math.cos(a) * (r0 + 55 * S), hy + math.sin(a) * (r0 + 60 * S)
        d.line((x0, y0, x1, y1), fill=(10, 8, 6), width=int(34 * S)); d.line((x0, y0, x1, y1), fill=(35, 25, 16), width=int(24 * S))
def bulge(d, cx, fb, sc, k=1.0, col=WHITE):
    for s2 in (-1, 1):
        x, y, S = sp(cx, fb, sc, 450 + s2 * 120 * k, 820); rx, ry = 150 * S * k, 120 * S * min(k, 1.6)
        d.ellipse((x - rx, y - ry, x + rx, y + ry), fill=col, outline=(20, 20, 20), width=max(3, int(6 * S)))
def CW(img, x, sc=0.62, fb=None, k=1.6, **kw):
    fb = FB if fb is None else fb; bulge(ImageDraw.Draw(img), x, fb, sc, k); d = P(img, 'cw1', x, sc, fb=fb, **kw)
    if not kw.get('angle'): twists(d, x, fb, sc)
    return d
def backbutt(img, x, sc, fb=None, t=0, k=1.6, jig=0.0):
    fb = FB if fb is None else fb; backview(img, 'cw1', x, fb, sc, t); d = ImageDraw.Draw(img); twists(d, x, fb, sc, True)
    for s2 in (-1, 1):
        bx, by, S = sp(x, fb, sc, 450 + s2 * 110 * k, 940); r = 150 * S * k * (1 + jig * math.sin(t * 14 + s2) * 0.06)
        d.ellipse((bx - r, by - r * 0.85, bx + r, by + r * 0.85), fill=WHITE, outline=(20, 20, 20), width=max(3, int(6 * S)))
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        ph = (t * 0.8) % 1; P(img, 'dfe0', 840 + ph * 180, 0.5, fb=1880 - math.sin(ph * math.pi) * 300, angle=-ph * 120, mouth='yell', eyes='wide')
        d = CW(img, 400, 0.64, mouth='smug'); label(d, "DEFENDERS BOUNCE OFF", TB, 880, 84)
    elif k == 'line':
        if t < T(3):
            d = CW(img, 560, 0.62, k=0.0001, angle=35 if t >= T(2) else 0, mouth='o', eyes='wide'); d = P(img, 'dfe0', 260, 0.62, mouth='yell', eyes='angry')
            label(d, "THE O-LINE: A DISASTER" if t < T(2) else "FOLDED FROM THE BLIND SIDE", WHITE, 880, 76)
        else:
            d = CW(img, 540, 1.15, fb=FB + 450, k=0.0001, mouth='o', eyes='sleep'); x, y, S = mouthpt(540, FB + 450, 1.15)
            for i in range(7): a = t * 4 + i; d.ellipse((x - 10 + math.cos(a) * 60 * ((t * 3 + i) % 2), y + 20 + ((t * 3 + i) % 2) * 80, x + 14 + math.cos(a) * 60 * ((t * 3 + i) % 2), y + 44 + ((t * 3 + i) % 2) * 80), fill=(60, 140, 60))
            label(d, "SPITTING TURF BY THE 2ND QUARTER", WHITE, 880, 68)
    elif k == 'miami':
        d = CW(img, 380, 0.62, k=0.0001, mouth='yell', arm_up=True); bubble(d, 380, 960, 660, 150, "\"MAKE IT BULLETPROOF.\"", 52)
    elif k == 'woke':
        d = backbutt(img, 540, 0.62, t=t, k=1.6, jig=1.0 if t >= T(6) else 0)
        label(d, "SIZE: 2 BEANBAG CHAIRS" if t < T(6) else "IT JIGGLES WHEN HE BREATHES", WHITE, 880, 76)
    elif k == 'sunday':
        ph = ((t - T(7)) * 0.7) % 1
        d = backbutt(img, 380, 0.6, t=t, k=1.6, jig=1.0)
        if ph < 0.35: P(img, 'dfe1', 1000 - ph * 1000, 0.55, mouth='yell', eyes='angry')
        else: q = (ph - 0.35) / 0.65; P(img, 'dfe1', 650 + q * 500, 0.55, fb=1850 - math.sin(q * math.pi) * 500, angle=-q * 360, mouth='o', eyes='wide')
        d = ImageDraw.Draw(img)
        label(d, step(t, [(T(7), "LAUNCHED 15 YARDS BACKWARDS"), (T(8), "IT HAPPENED AGAIN"), (T(9), "AND AGAIN")]), TB, 880, 72)
    elif k == 'stands':
        P(img, 'dfe0', 760, 0.35, fb=1150, angle=170, mouth='o', eyes='wide'); d = CW(img, 330, 0.6, mouth='smug', eyes='side_r'); label(d, "DEFENDERS LANDING IN THE STANDS", WHITE, 880, 68)
    elif k == 'pocket':
        d = backbutt(img, 540, 0.62, t=t, k=1.7)
        if t < T(12): counter(d, "PRESSURE FELT: 0", (80, 230, 120), 860, 600)
        else: label(d, "STICK IT OUT. SCAN THE FIELD.", WHITE, 880, 74)
    elif k == 'daboll':
        d = P(img, 'bd', 300, 0.62, fb=FB + 150, mouth='smile', eyes='side_r', arm_up=True)
        rows = [(T(13), "CALLING PLAYS FOR IT"), (T(14), "BOOTY BLOCK"), (T(15), "CUSHION LEFT")]
        board(d, [(s_, TB if i else WHITE) for i, (tt, s_) in enumerate(rows) if t >= tt], y0=820, w=640)
    elif k == 'saleh':
        d = P(img, 'rs', 540, 1.15, fb=FB + 450, mouth='o', eyes='wide'); bubble(d, 540, 960, 840, 150, "\"I'VE SEEN EVERYTHING NOW.\"", 50)
    elif k == 'bench':
        for i in range(3): x0 = 160 + i * 270; d.rectangle((x0, 1600, x0 + 220, 1640), fill=(150, 150, 160), outline=(20, 20, 20), width=5); d.line((x0 + 20, 1640, x0 + 40, 1860), fill=(90, 90, 100), width=10); d.line((x0 + 200, 1640, x0 + 180, 1860), fill=(90, 90, 100), width=10)
        d = backbutt(img, 540, 0.62, fb=1760, t=t, k=1.8); label(d, "3 FOLDING CHAIRS. SIDEWAYS.", WHITE, 880, 76)
    elif k == 'outro':
        d = CW(img, 420, 0.55, mouth='smug'); vote(d, "EVERY QB GETS A DEFENSIVE BBL?")
