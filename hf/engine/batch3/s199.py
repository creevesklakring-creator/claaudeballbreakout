T = lambda i: SENT[i][0]
BL = (0, 107, 182); RD = (237, 23, 76); BK = (20, 20, 20); MX = (120, 78, 54); GM = (255, 130, 175); HR = (24, 17, 12)
def bp(num, skin, shirt=BL, **kw): return dict(player(num, skin, shirt, numcol=WHITE, stroke=kw.pop('stroke', RD), pants=shirt, trim=RD, **kw), bball=True)
CHARS['tm'] = bp('0', MX, hair=HR, style='short', beard='stubble')
CHARS['je'] = bp('21', (112, 74, 52), hair=HR, style='short', beard='full', big=True)
CHARS['lj'] = bp('', (134, 88, 62), hair=HR, style='short', beard='full', big=True)
CHARS['ref'] = civ((230, 195, 170), hair=(90, 70, 50), style='short', outfit='ref')
CHARS['fan'] = civ((238, 200, 172), hair=(150, 80, 40), style='none', outfit='shirt'); CHARS['cl'] = civ((200, 150, 118), hair=(60, 45, 34), style='short', beard='mustache', outfit='polo')
SCENES = [dict(k='intro', t=0.0, title='SEAT GUM'), dict(k='bench', t=T(1), title='PHILADELPHIA'), dict(k='pink', t=T(2), title='THE DISCOVERY'), dict(k='look', t=T(4), title='THE DECISION'), dict(k='melon', t=T(5), title='THE FLAVOR'),
 dict(k='pts', t=T(6), title='THAT NIGHT'), dict(k='stop', t=T(7), title='HOOKED'), dict(k='crawl', t=T(8), title='FOUR HOURS EARLY'), dict(k='tell', t=T(9), title='THE EXPERT'), dict(k='bos', t=T(10), title='BOSTON'), dict(k='mia', t=T(11), title='MIAMI'), dict(k='ny', t=T(12), title='NEW YORK'),
 dict(k='emb', t=T(13), title='JOEL EMBIID'), dict(k='leb', t=T(15), title='LEBRON JAMES'), dict(k='bub', t=T(16), title='FAST BREAK'), dict(k='fly', t=T(17), title='LIFTOFF'), dict(k='trav', t=T(18), title='THE CALL'),
 dict(k='clean', t=T(19), title='THE CLEANUP'), dict(k='wink', t=T(20), title='FRONT ROW'), dict(k='thirty', t=T(21), title='HE IS BACK'), dict(k='outro', t=T(22), title='YOU DECIDE')]
CT = court(BL, RD, name='PHILADELPHIA'); LR = lockerroom(BL); BOS = court((0, 122, 51), (190, 160, 90), name='BOSTON'); MIA = court((152, 0, 46), (249, 160, 27), name='MIAMI'); NYC = court((0, 107, 182), (245, 132, 38), name='NEW YORK')
def seats():
    im = grad((50, 52, 66), (32, 33, 44)); d = ImageDraw.Draw(im)
    for r_ in range(4):
        y = 850 + r_ * 200; [d.rounded_rectangle((10 + i * 180, y, 165 + i * 180, y + 150), 24, fill=(30, 90, 160), outline=BK, width=6) for i in range(6)]; d.rectangle((0, y + 150, W, y + 182), fill=(90, 92, 104))
    d.rectangle((0, 1640, W, H), fill=(74, 74, 84)); return im
SE = seats()
BG = {s['k']: (SE if s['k'] in ('crawl', 'stop', 'clean', 'tell', 'wink', 'intro') else LR if s['k'] in ('leb', 'emb') else BOS if s['k'] == 'bos' else MIA if s['k'] == 'mia' else NYC if s['k'] == 'ny' else CT) for s in SCENES}
def bb(d, x, y, r=48):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(225, 120, 45), outline=BK, width=max(2, r // 9)); d.line((x - r, y, x + r, y), fill=BK, width=max(2, r // 14)); d.line((x, y - r, x, y + r), fill=BK, width=max(2, r // 14))
def hoop(d, x, y, s=1.0):
    d.rounded_rectangle((x - 170 * s, y - 230 * s, x + 170 * s, y), 12, fill=(235, 240, 245), outline=BK, width=7); d.rectangle((x - 65 * s, y - 130 * s, x + 65 * s, y - 25 * s), outline=(210, 40, 40), width=8); d.ellipse((x - 80 * s, y - 12 * s, x + 80 * s, y + 26 * s), outline=(240, 90, 30), width=12)
    for i in range(6): d.line((x - 70 * s + i * 28 * s, y + 22 * s, x - 42 * s + i * 17 * s, y + 120 * s), fill=WHITE, width=5)
def gum(d, x, y, s=1.0, col=GM, strings=True):
    for a, b, r in ((-34, 4, 34), (30, 0, 38), (0, -18, 34), (4, 18, 36)): d.ellipse((x + (a - r) * s, y + (b - r * .8) * s, x + (a + r) * s, y + (b + r * .8) * s), fill=tuple(int(c * .62) for c in col))
    for a, b, r in ((-34, 2, 28), (30, -2, 32), (0, -20, 28), (4, 14, 30)): d.ellipse((x + (a - r) * s, y + (b - r * .8) * s, x + (a + r) * s, y + (b + r * .8) * s), fill=col)
    for a in (-24, 0, 24): d.arc((x + (a - 16) * s, y - 14 * s, x + (a + 16) * s, y + 20 * s), 200, 340, fill=tuple(int(c * .7) for c in col), width=max(2, int(5 * s)))
    d.ellipse((x - 40 * s, y - 22 * s, x - 22 * s, y - 10 * s), fill=WHITE)
def TM(img, x, sc=0.6, fb=None, angle=0, **kw):
    fb = FB if fb is None else fb; d = P(img, 'tm', x, sc, fb=fb, angle=angle, **kw)
    if not angle:
        a, b, S = sp(x, fb, sc, 450, 160)
        for i in range(-3, 4): d.line([(a + i * 46 * S, b + 46 * S + abs(i) * 14 * S), (a + i * 36 * S, b - 16 * S + abs(i) * 14 * S)], fill=(80, 56, 40), width=max(2, int(7 * S)))
        for s_ in (-1, 1):
            for j in (0, 1): xx = a + s_ * (188 + j * 24) * S; d.line((xx, b + 190 * S, xx + s_ * 4 * S, b + 400 * S), fill=HR, width=max(4, int(19 * S)))
        a, b, S = sp(x, fb, sc, 450, 514); d.ellipse((a - 36 * S, b - 18 * S, a + 36 * S, b + 24 * S), fill=HR)
    return d
def JE(img, x, sc=0.6, **kw): d = P(img, 'je', x, sc, **kw); twists_top(d, x, FB, sc, col=(34, 25, 18), n=15); return d
def LJ(img, x, sc=0.6, **kw): return P(img, 'lj', x, sc, **kw)
def chair(d, x, y, s=1.0, g=True, n=3):
    d.rounded_rectangle((x - 230 * s, y - 60 * s, x + 230 * s, y), int(20 * s), fill=(45, 110, 190), outline=BK, width=7); [d.rectangle((x + k * 190 * s - 14 * s, y, x + k * 190 * s + 14 * s, y + 330 * s), fill=(130, 132, 142), outline=BK, width=4) for k in (-1, 1)]
    if g: [gum(d, x + (i - (n - 1) / 2) * 120 * s, y + 24 * s, .8 * s, [GM, (130, 220, 160), (250, 220, 110)][i % 3]) for i in range(n)]
def bubbleg(d, x, y, r): d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 165, 200), outline=(200, 80, 125), width=7); d.ellipse((x - r * .6, y - r * .65, x - r * .2, y - r * .3), fill=WHITE)
def chew(t): return 'smile' if int(t * 5) % 2 else 'o'
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro': d = TM(img, 330, 0.62, mouth=chew(t)); bb(d, 130, 1760, 60); chair(d, 800, 1290, .85); label(d, "EATING SEAT GUM" if t > 2.4 else "TYRESE MAXEY", WHITE, 880, 88)
    elif k == 'bench': n = t > T(1) + 3.2; d = TM(img, 330, 0.6, mouth='o' if n else 'flat', eyes='wide' if n else 'normal'); chair(d, 800, 1330, .85, n=1); label(d, "SOMETHING SOFT" if n else "ON THE BENCH", WHITE, 880, 88)
    elif k == 'pink':
        n = int(t >= T(3)); gum(d, 540, 1400, 4.6)
        if n: [d.line([(x + math.sin(j * .9 + t * 4) * 16, 1170 - j * 22) for j in range(8)], fill=(255, 235, 240), width=10) for x in (400, 540, 680)]
        label(d, ["IT WAS PINK", "STILL WARM"][n], WHITE, 880, 94)
    elif k == 'look':
        n = sum(t > T(4) + a for a in (1.0, 2.0)); d = TM(img, 540, 0.66, eyes=['side_l', 'side_r', 'sleep'][n], mouth=['flat', 'flat', 'laugh'][n]); a, b, S = mouthpt(540, FB, .66)
        if n == 2: q = min(1, (t - T(4) - 2.0) / .8); gum(d, 900 - q * 360, 1500 + (b - 1500) * q, .8)
        label(d, ["LEFT", "RIGHT", "DOWN THE HATCH"][n], WHITE, 880, 92)
    elif k == 'melon': d = TM(img, 340, 0.6, mouth='laugh'); d.pieslice((600, 1150, 1010, 1560), 0, 180, fill=(40, 150, 70), outline=BK, width=8); d.pieslice((636, 1186, 974, 1524), 0, 180, fill=(240, 70, 90)); [d.ellipse((680 + i * 58, 1390 + (i % 2) * 40, 696 + i * 58, 1416 + (i % 2) * 40), fill=BK) for i in range(5)]; label(d, "WATERMELON", (255, 130, 150), 880, 96)
    elif k == 'pts': d = TM(img, 540, 0.6, mouth='laugh', arm_up=True); bb(d, 800, 1120 + 20 * math.sin(t * 6), 56); counter(d, "41 POINTS", (120, 230, 120), 840)
    elif k == 'stop': d = TM(img, 540, 0.68, mouth=chew(t), eyes='wide'); [gum(d, 110 + (i % 2) * 850, 1180 + (i // 2) * 170 + 12 * math.sin(t * 4 + i), .9, [GM, (130, 220, 160), (250, 220, 110), (150, 190, 250)][i % 4]) for i in range(8)]; label(d, "HE COULD NOT STOP", WHITE, 880, 88)
    elif k == 'crawl':
        n = t > T(8) + 4.1; chair(d, 760, 1270, .95); x = 300 + (t - T(8)) * 12; d = P(img, 'tm', x, 0.5, fb=1860, angle=-62, mouth='laugh', eyes='up')
        if not n: d.polygon([(560, 1560), (640, 1300), (930, 1300)], fill=(255, 245, 170)); chair(d, 760, 1270, .95); d.rounded_rectangle((500, 1545, 580, 1590), 10, fill=(60, 60, 70), outline=BK, width=5)
        else: d.rounded_rectangle((560, 1360, 720, 1392), 14, fill=(215, 218, 226), outline=BK, width=5); d.rounded_rectangle((470, 1356, 565, 1396), 10, fill=(120, 70, 40), outline=BK, width=5)
        label(d, "AND A BUTTER KNIFE" if n else "FLASHLIGHT ON", WHITE, 860, 84)
    elif k == 'tell':
        n = sum(t > T(9) + a for a in (1.2, 2.5)); d = TM(img, 280, 0.56, mouth='smug', eyes='sleep'); d.rounded_rectangle((510, 1130, 1010, 1640), 20, fill=WHITE, outline=BK, width=8); gum(d, 760, 1230, 1.1)
        for i, s_ in enumerate(("FLAVOR: GRAPE", "YEAR: 2011", "DINNER: NACHOS")):
            if n >= i: text(d, (760, 1370 + i * 95), s_, F(FA, 58), fill=BK, stroke=0)
        label(d, "GUM EXPERT", WHITE, 880, 92)
    elif k == 'bos': d = TM(img, 360, 0.6, mouth='smile'); gum(d, 780, 1400, 2.2, (140, 230, 190)); label(d, "MINTY", (150, 240, 200), 880, 100)
    elif k == 'mia': d = TM(img, 360, 0.6, mouth='flat', eyes='wide'); d.rounded_rectangle((680, 1190, 900, 1600), 34, fill=(255, 200, 60), outline=BK, width=8); d.rectangle((735, 1130, 845, 1195), fill=(240, 120, 40), outline=BK, width=7); text(d, (790, 1360), "SPF", F(FA, 84), stroke=6); text(d, (790, 1460), "50", F(FA, 110), stroke=6); label(d, "SUNSCREEN", (255, 220, 110), 880, 96)
    elif k == 'ny':
        n = t > T(12) + 2.6; d = TM(img, 340, 0.6, mouth='yell' if n else 'o'); gum(d, 790, 1420, 1.7, (190, 170, 165)); text(d, (790, 1240), "1994", F(FL, 130), stroke=10)
        if n: tears(d, 340, FB, .6, t)
        label(d, "HE CRIED" if n else "A VINTAGE PIECE", WHITE, 880, 90)
    elif k == 'emb':
        n = int(t >= T(14)); d = JE(img, 300, 0.6, mouth='o' if n else 'flat', eyes='side_r'); d = TM(img, 800, 0.54, mouth='smile', eyes='side_l'); bubble(d, 330 if not n else 760, 985, 480, 100, ["PLEASE STOP", "WANT SOME?"][n], 58)
        if n: gum(d, 560, 1560, 1.0)
    elif k == 'leb':
        q = min(1, (t - T(15)) / 2.6); d.rectangle((760, 900, 1040, 1660), fill=(95, 70, 50), outline=BK, width=10); d.rectangle((790, 930, 1010, 1660), fill=(20, 20, 26)); x = 260 + q * 260; d = LJ(img, x, 0.56, mouth='flat', eyes='side_r'); d.rectangle((x + 110, 1230, x + 320, 1700), fill=BL, outline=BK, width=8); [d.line((x + 150, 1290 + i * 26, x + 280, 1290 + i * 26), fill=BK, width=6) for i in range(4)]; label(d, "MOVING OUT", WHITE, 860, 92)
    elif k == 'bub': q = (t - T(16)) / 3; d = TM(img, 440, 0.6, mouth='o', fb=FB - abs(math.sin(t * 8)) * 26); bb(d, 200, 1640 + 90 * abs(math.sin(t * 8)), 54); a, b, S = sp(440, FB - abs(math.sin(t * 8)) * 26, .6, 450, 470); bubbleg(d, a, b, 40 + min(1, q) * 90); speedlines(d, 180, 1250, t); label(d, "BUBBLE ON THE BREAK", WHITE, 860, 82)
    elif k == 'fly': q = min(1, (t - T(17)) / 4.2); hoop(d, 830, 1080, .85); x = 260 + q * 330; f = 1850 - q * 190; d = TM(img, x, 0.42, fb=f, mouth='o', eyes='wide'); a, b, S = sp(x, f, .42, 450, 470); d.line((a, b, a, b - 150), fill=GM, width=14); bubbleg(d, a, b - 290, 170); bb(d, x + 110, f - 190, 40); label(d, "FLOATING TO THE RIM", WHITE, 800, 78)
    elif k == 'trav': z = int(t * 6) % 2; d = P(img, 'ref', 540, 0.64, mouth='yell', arm_up=bool(z)); burst(d, 850, 1280, 1.5, "TRAVEL"); label(d, "TRAVELING", WHITE, 880, 94)
    elif k == 'clean':
        n = t > T(19) + 2.5
        if not n: d = P(img, 'cl', 320, 0.58, mouth='smile'); chair(d, 780, 1300, .9, g=False); d.rectangle((690 + 60 * math.sin(t * 8), 1310, 800 + 60 * math.sin(t * 8), 1370), fill=(250, 230, 90), outline=BK, width=5); label(d, "SCRAPED CLEAN", WHITE, 880, 90)
        else: d = TM(img, 540, 0.62, mouth='flat'); sweat(d, 540, FB, .62, t); counter(d, "0 POINTS, 3 QUARTERS", (255, 110, 110), 850, 800)
    elif k == 'wink':
        n = sum(t > T(20) + a for a in (2.1, 3.6)); d = P(img, 'fan', 320, 0.58, mouth='smile'); a, b, S = sp(320, FB, .58, 450, 330)
        for s_ in (-1, 1): d.rounded_rectangle((a + s_ * 205 * S - 46 * S, b - 130 * S, a + s_ * 205 * S + 46 * S, b + 330 * S), int(44 * S), fill=(150, 80, 40), outline=BK, width=4)
        d.chord((a - 222 * S, b - 235 * S, a + 222 * S, b + 60 * S), 180, 360, fill=(150, 80, 40), outline=BK, width=4)
        if n == 2: x, y = a + 80 * S, b + 12 * S; d.rectangle((x - 54 * S, y - 50 * S, x + 54 * S, y + 54 * S), fill=(238, 200, 172)); d.arc((x - 44 * S, y - 20 * S, x + 44 * S, y + 36 * S), 200, 340, fill=BK, width=max(3, int(14 * S)))
        chair(d, 800, 1330, .8, g=n >= 1, n=1)
        if n == 0: gum(d, 560, 1520, 1.0)
        label(d, ["HER OWN GUM", "UNDER THE CHAIR", "WINK"][n], WHITE, 880, 90)
    elif k == 'thirty': d = TM(img, 540, 0.62, mouth='laugh', arm_up=True); counter(d, "30 POINTS", (120, 230, 120), 840)
    elif k == 'outro': d = TM(img, 540, 0.56, mouth=chew(t)); vote2(d, "GROSSEST PLAYER IN THE NBA?", "YES", "NOT EVEN CLOSE")
