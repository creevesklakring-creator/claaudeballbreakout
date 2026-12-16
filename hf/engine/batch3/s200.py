T = lambda i: SENT[i][0]
NV = (11, 22, 42); OR = (200, 56, 3); BK = (20, 20, 20); CW = (186, 132, 96); RO = (196, 146, 108); NL = (236, 222, 170); HR = (24, 17, 12)
CHARS['cw'] = player('18', CW, NV, numcol=WHITE, stroke=OR, pants=WHITE, hair=HR, style='short', beard='full', trim=OR)
CHARS['ro'] = player('15', RO, NV, numcol=WHITE, stroke=OR, pants=WHITE, hair=HR, style='short', beard='full', trim=OR)
CHARS['bj'] = coach((234, 192, 166), NV, hair=(80, 54, 34), style='swoop', beard='stubble')
CHARS['d1'] = player('54', (126, 84, 60), (40, 120, 90), numcol=WHITE, stroke=BK, pants=SV if False else (200, 200, 205), hair=HR, beard='full', big=True); CHARS['d2'] = player('91', (230, 190, 164), (40, 120, 90), numcol=WHITE, stroke=BK, pants=(200, 200, 205), hair=(110, 70, 40), beard='full', big=True)
CHARS['eq'] = civ((224, 184, 158), hair=(130, 130, 130), style='balding', beard='mustache', outfit='polo'); CHARS['gk'] = civ((206, 156, 124), hair=(60, 44, 32), style='short', beard='full', outfit='shirt'); CHARS['lg'] = dict(civ((232, 194, 170), hair=(90, 90, 94), style='short', outfit='suit'), glasses=True)
CHARS['kid'] = dict(civ((230, 188, 158), hair=(90, 58, 34), style='swoop', outfit='jersey'), shirt=(200, 56, 3), pants=(50, 56, 80), trim=WHITE)
SCENES = [dict(k='intro', t=0.0, title='TOENAIL CLEATS'), dict(k='skip', t=T(1), title='THE TRIM'), dict(k='poke', t=T(3), title='WEEK FIVE'), dict(k='eq', t=T(4), title='NEW SHOES'), dict(k='bare', t=T(5), title='BAREFOOT'), dict(k='sink', t=T(6), title='FIRST STEP'),
 dict(k='cut', t=T(8), title='THE CUT'), dict(k='horse', t=T(9), title='THE TUNNEL'), dict(k='rome', t=T(10), title='ROME ODUNZE'), dict(k='ben', t=T(12), title='BEN JOHNSON'), dict(k='snow', t=T(13), title='CHICAGO SNOW'), dict(k='goat', t=T(14), title='MOUNTAIN GOAT'),
 dict(k='yds', t=T(15), title='THE STAT LINE'), dict(k='corn', t=T(16), title='THE FIELD'), dict(k='lg', t=T(17), title='THE LEAGUE'), dict(k='rule', t=T(18), title='THE RULE BOOK'), dict(k='clip', t=T(19), title='THE SOUVENIR'), dict(k='mail', t=T(20), title='STILL SHARP'), dict(k='outro', t=T(21), title='YOU DECIDE')]
ST = stadium(NV, OR); LR = lockerroom(OR); RM = hotel_bg(); OF = office_bg()
SN = stadium(NV, OR); d_ = ImageDraw.Draw(SN); d_.rectangle((0, 1250, W, H), fill=(236, 242, 248)); [d_.line((0, 1330 + i * 110, W, 1330 + i * 110), fill=(205, 216, 228), width=7) for i in range(6)]
TU = grad((70, 72, 82), (34, 34, 42)); d_ = ImageDraw.Draw(TU); d_.rectangle((280, 900, 800, 1500), fill=(190, 220, 245)); d_.rectangle((280, 1380, 800, 1500), fill=(46, 139, 69)); d_.polygon([(280, 1500), (800, 1500), (W, H), (0, H)], fill=(110, 110, 120))
CN = stadium(NV, OR); d_ = ImageDraw.Draw(CN); [d_.rectangle((0, 1270 + i * 80, W, 1308 + i * 80), fill=(112, 76, 46)) for i in range(9)]
BG = {s['k']: (SN if s['k'] in ('snow', 'goat') else TU if s['k'] == 'horse' else CN if s['k'] == 'corn' else LR if s['k'] in ('skip', 'poke', 'eq', 'rome', 'ben') else OF if s['k'] in ('rule', 'lg') else RM if s['k'] == 'mail' else ST) for s in SCENES}
def nail(d, x, y, w, L, a=0.0, dirt=False):
    pts = []; c, s = math.cos(a), math.sin(a)
    for u, v in ((-w / 2, 0), (-w * .5, L * .55), (-w * .2, L * .9), (w * .1, L), (w * .42, L * .6), (w / 2, 0)): pts.append((x + u * c - v * s, y + u * s + v * c))
    d.polygon(pts, fill=NL, outline=(90, 70, 30)); d.line(pts + [pts[0]], fill=(90, 70, 30), width=max(2, int(w * .12))); d.line((pts[0][0] + (pts[5][0] - pts[0][0]) * .35, pts[0][1] + (pts[5][1] - pts[0][1]) * .35, pts[2][0], pts[2][1]), fill=(255, 250, 225), width=max(2, int(w * .14)))
def feet(d, x, sc, fb=None, L=70, a=0.0):
    fb = FB if fb is None else fb
    for sx in (-1, 1):
        a0, b0, S = sp(x, fb, sc, 450 + sx * 65, 1066); r = max(2, int(5 * S)); d.rounded_rectangle((a0 - 66 * S, b0 - 34 * S, a0 + 72 * S, b0 + 18 * S), int(24 * S), fill=CW, outline=BK, width=r)
        for i in range(5):
            xx = a0 + (-50 + i * 27) * S; nail(d, xx, b0 + 22 * S, 22 * S, L * S, a); d.ellipse((xx - 15 * S, b0 - 4 * S, xx + 15 * S, b0 + 28 * S), fill=CW, outline=BK, width=max(1, r // 2))
def CWm(img, x, sc=0.6, bare=True, fb=None, L=70, **kw):
    fb = FB - 60 if fb is None else fb; d = P(img, 'cw', x, sc, fb=fb, **kw); curly_top(d, x, fb, sc, col=(34, 25, 18), n=17, rows=2)
    if bare: feet(d, x, sc, fb, L)
    return d
def ROm(img, x, sc=0.6, **kw):
    d = P(img, 'ro', x, sc, **kw); a, b, S = sp(x, FB, sc, 450, 160)
    for i in range(-3, 4): d.line([(a + i * 46 * S, b + 60 * S + abs(i) * 12 * S), (a + i * 40 * S, b - 24 * S + abs(i) * 16 * S)], fill=(60, 42, 30), width=max(3, int(24 * S)))
    return d
def bigfoot(d, x, y, s=1.0, L=150, shoe=False):
    d.rounded_rectangle((x - 360 * s, y - 420 * s, x - 120 * s, y - 60 * s), int(50 * s), fill=WHITE if shoe else CW, outline=BK, width=8); d.rounded_rectangle((x - 370 * s, y - 180 * s, x + 260 * s, y), int(80 * s), fill=(24, 24, 30) if shoe else CW, outline=BK, width=8)
    if shoe: d.rectangle((x - 350 * s, y - 34 * s, x + 220 * s, y - 8 * s), fill=OR); [d.line((x - 90 * s + i * 54 * s, y - 176 * s, x - 60 * s + i * 54 * s, y - 120 * s), fill=WHITE, width=9) for i in range(4)]
    for i in range(5):
        xx, yy = x + (250 - i * 6) * s, y - (150 - i * 32) * s; nail(d, xx + 16 * s, yy, 30 * s, L * s, -1.25 + i * .13)
        if not shoe: d.ellipse((xx - 34 * s, yy - 20 * s, xx + 30 * s, yy + 20 * s), fill=CW, outline=BK, width=5)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro': d = CWm(img, 420, 0.62, mouth='smile', L=80); ball(img, 830, 1480, 1.2, ang=25); d = ImageDraw.Draw(img); label(d, "CALEB WILLIAMS", WHITE, 880, 88)
    elif k == 'skip':
        n = int(t >= T(2)); bigfoot(d, 500, 1640, 1.0, L=60 + 170 * n * min(1, (t - T(2)) / 1.6 if n else 0)); label(d, ["SKIPPED ONE TRIM", "SKIPPED TEN MORE"][n], WHITE, 880, 88)
    elif k == 'poke': bigfoot(d, 480, 1640, 1.0, L=230 * min(1, max(0, t - T(3) - 1.4) / .6), shoe=True); burst(d, 840, 1300, 1.4, "POP") if t > T(3) + 2.0 else None; label(d, "RIGHT THROUGH THE SHOE", WHITE, 880, 82)
    elif k == 'eq':
        n = t > T(4) + 2.1; d = P(img, 'eq', 250, 0.54, mouth='o' if n else 'smile', eyes='wide' if n else 'normal')
        if n: bigfoot(d, 740, 1640, .72, L=260, shoe=True); burst(d, 880, 1260, 1.3, "RIP")
        else: box(d, 760, 1540, 2.0); text(d, (760, 1570), "NEW CLEATS", F(FA, 52), fill=BK, stroke=0)
        label(d, "RUINED THOSE TOO" if n else "A BRAND NEW PAIR", WHITE, 880, 86)
    elif k == 'bare': d = CWm(img, 540, 0.62, mouth='smug', L=84); label(d, "NO SHOES NEEDED", WHITE, 880, 88)
    elif k == 'sink':
        n = int(t >= T(7)); q = min(1, (t - T(6)) / .7); bigfoot(d, 480, 1500 + 110 * q, .95, L=150); d.rectangle((0, 1628, W, H), fill=(46, 139, 69)); [d.polygon([(i * 45, 1632), (i * 45 + 14, 1590 - (i % 3) * 12), (i * 45 + 30, 1632)], fill=(36, 118, 56)) for i in range(25)]
        [nail(d, 660 + i * 44, 1650, 30, 150) for i in range(5)]; label(d, ["FOUR INCHES DEEP", "PERFECT GRIP"][n], WHITE, 880, 88)
    elif k == 'cut':
        n = sum(t > T(8) + a for a in (.9, 1.8)); x = [280, 800, 540][n]; d = CWm(img, x, 0.52, mouth='smug', fb=1700); 
        if n == 2: [P(img, c_, xx, 0.42, fb=1900, angle=an, mouth='yell', eyes='wide') for c_, xx, an in (('d1', 170, 78), ('d2', 900, -78), ('d1', 560, 84))]; d = ImageDraw.Draw(img)
        label(d, ["LEFT", "RIGHT", "THREE DOWN"][n], WHITE, 860, 94)
    elif k == 'horse': z = .40 + .03 * (t - T(9)); d = CWm(img, 540 + 18 * math.sin(t * 9), z, fb=1700 + 35 * (t - T(9)) - abs(math.sin(t * 9)) * 24, mouth='laugh', L=84); burst(d, [230, 850][int(t * 4.5) % 2], 1560, 1.3, ["CLIP", "CLOP"][int(t * 4.5) % 2]); label(d, "LIKE A HORSE", WHITE, 840, 92)
    elif k == 'rome':
        n = int(t >= T(11)); d = ROm(img, 270, 0.56, mouth='flat' if n else 'o', eyes='side_r'); d = CWm(img, 810, 0.56, mouth='smug', eyes='side_l'); bubble(d, 300 if not n else 720, 985, 460 if not n else 660, 100, ["DOES IT HURT?", "ONLY WHEN I WEAR SOCKS"][n], 54 if not n else 48)
    elif k == 'ben':
        d = P(img, 'bj', 270, 0.56, mouth='laugh'); bigfoot(d, 720, 1560, .75, L=230); y = 1440 + 22 * math.sin(t * 12); d.rounded_rectangle((880, y, 1040, y + 40), 10, fill=(170, 172, 180), outline=BK, width=5)
        for i in range(7): a = i * .9 + t * 9; d.line((950 + math.cos(a) * 30, 1440 + math.sin(a) * 30, 950 + math.cos(a) * 90, 1440 + math.sin(a) * 90), fill=(255, 220, 90), width=7)
        label(d, "SHARPENED BY HAND", WHITE, 880, 86)
    elif k == 'snow': d = CWm(img, 540, 0.62, mouth='smile', eyes='up', L=80); snow(d, t, 90); label(d, "SNOW GAME", WHITE, 880, 96)
    elif k == 'goat':
        n = t > T(14) + 2.2
        if not n: d = P(img, 'd1', 280 + 70 * math.sin(t * 3), 0.5, angle=14 * math.sin(t * 5), mouth='yell', eyes='wide', arm_up=True); d = P(img, 'd2', 800 - 70 * math.sin(t * 3), 0.5, angle=-14 * math.sin(t * 5), mouth='yell', eyes='wide', arm_up=True)
        else:
            for c_, x, f, an in (('d1', 300, 1900, 80), ('d2', 780, 1900, -80), ('d1', 560, 1780, 84)): P(img, c_, x, 0.46, fb=f, angle=an, mouth='flat', eyes='wide')
            d = CWm(img, 540, 0.46, fb=1500, mouth='laugh', arm_up=True, L=90)
        snow(d, t, 90); label(d, "TOP OF THE PILE" if n else "LIKE PENGUINS", WHITE, 830, 88)
    elif k == 'yds': d = CWm(img, 540, 0.6, mouth='laugh', arm_up=True); counter(d, "200 RUSHING YARDS", (120, 230, 120), 840, 800)
    elif k == 'corn':
        d = P(img, 'gk', 290, 0.58, mouth='yell' if t < T(16) + 1.6 else 'flat', eyes='angry')
        if t > T(16) + 1.8:
            for i in range(4): x = 600 + i * 120; d.line((x, 1750, x, 1330), fill=(60, 140, 60), width=18); d.ellipse((x - 26, 1380, x + 26, 1510), fill=(250, 205, 70), outline=(120, 90, 20), width=4); [d.arc((x - 90, 1480 + j * 60, x + 90, 1640 + j * 60), 200, 340, fill=(60, 140, 60), width=13) for j in range(2)]
        else: bubble(d, 720, 1010, 360, 100, "I QUIT", 70)
        label(d, "READY FOR CORN", WHITE, 860, 90) if t > T(16) + 1.8 else None
    elif k == 'lg':
        d = P(img, 'lg', 270, 0.56, mouth='flat'); bigfoot(d, 710, 1560, .72, L=240); d.rectangle((860, 1590, 1060, 1634), fill=(250, 210, 50), outline=BK, width=5); [d.line((872 + i * 20, 1590, 872 + i * 20, 1612), fill=BK, width=4) for i in range(10)]; label(d, "A VERY LONG FACE" if t > T(17) + 2 else "THE TAPE MEASURE", WHITE, 880, 86)
    elif k == 'rule':
        n = t > T(18) + 1.8; d = P(img, 'lg', 230, 0.5, mouth='o' if n else 'flat', eyes='wide' if n else 'normal'); d.rectangle((420, 1120, 1010, 1700), fill=(250, 246, 232), outline=(30, 50, 110), width=16); text(d, (715, 1200), "RULE BOOK", F(FA, 64), fill=(30, 50, 110), stroke=0); text(d, (715, 1350), "SHOES: 9 PAGES", F(FA, 60), fill=BK, stroke=0)
        if n: text(d, (715, 1500), "FEET: ???", F(FA, 90), fill=(30, 150, 60), stroke=0)
        label(d, "NOTHING ABOUT FEET" if n else "CHECKING THE RULES", WHITE, 880, 84)
    elif k == 'clip': n = t > T(19) + 2.1; d = CWm(img, 320, 0.58, mouth='smile'); d = P(img, 'kid', 830, 0.42, mouth='laugh' if n else 'smile', arm_up=n); nail(d, *((900, 1420, 60, 230, 3.14) if n else (580, 1380, 60, 230, 1.0))); label(d, "FOR THE KID" if n else "SNIP", WHITE, 880, 92)
    elif k == 'mail': d = P(img, 'kid', 280, 0.54, mouth='laugh'); d.rectangle((520, 1340, 980, 1620), fill=(252, 250, 244), outline=BK, width=8); d.line((520, 1340, 750, 1500), fill=BK, width=6); d.line((980, 1340, 750, 1500), fill=BK, width=6); q = (t * .9) % 1; nail(d, 560 + q * 380, 1150, 60, 230, 0); d.line((520, 1340, 560 + q * 380, 1340), fill=(200, 40, 50), width=12); label(d, "OPENS MAIL WITH IT", WHITE, 880, 86)
    elif k == 'outro': d = CWm(img, 540, 0.54, mouth='smug', L=84); vote2(d, "LEGAL IN THE NFL?", "YES", "NO")
