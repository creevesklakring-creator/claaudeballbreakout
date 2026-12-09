T = lambda i: SENT[i][0]
BR = (213, 10, 10); BP = (52, 48, 43); BO = (255, 121, 0); BK = (20, 20, 20)
CHARS['bm'] = player('6', (235, 200, 175), BR, numcol=WHITE, stroke=BP, pants=BP, hair=(105, 70, 40), style='short', beard='full', trim=BP)
CHARS['kg'] = player('1', (92, 62, 44), BR, numcol=WHITE, stroke=BP, pants=BP, hair=(20, 15, 10), style='short', beard='stubble', trim=BP)
CHARS['ol'] = player('75', (225, 190, 165), BR, numcol=WHITE, stroke=BP, pants=BP, hair=(90, 60, 35), style='short', beard='full', big=True, trim=BP)
CHARS['ol2'] = player('64', (110, 72, 50), BR, numcol=WHITE, stroke=BP, pants=BP, hair=(20, 15, 10), style='short', big=True, trim=BP)
CHARS['mm'] = civ((215, 175, 140), hair=(60, 45, 30), style='short', outfit='shirt')
CHARS['nb'] = civ((235, 205, 185), hair=(150, 120, 80), style='balding', outfit='shirt')
SCENES = [dict(k='intro', t=0.0, title='THE COUNTDOWN'), dict(k='loss', t=T(1), title='A ROUGH LOSS'), dict(k='door', t=T(4), title='THE NEXT MORNING'),
 dict(k='call', t=T(9), title='THE PHONE CALL'), dict(k='every', t=T(11), title='EVERY MORNING'), dict(k='sheet', t=T(12), title='THE O LINE'),
 dict(k='mail', t=T(15), title='THE MAILMAN'), dict(k='hotel', t=T(16), title='THE HOTEL'), dict(k='pick', t=T(17), title='THE RULE'),
 dict(k='best', t=T(18), title='THE TURNAROUND'), dict(k='nb', t=T(21), title='THE NEIGHBORS'), dict(k='kg', t=T(22), title='GAINWELL'), dict(k='outro', t=T(23), title='YOU DECIDE')]
FLD = stadium(BR, BP); LR = lockerroom(BR)
def house_bg():
    im = grad((150, 200, 245), (205, 230, 250)); d = ImageDraw.Draw(im); d.rectangle((0, 1500, W, H), fill=(80, 160, 80))
    d.rectangle((120, 950, 960, 1520), fill=(235, 220, 190), outline=BK, width=8); d.polygon([(80, 960), (540, 700), (1000, 960)], fill=(140, 60, 50), outline=BK)
    d.rectangle((440, 1180, 640, 1520), fill=(110, 70, 40), outline=BK, width=6); d.ellipse((600, 1340, 620, 1360), fill=(240, 200, 60))
    for x in (200, 720): d.rectangle((x, 1050, x + 160, 1180), fill=(170, 210, 240), outline=BK, width=6)
    return im
def hotel_bg():
    im = grad((150, 200, 245), (205, 230, 250)); d = ImageDraw.Draw(im); d.rectangle((0, 1500, W, H), fill=(120, 120, 125))
    d.rectangle((160, 960, 920, 1520), fill=(200, 200, 210), outline=BK, width=8); text(d, (540, 1010), "HOTEL", F(FA, 80), fill=BR, stroke=4)
    for r in range(4):
        for c in range(4): d.rectangle((210 + c * 180, 1070 + r * 110, 310 + c * 180, 1140 + r * 110), fill=(170, 210, 240), outline=BK, width=4)
    return im
HB = house_bg(); HT = hotel_bg()
BG = {}
for s in SCENES: BG[s['k']] = {'door': HB, 'every': HB, 'mail': HB, 'nb': HB, 'hotel': HT, 'sheet': LR, 'call': LR}.get(s['k'], FLD)
def KG(img, x, sc=0.6, fb=None, t=0, **kw):
    fb = FB if fb is None else fb; dread_hair(ImageDraw.Draw(img), x, fb, sc, t, length=200, n=11, col=(28, 20, 12)); return P(img, 'kg', x, sc, fb=fb, **kw)
def stink(d, x, y, t):
    for i in range(3):
        xx = x - 50 + i * 50; yy = y - ((t * 80 + i * 30) % 110)
        d.arc((xx - 18, yy - 36, xx + 18, yy + 36), 270, 90, fill=(140, 180, 70), width=7)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    days = max(0, 21 - int((t - T(11)) / 1.5)) if t >= T(11) else 21
    if k == 'intro':
        d = KG(img, 300, 0.58, t=t, mouth='smug'); P(img, 'bm', 780, 0.58, mouth='o', eyes='wide'); d = ImageDraw.Draw(img); box(d, 560, 1700, 0.8, open_=True); turd(d, 560, 1640, 0.7); stink(d, 560, 1560, t)
        label(d, "KENNETH GAINWELL. BAKER MAYFIELD.", WHITE, 880, 62)
    elif k == 'loss':
        if t < T(2) + 2: board(d, [("BUCS LOSE", WHITE), ("3 INTERCEPTIONS", (255, 120, 100))], 960)
        elif t < T(3): d = KG(img, 540, 0.62, t=t, mouth='flat'); label(d, "NOT A WORD", WHITE, 880, 100)
        else: d = KG(img, 540, 0.62, t=t, mouth='smug'); text(d, (540, 1060), "THE PLAN", F(FA, 80), fill=BO, stroke=8)
    elif k == 'door':
        op = t >= T(5); d = P(img, 'bm', 760, 0.5, fb=1880, mouth='o' if t >= T(6) else 'smile', eyes='wide' if t >= T(6) else 'normal'); box(d, 380, 1760, 1.2, open_=op)
        if t >= T(6): turd(d, 380, 1660, 1.1); stink(d, 380, 1520, t)
        if t >= T(8): d.rectangle((200, 1560, 380, 1640), fill=WHITE, outline=BK, width=4); text(d, (290, 1600), "FROM YOUR O LINE", F(FL, 16), fill=BK, stroke=0)
        label(d, ["A BOX AT THE DOOR", "HE OPENS IT", "A TURD.", "FRESH.", "FROM YOUR OFFENSIVE LINE"][min(4, sum(t >= T(i) for i in (5, 6, 7, 8)))], WHITE, 880, 74)
    elif k == 'call':
        d = P(img, 'bm', 300, 0.58, mouth='yell'); KG(img, 780, 0.58, t=t, mouth='smug'); d = ImageDraw.Draw(img)
        for x in (360, 840): d.rounded_rectangle((x, 1170, x + 50, 1260), 10, fill=BK)
        if t >= T(10): bubble(d, 780, 990, 480, 120, "20 MORE DAYS\nTILL CHRISTMAS", 44)
    elif k == 'every':
        for i in range(min(5, 1 + int((t - T(11)) * 2))): box(d, 300 + i * 120, 1700 - (i % 2) * 70, 0.6)
        counter(d, f"DAYS TILL CHRISTMAS: {days}", (255, 120, 100), 1000)
    elif k == 'sheet':
        d.rounded_rectangle((380, 1050, 700, 1450), 12, fill=WHITE, outline=BK, width=6); text(d, (540, 1095), "SIGN UP", F(FA, 44), fill=BR, stroke=0)
        for i in range(5): d.line((410, 1160 + i * 55, 670, 1160 + i * 55), fill=(150, 150, 160), width=4)
        P(img, 'ol', 220, 0.52, fb=1880, mouth='smug'); P(img, 'ol2', 860, 0.52, fb=1880, mouth='laugh'); d = ImageDraw.Draw(img)
        label(d, "EVERY LINEMAN TAKES A TURN" if t < T(14) else "BIGGEST GUY: SATURDAY SHIFT", WHITE, 880, 68)
    elif k == 'mail':
        d = P(img, 'mm', 540, 0.6, mouth='flat'); hx, hy, S = sp(540, FB, 0.6, 450, 470)
        d.rounded_rectangle((hx - 110 * S, hy - 80 * S, hx + 110 * S, hy + 70 * S), int(30 * S), fill=(80, 85, 90), outline=BK, width=5)
        for sx in (-1, 1): d.ellipse((hx + sx * 70 * S - 40 * S, hy - 10 * S, hx + sx * 70 * S + 40 * S, hy + 70 * S), fill=(50, 50, 55), outline=BK, width=4)
        box(d, 820, 1720, 0.6); stink(d, 820, 1640, t); label(d, "THE MAILMAN WEARS A GAS MASK", WHITE, 880, 66)
    elif k == 'hotel':
        d = P(img, 'bm', 380, 0.5, fb=1880, mouth='o', eyes='wide'); box(d, 760, 1790, 0.7); stink(d, 760, 1700, t); label(d, "THE BOXES FOLLOW HIM", WHITE, 880, 80)
    elif k == 'pick':
        d = P(img, 'bm', 540, 0.6, mouth='flat'); sweat(d, 540, FB, 0.6, t); board(d, [("1 MORE PICK", WHITE), ("= 1 MORE BOX", (255, 120, 100))], 900)
    elif k == 'best':
        d = P(img, 'bm', 540, 0.6, mouth='laugh', arm_up=True)
        if t < T(19): label(d, "BEST FOOTBALL OF HIS LIFE", WHITE, 880, 74)
        elif t < T(20): counter(d, "TURNOVERS: 0", BO, 1000)
        else: counter(d, "3 TOUCHDOWNS A GAME", BO, 1000)
    elif k == 'nb':
        d = P(img, 'nb', 540, 0.58, mouth='o'); d.rounded_rectangle((680, 1150, 980, 1300), 12, fill=WHITE, outline=BK, width=5)
        text(d, (830, 1190), "1 STAR", F(FA, 44), fill=(240, 160, 30), stroke=0); text(d, (830, 1250), "SMELLS", F(FA, 34), fill=BK, stroke=0); label(d, "THE NEIGHBORS LEAVE REVIEWS", WHITE, 880, 68)
    elif k == 'kg':
        d = KG(img, 540, 0.62, t=t, mouth='smug'); bubble(d, 540, 990, 520, 120, "THE PLAN\nIS WORKING", 50)
    elif k == 'outro':
        d = P(img, 'bm', 540, 0.6, mouth='o', eyes='wide'); box(d, 860, 1740, 0.7); d.rectangle((815, 1660, 905, 1690), fill=(40, 160, 70)); d.rectangle((845, 1660, 875, 1820), fill=(220, 30, 40))
        vote2(d, "WHAT IS BAKER GETTING UNDER THE TREE?", "COAL", "A BIGGER TURD")
