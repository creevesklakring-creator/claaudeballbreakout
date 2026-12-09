T = lambda i: SENT[i][0]
TB = (0, 125, 195); TO = (239, 59, 36); TN = (0, 45, 98); BK = (20, 20, 20)
CHARS['sga'] = player('2', (115, 76, 52), TB, numcol=WHITE, stroke=TN, pants=TB, hair=(20, 15, 10), style='short', beard='mustache', trim=TO)
CHARS['ch'] = player('7', (240, 210, 190), TB, numcol=WHITE, stroke=TN, pants=TB, hair=(150, 110, 70), style='short', trim=TO)
CHARS['jc'] = coach((245, 222, 205), (240, 150, 190), hair=(70, 45, 30), style='swoop', pants=(40, 40, 50))
CHARS['op'] = player('11', (200, 150, 110), (120, 30, 40), numcol=WHITE, stroke=BK, pants=(120, 30, 40), hair=(25, 18, 12), style='short')
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
for _k in ('sga', 'ch', 'op'): CHARS[_k]['bball'] = True
_P0 = P
def P(img, key, x, sc=0.62, fb=None, glam=0, t=0, **kw):
    fb2 = FB if fb is None else fb; d = _P0(img, key, x, sc, fb=fb2, **kw)
    if not kw.get('angle', 0):
        if glam: makeup(d, x, fb2, sc, glam, t)
        if key == 'jc': makeup(d, x, fb2, sc, 3, t)
    return d
def makeup(d, cx, fb, sc, lvl, t):
    S = sp(cx, fb, sc, 0, 0)[2]
    for s2 in (-1, 1):
        ex = 450 + s2 * 80
        if lvl >= 1:
            x0, y0, _ = sp(cx, fb, sc, ex - 55, 280); x1, y1, _ = sp(cx, fb, sc, ex + 55, 345); d.chord((x0, y0, x1, y1 + (y1 - y0)), 180, 360, fill=(170, 90, 200), outline=(90, 40, 110), width=max(2, int(4 * S)))
            x0, y0, _ = sp(cx, fb, sc, 450 + s2 * 175, 380); x1, y1, _ = sp(cx, fb, sc, 450 + s2 * 120, 450); d.line((x0, y0, x1, y1), fill=(190, 140, 110), width=max(3, int(16 * S)))
            bx, by, _ = sp(cx, fb, sc, 450 + s2 * 120, 420); r = 30 * S; d.ellipse((bx - r, by - r * 0.6, bx + r, by + r * 0.6), fill=(240, 150, 160))
        if lvl >= 2:
            for j in range(5):
                a = math.radians(200 + j * 35) if s2 < 0 else math.radians(-20 - j * 35 + 360)
                ox, oy, _ = sp(cx, fb, sc, ex + math.cos(math.radians(190 + j * 40)) * 55, 312 + math.sin(math.radians(190 + j * 40)) * 30)
                d.line((ox, oy, ox + math.cos(math.radians(190 + j * 40)) * 18 * S, oy - 22 * S), fill=(15, 15, 15), width=max(2, int(5 * S)))
        if lvl >= 3:
            rnd = random.Random(s2 + 5)
            for j in range(7):
                gx, gy, _ = sp(cx, fb, sc, ex + rnd.uniform(-45, 45), rnd.uniform(275, 315)); r = (4 + 3 * abs(math.sin(t * 6 + j))) * S
                d.ellipse((gx - r, gy - r, gx + r, gy + r), fill=(255, 240, 150))
def ringlight(d, x, y, r, on=True):
    d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 250, 230) if on else (90, 90, 90), width=int(r * 0.25)); d.line((x, y + r, x, y + r + 500), fill=(60, 60, 60), width=14)
def planebg():
    im = grad((215, 215, 220), (180, 180, 190)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(90, 90, 110))
    for i in range(3): d.rounded_rectangle((90 + i * 330, 760, 230 + i * 330, 880), 50, fill=(150, 200, 240), outline=(120, 120, 130), width=8)
    return im
SCENES = [dict(k='intro', t=0.0, title='FULL GLAM'), dict(k='plane', t=T(1), title='THE TEAM PLANE'), dict(k='tunnel', t=T(5), title='THE TUNNEL'),
 dict(k='forty', t=T(11), title='FORTY POINTS'), dict(k='pre', t=T(12), title='PREGAME'), dict(k='foul', t=T(16), title='THE FOUL'), dict(k='kiss', t=T(17), title='GAME WINNER'),
 dict(k='jc', t=T(18), title='JAMES CHARLES'), dict(k='series', t=T(21), title='THUNDER EDITION'), dict(k='fans', t=T(22), title='THE PARKING LOT'),
 dict(k='store', t=T(23), title='THE TEAM STORE'), dict(k='ft', t=T(24), title='FREE THROWS'), dict(k='xmas', t=T(25), title='BY CHRISTMAS'), dict(k='outro', t=T(26), title='YOU DECIDE')]
CT = court(TB, TO, name='OKLAHOMA CITY'); PL = planebg(); LR = lockerroom(TN)
BG = {s['k']: (PL if s['k'] == 'plane' else LR if s['k'] in ('pre', 'store') else CT) for s in SCENES}
def phone(d, x, y, s=1.0, txt='JAMES CHARLES'):
    d.rounded_rectangle((x - 70 * s, y - 120 * s, x + 70 * s, y + 120 * s), int(16 * s), fill=BK); d.rectangle((x - 58 * s, y - 100 * s, x + 58 * s, y + 100 * s), fill=(240, 150, 190))
    text(d, (x, y), "GRWM", F(FA, int(34 * s)), fill=WHITE, stroke=3)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'sga', 540, 0.64, glam=3, t=t, mouth='smug'); label(d, "SHAI. JAMES CHARLES. FULL GLAM.", WHITE, 880, 66)
    elif k == 'plane':
        d = P(img, 'sga', 540, 0.62, fb=1700, mouth='o' if t >= T(3) else 'smile'); phone(d, 760, 1250, 0.9)
        label(d, ["NUMBER 2 CAN'T SLEEP", "ONE TUTORIAL TURNS INTO TEN", "EVERY PALETTE ON THE INTERNET"][sum(t >= T(i) for i in (3, 4))], WHITE, 880, 70)
    elif k == 'tunnel':
        lvl = sum(t >= T(i) for i in (6, 7, 8)); d = P(img, 'sga', 540, 0.66, glam=max(1, lvl), t=t, mouth='smug')
        lab = ["A FULL BEAT", "CONTOUR", "HIGHLIGHT", "GLITTER", "WINGED LINER", "PHOTOGRAPHERS LOSE IT"][sum(t >= T(i) for i in (6, 7, 8, 9, 10))]
        label(d, lab, WHITE, 880, 84)
        if t >= T(10) and int(t * 6) % 2: d.rectangle((0, 900, W, H), fill=None, outline=WHITE, width=30)
    elif k == 'forty':
        d = P(img, 'sga', 540, 0.62, glam=3, t=t, mouth='laugh', arm_up=True); counter(d, "40 POINTS", (255, 200, 60), 900)
    elif k == 'pre':
        if t < T(13): d = P(img, 'sga', 540, 0.62, glam=3, t=t, mouth='smile'); board(d, [("NEVER", WHITE), ("BAREFACED AGAIN", TO)], 900)
        elif t < T(14): d = P(img, 'sga', 540, 0.62, glam=2, t=t, mouth='flat'); counter(d, "PREGAME: 3 HOURS", (255, 200, 60), 900)
        elif t < T(15): d = P(img, 'sga', 700, 0.6, glam=3, t=t, mouth='smile'); d = P(img, 'ch', 260, 0.6, mouth='flat'); ringlight(d, 470, 1150, 120); label(d, "CHET HOLDS THE RING LIGHT", WHITE, 880, 74)
        else: d = P(img, 'sga', 540, 0.62, glam=3, t=t, mouth='smile'); label(d, "STAFF LEARNS TO BLEND FOUNDATION", WHITE, 880, 62)
    elif k == 'foul':
        d = P(img, 'sga', 540, 0.62, glam=3, t=t, mouth='smug'); d.rounded_rectangle((760, 980, 1040, 1160), 10, fill=(220, 235, 245), outline=BK, width=6); label(d, "CHECKS HIS FACE IN THE BACKBOARD", WHITE, 880, 60)
    elif k == 'kiss':
        d = P(img, 'sga', 540, 0.62, glam=3, t=t, mouth='o', arm_up=True)
        for i in range(3): hx = 700 + i * 70 + (t - T(17)) * 80; hy = 1100 - i * 60; d.ellipse((hx - 30, hy - 24, hx, hy + 6), fill=(240, 80, 120)); d.ellipse((hx, hy - 24, hx + 30, hy + 6), fill=(240, 80, 120)); d.polygon([(hx - 29, hy - 4), (hx + 29, hy - 4), (hx, hy + 34)], fill=(240, 80, 120))
        label(d, "SHOT? OR SETTING SPRAY?", WHITE, 880, 80)
    elif k == 'jc':
        if t < T(19): d = P(img, 'jc', 540, 0.62, mouth='smile'); label(d, "JAMES CHARLES. COURTSIDE.", WHITE, 880, 78)
        elif t < T(20): d = P(img, 'sga', 300, 0.56, glam=3, t=t, mouth='smug', arm_up=True); d = P(img, 'jc', 800, 0.56, mouth='yell', arm_up=True); bubble(d, 800, 990, 380, 110, "HI SISTERS!", 54)
        else: d = P(img, 'jc', 540, 0.6, mouth='smile'); label(d, "THE ARENA GOES SILENT", WHITE, 880, 80)
    elif k == 'series':
        d = P(img, 'jc', 380, 0.58, mouth='smile', arm_up=True); phone(d, 780, 1300, 1.2); label(d, "GET READY WITH ME: THUNDER EDITION", WHITE, 880, 56)
    elif k == 'fans':
        for i, x in enumerate((220, 540, 860)): P(img, 'f%d' % i, x, 0.46, fb=1900, glam=3, t=t, mouth='smile')
        d = ImageDraw.Draw(img); label(d, "MAKEUP IN THE PARKING LOT", WHITE, 880, 74)
    elif k == 'store':
        board(d, [("EYELINER: SOLD OUT", TO), ("JERSEYS: PLENTY", WHITE)], 1000)
    elif k == 'ft':
        d = P(img, 'sga', 540, 0.62, glam=3, t=t, mouth='flat'); label(d, "FREE THROW ROUTINE: FULL TOUCH UP", WHITE, 880, 58)
    elif k == 'xmas':
        d = P(img, 'sga', 540, 0.62, glam=3, t=t, mouth='laugh', arm_up=True)
        if t < T(25) + 3: counter(d, "SCORING LEADER", (255, 200, 60), 900)
        else: label(d, "FOUNDATION NEVER CRACKED", WHITE, 880, 74)
    elif k == 'outro':
        d = P(img, 'sga', 540, 0.6, glam=3, t=t, mouth='smug'); vote2(d, "SHOULD EVERY NBA PLAYER WEAR CONTOUR?", "YES", "NO")
