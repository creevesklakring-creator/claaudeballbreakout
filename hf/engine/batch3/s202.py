T = lambda i: SENT[i][0]
BL = (29, 66, 138); YL = (255, 199, 44); BK = (20, 20, 20); YS = (196, 142, 104); SS = (206, 156, 118); HR = (24, 17, 12); GR = (150, 190, 80)
def bp(num, skin, **kw): return dict(player(num, skin, BL, numcol=WHITE, stroke=YL, pants=BL, trim=YL, **kw), bball=True)
CHARS['yl'] = bp('1', YS, hair=HR, style='short', beard='none')
CHARS['sc'] = bp('30', SS, hair=HR, style='short', beard='full')
CHARS['sk'] = civ((236, 200, 176), hair=(196, 184, 160), style='short', beard='stubble', outfit='polo')
CHARS['rf'] = civ((224, 178, 146), hair=(92, 54, 34), style='short', outfit='ref')
CHARS['lw'] = dict(civ((226, 186, 160), hair=(120, 120, 124), style='short', outfit='suit'), glasses=True); CHARS['lw2'] = civ((120, 80, 58), hair=HR, style='short', outfit='suit')
CHARS['bg'] = civ((214, 164, 130), hair=(60, 44, 32), style='balding', beard='mustache', outfit='shirt'); CHARS['g1'] = civ((232, 196, 170), hair=(150, 90, 50), style='swoop', outfit='shirt'); CHARS['g2'] = civ((116, 78, 56), hair=HR, style='short', beard='full', outfit='polo')
SCENES = [dict(k='intro', t=0.0, title='THE SUSPENSION'), dict(k='acc', t=T(1), title='THE ACCIDENT'), dict(k='still', t=T(3), title='THE REF'), dict(k='call', t=T(4), title='THE CALL'), dict(k='joy', t=T(5), title='PURE JOY'), dict(k='again', t=T(6), title='THE NEXT GAME'),
 dict(k='chili', t=T(8), title='HALFTIME'), dict(k='bean', t=T(9), title='THE SUPPLIER'), dict(k='kerr', t=T(10), title='STEVE KERR'), dict(k='steph', t=T(11), title='STEPH CURRY'), dict(k='gear', t=T(12), title='SHE CAME PREPARED'),
 dict(k='nine', t=T(16), title='THE PAPERWORK'), dict(k='hear', t=T(17), title='THE HEARING'), dict(k='law', t=T(19), title='THE AUDIO'), dict(k='ten', t=T(20), title='THE RULING'), dict(k='grp', t=T(21), title='SUPPORT GROUP'), dict(k='quit', t=T(23), title='A CHANGED MAN'),
 dict(k='back', t=T(24), title='FIRST NIGHT BACK'), dict(k='rev', t=T(26), title='THE REVENGE'), dict(k='now', t=T(27), title='NO CALL'), dict(k='outro', t=T(28), title='YOU DECIDE')]
CT = court(BL, YL, name='GOLDEN STATE'); LR = lockerroom(BL); OF = office_bg(); RM = hotel_bg()
d_ = ImageDraw.Draw(RM); d_.rectangle((640, 900, 1000, 1400), fill=(160, 210, 245), outline=(240, 236, 225), width=22); d_.line((820, 900, 820, 1400), fill=(240, 236, 225), width=12)
BG = {s['k']: (LR if s['k'] in ('chili', 'quit') else OF if s['k'] in ('nine', 'hear', 'law', 'ten') else RM if s['k'] == 'grp' else CT) for s in SCENES}
def bb(d, x, y, r=48): d.ellipse((x - r, y - r, x + r, y + r), fill=(225, 120, 45), outline=BK, width=max(2, r // 9)); d.line((x - r, y, x + r, y), fill=BK, width=max(2, r // 14)); d.line((x, y - r, x, y + r), fill=BK, width=max(2, r // 14))
def cloud(d, x, y, s=1.0, t=0, col=GR):
    for a, b, r in ((-70, 10, 52), (0, -22, 66), (70, 6, 54), (-20, 34, 50), (40, 36, 46)): q = r + 5 * math.sin(t * 5 + a); d.ellipse((x + (a - q) * s, y + (b - q) * s, x + (a + q) * s, y + (b + q) * s), fill=col)
    for i in (-1, 0, 1): d.arc((x + (i * 56 - 22) * s, y - 26 * s, x + (i * 56 + 22) * s, y + 22 * s), 200, 400, fill=tuple(int(c * .7) for c in col), width=max(3, int(8 * s)))
def YL_(img, x, sc=0.6, fb=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'yl', x, sc, fb=fb, **kw); hx, hy, S = sp(x, fb, sc, 450, 330)
    for r_, n in ((196, 13), (228, 15), (256, 13)):
        for i in range(n): a = math.radians(196 + i * (148 / (n - 1)) + (r_ % 7)); X, Y = hx + math.cos(a) * r_ * S, hy + math.sin(a) * r_ * S; e = a + math.sin(i * 2.3 + r_) * .5; d.line((X, Y, X + math.cos(e) * 46 * S, Y + math.sin(e) * 46 * S), fill=HR, width=max(5, int(30 * S))); d.ellipse((X - 15 * S, Y - 15 * S, X + 15 * S, Y + 15 * S), fill=HR)
    a, b, S = sp(x, fb, sc, 450, 520); d.ellipse((a - 40 * S, b - 16 * S, a + 40 * S, b + 26 * S), fill=HR); return d
def RF(img, x, sc=0.6, fb=None, pin=False, gog=False, fan=False, t=0, **kw):
    fb = FB if fb is None else fb; hx, hy, S = sp(x, fb, sc, 450, 330); d = ImageDraw.Draw(img); d.ellipse((hx + 120 * S, hy - 190 * S, hx + 330 * S, hy + 10 * S), fill=(92, 54, 34), outline=BK, width=5); d.polygon([(hx + 215 * S, hy - 60 * S), (hx + 320 * S, hy - 40 * S), (hx + 290 * S, hy + 190 * S)], fill=(92, 54, 34), outline=BK)
    d = P(img, 'rf', x, sc, fb=fb, **kw); a, b, _ = sp(x, fb, sc, 450, 590); d.line((a - 60 * S, b - 30 * S, a, b + 80 * S, a + 60 * S, b - 30 * S), fill=(220, 40, 50), width=max(3, int(8 * S))); d.ellipse((a - 22 * S, b + 70 * S, a + 22 * S, b + 108 * S), fill=(190, 194, 204), outline=BK, width=4)
    if gog:
        for s_ in (-1, 1): d.rounded_rectangle((hx + s_ * 84 * S - 78 * S, hy - 46 * S, hx + s_ * 84 * S + 78 * S, hy + 72 * S), int(34 * S), outline=(30, 120, 220), width=max(6, int(18 * S)))
        d.line((hx - 205 * S, hy + 8 * S, hx - 160 * S, hy + 8 * S), fill=(30, 120, 220), width=9); d.line((hx + 160 * S, hy + 8 * S, hx + 205 * S, hy + 8 * S), fill=(30, 120, 220), width=9)
    if pin: d.rectangle((hx - 15 * S, hy + 34 * S, hx - 2 * S, hy + 122 * S), fill=(215, 165, 100), outline=BK, width=3); d.rectangle((hx + 2 * S, hy + 34 * S, hx + 15 * S, hy + 122 * S), fill=(215, 165, 100), outline=BK, width=3); d.line((hx - 18 * S, hy + 70 * S, hx + 18 * S, hy + 70 * S), fill=(120, 124, 134), width=5)
    if fan:
        X, Y, _ = sp(x, fb, sc, 270, 850); d.rectangle((X - 10, Y, X + 10, Y + 80), fill=(240, 240, 245), outline=BK, width=3); d.ellipse((X - 62, Y - 120, X + 62, Y + 4), fill=(225, 235, 245), outline=BK, width=6); [d.line((X, Y - 58, X + math.cos(t * 18 + q) * 50, Y - 58 + math.sin(t * 18 + q) * 50), fill=(60, 120, 200), width=15) for q in (0, 2.09, 4.19)]
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        n = t > 2.6; d = YL_(img, 330, 0.62, mouth='laugh' if n else 'smile'); d = RF(img, 830, 0.54, mouth='flat', eyes='side_l'); bb(d, 110, 1770, 56)
        if n: cloud(d, 560, 1640, 1.0, t)
        label(d, "SUSPENDED FOR FARTING" if n else "YAXEL LENDEBORG", WHITE, 860, 84)
    elif k == 'acc':
        n = t > T(2) + 2.0; j = 0 if n else 120 * max(0, 1 - (t - T(1)) / 2.6); d = YL_(img, 360, 0.6, fb=FB - j, mouth='o' if n else 'yell', eyes='wide' if n else 'up', arm_up=not n); d = RF(img, 830, 0.54, mouth='flat'); bb(d, 520 if not n else 110, 1000 if not n else 1770, 56)
        if n: cloud(d, 600, 1620, .9, t); burst(d, 560, 1330, 1.35, "PFFT")
        label(d, "RIGHT NEXT TO HER" if n else "THE REBOUND", WHITE, 860, 86)
    elif k == 'still': d = RF(img, 540, 0.74, mouth='flat'); cloud(d, 180, 1600, 1.0, t); cloud(d, 900, 1660, .9, t + 1); label(d, "DID NOT BLINK", WHITE, 860, 92)
    elif k == 'call':
        n = t > T(4) + 1.5; d = RF(img, 540, 0.62, mouth='o' if not n else 'yell', eyes='normal')
        if not n: burst(d, 820, 1250, 1.5, "TWEET")
        else: a, b, S = sp(540, FB, .62, 450, 720); d.rectangle((a - 140, b - 22, a + 140, b + 22), fill=CHARS['rf']['skin'], outline=BK, width=6); d.rectangle((a - 22, b, a + 22, b + 170), fill=CHARS['rf']['skin'], outline=BK, width=6); bubble(d, 540, 985, 900, 100, "UNSPORTSMANLIKE GAS", 60)
    elif k == 'joy': d = YL_(img, 540, 0.7, mouth='laugh', arm_up=u > 2, eyes='up' if u > 2 else 'normal'); [d.line((540 + math.cos(q + t) * 420, 1330 + math.sin(q + t) * 420, 540 + math.cos(q + t) * 500, 1330 + math.sin(q + t) * 500), fill=(255, 225, 90), width=14) for q in (i * .628 for i in range(10))]; label(d, "PURE JOY" if u > 2.4 else "THE ARENA LOST IT", (255, 225, 90) if u > 2.4 else WHITE, 850, 92)
    elif k == 'again':
        n = int(t >= T(7)); x = 300 if not n else 780; d = RF(img, 1080 - x - 20, 0.54, mouth='flat'); d = YL_(img, x, 0.58, mouth='laugh', eyes='side_r' if not n else 'side_l'); cloud(d, 540, 1640, .95 + .15 * n, t); label(d, ["DID IT AGAIN", "AND AGAIN"][n], WHITE, 860, 92)
    elif k == 'chili': d = YL_(img, 330, 0.6, mouth='laugh' if int(t * 5) % 2 else 'o'); d.polygon([(600, 1480), (1020, 1480), (950, 1680), (670, 1680)], fill=(40, 90, 180), outline=BK); d.ellipse((600, 1420, 1020, 1540), fill=(150, 50, 25), outline=BK, width=8); [d.ellipse((650 + i * 56, 1450 + (i % 2) * 34, 690 + i * 56, 1476 + (i % 2) * 34), fill=(95, 30, 22)) for i in range(6)]; stink(d, 810, 1400, t, (240, 240, 245)); label(d, "CHILI AT HALFTIME", WHITE, 860, 86)
    elif k == 'bean': d = P(img, 'bg', 800, 0.56, mouth='smug', eyes='side_l'); d = YL_(img, 260, 0.56, mouth='smile', eyes='side_r'); d.rounded_rectangle((440, 1400, 640, 1680), 40, fill=(200, 160, 100), outline=BK, width=8); text(d, (540, 1530), "BEANS", F(FA, 74), fill=BK, stroke=0); label(d, "HE HAD A BEAN GUY", WHITE, 860, 88)
    elif k == 'kerr':
        n = u > 2.2; d = P(img, 'sk', 210, 0.5, mouth='yell' if n else 'smile'); d.rectangle((370, 1140, 1020, 1640), fill=WHITE, outline=BK, width=12); text(d, (695, 1200), "THE PLAY", F(FA, 56), fill=BK, stroke=0); [text(d, (460 + i * 120, 1480 + (i % 2) * 70), "O", F(FA, 60), fill=(40, 70, 190), stroke=0) for i in range(4)]
        if n: q = min(1, (u - 2.2) / 1.2); d.line((540, 1500, 540 + 400 * q, 1500 - 180 * q), fill=(220, 40, 50), width=14); text(d, (900, 1290), "REF", F(FA, 60), fill=(220, 40, 50), stroke=0)
        label(d, "THE OTHER WAY" if n else "A NICE PLAY", WHITE, 860, 90)
    elif k == 'steph':
        n = u > 2.4; d = P(img, 'sc', 360, 0.6, mouth='flat', eyes='sleep' if n else 'side_r', arm_up=n); a, b, S = sp(360, FB, .6, 450, 430); d.rounded_rectangle((a - 170 * S, b - 40 * S, a + 170 * S, b + 190 * S), int(40 * S), fill=BL, outline=BK, width=6); d.line((a - 160 * S, b - 22 * S, a + 160 * S, b - 22 * S), fill=YL, width=9)
        d.rounded_rectangle((760, 1010, 1040, 1200), 12, fill=(235, 240, 245), outline=BK, width=7); d.ellipse((830, 1190, 970, 1226), outline=(240, 90, 30), width=12); [d.line((842 + i * 28, 1215, 862 + i * 19, 1320), fill=WHITE, width=5) for i in range(5)]; cloud(d, 800, 1680, .9, t)
        if n: q = min(1, (u - 2.4) / 1.5); bb(d, 480 + 420 * q, 1230 - math.sin(q * 3.14) * 260 - 40 * q, 46)
        label(d, "DIDN'T EVEN LOOK" if n else "JERSEY OVER NOSE", WHITE, 850, 88)
    elif k == 'gear':
        n = sum(t >= T(i) for i in (13, 14, 15)); d = RF(img, 540, 0.72, pin=n >= 1, gog=n >= 2, fan=n >= 3, t=t, mouth='flat' if n < 3 else 'smug'); cloud(d, 930, 1660, .9, t); label(d, ["NEVER MISSED A CALL", "A CLOTHESPIN", "SWIM GOGGLES", "A TINY FAN"][n], WHITE, 850, 88)
    elif k == 'nine':
        n = u > 2.3; d = RF(img, 230, 0.52, mouth='smug'); [d.rectangle((470 + (i % 3) * 8, 1610 - i * 24, 980 + (i % 3) * 8, 1634 - i * 24), fill=(250, 248, 238), outline=BK, width=3) for i in range(min(19, 1 + int(u * 8)))]
        if n: d.ellipse((800, 1130, 1010, 1340), fill=(250, 250, 245), outline=(210, 30, 40), width=12); text(d, (905, 1235), "A+", F(FL, 110), fill=(210, 30, 40), stroke=0)
        label(d, "PERFECT PAPERWORK" if n else "19 GAMES, 19 TECHS", WHITE, 850, 88)
    elif k in ('hear', 'law'):
        n = t >= T(18); gone = k == 'law' and u > .9
        if not gone: P(img, 'lw2', 900 if k == 'hear' else 900 + 200 * u, 0.46, mouth='flat' if not n else 'yell', eyes='wide' if n else 'normal')
        P(img, 'lw', 640, 0.48, mouth='flat', eyes='wide' if n else 'normal'); d = YL_(img, 210, 0.5, mouth='flat' if not n else 'smug'); d.rectangle((380, 1640, 1080, 1880), fill=(110, 70, 42), outline=BK, width=8); d.rounded_rectangle((440, 1520, 640, 1640), 16, fill=(60, 62, 74), outline=BK, width=6); [d.ellipse((462 + i * 90, 1544, 532 + i * 90, 1614), fill=(24, 24, 30), outline=(160, 160, 170), width=5) for i in (0, 1)]
        if n: burst(d, 520, 1400, 1.1 + .25 * abs(math.sin(t * 9)), "PFFFT")
        label(d, "ONE LAWYER LEFT" if k == 'law' else "EXHIBIT A" if n else "THE HEARING", WHITE, 850, 88)
    elif k == 'ten': d = YL_(img, 250, 0.54, mouth='o', eyes='wide'); d.rectangle((450, 1080, 1030, 1640), fill=(250, 248, 240), outline=BK, width=10); text(d, (740, 1150), "OFFICIAL RULING", F(FA, 58), fill=BK, stroke=0); text(d, (740, 1300), "10 GAMES", F(FA, 130), fill=(210, 30, 40), stroke=0); (text(d, (740, 1450), "REPEATED AND", F(FA, 60), fill=BK, stroke=0), text(d, (740, 1530), "DELIBERATE WIND", F(FA, 60), fill=BK, stroke=0)) if u > 1.0 else None; label(d, "SUSPENDED", (255, 100, 100), 850, 100)
    elif k == 'grp':
        n = int(t >= T(22)); P(img, 'g1', 150, 0.44, mouth='flat', eyes='side_r'); P(img, 'g2', 430, 0.44, mouth='o' if n else 'flat', eyes='side_r'); d = YL_(img, 820, 0.54, mouth='smile'); 
        if n: d.polygon([(640, 900), (560, 960), (560, 1440), (640, 1400)], fill=(190, 225, 248), outline=(240, 236, 225)); [d.line((690 + i * 70, 1000 + i * 60, 800 + i * 70, 980 + i * 60), fill=WHITE, width=9) for i in range(3)]
        label(d, ["HI, I'M YAXEL", "SEAT BY THE WINDOW"][n], WHITE, 800, 84)
    elif k == 'quit':
        n = sum(u > a for a in (1.1, 2.3)); d = YL_(img, 280, 0.58, mouth='smile')
        if n < 2:
            if n == 0: d.rounded_rectangle((640, 1280, 920, 1640), 40, fill=(200, 160, 100), outline=BK, width=8); text(d, (780, 1460), "BEANS", F(FA, 90), fill=BK, stroke=0)
            else: [d.ellipse((780 - r, 1460 - r, 780 + r, 1460 + r), fill=c_, outline=(50, 120, 50), width=6) for r, c_ in ((170, (120, 190, 90)), (120, (150, 210, 110)), (66, (180, 225, 140)))]
            d.line((620, 1280, 940, 1640), fill=(220, 30, 40), width=28); d.line((940, 1280, 620, 1640), fill=(220, 30, 40), width=28)
        else: d.rectangle((520, 1180, 1030, 1680), fill=(252, 250, 242), outline=BK, width=8); text(d, (775, 1260), "DEAR REF,", F(FL, 60), fill=BK, stroke=0); [d.line((570, 1350 + i * 56, 980 - (i % 2) * 70, 1350 + i * 56), fill=(150, 160, 190), width=8) for i in range(4)]; text(d, (775, 1610), "SORRY", F(FL, 64), fill=(210, 40, 60), stroke=0)
        label(d, ["NO MORE BEANS", "NO MORE CABBAGE", "THE APOLOGY LETTER"][n], WHITE, 850, 86)
    elif k == 'back':
        n = int(t >= T(25)); d = YL_(img, 300, 0.58, mouth='smile', eyes='side_r'); d = RF(img, 800, 0.54, mouth='smile' if n else 'flat', eyes='side_l')
        if n: d.line((420, 1560, 560, 1560 + 8 * math.sin(t * 14)), fill=YS, width=46); d.line((560, 1560 + 8 * math.sin(t * 14), 690, 1560), fill=CHARS['rf']['skin'], width=42); d.ellipse((520, 1525, 600, 1600), fill=YS, outline=BK, width=5)
        label(d, ["GUESS WHO", "GOOD GAME"][n], WHITE, 860, 92)
    elif k in ('rev', 'now'):
        n = k == 'now' or u > 2.7; x = 540 if n else 180 + 130 * u
        d = YL_(img, 190, 0.46, fb=1800, mouth='yell' if n else 'smile', eyes='wide' if n else 'side_r'); P(img, 'sc', 900, 0.46, fb=1800, mouth='yell' if n else 'smile', eyes='wide' if n else 'normal')
        if n: d = ImageDraw.Draw(img); cloud(d, 330, 1700, 1.5, t); cloud(d, 790, 1720, 1.4, t + 1); cloud(d, 540, 1500, 1.2, t + 2)
        d = RF(img, x, 0.6, mouth='smug' if n else 'smile', eyes='sleep' if k == 'now' else 'normal')
        if k == 'rev' and n: burst(d, 540, 1070, 1.9 + .3 * abs(math.sin(t * 8)), "BRRRAP")
        label(d, "NO WHISTLE" if k == 'now' else "THE LOUDEST ONE EVER" if n else "JUST WALKING BY", WHITE, 840, 88)
    elif k == 'outro': d = YL_(img, 320, 0.52, mouth='smug'); d = RF(img, 790, 0.52, mouth='smug'); vote2(d, "DID HE DESERVE IT?", "YES", "NO")
