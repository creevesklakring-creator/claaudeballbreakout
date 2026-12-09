T = lambda i: SENT[i][0]
BO = (251, 79, 20); BK = (20, 20, 20); CWS = (238, 205, 182); CBS = (95, 62, 44)
CHARS['cw'] = player('30', CWS, BO, numcol=BK, stroke=WHITE, pants=BK, hair=(20, 15, 10), style='short', beard='mustache', trim=BK)
CHARS['cb'] = player('30', CBS, BO, numcol=BK, stroke=WHITE, pants=BK, hair=(20, 15, 10), style='short', beard='mustache', trim=BK)
CHARS['jb'] = player('9', (235, 200, 175), BO, numcol=BK, stroke=WHITE, pants=BK, hair=(110, 80, 50), style='short', trim=BK)
CHARS['zt'] = coach((235, 200, 180), BK, hair=(110, 80, 50), style='short', pants=BK)
CHARS['mb'] = coach((240, 215, 200), (60, 60, 70), hair=(225, 225, 230), style='balding', pants=(60, 60, 70))
CHARS['ref'] = civ((225, 190, 160), hair=(90, 70, 50), style='short', outfit='ref')
CHARS['an'] = civ((225, 195, 170), hair=(80, 60, 40), style='swoop', outfit='shirt')
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop'), ((240, 210, 190), (200, 170, 90), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
SCENES = [dict(k='intro', t=0.0, title='CHASE WHITE?'), dict(k='wake', t=T(2), title='OVERNIGHT'), dict(k='same', t=T(4), title='SAME GUY'),
 dict(k='fac', t=T(9), title='THE FACILITY'), dict(k='name', t=T(10), title='THE NAMEPLATE'), dict(k='booth', t=T(13), title='THE BROADCAST'),
 dict(k='zt', t=T(15), title='ZAC TAYLOR'), dict(k='mb', t=T(17), title='THE OWNER'), dict(k='jb', t=T(18), title='JOE BURROW'),
 dict(k='league', t=T(19), title='THE LEAGUE'), dict(k='vote', t=T(20), title='THE VOTE'), dict(k='outro', t=T(25), title='YOU DECIDE')]
FIELD = stadium(BO, BK); LOCK = lockerroom((120, 50, 20))
BED = Image.new('RGBA', (W, H), (70, 80, 120, 255)); _d = ImageDraw.Draw(BED); _d.rectangle((0, 1550, W, H), fill=(90, 70, 60)); _d.rectangle((640, 960, 960, 1200), fill=(255, 220, 140), outline=BK, width=10)
BG = {s['k']: (BED if s['k'] == 'wake' else (LOCK if s['k'] in ('fac', 'zt', 'mb', 'league') else FIELD)) for s in SCENES}
def plate(d, x, fb, sc, name):
    cx, cy, S = sp(x, fb, sc, 450, 600); w = 190 * S
    d.rounded_rectangle((cx - w, cy - 46 * S, cx + w, cy + 46 * S), int(10 * S), fill=WHITE, outline=BK, width=max(2, int(5 * S))); text(d, (cx, cy), name, F(FA, int(76 * S)), fill=BK, stroke=0)
def BACK(img, x, sc=0.62, t=0, name='BROWN'):
    d = backview(img, 'cw', x, FB, sc, t=t); plate(d, x, FB, sc, name); return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        if t < T(1): d = P(img, 'cw', 540, 0.64, mouth='smile'); label(d, "CHASE BROWN", WHITE, 880, 96)
        else: d = BACK(img, 540, 0.64, t=t); text(d, (540, 1000), "CHASE WHITE?", F(FA, 80), fill=WHITE, stroke=8)
    elif k == 'wake':
        d.rectangle((140, 1500, 940, 1700), fill=(230, 230, 240), outline=BK, width=8)
        d = P(img, 'cb' if t < T(3) + 2.3 else 'cw', 540, 0.56, fb=1880, mouth='o' if t >= T(3) + 2.3 else 'flat', eyes='sleep' if t < T(3) + 2.3 else 'wide')
        label(d, "WENT TO BED A BENGAL..." if t < T(3) + 2.3 else "...WOKE UP WHITE", WHITE, 880, 84)
    elif k == 'same':
        d = P(img, 'cw', 540, 0.68, fb=FB + 60, mouth='smug')
        lab = ["SAME FADE", "SAME MUSTACHE", "SAME GOATEE", "SAME LEGS", "JUST WHITE"][min(4, sum(t >= T(i) for i in (5, 6, 7, 8)))]
        label(d, lab, WHITE, 880, 100)
    elif k == 'fac':
        d = P(img, 'cw', 540, 0.6, mouth='smile'); P(img, 'jb', 180, 0.46, fb=1880, mouth='smile'); P(img, 'zt', 900, 0.46, fb=1880, mouth='smile'); d = ImageDraw.Draw(img)
        label(d, "NOBODY EVEN BLINKED", WHITE, 880, 86)
    elif k == 'name':
        if t < T(12): d = BACK(img, 540, 0.66, t=t); label(d, "THE PROBLEM: THE NAME" if t < T(11) else "THE JERSEY STILL SAYS BROWN", WHITE, 880, 74)
        else:
            d = BACK(img, 760, 0.58, t=t)
            for x, key in ((200, 'f0'), (430, 'f3')): P(img, key, x, 0.46, fb=1880, mouth='laugh', arm_up=True)
            d = ImageDraw.Draw(img); text(d, (320, 1080), "TYPO?", F(FA, 80), fill=WHITE, stroke=8); label(d, "FANS THINK IT'S A TYPO", WHITE, 880, 80)
    elif k == 'booth':
        d.rounded_rectangle((80, 980, 1000, 1500), 20, fill=(40, 40, 50), outline=BK, width=10); d.rectangle((110, 1010, 970, 1470), fill=(90, 140, 200))
        P(img, 'an', 540, 0.6, mouth='o' if int(t * 3) % 2 else 'yell'); d = ImageDraw.Draw(img); sweat(d, 540, FB, 0.6, t)
        if t < T(14): label(d, "THE BROADCASTERS ARE LOST", WHITE, 880, 76)
        else:
            c = ["CHASE BROWN...", "WAIT, CHASE WHITE...", "NO, CHASE BROWN..."][min(2, int((t - T(14)) / 1.6))]
            bubble(d, 540, 1100, 620, 120, c, 52)
            if t > T(14) + 4.6: stamp(img, "TOUCHDOWN", 540, 1300, T(14) + 4.6, t, color=BO, size=100); d = ImageDraw.Draw(img)
    elif k == 'zt':
        d = P(img, 'zt', 300, 0.6, mouth='smile'); P(img, 'cw', 760, 0.6, mouth='flat'); d = ImageDraw.Draw(img)
        if t < T(16): d.rounded_rectangle((420, 1480, 640, 1540), 8, fill=BO, outline=BK, width=4); text(d, (530, 1510), "WHITE", F(FA, 36), fill=BK, stroke=0); bubble(d, 300, 990, 460, 120, "WANT A NEW\nNAMEPLATE?", 46)
        else: bubble(d, 760, 990, 460, 120, "I'LL THINK\nABOUT IT", 50)
    elif k == 'mb':
        d = P(img, 'mb', 320, 0.6, mouth='yell', arm_up=True); P(img, 'cw', 760, 0.6, mouth='o', eyes='wide'); d = ImageDraw.Draw(img)
        if t < T(17) + 4: bubble(d, 320, 1005, 480, 110, "ONLY ONE BROWN\nUPSTAIRS!", 46)
        else: d.rectangle((560, 1300, 700, 1480), fill=WHITE, outline=BK, width=5); text(d, (630, 1390), "PLAY\nBOOK", F(FA, 30), fill=BK, stroke=0); label(d, "LEAVE THE FAMILY, LEAVE THE PLAYBOOK", WHITE, 880, 58)
        if t < T(17) + 4: label(d, "OWNER MIKE BROWN", WHITE, 880, 84)
    elif k == 'jb':
        d = P(img, 'jb', 320, 0.6, mouth='smile', arm_up=True); P(img, 'cw', 760, 0.6, mouth='smile'); d = ImageDraw.Draw(img); bubble(d, 320, 990, 380, 110, "YO, CHASE.", 52)
    elif k == 'league':
        d.rounded_rectangle((270, 1000, 810, 1560), 14, fill=WHITE, outline=BK, width=8); text(d, (540, 1060), "NFL OFFICE", F(FA, 52), fill=(20, 40, 120), stroke=0)
        for i in range(5): d.line((320, 1150 + i * 60, 760, 1150 + i * 60), fill=(150, 150, 160), width=5)
        text(d, (540, 1490), "DECIDE BY CHRISTMAS", F(FA, 40), fill=(200, 30, 40), stroke=0); label(d, "A LETTER FROM THE LEAGUE", WHITE, 880, 80)
    elif k == 'vote':
        if t < T(21): d = BACK(img, 540, 0.62, t=t); label(d, "THE ONLY FAIR THING", WHITE, 880, 84)
        elif t < T(22): x = 250 + (t - T(21)) * 120; d = P(img, 'cw', x, 0.6, mouth='laugh'); speedlines(d, x, 1450, t); counter(d, "100 YARDS. SAME AS ALWAYS.", BO, 1000)
        else:
            for i, x in enumerate((150, 410, 670, 930)): P(img, 'f%d' % i, x, 0.44, fb=1880, mouth='yell', arm_up=True)
            d = ImageDraw.Draw(img); half = 'WHITE!' if int(t * 2) % 2 == 0 else 'BROWN!'
            if t < T(24): text(d, (540, 1150), half, F(FA, 120), fill=WHITE if half == 'WHITE!' else (150, 100, 60), stroke=10); label(d, "HALF CHANT WHITE. HALF CHANT BROWN.", WHITE, 880, 60)
            else: P(img, 'ref', 540, 0.5, fb=1700, mouth='yell', arm_up=True); d = ImageDraw.Draw(img); text(d, (540, 1060), "???", F(FA, 90), fill=WHITE, stroke=8); label(d, "NOBODY CAN HEAR THE REF", WHITE, 880, 76)
    elif k == 'outro':
        d = BACK(img, 540, 0.62, t=t); vote2(d, "CHANGE IT TO CHASE WHITE?", "CHASE WHITE", "KEEP BROWN")
