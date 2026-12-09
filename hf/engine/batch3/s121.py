T = lambda i: SENT[i][0]
JT = (0, 103, 120); JG = (215, 162, 42); BK = (20, 20, 20); THS = (80, 52, 36); BUT = (255, 225, 110)
CHARS['th'] = player('12', THS, JT, numcol=WHITE, stroke=BK, pants=WHITE, hair=(20, 15, 10), style='short', beard='mustache', trim=JG)
CHARS['lc'] = coach((235, 200, 180), BK, hair=(110, 80, 50), style='short', pants=BK)
CHARS['tl'] = player('16', (240, 205, 185), JT, numcol=WHITE, stroke=BK, pants=WHITE, hair=(230, 200, 140), style='swoop', beard='full', trim=JG)
CHARS['tr'] = coach((200, 150, 110), JT, hair=(40, 30, 20), style='short', pants=BK)
CHARS['wr'] = player('11', (120, 80, 55), JT, numcol=WHITE, stroke=BK, pants=WHITE, hair=(20, 15, 10), style='short', trim=JG)
CHARS['cbk'] = player('24', (200, 150, 110), (60, 80, 140), numcol=WHITE, stroke=BK, pants=(200, 200, 205), hair=(40, 30, 20), style='short')
SCENES = [dict(k='intro', t=0.0, title='BUTTERED UP'), dict(k='both', t=T(1), title='TWO-WAY PLAYER'), dict(k='raw', t=T(4), title='WEEK 3'),
 dict(k='fix', t=T(5), title='THE TRAINERS'), dict(k='butter', t=T(9), title='THE KITCHEN'), dict(k='glow', t=T(12), title='WARMUPS'),
 dict(k='coen', t=T(15), title='LIAM COEN'), dict(k='tl', t=T(16), title='TREVOR LAWRENCE'), dict(k='slip', t=T(17), title='SLIPPERY'),
 dict(k='order', t=T(19), title='THE ORDER'), dict(k='outro', t=T(20), title='YOU DECIDE')]
FIELD = stadium(JT, JG); LOCK = lockerroom((0, 80, 95))
KIT = Image.new('RGBA', (W, H), (235, 230, 215, 255)); _d = ImageDraw.Draw(KIT); _d.rectangle((0, 1450, W, H), fill=(170, 150, 120)); _d.rectangle((640, 1050, 1020, 1450), fill=(230, 230, 235), outline=BK, width=8)
BG = dict(intro=FIELD, both=FIELD, raw=LOCK, fix=LOCK, butter=KIT, glow=FIELD, coen=LOCK, tl=FIELD, slip=FIELD, order=LOCK, outro=FIELD)
def stick(d, x, y, s=1.0, a=0):
    d.rounded_rectangle((x - 22 * s, y - 50 * s, x + 22 * s, y + 50 * s), int(8 * s), fill=BUT, outline=(170, 130, 40), width=max(2, int(4 * s)))
def TH(img, x, sc=0.62, fb=None, bare=False, raw=False, butter=False, glow=False, **kw):
    fb = FB if fb is None else fb; d = P(img, 'th', x, sc, fb=fb, **kw)
    if bare and not kw.get('angle'):
        pts = chest_skin(d, x, fb, sc, THS)
        for (nx, ny) in pts:
            S = sc * 1.25
            if raw: d.ellipse((nx - 28 * S, ny - 28 * S, nx + 28 * S, ny + 28 * S), fill=(220, 70, 70))
            if butter: d.ellipse((nx - 40 * S, ny - 30 * S, nx + 40 * S, ny + 30 * S), fill=BUT, outline=(170, 130, 40), width=3)
        if glow:
            hx, hy, S = sp(x, fb, sc, 450, 600)
            for k in range(8): a = k * 0.785 + 0.3; d.line((hx + math.cos(a) * 340 * S, hy + math.sin(a) * 340 * S, hx + math.cos(a) * 420 * S, hy + math.sin(a) * 420 * S), fill=(255, 240, 150), width=max(3, int(8 * S)))
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = TH(img, 400, 0.62, bare=True, butter=True, mouth='smile'); stick(d, 800, 1250, 2.0); label(d, "TRAVIS HUNTER: A STICK PER NIPPLE", WHITE, 880, 62)
    elif k == 'both':
        if t < T(3): d = TH(img, 540, 0.64, mouth='smile', arm_up=True); label(d, "OFFENSE AND DEFENSE", WHITE, 880, 80)
        else: d = TH(img, 540, 0.64, mouth='o'); sweat(d, 540, FB, 0.64, t, (150, 210, 255), n=8); label(d, "TWICE THE RUNNING. TWICE THE SWEAT.", WHITE, 880, 58)
    elif k == 'raw':
        d = TH(img, 540, 0.64, bare=True, raw=True, mouth='o', eyes='wide'); label(d, "RAW NIPPLES", (255, 120, 120), 880, 90)
    elif k == 'fix':
        d = P(img, 'tr', 250, 0.52, fb=1880, mouth='flat', arm_up=True); d = TH(img, 720, 0.6, bare=True, raw=True, mouth='flat')
        if t < T(6): d.rounded_rectangle((120, 1150, 300, 1300), 30, fill=(230, 220, 190), outline=BK, width=5); text(d, (210, 1225), "VASELINE", F(FA, 34), fill=BK, stroke=0); label(d, "TRY VASELINE", WHITE, 880, 84)
        elif t < T(7): label(d, "IT MELTED", (255, 200, 60), 880, 90)
        elif t < T(8): label(d, "TRY BANDAGES", WHITE, 880, 84)
        else:
            for i in range(2): bx = 720 + (i * 2 - 1) * 200 + (t - T(8)) * 300 * (i * 2 - 1); d.rounded_rectangle((bx - 40, 1000 - (t - T(8)) * 200, bx + 40, 1040 - (t - T(8)) * 200), 10, fill=(240, 200, 170), outline=BK, width=4)
            label(d, "THEY FLEW OFF", WHITE, 880, 90)
    elif k == 'butter':
        if t < T(10): d = TH(img, 330, 0.6, bare=True, raw=True, mouth='smug', arm_up=True); stick(d, 520, 1150, 1.3); stick(d, 580, 1150, 1.3); label(d, "TWO STICKS OF BUTTER", WHITE, 880, 84)
        else: d = TH(img, 400, 0.64, bare=True, butter=True, mouth='smile'); label(d, "ONE ON THE LEFT" if t < T(11) else "ONE ON THE RIGHT", BK if False else WHITE, 880, 84)
    elif k == 'glow':
        d = TH(img, 540, 0.64, bare=True, butter=True, glow=True, mouth='laugh', arm_up=True)
        if t < T(13): label(d, "GLOWING LIKE A ROTISSERIE CHICKEN", (255, 220, 120), 880, 60)
        else: stamp(img, "NO CHAFING", 540, 1080, T(13), t, size=110); d = ImageDraw.Draw(img)
    elif k == 'coen':
        d = P(img, 'lc', 300, 0.58, mouth='smile' if t < T(15) + 2.2 else 'o', arm_up=t < T(15) + 2.2)
        if t >= T(15) + 2.2:
            for i in range(3): x = 640 + i * 130; d.ellipse((x - 60, 1560 - i * 30, x + 60, 1600 - i * 30), fill=(210, 160, 90), outline=BK, width=4)
            label(d, "SMELLS LIKE A PANCAKE HOUSE", WHITE, 880, 68)
        else: label(d, "COEN IS THRILLED", WHITE, 880, 84)
    elif k == 'tl':
        dread_hair(d, 540, FB, 0.64, length=240, col=(225, 195, 135)); d = P(img, 'tl', 540, 0.64, mouth='o', eyes='side_l'); drip(d, 575, 1235, t, (180, 210, 255), 1.4); label(d, "LAWRENCE IS HUNGRY IN THE HUDDLE", WHITE, 880, 62)
    elif k == 'slip':
        if t < T(18):
            p = min(1, (t - T(17)) / 1.2); d = TH(img, 400, 0.6, bare=True, butter=True, mouth='laugh', arm_up=True); P(img, 'wr', int(750 + p * 250), 0.56, angle=int(-p * 40), mouth='o'); d = ImageDraw.Draw(img)
            label(d, "CELEBRATIONS: SLID RIGHT OFF", WHITE, 880, 68)
        else: d = TH(img, 330, 0.6, bare=True, butter=True, mouth='smug'); d = P(img, 'cbk', 780, 0.56, mouth='o', eyes='wide', arm_up=True); label(d, "CORNERS CAN'T GRAB HIM", WHITE, 880, 74)
    elif k == 'order':
        for i in range(12): stick(d, 180 + (i % 6) * 145, 1250 + (i // 6) * 160, 1.4)
        counter(d, "BUTTER ORDER: 400 / WEEK", JG, y0=1000); label(d, "THE JAGUARS PLACE AN ORDER", WHITE, 880, 70)
    elif k == 'outro':
        d = TH(img, 330, 0.56, bare=True, butter=True, mouth='smile'); stick(d, 780, 1350, 2.0)
        vote2(d, "STICKS FOR OVERTIME?", "TWO MORE", "A WHOLE TUB")
