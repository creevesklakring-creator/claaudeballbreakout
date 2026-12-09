T = lambda i: SENT[i][0]
VP = (79, 38, 131); VG = (255, 198, 47); BUT = (250, 220, 90); SKW = (240, 205, 185)
CHARS['jj'] = player('18', (110, 72, 50), VP, numcol=WHITE, stroke=VG, pants=WHITE, hair=(20, 15, 10), style='short', beard='mustache', trim=VG)
CHARS['tw'] = coach(SKW, (170, 40, 40), hair=(225, 225, 225), style='short', pants=(60, 70, 100))
CHARS['tws'] = coach(SKW, SKW, hair=(225, 225, 225), style='short', pants=(60, 70, 100))
CHARS['tws']['shirt'] = SKW
CHARS['koc'] = coach((235, 200, 175), VP, hair=(110, 80, 50), style='short', pants=(40, 40, 45))
CHARS['km'] = coach((125, 85, 60), (40, 40, 50), hair=(20, 15, 10), style='short', pants=(40, 40, 50))
CHARS['fan'] = civ((225, 190, 160), hair=(130, 100, 60), style='short', beard='full', outfit='shirt')
CHARS['jd0'] = civ((235, 200, 175), hair=(160, 130, 90), style='swoop', outfit='suit')
CHARS['jd1'] = civ((110, 72, 50), hair=(20, 15, 10), style='short', outfit='suit')
SCENES = [dict(k='intro', t=0.0, title='THE BUTTER TWERK-OFF'), dict(k='walz', t=T(1), title='TIM WALZ'), dict(k='vats', t=T(3), title='HALFTIME'),
 dict(k='jj', t=T(6), title='JEFFERSON GOES FIRST'), dict(k='walz2', t=T(10), title='WALZ STEPS UP'), dict(k='slide', t=T(16), title='THE FIELD'),
 dict(k='kyler', t=T(18), title='KYLER MURRAY'), dict(k='tie', t=T(20), title='THE JUDGES'), dict(k='outro', t=T(23), title='YOU DECIDE')]
FIELD = stadium(VP, VG); LOCK = lockerroom((50, 25, 80))
BG = dict(intro=FIELD, walz=LOCK, vats=FIELD, jj=FIELD, walz2=FIELD, slide=FIELD, kyler=LOCK, tie=FIELD, outro=FIELD)
def glasses(d, cx, fb, sc, butter=False):
    S = sp(cx, fb, sc, 0, 0)[2]
    for s2 in (-1, 1):
        x, y, _ = sp(cx, fb, sc, 450 + s2 * 80, 340); r = 56 * S
        if butter: d.ellipse((x - r, y - r, x + r, y + r), fill=BUT)
        d.ellipse((x - r, y - r, x + r, y + r), outline=(30, 30, 30), width=max(2, int(7 * S)))
    a, b, _ = sp(cx, fb, sc, 424, 340); c, e, _ = sp(cx, fb, sc, 476, 340); d.line((a, b, c, e), fill=(30, 30, 30), width=max(2, int(7 * S)))
def butter(d, cx, fb, sc, t, n=5):
    S = sp(cx, fb, sc, 0, 0)[2]
    for i, (px, py) in enumerate([(300, 180), (600, 180), (450, 120), (250, 330), (650, 330), (380, 640), (540, 700)][:n]):
        x, y, _ = sp(cx, fb, sc, px, py); drip(d, x, y, t + i * 0.3, BUT, S * 1.4)
    x, y, _ = sp(cx, fb, sc, 380, 150); d.arc((x, y, x + 90 * S, y + 60 * S), 200, 320, fill=WHITE, width=max(2, int(8 * S)))
def TW(img, x, sc=0.62, fb=None, key='tw', t=0, bt=False, gb=False, **kw):
    fb = FB if fb is None else fb; d = P(img, key, x, sc, fb=fb, **kw); glasses(d, x, fb, sc, gb)
    if bt: butter(d, x, fb, sc, t)
    return d
def JJ(img, x, sc=0.62, fb=None, t=0, bt=False, **kw):
    fb = FB if fb is None else fb; d = P(img, 'jj', x, sc, fb=fb, **kw)
    if bt: butter(d, x, fb, sc, t)
    return d
def vat(d, x, y, s=1.0, full=True):
    d.rounded_rectangle((x - 150 * s, y - 220 * s, x + 150 * s, y), int(20 * s), fill=(170, 170, 180), outline=(20, 20, 20), width=6)
    if full: d.ellipse((x - 140 * s, y - 240 * s, x + 140 * s, y - 200 * s), fill=BUT, outline=(200, 160, 40), width=4)
    for wx in (x - 100 * s, x + 100 * s): d.ellipse((wx - 25 * s, y - 10 * s, wx + 25 * s, y + 40 * s), fill=(30, 30, 30))
def twerk(img, key, x, t, sc=0.62, bt=True):
    backview(img, key, x, FB, sc, t, shake=True); d = ImageDraw.Draw(img); pc = CHARS[key]['pants']
    for s2 in (-1, 1):
        j = math.sin(t * 16 + s2) * 18; bx, by, S = sp(x, FB, sc, 450 + s2 * 70, 900 + j); r = 105 * S
        d.ellipse((bx - r, by - r * 0.9, bx + r, by + r * 0.9), fill=pc, outline=(20, 20, 20), width=max(3, int(6 * S)))
    if bt:
        for i in range(4): xx, yy, S = sp(x, FB, sc, 340 + i * 70, 880); drip(d, xx, yy, t + i * 0.25, BUT, S * 1.3)
    for i in range(3): xx, yy, S = sp(x, FB, sc, 450 + (i - 1) * 260, 900); d.arc((xx - 40, yy - 40, xx + 40, yy + 40), 200, 340, fill=WHITE, width=6)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = JJ(img, 300, 0.62, t=t, bt=True, mouth='smug', eyes='side_r'); d = TW(img, 790, 0.6, key='tws', t=t, bt=True, mouth='smug', eyes='side_l')
        label(d, "JEFFERSON VS WALZ. BUTTER. TWERKING.", BUT, 880, 60)
    elif k == 'walz':
        d = TW(img, 540, 0.66, mouth='smile', arm_up=t >= T(2)); x, y, S = sp(540, FB, 0.66, 450, 600); d.line((x, y - 60, x, y + 20), fill=(30, 30, 30), width=4); d.rounded_rectangle((x - 20, y + 20, x + 20, y + 50), 8, fill=(200, 200, 210))
        label(d, "ONE MONTH LEFT IN OFFICE" if t < T(2) else "A WHISTLE. SOMETHING TO PROVE.", WHITE, 880, 74)
    elif k == 'vats':
        p = min(1, (t - T(3)) / 2.5); vat(d, int(-200 + p * 480), 1750, 1.3); vat(d, int(1280 - p * 480), 1750, 1.3)
        label(d, step(t, [(T(3), "TWO GIANT VATS"), (T(4), "MELTED BUTTER"), (T(5), "STRAIGHT FROM THE STATE FAIR")]), BUT, 880, 80)
    elif k == 'jj':
        if t < T(7) + 2.0:
            vat(d, 760, 1750, 1.3); d = JJ(img, 330, 0.62, t=t, bt=t >= T(7) + 0.8, mouth='o' if t < T(7) + 0.8 else 'smug', arm_up=True)
            label(d, "HEAD FIRST INTO THE BUTTER", BUT, 880, 78)
        elif t < T(8): d = twerk(img, 'jj', 540, t, sc=0.68); label(d, "THE GRIDDY INTO A FULL TWERK", WHITE, 880, 72)
        else:
            d = twerk(img, 'jj', 330, t, sc=0.56)
            if t >= T(9): P(img, 'fan', 820, 0.5, fb=1880, angle=-80, mouth='o', eyes='sleep'); d = ImageDraw.Draw(img); label(d, "UPPER DECK GUY PASSES OUT", WHITE, 880, 74)
            else: label(d, "THE CROWD LOSES IT", WHITE, 880, 84)
    elif k == 'walz2':
        if t < T(11): d = TW(img, 540, 0.64, mouth='smug', eyes='angry'); label(d, "WALZ STEPS UP", WHITE, 880, 84)
        elif t < T(12): d = TW(img, 540, 0.64, key='tws', mouth='smug', arm_up=True); d.rectangle((760, 1780, 960, 1830), fill=(170, 40, 40)); label(d, "FLANNEL OFF", (230, 80, 80), 880, 90)
        elif t < T(15):
            p = min(1, (t - T(12)) / 1.2); d = TW(img, 540, 0.64, key='tws', t=t, bt=p > 0.5, gb=t >= T(13), mouth='o', arm_up=True)
            if p < 1: d.rectangle((470, 700, 610, 700 + int(p * 500)), fill=BUT)
            if t >= T(14):
                for s2 in (-1, 1): x, y, S = sp(540, FB, 0.64, 450 + s2 * 205, 330); d.ellipse((x - 30, y - 30, x + 30, y + 30), fill=BUT)
            label(d, step(t, [(T(12), "THE WHOLE VAT. OVER HIS HEAD."), (T(13), "BUTTER IN HIS GLASSES"), (T(14), "BUTTER IN HIS EARS")]), BUT, 880, 72)
        else: d = twerk(img, 'tws', 540, t, sc=0.68); label(d, "TWERKING LIKE IT'S HIS LAST DAY", WHITE, 880, 70)
    elif k == 'slide':
        d.rectangle((0, 1600, W, H), fill=(230, 200, 80))
        if t < T(17): label(d, "THE FIELD: A GIANT SLIP AND SLIDE", BUT, 880, 64)
        else:
            p = (t - T(17)) / 4.0; P(img, 'koc', int(-100 + p * 1300), 0.55, fb=1800, angle=-85, mouth='o', eyes='wide'); d = ImageDraw.Draw(img)
            for i in range(4): d.line((int(-300 + p * 1300) - i * 40, 1600 + i * 30, int(-150 + p * 1300) - i * 40, 1600 + i * 30), fill=WHITE, width=6)
            if t >= T(17) + 2.5: text(d, (540, 900), "TOUCHDOWN", F(FL, 110), fill=VG, stroke=10)
            else: label(d, "KEVIN O'CONNELL SLIPS", WHITE, 880, 84)
    elif k == 'kyler':
        d = P(img, 'km', 540, 0.6, mouth='flat', eyes='side_r'); d.rectangle((300, 1640, 780, 1700), fill=(140, 100, 60), outline=(20, 20, 20), width=5)
        bubble(d, 540, 960, 820, 150, "\"NOT GOING BACK OUT.\"" if t < T(19) else "\"THE BALL SMELLS LIKE POPCORN.\"", 50)
    elif k == 'tie':
        if t < T(22):
            for i, (key, x) in enumerate([('jd0', 300), ('jd1', 780)]):
                d = P(img, key, x, 0.56, mouth='flat', arm_up=True); hx, hy, S = sp(x, FB, 0.56, 680, 200); d.rectangle((hx - 60, hy - 110, hx + 60, hy - 10), fill=WHITE, outline=(20, 20, 20), width=4); text(d, (hx, hy - 60), "10", F(FA, 60), fill=(20, 20, 20), stroke=0)
            label(d, "THE JUDGES CAN'T PICK" if t < T(21) else "IT'S A TIE", WHITE, 880, 84)
        else:
            for i, x in enumerate((330, 760)):
                d.rectangle((x - 120, 1500, x + 120, 1880), fill=(230, 230, 235), outline=(20, 20, 20), width=6)
                d.ellipse((x - 110, 1200, x + 110, 1430), fill=BUT, outline=(200, 160, 40), width=6); d.rectangle((x - 50, 1420, x + 50, 1500), fill=BUT)
                for s2 in (-1, 1): d.ellipse((x + s2 * 40 - 14, 1290, x + s2 * 40 + 14, 1318), fill=(200, 160, 40))
            text(d, (330, 1580), "JJ", F(FL, 60), fill=VP, stroke=0); text(d, (760, 1580), "WALZ", F(FL, 60), fill=VP, stroke=0)
            label(d, "BUTTER SCULPTURES OF THEIR HEADS", BUT, 880, 64)
    elif k == 'outro':
        d = JJ(img, 300, 0.55, t=t, bt=True, mouth='smug'); d = TW(img, 790, 0.55, key='tws', t=t, bt=True, mouth='smug'); vote2(d, "WHO WINS THE BUTTER TWERK-OFF?", "JEFFERSON", "WALZ")
