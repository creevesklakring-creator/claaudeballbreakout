T = lambda i: SENT[i][0]
PU = (66, 40, 140); GD = (214, 170, 60); BK = (20, 20, 20); DHS = (132, 84, 58); HR = (24, 17, 12); DR = (58, 38, 26); DL = (104, 72, 48)
CHARS['dh'] = player('22', DHS, PU, numcol=WHITE, stroke=BK, pants=WHITE, hair=HR, style='short', beard='full', big=True, trim=GD)
CHARS['dhs'] = player('', DHS, DHS, pants=WHITE, stroke=DHS, hair=HR, style='short', beard='full', big=True, trim=DHS)
CHARS['jm'] = coach((236, 198, 172), BK, hair=(74, 52, 36), style='short', beard='stubble')
CHARS['d1'] = player('54', (230, 190, 164), (200, 60, 50), numcol=WHITE, stroke=BK, pants=(200, 200, 205), hair=(110, 70, 40), beard='full', big=True); CHARS['d2'] = player('31', (120, 80, 56), (200, 60, 50), numcol=WHITE, stroke=BK, pants=(200, 200, 205), hair=HR, beard='stubble')
CHARS['dh2'] = player('75', (222, 182, 156), PU, numcol=WHITE, stroke=BK, pants=WHITE, hair=(90, 60, 40), beard='full', big=True, trim=GD)
CHARS['ref'] = civ((214, 168, 138), hair=(70, 54, 40), style='short', outfit='ref'); CHARS['fan'] = dict(civ((232, 194, 168), hair=(150, 90, 45), style='swoop', outfit='jersey'), shirt=PU, pants=(50, 56, 80), trim=GD)
SCENES = [dict(k='intro', t=0.0, title='THE BELLY DREAD'), dict(k='shower', t=T(1), title='AFTER PRACTICE'), dict(k='tug', t=T(3), title='THE TUG'), dict(k='three', t=T(5), title='BY FRIDAY'), dict(k='name', t=T(6), title='GERALD'),
 dict(k='pan', t=T(7), title='SUNDAY'), dict(k='slap', t=T(8), title='THE SAFETY'), dict(k='jog', t=T(9), title='EASY MONEY'), dict(k='tape', t=T(11), title='JESSE MINTER'), dict(k='lock', t=T(13), title='THE PERKS'),
 dict(k='blitz', t=T(14), title='FILM STUDY'), dict(k='auto', t=T(15), title='FAN FAVORITE'), dict(k='hud', t=T(16), title='THE HUDDLE'), dict(k='sci', t=T(17), title='THE DEFENSE'), dict(k='pull', t=T(18), title='BIG MISTAKE'),
 dict(k='cut', t=T(20), title='THE HAIRCUT'), dict(k='mad', t=T(21), title='SILENT TREATMENT'), dict(k='chain', t=T(22), title='THE APOLOGY'), dict(k='outro', t=T(23), title='YOU DECIDE')]
ST = stadium(PU, GD); LR = lockerroom(PU); OF = office_bg()
SH = grad((196, 222, 232), (150, 182, 198)); d_ = ImageDraw.Draw(SH); [d_.line((0, y, W, y), fill=(128, 160, 176), width=5) for y in range(120, 1560, 120)]; [d_.line((x, 0, x, 1560), fill=(128, 160, 176), width=5) for x in range(60, W, 120)]; d_.rectangle((0, 1560, W, H), fill=(112, 136, 150))
BG = {s['k']: (SH if s['k'] in ('shower', 'tug') else LR if s['k'] in ('three', 'name', 'lock', 'cut', 'mad') else OF if s['k'] == 'tape' else ST) for s in SCENES}
def ger(d, x0, y0, x1, y1, t=0, w=46, mood='smile', wav=26, chain=False, face=True):
    dx, dy = x1 - x0, y1 - y0; L = max(1, math.hypot(dx, dy)); nx, ny = -dy / L, dx / L; pts = []
    for i in range(31):
        f = i / 30; o = math.sin(f * 8 + t * 4) * wav * math.sin(f * math.pi); pts.append((x0 + dx * f + nx * o, y0 + dy * f + ny * o))
    for c_, q in ((BK, w + 12), (DR, w)):
        d.line(pts, fill=c_, width=q, joint='curve'); [d.ellipse((p[0] - q / 2, p[1] - q / 2, p[0] + q / 2, p[1] + q / 2), fill=c_) for p in (pts[0], pts[-1])]
    for i in range(1, 30, 2): x, y = pts[i]; a = pts[i + 1]; d.line((x + nx * w * .36, y + ny * w * .36, a[0] - nx * w * .36, a[1] - ny * w * .36), fill=DL, width=max(3, w // 9))
    if not face: return
    r = w * .95; d.ellipse((x1 - r, y1 - r, x1 + r, y1 + r), fill=DR, outline=BK, width=6); [d.line((x1 + math.cos(a) * r, y1 + math.sin(a) * r, x1 + math.cos(a) * r * 1.35, y1 + math.sin(a) * r * 1.35), fill=DR, width=max(5, w // 5)) for a in (-2.3, -1.9, -1.57, -1.2, -.85)]
    for s_ in (-1, 1):
        e = x1 + s_ * r * .4; d.ellipse((e - r * .3, y1 - r * .45, e + r * .3, y1 + r * .15), fill=WHITE, outline=BK, width=3); d.ellipse((e - r * .13, y1 - r * .28, e + r * .13, y1 + r * .02), fill=BK)
        if mood == 'mad': d.line((e - s_ * r * .34, y1 - r * .38, e + s_ * r * .34, y1 - r * .66), fill=BK, width=max(5, w // 7))
    if mood == 'mad': d.arc((x1 - r * .4, y1 + r * .34, x1 + r * .4, y1 + r * .9), 200, 340, fill=WHITE, width=6)
    elif mood == 'talk' and int(t * 7) % 2: d.ellipse((x1 - r * .28, y1 + r * .26, x1 + r * .28, y1 + r * .78), fill=(200, 60, 70))
    else: d.arc((x1 - r * .45, y1 - r * .1, x1 + r * .45, y1 + r * .62), 20, 160, fill=WHITE, width=6)
    if chain: d.arc((x1 - r * .95, y1 + r * .2, x1 + r * .95, y1 + r * 1.5), 10, 170, fill=(250, 205, 60), width=12); d.ellipse((x1 - 18, y1 + r * 1.36, x1 + 18, y1 + r * 1.36 + 40), fill=(250, 205, 60), outline=BK, width=4)
def DH(img, x, sc=0.6, fb=None, skin=False, crop=False, angle=0, **kw):
    fb = FB if fb is None else fb; d = P(img, 'dhs' if skin else 'dh', x, sc, fb=fb, angle=angle, **kw)
    if not angle:
        a, b, S = sp(x, fb, sc, 450, 160)
        if not crop:
            for i in range(-3, 4): d.line([(a + i * 46 * S, b + 46 * S + abs(i) * 14 * S), (a + i * 36 * S, b - 16 * S + abs(i) * 14 * S)], fill=(84, 58, 42), width=max(2, int(7 * S)))
        else: d.line((a - 120 * S, b + 60 * S, a + 120 * S, b + 60 * S), fill=(84, 58, 42), width=5)
        x0, y0, _ = sp(x, fb, sc, 372, 762); x1, y1, _ = sp(x, fb, sc, 528, 880); d.rounded_rectangle((x0, y0, x1, y1), int(26 * S), fill=DHS, outline=BK, width=max(3, int(6 * S)))
        if skin: x0, y0, _ = sp(x, fb, sc, 306, 566); x1, y1, _ = sp(x, fb, sc, 594, 890); d.rounded_rectangle((x0, y0, x1, y1), int(60 * S), fill=DHS); [d.arc((sp(x, fb, sc, 450 + s_ * 70 - 62, 620)[0], y0 + 40 * S, sp(x, fb, sc, 450 + s_ * 70 + 62, 620)[0], y0 + 150 * S), 20, 160, fill=(96, 60, 40), width=6) for s_ in (-1, 1)]
    return d
def nv(x, sc, fb=None): a, b, S = sp(x, FB if fb is None else fb, sc, 450, 826); return a, b
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = DH(img, 350, 0.64, mouth='o' if t < 4 else 'smug', eyes='wide' if t < 4 else 'normal'); a, b = nv(350, .64); q = min(1, t / 2.2); n = t > 4.6
        if n: P(img, 'd1', 850, 0.44, fb=1880, angle=-70, mouth='yell', eyes='wide'); d = ImageDraw.Draw(img)
        ger(d, a, b, a + 90 + 330 * q, b - 40 - 190 * q, t, 50, 'mad' if n else 'smile', wav=34); label(d, "LEAD BLOCKER" if n else "DERRICK HENRY", WHITE, 880, 90)
    elif k == 'shower':
        n = int(t >= T(2)); d = DH(img, 540, 0.64, skin=True, mouth='o' if n else 'smile', eyes='wide' if n else 'sleep')
        d.rounded_rectangle((380, 1640, 700, 1880), 20, fill=WHITE, outline=BK, width=6)
        for i in range(26): x = (i * 83 + 40) % W; y = 820 + ((i * 197 + t * 900) % 1050); d.line((x, y, x - 8, y + 54), fill=(225, 244, 255), width=6)
        if n: a, b = nv(540, .64); ger(d, a, b - 6, a + 24 * math.sin(t * 3), b + 190, t, 34, wav=10, face=False)
        label(d, ["SHOWER TIME", "ONE SINGLE DREAD"][n], WHITE, 880, 88)
    elif k == 'tug':
        n = int(t >= T(4)); j = math.sin(t * 16) * 14; ger(d, 540 + j * .3, 930, 540 + j, 1500 + (60 if not n else -70) + j, t, 100, wav=22, face=n == 1)
        d.ellipse((340, 860, 740, 1000), fill=DHS, outline=BK, width=7); d.ellipse((494, 900, 586, 968), fill=(70, 42, 28))
        if not n: d.rounded_rectangle((400, 1330 + j, 680, 1450 + j), 50, fill=DHS, outline=BK, width=7); [d.line((430, 1360 + i * 30 + j, 560, 1360 + i * 30 + j), fill=(92, 56, 38), width=6) for i in range(3)]
        label(d, ["A LITTLE TUG", "IT TUGGED BACK"][n], WHITE, 800, 88)
    elif k == 'three':
        n = u > 2.2; d = DH(img, 300, 0.58, mouth='flat', eyes='side_r'); a, b = nv(300, .58); ger(d, a, b, 800, 1330, t, 50, 'talk' if n else 'smile')
        if n: bubble(d, 700, 1040, 560, 100, "NICE SHOES. NOT.", 56)
        else: d.line((340, 1790, 840, 1790), fill=(250, 210, 50), width=22); label(d, "THREE FEET LONG", WHITE, 880, 88)
    elif k == 'name': d = DH(img, 300, 0.58, mouth='smile', eyes='side_r'); a, b = nv(300, .58); ger(d, a, b, 790, 1300, t, 52); d.rounded_rectangle((630, 1440, 980, 1600), 18, fill=(210, 40, 50), outline=BK, width=6); text(d, (805, 1475), "HELLO MY NAME IS", F(FA, 34), fill=WHITE, stroke=0); d.rectangle((650, 1505, 960, 1585), fill=WHITE); text(d, (805, 1545), "GERALD", F(FL, 62), fill=BK, stroke=0); label(d, "GERALD", (255, 215, 90), 880, 110)
    elif k == 'pan':
        n = u > 3.6; q = min(1, max(0, u - 2.3) / .5); d = P(img, 'd1', 850, 0.5, fb=1900 if n else FB, angle=-84 if n else 0, mouth='yell', eyes='wide'); d = DH(img, 260, 0.58, mouth='laugh' if n else 'flat'); a, b = nv(260, .58)
        ger(d, a, b, a + 60 + 420 * q, b - 30 - 160 * q, t, 52, 'mad'); ball(img, 130, 1560, .9, 20); d = ImageDraw.Draw(img); burst(d, 800, 1250, 1.5, "SPLAT") if n else None; label(d, "PANCAKED" if n else "THE HANDOFF", WHITE, 880, 92)
    elif k == 'slap':
        n = u > 1.7; s_ = math.sin(t * 13) if not n else 0; d = P(img, 'd2', 820, 0.54, angle=-14, mouth='o', eyes='wide'); d = DH(img, 250, 0.54, mouth='smug', eyes='side_r'); a, b = nv(250, .54)
        if n: d.polygon([(380, 1500), (900, 1500), (820, 1640), (460, 1640)], fill=(240, 240, 235), outline=BK); [d.polygon([(420 + i * 62, 1500), (455 + i * 62, 1424 - (i % 2) * 20), (490 + i * 62, 1500)], fill=(245, 190, 70), outline=BK) for i in range(7)]; d.ellipse((560, 1462, 740, 1498), fill=(255, 150, 30)); d.arc((590, 1360, 700, 1470), 0, 180, fill=(90, 220, 255), width=32)
        else: ger(d, a, b, 640 + 50 * s_, 1270, t, 52, 'mad'); burst(d, 780, 1180, 1.4, "SLAP") if s_ > 0 else None
        label(d, "IN THE NACHOS" if n else "GOOD NIGHT", WHITE, 880, 92)
    elif k == 'jog':
        n = int(t >= T(10)); bob = abs(math.sin(t * 7)) * 22; d = DH(img, 330, 0.58, fb=FB - bob, mouth='laugh', arm_up=bool(n)); a, b = nv(330, .58, FB - bob); ger(d, a, b, 800, 1280 if n else 1400, t, 52, 'smile' if n else 'mad'); ball(img, 800 if n else 150, 1130 if n else 1500, 1.0, 20); d = ImageDraw.Draw(img); label(d, ["JUST JOGGING", "TOUCHDOWN"][n], (120, 230, 120) if n else WHITE, 880, 96)
    elif k == 'tape':
        n = int(t >= T(12)); d = P(img, 'jm', 250, 0.56, mouth='laugh' if n else 'o', eyes='normal' if n else 'wide'); d.rounded_rectangle((470, 1080, 1030, 1560), 16, fill=(250, 248, 240) if u > 1.9 else (30, 34, 44), outline=BK, width=12)
        if u > 1.9:
            text(d, (750, 1140), "DEPTH CHART", F(FA, 60), fill=BK, stroke=0); [text(d, (750, 1240 + i * 100), s_, F(FA, 62), fill=c_, stroke=0) for i, (s_, c_) in enumerate((("RB  HENRY", BK), ("FB  GERALD", (200, 40, 50)), ("TE  WHOEVER", BK)))]
        else: ger(d, 560, 1480, 760, 1260, t, 40, 'mad'); text(d, (900, 1500), f"x{min(4, 1 + int(u / .45))}", F(FL, 80), fill=WHITE)
        label(d, "STARTING FULLBACK" if n else "THE TAPE", WHITE, 880, 88)
    elif k == 'lock':
        n = sum(u > a for a in (1.6, 3.0)); d.rounded_rectangle((330, 960, 760, 1640), 14, fill=(40, 28, 84), outline=GD, width=12); d.rectangle((380, 985, 710, 1065), fill=WHITE); text(d, (545, 1025), "GERALD", F(FA, 60), fill=BK, stroke=0); ger(d, 545, 1620, 545, 1260, t, 56)
        if n >= 1: d.rounded_rectangle((60, 1380, 300, 1680), 12, fill=(170, 40, 45), outline=BK, width=7); text(d, (180, 1490), "PLAY", F(FA, 64), fill=WHITE, stroke=0); text(d, (180, 1570), "BOOK", F(FA, 64), fill=WHITE, stroke=0)
        if n == 2: d.rounded_rectangle((830, 1460, 990, 1680), 26, fill=(120, 210, 200), outline=BK, width=7); d.rectangle((880, 1410, 940, 1462), fill=WHITE, outline=BK, width=6); text(d, (910, 1570), "SHINE", F(FA, 52), fill=BK, stroke=0)
        label(d, ["HIS OWN LOCKER", "HIS OWN PLAYBOOK", "TINY CONDITIONER"][n], WHITE, 860, 84)
    elif k == 'blitz': d = DH(img, 300, 0.56, mouth='flat', eyes='side_r'); a, b = nv(300, .56); P(img, 'd1', 930, 0.4, mouth='yell', eyes='angry'); d = ImageDraw.Draw(img); ger(d, a, b, 620, 1330, t, 50, 'talk'); bubble(d, 560, 1010, 420, 100, "BLITZ LEFT!", 62)
    elif k == 'auto': d = P(img, 'fan', 850, 0.46, mouth='laugh', arm_up=True); d = DH(img, 250, 0.54, mouth='flat', eyes='side_r'); a, b = nv(250, .54); ger(d, a, b, 580, 1340, t, 48); d.rectangle((570, 1440, 770, 1600), fill=WHITE, outline=BK, width=6); text(d, (670, 1520), "Gerald", F(FL, 48), fill=(40, 60, 190), stroke=0); d.line((600, 1400, 690, 1490), fill=BK, width=14); label(d, "SIGNING AUTOGRAPHS", WHITE, 880, 84)
    elif k == 'hud':
        for x in (170, 910): P(img, 'dh2', x, 0.46, mouth='flat', eyes='side_r' if x < 540 else 'side_l')
        d = DH(img, 540, 0.56, mouth='flat', eyes='up'); a, b = nv(540, .56); ger(d, a, b, 540 + 30 * math.sin(t * 3), 1690, t, 48, 'talk', wav=14); bubble(d, 540, 970, 720, 100, "OKAY, LISTEN UP, FELLAS", 54)
    elif k == 'sci': d = P(img, 'd2', 250, 0.54, mouth='yell', eyes='wide', arm_up=True); d = P(img, 'ref', 810, 0.54, mouth='flat'); bubble(d, 330, 985, 480, 100, "SCISSORS! PLEASE!", 50); bubble(d, 810, 1130, 260, 90, "NOPE", 56)
    elif k == 'pull':
        n = int(t >= T(19)); a = min(1, max(0, t - T(19)) / 2.4); d = DH(img, 260 if not n else 230, 0.54, mouth='smug' if n else 'o', eyes='side_r'); a0, b0 = nv(260 if not n else 230, .54)
        if not n: P(img, 'd1', 830 + 10 * math.sin(t * 20), 0.52, angle=-12, mouth='yell', eyes='angry'); d = ImageDraw.Draw(img); ger(d, a0, b0, 690, 1480, t, 46, 'mad', wav=8)
        else: P(img, 'd1', 620 + 260 * a, 0.46, fb=1880, angle=-86, mouth='yell', eyes='wide'); d = ImageDraw.Draw(img); ger(d, a0, b0, 520 + 250 * a, 1500, t, 46, 'mad', wav=20); [d.line((300 + i * 60 + 200 * a, 1840 + i % 2 * 20, 400 + i * 60 + 200 * a, 1840 + i % 2 * 20), fill=(170, 210, 150), width=9) for i in range(5)]
        label(d, ["DON'T PULL GERALD", "GERALD PULLS BACK"][n], WHITE, 880, 86)
    elif k == 'cut': d = DH(img, 320, 0.58, crop=True, mouth='smile'); a, b = nv(320, .58); ger(d, a, b, 790, 1330, t, 52, 'mad'); bubble(d, 760, 1060, 500, 100, "YOU DID WHAT?", 58); label(d, "FRESH HAIRCUT", WHITE, 880, 84)
    elif k == 'mad':
        n = u > 2.5; d = DH(img, 300, 0.58, crop=True, mouth='flat', eyes='side_r'); a, b = nv(300, .58); ger(d, a, b, 820, 1620, t * .3, 50, 'mad', wav=14)
        if n: counter(d, "11 YARDS", (255, 90, 90), 880, 560)
        else: label(d, f"DAY {min(3, 1 + int(u / .8))}: NOT SPEAKING", WHITE, 880, 84)
    elif k == 'chain':
        n = u > 3.3; d = DH(img, 300, 0.58, crop=True, mouth='laugh' if n else 'smile', arm_up=n); a, b = nv(300, .58); ger(d, a, b, 790, 1300, t, 54, 'smile', chain=u > 1.6)
        if n: counter(d, "200 YARDS", (120, 230, 120), 860, 600)
        else: label(d, "A LITTLE GOLD CHAIN" if u > 1.6 else "SORRY, GERALD", WHITE, 880, 86)
    elif k == 'outro': d = DH(img, 330, 0.54, mouth='smug'); a, b = nv(330, .54); ger(d, a, b, 790, 1380, t, 54, 'smile', chain=True); vote2(d, "WHO IS THE REAL STAR?", "HENRY", "GERALD")
