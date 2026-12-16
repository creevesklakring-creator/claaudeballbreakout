T = lambda i: SENT[i][0]
OR = (251, 79, 20); NV = (0, 34, 68); BK = (20, 20, 20); BN = (236, 196, 170)
CHARS['bn'] = player('10', BN, OR, numcol=WHITE, stroke=NV, pants=WHITE, hair=(150, 112, 66), style='swoop', trim=NV)
CHARS['bs'] = dict(civ(BN, hair=(150, 112, 66), style='swoop', outfit='suit'), tie=(200, 30, 45))
CHARS['sp'] = coach((232, 192, 168), NV, hair=(120, 100, 80), style='short')
CHARS['l1'] = player('72', (120, 80, 56), OR, numcol=WHITE, stroke=NV, pants=WHITE, hair=(22, 16, 12), beard='full', big=True, trim=NV)
CHARS['l2'] = player('65', (228, 186, 160), OR, numcol=WHITE, stroke=NV, pants=WHITE, hair=(110, 70, 40), beard='full', big=True, trim=NV)
CHARS['k1'] = dict(civ((225, 182, 152), hair=(70, 45, 28), style='swoop', outfit='jersey'), shirt=(60, 130, 210), pants=(60, 60, 80), trim=(60, 130, 210))
CHARS['k2'] = dict(civ((150, 102, 72), hair=(24, 18, 14), style='short', outfit='jersey'), shirt=(40, 160, 80), pants=(60, 60, 80), trim=(250, 210, 40))
CHARS['k3'] = dict(civ((238, 204, 172), hair=(18, 16, 18), style='short', outfit='jersey'), shirt=(235, 235, 240), pants=(40, 40, 60), trim=(200, 40, 50), glasses=True)
CHARS['w1'] = civ((214, 164, 128), hair=(40, 28, 20), style='short', beard='stubble', outfit='shirt')
SCENES = [dict(k='intro', t=0.0, title='THE NEW BOSS'), dict(k='kid', t=T(1), title='A BRONCOS WIN'), dict(k='wrong', t=T(2), title='THE SCREEN'), dict(k='smile', t=T(3), title='THE SMILE'),
 dict(k='quit', t=T(4), title='CAREER CHANGE'), dict(k='move', t=T(5), title='THE BIG MOVE'), dict(k='hum', t=T(6), title='THE MEETINGS'), dict(k='work', t=T(7), title='DAY ONE'), dict(k='due', t=T(8), title='THE DEADLINE'),
 dict(k='told', t=T(10), title='SURPRISE'), dict(k='code', t=T(11), title='THE ACCESS CODE'), dict(k='zero', t=T(12), title='THE GRADING'), dict(k='show', t=T(14), title='SHOW YOUR WORK'),
 dict(k='kids', t=T(15), title='WORLDWIDE'), dict(k='night', t=T(16), title='THE NIGHTMARE'), dict(k='sean', t=T(17), title='SEAN PAYTON'), dict(k='buy', t=T(18), title='THE FRONT DOOR'),
 dict(k='fail', t=T(19), title='POP QUIZ'), dict(k='line', t=T(20), title='CHAPTER ONE'), dict(k='outro', t=T(21), title='YOU DECIDE')]
def beach():
    im = grad((90, 175, 235), (215, 235, 245)); d = ImageDraw.Draw(im)
    d.ellipse((800, 740, 930, 870), fill=(255, 235, 120)); d.rectangle((0, 1180, W, 1330), fill=(40, 140, 190))
    for i in range(6): d.line((i * 190, 1210 + (i % 2) * 40, i * 190 + 120, 1210 + (i % 2) * 40), fill=(150, 215, 235), width=7)
    for i, h in enumerate((300, 400, 260, 350)): x = 20 + i * 100; d.rectangle((x, 1190 - h, x + 84, 1190), fill=(240, 238, 230), outline=(150, 150, 150), width=4); [d.rectangle((x + 12 + (j % 2) * 36, 1190 - h + 22 + (j // 2) * 44, x + 34 + (j % 2) * 36, 1190 - h + 46 + (j // 2) * 44), fill=(110, 170, 205)) for j in range(int(h / 44) * 2 - 2)]
    d.rectangle((0, 1330, W, H), fill=(238, 214, 160)); x = 990; d.line((x, 1500, x - 40, 1080), fill=(130, 90, 50), width=30)
    for a in range(6): q = a * 1.047; d.line((x - 40, 1080, x - 40 + math.cos(q) * 150, 1080 + math.sin(q) * 80 + 20), fill=(40, 140, 70), width=26)
    return im
def office():
    im = grad((245, 240, 230), (220, 212, 198)); d = ImageDraw.Draw(im); b = beach().crop((0, 700, W, 1400)).resize((940, 560)); im.paste(b, (70, 760)); d.rectangle((70, 760, 1010, 1320), outline=(90, 70, 50), width=16); d.line((540, 760, 540, 1320), fill=(90, 70, 50), width=12); d.rectangle((0, 1560, W, H), fill=(160, 125, 90)); return im
ST = stadium(OR, NV); OFC = office(); BE = beach(); NT = night_bg(); LR = lockerroom(OR); RM = hotel_bg()
BG = {s['k']: (ST if s['k'] in ('kid', 'quit') else BE if s['k'] in ('intro', 'move', 'sean', 'buy') else NT if s['k'] in ('night',) else LR if s['k'] == 'line' else RM if s['k'] in ('wrong', 'smile', 'told', 'kids') else OFC) for s in SCENES}
def BO(img, x, sc=0.6, suit=True, fb=None, **kw):
    f_ = FB if fb is None else fb; hx, hy, S = sp(x, f_, sc, 450, 330); d = ImageDraw.Draw(img); rr = random.Random(5)
    if not kw.get('headset'):
        for i in range(15):                                  # short brushed-up spiky top, like his headshot
            a = math.radians(218 + i * 7.4); b_ = a + .05; L = (262 + rr.uniform(0, 42)) * S
            d.polygon([(hx + math.cos(a - .1) * 190 * S, hy + math.sin(a - .1) * 190 * S), (hx + math.cos(b_) * L, hy + math.sin(b_) * L), (hx + math.cos(a + .1) * 190 * S, hy + math.sin(a + .1) * 190 * S)], fill=(150, 112, 66), outline=(40, 28, 16))
    return P(img, 'bs' if suit else 'bn', x, sc, fb=fb, **kw)
def laptop(d, x, y, s=1.0, lines=(), col=(250, 250, 252)):
    d.rounded_rectangle((x - 250 * s, y - 330 * s, x + 250 * s, y), int(18 * s), fill=(50, 52, 60), outline=BK, width=6); d.rectangle((x - 228 * s, y - 308 * s, x + 228 * s, y - 22 * s), fill=col)
    d.polygon([(x - 250 * s, y), (x + 250 * s, y), (x + 310 * s, y + 60 * s), (x - 310 * s, y + 60 * s)], fill=(150, 152, 160), outline=BK)
    for i, (s_, c) in enumerate(lines):
        z = int(64 * s)
        while d.textlength(s_, font=F(FA, z)) > 420 * s: z -= 2
        text(d, (x, y - 308 * s + (286 * s) * (i + .5) / len(lines)), s_, F(FA, z), fill=c, stroke=0)
def sign(d, x, y, rows, w=560, col=(190, 25, 40)):
    h = 70 + 74 * len(rows); d.rectangle((x - w / 2, y, x + w / 2, y + h), fill=col, outline=BK, width=8)
    for i, r in enumerate(rows): text(d, (x, y + 72 + i * 74), r, F(FA, 58), fill=WHITE, stroke=0)
def clock(d, x, y, r, hh, mm):
    d.ellipse((x - r, y - r, x + r, y + r), fill=WHITE, outline=BK, width=12)
    for i in range(12): a = i * .5236; d.line((x + math.cos(a) * r * .8, y + math.sin(a) * r * .8, x + math.cos(a) * r * .9, y + math.sin(a) * r * .9), fill=BK, width=7)
    a = (hh % 12 + mm / 60) / 12 * 6.283 - 1.571; b = mm / 60 * 6.283 - 1.571
    d.line((x, y, x + math.cos(a) * r * .48, y + math.sin(a) * r * .48), fill=BK, width=16); d.line((x, y, x + math.cos(b) * r * .74, y + math.sin(b) * r * .74), fill=(200, 30, 40), width=10)
def hummus(d, x, y, s=1.0):
    d.ellipse((x - 130 * s, y - 40 * s, x + 130 * s, y + 50 * s), fill=(90, 130, 180), outline=BK, width=6); d.ellipse((x - 108 * s, y - 36 * s, x + 108 * s, y + 30 * s), fill=(226, 198, 148)); d.arc((x - 60 * s, y - 22 * s, x + 60 * s, y + 18 * s), 20, 330, fill=(196, 160, 60), width=int(9 * s)); d.ellipse((x - 14 * s, y - 12 * s, x + 14 * s, y + 6 * s), fill=(180, 60, 40))
def desk(d, y=1640): d.rectangle((40, y, 1040, y + 70), fill=(120, 80, 48), outline=BK, width=6); d.rectangle((80, y + 70, 1000, H), fill=(100, 66, 40))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        n = t > 3.2; d = BO(img, 330 if n else 540, 0.6, suit=n, mouth='smug' if n else 'smile'); ball(img, 800 if not n else 60, 1560, 1.0 if not n else .01, ang=20); d = ImageDraw.Draw(img)
        if n: laptop(d, 770, 1560, .86, [("QUIZ STARTED", (200, 30, 40)), ("TIME LEFT 0:03", BK)])
        label(d, "HOMEWORK VILLAIN" if n else "BO NIX", WHITE, 880, 86)
    elif k == 'kid': d = BO(img, 310, 0.6, suit=False, mouth='smile'); d = P(img, 'k1', 790, 0.42, mouth='o', eyes='up'); laptop(d, 790, 1640, .5, [("HOMEWORK", BK)]); bubble(d, 760, 1060, 500, 100, "CAN YOU HELP ME?", 48)
    elif k == 'wrong':
        n = t > T(2) + 2.6; laptop(d, 540, 1560, 1.55, [("7 X 8 = 56", BK), ("WRONG", (205, 25, 40))] if not n else [("YOU TYPED: ' 56'", BK), ("ONE EXTRA SPACE", (205, 25, 40))]); label(d, "ONE EXTRA SPACE" if n else "THE RIGHT ANSWER", WHITE, 880, 86)
    elif k == 'smile': z = min(1, (t - T(3)) / 2.2); d = BO(img, 540, 0.62 + .14 * z, suit=False, mouth='smug' if z < .5 else 'laugh', eyes='angry' if z > .5 else 'normal'); label(d, "FIRST SMILE ALL SEASON", WHITE, 860, 80)
    elif k == 'quit':
        n = t > T(4) + 1.7; d = BO(img, 330, 0.6, suit=n, mouth='smug', arm_up=not n)
        if n: sign(d, 750, 1150, ["McGRAW HILL", "NEW BOSS:", "BO NIX"], 500)
        else: ball(img, 760 + (t - T(4)) * 120, 1250 + (t - T(4)) ** 2 * 120, 1.1, ang=t * 200); d = ImageDraw.Draw(img)
        label(d, "HELLO, McGRAW HILL" if n else "GOODBYE, FOOTBALL", WHITE, 880, 84)
    elif k == 'move':
        n = t > T(5) + 2.9
        if not n:
            d.rectangle((0, 700, W, H), fill=(150, 165, 175)); d.rectangle((0, 1560, W, H), fill=(90, 92, 100)); x = 560 + (t - T(5)) * 60
            d.rectangle((x - 230, 1120, x + 230, 1520), fill=(190, 80, 60), outline=BK, width=8); [d.rectangle((x - 190 + (i % 4) * 105, 1210 + (i // 4) * 100, x - 130 + (i % 4) * 105, 1270 + (i // 4) * 100), fill=(200, 225, 240), outline=BK, width=4) for i in range(12)]; text(d, (x, 1162), "HEADQUARTERS", F(FA, 56), fill=WHITE, stroke=3)
            [d.ellipse((x - 200 + i * 130, 1500, x - 130 + i * 130, 1570), fill=BK) for i in range(4)]; speedlines(d, x - 240, 1200, t); label(d, "LEAVING COLUMBUS, OHIO", WHITE, 880, 80)
        else: d = BO(img, 320, 0.6, mouth='smug'); shades(d, 320, FB, .6); sign(d, 760, 1300, ["McGRAW HILL", "TEL AVIV"], 480); label(d, "BEACHFRONT OFFICE", WHITE, 880, 84)
    elif k == 'hum':
        d = P(img, 'w1', 200, 0.5, mouth='smile'); d = P(img, 'k3', 880, 0.01); d = BO(img, 560, 0.56, mouth='laugh'); desk(d); [hummus(d, 190 + i * 235, 1620, .8) for i in range(4)]; label(d, "SO MUCH HUMMUS", WHITE, 880, 86)
    elif k == 'work': d = BO(img, 540, 0.64, mouth='laugh' if int(t * 5) % 2 else 'smug', eyes='angry'); desk(d, 1680); laptop(d, 540, 1690, .7, [("EVIL PLAN", (200, 30, 40)), ("LOADING...", BK)]); label(d, "TIME TO GRADE", WHITE, 860, 86)
    elif k == 'due':
        n = int(t >= T(9)); d = BO(img, 250, 0.5, mouth='smug'); clock(d, 720, 1310, 215, 2 if n else 11, 59); text(d, (720, 1590), "DENVER 2:59 PM" if n else "TEL AVIV 11:59 PM", F(FL, 62), stroke=9); label(d, ["DUE TONIGHT... SORT OF", "STILL IN CLASS"][n], WHITE, 880, 80)
    elif k == 'told': d = P(img, 'k1', 320, 0.54, mouth='yell', eyes='wide'); laptop(d, 750, 1560, .85, [("LATE", (205, 25, 40)), ("-100 POINTS", BK)]); label(d, "NOBODY KNEW", WHITE, 880, 88)
    elif k == 'code':
        n = t > T(11) + 2.4; d = BO(img, 250, 0.5, mouth='smug'); laptop(d, 720, 1560, 1.0, [("CODE EXPIRED", (205, 25, 40)), ("QUESTION 4 OF 50", BK)] if n else [("ACCESS CODE", BK), ("$200", (30, 140, 60))]); label(d, "EXPIRED MID QUIZ" if n else "TWO HUNDRED DOLLARS", WHITE, 880, 84)
    elif k == 'zero':
        n = int(t >= T(13)); laptop(d, 540, 1560, 1.5, [(["denver", "DENVER."][n], BK), ("0 / 100", (205, 25, 40))]); label(d, ["NO CAPITAL LETTER", "ONE EXTRA PERIOD"][n], WHITE, 880, 86)
        if (t - T(12 + n)) > 1.7: burst(d, 830, 1150, 1.3, "ZERO")
    elif k == 'show':
        n = t > T(14) + 2.9; d = BO(img, 270, 0.52, mouth='laugh' if n else 'smug'); d.rectangle((500, 1120, 1000, 1660), fill=(252, 250, 240), outline=BK, width=8); [text(d, (750, 1190 + i * 78), s_, F(FA, 52), fill=BK, stroke=0) for i, s_ in enumerate(("MY WORK", "STEP 1", "STEP 2", "STEP 3", "ANSWER: 56"))]
        if n: d.line((530, 1150, 970, 1630), fill=(215, 25, 40), width=26); d.line((970, 1150, 530, 1630), fill=(215, 25, 40), width=26)
        label(d, "ALSO WRONG" if n else "SHOW YOUR WORK", WHITE, 880, 88)
    elif k == 'kids':
        for i, (c_, n_) in enumerate((('k2', 'BRAZIL'), ('k3', 'JAPAN'), ('k1', 'OHIO'))):
            d = P(img, c_, 190 + i * 350, 0.48, mouth='yell' if int(t * 4 + i) % 2 else 'o', eyes='wide'); text(d, (190 + i * 350, 1110), n_, F(FL, 66), stroke=9)
        label(d, "SAME NIGHTMARE", WHITE, 880, 86)
    elif k == 'night': d = P(img, 'bs', 540, 0.7, fb=1980, mouth='smug', eyes='angry', headset=True); bubble(d, 540, 930, 800, 100, "ONE ATTEMPT REMAINING", 56)
    elif k == 'sean':
        q = min(1, (t - T(17)) / 1.6); d = P(img, 'sp', 780, 0.56, mouth='yell' if q == 1 else 'o'); d = BO(img, 280, 0.56, mouth='smug'); bubble(d, 700, 1010, 600, 100, "PLEASE COME BACK", 54); x = -100 + q * 1300; d.ellipse((x - 130, 760, x + 110, 815), fill=WHITE, outline=BK, width=5); d.polygon([(x - 30, 785), (x - 90, 850), (x + 20, 795)], fill=OR, outline=BK)
    elif k == 'buy':
        d.rectangle((560, 1060, 1010, 1660), fill=(90, 110, 130), outline=BK, width=10); d.rectangle((600, 1110, 970, 1660), fill=(170, 210, 225), outline=BK, width=6); text(d, (785, 1240), "ENTER", F(FA, 80), fill=BK, stroke=0); text(d, (785, 1340), "ACCESS CODE", F(FA, 62), fill=BK, stroke=0); text(d, (785, 1460), "$200", F(FA, 100), fill=(30, 140, 60), stroke=0); d = P(img, 'sp', 290, 0.58, mouth='flat'); label(d, "PAY UP, COACH", WHITE, 880, 86)
    elif k == 'fail':
        d = P(img, 'sp', 290, 0.58, mouth='yell', eyes='wide'); d.rectangle((530, 1150, 1000, 1640), fill=(252, 250, 240), outline=BK, width=8); text(d, (765, 1220), "POP QUIZ", F(FA, 70), fill=BK, stroke=0); text(d, (765, 1300), "SEAN P.", F(FA, 50), fill=(80, 80, 90), stroke=0); text(d, (765, 1470), "F", F(FL, 230), fill=(215, 25, 40), stroke=0); label(d, "HE FAILED", WHITE, 880, 90)
    elif k == 'line':
        d = P(img, 'l1', 280, 0.56, mouth='o', eyes='wide'); d = P(img, 'l2', 800, 0.56, mouth='flat')
        for x in (280, 800): d.polygon([(x - 150, 1500), (x, 1530), (x + 150, 1500), (x + 150, 1660), (x, 1690), (x - 150, 1660)], fill=(190, 25, 40), outline=BK); text(d, (x, 1600), "CHAPTER 1", F(FA, 46), fill=WHITE, stroke=0)
        label(d, "STILL READING", WHITE, 880, 88)
    elif k == 'outro': d = BO(img, 540, 0.58, mouth='smug'); vote2(d, "SURVIVE BO NIX'S HOMEWORK?", "YES", "NO WAY")
