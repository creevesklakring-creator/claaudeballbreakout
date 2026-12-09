T = lambda i: SENT[i][0]
SXB = (0, 107, 182); SXR = (237, 23, 76); BK = (20, 20, 20); JES = (78, 50, 35); LBS = (110, 72, 50); SWT = (150, 210, 245)
CHARS['lb'] = player('', LBS, SXB, numcol=WHITE, stroke=SXR, pants=SXB, hair=(25, 20, 16), style='short', beard='full', trim=SXR)
CHARS['je'] = player('21', JES, SXB, numcol=WHITE, stroke=SXR, pants=SXB, hair=(20, 15, 10), style='short', beard='stubble', big=True, trim=SXR)
CHARS['tm'] = player('0', (100, 66, 46), SXB, numcol=WHITE, stroke=SXR, pants=SXB, hair=(20, 15, 10), style='short', beard='mustache', trim=SXR)
CHARS['jb'] = player('', (85, 56, 40), SXB, numcol=WHITE, stroke=SXR, pants=SXB, hair=(20, 15, 10), style='short', beard='full', trim=SXR)
CHARS['vj'] = player('', (95, 62, 44), SXB, numcol=WHITE, stroke=SXR, pants=SXB, hair=(20, 15, 10), style='short', trim=SXR)
CHARS['doc'] = civ((235, 205, 185), hair=(120, 90, 60), style='balding', outfit='shirt')
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
for _k in ('lb', 'je', 'tm', 'jb', 'vj'): CHARS[_k]['bball'] = True
CHARS['jes'] = civ(JES, hair=(20, 15, 10), style='short', beard='stubble', outfit='shirt')
SCENES = [dict(k='intro', t=0.0, title='ELECTROLYTES'), dict(k='philly', t=T(1), title='PHILADELPHIA'), dict(k='old', t=T(3), title='SEASON 24'),
 dict(k='jersey', t=T(5), title='JOEL EMBIID'), dict(k='lick', t=T(7), title='NO HESITATION'), dict(k='silent', t=T(9), title='THE LOCKER ROOM'),
 dict(k='35', t=T(11), title='THE NEXT NIGHT'), dict(k='daily', t=T(12), title='EVERY GAME'), dict(k='team', t=T(14), title='THE SUPPLY'),
 dict(k='des', t=T(17), title='LOAD MANAGEMENT'), dict(k='doc', t=T(23), title='THE MEDICAL STAFF'), dict(k='fans', t=T(24), title='THE FANS'),
 dict(k='xmas', t=T(25), title='BY CHRISTMAS'), dict(k='outro', t=T(26), title='YOU DECIDE')]
CT = court(SXB, SXR, name='PHILADELPHIA'); LR = lockerroom(SXB)
BG = {s['k']: (CT if s['k'] in ('intro', '35', 'fans', 'xmas', 'outro', 'old') else LR) for s in SCENES}
def belly(d, x, sc, fb=None, sweat_=True, sparkle=False, t=0, skin=JES):
    fb = FB if fb is None else fb; cx, cy, S = sp(x, fb, sc, 450, 880)
    d.rounded_rectangle((cx - 110 * S, cy - 50 * S, cx + 110 * S, cy + 42 * S), int(20 * S), fill=skin, outline=BK, width=4)
    d.ellipse((cx - 18 * S, cy - 14 * S, cx + 18 * S, cy + 14 * S), fill=SWT if sweat_ else (50, 32, 22), outline=(40, 30, 25), width=3)
    if sweat_: d.ellipse((cx - 8 * S, cy - 8 * S, cx, cy - 2 * S), fill=WHITE)
    if sparkle:
        for i in range(4):
            a = t * 3 + i * 1.57; px, py = cx + math.cos(a) * 70 * S, cy + math.sin(a) * 45 * S
            d.polygon([(px, py - 18), (px + 6, py), (px, py + 18), (px - 6, py)], fill=(255, 250, 200)); d.polygon([(px - 18, py), (px, py + 6), (px + 18, py), (px, py - 6)], fill=(255, 250, 200))
    return cx, cy
def JE(img, x, sc=0.62, fb=None, lift=True, sweat_=True, sparkle=False, t=0, key='je', skin=JES, **kw):
    d = P(img, key, x, sc, fb=fb, **kw)
    if lift: belly(d, x, sc, fb, sweat_, sparkle, t, skin)
    return d
def tongue(d, x, fb, sc):
    tx, ty, S = sp(x, fb, sc, 450, 380); d.rounded_rectangle((tx - 22 * S, ty - 10 * S, tx + 22 * S, ty + 70 * S), int(22 * S), fill=(230, 110, 130), outline=BK, width=3)
def drops(d, x, y, t, n=6):
    for i in range(n):
        yy = y + ((t * 300 + i * 70) % 300); xx = x - 120 + i * 48
        d.polygon([(xx, yy - 22), (xx - 12, yy), (xx + 12, yy)], fill=SWT); d.ellipse((xx - 12, yy - 12, xx + 12, yy + 12), fill=SWT)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = JE(img, 760, 0.6, mouth='o', eyes='wide'); d = P(img, 'lb', 300, 0.56, fb=1880, mouth='o'); tongue(d, 300, 1880, 0.56)
        label(d, "LEBRON. EMBIID. BELLY BUTTON SWEAT.", WHITE, 880, 62)
    elif k == 'philly':
        d = P(img, 'lb', 540, 0.62, mouth='smile', arm_up=t >= T(2)); label(d, "LEBRON IS A SIXER" if t >= T(2) else "PHILADELPHIA", WHITE, 880, 90)
    elif k == 'old':
        d = P(img, 'lb', 540, 0.62, mouth='flat')
        if t < T(4): counter(d, "SEASON 24", (255, 200, 60), 900); d.rounded_rectangle((150, 1450, 400, 1650), 16, fill=(180, 220, 245), outline=BK, width=6); text(d, (275, 1550), "ICE", F(FA, 60), fill=BK, stroke=0)
        else: counter(d, "CRYOTHERAPY: NOTHING", (255, 120, 100), 900)
    elif k == 'jersey':
        d = JE(img, 540, 0.64, lift=t >= T(5) + 3, mouth='smile', sweat_=t >= T(6)); sweat(d, 540, FB, 0.64, t)
        if t >= T(6): cx, cy = sp(540, FB, 0.64, 450, 880)[:2]; d.ellipse((cx - 90, cy - 90, cx + 90, cy + 90), outline=(255, 220, 60), width=8)
        label(d, "NUMBER 21. DOUBLE OVERTIME." if t < T(6) else "A TINY POOL OF SWEAT", WHITE, 880, 74)
    elif k == 'lick':
        d = JE(img, 720, 0.6, mouth='flat', sweat_=t < T(8) + 1.0); cx, cy = sp(720, FB, 0.6, 450, 880)[:2]
        d = P(img, 'lb', 360, 0.56, fb=int(cy + 380), mouth='o'); tongue(d, 360, int(cy + 380), 0.56)
        label(d, "NO HESITATION" if t < T(8) else "LICKED IT CLEAN", WHITE, 880, 90)
    elif k == 'silent':
        d = JE(img, 720, 0.6, sweat_=False, mouth='o', eyes='wide'); d = P(img, 'lb', 300, 0.56, mouth='smug')
        label(d, "EMBIID FROZE" if t < T(10) else "THE LOCKER ROOM GOES SILENT", WHITE, 880, 74)
    elif k == '35':
        d = P(img, 'lb', 540, 0.62, mouth='laugh', arm_up=True); counter(d, "35 POINTS. AGE 41.", (255, 200, 60), 900)
    elif k == 'daily':
        if t < T(13): d = P(img, 'lb', 540, 0.62, mouth='smug'); board(d, [("EVERY", WHITE), ("SINGLE GAME", SXR)], 900)
        else: d = P(img, 'lb', 540, 0.62, mouth='smile'); board(d, [("HE CALLS IT HIS", WHITE), ("ELECTROLYTES", SWT)], 900)
    elif k == 'team':
        if t < T(15): d = P(img, 'jes', 540, 0.62, mouth='flat'); sweat(d, 540, FB, 0.62, t); drops(d, 540, 1300, t); label(d, "FULL SWEATSUIT. BUILD THE SUPPLY.", WHITE, 880, 62)
        elif t < T(16):
            d = P(img, 'tm', 300, 0.56, mouth='smile'); d.rounded_rectangle((640, 1480, 940, 1780), 20, fill=(200, 200, 205), outline=BK, width=6)
            for i in range(4): d.line((680, 1530 + i * 60, 900, 1530 + i * 60), fill=(230, 80, 40), width=12)
            label(d, "MAXEY CRANKS THE HEATER", WHITE, 880, 78)
        else: d = P(img, 'jb', 540, 0.62, mouth='flat', arm_up=True); d.rectangle((760, 1250, 1040, 1550), fill=WHITE, outline=BK, width=5); label(d, "JAYLEN BROWN HOLDS THE TOWEL", WHITE, 880, 70)
    elif k == 'des':
        if t < T(18): d = P(img, 'lb', 540, 0.62, mouth='o', eyes='wide'); sweat(d, 540, FB, 0.62, t); label(d, "EMBIID SITS. LOAD MANAGEMENT.", WHITE, 880, 66)
        elif t < T(20): d = JE(img, 720, 0.58, key='vj', sweat_=False, skin=(95, 62, 44), mouth='o', eyes='wide'); d = P(img, 'lb', 300, 0.56, mouth='flat'); label(d, "VJ EDGECOMBE: NOTHING", WHITE, 880, 78)
        elif t < T(22): d = P(img, 'lb', 540, 0.62, mouth='o', eyes='wide'); d.rounded_rectangle((720, 1250, 820, 1450), 14, fill=(60, 140, 230), outline=BK, width=5); label(d, "SPORTS DRINK? HE THREW UP", WHITE, 880, 72)
        else: d = P(img, 'lb', 540, 0.62, mouth='yell'); bubble(d, 540, 990, 440, 110, "IT HAS TO\nBE EMBIID.", 52)
    elif k == 'doc':
        d = P(img, 'doc', 300, 0.56, mouth='flat'); d = JE(img, 760, 0.58, mouth='smile'); d.rounded_rectangle((400, 1380, 520, 1560), 10, fill=(240, 245, 250), outline=BK, width=5); text(d, (460, 1470), "OZ", F(FA, 44), fill=BK, stroke=0)
        label(d, "SWEAT MEASURED IN OUNCES", WHITE, 880, 76)
    elif k == 'fans':
        for i, x in enumerate((220, 540, 860)): P(img, 'f%d' % i, x, 0.42, fb=1900, mouth='laugh', arm_up=True)
        d = ImageDraw.Draw(img); d.rounded_rectangle((330, 1080, 750, 1260), 12, fill=WHITE, outline=BK, width=6); text(d, (540, 1170), "LICK IT, LEBRON", F(FA, 56), fill=SXR, stroke=0)
    elif k == 'xmas':
        if t < T(25) + 3.2: d = P(img, 'lb', 540, 0.62, mouth='laugh', arm_up=True); counter(d, "PLAYING LIKE HE'S 25", (255, 200, 60), 900)
        else: d = JE(img, 540, 0.62, sweat_=False, sparkle=True, t=t, mouth='smug'); label(d, "SO CLEAN IT SQUEAKS", WHITE, 880, 84)
    elif k == 'outro':
        d = P(img, 'lb', 540, 0.6, mouth='smug'); vote2(d, "WILL LEBRON EVER RETIRE?", "YES", "NEVER")
