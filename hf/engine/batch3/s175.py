T = lambda i: SENT[i][0]
WB = (29, 66, 138); WG = (255, 199, 44); BK = (20, 20, 20)
SC_ = (190, 140, 100); AY_ = (200, 150, 110); AYH = (28, 20, 16)
CHARS['sc'] = player('30', SC_, WB, numcol=WG, stroke=BK, pants=WB, hair=(20, 15, 10), style='short', beard='stubble', trim=WG)
CHARS['sc']['bball'] = True
CHARS['ay'] = coach(AY_, (210, 60, 120), hair=AYH, style='short', pants=(210, 60, 120))
CHARS['ay2'] = coach(AY_, (245, 245, 245), hair=AYH, style='short', pants=(245, 245, 245))
CHARS['bk'] = civ((235, 200, 175), hair=(150, 100, 50), style='swoop', beard='stubble', outfit='shirt')
CHARS['ff'] = coach((150, 100, 70), (200, 40, 30), hair=(25, 18, 12), style='short', beard='full', pants=(60, 60, 70))
CHARS['hc'] = coach((235, 200, 175), (30, 30, 40), hair=(150, 150, 150), style='short', pants=(30, 30, 40))
CHARS['tm'] = player('', (120, 80, 56), WB, numcol=WG, stroke=BK, pants=WB, hair=(20, 15, 10), style='short', beard='full', trim=WG)
CHARS['tm']['bball'] = True
CHARS['op'] = player('', (238, 205, 180), (40, 40, 40), numcol=WHITE, stroke=BK, pants=(40, 40, 40), hair=(150, 100, 50), style='swoop', beard='stubble', big=True)
CHARS['op']['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='ROM-COM RAGE'), dict(k='movie', t=T(1), title='ONE MOVIE'), dict(k='prem', t=T(3), title='THE PREMIERE'),
 dict(k='skate', t=T(4), title='THE SKATING SCENE'), dict(k='fifty', t=T(5), title='THE NEXT NIGHT'), dict(k='sign2', t=T(6), title='ANOTHER ONE'),
 dict(k='trailer', t=T(8), title='THE TRAILER'), dict(k='deep', t=T(10), title='DEEPER'), dict(k='coach', t=T(13), title='YOU OKAY?'),
 dict(k='posters', t=T(15), title='MORE MOVIES'), dict(k='stare', t=T(19), title='THE STARE'), dict(k='cast', t=T(20), title='CASTING NEWS'),
 dict(k='both', t=T(21), title='MOVIES AND WINS'), dict(k='ring', t=T(22), title='BY JUNE'), dict(k='outro', t=T(23), title='YOU DECIDE')]
CT = court(WB, WG, name='GOLDEN STATE'); LR = lockerroom(WB)
def RED():
    im = grad((30, 20, 40), (60, 20, 40)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(170, 20, 40))
    for i in range(8): d.line((i * 150 + 40, 860, i * 150 + 90, 1550), fill=(255, 230, 150), width=3)
    return im
def SET():
    im = grad((40, 60, 110), (120, 150, 200)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(210, 225, 240))
    for i in range(30): x = (i * 97) % W; y = 880 + (i * 53) % 600; d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=WHITE)
    return im
RC = RED(); ST_ = SET(); PL = grad((40, 40, 45), (70, 70, 75)); ImageDraw.Draw(PL).rectangle((0, 1500, W, H), fill=(60, 60, 62))
BG = {s['k']: (RC if s['k'] in ('prem',) else ST_ if s['k'] in ('movie', 'sign2', 'skate', 'intro', 'posters', 'both') else LR if s['k'] in ('trailer', 'cast', 'coach') else CT) for s in SCENES}
def AY(img, x, sc=0.6, key='ay', **kw):
    d0 = ImageDraw.Draw(img); hx, hy, S = sp(x, FB, sc, 450, 200)
    d0.ellipse((hx - 240 * S, hy - 140 * S, hx + 240 * S, hy + 250 * S), fill=AYH); d0.rounded_rectangle((hx - 240 * S, hy + 40 * S, hx + 240 * S, hy + 520 * S), int(90 * S), fill=AYH)
    d = P(img, key, x, sc, **kw)
    for sx in (-1, 1): d.ellipse((hx + sx * 175 * S - 20 * S, hy + 40 * S, hx + sx * 175 * S + 20 * S, hy + 80 * S), fill=(255, 215, 0))
    return d
def poster(d, x, y, title, col, s=1.0, icon=''):
    d.rectangle((x - 150 * s, y - 210 * s, x + 150 * s, y + 210 * s), fill=col, outline=BK, width=6)
    d.ellipse((x - 90 * s, y - 150 * s, x + 90 * s, y + 30 * s), fill=(255, 200, 210), outline=BK, width=4); text(d, (x, y - 60 * s), icon or "<3", F(FA, int(70 * s)), fill=(220, 30, 60), stroke=0)
    for i, ln in enumerate(title.split('\n')): text(d, (x, y + 90 * s + i * 52 * s), ln, F(FA, int(44 * s)), fill=WHITE, stroke=4)
def twitch(d, x, t):
    hx, hy, S = sp(x, FB, 0.62, 450, 200)
    if int(t * 8) % 2: d.line((hx - 110 * S, hy - 70 * S, hx - 20 * S, hy - 40 * S), fill=BK, width=max(3, int(10 * S)))
    for i in range(3): d.line((hx - 200 * S - i * 18, hy - 60 * S + i * 30, hx - 240 * S - i * 18, hy - 70 * S + i * 30), fill=(255, 80, 80), width=5)
def hoop(d, x=540, y=1000):
    d.rectangle((x - 160, y - 100, x + 160, y + 100), fill=WHITE, outline=BK, width=8); d.ellipse((x - 100, y + 110, x + 100, y + 150), outline=(240, 90, 30), width=12)
def flash(d, t):
    for i in range(5):
        if int(t * 5 + i) % 3 == 0: x = 120 + i * 210; d.ellipse((x - 50, 900, x + 50, 1000), fill=(255, 255, 230)); d.rectangle((x - 40, 1000, x + 40, 1060), fill=BK)
def bb(d, x, y, r=45):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(235, 120, 40), outline=BK, width=5); d.line((x - r, y, x + r, y), fill=BK, width=4); d.line((x, y - r, x, y + r), fill=BK, width=4)
    d.arc((x - r * 1.6, y - r, x - r * 0.2, y + r), -60, 60, fill=BK, width=4); d.arc((x + r * 0.2, y - r, x + r * 1.6, y + r), 120, 240, fill=BK, width=4)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = AY(img, 300, 0.56, mouth='smile'); d = P(img, 'sc', 790, 0.62, mouth='yell', eyes='angry'); bb(d, 990, 1420)
        label(d, "AYESHA'S ROM-COMS. STEPH'S RAGE.", WHITE, 880, 66)
    elif k == 'movie':
        if t < T(2): poster(d, 540, 1350, "A CURRY\nCHRISTMAS", (200, 40, 50), 1.3); label(d, "IT STARTED WITH ONE MOVIE", WHITE, 880, 74)
        else:
            d = AY(img, 330, 0.56, mouth='smile'); d = P(img, 'bk', 780, 0.66, mouth='smile'); hx, hy, S = sp(780, FB, 0.66, 450, 720)
            d.rectangle((hx - 120 * S, hy - 60 * S, hx + 120 * S, hy + 200 * S), fill=WHITE, outline=BK, width=4); text(d, (hx, hy + 60 * S), "BAKERY", F(FA, int(40 * S)), fill=BK, stroke=0)
            label(d, "HER CO-STAR OWNS A BAKERY", WHITE, 880, 76)
    elif k == 'prem':
        flash(d, t); d = AY(img, 330, 0.58, mouth='smile'); d = P(img, 'sc', 760, 0.62, mouth='smile'); label(d, "STEPH SMILES FOR THE CAMERAS", WHITE, 880, 70)
    elif k == 'skate':
        d.rectangle((140, 1020, 940, 1420), fill=BK); d.rectangle((160, 1040, 920, 1400), fill=(200, 225, 245))
        for x, c in ((420, (210, 60, 120)), (660, (170, 200, 235))): d.ellipse((x - 50, 1130, x + 50, 1230), fill=c, outline=BK, width=4); d.rectangle((x - 30, 1230, x + 30, 1360), fill=c, outline=BK, width=3)
        text(d, (540, 1080), "ICE SKATING SCENE", F(FA, 44), fill=BK, stroke=0)
        d = P(img, 'sc', 540, 0.5, fb=1930, mouth='flat'); twitch(d, 540, t) if False else None
        if t > T(4) + 2.5:
            hx, hy, S = sp(540, 1930, 0.5, 450, 200)
            if int(t * 8) % 2: d.line((hx - 110 * S, hy - 70 * S, hx - 20 * S, hy - 40 * S), fill=BK, width=6)
            label(d, "STEPH'S LEFT EYE: TWITCHING", (255, 90, 90), 880, 70)
        else: label(d, "THE ICE SKATING SCENE", WHITE, 880, 78)
    elif k == 'fifty':
        d = P(img, 'sc', 540, 0.64, mouth='yell', eyes='angry', arm_up=True); counter(d, "STEPH: 50 ON THE NUGGETS", WG, 900)
    elif k == 'sign2':
        if t < T(7): d = AY(img, 540, 0.62, mouth='laugh'); d.rectangle((640, 1300, 840, 1460), fill=WHITE, outline=BK, width=4); text(d, (740, 1380), "CONTRACT", F(FA, 34), fill=BK, stroke=0); label(d, "AYESHA SIGNS ANOTHER ONE", WHITE, 880, 76)
        else:
            d = AY(img, 300, 0.56, mouth='smile'); d = P(img, 'ff', 760, 0.66, mouth='smile')
            d.ellipse((880, 1560, 1000, 1660), fill=(200, 150, 90), outline=BK, width=4); d.ellipse((900, 1520, 960, 1580), fill=(200, 150, 90), outline=BK, width=4)
            label(d, "CO-STAR: A FIREFIGHTER WITH A PUPPY", WHITE, 880, 62)
    elif k == 'trailer':
        if t < T(9):
            d = P(img, 'sc', 540, 0.62, mouth='flat', eyes='angry'); d.rounded_rectangle((640, 1250, 860, 1400), 16, fill=BK); d.rectangle((655, 1265, 845, 1385), fill=(200, 40, 50))
            label(d, "HE WATCHED THE TRAILER ONCE", WHITE, 880, 74)
        else:
            img = CT.copy(); d = P(img, 'sc', 540, 0.64, mouth='flat', eyes='angry', arm_up=True); counter(d, "12 THREES. ZERO SMILES.", WG, 900)
    elif k == 'deep':
        n = sum(t >= T(i) for i in (11, 12))
        if n == 2: img = PL.copy(); d = ImageDraw.Draw(img); [d.rectangle((60 + i * 260, 1560, 260 + i * 260, 1640), fill=(120, 120, 130)) for i in range(4)]
        elif n == 1: d.rectangle((300, 860, 780, 1500), fill=(15, 15, 20)); d = ImageDraw.Draw(img)
        d = P(img, 'sc', 540, 0.6, mouth='flat', eyes='angry', arm_up=True); bb(d, 820, 1080)
        label(d, ["FROM THE LOGO", "FROM THE TUNNEL", "FROM THE PARKING LOT"][n], WHITE, 880, 80)
    elif k == 'coach':
        d = P(img, 'hc', 780, 0.58, mouth='o'); d = P(img, 'sc', 320, 0.62, mouth='flat', eyes='angry')
        if t < T(14): bubble(d, 780, 1000, 380, 100, "YOU OKAY?", 54)
        else: bubble(d, 320, 1000, 380, 100, "I AM FINE.", 54); burst(d, 900, 1150, 0.9, "SWISH")
    elif k == 'posters':
        n = sum(t >= T(i) for i in (16, 17, 18))
        if n == 0: d = P(img, 'sc', 540, 0.62, mouth='yell', eyes='angry'); label(d, "EVERY MOVIE MADE IT WORSE", WHITE, 880, 74)
        else:
            ps = [("COWBOY\nCRUSH", (150, 90, 40)), ("THE PRINCE\nAND ME", (120, 60, 160)), ("CAMP\nCRUSH", (40, 140, 80))]
            for i in range(n): poster(d, 210 + i * 330, 1380, ps[i][0], ps[i][1], 0.95)
            label(d, ["A COWBOY ROM-COM", "A ROYAL PRINCE ROM-COM", "A SUMMER CAMP ROM-COM"][n - 1], WHITE, 880, 74)
    elif k == 'stare':
        d = P(img, 'op', 800, 0.58, mouth='o', eyes='wide'); d = P(img, 'sc', 300, 0.62, mouth='flat', eyes='angry'); sweat(d, 800, FB, 0.58, t)
        counter(d, "45 POINTS A NIGHT", WG, 900) if t < T(19) + 2.5 else label(d, "STARING DOWN LEADING MEN", WHITE, 880, 74)
    elif k == 'cast':
        d = P(img, 'tm', 780, 0.58, mouth='laugh'); d = P(img, 'sc', 320, 0.62, mouth='yell', eyes='angry')
        d.rectangle((640, 1480, 880, 1650), fill=WHITE, outline=BK, width=4); text(d, (760, 1530), "CASTING", F(FA, 34), fill=BK, stroke=0); text(d, (760, 1590), "NEWS", F(FA, 34), fill=(200, 30, 40), stroke=0)
        label(d, "TEAMMATES READ THE CASTING NEWS", WHITE, 880, 66)
    elif k == 'both':
        d = AY(img, 300, 0.56, mouth='laugh'); d = P(img, 'sc', 790, 0.6, mouth='smug', eyes='angry'); label(d, "MORE MOVIES. MORE WINS.", WHITE, 880, 78)
    elif k == 'ring':
        if t < T(22) + 2.2: d = P(img, 'sc', 540, 0.64, mouth='laugh', arm_up=True); counter(d, "STEPH: RING NUMBER FIVE", WG, 900)
        else: board(d, [("STEPH: 5 RINGS", WG), ("AYESHA: 5 ROM-COMS", (255, 120, 170))], 1000)
    elif k == 'outro':
        d = AY(img, 300, 0.56, mouth='smile'); d = P(img, 'sc', 790, 0.6, mouth='smug', eyes='angry'); vote2(d, "CAN ANYBODY STOP STEPH?", "YES", "NO")
