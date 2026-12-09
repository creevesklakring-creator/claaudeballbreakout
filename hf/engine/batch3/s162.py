T = lambda i: SENT[i][0]
MW = (12, 35, 64); MG = (120, 190, 32); BK = (20, 20, 20); AES = (100, 66, 46); BRC = (60, 140, 50); BRD = (35, 95, 35)
CHARS['ae'] = player('5', AES, MW, numcol=WHITE, stroke=MG, pants=MW, hair=(20, 15, 10), style='short', beard='mustache', trim=MG)
CHARS['aec'] = civ(AES, hair=(20, 15, 10), style='short', beard='mustache', outfit='shirt')
CHARS['lm'] = player('1', (165, 115, 82), MW, numcol=WHITE, stroke=MG, pants=MW, hair=(20, 15, 10), style='short', trim=MG)
CHARS['rg'] = player('27', (72, 48, 34), MW, numcol=WHITE, stroke=MG, pants=MW, hair=(20, 15, 10), style='short', beard='stubble', big=True, trim=MG)
CHARS['op'] = player('8', (200, 150, 110), (120, 30, 40), numcol=WHITE, stroke=BK, pants=(120, 30, 40), hair=(25, 18, 12), style='short')
CHARS['ref'] = civ((225, 190, 165), hair=(120, 90, 60), style='balding', outfit='shirt')
CHARS['nut'] = civ((235, 205, 185), hair=(150, 110, 70), style='swoop', outfit='shirt')
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
for _k in ('ae', 'lm', 'rg', 'op'): CHARS[_k]['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='THE GARDEN'), dict(k='bench', t=T(1), title='KNEE SURGERY'), dict(k='sprout', t=T(3), title='SPROUTS'),
 dict(k='half', t=T(5), title='HALFTIME'), dict(k='calm', t=T(6), title='NO PANIC'), dict(k='grow', t=T(8), title='BACK ON THE COURT'),
 dict(k='lm', t=T(12), title='LAMELO BALL'), dict(k='rg', t=T(13), title='RUDY GOBERT'), dict(k='nut', t=T(14), title='THE NUTRITION STAFF'),
 dict(k='def', t=T(15), title='THE DEFENDERS'), dict(k='ranch', t=T(17), title='RANCH'), dict(k='fans', t=T(18), title='MINNESOTA'),
 dict(k='store', t=T(20), title='THE TEAM STORE'), dict(k='xmas', t=T(21), title='BY CHRISTMAS'), dict(k='outro', t=T(22), title='YOU DECIDE')]
CT = court(MW, MG, name='MINNESOTA'); LR = lockerroom(MW)
BG = {s['k']: (LR if s['k'] in ('nut', 'store') else CT) for s in SCENES}
def broc(d, x, y, s=1.0):
    d.rectangle((x - 10 * s, y - 10 * s, x + 10 * s, y + 50 * s), fill=(150, 200, 110), outline=BRD)
    for (ox, oy, r) in ((0, -40, 32), (-30, -25, 26), (30, -25, 26), (-18, -55, 22), (18, -55, 22)):
        d.ellipse((x + (ox - r) * s, y + (oy - r) * s, x + (ox + r) * s, y + (oy + r) * s), fill=BRC, outline=BRD, width=max(2, int(3 * s)))
def AE(img, x, sc=0.62, fb=None, size=0.0, shirt=True, civ_=False, **kw):
    fb = FB if fb is None else fb; d = P(img, 'aec' if civ_ else 'ae', x, sc, fb=fb, **kw)
    if size > 0:
        pts = chest_skin(d, x, fb, sc, AES, nips=False); S = sc * 1.25
        for (nx, ny) in pts:
            if size < 0.35: d.line((nx, ny, nx, ny - 40 * S * size / 0.35), fill=(150, 200, 110), width=max(3, int(8 * S))); d.ellipse((nx - 12 * S, ny - 40 * S * size / 0.35 - 12 * S, nx + 12 * S, ny - 40 * S * size / 0.35 + 12 * S), fill=BRC)
            else: broc(d, nx, ny + 20 * S, S * size * 1.3)
    return d
def ranch(d, x, y, s=1.0):
    d.rounded_rectangle((x - 40 * s, y - 90 * s, x + 40 * s, y + 70 * s), int(14 * s), fill=(250, 250, 240), outline=BK, width=4); d.rectangle((x - 20 * s, y - 120 * s, x + 20 * s, y - 90 * s), fill=(60, 140, 60))
    text(d, (x, y), "RANCH", F(FA, int(24 * s)), fill=(60, 140, 60), stroke=0)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = AE(img, 540, 0.64, size=1.0, mouth='laugh', arm_up=True); label(d, "BROCCOLI. FROM HIS NIPPLES.", WHITE, 880, 76)
    elif k == 'bench':
        d = AE(img, 540, 0.58, fb=1800, civ_=True, mouth='flat'); d.rectangle((60, 1700, 1020, 1760), fill=MG, outline=BK, width=6); label(d, "NUMBER 5. STREET CLOTHES.", WHITE, 880, 78)
    elif k == 'sprout':
        d = AE(img, 540, 0.64, size=0.0 if t < T(3) + 1.0 else 0.25, mouth='o', eyes='wide'); label(d, "SOMETHING TICKLING" if t < T(4) else "TWO TINY SPROUTS", WHITE, 880, 84)
    elif k == 'half':
        d = AE(img, 540, 0.64, size=0.6, mouth='o', eyes='wide'); label(d, "FULL HEADS OF BROCCOLI", (120, 220, 90), 880, 80)
    elif k == 'calm':
        d = AE(img, 540, 0.64, size=0.6, mouth='smile')
        if t < T(7): label(d, "ANT DID NOT PANIC", WHITE, 880, 84)
        else: bubble(d, 540, 990, 440, 110, "THAT'S\nHEALTHY.", 54)
    elif k == 'grow':
        sz = 0.7 + 0.15 * sum(t >= T(i) for i in (9, 10, 11)); d = AE(img, 540, 0.64, size=sz, mouth='laugh', arm_up=t >= T(9))
        lab = ["IT GROWS EVEN FASTER", "EVERY BUCKET: A FLORET", "EVERY DUNK: A NEW STALK", "A FARMERS MARKET"][sum(t >= T(i) for i in (9, 10, 11))]; label(d, lab, WHITE, 880, 80)
    elif k == 'lm':
        d = AE(img, 740, 0.6, size=1.1, mouth='smile'); d = P(img, 'lm', 280, 0.58, mouth='o', arm_up=True); mx_, my_ = sp(280, FB, 0.58, 560, 470)[:2]; broc(d, mx_, my_, 0.6); label(d, "LAMELO EATS IT RAW", WHITE, 880, 84)
    elif k == 'rg':
        d = P(img, 'rg', 380, 0.62, mouth='smile'); d.ellipse((620, 1460, 960, 1560), fill=WHITE, outline=BK, width=6); d.ellipse((680, 1430, 820, 1520), fill=(200, 150, 80), outline=BK, width=4); broc(d, 880, 1510, 0.8)
        label(d, "GOBERT'S SIDE DISH", WHITE, 880, 84)
    elif k == 'nut':
        d = P(img, 'nut', 400, 0.58, mouth='smile'); d.rounded_rectangle((640, 1200, 980, 1600), 12, fill=WHITE, outline=BK, width=6); text(d, (810, 1260), "VEGGIE ORDER", F(FA, 36), fill=BK, stroke=0)
        d.line((660, 1300, 960, 1560), fill=(220, 40, 40), width=14); d.line((960, 1300, 660, 1560), fill=(220, 40, 40), width=14); label(d, "VEGETABLE ORDERS: CANCELED", WHITE, 880, 66)
    elif k == 'def':
        if t < T(16): d = AE(img, 300, 0.58, size=1.1, mouth='smug'); d = P(img, 'op', 780, 0.58, mouth='o', eyes='wide'); label(d, "DEFENDERS CAN'T STOP STARING", WHITE, 880, 68)
        else: d = AE(img, 300, 0.58, size=1.1, mouth='o'); d = P(img, 'op', 700, 0.58, mouth='smile', arm_up=True); d = P(img, 'ref', 980, 0.46, fb=1900, mouth='yell', arm_up=True); burst(d, 540, 1100, 1.2, "FOUL")
    elif k == 'ranch':
        d = AE(img, 380, 0.62, size=1.2, mouth='laugh'); ranch(d, 800, 1500, 1.4); label(d, "RANCH ON THE BENCH", WHITE, 880, 84)
    elif k == 'fans':
        for i, x in enumerate((220, 540, 860)):
            P(img, 'f%d' % i, x, 0.44, fb=1900, mouth='smile', arm_up=True); d = ImageDraw.Draw(img); hx, hy = sp(x, 1900, 0.44, 640, 560)[:2]; d.polygon([(hx, hy - 60), (hx - 14, hy + 40), (hx + 14, hy + 40)], fill=(240, 130, 30), outline=BK)
        label(d, "CARROT STICKS IN SOLIDARITY" if t < T(19) else "KIDS EATING THEIR VEGGIES", WHITE, 880, 72)
    elif k == 'store':
        for i in range(3): x = 260 + i * 280; d.rounded_rectangle((x - 110, 1400, x + 110, 1460), 30, fill=BRC, outline=BK, width=5); broc(d, x, 1400, 0.7)
        board(d, [("BROCCOLI HEADBANDS", WHITE), ("SOLD OUT", (255, 120, 100))], 1050)
    elif k == 'xmas':
        if t < T(21) + 3.0: d = AE(img, 540, 0.64, size=1.3, mouth='laugh', arm_up=True); counter(d, "BACK TO DROPPING 40", (120, 220, 90), 900)
        else: label(d, "TARGET CENTER: SALAD BAR", WHITE, 880, 78); [broc(d, 200 + i * 170, 1700, 1.3) for i in range(5)]
    elif k == 'outro':
        d = AE(img, 540, 0.62, size=1.3, mouth='smug'); vote2(d, "CHARGE ADMISSION TO THE GARDEN?", "YES", "NO")
