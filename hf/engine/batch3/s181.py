T = lambda i: SENT[i][0]
SN = (20, 45, 95); SG = (105, 190, 40); BK = (20, 20, 20); DS = (240, 200, 175); DH = (150, 85, 45)
CHARS['sd'] = player('14', DS, SN, numcol=WHITE, stroke=SG, pants=(170, 175, 180), hair=DH, style='short', beard='full', big=True)
CHARS['jsn'] = player('11', (175, 125, 90), SN, numcol=WHITE, stroke=SG, pants=(170, 175, 180), hair=(25, 18, 12), style='short', beard='stubble')
CHARS['ck'] = player('10', (235, 200, 175), SN, numcol=WHITE, stroke=SG, pants=(170, 175, 180), hair=(150, 110, 70), style='swoop', beard='full')
CHARS['mm'] = coach((235, 200, 175), SN, hair=(60, 40, 25), style='short', beard='stubble')
CHARS['sec'] = civ((150, 100, 70), hair=(25, 18, 12), style='short', outfit='polo')
CHARS['ref'] = civ((225, 190, 160), hair=(100, 70, 45), style='short', outfit='ref')
CHARS['ref2'] = civ((120, 80, 56), hair=(20, 15, 10), style='short', outfit='ref')
CHARS['dl'] = player('', (95, 62, 44), (200, 40, 50), numcol=WHITE, stroke=BK, pants=WHITE, hair=(20, 15, 10), style='short', beard='full', big=True)
CHARS['eq'] = civ((230, 195, 170), hair=(90, 70, 50), style='short', outfit='polo')
SCENES = [dict(k='intro', t=0.0, title='HELMET ONLY'), dict(k='tunnel', t=T(1), title='SUNDAY IN SEATTLE'), dict(k='guard', t=T(6), title='SECURITY'),
 dict(k='coach', t=T(7), title='MIKE MACDONALD'), dict(k='jsn', t=T(8), title='JSN'), dict(k='refs', t=T(11), title='THE RULEBOOK'),
 dict(k='rain', t=T(15), title='GAME TIME'), dict(k='rush', t=T(19), title='PASS RUSH'), dict(k='td', t=T(22), title='FOUR TOUCHDOWNS'),
 dict(k='snow', t=T(23), title='ROAD GAME'), dict(k='kupp', t=T(26), title='COOPER KUPP'), dict(k='laundry', t=T(28), title='LAUNDRY DAY'),
 dict(k='outro', t=T(29), title='YOU DECIDE')]
ST = stadium(SN, SG); LR = lockerroom(SN)
def tunnel_bg():
    im = grad((30, 30, 40), (60, 60, 75)); d = ImageDraw.Draw(im)
    d.ellipse((140, 700, 940, 1700), fill=(15, 15, 20)); d.rectangle((140, 1200, 940, 1700), fill=(15, 15, 20))
    d.ellipse((300, 900, 780, 1500), fill=(235, 240, 210))
    d.rectangle((0, 1560, W, H), fill=(60, 130, 60)); return im
def snow_bg():
    im = grad((150, 160, 180), (210, 215, 225)); d = ImageDraw.Draw(im)
    for r_ in range(5): d.rectangle((0, 900 + r_ * 60, W, 950 + r_ * 60), fill=(90 + r_ * 8, 90 + r_ * 8, 100 + r_ * 8))
    d.rectangle((0, 1500, W, H), fill=(240, 245, 250)); return im
TN = tunnel_bg(); SB = snow_bg()
BG = {s['k']: (TN if s['k'] in ('tunnel', 'guard') else LR if s['k'] in ('refs', 'laundry') else SB if s['k'] in ('snow', 'kupp') else ST) for s in SCENES}
def helmet(d, cx, fb, sc):
    S = sc * 1.25; hx, hy, _ = sp(cx, fb, sc, 450, 330); w = max(2, int(6 * S))
    d.chord((hx - 218 * S, hy - 228 * S, hx + 218 * S, hy + 90 * S), 175, 365, fill=SN, outline=BK, width=w)
    d.line((hx, hy - 224 * S, hx, hy - 80 * S), fill=SG, width=max(3, int(14 * S)))
    for side in (-1, 1): d.ellipse((hx + side * 205 * S - 40 * S, hy - 10 * S, hx + side * 205 * S + 40 * S, hy + 70 * S), fill=SN, outline=BK, width=w)
    for yy in (120, 165): d.line((hx - 165 * S, hy + yy * S, hx + 165 * S, hy + yy * S), fill=(200, 205, 210), width=max(3, int(8 * S)))
    for side in (-1, 1): d.line((hx + side * 190 * S, hy + 40 * S, hx + side * 160 * S, hy + 165 * S), fill=(200, 205, 210), width=max(3, int(8 * S)))
def pixbox(img, cx, fb, sc, t=0):
    d = ImageDraw.Draw(img); x0, y0 = sp(cx, fb, sc, 285, 560)[:2]; x1, y1 = sp(cx, fb, sc, 615, 1100)[:2]
    n = 7; cw = (x1 - x0) / n; rows = max(1, int((y1 - y0) / cw)); ch_ = (y1 - y0) / rows
    rnd = random.Random(int(t * 4))
    for i in range(n):
        for j in range(rows):
            v = rnd.randint(-25, 25); c = tuple(max(0, min(255, k + v)) for k in DS)
            d.rectangle((x0 + i * cw, y0 + j * ch_, x0 + (i + 1) * cw, y0 + (j + 1) * ch_), fill=c)
    d.rectangle((x0, y0, x1, y1), outline=BK, width=max(2, int(5 * sc)))
    return d
def SD(img, x, sc=0.62, fb=None, t=0, **kw):
    fb = FB if fb is None else fb
    d = P(img, 'sd', x, sc, fb=fb, **kw); d = pixbox(img, x, fb, sc, t); helmet(d, x, fb, sc); return d
def rain(d, t, n=60, col=(180, 200, 230)):
    for i in range(n):
        x = (i * 137 + t * 900) % (W + 200) - 100; y = (i * 71 + t * 1400) % 1300 + 700
        d.line((x, y, x - 40, y + 70), fill=col, width=4)
def steam(d, cx, fb, sc, t):
    hx, hy, S = sp(cx, fb, sc, 450, 560)
    for i in range(4):
        ph = (t * 0.8 + i / 4) % 1; x = hx + (i - 1.5) * 90 * S + math.sin(ph * 6 + i) * 20
        d.ellipse((x - 40 * S, hy - ph * 300 * S - 30 * S, x + 40 * S, hy - ph * 300 * S + 30 * S), outline=(235, 235, 240), width=max(2, int(6 * S)))
def cup(d, x, y, s=1.0, spill=False):
    d.polygon([(x - 40 * s, y - 60 * s), (x + 40 * s, y - 60 * s), (x + 30 * s, y + 50 * s), (x - 30 * s, y + 50 * s)], fill=WHITE, outline=BK)
    if spill: d.ellipse((x - 120 * s, y + 60 * s, x + 120 * s, y + 100 * s), fill=(110, 70, 35))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = SD(img, 540, 0.64, t=t, mouth='smug'); label(d, "SAM DARNOLD: HELMET ONLY", WHITE, 880, 72)
    elif k == 'tunnel':
        n = sum(t >= T(i) for i in (2, 3, 4, 5)); d = SD(img, 540, 0.6, t=t, mouth='smile' if n < 2 else 'smug')
        label(d, ["SUNDAY MORNING IN SEATTLE", "NUMBER 14 WALKS OUT", "AND THAT WAS IT", "THE WHOLE OUTFIT", "A GIANT PIXEL BOX"][n], WHITE, 880, 74)
    elif k == 'guard':
        d = SD(img, 330, 0.56, t=t, mouth='smile'); d = P(img, 'sec', 800, 0.56, mouth='o', eyes='wide'); cup(d, 900, 1720, 0.9, spill=True)
        label(d, "SECURITY DROPPED HIS COFFEE", WHITE, 880, 72)
    elif k == 'coach':
        n = sum(t >= T(7) + x for x in (2.0, 4.0)); d = P(img, 'mm', 540, 0.62, mouth=['o', 'flat', 'smile'][n], eyes='wide' if n == 0 else None)
        d.rectangle((640, 1420, 800, 1600), fill=(230, 220, 190), outline=BK, width=5)
        label(d, ["COACH LOOKS UP", "LOOKS BACK DOWN", "SAW NOTHING"][n], WHITE, 880, 80)
    elif k == 'jsn':
        n = sum(t >= T(i) for i in (9, 10)); d = P(img, 'jsn', 330, 0.56, mouth='o' if n == 0 else 'flat'); d = SD(img, 790, 0.58, t=t, mouth='smile' if n else 'flat')
        if n == 0: bubble(d, 330, 990, 460, 100, "FORGOT YOUR BAG?", 48)
        elif n == 1: bubble(d, 790, 990, 300, 100, "NO.", 60)
        else: bubble(d, 790, 990, 520, 100, "PADS SLOW ME DOWN", 46)
    elif k == 'refs':
        n = sum(t >= T(i) for i in (12, 13, 14)); d = P(img, 'ref', 330, 0.58, mouth='o', eyes='wide'); d = P(img, 'ref2', 760, 0.58, mouth='flat')
        d.rectangle((460, 1400, 640, 1560), fill=(200, 30, 40), outline=BK, width=5); text(d, (550, 1480), "RULES", F(FA, 40), fill=WHITE, stroke=0)
        if n == 0: label(d, "A 20 MINUTE HUDDLE", WHITE, 880, 80)
        elif n == 1: label(d, "FRONT TO BACK", WHITE, 880, 80)
        elif n == 2: bubble(d, 540, 990, 560, 100, "MUST WEAR A HELMET", 46)
        else: bubble(d, 540, 990, 560, 100, "NOTHING ELSE?!", 54)
    elif k == 'rain':
        n = sum(t >= T(i) for i in (16, 17, 18)); d = SD(img, 540, 0.62, t=t, mouth='smile' if n == 0 else 'flat')
        if n >= 1: rain(d, t)
        if n >= 3: steam(d, 540, FB, 0.62, t)
        label(d, ["SO HE PLAYED", "AND IT WAS COLD", "RAIN COMING SIDEWAYS", "STEAM OFF HIS SHOULDERS"][n], WHITE, 880, 74)
    elif k == 'rush':
        n = sum(t >= T(i) for i in (20, 21)); d = SD(img, 330, 0.58, t=t, mouth='smug')
        stop = t >= T(19) + 2.0; xd = 820 if stop else 820 - (t - T(19)) * 80
        d = P(img, 'dl', xd, 0.58, mouth='o' if stop else 'yell', eyes='wide' if stop else 'angry', angle=-10 if stop else 0)
        label(d, ["PASS RUSHERS STOP DEAD", "NOBODY WANTS TO TACKLE HIM", "NOT ONE SACK"][n], WHITE, 880, 72)
    elif k == 'td':
        if t < T(22) + 2.2: d = SD(img, 540, 0.6, t=t, mouth='laugh', arm_up=True); counter(d, "DARNOLD: 4 TOUCHDOWNS", SG, 900)
        else: d = SD(img, 300, 0.54, t=t, mouth='smug'); d = P(img, 'dl', 800, 0.54, mouth='smile', angle=12); label(d, "THE DEFENSE STEPS ASIDE", WHITE, 880, 74)
    elif k == 'snow':
        n = sum(t >= T(i) for i in (24, 25)); d = SD(img, 540, 0.6, t=t, mouth='smile' if n == 2 else 'flat'); snow(d, t)
        if n == 0: label(d, "A ROAD GAME IN THE SNOW", WHITE, 880, 74)
        elif n == 1: counter(d, "15 DEGREES", (120, 200, 255), 900)
        else: label(d, "LIKE IT'S A BEACH DAY", WHITE, 880, 78)
    elif k == 'kupp':
        n = sum(t >= T(27) for _ in (0,)); d = P(img, 'ck', 330, 0.56, mouth='smile'); d = SD(img, 790, 0.58, t=t, mouth='smug'); snow(d, t)
        d.rounded_rectangle((470, 1500, 560, 1560), 14, fill=(240, 120, 40), outline=BK, width=4)
        if n == 0: bubble(d, 330, 990, 420, 100, "HAND WARMER?", 50)
        else: bubble(d, 790, 990, 340, 100, "NO THANKS", 54)
    elif k == 'laundry':
        d = P(img, 'eq', 330, 0.56, mouth='laugh'); d.rectangle((620, 1380, 960, 1760), fill=(230, 232, 236), outline=BK, width=6); d.ellipse((690, 1470, 890, 1670), fill=(150, 190, 230), outline=BK, width=6)
        label(d, "SEAHAWKS KEEP WINNING" if t < T(28) + 2.2 else "ZERO LAUNDRY", WHITE, 880, 76)
    elif k == 'outro':
        d = SD(img, 330, 0.58, t=t, mouth='smug'); vote2(d, "SHOULD THE LEAGUE TRY IT?", "YES", "NO")
