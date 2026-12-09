T = lambda i: SENT[i][0]
CR = (158, 27, 50); PINK = (250, 140, 190); DSK = (235, 200, 175)
CHARS['kd'] = coach(DSK, CR, hair=(140, 120, 100), pants=PINK)
CHARS['ns'] = civ((235, 200, 180), hair=(200, 200, 200), outfit='suit')
CHARS['mom'] = civ((215, 175, 145), hair=(120, 70, 30))
CHARS['rec'] = player('', (110, 72, 50), (240, 240, 240), numcol=CR, stroke=CR, pants=(60, 60, 70))
CHARS['asst'] = coach((210, 170, 140), CR, hair=(60, 45, 30), beard='full')
CHARS['rep'] = civ((200, 150, 110), hair=(40, 30, 20))
CHARS['rep2'] = civ((235, 200, 175), hair=(170, 120, 60), beard='full')
CHARS['fan'] = civ((235, 200, 175), hair=(170, 120, 60), beard='full')
SCENES = [dict(k='intro', t=0.0, title='THE SHORTS'), dict(k='bio', t=T(1), title='THE COACH'), dict(k='std', t=T(5), title='THE STANDARD'),
 dict(k='walk', t=T(6), title='GAME 1'), dict(k='legs', t=T(9), title='THE VIEW'), dict(k='crowd', t=T(12), title='BRYANT-DENNY'),
 dict(k='why', t=T(14), title='HIS REASONS'), dict(k='prac', t=T(17), title='EVERYWHERE'), dict(k='recruit', t=T(20), title='RECRUITING'),
 dict(k='media', t=T(23), title='SEC MEDIA DAYS'), dict(k='saban', t=T(26), title='THE PRESS BOX'), dict(k='cold', t=T(27), title='NOVEMBER'),
 dict(k='quote', t=T(31), title=''), dict(k='outro', t=T(32), title='YOU DECIDE')]
FIELD = stadium(CR, (240, 240, 240))
def house():
    im = grad((240, 225, 200), (220, 200, 170)); d = ImageDraw.Draw(im); d.rectangle((0, 1600, W, H), fill=(150, 110, 80))
    d.rounded_rectangle((560, 1350, 1060, 1650), 40, fill=(90, 120, 160), outline=(20, 20, 20), width=6); return im
def snowfield():
    im = stadium(CR, (240, 240, 240)); d = ImageDraw.Draw(im); d.rectangle((0, 1250, W, H), fill=(230, 235, 245)); return im
BG = dict(intro=FIELD, bio=FIELD, std=FIELD, walk=FIELD, legs=FIELD, crowd=FIELD, why=FIELD, prac=FIELD, recruit=house(), media=podium_bg(), saban=office_bg(), cold=snowfield(), quote=snowfield(), outro=FIELD)
def legs(d, cx, fb, sc, col=DSK, shake=0):
    for s in (-1, 1):
        x0, y0, S = sp(cx, fb, sc, 450 + s * 65 - 40, 975); x1, y1, _ = sp(cx, fb, sc, 450 + s * 65 + 40, 1045)
        d.rectangle((x0 + shake, y0, x1 + shake, y1), fill=col, outline=(20, 20, 20), width=max(2, int(4 * S)))
def KD(img, x, sc=0.62, fb=None, legcol=DSK, shake=0, **kw):
    fb = FB if fb is None else fb; d = P(img, 'kd', x + shake, sc, fb=fb, **kw)
    if kw.get('angle', 0) == 0: legs(d, x, fb, sc, legcol, shake)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = KD(img, 540, 0.7, mouth='smug', headset=True); label(d, "DeBOER: 2.5\" INSEAM", PINK, 880, 90)
    elif k == 'bio':
        d = KD(img, 770, mouth='smile', headset=True); card(d, t, [(T(1), "KALEN DeBOER"), (T(2), "ALABAMA HC"), (T(3), "REPLACED SABAN"), (T(4), "'THE STANDARD'")], hl=CR, size=44, gap=74)
    elif k == 'std':
        board(d, [("THE STANDARD:", WHITE), ("CHANGED", PINK)], y0=880, w=600); d = KD(img, 540, 0.6, mouth='smug')
    elif k == 'walk':
        x = 900 - min(1, (t - T(6)) / 2) * 360; d = KD(img, x, 0.66, mouth='smile', headset=True)
        if t >= T(7):
            d.rectangle((150, 1250, 190, 1650), fill=(250, 230, 120), outline=(20, 20, 20), width=4)
            for j in range(8): d.line((150, 1270 + j * 50, 175, 1270 + j * 50), fill=(20, 20, 20), width=3)
        label(d, step(t, [(T(6), "TINY PINK SHORTS"), (T(7), "2.5 INCH INSEAM"), (T(8), "WOMEN'S SIZE SMALL")]), PINK, 880, 84)
    elif k == 'legs':
        d = KD(img, 540, 1.3, fb=1760, mouth="smug")
        if t >= T(11):
            for s in (-1, 1): x0, y0, S = sp(540, 1760, 1.3, 450 + s * 65 - 40, 975); d.rectangle((x0, y0, x0 + 104 * S, y0 + 25 * S), fill=(250, 235, 220))
        label(d, step(t, [(T(9), "THIGHS: OUT"), (T(10), "KNEES: OUT"), (T(11), "TAN LINES")]), WHITE, 1800, 96)
    elif k == 'crowd':
        for i, x in enumerate((180, 420, 660, 900)): d = P(img, 'fan' if i % 2 else 'rep', x, 0.45, fb=1500, mouth='o' if t < T(13) else 'smug', eyes='wide')
        d = KD(img, 540, 0.5, fb=FB + 20, mouth='smile', headset=True)
        if t >= T(13): text(d, (700, 1050), "*WHISTLE*", F(FL, 70), fill=WHITE, stroke=8)
        label(d, "...SILENCE" if t < T(13) else "STUDENT SECTION", WHITE, 880, 84)
    elif k == 'why':
        d = KD(img, 540, 0.68, mouth='smile', headset=True)
        if t >= T(16):
            for i in range(5): y = 1550 + i * 40; ph = (t * 2 + i / 5) % 1; d.line((150 + ph * 300, y, 300 + ph * 300, y), fill=WHITE, width=6)
        label(d, step(t, [(T(14), "'BREATHABLE'"), (T(15), "'FOUR-WAY STRETCH'"), (T(16), "'I FEEL THE WIND'")]), PINK, 880, 84)
    elif k == 'prac':
        stp_ = step(t, [(T(17), 0), (T(18), 1), (T(19), 2)])
        if stp_ < 2: d = KD(img, 540, 0.66, mouth='smile', headset=stp_ == 0); label(d, "PRACTICE" if stp_ == 0 else "FILM STUDY", WHITE, 880, 96)
        else:
            d = KD(img, 300, 0.6, angle=-35, mouth='flat'); x, y, S = sp(300, FB, 0.6, 450, 1050)
            for i, x2 in enumerate((640, 800, 960)): d = P(img, 'asst', x2 + ((t - T(19)) * 200 if t > T(19) + 1.5 else 0), 0.45, mouth='o', eyes='wide', angle=-10 if t > T(19) + 1.5 else 0)
            label(d, "3 ASSISTANTS QUIT", PINK, 880, 90)
    elif k == 'recruit':
        d = P(img, 'mom', 820, 0.55, fb=1700, mouth='o', eyes='side_l'); d = P(img, 'rec', 660, 0.55, fb=1700, mouth='o', eyes='wide'); d = KD(img, 280, 0.6, fb=1800, mouth='smile')
        label(d, step(t, [(T(20), "RECRUITING VISITS"), (T(21), "MOMS: CONFUSED"), (T(22), "RECRUITS: SCARED")]), (40, 40, 40) if False else WHITE, 880, 80)
    elif k == 'media':
        d = KD(img, 540, 0.6, fb=FB - 40, mouth='smug', angle=0)
        podium(d, 540, 1600, CR, 300)
        for x, kk in ((150, 'rep'), (930, 'rep2')): d = P(img, kk, x, 0.45, mouth='o', eyes='side_l' if t < T(25) else 'normal')
        if t >= T(25):
            for x in (150, 930): text(d, (x, 1100), "^^", F(FL, 60), fill=WHITE, stroke=6)
        label(d, step(t, [(T(23), "SEC MEDIA DAYS"), (T(24), "LEGS: CROSSED"), (T(25), "EVERYONE: LOOKS UP")]), WHITE, 880, 80)
    elif k == 'saban':
        d.rectangle((60, 900, 1020, 1500), fill=(140, 190, 230), outline=(20, 20, 20), width=10); d = P(img, 'ns', 540, 0.66, mouth='flat', eyes='sleep', arm_up=True)
        x, y, S = sp(540, FB, 0.66, 450, 360); d.rounded_rectangle((x - 120, y - 80, x + 120, y + 60), 40, fill=(235, 200, 180), outline=(20, 20, 20), width=5)
        label(d, "SABAN: FACE IN HANDS", WHITE, 880, 80)
    elif k == 'cold':
        purple = t >= T(29); sh = int(math.sin(t * 40) * 6) if t >= T(30) else 0
        d = KD(img, 540, 0.68, legcol=(150, 110, 200) if purple else DSK, shake=sh, mouth='o' if purple else 'smile', eyes='wide' if purple else 'normal', headset=True); snow(d, t, 50)
        label(d, step(t, [(T(27), "35 DEGREES"), (T(28), "STILL IN THE SHORTS"), (T(29), "LEGS: PURPLE"), (T(30), "KNEES: SHAKING")]), (150, 200, 255), 880, 80)
    elif k == 'quote':
        d = KD(img, 540, 0.66, legcol=(150, 110, 200), shake=int(math.sin(t * 40) * 6), mouth='smug', headset=True); snow(d, t, 50)
        bubble(d, 540, 950, 760, 150, "\"THIS IS THE STANDARD.\"", 60)
    elif k == 'outro':
        d = KD(img, 540, 0.55, mouth='smug', headset=True); vote(d, "PLAY FOR A COACH IN THESE SHORTS?")
