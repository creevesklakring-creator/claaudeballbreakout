T = lambda i: SENT[i][0]
BN = (11, 22, 42); BO = (200, 56, 3); PLAC = (140, 30, 45)
CHARS['cw'] = player('18', (120, 80, 55), BN, numcol=WHITE, stroke=BO, pants=WHITE, hair=(20, 15, 10), beard='mustache', trim=BO)
CHARS['bj'] = coach((232, 196, 170), BN, hair=(120, 85, 55), beard='stubble')
CHARS['ce'] = player('62', (215, 175, 145), BN, numcol=WHITE, stroke=BO, pants=WHITE, big=True, beard='full', hair=(90, 60, 35), trim=BO)
CHARS['d1'] = player('24', (110, 72, 50), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30))
SCENES = [dict(k='intro', t=0.0, title='THE HAND WARMER'), dict(k='bio', t=T(1), title='THE QB'), dict(k='ben', t=T(6), title='THE COACH'),
 dict(k='secret', t=T(9), title='THE SECRET'), dict(k='sq', t=T(10), title='THE SQUEEZE'), dict(k='quiet', t=T(14), title='NO QUESTIONS'),
 dict(k='luck', t=T(16), title='THE LUCK'), dict(k='whisper', t=T(18), title='PREGAME'), dict(k='third', t=T(20), title='3RD DOWN'),
 dict(k='peek', t=T(22), title='THE CENTER'), dict(k='gone', t=T(24), title='SOLDIER FIELD'), dict(k='panic', t=T(26), title='PANIC'),
 dict(k='ben2', t=T(30), title='THE TWIST'), dict(k='hug', t=T(32), title=''), dict(k='outro', t=T(34), title='YOU DECIDE')]
def snowfield():
    im = stadium(BN, BO); d = ImageDraw.Draw(im); d.rectangle((0, 1250, W, H), fill=(230, 235, 245)); return im
FIELD = stadium(BN, BO); SNOWF = snowfield()
BG = dict(intro=SNOWF, bio=FIELD, ben=FIELD, secret=FIELD, sq=grad((60, 20, 30), (30, 10, 15)), quiet=FIELD, luck=FIELD, whisper=FIELD, third=FIELD, peek=FIELD, gone=SNOWF, panic=SNOWF, ben2=SNOWF, hug=SNOWF, outro=SNOWF)
def pouch(d, cx, fb, sc, glow=False):
    x0, y0, S = sp(cx, fb, sc, 330, 850); x1, y1, _ = sp(cx, fb, sc, 570, 935)
    if glow: d.rounded_rectangle((x0 - 20, y0 - 20, x1 + 20, y1 + 20), int(40 * S), outline=(255, 220, 80), width=8)
    d.rounded_rectangle((x0, y0, x1, y1), int(30 * S), fill=BO, outline=(20, 20, 20), width=max(2, int(5 * S))); d.line((x0 + 10, (y0 + y1) / 2, x1 - 10, (y0 + y1) / 2), fill=WHITE, width=max(2, int(5 * S)))
def plac(d, x, y, s=1.0, t=0):
    w = 1 + 0.04 * math.sin(t * 6)
    for i in range(7):
        a = i * 0.9; d.ellipse((x + math.cos(a) * 40 * s * w - 50 * s, y + math.sin(a) * 30 * s - 40 * s, x + math.cos(a) * 40 * s * w + 50 * s, y + math.sin(a) * 30 * s + 40 * s), fill=PLAC)
    d.ellipse((x - 70 * s * w, y - 50 * s, x + 70 * s * w, y + 50 * s), fill=(160, 40, 55), outline=(80, 10, 20), width=max(2, int(4 * s)))
    for i in range(4): d.line((x, y, x + math.cos(i * 1.6 + 0.3) * 60 * s, y + math.sin(i * 1.6 + 0.3) * 40 * s), fill=(90, 40, 110), width=max(2, int(5 * s)))
def nails(d, cx, fb, sc, up=False):
    for s in (-1, 1):
        if up and s == 1: x, y, S = sp(cx, fb, sc, 590, 290)
        else: x, y, S = sp(cx, fb, sc, 450 + s * 140, 860)
        for i in range(3): d.ellipse((x - 20 * S + i * 18 * S, y + 22 * S, x - 12 * S + i * 18 * S, y + 30 * S), fill=(40, 200, 220))
def CW(img, x, sc=0.62, fb=None, t=0, pc=True, glow=False, hold=False, **kw):
    fb = FB if fb is None else fb; d = P(img, 'cw', x, sc, fb=fb, arm_up=hold, **kw)
    if pc: pouch(d, x, fb, sc, glow)
    nails(d, x, fb, sc, hold)
    if hold: hx, hy, S = sp(x, fb, sc, 680, 200); plac(d, hx, hy, S * 1.3, t)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = CW(img, 420, 0.7, t=t, hold=True, mouth='smile'); snow(d, t, 40); label(d, "CALEB'S LUCKY PLACENTA", (220, 90, 110), 880, 80)
    elif k == 'bio':
        d = CW(img, 770, pc=False, mouth='smug'); card(d, t, [(T(1), "CALEB WILLIAMS"), (T(2), "BEARS QB"), (T(3), "#18"), (T(4), "PAINTED NAILS"), (T(5), "PLAYS IN THE COLD")], hl=BO, size=44, gap=72)
    elif k == 'ben':
        d = P(img, 'bj', 770, 0.62, mouth='flat', eyes='angry', headset=True); card(d, t, [(T(6), "BEN JOHNSON"), (T(7), "BEARS HC"), (T(8), "PUSHES CALEB HARD")], hl=BO, size=44, gap=74)
    elif k == 'secret':
        d = CW(img, 540, 0.7, glow=True, mouth='smug', eyes='side_l'); label(d, "THE HAND WARMER", (255, 220, 80), 880, 90)
    elif k == 'sq':
        if t < T(13): x, y, S = 540, 1450, 1; d.rounded_rectangle((200, 1250, 880, 1650), 80, fill=BO, outline=(20, 20, 20), width=10); d.line((230, 1450, 850, 1450), fill=WHITE, width=10); text(d, (540, 1100), "*SQUISH*", F(FL, 90), fill=(255, 160, 180), stroke=10)
        else: plac(d, 540, 1400, 3.2, t)
        label(d, step(t, [(T(10), "A SQUEEZE"), (T(11), "WARM"), (T(12), "SQUISHY"), (T(13), "BEN JOHNSON'S PLACENTA")]), (255, 160, 180), 880, 76)
    elif k == 'quiet':
        d = P(img, 'bj', 780, 0.62, mouth='flat', eyes='side_l', headset=True); d = CW(img, 330, 0.6, mouth='smile')
        label(d, "NOBODY ASKS" if t < T(15) else "BEN WON'T TALK ABOUT IT", WHITE, 880, 80)
    elif k == 'luck':
        d = CW(img, 400, 0.64, t=t, hold=True, mouth='smile')
        if t >= T(17): stink(d, 650, 1150, t, (200, 170, 120)); stink(d, 800, 1200, t + 0.5, (200, 170, 120))
        label(d, "WARM HANDS. ACCURATE THROWS." if t < T(17) else "SMELLS LIKE OLD SOUP", WHITE, 880, 70)
    elif k == 'whisper':
        d = CW(img, 540, 1.3, fb=FB + 500, t=t, hold=True, mouth='smile', eyes='sleep')
        if t >= T(19): bubble(d, 540, 1650, 760, 140, "\"LET'S GO GET ONE, BIG BEN.\"", 54)
    elif k == 'third':
        d = CW(img, 540, 0.66, t=t, hold=t < T(21), mouth='smile' if t < T(21) else 'laugh')
        if t >= T(21): label(d, "TOUCHDOWN", BO, 880, 110)
        else: label(d, "RUB. RUB.", WHITE, 880, 100)
    elif k == 'peek':
        d = P(img, 'ce', 790, 0.62, angle=-15, mouth='o', eyes='side_l'); d = CW(img, 330, 0.6, mouth='yell' if t >= T(23) else 'flat', eyes='angry' if t >= T(23) else 'normal')
        if t >= T(23): text(d, (560, 1300), "SLAP!", F(FL, 80), fill=(255, 220, 80), stroke=8)
        label(d, "THE CENTER PEEKS..." if t < T(23) else "DENIED", WHITE, 880, 84)
    elif k == 'gone':
        board(d, [("SOLDIER FIELD: 10°F", (150, 200, 255))], y0=860, w=640); d = CW(img, 540, 0.62, mouth='o' if t >= T(25) else 'flat', eyes='wide' if t >= T(25) else 'normal'); snow(d, t, 50)
        if t >= T(25): text(d, (800, 1350), "GONE?!", F(FL, 80), fill=(255, 90, 90), stroke=8)
    elif k == 'panic':
        stp_ = step(t, [(T(26), 0), (T(27), 1), (T(28), 2), (T(29), 3)])
        if stp_ == 1:
            for i in range(3): d = P(img, 'd1', 200 + i * 340, 0.45, mouth='laugh', arm_up=True); x, y, S = sp(200 + i * 340, FB, 0.45, 590, 250); ball(img, x, y, 0.6); d = ImageDraw.Draw(img)
        elif stp_ == 3:
            d.rounded_rectangle((620, 1450, 960, 1800), 20, fill=(240, 130, 30), outline=(20, 20, 20), width=6); d = CW(img, 380, 0.6, pc=False, angle=-25, mouth='o', eyes='wide')
        else: d = CW(img, 540 + math.sin(t * 20) * 20, 0.64, mouth='yell', eyes='wide')
        snow(d, t, 40); label(d, ["PANIC", "3 INTERCEPTIONS", "SEARCHES THE SIDELINE", "THE GATORADE COOLER"][stp_], (255, 90, 90), 880, 84)
    elif k == 'ben2':
        d = CW(img, 330, 0.6, mouth='o', eyes='wide'); d = P(img, 'bj', 780, 0.64, mouth='smile', arm_up=True, headset=True); x, y, S = sp(780, FB, 0.64, 680, 200); plac(d, x, y, S * 1.3, t); snow(d, t, 40)
        label(d, "FROM HIS COAT POCKET" if t < T(31) else "HE WAS KEEPING IT WARM", WHITE, 880, 76)
    elif k == 'hug':
        if t < T(33): d = P(img, 'bj', 610, 0.62, mouth='smile', eyes='sleep'); d = CW(img, 460, 0.62, mouth='smile', eyes='sleep'); label(d, "THE HUG", WHITE, 880, 100)
        else: d = CW(img, 540, 0.68, t=t, hold=True, mouth='laugh', eyes='sleep'); text(d, (760, 1050), "<3", F(FL, 100), fill=(240, 80, 100), stroke=8); label(d, "...AND THE PLACENTA", (255, 160, 180), 880, 84)
        snow(d, t, 40)
    elif k == 'outro':
        d = CW(img, 420, 0.55, t=t, hold=True, mouth='smile'); snow(d, t, 30); vote(d, "TRUST YOUR COACH'S PLACENTA?")
