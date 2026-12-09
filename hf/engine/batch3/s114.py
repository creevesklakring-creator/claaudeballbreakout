T = lambda i: SENT[i][0]
KR = (227, 24, 55); KY = (255, 184, 28); PMS = (205, 150, 112)
CHARS['cc'] = civ((240, 210, 195), hair=(235, 235, 235), style='swoop', outfit='suit'); CHARS['cc']['tie'] = (40, 60, 120)
CHARS['mt'] = civ((185, 135, 100), hair=(185, 135, 100), style='bald', outfit='suit'); CHARS['mt']['tie'] = (120, 30, 40)
CHARS['pm'] = player('15', PMS, KR, numcol=WHITE, stroke=(20, 20, 20), pants=WHITE, hair=(60, 40, 25), style='short', beard='stubble', trim=KY)
CHARS['ar'] = player('', (240, 200, 180), KR, pants=(40, 40, 45), hair=(240, 240, 240), style='short', beard='mustache', big=True, trim=KY)
CHARS['tk'] = player('87', (235, 200, 175), KR, numcol=WHITE, stroke=(20, 20, 20), pants=WHITE, hair=(115, 80, 50), style='swoop', beard='full', trim=KY)
SCENES = [dict(k='intro', t=0.0, title='THE HAPPY TRAIL'), dict(k='booth', t=T(1), title='SUNDAY NIGHT FOOTBALL'), dict(k='gone', t=T(3), title='MIKE TIRICO'),
 dict(k='loom', t=T(4), title='THE LOOM'), dict(k='baskets', t=T(7), title='PRODUCTION'), dict(k='reid', t=T(9), title='ANDY REID'),
 dict(k='short', t=T(10), title='RUNNING LOW'), dict(k='shop', t=T(11), title='NOW ON PEACOCK'), dict(k='smooth', t=T(14), title='END OF THE SEASON'),
 dict(k='outro', t=T(15), title='YOU DECIDE')]
FIELD = stadium(KR, KY)
BOOTH = Image.new('RGBA', (W, H), (40, 45, 60, 255)); _d = ImageDraw.Draw(BOOTH)
_d.rectangle((80, 300, 1000, 1100), fill=(20, 30, 45), outline=(10, 10, 15), width=14); _d.rectangle((95, 315, 985, 1085), fill=(60, 110, 60))
for _i in range(8): _d.line((95, 380 + _i * 90, 985, 380 + _i * 90), fill=(230, 240, 230), width=4)
for _i in range(30): _d.ellipse((120 + (_i * 97) % 860, 330 + (_i * 53) % 60, 135 + (_i * 97) % 860, 345 + (_i * 53) % 60), fill=(200, 60, 70))
BG = dict(intro=FIELD, booth=BOOTH, gone=BOOTH, loom=FIELD, baskets=FIELD, reid=FIELD, short=FIELD, shop=FIELD, smooth=FIELD, outro=FIELD)
def desk(d):
    d.rectangle((0, 1560, W, H), fill=(90, 60, 40)); d.rectangle((0, 1540, W, 1580), fill=(120, 85, 55))
    for x in (300, 780): d.line((x, 1540, x, 1400), fill=(30, 30, 30), width=8); d.ellipse((x - 26, 1360, x + 26, 1420), fill=(50, 50, 55))
def PM(img, x, sc=0.62, fb=None, up=False, trail=1.0, **kw):
    fb = FB if fb is None else fb; d = P(img, 'pm', x, sc, fb=fb, **kw)
    if not kw.get('angle'):
        curly_top(d, x, fb, sc)
        if up: belly(d, x, fb, sc, PMS, trail)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = PM(img, 330, 0.6, up=True, mouth='o', arm_up=True); d = P(img, 'cc', 790, 0.58, mouth='smile', eyes='side_l'); loom(d, 700, 1500, 1.0)
        label(d, "COLLINSWORTH VS MAHOMES' HAPPY TRAIL", WHITE, 880, 58)
    elif k == 'booth':
        if t < T(2): d = P(img, 'mt', 300, 0.58, fb=1720, mouth='smile'); d = P(img, 'cc', 780, 0.58, fb=1720, mouth='smile'); desk(d); label(d, "TIRICO AND COLLINSWORTH", WHITE, 1200, 70)
        else:
            p = min(1, (t - T(2)) / 2.0); PM(img, int(250 + p * 580), 0.3, fb=1060, up=t >= T(2) + 1.2, mouth='o', arm_up=True)
            d = P(img, 'mt', 300, 0.58, fb=1720, mouth='smile'); d = P(img, 'cc', 780, 0.58, fb=1720, mouth='laugh' if t < T(2) + 3.5 else 'smug', eyes='side_l'); desk(d)
            if t >= T(2) + 3.5: bubble(d, 640, 1110, 760, 150, "\"NOW HERE'S A GUY\nYOU HAVE TO LOVE.\"", 48)
            else: label(d, "THE JERSEY RIDES UP", WHITE, 1200, 70)
    elif k == 'gone':
        d = P(img, 'mt', 300, 0.58, fb=1720, mouth='o', eyes='side_r'); desk(d)
        d.rounded_rectangle((640, 1250, 920, 1560), 30, fill=(60, 60, 70), outline=(20, 20, 20), width=6); label(d, "COLLINSWORTH IS GONE" if t < T(3) + 1.6 else "EMPTY CHAIR", WHITE, 1150, 76)
    elif k == 'loom':
        if t < T(5):
            d = PM(img, 330, 0.62, up=True, mouth='o'); d = P(img, 'cc', 800, 0.5, fb=1880, mouth='smile', eyes='side_l', arm_up=True); loom(d, 700, 1500, 1.2)
            label(d, "KNEELING. HOLDING A TINY LOOM.", WHITE, 880, 66)
        else:
            d = PM(img, 330, 0.62, up=True, trail=1.0 - min(0.3, (t - T(5)) * 0.03), mouth='flat'); d = P(img, 'cc', 800, 0.5, fb=1880, mouth='smile', eyes='side_l', arm_up=True)
            loom(d, 700, 1500, 1.2); x0, y0, _ = sp(330, FB, 0.62, 450, 880); d.line((x0, y0, 700, 1500), fill=(40, 25, 15), width=3)
            label(d, "OVER, UNDER, OVER, UNDER" if t >= T(6) else "WEAVING ON THE SIDELINE", WHITE, 880, 70)
    elif k == 'baskets':
        if t < T(8): basket(d, 540, 1550, 380, 230); text(d, (540, 1680), "PICNIC BASKET", F(FL, 64), fill=WHITE, stroke=8); label(d, "BY HALFTIME", WHITE, 880, 84)
        else: basket(d, 540, 1650, 360, 480, handle=False); text(d, (540, 1760), "LAUNDRY HAMPER", F(FL, 64), fill=WHITE, stroke=8); label(d, "BY THE FOURTH QUARTER", WHITE, 880, 74)
    elif k == 'reid':
        d = P(img, 'ar', 330, 0.6, mouth='yell', arm_up=t < T(9) + 2.2)
        if t >= T(9) + 2.2:
            x, y = 790, 1550; d.ellipse((x - 170, y - 90, x + 170, y + 40), fill=(200, 150, 80), outline=(90, 60, 25), width=6)
            for i, c_ in enumerate([(220, 40, 40), (250, 200, 40), (120, 200, 60), (250, 140, 30)]): d.ellipse((x - 110 + i * 60, y - 140, x - 40 + i * 60, y - 70), fill=c_, outline=(20, 20, 20), width=3)
            label(d, "THE TIMEOUT IS NOW A FRUIT BOWL", WHITE, 880, 62)
        else: label(d, "TIMEOUT!", WHITE, 880, 90)
    elif k == 'short':
        p = min(1, (t - T(10)) / 4.5); d = PM(img, 540, 0.66, up=True, trail=1.0 - p * 0.7, mouth='o', arm_up=True); ball(img, 820, 1000, 0.7, 30); d = ImageDraw.Draw(img)
        counter(d, "TRAIL: %d%%" % int(100 - p * 70), (250, 200, 60))
    elif k == 'shop':
        d.rectangle((140, 1000, 940, 1640), fill=(245, 245, 250), outline=(20, 20, 20), width=8); d.rectangle((140, 1000, 940, 1100), fill=(90, 50, 160))
        text(d, (540, 1050), "COLLINSWORTH BASKETS", F(FL, 50), fill=WHITE, stroke=0)
        basket(d, 360, 1440, 220, 160); basket(d, 720, 1440, 220, 160)
        if t < T(12): label(d, "SELLING THEM ON PEACOCK", WHITE, 880, 76)
        elif t < T(13): d = P(img, 'cc', 540, 0.42, fb=1900, mouth='smug', eyes='side_r'); bubble(d, 540, 880, 760, 150, "\"HERE'S A GUY...\nYOU HAVE TO BUY.\"", 50)
        else: stamp(img, "SOLD OUT", 540, 1300, T(13), t, size=130); d = ImageDraw.Draw(img); label(d, "IN ELEVEN MINUTES", WHITE, 880, 84)
    elif k == 'smooth':
        if t < T(14) + 2.8: d = PM(img, 540, 0.66, up=True, trail=0, mouth='flat'); label(d, "SMOOTH AS A BOWLING BALL", WHITE, 880, 76)
        else:
            d = P(img, 'tk', 330, 0.6, mouth='o', eyes='wide'); d = P(img, 'cc', 800, 0.5, fb=1880, mouth='smile', eyes='side_l', arm_up=True); loom(d, 700, 1500, 1.2)
            label(d, "NEXT UP: KELCE'S BEARD", WHITE, 880, 76)
    elif k == 'outro':
        d = PM(img, 300, 0.56, up=True, trail=0, mouth='flat'); d = P(img, 'cc', 790, 0.54, mouth='smug', eyes='side_l'); basket(d, 790, 1760, 200, 140)
        vote2(d, "WHOSE STOMACH IS NEXT?", "KELCE", "REID")
