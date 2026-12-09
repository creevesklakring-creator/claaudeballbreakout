T = lambda i: SENT[i][0]
PB = (0, 128, 198); CG = (255, 194, 14)
CHARS['jh'] = player('10', (238, 205, 180), PB, numcol=WHITE, stroke=CG, pants=WHITE, hair=(110, 75, 45), style='swoop', trim=CG)
CHARS['ce'] = player('60', (200, 160, 125), PB, numcol=WHITE, stroke=CG, pants=WHITE, big=True, beard='full', hair=(90, 60, 35))
CHARS['hb'] = coach((225, 185, 160), (20, 30, 60), hair=(150, 150, 150), pants=(195, 170, 120))
CHARS['df'] = player('99', (110, 72, 50), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30), big=True, beard='full')
CHARS['ref'] = dict(skin=(225, 190, 160), hair=(90, 80, 70), hairstyle='balding', beard='mustache', outfit='ref', num='')
SCENES = [dict(k='intro', t=0.0, title='THE DELIVERY'), dict(k='bio', t=T(1), title='THE QB'), dict(k='drop', t=T(6), title='3RD AND LONG'),
 dict(k='splash', t=T(9), title=''), dict(k='stop', t=T(12), title='THE STADIUM'), dict(k='harb', t=T(15), title='THE COACH'),
 dict(k='prep', t=T(16), title='THE PREP'), dict(k='hand', t=T(19), title='THE CENTER'), dict(k='push', t=T(21), title='THE 2-MINUTE DRILL'),
 dict(k='boy', t=T(26), title="IT'S A BOY"), dict(k='hold', t=T(28), title=''), dict(k='td', t=T(29), title='THE DRIVE'), dict(k='outro', t=T(30), title='YOU DECIDE')]
FIELD = stadium(PB, CG)
BG = {k: FIELD for k in ['intro', 'bio', 'drop', 'splash', 'stop', 'harb', 'prep', 'hand', 'push', 'boy', 'hold', 'td', 'outro']}
def puddle(d, x, y, t, w=260):
    d.ellipse((x - w, y - 40, x + w, y + 40), fill=(140, 200, 240), outline=(60, 130, 200), width=5)
    for i in range(5):
        ph = (t * 2 + i / 5) % 1; a = -0.5 - i * 0.5; d.ellipse((x + math.cos(a) * ph * 200 - 10, y - 60 - math.sin(-a) * ph * 160 + ph * ph * 200 - 10, x + math.cos(a) * ph * 200 + 10, y - 60 - math.sin(-a) * ph * 160 + ph * ph * 200 + 10), fill=(140, 200, 240))
def baby(d, x, y, s=1.0):
    d.ellipse((x - 70 * s, y - 20 * s, x + 70 * s, y + 110 * s), fill=(240, 240, 250), outline=(20, 20, 20), width=5)
    d.ellipse((x - 50 * s, y - 80 * s, x + 50 * s, y + 20 * s), fill=(245, 210, 185), outline=(20, 20, 20), width=5)
    d.chord((x - 56 * s, y - 92 * s, x + 56 * s, y + 10 * s), 180, 360, fill=PB, outline=(20, 20, 20), width=5); d.line((x - 50 * s, y - 40 * s, x + 50 * s, y - 40 * s), fill=CG, width=int(6 * s))
    d.line((x - 30 * s, y - 15 * s, x - 10 * s, y - 15 * s), fill=(20, 20, 20), width=4); d.line((x + 10 * s, y - 15 * s, x + 30 * s, y - 15 * s), fill=(20, 20, 20), width=4); d.ellipse((x - 12 * s, y + 5 * s, x + 12 * s, y + 18 * s), fill=(120, 40, 40))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        puddle(d, 400, 1840, t, 200); d = P(img, 'jh', 400, 0.66, mouth='flat', eyes='normal')
        if t > 2.6:
            x = 1100 - min(1, (t - 2.6) / 1.2) * 300; d = P(img, 'hb', x, 0.6, angle=-12, mouth='yell', eyes='wide'); speedlines(d, x + 160, 1400, t)
        label(d, "HERBERT'S WATER BROKE" if t < 2.6 else "HARBAUGH: ON THE FIELD", (140, 200, 240), 960, 76)
    elif k == 'bio':
        d = P(img, 'jh', 770, mouth='flat')
        card(d, t, [(T(1), "JUSTIN HERBERT"), (T(2), "CHARGERS QB"), (T(3), "#10"), (T(4), "BIGGEST ARM"), (T(5), "DOESN'T SAY MUCH")], hl=CG, size=44, gap=72)
    elif k == 'drop':
        board(d, [("3RD & 14", CG)], y0=860, w=440)
        x = 540 - min(1, (t - T(7)) / 1.2) * 120 if t >= T(7) else 540
        if t >= T(8): x = 420 + min(1, (t - T(8)) / 1.0) * 80
        d = P(img, 'jh', x, 0.62, mouth='flat', arm_up=True)
    elif k == 'splash':
        d = P(img, 'ce', 760, 0.6, mouth='o', eyes='wide'); puddle(d, 520, 1840, t, 330); d = P(img, 'jh', 380, 0.62, mouth='flat')
        text(d, (540, 1120), "SPLASH!", F(FL, 120), fill=(140, 200, 240), stroke=12)
        label(d, step(t, [(T(9), "*SPLASH*"), (T(10), "HIS WATER BROKE"), (T(11), "ON THE CENTER'S SHOES")]), WHITE, 880, 80)
    elif k == 'stop':
        if t < T(13): d = P(img, 'df', 540, 0.6, mouth='o', eyes='wide'); label(d, "DEFENSE: STOPS", WHITE, 960, 84)
        elif t < T(14): d = P(img, 'ref', 540, 0.62, mouth='o', eyes='wide'); label(d, "REFS: STOP", WHITE, 960, 84)
        else: d = P(img, 'jh', 540, 1.4, fb=FB + 600, mouth='flat'); label(d, "HERBERT: STARES AHEAD", WHITE, 1780, 80)
    elif k == 'harb':
        x = 1000 - ((t - T(15)) * 350) % 900; d = P(img, 'hb', x, 0.62, angle=-12, mouth='yell', eyes='wide'); speedlines(d, x + 150, 1400, t)
        label(d, "HARBAUGH. IN KHAKIS.", (195, 170, 120), 960, 84)
    elif k == 'prep':
        kneel = t >= T(17); d = P(img, 'hb', 540, 0.62, fb=FB + (160 if kneel else 0), mouth='yell' if t >= T(18) else 'flat', arm_up=t >= T(18))
        if t >= T(18): board(d, [("TOWELS!", WHITE), ("HOT WATER!", WHITE), ("A BALL BOY!", CG)], y0=860, w=600)
        else: label(d, "SLEEVES: ROLLED" if t < T(17) else "KNEELS IN THE GRASS", WHITE, 960, 80)
    elif k == 'hand':
        d = P(img, 'ce', 330, 0.6, mouth='o', eyes='wide'); d = P(img, 'jh', 760, 0.6, mouth='yell', eyes='angry')
        if t >= T(20):
            for i in range(3): text(d, (330 + (i - 1) * 110, 1250 - i * 30), "CRACK", F(FL, 50), fill=(255, 220, 0), stroke=7)
        label(d, "HOLD MY HAND" if t < T(20) else "3 BROKEN FINGERS", WHITE, 960, 84)
    elif k == 'push':
        d = P(img, 'hb', 760, 0.6, mouth='yell', eyes='angry', headset=True, arm_up=True); d = P(img, 'jh', 330, 0.55, fb=1900, angle=80, mouth='yell', eyes='angry')
        w_ = step(t, [(T(21), "2-MINUTE DRILL"), (T(22), "PUSH!"), (T(23), "PUSH!!"), (T(24), "TIMEOUT!"), (T(25), "PUSH!!!")])
        label(d, w_, CG if 'PUSH' in w_ else WHITE, 960, 110)
    elif k == 'boy':
        d = P(img, 'hb', 540, 0.62, mouth='laugh', eyes='wide'); baby(d, 540, 1450, 1.2)
        label(d, "IT'S A BOY" if t < T(27) else "TINY POWDER BLUE HELMET", (140, 200, 240), 960, 84)
    elif k == 'hold':
        d = P(img, 'hb', 540, 0.62, mouth='yell', eyes='wide', arm_up=True); x, y, S = sp(540, FB, 0.62, 590, 250); baby(d, x, y - 40, 1.0)
        bubble(d, 540, 900, 900, 140, "WHO'S GOT IT BETTER THAN US?!", 50)
    elif k == 'td':
        d = P(img, 'jh', 400, 0.62, mouth='smile', arm_up=True); x, y, S = sp(400, FB, 0.62, 590, 250); ball(img, x + 200 + (t - T(29)) * 200, y - (t - T(29)) * 150, 0.9, 30); d = ImageDraw.Draw(img)
        label(d, "...THEN THROWS A TD", CG, 960, 84)
    elif k == 'outro':
        d = P(img, 'hb', 540, 0.55, mouth='laugh'); baby(d, 540, 1550, 1.0)
        vote(d, "LET HARBAUGH DELIVER YOUR BABY?")
