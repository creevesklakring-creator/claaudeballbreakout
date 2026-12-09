T = lambda i: SENT[i][0]
BO = (251, 79, 20); BN = (0, 34, 68); RED = (200, 20, 30)
CHARS['bn'] = player('10', (238, 205, 180), BO, numcol=BN, stroke=WHITE, pants=WHITE, hair=(110, 75, 45), style='swoop', trim=BN)
CHARS['bnm'] = player('10', (238, 205, 180), BO, numcol=BN, stroke=WHITE, pants=WHITE, hair=(110, 75, 45), style='swoop', beard='mustache', trim=BN)
CHARS['sp'] = coach((232, 196, 170), BN, hair=(130, 110, 90), style='swoop')
CHARS['ce'] = player('73', (200, 160, 125), BO, numcol=BN, stroke=WHITE, pants=WHITE, big=True, beard='full', hair=(90, 60, 35), trim=BN)
CHARS['lb'] = player('54', (110, 72, 50), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30), beard='full')
CHARS['lb2'] = player('31', (220, 180, 150), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30))
CHARS['pu'] = player('8', (235, 200, 175), BO, numcol=BN, stroke=WHITE, pants=WHITE, hair=(200, 160, 90), style='swoop', trim=BN)
SCENES = [dict(k='intro', t=0.0, title='COMRADE BO'), dict(k='bio', t=T(1), title='THE QB'), dict(k='class', t=T(5), title='HOW IT STARTED'),
 dict(k='line', t=T(7), title='THE LINE'), dict(k='react', t=T(8), title='THE REACTION'), dict(k='plb', t=T(10), title='THE DEMANDS'),
 dict(k='hike', t=T(13), title=''), dict(k='speech', t=T(14), title='EVERY SNAP'), dict(k='hat', t=T(16), title='THE UNIFORM'),
 dict(k='payton', t=T(17), title='THE COACH'), dict(k='fans', t=T(19), title='THE FANS'), dict(k='stache', t=T(22), title='FULL COMRADE'),
 dict(k='give', t=T(25), title='4TH QUARTER'), dict(k='snow', t=T(26), title='THE COACH'), dict(k='outro', t=T(27), title='YOU DECIDE')]
FIELD = stadium(BO, BN)
def redstands():
    im = stadium(RED, (150, 10, 20)); return im
def snowfield():
    im = stadium(BO, BN); d = ImageDraw.Draw(im); d.rectangle((0, 1250, W, H), fill=(235, 240, 250)); return im
BG = dict(intro=FIELD, bio=FIELD, cls=None, line=FIELD, react=FIELD, plb=FIELD, hike=FIELD, speech=FIELD, hat=FIELD, payton=FIELD, fans=redstands(), stache=lockerroom((180, 60, 20)), give=FIELD, snow=snowfield(), outro=redstands())
BG['class'] = night_bg()
def star(d, x, y, r, col=(255, 220, 0)):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.4; pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    d.polygon(pts, fill=col)
def redflag(d, x, y, t, s=1.0):
    d.line((x, y, x, y + 400 * s), fill=(120, 90, 60), width=int(12 * s))
    pts = [(x, y + j * 0) for j in range(1)]
    w = 300 * s; h = 190 * s
    poly = [(x, y)] + [(x + w * i / 10, y + math.sin(t * 5 + i) * 10 * s) for i in range(11)] + [(x + w * i / 10, y + h + math.sin(t * 5 + i) * 10 * s) for i in range(10, -1, -1)]
    d.polygon(poly, fill=RED, outline=(20, 20, 20)); d.ellipse((x + 110 * s, y + 65 * s, x + 190 * s, y + 115 * s), fill=(140, 80, 40), outline=WHITE, width=3); d.line((x + 130 * s, y + 90 * s, x + 170 * s, y + 90 * s), fill=WHITE, width=3)
def furhat(d, cx, fb, sc):
    x, y, S = sp(cx, fb, sc, 450, 150)
    d.rounded_rectangle((x - 230 * S, y - 110 * S, x + 230 * S, y + 60 * S), int(60 * S), fill=(110, 75, 45), outline=(20, 20, 20), width=max(3, int(6 * S)))
    for s in (-1, 1): d.rounded_rectangle((x + s * 230 * S - 50 * S, y, x + s * 230 * S + 50 * S, y + 230 * S), int(30 * S), fill=(110, 75, 45), outline=(20, 20, 20), width=max(3, int(6 * S)))
    star(d, x, y - 30 * S, 40 * S, RED)
def potato(d, x, y, s=1.0):
    d.ellipse((x - 50 * s, y - 34 * s, x + 50 * s, y + 34 * s), fill=(190, 150, 90), outline=(90, 60, 30), width=4)
    for i in range(3): d.ellipse((x - 25 * s + i * 22 * s, y - 10 * s + (i % 2) * 12 * s, x - 19 * s + i * 22 * s, y - 4 * s + (i % 2) * 12 * s), fill=(110, 80, 40))
def sheet(d, cx, fb, sc, up=0.0):
    x, y, S = sp(cx, fb, sc, 450, 420 - up * 200)
    d.rounded_rectangle((x - 140 * S, y - 110 * S, x + 140 * S, y + 140 * S), int(16 * S), fill=(210, 30, 40), outline=(20, 20, 20), width=max(3, int(6 * S)))
    for j in range(5): d.line((x - 110 * S, y - 70 * S + j * 40 * S, x + 110 * S, y - 70 * S + j * 40 * S), fill=(250, 200, 200), width=max(2, int(5 * S)))
def yell(d, s_, y=1020, size=64, col=(255, 230, 80)):
    f = size
    while d.textlength(s_, font=F(FL, f)) > 1000: f -= 2
    text(d, (540, y), s_, F(FL, f), fill=col, stroke=8)
def BN_(img, x, sc=0.62, fb=None, hat=False, stache=False, **kw):
    fb = FB if fb is None else fb; d = P(img, 'bnm' if stache else 'bn', x, sc, fb=fb, **kw)
    if hat: furhat(d, x, fb, sc)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        redflag(d, 700, 1000, t, 1.0); d = BN_(img, 420, 0.7, mouth='yell', eyes='angry', arm_up=True)
        yell(d, "WORKERS OF THE WORLD, UNITE!", 900, 60)
    elif k == 'bio':
        d = BN_(img, 770, mouth='smile'); card(d, t, [(T(1), "BO NIX"), (T(2), "BRONCOS QB"), (T(3), "#10"), (T(4), "SEAN PAYTON'S GUY")], hl=BO, size=46, gap=74)
    elif k == 'class':
        d.rounded_rectangle((560, 1400, 1000, 1660), 14, fill=(60, 60, 70), outline=(20, 20, 20), width=6); d.rectangle((580, 1420, 980, 1640), fill=(230, 230, 220))
        text(d, (780, 1480), "HISTORY 101", F(FL, 40), fill=RED, stroke=0); star(d, 780, 1570, 50, RED)
        d = BN_(img, 330, 0.6, mouth='o', eyes='side_r'); label(d, "AN ONLINE HISTORY CLASS" if t < T(6) else "NOW HE CAN'T STOP", WHITE, 900, 76)
    elif k == 'line':
        d = P(img, 'ce', 820, 0.55, mouth='flat'); d = BN_(img, 380, 0.64, mouth='yell', eyes='angry', arm_up=True); yell(d, "WORKERS OF THE WORLD, UNITE!", 950, 62)
    elif k == 'react':
        if t < T(9): d = P(img, 'ce', 540, 0.66, angle=-10, mouth='o', eyes='wide'); label(d, "THE CENTER FLINCHES", WHITE, 900, 80)
        else:
            for x, kk in ((330, 'lb'), (750, 'lb2')): d = P(img, kk, x, 0.6, mouth='o', eyes='side_l'); text(d, (x, 1130), "?", F(FL, 110), fill=WHITE, stroke=8)
            label(d, "THE DEFENSE: CONFUSED", WHITE, 900, 76)
    elif k == 'plb':
        d = P(img, 'lb', 820, 0.55, mouth='o', eyes='wide'); d = BN_(img, 360, 0.62, mouth='yell', eyes='angry', arm_up=True)
        yell(d, step(t, [(T(10), "PEACE!"), (T(11), "PEACE! LAND!"), (T(12), "PEACE! LAND! BREAD!")]), 960, 90)
    elif k == 'hike':
        d = P(img, 'ce', 540, 0.6, mouth='yell'); x, y, S = sp(540, FB, 0.6, 450, 900); ball(img, x, y - (t - T(13)) * 400, 0.9); d = ImageDraw.Draw(img); label(d, "HIKE", WHITE, 900, 120)
    elif k == 'speech':
        if t < T(15): d = BN_(img, 540, 0.66, mouth='yell', arm_up=True); label(d, "A NEW SPEECH EVERY SNAP", WHITE, 900, 72)
        else:
            if t < T(15) + 1.8:
                for x in (200, 540, 880): d = P(img, 'ce', x, 0.48, mouth='smile')
                label(d, "O-LINE: \"COMRADES\"", RED, 900, 84)
            else: d = P(img, 'pu', 540, 0.62, mouth='o', eyes='wide'); label(d, "PUNTER: \"THE BOURGEOISIE\"", RED, 900, 70)
    elif k == 'hat':
        d = BN_(img, 540, 0.7, hat=True, mouth='smug'); label(d, "FUR HAT. RED STAR.", RED, 900, 90)
    elif k == 'payton':
        d = P(img, 'sp', 540, 0.68, mouth='flat', eyes='side_l', headset=True); sheet(d, 540, FB, 0.68, 0 if t < T(18) else min(1, (t - T(18)) * 0.6))
        label(d, "PAYTON DOESN'T STOP HIM" if t < T(18) else "PLAY SHEET: A LITTLE HIGHER", WHITE, 900, 70)
    elif k == 'fans':
        for i, x in enumerate((150, 400, 680, 930)): d = BN_(img, x, 0.42, hat=True, mouth='yell', arm_up=bool(int(t * 3 + i) % 2)) if i == 1 else P(img, 'ce' if i % 2 else 'lb2', x, 0.42, mouth='yell', arm_up=bool(int(t * 3 + i) % 2))
        redflag(d, 760, 900, t, 0.6)
        label(d, step(t, [(T(19), "THE FANS LOVE IT"), (T(20), "ORANGE CRUSH -> RED CRUSH"), (T(21), "CHANTING IN RUSSIAN")]), RED if t >= T(20) else WHITE, 880, 70)
    elif k == 'stache':
        d = BN_(img, 380, 0.64, hat=True, stache=True, mouth='smile', arm_up=t >= T(23))
        if t >= T(23):
            for i in range(4): potato(d, 660 + (i % 2) * 140, 1500 + (i // 2) * 110)
        if t >= T(24): x, y, S = sp(380, FB, 0.64, 600, 260); ball(img, x, y, 0.8); d = ImageDraw.Draw(img)
        label(d, step(t, [(T(22), "GIANT MUSTACHE"), (T(23), "POTATOES FOR ALL"), (T(24), "THE BALL BELONGS TO EVERYONE")]), WHITE, 900, 70)
    elif k == 'give':
        d = P(img, 'lb', 800, 0.6, mouth='laugh', eyes='wide', arm_up=True); d = BN_(img, 360, 0.62, hat=True, stache=True, mouth='smile')
        x, y, S = sp(800, FB, 0.6, 600, 280); ball(img, x, y, 0.8); d = ImageDraw.Draw(img); label(d, "HE GIVES IT TO THE OTHER TEAM", RED, 900, 66)
    elif k == 'snow':
        d = P(img, 'sp', 540, 0.66, mouth='yell', eyes='angry', headset=True)
        f = min(1, (t - T(26)) / 1.0); x = 760; y = 1100 + f * 600; d.rounded_rectangle((x - 70, y - 90, x + 70, y + 90), 12, fill=(210, 30, 40), outline=(20, 20, 20), width=5)
        snow(d, t, 40); label(d, "PLAY SHEET: IN THE SNOW", WHITE, 900, 76)
    elif k == 'outro':
        d = BN_(img, 380, 0.55, hat=True, stache=True, mouth='yell', arm_up=True); redflag(d, 680, 1150, t, 0.8)
        vote(d, "FOLLOW COMRADE BO NIX INTO BATTLE?")
