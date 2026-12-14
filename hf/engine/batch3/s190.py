T = lambda i: SENT[i][0]
GW = (29, 66, 138); GG = (255, 199, 44); BK = (20, 20, 20); CB = (80, 52, 36)
CHARS['cb'] = dict(player('28', CB, GW, numcol=WHITE, stroke=GG, pants=GW, hair=(30, 20, 12), style='short', beard='full', big=True, trim=GG), bball=True)
CHARS['cbr'] = civ(CB, hair=(30, 20, 12), style='short', beard='full', outfit='suit')
CHARS['guru'] = civ((225, 190, 165), hair=(200, 170, 90), style='swoop', outfit='suit')
CHARS['own'] = civ((235, 200, 180), hair=(170, 170, 170), style='balding', outfit='polo')
CHARS['sc'] = dict(player('30', (200, 150, 110), WHITE, numcol=GW, stroke=GG, pants=WHITE, hair=(30, 22, 15), style='short', beard='stubble', trim=GW), bball=True)
CHARS['sk'] = civ((235, 200, 180), hair=(150, 130, 110), style='short', outfit='polo')
SCENES = [dict(k='intro', t=0.0, title='COURSE SELLER'), dict(k='guru', t=T(1), title='THE GURU'), dict(k='fly', t=T(4), title='MIAMI'),
 dict(k='lambo', t=T(5), title='STEP ONE'), dict(k='pent', t=T(7), title='STEP TWO'), dict(k='money', t=T(8), title='STEP THREE'),
 dict(k='dm', t=T(11), title='DM ME COURSE'), dict(k='watch', t=T(13), title='THE WATCH'), dict(k='yacht', t=T(14), title='THE YACHTS'),
 dict(k='team', t=T(17), title='THE WARRIORS'), dict(k='lesson', t=T(20), title='THE COURSE'), dict(k='outro', t=T(22), title='YOU DECIDE')]
def miami_bg():
    im = grad((90, 200, 240), (255, 200, 170)); d = ImageDraw.Draw(im); d.rectangle((0, 1500, W, H), fill=(240, 220, 170))
    for x in (120, 940):
        d.line((x, 1500, x + 30, 1000), fill=(120, 80, 40), width=24)
        for a in range(5): d.ellipse((x + 30 - 120 + a * 40, 960 - (a % 2) * 30, x + 30 - 40 + a * 40, 1020), fill=(40, 150, 60))
    return im
def pent_bg():
    im = grad((230, 235, 245), (250, 250, 252)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(220, 210, 190))
    d.rectangle((80, 700, 1000, 1400), fill=(150, 210, 245), outline=BK, width=6)
    for x in (300, 540, 780): d.line((x, 700, x, 1400), fill=BK, width=6)
    return im
def marina_bg():
    im = grad((90, 190, 240), (180, 225, 250)); d = ImageDraw.Draw(im); d.rectangle((0, 1450, W, H), fill=(30, 110, 170))
    d.polygon([(500, 1300), (1060, 1300), (980, 1460), (560, 1460)], fill=WHITE, outline=BK); d.rectangle((640, 1180, 900, 1300), fill=WHITE, outline=BK, width=5)
    d.rectangle((0, 1700, W, H), fill=(170, 140, 100)); return im
MI = miami_bg(); PN = pent_bg(); MA = marina_bg(); LR = lockerroom(GW); CT = court(GW, GG, name='SAN FRANCISCO')
BG = {s['k']: (CT if s['k'] in ('intro', 'outro') else LR if s['k'] in ('guru', 'team', 'lesson') else PN if s['k'] in ('pent', 'money') else MA if s['k'] == 'yacht' else MI) for s in SCENES}
def CB_(img, key, x, sc=0.62, fb=None, t=0, **kw):
    fb = FB if fb is None else fb; d = P(img, key, x, sc, fb=fb, **kw); dread_hair(d, x, fb, sc, t=t, tip=(225, 185, 110), length=200, n=7, col=(35, 24, 14)); return d
def lambo(d, x, y, s=1.0):
    d.polygon([(x - 260 * s, y), (x - 200 * s, y - 80 * s), (x + 60 * s, y - 110 * s), (x + 260 * s, y - 40 * s), (x + 270 * s, y)], fill=(250, 200, 20), outline=BK)
    for w in (-160, 160): d.ellipse((x + w * s - 50 * s, y - 40 * s, x + w * s + 50 * s, y + 60 * s), fill=BK)
def phone(d, x, y, s=1.0, txt=''):
    d.rounded_rectangle((x - 70 * s, y - 120 * s, x + 70 * s, y + 120 * s), int(16 * s), fill=(30, 30, 35), outline=BK, width=4)
    d.rectangle((x - 58 * s, y - 104 * s, x + 58 * s, y + 100 * s), fill=(240, 245, 250))
    if txt: text(d, (x, y), txt, F(FA, int(34 * s)), fill=(30, 150, 60), stroke=0)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = CB_(img, 'cbr', 540, 0.64, t=t, mouth='smug'); label(d, "CHARLES BASSEY: MILLIONAIRE?", WHITE, 880, 70)
    elif k == 'guru':
        n = sum(t >= T(i) for i in (2, 3)); d = CB_(img, 'cb', 330, 0.58, t=t, mouth='o' if n < 2 else 'smug'); phone(d, 520, 1350, 1.0)
        if n == 0: label(d, "HOW TO GET RICH OFF THE BENCH", WHITE, 880, 64)
        elif n == 1: label(d, "LAMBO. YACHT. GOLD WATCH.", WHITE, 880, 74)
        else: bubble(d, 330, 990, 460, 100, "I COULD DO THAT", 50)
    elif k == 'fly':
        d = CB_(img, 'cbr', 540, 0.62, t=t, mouth='laugh'); label(d, "SO HE FLEW TO MIAMI", WHITE, 880, 80)
    elif k == 'lambo':
        n = int(t >= T(6)); d = CB_(img, 'cbr', 330, 0.56, t=t, mouth='smug'); lambo(d, 760, 1760, 0.9)
        if n == 0: label(d, "A LAMBO FOR ONE HOUR", WHITE, 880, 80)
        else: counter(d, "14 VIDEOS, KEYS BACK", (255, 220, 60), 900)
    elif k == 'pent':
        d = CB_(img, 'cbr', 540, 0.6, t=t, mouth='smile', arm_up=True); bubble(d, 540, 990, 560, 100, "WELCOME TO MY HOME", 48)
    elif k == 'money':
        n = sum(t >= T(i) for i in (9, 10)); d = CB_(img, 'cbr', 330, 0.56, t=t, mouth='smug'); phone(d, 760, 1400, 1.5, "+$84,000")
        label(d, ["SCREENSHOTS OF MONEY", "THE NUMBERS WERE FAKE", "THE CONFIDENCE WAS REAL"][n], WHITE, 880, 72)
    elif k == 'dm':
        d = CB_(img, 'cbr', 540, 0.62, t=t, mouth='yell'); bubble(d, 540, 990, 480, 100, "DM ME 'COURSE'", 56)
    elif k == 'watch':
        d = CB_(img, 'cbr', 540, 0.62, t=t, mouth='smug', arm_up=True); d.ellipse((680, 1100, 760, 1180), fill=(240, 200, 60), outline=BK, width=6)
        label(d, "BACK BY FIVE, PROMISE", WHITE, 880, 80)
    elif k == 'yacht':
        n = sum(t >= T(i) for i in (15, 16)); d = CB_(img, 'cbr', 300, 0.56, fb=1880, t=t, mouth='smile' if n < 2 else 'smug')
        if n >= 1: d = P(img, 'own', 800, 0.5, fb=1880, mouth='o')
        if n == 0: label(d, "SOMEBODY ELSE'S YACHT", WHITE, 880, 76)
        elif n == 1: bubble(d, 800, 990, 440, 100, "WHAT ARE YOU DOING?", 44)
        else: bubble(d, 300, 990, 360, 100, "NETWORKING", 56)
    elif k == 'team':
        n = sum(t >= T(i) for i in (18, 19))
        if n < 2: d = P(img, 'sc', 540, 0.6, mouth='o', eyes='wide'); phone(d, 760, 1350, 1.0, "DM x11" if n else "COURSE?")
        else: d = P(img, 'sk', 540, 0.6, mouth='flat'); phone(d, 760, 1350, 1.0, "FREE TRIAL")
        label(d, ["THE TEAMMATES GET THE DMS", "STEPH GOT ELEVEN", "KERR GOT A FREE TRIAL"][n], WHITE, 880, 70)
    elif k == 'lesson':
        n = int(t >= T(21)); d = CB_(img, 'cb', 330, 0.6, t=t, mouth='smug')
        d.rectangle((580, 1100, 1000, 1500), fill=WHITE, outline=BK, width=6); text(d, (790, 1170), "LESSON 1", F(FA, 48), fill=BK, stroke=0)
        if n: text(d, (790, 1330), "BE TALL", F(FA, 70), fill=(210, 30, 40), stroke=0)
        label(d, ["THE WHOLE COURSE", "BE REALLY TALL"][n], WHITE, 880, 80)
    elif k == 'outro':
        d = CB_(img, 'cbr', 330, 0.58, t=t, mouth='smug'); vote2(d, "WOULD YOU BUY THE COURSE?", "YES", "NO")
