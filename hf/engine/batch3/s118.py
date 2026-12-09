T = lambda i: SENT[i][0]
EG = (0, 76, 84); ES = (165, 172, 175); BK = (20, 20, 20); WSK = (92, 60, 42)
CHARS['dw'] = player('13', WSK, EG, numcol=WHITE, stroke=BK, pants=WHITE, hair=(25, 18, 12), style='short', beard='mustache', trim=ES)
DREADS['dw'] = dict(len=140, col=(30, 22, 14))
CHARS['ns'] = coach((235, 200, 180), EG, hair=(60, 45, 30), style='short', pants=BK)
CHARS['jh'] = player('1', (150, 100, 70), EG, numcol=WHITE, stroke=BK, pants=WHITE, hair=(20, 15, 10), style='short', beard='mustache', trim=ES)
CHARS['db'] = player('24', (200, 150, 110), (60, 80, 140), numcol=WHITE, stroke=BK, pants=(200, 200, 205), hair=(40, 30, 20), style='short')
SCENES = [dict(k='intro', t=0.0, title='BELLY BUTTON BUFFET'), dict(k='yoga', t=T(1), title='YOGA CLASS'), dict(k='idea', t=T(3), title='THE IDEA'),
 dict(k='soup', t=T(6), title='FIRST MEAL'), dict(k='menu', t=T(8), title='THE NEW DIET'), dict(k='caf', t=T(13), title='NICK SIRIANNI'),
 dict(k='hurts', t=T(14), title='JALEN HURTS'), dict(k='games', t=T(15), title='GAME DAY'), dict(k='def', t=T(17), title='THE DEFENSE'), dict(k='outro', t=T(18), title='YOU DECIDE')]
FIELD = stadium(EG, ES)
GYM = Image.new('RGBA', (W, H), (210, 190, 160, 255)); _d = ImageDraw.Draw(GYM); _d.rectangle((0, 1500, W, H), fill=(170, 130, 90))
for _i in range(5): _d.rectangle((40 + _i * 210, 1700, 220 + _i * 210, 1760), fill=(120, 60, 160))
CAF = Image.new('RGBA', (W, H), (225, 225, 215, 255)); _d = ImageDraw.Draw(CAF); _d.rectangle((0, 1500, W, H), fill=(150, 150, 140))
for _i in range(10): _d.line((0, 1500 + _i * 45, W, 1500 + _i * 45), fill=(135, 135, 125), width=3)
BG = dict(intro=FIELD, yoga=GYM, idea=GYM, soup=GYM, menu=CAF, caf=CAF, hurts=FIELD, games=FIELD, **{'def': FIELD}, outro=FIELD)
def DW(img, x, sc=0.62, fb=None, **kw):
    fb = FB if fb is None else fb; d = ImageDraw.Draw(img)
    if not kw.get('angle'): dread_hair(d, x, fb, sc, length=140, col=(30, 22, 14))
    return P(img, 'dw', x, sc, fb=fb, **kw)
def folded(img, x, y, t, s=1.0, drink=None):
    # Wicks folded in half like a pretzel: legs up over his shoulders, face down at his own belly button
    s = s * 1.55; d = ImageDraw.Draw(img)
    for s2 in (-1, 1):  # legs folded up and over
        lx = x + s2 * 120 * s; d.rounded_rectangle((lx - 48 * s, y - 300 * s, lx + 48 * s, y - 40 * s), int(30 * s), fill=WHITE, outline=BK, width=int(6 * s))
        d.rounded_rectangle((lx - 60 * s, y - 360 * s, lx + 60 * s, y - 300 * s), int(20 * s), fill=BK)
    d.ellipse((x - 190 * s, y - 150 * s, x + 190 * s, y + 170 * s), fill=EG, outline=BK, width=int(7 * s))
    text(d, (x, y + 90 * s), "13", F(FA, int(90 * s)), fill=WHITE, stroke=0)
    bx, by = x, y - 10 * s; d.ellipse((bx - 70 * s, by - 50 * s, bx + 70 * s, by + 40 * s), fill=WSK, outline=BK, width=int(5 * s))
    d.ellipse((bx - 12 * s, by - 8 * s, bx + 12 * s, by + 8 * s), fill=(60, 35, 25))
    hx, hy = x, y - 140 * s; d.ellipse((hx - 95 * s, hy - 90 * s, hx + 95 * s, hy + 90 * s), fill=WSK, outline=BK, width=int(6 * s))
    for k in range(7): d.line((hx - 80 * s + k * 27 * s, hy - 80 * s, hx - 92 * s + k * 30 * s, hy - 150 * s), fill=(30, 22, 14), width=int(18 * s))
    for s2 in (-1, 1): d.ellipse((hx + s2 * 35 * s - 14 * s, hy - 20 * s, hx + s2 * 35 * s + 14 * s, hy + 8 * s), fill=WHITE, outline=BK, width=3); d.ellipse((hx + s2 * 35 * s - 5 * s, hy - 8 * s, hx + s2 * 35 * s + 5 * s, hy + 2 * s), fill=BK)
    d.rectangle((hx - 30 * s, hy + 22 * s, hx + 30 * s, hy + 32 * s), fill=(40, 25, 15))
    if drink: d.line((hx + 5 * s, hy + 50 * s, bx, by), fill=drink, width=int(16 * s)); d.line((hx + 5 * s, hy + 50 * s, bx, by), fill=WHITE, width=int(4 * s))
    for s2 in (-1, 1): d.ellipse((x + s2 * 200 * s - 34 * s, y - 20 * s, x + s2 * 200 * s + 34 * s, y + 48 * s), fill=WSK, outline=BK, width=int(5 * s))
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = DW(img, 330, 0.6, mouth='smile', arm_up=True); folded(img, 790, 1500, t, 0.7, drink=(240, 150, 60)); d = ImageDraw.Draw(img)
        label(d, "DONTAYVION WICKS: BELLY BUTTON DINER", WHITE, 880, 56)
    elif k == 'yoga':
        if t < T(2): d = DW(img, 540, 0.64, mouth='smile', arm_up=True); label(d, "YOGA IN PHILADELPHIA", WHITE, 880, 80)
        else: folded(img, 540, 1450, t, 1.0); d = ImageDraw.Draw(img); label(d, "FOLDED IN HALF", WHITE, 880, 90)
    elif k == 'idea':
        folded(img, 540, 1450, t, 1.0); d = ImageDraw.Draw(img)
        if t >= T(5): d.ellipse((620, 1000, 760, 1140), fill=(255, 230, 80), outline=BK, width=6); d.rectangle((665, 1140, 715, 1180), fill=(160, 160, 160))
        label(d, step(t, [(T(3), "HE WAS HUNGRY"), (T(4), "HE LOOKED DOWN"), (T(5), "HE HAD AN IDEA")]), WHITE, 880, 84)
    elif k == 'soup':
        folded(img, 540, 1450, t, 1.0, drink=(230, 120, 50) if t >= T(6) + 2.0 else None); d = ImageDraw.Draw(img)
        if t < T(6) + 2.0: d.rounded_rectangle((680, 1160, 820, 1260), 20, fill=WHITE, outline=BK, width=5); label(d, "SOUP IN THE BELLY BUTTON", WHITE, 880, 74)
        elif t < T(7): label(d, "SLURP", (255, 200, 60), 880, 110)
        else: stamp(img, "IT WORKED", 540, 1100, T(7), t, size=110); d = ImageDraw.Draw(img)
    elif k == 'menu':
        if t < T(9):
            for i, nm in enumerate(["PLATES", "BOWLS", "CUPS"]): x = 220 + i * 320; d.ellipse((x - 110, 1400, x + 110, 1500), fill=WHITE, outline=BK, width=6); d.line((x - 120, 1340, x + 120, 1560), fill=(220, 40, 40), width=16); text(d, (x, 1620), nm, F(FL, 50), fill=BK, stroke=0)
            label(d, "NO MORE PLATES, BOWLS, OR CUPS", WHITE, 880, 64)
        else:
            folded(img, 540, 1500, t, 0.9, drink=(250, 240, 230) if t < T(11) else ((140, 90, 50) if t < T(12) else (220, 180, 120))); d = ImageDraw.Draw(img)
            label(d, step(t, [(T(9), "EVERYTHING GOES IN THE BELLY BUTTON"), (T(10), "MILKSHAKES"), (T(11), "GRAVY"), (T(12), "A BLENDED CHEESESTEAK")]), WHITE, 880, 64)
    elif k == 'caf':
        d = P(img, 'ns', 260, 0.56, mouth='o', eyes='side_r'); folded(img, 760, 1500, t, 0.8, drink=(170, 70, 30)); d = ImageDraw.Draw(img)
        label(d, "SIPPING CHILI LIKE A PRETZEL" if t >= T(13) + 2.5 else "SIRIANNI WALKS IN", WHITE, 880, 70)
    elif k == 'hurts':
        d = P(img, 'jh', 260, 0.56, mouth='yell', arm_up=True); ball(img, int(380 + min(1, (t - T(14)) / 1.5) * 300), 1150, 0.7, 30); folded(img, 790, 1500, t, 0.8, drink=(255, 160, 40)); d = ImageDraw.Draw(img)
        label(d, "TOO BUSY DRINKING ORANGE JUICE", WHITE, 880, 66)
    elif k == 'games':
        if t < T(16): d = DW(img, 540, 0.64, mouth='smile', arm_up=True); label(d, "THE FLEXIBILITY HELPS", WHITE, 880, 80)
        elif t < T(16) + 2.4: d = DW(img, 540, 0.62, angle=180, mouth='laugh'); ball(img, 540, 1650, 0.8, 0); d = ImageDraw.Draw(img); label(d, "BEHIND THE BACK. UNDER THE LEGS.", WHITE, 880, 60)
        else: folded(img, 540, 1450, t, 1.0); ball(img, 540, 1450, 0.8, 0); d = ImageDraw.Draw(img); label(d, "CAUGHT IN A PERFECT CIRCLE", WHITE, 880, 70)
    elif k == 'def':
        p = ((t - T(17)) * 0.35) % 1.0; folded(img, int(200 + p * 700), 1500, t, 0.7); d = ImageDraw.Draw(img); ball(img, int(200 + p * 700), 1500, 0.6, 0)
        d = P(img, 'db', 870, 0.48, fb=1880, mouth='o', eyes='side_l'); label(d, "TACKLE HIM OR ROLL HIM?", WHITE, 880, 74)
    elif k == 'outro':
        d = DW(img, 300, 0.56, mouth='smile'); folded(img, 790, 1550, t, 0.6, drink=(250, 240, 230)); d = ImageDraw.Draw(img)
        vote2(d, "WHAT WOULD YOU POUR IN?", "MILKSHAKE", "GRAVY")
