T = lambda i: SENT[i][0]
NV = (0, 83, 188); SV = (190, 196, 204); BK = (20, 20, 20); CS = (238, 204, 182); CH = (110, 76, 48); WX = (226, 170, 60); VN = (250, 240, 210)
def bp(num, skin, **kw): return dict(player(num, skin, NV, numcol=WHITE, stroke=SV, pants=NV, trim=SV, **kw), bball=True)
CHARS['cf'] = bp('32', CS, hair=CH, style='short', beard='none')
CHARS['eq'] = civ((214, 166, 132), hair=(60, 44, 32), style='balding', beard='mustache', outfit='polo'); CHARS['tm'] = bp('1', (130, 88, 62), hair=(24, 17, 12), beard='full'); CHARS['tm2'] = bp('5', (226, 186, 158), hair=(120, 80, 44), beard='stubble')
CHARS['tr'] = civ((206, 156, 124), hair=(50, 36, 26), style='short', beard='full', outfit='polo'); CHARS['cu'] = civ((232, 196, 170), hair=(150, 96, 50), style='swoop', outfit='shirt'); CHARS['op'] = dict(player('9', (120, 80, 58), (200, 40, 50), numcol=WHITE, stroke=BK, pants=(200, 40, 50), hair=(24, 17, 12)), bball=True)
SCENES = [dict(k='intro', t=0.0, title='EARWAX CANDLES'), dict(k='meet', t=T(1), title='THE TEAM MEETING'), dict(k='stare', t=T(3), title='EVERYBODY STARED'), dict(k='sniff', t=T(4), title='THE SNIFF'), dict(k='more', t=T(5), title='THE NEXT DAY'),
 dict(k='wick', t=T(8), title='THE BUSINESS PLAN'), dict(k='store', t=T(10), title='THE TEAM STORE'), dict(k='smell', t=T(11), title='THE SCENT'), dict(k='sold', t=T(12), title='SOLD OUT'), dict(k='spoon', t=T(13), title='THE HARVEST'),
 dict(k='flav', t=T(16), title='THE FLAVORS'), dict(k='hear', t=T(20), title='SUPER HEARING'), dict(k='steal', t=T(22), title='THE COPYCATS'), dict(k='paid', t=T(24), title='CANDLE MONEY'), dict(k='outro', t=T(25), title='YOU DECIDE')]
CT = court(NV, SV, name='DALLAS'); LR = lockerroom(NV); OF = office_bg()
SH = grad((60, 40, 70), (30, 24, 40)); d_ = ImageDraw.Draw(SH); d_.rectangle((0, 1500, W, H), fill=(90, 60, 40)); [d_.rectangle((60 + i * 330, 1000, 340 + i * 330, 1030), fill=(140, 100, 70)) for i in range(3)]
BG = {s['k']: (OF if s['k'] in ('meet', 'stare', 'sniff', 'wick') else SH if s['k'] in ('store', 'smell', 'sold', 'flav', 'paid') else LR if s['k'] in ('more', 'spoon') else CT) for s in SCENES}
def blob(d, x, y, s=1.0): [d.ellipse((x + a * s - r * s, y + b * s - r * s * .8, x + a * s + r * s, y + b * s + r * s * .8), fill=WX, outline=(150, 100, 30), width=max(2, int(4 * s))) for a, b, r in ((-20, 6, 30), (18, 4, 34), (0, -16, 28))]
def candle(d, x, y, s=1.0, t=0, lab=None, lit=True):
    d.rounded_rectangle((x - 60 * s, y - 150 * s, x + 60 * s, y), int(16 * s), fill=WX, outline=(150, 100, 30), width=max(2, int(5 * s))); d.ellipse((x - 60 * s, y - 166 * s, x + 60 * s, y - 134 * s), fill=(240, 196, 90), outline=(150, 100, 30), width=max(2, int(4 * s)))
    d.line((x, y - 150 * s, x, y - 185 * s), fill=BK, width=max(2, int(5 * s)))
    if lit: f = 1 + .12 * math.sin(t * 12 + x); d.ellipse((x - 16 * s * f, y - 240 * s * f + 10, x + 16 * s * f, y - 186 * s), fill=(255, 190, 40)); d.ellipse((x - 7 * s, y - 220 * s, x + 7 * s, y - 192 * s), fill=(255, 245, 190))
    if lab: d.rectangle((x - 54 * s, y - 100 * s, x + 54 * s, y - 50 * s), fill=VN); text(d, (x, y - 75 * s), lab, F(FA, int(26 * s)), fill=BK, stroke=0)
def CF(img, x, sc=0.6, fb=None, glow=False, **kw):
    fb = FB if fb is None else fb; d = P(img, 'cf', x, sc, fb=fb, **kw); a, b, S = sp(x, fb, sc, 450, 300)
    d.line((a - 40 * S, b + 210 * S, a + 40 * S, b + 210 * S), fill=CH, width=max(3, int(10 * S))); d.ellipse((a - 18 * S, b + 250 * S, a + 18 * S, b + 280 * S), fill=CH)
    if glow: [d.ellipse((a + s_ * 205 * S - 24 * S, b + 40 * S, a + s_ * 205 * S + 24 * S, b + 80 * S), fill=WX) for s_ in (-1, 1)]
    return d
def table(d, y=1560): d.rectangle((300, y, 1060, y + 40), fill=(140, 100, 64), outline=BK, width=6); d.rectangle((340, y + 40, 380, H), fill=(110, 80, 50)); d.rectangle((980, y + 40, 1020, H), fill=(110, 80, 50))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro': d = CF(img, 360, 0.62, mouth='smile', glow=True); candle(d, 820, 1640, 1.6, t); label(d, "EARWAX CANDLES" if t > 2.4 else "COOPER FLAGG", WHITE, 880, 90)
    elif k == 'meet': n = int(t >= T(2)); table(d); d = CF(img, 260, 0.56, mouth='o' if n else 'smile', eyes='side_r', arm_up=bool(n)); blob(d, 640, 1530, 1.5) if n else None; label(d, ["TEAM MEETING", "A GUMBALL OF EARWAX"][n], WHITE, 880, 86)
    elif k == 'stare': table(d); blob(d, 680, 1530, 1.5); [P(img, c, x, 0.42, mouth='o', eyes='wide') for c, x in (('tm', 160), ('tm2', 920))]; d = ImageDraw.Draw(img); label(d, "EVERYBODY STARED", WHITE, 880, 92)
    elif k == 'sniff': n = u > 2.4; d = P(img, 'eq', 380, 0.6, mouth='smile' if n else 'o', eyes='sleep' if n else 'wide'); blob(d, 640, 1260, 1.2); bubble(d, 560, 985, 480, 100, "THAT IS VANILLA", 54) if n else label(d, "HE SMELLED IT", WHITE, 880, 90)
    elif k == 'more':
        n = sum(t >= T(i) for i in (6, 7)); d = CF(img, 300, 0.56, mouth='flat', eyes='side_r')
        for i in range([2, 6, 12][n]): blob(d, 640 + (i % 4) * 100, 1680 - (i // 4) * 70, 1.0)
        label(d, ["THE NEXT DAY", "WAY MORE", "A POUND A WEEK"][n], WHITE, 880, 90)
    elif k == 'wick': n = int(t >= T(9)); d = P(img, 'eq', 280, 0.56, mouth='smug'); table(d); (candle(d, 700, 1560, 1.4, t, lit=False) if n else [blob(d, 640 + i * 90, 1530, 1.2) for i in range(4)]); label(d, ["GOOD BUSINESS", "THEY PUT A WICK IN IT"][n], WHITE, 880, 86)
    elif k == 'store': [candle(d, 200 + i * 330, 1000, .9, t, "COOPER") for i in range(3)]; d.rounded_rectangle((330, 1240, 750, 1420), 20, fill=WHITE, outline=BK, width=8); text(d, (540, 1330), "$50", F(FA, 130), fill=(30, 140, 60), stroke=0); label(d, "TEAM STORE EXCLUSIVE", WHITE, 860, 84)
    elif k == 'smell':
        n = sum(t >= T(11) + a for a in (1.1, 2.2)); d = P(img, 'cu', 300, 0.56, mouth=['smile', 'smile', 'o'][n], eyes='sleep' if n < 2 else 'wide'); candle(d, 780, 1640, 1.5, t)
        label(d, ["VANILLA", "POPCORN", "A LITTLE GYM SOCK"][n], WHITE, 860, 92)
    elif k == 'sold': [d.rectangle((60 + i * 330, 900, 340 + i * 330, 1000), fill=(60, 40, 30)) for i in range(3)]; d.rounded_rectangle((240, 1240, 840, 1420), 20, fill=(210, 40, 50), outline=BK, width=10); text(d, (540, 1330), "SOLD OUT", F(FA, 120), fill=WHITE, stroke=0); counter(d, "IN ONE HOUR", (255, 220, 90), 860, 560)
    elif k == 'spoon':
        n = sum(t >= T(i) for i in (14, 15)); d = CF(img, 330, 0.6, mouth='smile', eyes='side_r'); d = P(img, 'tr', 800, 0.56, mouth='smile', eyes='side_l')
        a, b, S = sp(330, FB, .6, 655, 350); d.line((a + 10, b, a + 220, b + 120), fill=SV, width=12); d.ellipse((a - 10, b - 14, a + 30, b + 14), fill=SV, outline=BK, width=3); blob(d, a + 10, b, .45)
        if n == 2: candle(d, 560, 1820, .8, t)
        label(d, ["DAILY EAR CLEANING", "A TINY SPOON", "ONE SPOON, ONE CANDLE"][n], WHITE, 880, 84)
    elif k == 'flav':
        n = sum(t >= T(i) for i in (17, 18, 19))
        for i, lab in enumerate(("GAME NIGHT", "OVERTIME", "4TH QTR")):
            if n > i: candle(d, 220 + i * 320, 1640, 1.3, t, lab)
        label(d, ["THEY HAVE FLAVORS", "GAME NIGHT", "OVERTIME", "FOURTH QUARTER CLUTCH"][n], WHITE, 880, 84)
    elif k == 'hear':
        n = int(t >= T(21)); d = CF(img, 300, 0.58, mouth='smug', eyes='side_r'); P(img, 'op', 880, 0.4, fb=1600, mouth='o'); d = ImageDraw.Draw(img)
        a, b, S = sp(300, FB, .58, 655, 350); [d.arc((a - r, b - r, a + r, b + r), -40, 40, fill=WHITE, width=8) for r in (40, 70, 100)]
        if n: bubble(d, 830, 1130, 330, 90, "psst", 56)
        label(d, ["HE HEARS EVERYTHING", "WHISPERS FROM HALF COURT"][n], WHITE, 880, 82)
    elif k == 'steal': n = int(t >= T(23)); d = P(img, 'op', 540, 0.62, mouth='o' if not n else 'yell', eyes='wide'); a, b, S = sp(540, FB, .62, 655, 350); blob(d, a + 60, b + 40, .6); (burst(d, 820, 1300, 1.2, "NOPE") if n else None); label(d, ["TRY TO COPY IT", "DOESN'T WORK"][n], WHITE, 880, 90)
    elif k == 'paid': [candle(d, 150 + i * 195, 1700, .9, t + i) for i in range(5)]; counter(d, "ARENA: PAID OFF", (120, 230, 120), 860, 640); d.rounded_rectangle((200, 1020, 880, 1300), 30, fill=(30, 140, 60), outline=BK, width=10); text(d, (540, 1160), "$$$", F(FA, 160), fill=WHITE, stroke=0)
    elif k == 'outro': d = CF(img, 320, 0.54, mouth='smug', glow=True); candle(d, 820, 1700, 1.4, t, "COOPER"); vote2(d, "WOULD YOU LIGHT ONE?", "YES", "NO")
