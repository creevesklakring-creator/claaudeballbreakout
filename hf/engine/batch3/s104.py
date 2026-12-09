T = lambda i: SENT[i][0]
HB = (3, 32, 47); HR = (167, 25, 48); SKC = (120, 80, 55); ALF = (246, 236, 200)
CHARS['cj'] = player('7', SKC, HB, numcol=WHITE, stroke=HR, pants=WHITE, hair=(20, 15, 10), style='short', beard='stubble', trim=HR)
CHARS['dr'] = coach((95, 62, 44), HB, hair=(55, 50, 45), style='bald', beard='full', pants=(40, 40, 45))
for i, sk in enumerate([(235, 200, 175), (110, 72, 50), (150, 100, 70), (225, 190, 160)]):
    CHARS['hl%d' % i] = player(str(70 + i * 3), sk, HB, numcol=WHITE, stroke=HR, pants=WHITE, big=True, beard='full' if i % 2 else 'stubble', trim=HR)
CHARS['pr'] = player('99', (100, 66, 46), WHITE, numcol=(150, 30, 30), stroke=(150, 30, 30), pants=(150, 30, 30), big=True, beard='stubble', trim=(150, 30, 30))
SCENES = [dict(k='intro', t=0.0, title='THE ALFREDO SWEAT'), dict(k='towel', t=T(1), title='THE DISCOVERY'), dict(k='deal', t=T(7), title='THE DEAL'),
 dict(k='sacks', t=T(9), title='THE PROBLEM'), dict(k='demeco', t=T(11), title='DEMECO RYANS'), dict(k='wk4', t=T(14), title='WEEK 4'),
 dict(k='cups', t=T(17), title='THE REWARD'), dict(k='rush', t=T(19), title='THE LEAGUE'), dict(k='outro', t=T(21), title='YOU DECIDE')]
FIELD = stadium(HB, HR); LOCK = lockerroom((10, 35, 55))
BG = dict(intro=LOCK, towel=LOCK, deal=LOCK, sacks=FIELD, demeco=LOCK, wk4=FIELD, cups=FIELD, rush=FIELD, outro=FIELD)
def sweat(d, cx, fb, sc, t, n=4):
    for i, (px, py) in enumerate([(265, 250), (635, 250), (300, 380), (600, 380)][:n]):
        x, y, S = sp(cx, fb, sc, px, py); drip(d, x, y, t + i * 0.37, ALF, S * 1.3)
def CJ(img, x, sc=0.62, fb=None, t=0, n=4, **kw):
    fb = FB if fb is None else fb; d = P(img, 'cj', x, sc, fb=fb, **kw)
    if not kw.get('angle'): sweat(d, x, fb, sc, t, n)
    return d
def cup(d, x, y, s=1.0, full=True):
    d.polygon([(x - 40 * s, y - 60 * s), (x + 40 * s, y - 60 * s), (x + 30 * s, y + 60 * s), (x - 30 * s, y + 60 * s)], fill=(210, 30, 40), outline=(20, 20, 20))
    if full: d.ellipse((x - 38 * s, y - 70 * s, x + 38 * s, y - 50 * s), fill=ALF, outline=(20, 20, 20), width=2)
def puddle(d, x, y, s=1.0): d.ellipse((x - 160 * s, y - 40 * s, x + 160 * s, y + 40 * s), fill=ALF, outline=(200, 185, 140), width=4)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = CJ(img, 360, 0.64, t=t, mouth='flat', eyes='side_r'); d = P(img, 'hl0', 820, 0.6, mouth='o', eyes='wide', arm_up=True)
        label(d, "CJ SWEATS ALFREDO SAUCE", ALF, 880, 80)
    elif k == 'towel':
        d = CJ(img, 300, 0.6, t=t, mouth='flat', eyes='side_r'); d = P(img, 'hl1', 790, 0.62, mouth='o' if t >= T(3) else 'flat', eyes='wide' if t >= T(3) else 'normal', arm_up=t >= T(2))
        if t >= T(2): x, y, S = sp(790, FB, 0.62, 680, 200); d.rounded_rectangle((x - 50, y - 120, x + 50, y + 20), 12, fill=WHITE, outline=(20, 20, 20), width=4); drip(d, x, y + 20, t, ALF, 1.2)
        label(d, step(t, [(T(1), "TEXANS LOCKER ROOM"), (T(2), "WIPES. LICKS. FREEZES."), (T(3), "FETTUCCINE ALFREDO"), (T(4), "CREAMY."), (T(5), "GARLICKY."), (T(6), "RESTAURANT QUALITY.")]), ALF if t >= T(3) else WHITE, 880, 78)
    elif k == 'deal':
        d = CJ(img, 540, 1.15, fb=FB + 450, t=t, mouth='smug' if t >= T(8) else 'flat')
        bubble(d, 540, 960, 760, 150, "\"NO SACKS, NO SAUCE.\"" if t >= T(8) else "CJ MAKES A DEAL", 56)
    elif k == 'sacks':
        if t < T(10): d = CJ(img, 540, 0.64, t=t, mouth='o', eyes='wide'); counter(d, "SACKS IN A SEASON: 52", (230, 70, 70), 860, 780)
        else:
            puddle(d, 540, 1800, 2.2); P(img, 'cj', 540, 0.5, fb=1830, angle=88, mouth='o', eyes='sleep')
            for i, (key, x) in enumerate([('hl2', 130), ('hl3', 950)]): P(img, key, x, 0.5, fb=1900, angle=35 if i else -35, mouth='o', eyes='sleep')
            d = ImageDraw.Draw(img); label(d, "LINEMEN LICKING THE TURF", ALF, 880, 80)
    elif k == 'demeco':
        for i, x in enumerate((140, 940)): d = P(img, 'hl%d' % i, x, 0.48, fb=1880, mouth='o', eyes='side_r' if i == 0 else 'side_l')
        d = P(img, 'dr', 540, 0.66, mouth='yell' if t >= T(13) else 'flat', eyes='angry')
        bubble(d, 540, 960, 760, 150, step(t, [(T(11), "DEMECO PULLS THEM ASIDE"), (T(12), "\"YOU WANT THE SAUCE?\""), (T(13), "\"EARN THE SAUCE.\"")]), 56)
    elif k == 'wk4':
        for i, (key, x) in enumerate([('hl0', 140), ('hl1', 940)]): P(img, key, x, 0.52, fb=1880, mouth='yell', eyes='angry')
        d = CJ(img, 540, 0.62, t=t, n=2, mouth='smile')
        if t >= T(16): counter(d, "SACKS: 0", (80, 230, 120), 860, 500)
        else: label(d, "NOBODY TOUCHES CJ", WHITE, 880, 84)
    elif k == 'cups':
        if t < T(18):
            d = CJ(img, 330, 0.62, t=t, mouth='smile', arm_up=True); x, y, S = sp(330, FB, 0.62, 680, 200)
            d.line((x, y - 40, x + 140, y + 40), fill=HB, width=50); drip(d, x + 160, y + 60, t, ALF, 1.6)
            for i in range(5): cup(d, 560 + i * 110, 1700, 0.9)
            label(d, "WRUNG INTO 5 RED SOLO CUPS", WHITE, 880, 74)
        else:
            for i, x in enumerate((180, 420, 660, 900)):
                d = P(img, 'hl%d' % i, x, 0.48, fb=1880, mouth='laugh', eyes='sleep', arm_up=True); hx, hy, S = sp(x, 1880, 0.48, 680, 200); cup(d, hx, hy - 30, 0.7)
            label(d, "BEST LINE IN FOOTBALL", (80, 230, 120), 880, 84)
    elif k == 'rush':
        d = CJ(img, 330, 0.62, t=t, mouth='flat', eyes='side_r'); d = P(img, 'pr', 790, 0.62, mouth='smile', eyes='side_l')
        if t >= T(20): bubble(d, 790, 960, 560, 150, "\"CAN I HAVE SOME?\"", 52)
        else: label(d, "PASS RUSHERS DON'T EVEN TRY", WHITE, 880, 72)
    elif k == 'outro':
        d = CJ(img, 420, 0.55, t=t, mouth='smug'); cup(d, 800, 1700, 1.2); vote(d, "BLOCK FOR A CUP OF CJ'S ALFREDO?")
