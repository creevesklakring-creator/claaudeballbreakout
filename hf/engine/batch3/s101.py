T = lambda i: SENT[i][0]
RB = (0, 53, 148); RY = (255, 209, 0); SKW = (235, 200, 175)
CHARS['pm'] = coach((228, 178, 140), (228, 178, 140), hair=(160, 115, 70), style='swoop', beard='full', pants=(70, 70, 80))
CHARS['pms'] = coach((228, 178, 140), (30, 30, 35), hair=(160, 115, 70), style='swoop', beard='full', pants=(70, 70, 80))
CHARS['ms'] = player('9', SKW, RB, numcol=WHITE, stroke=RY, pants=WHITE, hair=(100, 70, 40), style='short', beard='full', trim=RY)
CHARS['msr'] = coach(SKW, (150, 130, 190), hair=(100, 70, 40), style='short', beard='full', pants=(150, 130, 190))
CHARS['sv'] = coach((235, 200, 175), RB, hair=(110, 80, 50), style='swoop', pants=(40, 40, 45))
CHARS['sb'] = player('13', (235, 200, 175), RB, numcol=WHITE, stroke=RY, pants=WHITE, hair=(185, 145, 90), style='short', beard='mustache', trim=RY)
_P0 = P
def P(img, key, x, sc=0.62, fb=None, **kw):
    fb2 = FB if fb is None else fb; d = _P0(img, key, x, sc, fb=fb2, **kw)
    if key in ('pm', 'pms') and not kw.get('angle', 0):
        pts = [sp(x, fb2, sc, px, py)[:2] for px, py in ((300, 150), (340, 70), (430, 30), (540, 45), (600, 100), (560, 90), (480, 85), (400, 110), (330, 170))]
        d.polygon(pts, fill=(160, 115, 70), outline=(100, 70, 40))
        S = sp(x, fb2, sc, 0, 0)[2]; d.arc([*sp(x, fb2, sc, 400, 50)[:2], *sp(x, fb2, sc, 520, 120)[:2]], 180, 330, fill=(110, 78, 45), width=max(2, int(5 * S)))
    return d
SCENES = [dict(k='intro', t=0.0, title='THE BELLY SLAP'), dict(k='gd', t=T(1), title='COLLEGE GAMEDAY'), dict(k='foam', t=T(3), title='THE AFTERMATH'),
 dict(k='kitchen', t=T(5), title='MEANWHILE'), dict(k='slap', t=T(8), title='THE SLAPPING'), dict(k='all', t=T(13), title='ALL DAY'),
 dict(k='mcvay', t=T(16), title='SEAN MCVAY'), dict(k='duo', t=T(18), title='THE BONGO DUO'), dict(k='td', t=T(20), title='GAME TIME'), dict(k='outro', t=T(22), title='YOU DECIDE')]
FIELD = stadium(RB, RY); LOCK = lockerroom((10, 40, 100))
def gd_bg():
    im = grad((120, 180, 235), (200, 225, 245)); d = ImageDraw.Draw(im); d.rectangle((0, 1450, W, H), fill=(110, 150, 80))
    rnd = random.Random(4)
    for i in range(40):
        x = rnd.uniform(0, W); y = rnd.uniform(1020, 1300); c = rnd.choice([(235, 200, 175), (110, 72, 50), (190, 140, 105)])
        d.ellipse((x - 28, y - 28, x + 28, y + 28), fill=c, outline=(20, 20, 20), width=3); d.rectangle((x - 30, y + 26, x + 30, y + 90), fill=rnd.choice([(200, 40, 40), (40, 80, 160), (240, 200, 40)]))
    d.rectangle((0, 1300, W, 1450), fill=(60, 60, 70)); return im
def kitchen():
    im = grad((245, 230, 200), (225, 205, 170)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(180, 140, 100))
    for i in range(4): d.rectangle((40 + i * 260, 700, 260 + i * 260, 900), fill=(200, 160, 110), outline=(120, 90, 60), width=6)
    return im
def bus():
    im = grad((60, 60, 70), (40, 40, 48)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(70, 70, 80))
    for i in range(3): d.rounded_rectangle((90 + i * 330, 760, 240 + i * 330, 900), 30, fill=(150, 200, 240), outline=(100, 100, 110), width=8)
    return im
GD = gd_bg(); KIT = kitchen(); BUS = bus()
BG = dict(intro=GD, gd=GD, foam=GD, kitchen=KIT, slap=KIT, all=KIT, mcvay=LOCK, duo=FIELD, td=FIELD, outro=FIELD)
def chesthair(d, cx, fb, sc, foam=False, t=0):
    rnd = random.Random(7)
    for _ in range(45):
        x, y, S = sp(cx, fb, sc, 450 + rnd.uniform(-120, 120), rnd.uniform(620, 860)); d.arc((x - 10 * S, y - 10 * S, x + 10 * S, y + 10 * S), 0, 270, fill=(120, 85, 50), width=max(2, int(4 * S)))
    if foam:
        for i in range(8):
            x, y, S = sp(cx, fb, sc, 400 + (i % 4) * 35, 600 + i * 35 + (t * 60 % 40)); r = (24 + (i % 3) * 8) * S; d.ellipse((x - r, y - r, x + r, y + r), fill=(250, 248, 235), outline=(200, 190, 150), width=2)
def PM(img, x, sc=0.62, fb=None, foam=False, t=0, **kw):
    fb = FB if fb is None else fb; d = P(img, 'pm', x, sc, fb=fb, **kw); chesthair(d, x, fb, sc, foam, t); return d
def can(d, x, y, s=1.0, ang=0):
    pts = [(-28, -60), (28, -60), (28, 60), (-28, 60)]; ca, sa = math.cos(ang), math.sin(ang)
    d.polygon([(x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s) for px, py in pts], fill=(200, 205, 215), outline=(20, 20, 20)); d.ellipse((x - 20 * s, y - 20 * s, x + 20 * s, y + 20 * s), fill=(60, 140, 200))
def belly(d, cx, fb, sc, red=0.0, hand=False, jersey=False):
    x, y, S = sp(cx, fb, sc, 450, 895); c = tuple(int(a + (b - a) * red) for a, b in zip(SKW, (235, 80, 80)))
    d.ellipse((x - 110 * S, y - 55 * S, x + 110 * S, y + 55 * S), fill=c, outline=(20, 20, 20), width=max(2, int(4 * S)))
    if hand:
        hc = (200, 30, 40); S = S * 0.6; y = y + 15 * S; d.ellipse((x - 40 * S, y - 25 * S, x + 30 * S, y + 45 * S), fill=hc)
        for i in range(4): d.rounded_rectangle((x - 40 * S + i * 18 * S, y - 75 * S, x - 28 * S + i * 18 * S, y - 15 * S), int(6 * S), fill=hc)
        d.rounded_rectangle((x + 25 * S, y - 10 * S, x + 70 * S, y + 5 * S), int(6 * S), fill=hc)
def SLAP(img, key, x, sc, t, fb=None, red=0.0, hand=False, **kw):
    fb = FB if fb is None else fb; up = int(t * 5) % 2 == 0; d = P(img, key, x, sc, fb=fb, arm_up=up, **kw); belly(d, x, fb, sc, red, hand)
    if not up: hx, hy, S = sp(x, fb, sc, 520, 890); d.ellipse((hx - 42 * S, hy - 40 * S, hx + 42 * S, hy + 40 * S), fill=CHARS[key]['skin'], outline=(20, 20, 20), width=max(2, int(5 * S)))
    return d, not up
def tv(d, x, y, w, h):
    d.rectangle((x - w / 2, y - h / 2, x + w / 2, y + h / 2), fill=(15, 15, 20), outline=(60, 60, 70), width=10); d.rectangle((x - w / 2 + 16, y - h / 2 + 16, x + w / 2 - 16, y + h / 2 - 16), fill=(120, 180, 235))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = PM(img, 290, 0.6, mouth='o', arm_up=True); x, y, S = sp(290, FB, 0.6, 680, 200); can(d, x, y - 40, 1.1, 2.6)
        d, hit = SLAP(img, 'ms', 790, 0.6, t, mouth='laugh', eyes='sleep', red=0.4)
        if hit: text(d, (790, 1180), "SLAP!", F(FL, 70), fill=RY, stroke=7)
        label(d, "SHOTGUN. BELLY SLAP.", RY, 880, 84)
    elif k == 'gd':
        if t < T(2): d = P(img, 'pms', 540, 0.62, mouth='yell', arm_up=True); label(d, "9 AM. COLLEGE GAMEDAY.", WHITE, 880, 80)
        else:
            d = PM(img, 540, 0.62, mouth='o', arm_up=True); x, y, S = sp(540, FB, 0.62, 680, 200); can(d, x, y - 40, 1.2, 2.6)
            if t >= T(2) + 2.2: counter(d, "CHUG TIME: 4 SEC", (80, 230, 120), 860, 640)
            else: label(d, "SHIRT OFF. KEY IN THE CAN.", WHITE, 880, 76)
    elif k == 'foam':
        d = PM(img, 540, 1.0, fb=FB + 300, foam=True, t=t, mouth='o' if t >= T(4) else 'smile', eyes='sleep' if t >= T(4) else 'normal')
        if t < T(4): label(d, "FOAM IN THE CHEST HAIR", WHITE, 880, 80)
        else:
            text(d, (540, 880), "BUUUURP", F(FL, 130), fill=(160, 220, 90), stroke=10)
            for i, x in enumerate((140, 940)): car(d, x, 1700, (200, 60, 60), 1.0); text(d, (x, 1560), "WEE-OO", F(FL, 40), fill=(250, 80, 80) if int(t * 6 + i) % 2 else WHITE, stroke=5)
    elif k == 'kitchen':
        tv(d, 760, 1200, 460, 320); P(img, 'pm', 760, 0.24, fb=1350, mouth='o', arm_up=True); d = ImageDraw.Draw(img)
        d.rectangle((40, 1560, 560, 1600), fill=(140, 100, 60))
        lau = t >= T(6); d = P(img, 'msr', 300, 0.6, mouth='laugh' if lau else 'flat', eyes='sleep' if lau else 'side_r')
        d.chord((380, 1520, 540, 1620), 0, 180, fill=WHITE, outline=(20, 20, 20), width=5)
        if t >= T(7): x, y, S = mouthpt(300, FB, 0.6); drip(d, x - 10, y - 30, t, WHITE, S * 1.4); drip(d, x + 20, y - 30, t + 0.4, WHITE, S * 1.4)
        label(d, step(t, [(T(5), "STAFFORD. BATHROBE. CEREAL."), (T(6), "HE LOST IT"), (T(7), "MILK OUT THE NOSE")]), WHITE, 880, 72)
    elif k == 'slap':
        d, hit = SLAP(img, 'msr', 540, 0.68, t, mouth='laugh', eyes='sleep', red=min(1, (t - T(8)) / 6))
        n = sum(1 for i in (9, 10, 11) if t >= T(i))
        for i in range(n): text(d, (220 + i * 320, 1150 + (i % 2) * 70), "SLAP", F(FL, 90), fill=RY, stroke=8)
        label(d, "HE COULDN'T STOP" if t >= T(12) else "THE BELLY SLAPPING BEGAN", WHITE, 880, 76)
    elif k == 'all':
        if t < T(14): d, h = SLAP(img, 'msr', 540, 0.64, t, mouth='laugh', eyes='sleep', red=0.6); lab = "THROUGH BREAKFAST"
        elif t < T(15): img.paste(BUS); d, h = SLAP(img, 'ms', 540, 0.64, t, mouth='laugh', eyes='sleep', red=0.75); lab = "THROUGH THE TEAM BUS"
        else: img.paste(FIELD); d, h = SLAP(img, 'ms', 540, 0.64, t, mouth='laugh', eyes='sleep', red=1.0, hand=True); lab = "PERFECT RED HANDPRINT"
        label(d, lab, (235, 90, 90) if t >= T(15) else WHITE, 880, 80)
    elif k == 'mcvay':
        d = P(img, 'sv', 320, 0.6, mouth='o', eyes='side_r')
        if t < T(17): bubble(d, 320, 960, 640, 150, "\"WHAT'S SO FUNNY?\"", 56); d, h = SLAP(img, 'ms', 780, 0.6, t, mouth='laugh', eyes='sleep', red=1.0, hand=True)
        else:
            d, h = SLAP(img, 'ms', 780, 0.6, t, mouth='laugh', eyes='sleep', red=1.0, hand=True); d.rounded_rectangle((560, 1330, 650, 1480), 14, fill=(30, 30, 35), outline=(20, 20, 20), width=4); d.rectangle((570, 1345, 640, 1465), fill=(120, 180, 235))
            label(d, "POINTS AT PHONE. SLAPS HARDER.", WHITE, 880, 66)
    elif k == 'duo':
        bench(d, 1640)
        d, h = SLAP(img, 'sb', 330, 0.58, t + 0.1, mouth='laugh', eyes='sleep', red=0.6); d, h = SLAP(img, 'ms', 750, 0.58, t, mouth='laugh', eyes='sleep', red=1.0, hand=True)
        label(d, "STETSON JOINED IN" if t < T(19) else "BELLY BONGOS", RY, 880, 84)
    elif k == 'td':
        d, h = SLAP(img, 'ms', 540, 0.64, t, mouth='laugh', red=1.0, hand=True)
        if t < T(21): counter(d, "TOUCHDOWNS: 3", (80, 230, 120), 860, 640)
        else: label(d, "THE NEW CELEBRATION", RY, 880, 84)
    elif k == 'outro':
        d = PM(img, 300, 0.55, mouth='smile', arm_up=True); x, y, S = sp(300, FB, 0.55, 680, 200); can(d, x, y - 40, 1.0, 2.6)
        d, h = SLAP(img, 'ms', 780, 0.55, t, mouth='laugh', red=1.0, hand=True); vote(d, "MCAFEE SHOTGUN BEFORE EVERY RAMS GAME?")
