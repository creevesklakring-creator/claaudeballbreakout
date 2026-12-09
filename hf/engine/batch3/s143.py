T = lambda i: SENT[i][0]
LB = (0, 118, 182); LS = (176, 183, 188); BK = (20, 20, 20)
CHARS['dc'] = coach((235, 195, 172), LB, hair=(120, 95, 70), style='short', beard='mustache', pants=(40, 40, 45))
CHARS['jg'] = player('16', (238, 205, 182), LB, numcol=WHITE, stroke=BK, pants=LS, hair=(170, 130, 80), style='short', trim=LS)
CHARS['ip'] = player('10', (100, 66, 46), LB, numcol=WHITE, stroke=BK, pants=LS, hair=(25, 18, 12), style='short', beard='full', trim=LS)
CHARS['oc'] = coach((230, 200, 180), (90, 40, 40), hair=(90, 70, 50), style='balding', pants=(40, 40, 45))
CHARS['pl'] = player('99', (110, 72, 50), LB, numcol=WHITE, stroke=BK, pants=LS, hair=(20, 15, 10), style='short', big=True, trim=LS)
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop'), ((240, 210, 190), (200, 170, 90), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
SCENES = [dict(k='intro', t=0.0, title='THE SQUIRREL COLONY'), dict(k='pop', t=T(1), title='LIONS PRACTICE'), dict(k='calm', t=T(6), title='DAN CAMPBELL'),
 dict(k='jg', t=T(9), title='THE HEADCOUNT'), dict(k='team', t=T(11), title='PART OF THE TEAM'), dict(k='censor', t=T(15), title='THE BROADCAST'),
 dict(k='sheets', t=T(16), title='THE PLAY SHEETS'), dict(k='ip', t=T(19), title='ISIAH PACHECO'), dict(k='fans', t=T(20), title='DETROIT'), dict(k='outro', t=T(22), title='YOU DECIDE')]
FLD = stadium(LB, LS); BG = {s['k']: FLD for s in SCENES}
def squirrel(d, x, y, s=1.0, flip=1):
    d.ellipse((x - 34 * s, y - 24 * s, x + 34 * s, y + 24 * s), fill=(150, 95, 55), outline=BK, width=max(2, int(3 * s)))
    d.ellipse((x + flip * 22 * s, y - 46 * s, x + flip * 22 * s + 36 * s * flip, y - 10 * s) if flip > 0 else (x - 58 * s, y - 46 * s, x - 22 * s, y - 10 * s), fill=(150, 95, 55), outline=BK, width=2)
    ex = x + flip * 40 * s; d.ellipse((ex - 4 * s, y - 34 * s, ex + 4 * s, y - 26 * s), fill=BK)
    d.chord((x - flip * 80 * s - 40 * s, y - 90 * s, x - flip * 80 * s + 40 * s, y + 10 * s), 0, 360, fill=(170, 110, 65), outline=BK, width=2)
def BACKC(img, x, sc=0.6, t=0, n=1):
    d = backview(img, 'dc', x, FB, sc, t=t, sag=1.0, censor=True); bx, by, S = sp(x, FB, sc, 450, 860)
    for i in range(n):
        ph = ((t * 1.3 + i * 0.37) % 1.0); sx = bx + (i - n / 2) * 40 * S + ph * 160 * S * (1 if i % 2 else -1); sy = by - 20 * S + math.sin(ph * 3.14) * -120 * S
        squirrel(d, sx, sy, 0.9 * S / 0.75, 1 if i % 2 else -1)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = BACKC(img, 540, 0.62, t=t, n=3); label(d, "DAN CAMPBELL", WHITE, 880, 96)
    elif k == 'pop':
        if t < T(2): d = P(img, 'dc', 540, 0.62, mouth='yell', arm_up=True); label(d, "YELLING AT THE DEFENSE", WHITE, 880, 80)
        else:
            n = 1 if t < T(3) else (2 if t < T(4) else 7); d = BACKC(img, 540, 0.62, t=t, n=n)
            label(d, "A SQUIRREL." if t < T(3) else ("ANOTHER ONE." if t < T(4) else ("FIVE MORE." if t < T(5) else "THE PLAYERS STARE")), WHITE, 880, 90)
    elif k == 'calm':
        d = P(img, 'dc', 540, 0.62, mouth='smug'); squirrel(d, 300, 1700, 1.0, 1); squirrel(d, 800, 1720, 1.0, -1)
        if t < T(7): label(d, "HE DOESN'T TURN AROUND", WHITE, 880, 80)
        elif t < T(8): bubble(d, 540, 990, 460, 110, "BEEN THERE\nFOR YEARS", 48)
        else: bubble(d, 540, 990, 460, 110, "KEEPS ME WARM\nIN THE WINTER", 44)
    elif k == 'jg':
        d = P(img, 'jg', 300, 0.58, mouth='o', eyes='wide'); P(img, 'dc', 760, 0.6, mouth='smug'); d = ImageDraw.Draw(img)
        if t < T(10): bubble(d, 300, 990, 400, 110, "HOW MANY?", 52)
        else: bubble(d, 760, 990, 460, 110, "LOST COUNT\nAFTER FORTY", 46)
    elif k == 'team':
        if t < T(12): d = P(img, 'dc', 540, 0.6, mouth='laugh', arm_up=True); [squirrel(d, 160 + i * 190, 1780, 0.9, 1) for i in range(5)]; label(d, "PART OF THE TEAM", WHITE, 880, 90)
        elif t < T(13): x = 200 + (t - T(12)) * 150; d = P(img, 'pl', x, 0.56, mouth='laugh', arm_up=True); [squirrel(d, x + 160 + i * 110, 1780, 0.8, 1) for i in range(3)]; label(d, "OUT OF THE TUNNEL", WHITE, 880, 90)
        elif t < T(14): ball(img, 540, 1650, 1.2, 0); d = ImageDraw.Draw(img); [squirrel(d, 380 + i * 160, 1760, 1.0, 1 if i else -1) for i in range(3)]; label(d, "FETCHING FOOTBALLS", WHITE, 880, 90)
        else: d = BACKC(img, 540, 0.6, t=t, n=2); label(d, "SNACK BREAK DURING TIMEOUTS", WHITE, 880, 72)
    elif k == 'censor':
        d.rounded_rectangle((60, 940, 1020, 1840), 16, outline=(220, 30, 40), width=10); text(d, (170, 990), "LIVE", F(FA, 50), fill=(220, 30, 40), stroke=0)
        d = BACKC(img, 540, 0.58, t=t, n=2); label(d, "CENSOR BAR FOR EVERY SQUIRREL", WHITE, 880, 68)
    elif k == 'sheets':
        if t < T(18): d = P(img, 'oc', 540, 0.6, mouth='yell', arm_up=True); x = 540 + (t - T(16)) * 120; squirrel(d, x, 1760, 1.0, 1); d.rectangle((x - 20, 1700, x + 30, 1735), fill=WHITE, outline=BK, width=3); label(d, "\"THEY STOLE MY PLAY SHEET!\"", WHITE, 880, 74)
        else: d = P(img, 'dc', 540, 0.6, mouth='smug'); squirrel(d, 760, 1640, 1.1, -1); d.rectangle((640, 1580, 720, 1630), fill=WHITE, outline=BK, width=3); label(d, "DELIVERED ALL SEASON", WHITE, 880, 82)
    elif k == 'ip':
        d = P(img, 'ip', 540, 0.6, mouth='yell', eyes='wide'); dread_hair(d, 540, FB, 0.6, t, length=280, n=11); squirrel(d, 700, 1300, 1.2, -1); burst(d, 640, 1260, 0.6, "CHOMP!")
        label(d, "PAYBACK FOR THE LIGHTER", WHITE, 880, 82)
    elif k == 'fans':
        for i, x in enumerate((160, 420, 680, 930)): P(img, 'f%d' % i, x, 0.44, fb=1880, mouth='laugh', arm_up=True)
        d = ImageDraw.Draw(img)
        for i in range(6): ax = 150 + i * 160; ay = 1150 + ((t * 300 + i * 70) % 300); d.ellipse((ax - 18, ay - 22, ax + 18, ay + 22), fill=(170, 110, 60), outline=BK, width=3)
        label(d, "ACORNS ON THE FIELD" if t < T(21) else "THE SQUIRREL SECTION", WHITE, 880, 82)
    elif k == 'outro':
        d = BACKC(img, 540, 0.6, t=t, n=3); vote2(d, "ARE THE SQUIRRELS THE REAL REASON?", "YES", "NO")
