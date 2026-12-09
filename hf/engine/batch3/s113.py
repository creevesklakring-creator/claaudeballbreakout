T = lambda i: SENT[i][0]
BR = (213, 10, 10); PEW = (52, 48, 43); BO = (255, 121, 0); KSK = (232, 202, 178)
CHARS['kim'] = civ(KSK, hair=(15, 15, 18), style='short', outfit='suit'); CHARS['kim']['tie'] = (28, 28, 36)
CHARS['bm'] = player('6', (235, 200, 175), BR, numcol=WHITE, stroke=BO, pants=PEW, hair=(95, 65, 40), style='short', trim=BO)
CHARS['eg'] = player('2', (100, 64, 44), BR, numcol=WHITE, stroke=BO, pants=PEW, hair=(20, 15, 10), style='short', beard='mustache', trim=BO)
CHARS['tb'] = coach((95, 60, 42), PEW, hair=(95, 60, 42), style='bald', pants=(40, 40, 45))
CHARS['ref'] = civ((225, 190, 160), hair=(90, 70, 50), style='short', outfit='ref')
CHARS['ref2'] = civ((120, 80, 55), hair=(20, 15, 10), style='short', outfit='ref')
SCENES = [dict(k='intro', t=0.0, title='BUCS WR1'), dict(k='evans', t=T(1), title='NO MORE EVANS'), dict(k='tryout', t=T(2), title='TRYOUTS'),
 dict(k='contract', t=T(5), title='THE CONTRACT'), dict(k='park', t=T(6), title='FIRST PRACTICE'), dict(k='routes', t=T(8), title='ROUTE RUNNING'),
 dict(k='drop', t=T(10), title='DROPS'), dict(k='parade', t=T(11), title='CELEBRATIONS'), dict(k='refs', t=T(12), title='THE REFS'),
 dict(k='stats', t=T(14), title='WEEK 13'), dict(k='outro', t=T(15), title='YOU DECIDE')]
FIELD = stadium(BR, PEW); LOCK = lockerroom((90, 30, 30))
BG = dict(intro=FIELD, evans=LOCK, tryout=FIELD, contract=LOCK, park=FIELD, routes=FIELD, drop=FIELD, parade=FIELD, refs=FIELD, stats=FIELD, outro=FIELD)
def KIM(img, x, sc=0.62, fb=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'kim', x, sc, fb=fb, **kw)
    if not kw.get('angle'): kim_hair(d, x, fb, sc); mao_buttons(d, x, fb, sc)
    return d
def EG(img, x, sc=0.6, fb=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'eg', x, sc, fb=fb, **kw)
    if not kw.get('angle'): twists_top(d, x, fb, sc)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = KIM(img, 540, 0.66, mouth='smug', arm_up=True); ball(img, 760, 1020, 0.9, 30); d = ImageDraw.Draw(img)
        label(d, "KIM JONG-UN. BUCS WR1.", WHITE, 880, 80)
    elif k == 'evans':
        d.rectangle((380, 1050, 700, 1650), fill=(70, 70, 80), outline=(20, 20, 20), width=8); d.rectangle((400, 1070, 680, 1630), fill=(40, 40, 48))
        text(d, (540, 1180), "EVANS", F(FA, 80), fill=WHITE, stroke=0); text(d, (540, 1380), "13", F(FA, 200), fill=(120, 120, 130), stroke=0)
        d.rounded_rectangle((760, 1450, 1000, 1650), 20, fill=(170, 0, 0), outline=(20, 20, 20), width=6); text(d, (880, 1550), "SF", F(FL, 80), fill=(173, 153, 93), stroke=0)
        label(d, "MIKE EVANS: GONE TO SAN FRANCISCO", WHITE, 880, 60)
    elif k == 'tryout':
        if t < T(3): d = P(img, 'tb', 540, 0.62, mouth='flat', arm_up=True); label(d, "TODD BOWLES HOLDS TRYOUTS", WHITE, 880, 74)
        else:
            p = min(1, (t - T(3)) / 3.0); d = KIM(img, int(150 + p * 700), 0.6, mouth='o'); speedlines(d, int(150 + p * 700) - 200, 1400, t)
            if t < T(3) + 3.2: board(d, [("40 YARD DASH", WHITE), ("4.9", (255, 200, 60))], 980)
            elif t < T(4): board(d, [("40 YARD DASH", WHITE), ("4.2 (OFFICIAL)", (255, 200, 60))], 980)
            else: board(d, [("40 YARD DASH", WHITE), ("4.2 (OFFICIAL)", (255, 200, 60))], 980); P(img, 'tb', 200, 0.5, mouth='flat', eyes='side_r'); d = ImageDraw.Draw(img); label(d, "NOBODY ARGUED", WHITE, 880, 84)
    elif k == 'contract':
        d.rectangle((250, 900, 830, 1500), fill=(250, 245, 230), outline=(20, 20, 20), width=8)
        text(d, (540, 980), "CONTRACT", F(FL, 70), fill=(20, 20, 20), stroke=0)
        for i in range(4): d.line((310, 1060 + i * 50, 770, 1060 + i * 50), fill=(180, 180, 180), width=6)
        text(d, (540, 1330), "EVERY PASS", F(FL, 60), fill=BR, stroke=0); text(d, (540, 1410), "COMES TO KIM", F(FL, 60), fill=BR, stroke=0)
        d = KIM(img, 900, 0.42, fb=1880, mouth='smug'); label(d, "ONE CLAUSE", WHITE, 1600, 70)
    elif k == 'park':
        if t < T(7):
            d = P(img, 'bm', 300, 0.56, mouth='smile', arm_up=True); d = EG(img, 800, 0.56, mouth='smile', arm_up=True); ball(img, int(400 + (t - T(6)) * 150), 1000, 0.7, 20); d = ImageDraw.Draw(img)
            label(d, "BAKER THROWS TO EGBUKA", WHITE, 880, 78)
        else:
            d.rectangle((0, 1500, W, H), fill=(70, 70, 75))
            for i in range(5): d.rectangle((60 + i * 220, 1500, 70 + i * 220, 1700), fill=(240, 240, 160))
            car(d, 260, 1750, (60, 120, 200)); d = EG(img, 700, 0.5, fb=1840, mouth='flat', arm_up=True)
            d.rectangle((830, 1180, 990, 1240), fill=BO); text(d, (910, 1210), "PARK", F(FA, 40), fill=WHITE, stroke=0)
            label(d, "EGBUKA: REASSIGNED TO THE PARKING LOT", WHITE, 880, 54)
    elif k == 'routes':
        if t < T(9): d = KIM(img, 540, 0.62, mouth='flat', eyes='angry'); label(d, "KIM REFUSES TO RUN ROUTES", WHITE, 880, 72)
        else:
            d = KIM(img, 540, 0.62, mouth='smug')
            for i in range(5):
                p = ((t - T(9)) * 0.6 + i * 0.2) % 1.0; x0 = 100 + i * 220; y0 = 1700
                d.line((x0, y0, x0 + (540 - x0) * p, y0 - 300 * p), fill=WHITE, width=10)
                d.polygon([(x0 + (540 - x0) * p, y0 - 300 * p - 18), (x0 + (540 - x0) * p + 24, y0 - 300 * p), (x0 + (540 - x0) * p, y0 - 300 * p + 18)], fill=WHITE)
            label(d, "THE ROUTES RUN TO HIM", WHITE, 880, 80)
    elif k == 'drop':
        if t < T(10) + 1.6: d = KIM(img, 540, 0.6, mouth='o'); ball(img, 540, 1760, 0.8, 80); d = ImageDraw.Draw(img); label(d, "DROPPED", WHITE, 880, 90)
        else: scoreboard(d, "CATCH", "OFFICIAL"); d = KIM(img, 820, 0.42, fb=1880, mouth='smug'); label(d, "THE SCOREBOARD CHANGED IT", WHITE, 880, 66)
    elif k == 'parade':
        d = KIM(img, 540, 0.5, fb=1700, mouth='laugh', arm_up=True)
        for i in range(6): xx = int((i * 220 + (t - T(11)) * 160) % 1400 - 160); notes(d, t, y=1780, n=1, x0=xx)
        for i in range(3): missile(d, int((i * 420 + (t - T(11)) * 260) % 1500 - 200), 1180 + i * 70, 1.0)
        label(d, step(t, [(T(11), "90 MINUTE PARADE"), (T(11) + 3.0, "MARCHING BAND"), (T(11) + 4.8, "MISSILES MADE OF FOAM")]), WHITE, 880, 80)
    elif k == 'refs':
        d = P(img, 'ref', 300, 0.56, mouth='o', arm_up=t < T(13)); d = P(img, 'ref2', 780, 0.56, mouth='o', arm_up=t < T(13))
        if t < T(13): flag(d, 450, 1020, t); flag(d, 930, 1020, t, 1); label(d, "DELAY OF GAME?", WHITE, 880, 84)
        else: d = KIM(img, 540, 0.44, fb=1880, mouth='smug', arm_up=True); flag(d, 640, 1180, t); flag(d, 680, 1200, t, 1); label(d, "FLAGS CONFISCATED", (255, 220, 60), 880, 84)
    elif k == 'stats':
        if t < T(14) + 5.0: board(d, [("400 CATCHES", WHITE), ("2,000 YARDS", (255, 200, 60))], 980)
        else: scoreboard(d, "3-8", "BUCS RECORD")
        if t >= T(14) + 7.0: label(d, "ONLY KIM IS ALLOWED TO SCORE", WHITE, 1450, 62)
    elif k == 'outro':
        d = KIM(img, 330, 0.56, mouth='smug'); d = P(img, 'bm', 790, 0.56, mouth='o', eyes='side_l'); ball(img, 960, 1250, 0.6, 0); d = ImageDraw.Draw(img)
        vote2(d, "WHO IS BAKER THROWING TO?", "KIM", "NOBODY")
