T = lambda i: SENT[i][0]
BB = (0, 51, 141); BR = (198, 12, 48); PINK = (255, 130, 180)
CHARS['dj'] = player('2', (100, 66, 46), BB, numcol=WHITE, stroke=BR, pants=WHITE, hair=(20, 15, 10), beard='stubble', trim=BR)
CHARS['ja'] = player('17', (238, 205, 180), BB, numcol=WHITE, stroke=BR, pants=WHITE, hair=(110, 75, 45), beard='full', big=True, trim=BR)
CHARS['jbr'] = coach((235, 200, 175), BB, hair=(100, 70, 45), style='short', beard='stubble')
CHARS['tr'] = civ((215, 175, 145), hair=(70, 50, 35))
CHARS['cb'] = player('24', (110, 72, 50), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30))
CHARS['lb'] = player('54', (220, 180, 150), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30), beard='full')
CHARS['sf'] = player('31', (120, 80, 55), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30), beard='stubble')
CHARS['ls'] = player('46', (230, 195, 170), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30), big=True)
SCENES = [dict(k='intro', t=0.0, title='MAMA MOORE'), dict(k='half', t=T(1), title='HALFTIME'), dict(k='back', t=T(3), title='2ND HALF'),
 dict(k='baby', t=T(4), title='MY BABY'), dict(k='kiss', t=T(6), title='THE CARE'), dict(k='check', t=T(9), title='THE DEFENSE'),
 dict(k='wipe', t=T(10), title='THE THUMB'), dict(k='sand', t=T(11), title='LUNCHTIME'), dict(k='tout', t=T(12), title='TIMEOUT'),
 dict(k='td', t=T(13), title='THE TOUCHDOWN'), dict(k='brady', t=T(14), title='THE COACH'), dict(k='burp', t=T(16), title='POSTGAME'),
 dict(k='mama', t=T(17), title='THE NICKNAME'), dict(k='outro', t=T(18), title='YOU DECIDE')]
FIELD = stadium(BB, BR); LOCK = lockerroom((20, 50, 130))
BG = dict(intro=FIELD, half=LOCK, back=FIELD, baby=FIELD, kiss=FIELD, check=FIELD, wipe=FIELD, sand=FIELD, tout=FIELD, td=FIELD, brady=FIELD, burp=FIELD, mama=FIELD, outro=FIELD)
def heart(d, x, y, s=1.0, col=PINK):
    d.ellipse((x - 30 * s, y - 25 * s, x + 2 * s, y + 7 * s), fill=col); d.ellipse((x - 2 * s, y - 25 * s, x + 30 * s, y + 7 * s), fill=col)
    d.polygon([(x - 29 * s, y - 4 * s), (x + 29 * s, y - 4 * s), (x, y + 32 * s)], fill=col)
def hearts(d, x, y, t, n=4):
    for i in range(n):
        ph = (t * 0.8 + i / n) % 1; heart(d, x + math.sin(i * 2 + t * 2) * 110, y - 60 - ph * 320, 1.1 + ph * 0.8)
def juice(d, x, y, s=1.0):
    d.rectangle((x - 40 * s, y - 60 * s, x + 40 * s, y + 60 * s), fill=(250, 200, 60), outline=(20, 20, 20), width=4); d.line((x + 15 * s, y - 60 * s, x + 30 * s, y - 110 * s), fill=(230, 60, 60), width=int(8 * s))
    d.ellipse((x - 25 * s, y - 20 * s, x + 25 * s, y + 30 * s), fill=(230, 90, 60))
def ivpole(d, x, y, lab="ESTROGEN", s=1.0):
    d.line((x, y - 600 * s, x, y), fill=(160, 160, 170), width=int(12 * s)); d.line((x - 60 * s, y, x + 60 * s, y), fill=(160, 160, 170), width=int(12 * s))
    d.rounded_rectangle((x - 80 * s, y - 600 * s, x + 80 * s, y - 380 * s), int(20 * s), fill=(255, 190, 220), outline=(20, 20, 20), width=5)
    text(d, (x, y - 490 * s), lab, F(FL, int(32 * s)), fill=(200, 30, 100), stroke=0)
def sandwich(d, x, y, s=1.0):
    d.polygon([(x - 70 * s, y + 40 * s), (x + 70 * s, y + 40 * s), (x, y - 50 * s)], fill=(245, 225, 170), outline=(150, 110, 60))
    d.line((x - 60 * s, y + 25 * s, x + 60 * s, y + 25 * s), fill=(120, 190, 80), width=int(8 * s))
def DJ(img, x, sc=0.62, fb=None, t=0, h=True, **kw):
    fb = FB if fb is None else fb; d = P(img, 'dj', x, sc, fb=fb, blush=True, **kw)
    if h: hx, hy, S = sp(x, fb, sc, 450, 150); hearts(d, hx, hy, t, 3)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'cb', 760, 0.6, mouth='o', eyes='wide'); d = DJ(img, 330, 0.66, t=t, arm_up=True, mouth='smile'); x, y, S = sp(330, FB, 0.66, 680, 200); juice(d, x, y, 1.1)
        label(d, "DJ MOORE GOT ESTROGEN IN HIS IV", PINK, 880, 64)
    elif k == 'half':
        bench(d, 1700); ivpole(d, 820, 1800, "ESTROGEN" if t >= T(2) else "IV", 1.2); d = P(img, 'tr', 600, 0.55, mouth='smile', eyes='side_l'); d = DJ(img, 330, 0.6, h=False, mouth='flat')
        label(d, "HALFTIME IV" if t < T(2) else "WRONG BAG", (255, 90, 90) if t >= T(2) else WHITE, 880, 90)
    elif k == 'back':
        d = DJ(img, 300 + (t - T(3)) * 60, 0.64, t=t, mouth='smile', eyes='sleep'); label(d, "HIS WHOLE VIBE CHANGED", PINK, 880, 80)
    elif k == 'baby':
        d = P(img, 'cb', 760, 0.55, angle=-80, fb=FB + 40, mouth='o', eyes='sleep'); d = DJ(img, 330, 0.64, t=t, mouth='yell', eyes='wide')
        bubble(d, 420, 960, 760, 150, "\"IS MY BABY OKAY?\"" if t < T(5) else "\"WHERE DOES IT HURT?\"", 60)
    elif k == 'kiss':
        d = P(img, 'cb', 700, 0.64, mouth='o', eyes='wide'); d = DJ(img, 330, 0.64, t=t, mouth='smile', eyes='sleep')
        kx, ky, S = sp(700, FB, 0.64, 400, 1000)
        if t < T(8):
            text(d, (kx, ky), "MWAH", F(FL, 60), fill=PINK, stroke=6); label(d, "KISSED HIS KNEE" if t < T(7) else "THROUGH THE PANTS", PINK, 880, 84)
        else:
            x, y, S = sp(330, FB, 0.64, 450, 1080); juice(d, x + 60, y - 60, 1.3); label(d, "JUICE BOX FROM HIS SOCK", (250, 200, 60), 880, 76)
    elif k == 'check':
        for i, kk in enumerate(['lb', 'sf', 'cb']): d = P(img, kk, 140 + i * 240, 0.44, mouth='o', eyes='side_l')
        d = DJ(img, 920, 0.46, t=t, mouth='smile'); label(d, "STOPPED RUNNING ROUTES", WHITE, 880, 76)
    elif k == 'wipe':
        d = P(img, 'lb', 700, 1.0, fb=FB + 300, mouth='flat', eyes='wide'); mx, my, S = mouthpt(700, FB + 300, 1.0)
        d.ellipse((mx - 50, my - 20, mx + 10, my + 15), fill=(240, 200, 40)); d = DJ(img, 260, 1.0, fb=FB + 300, h=False, arm_up=True, mouth='smile')
        label(d, "*LICK* *WIPE*", (240, 200, 40), 880, 90)
    elif k == 'sand':
        d = DJ(img, 540, 0.62, t=t, mouth='smile'); d.rectangle((60, 1560, 1020, 1640), fill=(200, 200, 205), outline=(60, 60, 60), width=5)
        for i in range(5): sandwich(d, 160 + i * 190, 1500, 1.1)
        label(d, "CRUSTS CUT OFF", WHITE, 880, 90)
    elif k == 'tout':
        bench(d, 1700); d = P(img, 'sf', 760, 0.5, fb=1720, mouth='flat', eyes='sleep'); d = DJ(img, 330, 0.64, h=False, mouth='flat', eyes='angry')
        if t < T(12) + 2.0: label(d, "THE SAFETY TALKED TRASH", WHITE, 880, 80)
        else: bubble(d, 540, 960, 960, 200, "\"WE DO NOT USE THAT LANGUAGE\nIN THIS HOUSE.\"", 52)
    elif k == 'td':
        d = P(img, 'ja', 220, 0.55, mouth='yell', eyes='wide', arm_up=True); d = DJ(img, 760, 0.62, h=False, mouth='flat', eyes='side_l')
        dt = t - T(13); bx = min(300 + dt * 300, 700); by = 1150 if dt < 1.33 else min(1800, 1150 + (dt - 1.33) * 500); ball(img, bx, by, 0.8); d = ImageDraw.Draw(img)
        if t >= T(13) + 2.4: bubble(d, 620, 960, 780, 150, "\"SOMEBODY COULD GET HURT.\"", 50)
        else: label(d, "TOUCHDOWN PASS...", WHITE, 900, 80)
    elif k == 'brady':
        d = P(img, 'jbr', 760, 0.62, mouth='o', eyes='wide', headset=True); d = DJ(img, 330, 0.62, t=t, mouth='smile')
        if t < T(15): label(d, "WHAT IS HAPPENING?", WHITE, 880, 84)
        else: bubble(d, 420, 960, 800, 150, "\"YOU'RE LOOKING THIN.\"", 58)
    elif k == 'burp':
        d = DJ(img, 400, 0.7, h=False, arm_up=True, mouth='smile', eyes='sleep')
        d = P(img, 'ls', 760, 0.5, fb=1600, angle=-80, mouth='o', eyes='sleep')
        if int(t * 2) % 2: text(d, (540, 950), "*PAT* *PAT*", F(FL, 64), fill=WHITE, stroke=8)
        else: text(d, (540, 950), "*BURRP*", F(FL, 80), fill=(150, 230, 120), stroke=8)
    elif k == 'mama':
        d = DJ(img, 540, 0.7, t=t, mouth='smile'); label(d, "MAMA MOORE", PINK, 900, 120)
    elif k == 'outro':
        d = DJ(img, 420, 0.55, t=t, mouth='smile'); vote(d, "LET DJ MOORE PACK YOUR LUNCH?")
