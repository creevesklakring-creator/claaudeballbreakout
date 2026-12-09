T = lambda i: SENT[i][0]
HT = (0, 120, 140); HP = (29, 17, 96); BK = (20, 20, 20); NRS = (95, 62, 44); DC = (40, 26, 16)
CHARS['nr'] = player('11', NRS, HT, numcol=WHITE, stroke=HP, pants=HT, hair=(20, 15, 10), style='short', beard='full', big=True, trim=HP)
CHARS['kk'] = player('7', (240, 210, 190), HT, numcol=WHITE, stroke=HP, pants=HT, hair=(150, 110, 70), style='short', trim=HP)
CHARS['cw'] = player('', (110, 72, 50), HT, numcol=WHITE, stroke=HP, pants=HT, hair=(20, 15, 10), style='short', beard='mustache', trim=HP)
CHARS['tr'] = civ((235, 200, 175), hair=(120, 90, 60), style='short', outfit='shirt')
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
for _k in ('nr', 'kk', 'cw'): CHARS[_k]['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='THE DREAD RITUAL'), dict(k='trade', t=T(1), title='CHARLOTTE'), dict(k='stare', t=T(2), title='KON KNUEPPEL'),
 dict(k='suck', t=T(6), title='FIVE MINUTES'), dict(k='threes', t=T(9), title='THAT NIGHT'), dict(k='rit', t=T(10), title='THE RITUAL'),
 dict(k='timer', t=T(13), title='THE ROUTINE'), dict(k='bib', t=T(15), title='THE BIB'), dict(k='oil', t=T(16), title='COCONUT OIL'),
 dict(k='ham', t=T(17), title='THE HAMSTRING'), dict(k='traffic', t=T(19), title='THE TRAFFIC JAM'), dict(k='sub', t=T(21), title='SUBSTITUTES'),
 dict(k='fans', t=T(26), title='CHARLOTTE'), dict(k='xmas', t=T(27), title='BY CHRISTMAS'), dict(k='outro', t=T(28), title='YOU DECIDE')]
CT = court(HT, HP, name='CHARLOTTE'); LR = lockerroom(HP)
BG = {s['k']: (CT if s['k'] in ('intro', 'threes', 'traffic', 'fans', 'xmas', 'outro') else LR) for s in SCENES}
def NR(img, x, sc=0.6, fb=None, t=0, **kw):
    fb = FB if fb is None else fb; dread_hair(ImageDraw.Draw(img), x, fb, sc, t, length=300, n=11, col=DC); return P(img, 'nr', x, sc, fb=fb, **kw)
def into_mouth(d, nx, fb, sc, mx, my, t, n=5):
    hx, hy, S = sp(nx, fb, sc, 450, 200)
    for i in range(n):
        x0 = hx + (i - n / 2) * 40 * S; pts = [(x0 + (mx - x0) * q + math.sin(q * 6 + t * 3 + i) * 10, hy + (my - hy) * q - math.sin(q * math.pi) * 90) for q in [j / 12 for j in range(13)]]
        d.line(pts, fill=(15, 10, 5), width=int(28 * S)); d.line(pts, fill=DC, width=int(20 * S))
def kmouth(x, fb, sc): return sp(x, fb, sc, 450, 445)[:2]
def bib(d, x, fb, sc):
    cx, cy, S = sp(x, fb, sc, 450, 520); d.chord((cx - 120 * S, cy - 60 * S, cx + 120 * S, cy + 200 * S), 0, 180, fill=WHITE, outline=BK, width=4); d.rectangle((cx - 120 * S, cy - 60 * S, cx + 120 * S, cy + 70 * S), fill=WHITE)
    d.line((cx - 120 * S, cy - 60 * S, cx + 120 * S, cy - 60 * S), fill=BK, width=4); text(d, (cx, cy + 40 * S), "KON", F(FA, int(50 * S)), fill=HT, stroke=0)
def phone_timer(d, x, y, txt):
    d.rounded_rectangle((x - 90, y - 150, x + 90, y + 150), 20, fill=BK); d.rectangle((x - 75, y - 125, x + 75, y + 125), fill=(30, 30, 40)); text(d, (x, y), txt, F(FA, 60), fill=(80, 230, 120), stroke=0)
def crutch(d, x, y0, y1):
    d.line((x, y0, x, y1), fill=(170, 170, 180), width=14); d.line((x - 30, y0, x + 30, y0), fill=(90, 90, 100), width=16)
def suck_pair(img, t, kx=330, nxp=760, sc=0.58, km='o', extra=None):
    d = NR(img, nxp, sc, t=t, mouth='o', eyes='wide'); d = P(img, 'kk', kx, sc, mouth=km)
    if extra: extra(d)
    mx, my = kmouth(kx, FB, sc); into_mouth(d, nxp, FB, sc, mx, my, t); return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = suck_pair(img, t); label(d, "KON. NAZ'S DREADS. 5 MINUTES.", WHITE, 880, 70)
    elif k == 'trade':
        d = NR(img, 540, 0.62, t=t, mouth='smile'); label(d, "NAZ REID: TRADED TO CHARLOTTE", WHITE, 880, 70)
    elif k == 'stare':
        d = NR(img, 760, 0.6, t=t, mouth='smile'); d = P(img, 'kk', 300, 0.56, mouth='o', eyes='wide')
        lab = ["NUMBER 7 CAN'T STOP STARING", "LONG.", "THICK.", "PERFECT."][sum(t >= T(i) for i in (3, 4, 5))]; label(d, lab, WHITE, 880, 80)
    elif k == 'suck':
        d = suck_pair(img, t)
        if t < T(7): label(d, "A WHOLE HANDFUL", WHITE, 880, 90)
        elif t < T(8): label(d, "NAZ FROZE", WHITE, 880, 90)
        else: counter(d, "5:00", (80, 230, 120), 900)
    elif k == 'threes':
        d = P(img, 'kk', 540, 0.62, mouth='laugh', arm_up=True); counter(d, "COULD NOT MISS", (255, 200, 60), 900)
    elif k == 'rit':
        d = suck_pair(img, t); board(d, [("PREGAME RITUAL", WHITE), (["", "FIVE MINUTES", "EVERY GAME"][sum(t >= T(i) for i in (11, 12))] or "EVERY NIGHT", (80, 230, 120))], 900)
    elif k == 'timer':
        if t < T(14): d = suck_pair(img, t); phone_timer(d, 900, 1500, "4:59"); label(d, "KON SETS A TIMER", WHITE, 880, 84)
        else:
            d = suck_pair(img, t, kx=280, nxp=560, sc=0.5); d = P(img, 'cw', 900, 0.5, fb=1880, mouth='yell', arm_up=True)
            n = max(0, 10 - int((t - T(14)) * 4)); bubble(d, 900, 990, 260, 110, str(n), 70)
    elif k == 'bib':
        d = suck_pair(img, t, extra=lambda dd: bib(dd, 330, FB, 0.58)); label(d, "TRAINERS TIE ON A BIB", WHITE, 880, 84)
    elif k == 'oil':
        d = NR(img, 540, 0.62, t=t, mouth='smug'); d.rounded_rectangle((800, 1350, 900, 1550), 12, fill=(250, 245, 230), outline=BK, width=5); text(d, (850, 1450), "OIL", F(FA, 34), fill=BK, stroke=0)
        label(d, "COCONUT OIL FOR TASTE", WHITE, 880, 84)
    elif k == 'ham':
        if t < T(18): d = P(img, 'kk', 400, 0.6, mouth='o', eyes='wide'); d = P(img, 'tr', 800, 0.54, mouth='flat'); label(d, "HAMSTRING. REST.", WHITE, 880, 90)
        else:
            d = suck_pair(img, t); crutch(d, 170, 1500, 1900); crutch(d, 490, 1500, 1900); label(d, "SNUCK IN ON CRUTCHES", WHITE, 880, 84)
    elif k == 'traffic':
        if t < T(20):
            for i, x in enumerate((180, 540, 900)): d.rounded_rectangle((x - 150, 1550, x + 150, 1700), 30, fill=[(200, 60, 60), (60, 120, 200), (230, 230, 230)][i], outline=BK, width=6); d.ellipse((x - 110, 1660, x - 50, 1720), fill=BK); d.ellipse((x + 50, 1660, x + 110, 1720), fill=BK)
            label(d, "NAZ: STUCK IN TRAFFIC", WHITE, 880, 84)
        else: d = P(img, 'kk', 540, 0.62, mouth='o', eyes='wide'); counter(d, "THREES: 0 FOR 9", (255, 120, 100), 900)
    elif k == 'sub':
        if t < T(23):
            d = P(img, 'kk', 400, 0.6, mouth='o'); d.rectangle((600, 1300, 840, 1560), fill=WHITE, outline=BK, width=5)
            label(d, "A TOWEL? NOTHING." if t >= T(22) else "SUCKING ON A TOWEL", WHITE, 880, 80)
        elif t < T(25):
            d = P(img, 'kk', 300, 0.56, mouth='o'); d = P(img, 'cw', 780, 0.58, mouth='yell' if t >= T(24) else 'o', eyes='wide')
            if t >= T(24): bubble(d, 780, 990, 460, 110, "ABSOLUTELY\nNOT.", 54)
            else: label(d, "COBY WHITE'S EYEBROWS?", WHITE, 880, 80)
        else: d = P(img, 'kk', 540, 0.62, mouth='yell'); bubble(d, 540, 990, 440, 110, "IT HAS TO\nBE NAZ.", 54)
    elif k == 'fans':
        for i, x in enumerate((220, 540, 860)):
            P(img, 'f%d' % i, x, 0.44, fb=1900, mouth='o'); d = ImageDraw.Draw(img); mx, my = kmouth(x, 1900, 0.44)
            for j in range(4): d.line([(mx - 20 + j * 13, my), (mx - 30 + j * 20, my + 160 + math.sin(t * 3 + j) * 10)], fill=DC, width=12)
        label(d, "FAKE DREADS IN THEIR MOUTHS", WHITE, 880, 72)
    elif k == 'xmas':
        if t < T(27) + 3.0: d = P(img, 'kk', 540, 0.62, mouth='laugh', arm_up=True); counter(d, "LEAGUE LEADER IN THREES", (255, 200, 60), 900)
        else: d = NR(img, 540, 0.62, t=t, mouth='smug'); label(d, "CLEANEST DREADS IN CHARLOTTE", WHITE, 880, 70)
    elif k == 'outro':
        d = NR(img, 540, 0.6, t=t, mouth='smug'); vote2(d, "SHOULD THE HORNETS PAY NAZ DOUBLE?", "YES", "NO")
